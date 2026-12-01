#!/usr/bin/env python3
"""Log the edits made to each edition between the push and the send.

Usage:
  edit-log.py [DATE ...] [--force] [--sessions DIR ...]

For each date, compares the text the pipeline pushed to the Substack draft
(pipeline/output/<topic>/<DATE>/edition-final.md, plus paywall-teaser.md) with
the post as it was sent, pulled back from Substack, and writes
newsletters/<topic>/edits/<DATE>.md. Each line records one change and the
sentence it sits in. The log records what changed, never why.

An edit whose before and after text both appear in a single edit Claude made in
a session between the push and the send is tagged (via Claude), and the
messages sent to those sessions in that window are quoted verbatim at the top.
Sessions are read from this checkout's Claude project dir; add more with
--sessions (e.g. a copy of the other machine's).

With no dates: every edition since FIRST_DATE that has no log yet and has been
sent. --force rewrites the logs that exist. The sent post is cached in the
day's published-post.json; delete it to pull again.
"""
import datetime
import difflib
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import body_to_md  # noqa: E402
import substack_mirror  # noqa: E402

REPO = os.path.dirname(os.path.dirname(HERE))
TOPIC = os.environ.get("PIPELINE_TOPIC", "ai")
OUTPUT = os.path.join(REPO, "pipeline", "output", TOPIC)
EDITS = os.path.join(REPO, "newsletters", TOPIC, "edits")
FIRST_DATE = "2026-06-29"  # first edition in the three-tier format
ERAS = [  # (from date, label): what produced the pushed text
    ("2026-06-29", "three-tier; generator writes from facts.md"),
    ("2026-11-05", "three-tier; generator writes from research.json, reads previous editions as sent"),
]
BRT = datetime.timezone(datetime.timedelta(hours=-3))

# ---------------------------------------------------------------- text

LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
TOK = re.compile(r"\w+|[^\w\s]")
SENT_END = re.compile(r"[.!?…][\"”»)]*\s+(?=\S)")
LABEL = re.compile(r"^\*\*(.+?)\*\*\s*(.*)$")


def norm(s):
    s = LINK.sub(r"\1", s)
    s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    s = s.replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def flat(s):
    """Text as it sits in a Substack text node: no emphasis markers."""
    return re.sub(r"\s+", " ", norm(s).replace("*", "")).strip()


def words(s):
    return TOK.findall(s.lower())


def sim(a, b):
    wa, wb = words(a), words(b)
    if not wa or not wb:
        return 0.0
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    if sm.quick_ratio() < 0.3:
        return 0.0
    return sm.ratio()


def split_label(text):
    m = LABEL.match(text)
    return (m.group(1), m.group(2)) if m else ("", text)


def q(s):
    return '"' + s + '"'

# ---------------------------------------------------------------- parse


def parse(md):
    """Edition markdown -> title, subtitle, grandes, medias, leia."""
    ed = {"title": "", "subtitle": "", "grandes": [], "medias": [], "leia": [], "sections": []}
    zone, section, story, in_teaser = "head", "", None, False
    for ln in md.splitlines():
        s = ln.strip()
        if s.startswith(">"):
            s = s.lstrip("> ").strip()
        if not s or s.startswith("<!--"):
            continue
        if s.startswith("# ") and not ed["title"]:
            ed["title"] = norm(s[2:])
            continue
        if s.startswith("#") and re.search(r"Recomenda|Funding Rounds", s):
            break  # appended sections, h3 or h4 depending on the era
        if s.startswith("### "):
            if zone == "medias":
                break  # a section appended after the edition (recs, rounds)
            zone = "grandes"
            story = {"headline": norm(s[4:]), "bullets": []}
            ed["grandes"].append(story)
            continue
        if s == "---":
            if zone in ("head", "grandes"):
                zone = "medias"
            in_teaser = False
            continue
        if "Abaixo, apenas para assinantes" in s:
            in_teaser = True
            continue
        if s.startswith("#### "):
            in_teaser, zone, section = False, "medias", norm(s[5:])
            if not section.lower().startswith("leia"):
                ed["sections"].append(section)
            continue
        if in_teaser:
            continue
        if zone == "head":
            if not s.startswith("Por:") and not ed["subtitle"]:
                ed["subtitle"] = norm(s)
            continue
        text = norm(s[2:] if s.startswith("- ") else s)
        if zone == "medias" and not section:
            continue  # the free area before the first theme (ad, teaser, Monday announcement)
        if zone == "grandes":
            story["bullets"].append(text)
        elif section.lower().startswith("leia"):
            ed["leia"].append(text)
        else:
            ed["medias"].append({"section": section, "text": text})
    return ed


def units(ed):
    out = []
    for i, g in enumerate(ed["grandes"]):
        out.append({"tier": "grandes", "section": "", "pos": i, "headline": g["headline"],
                    "bullets": g["bullets"], "text": " ".join([g["headline"]] + g["bullets"])})
    for m in ed["medias"]:
        out.append({"tier": "médias", "section": m["section"], "text": m["text"]})
    for t in ed["leia"]:
        out.append({"tier": "leia também", "section": "", "text": t})
    return out


def match(a, b, threshold=0.45, bonus=None):
    """Greedy best-first pairing of two lists of texts. Returns {i: j}."""
    pairs = []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            s = sim(x, y)
            if s >= threshold:
                pairs.append((s + (bonus(i, j) if bonus else 0), i, j))
    pairs.sort(reverse=True)
    out, used = {}, set()
    for _, i, j in pairs:
        if i not in out and j not in used:
            out[i] = j
            used.add(j)
    return out

# ---------------------------------------------------------------- diff


def sentences(s):
    spans, start = [], 0
    for m in SENT_END.finditer(s):
        spans.append((start, m.end()))
        start = m.end()
    spans.append((start, len(s)))
    return spans


def around(s, cs, ce):
    """The sentence(s) of s that overlap [cs, ce)."""
    sp = [(a, b) for a, b in sentences(s) if a < max(ce, cs + 1) and b > cs]
    if not sp:
        return s.strip(), 0, len(s)
    return s[sp[0][0]:sp[-1][1]].strip(), sp[0][0], sp[-1][1]


def token_ops(a, b):
    ta = list(TOK.finditer(a))
    tb = list(TOK.finditer(b))
    sm = difflib.SequenceMatcher(None, [t.group() for t in ta], [t.group() for t in tb], autojunk=False)
    merged = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        if merged and i1 - merged[-1][1] <= 1 and j1 - merged[-1][3] <= 1:
            merged[-1][1], merged[-1][3] = i2, j2
        else:
            merged.append([i1, i2, j1, j2])
    ops = []
    for i1, i2, j1, j2 in merged:  # noqa: E501
        # char spans; an empty side is anchored at the gap
        ca = (ta[i1].start(), ta[i2 - 1].end()) if i2 > i1 else ((ta[i1].start(),) * 2 if i1 < len(ta) else (len(a),) * 2)
        cb = (tb[j1].start(), tb[j2 - 1].end()) if j2 > j1 else ((tb[j1].start(),) * 2 if j1 < len(tb) else (len(b),) * 2)
        ops.append({"x": a[ca[0]:ca[1]], "y": b[cb[0]:cb[1]], "ca": ca, "cb": cb,
                    "ti": (i1, i2), "tj": (j1, j2), "ta": ta, "tb": tb})
    return ops


def snip(s, toks, i, j):
    return flat(s[toks[i].start():toks[j - 1].end()]) if j > i else ""


def after_snips(a, b, op):
    """Text around the change as it reads in the sent version, widest first. A
    Claude edit that wrote this text is what makes the change Claude's."""
    ta, tb = op["ta"], op["tb"]
    (i1, i2), (j1, j2) = op["ti"], op["tj"]
    out = []
    for k in (3, 2, 1):
        l2, r2 = max(0, j1 - k), min(len(tb), j2 + k)
        if j2 > j1:  # something was written: the new words with context on either side
            out += [snip(b, tb, l2, r2), snip(b, tb, l2, j2), snip(b, tb, j1, r2)]
        elif l2 < j1 and r2 > j2:  # pure removal: the new adjacency
            out.append(snip(b, tb, l2, r2))
    x, y = flat(op["x"]), flat(op["y"])
    out += [y] if len(y) >= 20 else []
    out += [x] if not y and len(x) >= 20 else []
    return [n for n in out if len(n) >= 12]


def before_snips(a, op):
    """Text around the change as it read when pushed."""
    ta, (i1, i2) = op["ta"], op["ti"]
    out = []
    for k in (3, 2, 1):
        l1, r1 = max(0, i1 - k), min(len(ta), i2 + k)
        out += [snip(a, ta, l1, r1), snip(a, ta, l1, i2), snip(a, ta, i1, r1)]
    return [n for n in out if len(n) >= 12]


class Writer:
    def __init__(self, writes, said):
        # writes: [(session, ts, text)] Claude edits; said: [(ts, text)] messages to Claude
        self.lines, self.writes, self.said, self.tagged = [], writes, said, set()

    def tag(self, after, before=(), sent="", pushed=""):
        """(via Claude): one Claude edit holds the pushed text and the sent text.
        (via Claude?): a Claude edit holds the sent text only, so it may have
        carried over an edit already made; not tagged when that text was already
        in a message to Claude before the edit."""
        after = [flat(n) for n in after if len(flat(n)) >= 12 and not (pushed and flat(n) in flat(pushed))]
        before = [flat(n) for n in before if len(flat(n)) >= 12 and flat(n) not in flat(sent)]
        weak = None
        for sess, ts, text in self.writes:
            hit = [n for n in after if n in text]
            if not hit:
                continue
            if any(n in text for n in before):
                self.tagged.add(sess)
                return " (via Claude)"
            if weak is None and any(not any(t < ts and n in m for t, m in self.said) for n in hit):
                weak = sess
        if weak:
            self.tagged.add(weak)
            return " (via Claude?)"
        return ""

    def text_diff(self, a, b, where=None):
        """Changes between two versions of one paragraph: sentences are aligned
        first, then each changed sentence is diffed word by word."""
        if a == b:
            return
        if sim(a, b) < 0.5:
            self.lines += [f"REWRITTEN{self.tag([b[:60]])}", f"  before: {q(a)}", f"  after: {q(b)}"]
            return
        sa = [a[x:y].strip() for x, y in sentences(a)]
        sb = [b[x:y].strip() for x, y in sentences(b)]
        sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            pairs, last = [], j1 - 1
            for i in range(i1, i2):
                best = max(((sim(sa[i], sb[j]), j) for j in range(last + 1, j2)), default=(0, None))
                if best[0] >= 0.5:
                    pairs.append((i, best[1]))
                    last = best[1]
            done_a = {i for i, _ in pairs}
            done_b = {j for _, j in pairs}
            pi = iter(pairs)
            nxt = next(pi, None)
            j = j1
            for i in range(i1, i2):
                if nxt and nxt[0] == i:
                    while j < nxt[1]:
                        self.added(sb[j]); j += 1
                    self.sentence_diff(sa[i], sb[nxt[1]], where)
                    j = nxt[1] + 1
                    nxt = next(pi, None)
                elif i not in done_a:
                    self.lines.append(f"REMOVED sentence {q(sa[i])}{self.tag([sa[i][:60]])}")
            while j < j2:
                if j not in done_b:
                    self.added(sb[j])
                j += 1

    def added(self, sent):
        self.lines.append(f"ADDED sentence {q(sent)}{self.tag([sent[:60]])}")

    def sentence_diff(self, a, b, where=None):
        ops = token_ops(a, b)
        for op in ops:  # a clause cut that also recapitalizes the next word
            x, y = op["x"], op["y"]
            if x and y and len(x) > len(y) and x.lower().endswith(" " + y.lower()):
                op["x"], op["y"] = x[:-len(y)].rstrip(), ""
                op["recap"] = True
        fragmented = len(ops) > 3 or any(o["x"] and o["y"] and (not re.search(r"\w", o["x"]) or not re.search(r"\w", o["y"])) for o in ops)
        if fragmented:
            self.lines += [f"CHANGED sentence{self.tag([b[:60], b[-60:]], [a[:60], a[-60:]], b, a)}", f"  before: {q(a)}", f"  after: {q(b)}"]
            return
        kinds = set()
        for op in ops:
            x, y = op["x"], op["y"]
            tag = self.tag(after_snips(a, b, op), before_snips(a, op), b, a)
            if x and y:
                self.lines.append(f"CHANGED {q(x)} -> {q(y)}{tag}"); kinds.add("c")
            elif x:
                self.lines.append(f"REMOVED {q(x)}{tag}"); kinds.add("r")
            else:
                self.lines.append(f"ADDED {q(y)}{tag}"); kinds.add("a")
        w = f" {where}" if where else ""
        if kinds == {"r"}:
            self.lines.append(f"  from{w}: {q(a)}")
        elif kinds == {"a"}:
            self.lines.append(f"  in{w}: {q(b)}")
        elif kinds == {"c"}:
            self.lines.append(f"  in{w}: {q(a)}")
        else:
            self.lines += [f"  before{w}: {q(a)}", f"  after{w}: {q(b)}"]


def bullet_diff(w, a, b, header=False):
    la, ra = split_label(a)
    lb, rb = split_label(b)
    if la != lb:
        w.lines.append(f"LABEL CHANGED {q(la)} -> {q(lb)}{w.tag([b[:40]])}")
    if header and ra != rb:
        w.lines.append(f"[{la or lb or 'bullet'}]")
    w.text_diff(ra, rb)


def anchor(u):
    if u["tier"] == "grandes":
        return u["headline"]
    label, rest = split_label(u["text"])
    if label:
        return label
    ws = rest.split()
    return " ".join(ws[:10]) + ("…" if len(ws) > 10 else "")


def where(u):
    return u["tier"] + (f" · {u['section']}" if u["section"] else "")


def full(u):
    if u["tier"] == "grandes":
        return [f"  {q(u['headline'])}"] + [f"  - {q(t)}" for t in u["bullets"]]
    return [f"  {q(u['text'])}"]


def diff_edition(before, after, w):
    out = w.lines
    if before["title"] != after["title"]:
        out += [f"TITLE CHANGED {q(before['title'])} -> {q(after['title'])}", ""]
    sa, sb = before["subtitle"].replace("*", ""), after["subtitle"].replace("*", "")
    if sa != sb:
        out += [f"SUBTITLE CHANGED{w.tag([sb[:50]])}", f"  before: {q(sa)}", f"  after: {q(sb)}", ""]
    ua, ub = units(before), units(after)
    m = match([u["text"] for u in ua], [u["text"] for u in ub],
              bonus=lambda i, j: 0.05 if ua[i]["tier"] == ub[j]["tier"] else 0)
    # a section whose stories all landed under one new name, which no other section uses, was renamed
    rename = {}
    for sec in before["sections"]:
        dest = {ub[m[i]]["section"] for i, u in enumerate(ua) if u["section"] == sec and i in m and ub[m[i]]["tier"] == "médias"}
        if len(dest) == 1 and (d := dest.pop()) != sec and d not in before["sections"]:
            rename[sec] = d
            out.append(f"SECTION RENAMED {q(sec)} -> {q(d)}")
    renamed = [rename.get(x, x) for x in before["sections"]]
    if renamed != after["sections"]:
        out.append(f"SECTIONS CHANGED {q(', '.join(before['sections']))} -> {q(', '.join(after['sections']))}")
    if rename or renamed != after["sections"]:
        out.append("")
    ga = [i for i, u in enumerate(ua) if u["tier"] == "grandes" and i in m and ub[m[i]]["tier"] == "grandes"]
    if [ub[m[i]]["pos"] for i in ga] != sorted(ub[m[i]]["pos"] for i in ga):
        out += [f"GRANDES REORDERED {' | '.join(ua[i]['headline'] for i in ga)} -> "
                f"{' | '.join(ub[j]['headline'] for j in sorted((m[i] for i in ga), key=lambda j: ub[j]['pos']))}", ""]

    for i, u in enumerate(ua):
        mark = len(out)
        out.append(f"## {anchor(u)}  [{where(u)}]")
        body_start = len(out)
        if i not in m:
            out.append(f"STORY REMOVED{w.tag([u['text'][:60]])}")
            out += full(u)
        else:
            v = ub[m[i]]
            if u["tier"] != v["tier"]:
                out.append(f"STORY MOVED {u['tier']} -> {v['tier']}")
                out.append("  before:")
                out += ["  " + x for x in full(u)]
                out.append("  after:")
                out += ["  " + x for x in full(v)]
            elif u["tier"] == "grandes":
                if u["headline"] != v["headline"]:
                    w.text_diff(u["headline"], v["headline"], where="headline")
                bm = match(u["bullets"], v["bullets"], threshold=0.35,
                           bonus=lambda x, y: 0.5 if split_label(u["bullets"][x])[0] == split_label(v["bullets"][y])[0] else 0)
                for x, ba in enumerate(u["bullets"]):
                    if x not in bm:
                        out += [f"BULLET REMOVED{w.tag([ba[:60]])}", f"  {q(ba)}"]
                    elif ba != v["bullets"][bm[x]]:
                        bullet_diff(w, ba, v["bullets"][bm[x]], header=True)
                for y, bb in enumerate(v["bullets"]):
                    if y not in bm.values():
                        out += [f"BULLET ADDED{w.tag([bb[:60]])}", f"  {q(bb)}"]
            else:
                if rename.get(u["section"], u["section"]) != v["section"]:
                    out.append(f"MOVED section {q(u['section'])} -> {q(v['section'])}")
                bullet_diff(w, u["text"], v["text"])
        if len(out) == body_start:
            del out[mark:]
        else:
            out.append("")

    for j, v in enumerate(ub):
        if j not in m.values():
            out += [f"## {anchor(v)}  [{where(v)}]", f"STORY ADDED{w.tag([v['text'][:60]])}"] + full(v) + [""]

# ---------------------------------------------------------------- teasers


def teaser_items_local(day_dir):
    path = os.path.join(day_dir, "paywall-teaser.md")
    lines = open(path, encoding="utf-8").read().splitlines() if os.path.exists(path) else []
    if not lines:
        md = open(os.path.join(day_dir, "edition-final.md"), encoding="utf-8").read().splitlines()
        lines = [ln for ln in md if ln.startswith(">")]
    items = [norm(ln.lstrip("> ").strip()) for ln in lines]
    return [t for t in items if t and "Abaixo, apenas para assinantes" not in t]


def teaser_items_published(body):
    """The paragraphs after 'Abaixo, apenas para assinantes' in the same block
    (top level, a blockquote or an audience block), before the paywall. None if
    absent."""
    def walk(nodes):
        paras = [norm(body_to_md.inline(n.get("content", []))) for n in nodes if n["type"] == "paragraph"]
        for k, p in enumerate(paras):
            if "Abaixo, apenas para assinantes" in p:
                return [x for x in paras[k + 1:] if x]
        for n in nodes:
            if n["type"] == "paywall":
                return None
            if n["type"] in ("blockquote", "dynamicContent", "dynamicContentMatch"):
                found = walk(n.get("content", []))
                if found is not None:
                    return found
        return None

    top = body["content"]
    pw = next((i for i, n in enumerate(top) if n["type"] == "paywall"), len(top))
    return walk(top[:pw])


def has_insertion(body):
    return any(n["type"] == "dynamicContent" for n in body["content"])


def diff_teasers(local, published, body, w):
    """Returns a header note when the teasers weren't compared."""
    if not local:
        return "teaser: none pushed"
    if published is None:
        if has_insertion(body):
            return "teaser: not compared, the partner insertion took its place (pipeline step until 2026-12-01)"
        w.lines += ["## Teaser", "TEASER REMOVED (whole block)", ""]
        return None
    mark = len(w.lines)
    w.lines.append("## Teaser")
    m = match(local, published, threshold=0.3,
              bonus=lambda i, j: 0.5 if split_label(local[i])[0] == split_label(published[j])[0] else 0)
    for i, t in enumerate(local):
        if i not in m:
            w.lines += [f"TEASER REMOVED{w.tag([t[:60]])}", f"  {q(t)}"]
        elif t != published[m[i]]:
            bullet_diff(w, t, published[m[i]], header=True)
    for j, t in enumerate(published):
        if j not in m.values():
            w.lines += [f"TEASER ADDED{w.tag([t[:60]])}", f"  {q(t)}"]
    if len(w.lines) == mark + 1:
        del w.lines[mark:]
    else:
        w.lines.append("")
    return None

# ---------------------------------------------------------------- sessions


def parse_ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def unescape(s):
    s = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), s)
    return s.replace('\\"', '"').replace("\\'", "'").replace("\\n", " ")


SKIP_HUMAN = ("Base directory for this skill", "<task-notification", "<system-reminder", "[Image",
              "<local-command", "<command-", "Caveat:", "This session is being continued",
              "[Request interrupted")
WRITE_HINTS = ("replace", "push", "sed -i", "re.sub", "edit")


class Sessions:
    def __init__(self, dirs):
        self.files = []
        for d in dirs:
            self.files += glob.glob(os.path.join(os.path.expanduser(d), "*.jsonl"))
        self.cache = {}

    def _load(self, path):
        if path in self.cache:
            return self.cache[path]
        events = []
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if '"timestamp"' not in line:
                    continue
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get("isSidechain") or "timestamp" not in e:
                    continue
                msg, ts = e.get("message") or {}, parse_ts(e["timestamp"])
                content = msg.get("content")
                if e.get("type") == "user":
                    if isinstance(content, str):
                        texts = [content]
                    else:
                        texts = [c.get("text", "") for c in content or [] if c.get("type") == "text"]
                    for t in texts:
                        t = t.strip()
                        if t and not t.startswith(SKIP_HUMAN):
                            events.append((ts, "human", re.sub(r"^\[Channel [^\]]*\]\s*", "", t)))
                elif e.get("type") == "assistant" and isinstance(content, list):
                    for c in content:
                        if c.get("type") != "tool_use":
                            continue
                        inp = c.get("input") or {}
                        if c["name"] in ("Edit", "MultiEdit"):
                            edits = inp.get("edits") or [inp]
                            text = " \x00 ".join(f"{x.get('old_string', '')} \x00 {x.get('new_string', '')}" for x in edits)
                        elif c["name"] == "Bash":
                            text = inp.get("command", "")
                            low = text.lower()
                            if not (("substack" in low or "edition" in low) and any(h in low for h in WRITE_HINTS)):
                                continue
                        else:
                            continue
                        events.append((ts, "edit", flat(unescape(text))))
        self.cache[path] = events
        return events

    def window(self, t0, t1):
        """[(session, [(ts, kind, text)])] for sessions with events in [t0, t1]."""
        out = []
        for path in self.files:
            if datetime.datetime.fromtimestamp(os.path.getmtime(path), datetime.timezone.utc) < t0:
                continue
            ev = [x for x in self._load(path) if t0 <= x[0] <= t1]
            if ev:
                out.append((os.path.basename(path)[:-6], ev))
        return out

# ---------------------------------------------------------------- main


def draft_id(day_dir):
    meta = os.path.join(day_dir, "substack-draft.json")
    if os.path.exists(meta):
        return str(json.load(open(meta, encoding="utf-8"))["id"])
    idf = os.path.join(day_dir, ".substack-draft-id")
    return open(idf, encoding="utf-8").read().strip() if os.path.exists(idf) else None


def pull(day_dir, creds):
    """The sent post, cached as published-post.json."""
    cache = os.path.join(day_dir, "published-post.json")
    if os.path.exists(cache):
        return json.load(open(cache, encoding="utf-8"))
    sid, host = creds
    d = substack_mirror.get_draft(host, sid, draft_id(day_dir))
    body = d.get("draft_body")
    post = {k: d.get(k) for k in ("id", "is_published", "draft_created_at", "draft_updated_at", "post_date")}
    post.update(title=d.get("draft_title"), subtitle=d.get("draft_subtitle"),
                body=json.loads(body) if isinstance(body, str) else body)
    if post["is_published"]:
        with open(cache, "w", encoding="utf-8") as fh:
            json.dump(post, fh, ensure_ascii=False)
    return post


def pushed_text(day_dir, pushed_at):
    """The edition as pushed. edition-final.md is what the push sends, but some
    review sessions copied the editor's changes back into it afterwards; then
    edition.md, which differs from it only in links, is the pushed text. File
    times tell, on the machine that ran the edition."""
    final, raw = (os.path.join(day_dir, f) for f in ("edition-final.md", "edition.md"))
    grace = pushed_at + datetime.timedelta(minutes=2)

    def before_push(path):
        return os.path.exists(path) and datetime.datetime.fromtimestamp(os.path.getmtime(path), datetime.timezone.utc) <= grace

    text = open(final, encoding="utf-8").read()
    title = text.split("\n", 1)[0]  # the push step sets the title prefix
    body = open(raw, encoding="utf-8").read().split("\n", 1)
    raw_text = title + "\n" + (body[1] if len(body) > 1 else "")
    if before_push(final):
        return text, "edition-final.md + paywall-teaser.md as pushed"
    if before_push(raw):
        return raw_text, "edition.md + paywall-teaser.md (edition-final.md was rewritten after the push)"
    # file times don't tell (the copies came through git): the copy-backs all went
    # to edition-final.md, so where the two differ edition.md is the pushed text
    if norm(raw_text) == norm(text):
        return text, "edition-final.md + paywall-teaser.md (file times inconclusive; edition.md matches it)"
    return raw_text, ("edition.md + paywall-teaser.md (file times inconclusive; it differs from "
                      "edition-final.md, where review sessions copied edits back)")


def generator_rev(before):
    r = subprocess.run(["git", "-C", REPO, "log", "-1", f"--before={before}", "--format=%h %ad %s", "--date=short",
                        "--", ".claude/agents/generator.md", "newsletters/ai/prompts/"],
                       capture_output=True, text=True)
    return r.stdout.strip() or "?"


def era(date):
    return [label for start, label in ERAS if date >= start][-1]


def brt(ts):
    return parse_ts(ts).astimezone(BRT).strftime("%d/%m %H:%M")


def log_day(date, creds, sessions):
    day_dir = os.path.join(OUTPUT, date)
    post = pull(day_dir, creds)
    if not post["is_published"]:
        return "not sent yet"
    pushed, basis = pushed_text(day_dir, parse_ts(post["draft_created_at"]))
    sent_md = body_to_md.render({"title": post["title"], "subtitle": post["subtitle"], "body": post["body"]}, edition=True)

    t0 = parse_ts(post["draft_created_at"]) + datetime.timedelta(seconds=30)
    t1 = max(parse_ts(post["post_date"]), parse_ts(post["draft_updated_at"])) + datetime.timedelta(minutes=10)
    window = sessions.window(t0, t1)
    writes = [(s, ts, text) for s, ev in window for ts, kind, text in ev if kind == "edit"]
    said = [(ts, flat(text)) for s, ev in window for ts, kind, text in ev if kind == "human"]

    w = Writer(writes, said)
    diff_edition(parse(pushed), parse(sent_md), w)
    note = diff_teasers(teaser_items_local(day_dir), teaser_items_published(post["body"]), post["body"], w)

    head = [f"# {date}", "",
            f"- pushed: {brt(post['draft_created_at'])} · sent: {brt(post['post_date'])} BRT · Substack post {post['id']}",
            f"- era: {era(date)}",
            f"- generator: {generator_rev(post['draft_created_at'])}",
            f"- before = {basis}; after = the post as sent; links ignored"]
    head += [f"- {note}", ""] if note else [""]
    asks = [(ts, s, t) for s, ev in window if s in w.tagged for ts, kind, t in ev if kind == "human"]
    if asks:
        head.append("Messages to Claude between push and send, in the sessions that made the (via Claude) edits:")
        for ts, s, t in sorted(asks):
            head.append(f"- {ts.astimezone(BRT).strftime('%H:%M')} [{s[:8]}] {q(re.sub(chr(10) + '+', ' / ', t))}")
        head.append("")
    body = w.lines or ["NO CHANGES", ""]
    os.makedirs(EDITS, exist_ok=True)
    with open(os.path.join(EDITS, f"{date}.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(head + body).rstrip() + "\n")
    return f"{sum(1 for ln in w.lines if ln and ln[0].isupper() and not ln.startswith('##'))} changes"


def main():
    args, dates, dirs, force = sys.argv[1:], [], [], False
    while args:
        a = args.pop(0)
        if a == "--force":
            force = True
        elif a == "--sessions":
            dirs.append(args.pop(0))
        elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", a):
            dates.append(a)
        else:
            sys.exit(__doc__)
    dirs.append(os.path.join(os.path.expanduser("~/.claude/projects"), REPO.replace("/", "-").replace(".", "-")))
    if not dates:
        dates = sorted(d for d in os.listdir(OUTPUT) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) and d >= FIRST_DATE
                       and (force or not os.path.exists(os.path.join(EDITS, f"{d}.md"))))
    creds = substack_mirror.load_creds()
    sessions = Sessions(dirs)
    for date in dates:
        day_dir = os.path.join(OUTPUT, date)
        if not (os.path.exists(os.path.join(day_dir, "edition-final.md")) and draft_id(day_dir)):
            print(f"{date}: skipped (no edition-final.md or draft id)", file=sys.stderr)
            continue
        try:
            print(f"{date}: {log_day(date, creds, sessions)}", file=sys.stderr)
        except Exception as e:  # noqa: BLE001 — one bad day doesn't stop the rest
            print(f"{date}: failed ({type(e).__name__}: {e})", file=sys.stderr)


if __name__ == "__main__":
    main()
