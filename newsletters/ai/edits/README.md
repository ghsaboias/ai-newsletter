# Edit log

One file per edition: what changed between the text the pipeline pushed to the
Substack draft and the post as it was sent. It is the record of the human review,
kept raw so the reasons can be worked out later from the changes themselves. The
log states what changed and where; it never says why.

Written by `pipeline/tools/edit-log.py` (see its docstring for options). The daily
`newsletter-draft` run logs every sent edition that has no log yet.

## Header

- `pushed` / `sent`: when the draft was created and when the post went out (BRT)
- `era`: what produced the pushed text; `generator`: the last commit to the
  generator prompt before the push
- `before`: which local file stands for the pushed text. Some review sessions
  copied the editor's changes back into `edition-final.md` after the push; then
  `edition.md` is used, and the line says so
- `teaser`: present when the paywall teasers weren't compared (until 2026-12-01
  the partner insertion took their place on insertion days)
- `Messages to Claude ...`: the messages sent, verbatim, to the sessions that made
  any `(via Claude)` edit, between push and send

## Lines

Changes are grouped under the story they belong to:
`## <headline or bullet label>  [tier · section]`, and, inside a Grande, `[<bullet label>]`.

```
REMOVED "X"                      words cut from a sentence
  from: "<the sentence as pushed>"
ADDED "X"                        words added to a sentence
  in: "<the sentence as sent>"
CHANGED "X" -> "Y"               words replaced
  in: "<the sentence as pushed>"
  before: / after:               when one sentence has several kinds of change
REMOVED sentence "..."           a whole sentence cut
ADDED sentence "..."             a whole sentence added
CHANGED sentence                 a sentence reworked too much for word-level ops
REWRITTEN                        a paragraph reworked as a whole (before/after)
LABEL CHANGED "A." -> "B."       the bold label of a bullet
BULLET REMOVED / BULLET ADDED    a bullet of a Grande
STORY REMOVED / STORY ADDED      a Grande, a Médias item or a Leia também item
STORY MOVED médias -> grandes    a change of tier (full text before and after)
MOVED section "A" -> "B"         a Médias item moved to another section
SECTION RENAMED / SECTIONS CHANGED / GRANDES REORDERED
SUBTITLE CHANGED / TITLE CHANGED
TEASER REMOVED / TEASER ADDED    paywall teasers, under `## Teaser`
NO CHANGES
```

Ignored: link targets and where a link starts and ends, curly vs straight quotes,
whitespace, italics in the subtitle (the Substack subtitle field is plain text).

## Who made the edit

Untagged edits were made by hand in the Substack editor. A tag means Claude wrote
the text in a session between push and send, usually on a request in Slack:

- `(via Claude)`: a single Claude edit holds both the pushed text and the sent text
- `(via Claude?)`: a Claude edit holds only the sent text. Claude may have carried
  over an edit already made in the editor when it rewrote the paragraph. The tag is
  left off when that text was already in a message sent to Claude before the edit

Only sessions on the machine that ran the log are read (plus `--sessions` dirs), so
an edit Claude made on the other machine is untagged.
