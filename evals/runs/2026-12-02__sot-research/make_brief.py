import sys
src, dst, skill = sys.argv[1:4]
s = open(src, encoding='utf-8').read()

def swap(old, new):
    global s
    assert s.count(old) == 1, f'expected exactly one match for: {old[:60]!r} (found {s.count(old)})'
    s = s.replace(old, new)

swap(
 "- **Sourcing — a rehash has no primary source.** Anchor each story on a **primary source** (company/government release, filing, the principal's own post) or a **tier-1 outlet**. If the only coverage is thin aggregators or SEO trade blogs with no primary or tier-1 confirmation, treat that as a red flag the item is a rehash of old news, not a fresh event — find a primary/tier-1 source or skip it. Never let a lone aggregator write-up be the sole basis for a story.",
 "- **Sourcing — a rehash has no primary source.** If the only coverage is thin aggregators or SEO trade blogs, with no document behind it and no tier-1 confirmation, treat the item as a rehash of old news, not a fresh event: find the document or a tier-1 source, or skip it. Never let a lone aggregator write-up be the sole basis for a story.")

sot = f"""## Source of truth

Every story is about something a party did, said or published, and that act left a document: the release, the filing, the paper or model card, the ruling, the transcript, the principal's own post. Daily Journal calls it the story's **primary source**, and the page the newsletter links to is published with it. Coverage is how you find a story and judge its weight. The document is where its facts come from.

For each story on your final list (not for the candidates you drop), find that document, open it and write the key facts from what it says: its numbers, its wording, its dates. Coverage then adds what the document cannot say: reaction, context, what others found out. Where the two disagree, the document wins. If you could have written a story's facts without opening its document, this step failed.

Some facts are born in a newsroom: an exclusive built on unnamed sources, or on a document the outlet obtained and did not publish. That report is then the primary source, credited to the outlet. And some stories have no document yet: leave `primary_source` empty, say why in `primary_source_note` and keep the story on tier-1 coverage. Coverage of a document that exists elsewhere is never the primary source.

The platform defines this once, in `{skill}`: what counts in the hard cases (its opening principles and "Anti-patterns"), the entry's fields and how publishers are named ("JSON shape"). Read those parts before you start on the documents. Its Steps and Write sections drive a CLI for news already on the site; they don't apply to research, which writes to its output file and nowhere else.

Reading seven documents can crowd your context. You may hand a story's document to a sub-agent (one per story, `model: "haiku"`): give it the story, the coverage URLs and this section, and take back the `primary_source` entry and the facts with their excerpts.

## Tools
"""
swap("## Tools\n", sot)

swap(
 "| `bash` with `bird search \"query\"` |",
 "| `bash` with `hf <url> --text` | Reading a document the Exa fetch can't: the blocked hosts below, PDFs, JS-rendered pages. `--head N` caps the output. `hf <article-url> --links --offsite` lists the links an article cites, which is usually where its document is. |\n| `bash` with `bird search \"query\"` |")

swap(
 "**Do NOT fetch these domains** (blocked/paywalled — use `exa_search` snippets instead):",
 "**Do NOT fetch these domains with Exa** (blocked/paywalled — use `exa_search` snippets for coverage; when a story's document lives on one of them, read it with `hf`):")

swap(
 "4. **Fetch only where needed**: For stories where search snippets lack exact numbers or quotes, fetch the source. Most stories won't need this.",
 "4. **Go to the documents**: for each story on the list, find and open its primary source and take the facts from it (Source of truth, above). Fetch coverage only where the document leaves a gap.")

swap(
 '"excerpt": "Supporting detail from the source (search snippets are fine)"',
 '"excerpt": "The passage that supports the fact: quoted from the document when the fact comes from the primary source; a search snippet is fine for coverage"')

swap(
 '''      "category": ["technology"],''',
 '''      "primary_source": [
        {
          "url": "https://...",
          "title": "The document's own title",
          "publisher": "Who issued it",
          "summary": "Em português: o que o documento diz, com os números dele",
          "type": "press_release",
          "published_on": "YYYY-MM-DD"
        }
      ],
      "category": ["technology"],''')

swap(
 "Optional `scheduled_at` (ISO 8601 with offset) for an agenda story that hasn't happened yet.",
 "Optional `scheduled_at` (ISO 8601 with offset) for an agenda story that hasn't happened yet. `primary_source`: the story's document or documents in the platform's shape, usually one, ordered by primacy. Its `summary` is in Brazilian Portuguese, in the document's voice, and opens with the figures the story stands on, because the site keeps the first 600 characters as checked facts whenever it regenerates the page. `type` and `publisher` as the skill defines them, `published_on` read from the document, and each entry's URL also listed in `sources`. `primary_source_note`: only when `primary_source` is empty, why.")

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
