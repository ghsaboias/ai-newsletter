#!/usr/bin/env python3
"""Fill each post's search-engine title and description on Substack.

Substack keeps two hidden SEO fields per post, search_engine_title (the page's
<title>) and search_engine_description (<meta name="description">). Left empty,
search engines see only the date title. seo_fields() builds both from the post's
title and subtitle, deterministically (title: the first headline, with
" | Daily Journal Tech" when it fits in 60, alone up to 70, else cut to 60); substack_post.py sets them on every new
draft, and `sync` sets them on the published posts.

The fields are not draft_* fields: a PUT /api/v1/drafts/<id> carrying only them
changes the live post in place. Nothing here calls publish, so no email goes out.

sync walks the public archive and, per edition, fills a field that is empty or
that this tool wrote earlier (description starts with DESC_PREFIX, or a title
ending in SUFFIX) and no longer matches the post, e.g. after the subtitle was
edited before the send. A value someone wrote by hand is never overwritten. Posts that are not editions (no
"Bem-vindo(a)" in the title) are skipped.

Usage:
  substack_seo.py sync [--dry-run] [--id POST_ID ...] [--sleep SECONDS]

Creds: SUBSTACK_SID / SUBSTACK_PUB_HOST from env, else ~/daily-journal-platform/.env.local
"""
import argparse
import datetime
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

BRAND = "Daily Journal Tech"
DESC_PREFIX = "Newsletter de tecnologia e IA em português."
SUFFIX = f" | {BRAND}"
TITLE_MAX, TITLE_WHOLE_MAX, DESC_MAX = 60, 70, 160
MONTHS = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
          "agosto", "setembro", "outubro", "novembro", "dezembro"]
ABBR = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
EDITION = re.compile(r"Bem-vindo\(a\) a (?:[\w-]+, )?(\d{1,2})º? de (\w+) de (\d{4})", re.I)
# Words a cut headline should not end on.
DANGLING = {"a", "à", "ao", "aos", "as", "o", "os", "e", "de", "da", "das", "do", "dos",
            "em", "na", "nas", "no", "nos", "por", "para", "com", "que", "um", "uma", "se",
            "às", "após", "até", "contra", "desde", "entre", "sem", "sobre", "pelo", "pela",
            "pelos", "pelas", "seu", "sua", "seus", "suas", "mais", "como"}
SENTENCE = re.compile(r"(?<=[.?!])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ\"“])")
BRT = datetime.timezone(datetime.timedelta(hours=-3))


def edition_date(title, post_date=None):
    m = EDITION.search(title or "")
    if m and m.group(2).lower() in MONTHS:
        return datetime.date(int(m.group(3)), MONTHS.index(m.group(2).lower()) + 1, int(m.group(1)))
    if post_date:
        return datetime.datetime.fromisoformat(post_date.replace("Z", "+00:00")).astimezone(BRT).date()
    return None


def headlines(subtitle):
    s = " ".join((subtitle or "").split())
    if not s:
        return []
    parts = s.split("|") if "|" in s else s.split(";")
    # older subtitles chain sentences or questions: each one is a headline
    parts = [q for p in parts for q in SENTENCE.split(p)]
    out = []
    for p in parts:
        p = re.sub(r"^e\s+", "", p.strip()).strip(" .;,")
        if p:
            out.append(p)
    return out


def cut(text, limit):
    """text cut at a word boundary to at most `limit` chars, no dangling word or number."""
    if len(text) <= limit:
        return text
    words = text[:limit + 1].split(" ")[:-1]
    # a number whose unit was cut off ("US$1,5" of "US$1,5 trilhão") misleads
    while words and (words[-1].lower() in DANGLING or not words[-1].strip(",;:")
                     or re.search(r"\d$", words[-1].rstrip(",;:"))):
        words.pop()
    return " ".join(words).rstrip(",;:")


def seo_fields(title, subtitle, post_date=None):
    """(search_engine_title, search_engine_description) for an edition."""
    heads = headlines(subtitle)
    if not heads:
        d = edition_date(title, post_date)
        when = f", {d.day} {ABBR[d.month - 1]} {d.year}" if d else ""
        return (f"{BRAND}: newsletter de tecnologia e IA{when}",
                f"{DESC_PREFIX} Big techs, chips, startups e inteligência artificial, "
                f"de segunda a sexta.")
    # A whole headline beats the brand suffix (Google appends the site name
    # itself); only a headline past TITLE_WHOLE_MAX is cut.
    head = heads[0]
    if len(head) + len(SUFFIX) <= TITLE_MAX:
        seo_title = head + SUFFIX
    elif len(head) <= TITLE_WHOLE_MAX:
        seo_title = head
    else:
        seo_title = cut(head, TITLE_MAX)
        if seo_title.rfind(", ") >= 20:  # end on a clause
            seo_title = seo_title[:seo_title.rfind(", ")]

    lead = f"{DESC_PREFIX} Nesta edição: "
    room = DESC_MAX - len(lead) - 1  # the closing period
    body = ""
    for h in heads:
        sep = (" " if body.endswith(("?", "!")) else "; ") if body else ""
        if len(body) + len(sep) + len(h) <= room:
            body += sep + h
            continue
        left = room - len(body) - len(sep)  # the period's slot takes the "…"
        part = cut(h, left) if left >= 15 else ""
        if len(part) >= 15:
            body += sep + part + "…"
        break
    return seo_title, f"{lead}{body}" + ("" if body.endswith(("…", "?", "!")) else ".")


# ---------------------------------------------------------------- sync

def archive(host):
    posts, cursor = [], None
    while True:
        url = f"https://{host}/api/v1/archive?sort=new&limit=25"
        if cursor:
            url += "&cursor=" + urllib.parse.quote(cursor)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        d = json.loads(urllib.request.urlopen(req).read().decode("utf-8"))
        posts += d["posts"]
        cursor = d.get("nextCursor")
        if not cursor or not d["posts"]:
            return posts
        time.sleep(1)


def changes(post):
    """The fields to PUT on this post, {} when nothing to do."""
    if "Bem-vindo(a)" not in (post.get("title") or ""):
        return {}
    want = seo_fields(post["title"], post.get("subtitle"), post.get("post_date"))
    ours_desc = (post.get("search_engine_description") or "").startswith(DESC_PREFIX)
    ours = {"search_engine_description": ours_desc,
            "search_engine_title": ours_desc or (post.get("search_engine_title") or "").endswith(SUFFIX)}
    out = {}
    for key, value in zip(("search_engine_title", "search_engine_description"), want):
        have = post.get(key)
        if have != value and (not have or ours[key]):
            out[key] = value
    return out


def cmd_sync(args):
    from substack_mirror import get_draft, load_creds, put_draft
    sid, host = load_creds()
    posts = archive(host)
    if args.id:
        posts = [p for p in posts if str(p["id"]) in args.id]
    n = 0
    for p in posts:
        if not changes(p):
            continue
        # The public archive can be minutes stale: decide on the live post.
        live = get_draft(host, sid, p["id"])
        time.sleep(args.sleep)
        ch = changes(dict(p, **{k: live.get(k) for k in (
            "title", "subtitle", "search_engine_title", "search_engine_description")}))
        if not ch:
            continue
        n += 1
        print(f"{p['post_date'][:10]} {p['id']} {p['title']}")
        for k, v in ch.items():
            print(f"  {k}: {live.get(k)!r} -> {v!r}")
        if args.dry_run:
            continue
        r = put_draft(host, sid, p["id"], ch)
        if any(r.get(k) != v for k, v in ch.items()):
            sys.exit(f"!! {p['id']}: server did not keep the fields")
        time.sleep(args.sleep)
    print(f"{'would update' if args.dry_run else 'updated'} {n} of {len(posts)} post(s)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sync")
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--id", nargs="+", help="only these post ids")
    s.add_argument("--sleep", type=float, default=2.0, help="seconds between writes")
    args = ap.parse_args()
    cmd_sync(args)


if __name__ == "__main__":
    main()
