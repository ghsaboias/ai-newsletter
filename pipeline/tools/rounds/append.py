"""Put the Funding Rounds section at the end of a pulled Substack mirror (substack-body.json),
and announce it just before the paywall, under the teaser, as Gui did on 2026-11-30: two
centered bold lines ("Conteúdo extra de toda segunda-feira, ao final da edição:" and
"Funding Rounds da Semana: ...") and a rule. Idempotent: an existing section (rule + heading +
its centered paragraphs) is replaced in place, and the announcement is never added twice.
usage: python3 append.py <substack-body.json> <section.json>"""
import json
import sys

HEADING = 'Funding Rounds da Semana'
TEASER_PREFIX = 'Abaixo, apenas para assinantes'
EXTRA = 'Conteúdo extra de toda segunda-feira'
ANNOUNCE = [
    {'type': 'paragraph', 'attrs': {'textAlign': 'center'}, 'content': [
        {'type': 'text', 'marks': [{'type': 'strong'}], 'text': f'{EXTRA}, ao final da edição:'}]},
    {'type': 'paragraph', 'attrs': {'textAlign': 'center'}, 'content': [
        {'type': 'text', 'marks': [{'type': 'strong'}], 'text': f'{HEADING}:'},
        {'type': 'text', 'text': ' todos os funding rounds que aconteceram no mundo na última semana.'}]},
    {'type': 'horizontal_rule'},
]


def txt(n):
    if n.get('type') == 'text':
        return n.get('text', '')
    return ''.join(txt(x) for x in n.get('content', []) or [])


mirror_path, section_path = sys.argv[1], sys.argv[2]
mirror = json.load(open(mirror_path))
section = json.load(open(section_path))
body = mirror['body']
doc = json.loads(body) if isinstance(body, str) else body
content = doc['content']

heads = [i for i, n in enumerate(content) if n['type'] == 'heading' and txt(n).strip() == HEADING]
if heads:
    start = heads[0] - 1 if heads[0] > 0 and content[heads[0] - 1]['type'] == 'horizontal_rule' else heads[0]
    end = heads[0] + 1
    while end < len(content) and content[end]['type'] == 'paragraph' and (content[end].get('attrs') or {}).get('textAlign') == 'center':
        end += 1
    content[start:end] = section
    print(f'replaced nodes {start}..{end - 1}')
else:
    content.extend(section)
    print('appended at the end')

# the line the teaser used to carry, from before the announcement moved out of it
for n in content:
    if n['type'] == 'dynamicContent':
        for m in n.get('content', []):
            for q in m.get('content', []):
                if q['type'] == 'blockquote' and txt(q).strip().startswith(TEASER_PREFIX):
                    q['content'] = [p for p in q['content'] if not txt(p).strip().startswith(HEADING)]

pw = next((i for i, n in enumerate(content) if n['type'] == 'paywall'), None)
if pw is None:
    print('announcement: no paywall in the draft, not added')
else:
    old = [i for i in range(pw) if content[i]['type'] == 'paragraph'
           and txt(content[i]).strip().startswith((EXTRA, f'{HEADING}:'))]
    if old and old[-1] + 1 < pw and content[old[-1] + 1]['type'] == 'horizontal_rule':
        old.append(old[-1] + 1)
    for i in reversed(old):
        del content[i]
    pw -= len(old)
    content[pw:pw] = ANNOUNCE
    print(f'announcement: before the paywall (node {pw}), replaced {len(old)} old node(s)')

mirror['body'] = json.dumps(doc, ensure_ascii=False) if isinstance(body, str) else doc
json.dump(mirror, open(mirror_path, 'w'), ensure_ascii=False, indent=1)
print(f'{len(content)} nodes, section {len(section)} nodes')
