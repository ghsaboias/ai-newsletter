# Newsletter Platform

Multi-topic newsletter engine. Same pipeline, different configs. LLM handles facts, recency, accuracy. Human handles taste, writing, relevance. Learnings feed back into the agents/prompts so future generations need fewer corrections.

## Architecture

```
newsletters/
  ai/                          # AI & Tech newsletter (default)
    config.sh                  # clusters, byline, tools, title prefix
    prompts/RESEARCH.md        # research brief (injected into the researcher agents)
    edits/<date>.md            # raw log of the review's edits, pushed → sent (edit-log.py)
  ma/                          # M&A newsletter (dormant)
.claude/agents/                # the in-session pipeline:
                               #   researcher-{ai,hw,world}, recall-triage, generator,
                               #   extract, paywall-teaser, repetition-checker, fact-verifier,
                               #   insertion-designer
                               # FLAT — one .md per agent, no subdirs. Claude Code scans
                               # this dir RECURSIVELY, so a copy in _backup/ or old/ also
                               # registers under the same `name:` and can win the collision:
                               # the run silently uses the stale definition. Backup is git.
pipeline/                      # topic-agnostic helpers the agents call
  _lib.sh                      # loads topic config, shared utilities
  ingest.sh / rewrite-links.sh / substack-preview.sh
  tools/                       # dedup-research.py, check-links.py, substack_post.py, …
  output/<topic>/YYYY-MM-DD/   # namespaced by topic
```

Skills, all in-repo (`.claude/skills/`): `newsletter-draft`, `newsletter-research`, `newsletter-images`, `newsletter-recs`, `newsletter-insertion`, `chart-post` (plus `sbq`, `sstats`). The full research → edition pipeline is self-contained in the repo — `newsletter-draft` dispatches `newsletter-research`, which spawns the in-repo `researcher-{ai,hw,world}` agents and `pipeline/tools/dedup-research.py`.
All scripts default to topic `ai`. Override with `PIPELINE_TOPIC=ma`.

## Pipeline

One in-session agent chain, orchestrated by the `newsletter-draft` skill (`/newsletter-draft [YYYY-MM-DD] [mini]`). No intermediate prose (`pt.md`); the product is a three-tier edition (**Grandes** / **Médias** / **Leia também**).

1. **research** — `newsletter-research` skill spawns 3 de-conflicted cluster researchers (ai / hw / world) + dedup, then the **recall check** (`pipeline/tools/recall-check.py` + `recall-triage` agent: the window's most-covered stories in DJ's own news and on Techmeme that the researchers didn't keep get added or rejected with a reason) → `research.json`. Each story is written from its primary source, the document the event left (release, filing, paper, ruling), carried in the story's `primary_source` in the platform's shape
2. **edition** — `generator` agent writes the tiered edition straight from `research.json` → `edition.md`. Its style reference is the previous editions **as sent**: `pipeline/tools/prev-editions.py` pulls each post back from Substack (`edition-published.md`), so edits made in the editor carry into the next run
3. **checks + link + paywall + push** — `extract` ∥ `paywall-teaser` ∥ `repetition-checker` ∥ `fact-verifier` → `ingest --execute` (creates each DJ page with the story's `primary_source` after the platform's checks; a failed entry is dropped, the story stays) → **every finding fixed in `edition.md`** → `rewrite-links` → `substack-preview.sh` pushes **one** DJ-linked, paywalled Substack draft
4. **complete the draft** (serial, each edits the live draft) — `newsletter-images auto` (all picks approved) → `newsletter-recs` → `newsletter-insertion` (the day's partner ad from the comercial CRM, in a free-only block right above the paywall teaser, which stays; creates the model via `insertion-designer` when the Cliente has none) → reply with the draft URL

The artifact is a complete Substack draft: DJ-linked, paywalled, with images, recs and the day's insertion. "Run newsletter draft" is the whole daily job.

Partner insertions: source = the comercial CRM (`~/comercial`, https://dj-comercial.vercel.app/entregas), `deal_deliveries` rows with format `newsletter` and `due_date` = the edition date; the Cliente is the deal's company name. The GitHub board (Project #5) went out of use on 04/11/2026. Model = Substack post template, mapped by Cliente in `newsletters/ai/insertions/registry.json`. Tools: `pipeline/tools/insertions.py` (list/insert), `insertion_model.py` (spec → template), `render-banner.sh` (2544×624 PNG, 4×).

**Human review happens in the Substack editor** — approving/adjusting tiering, swapping images/video by hand. After the first push the Substack draft is source of truth; the skill never re-pushes. **Read memory first**: `~/.claude/projects/<project-dir>/memory/`, where the project dir is this checkout's path with slashes turned into dashes (`-Users-guilherme-ai-newsletter` on the Mac, `-home-guilhermesaboia-ai-newsletter` on the Pi)

## Editorial Principles

1. **Freshness honesty** — never imply simultaneity between stories from different dates. Use "Separadamente" or acknowledge timing explicitly.
2. **No political editorializing** — don't frame political positions as deficiencies, and don't label a party, a government or a territory by ideology or legitimacy ("extrema direita", "anexadas ilegalmente"): name it. Present facts neutrally.
3. **Explain what this reader doesn't know** — a term the reader of tech and business news wouldn't know gets a short explainer on first use (CoWoS, *ransomware*); one they know doesn't (*token*, GW, AWS). Technical terms like "yield" need plain-language rewrites.
4. **Clarity of reference** — vague terms need specifics ("plataformas" → "redes sociais"). Pronouns and verbs must be unambiguous about who does what to whom.
5. **Say what the company does** — don't assume the reader knows. One clause is enough.

## Adding a New Topic

1. `cp -r newsletters/ai newsletters/<topic>`
2. Edit `config.sh`: clusters, byline, title prefix, allowed tools, pre-research command
3. Edit `prompts/RESEARCH.md`: domain, voice, structure
4. Run the draft via the skill with `PIPELINE_TOPIC=<topic>`

## Posts (charts for Substack/social)

`posts/` holds per-edition chart HTML + JSON research data. Charts promote a specific edition; data is auditable.

Pattern:
1. Research data first. Save to `posts/data/<slug>.json` with `sources` (label + url) and `notes` (what's measured vs. estimated).
2. Build chart at `posts/chart-<slug>.html`. Self-contained. Chart.js via CDN. `animation: false`, `tooltip: { enabled: false }`.
3. Portuguese titles, source line, captions.

Brand:
- 720px card, `padding: 36px 40px`, white background
- H1: Helvetica Neue, 24px, weight 700, `letter-spacing: -0.8px`
- Header: `border-bottom: 3px solid #044B2E`, title full width (`max-width: none`). Logo placement depends on the title, see Logo below
- Footer: source label left, `dailyjournal.news` right; 10px, `#999`; `border-top: 1px solid #E5E5E5`
- Palette: `#044B2E` primary, `#7DB89B` projection/forecast, `#0012bf` `#D7001E` `#E88E00` `#E4ABEB` `#ccc` for multi-series
- Legend: each item is `.legend > span { display: inline-flex; align-items: center; }`. Do NOT center the swatch with `vertical-align: middle` — that aligns to the text's x-height, not its optical center, and leaves every swatch sitting visibly low. Flex centering is the only thing that actually centers it.

Logo: `<img src="../../daily-journal-platform/public/images/logo/logo-green-horizontal.png">`. **Title fits on one line with the logo beside it → logo in the header**: `.header { display:flex; align-items:center; justify-content:space-between; gap:24px }`, `.header .logo { height:18px; flex-shrink:0 }` (right-aligned, vertically centered on the title). **Title would wrap with the logo there → logo goes inside the chart instead** (a header logo steals width and wraps long titles): an absolutely-positioned `.chart-logo` (height ~15px) inside the `position:relative` `.chart-container`. Default bottom-right; move it to whichever plot quadrant is empty (visual judgment after rendering — a climbing series leaves the bottom-right open; a falling/left-heavy one needs it elsewhere). Align it to the plot, don't eyeball: measure with browser-eval (`Chart.getChart('<id>').chartArea` + the container's clientWidth/Height), then for bottom-right set `right = containerW − chartArea.right` (logo's right edge meets the x-axis line's end) and `bottom = containerH − chartArea.bottom + ~12` (a gap above the axis line). Canonical asset lives in daily-journal-platform; never duplicate into ai-newsletter.

Annotations: label endpoints and milestones only, not every bar. Use a Chart.js `afterDraw` plugin to draw value labels above bars.

Two-panel pattern works for time-series: long arc (annual) on top, recent acceleration (monthly) below — different time signatures, same y-axis unit.
