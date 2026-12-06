"""Build a spoken transcript of the Hinge Care Program from program-38d69f61/index.html.

Order: welcome, then each section once (all lessons used by any arthritis type,
each lesson read once), then the closing. Video links are left out.
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
html = (ROOT / 'program-38d69f61' / 'index.html').read_text()


def grab(name):
    i = html.find(name) + len(name)
    return json.JSONDecoder().raw_decode(html[i:].lstrip())[0]


CN = grab('const CN=')
L = CN['lessons']


def spoken(text):
    out = []
    for line in text.split('\n'):
        s = line.strip()
        if not s:
            continue
        if s.startswith('#'):
            s = s.lstrip('#').strip()
            out.append('\n' + s.rstrip('.:') + '.')
            continue
        s = re.sub(r'^[-*•]\s*', '', s)
        s = re.sub(r'^\d+[.)]\s*', '', s)
        s = s.replace('**', '').replace('*', '')
        if s and s[-1] not in '.!?:"”)':
            s += '.'
        out.append(s)
    return '\n'.join(out).strip()


# section order across every arthritis type
order, seen_sec = [], set()
for secs in CN['tracks'].values():
    for s in secs:
        if s['key'] not in seen_sec:
            seen_sec.add(s['key'])
            name = 'Your kind of arthritis' if s['key'] == 'kind' else s['name']
            order.append((s['key'], name))

ids_by_sec = {k: [] for k, _ in order}
for secs in CN['tracks'].values():
    for s in secs:
        for i in s['ids']:
            if i not in ids_by_sec[s['key']]:
                ids_by_sec[s['key']].append(i)

used, parts, chapters = set(), [], []
w = CN['welcome']
parts.append('The Hinge Care Program. Read by Andre.\n\n' + w['title'] + '.\n\n'
             + spoken(w.get('open', '')) + '\n\n' + spoken(w.get('body', '')))
chapters.append({'title': w['title'], 'text': parts[-1]})

for key, name in order:
    sec_text = []
    for i in ids_by_sec[key]:
        if i in used or i not in L:
            continue
        used.add(i)
        les = L[i]
        t = les['title'] + '.\n\n' + spoken(les.get('open', '')) + '\n\n' + spoken(les.get('body', ''))
        if les.get('try'):
            t += '\n\nYour small step for today. ' + spoken(les['try'])
        sec_text.append(t)
    if sec_text:
        block = 'Section: ' + name + '.\n\n' + '\n\n'.join(sec_text)
        parts.append(block)
        chapters.append({'title': name, 'text': block})

g = CN.get('grad', {})
if g:
    parts.append(g['title'] + '\n\n' + spoken(g.get('body', ''))
                 + '\n\nThank you for listening. Take it one small step at a time.')
    chapters.append({'title': g['title'], 'text': parts[-1]})

FIX = [
    ("You only have to open this page, and you've done that.", "You only have to press play, and you've done that."),
    ("Read a lesson, press Mark as completed at the bottom, and the next one opens.", "In the app, you mark each lesson done and the next one opens."),
    ("If reading is tiring, press the play button at the top of any lesson and it will be read out loud.", "If reading is tiring, this recording is here for you, and you can listen any time."),
    ("Pick yours in the box below, and the Program shows you its own lessons", "Pick yours in the Program app, and it shows you its own lessons"),
    ('Pick "not sure" below.', 'Pick "not sure" in the app.'),
    ("Pick your kind of arthritis in the box below.", "Open the Program app and pick your kind of arthritis."),
]
for a, b in FIX:
    parts = [x.replace(a, b) for x in parts]
    for c in chapters:
        c['text'] = c['text'].replace(a, b)

out = ROOT / 'tools' / 'audio'
(out / 'program.txt').write_text('\n\n\n'.join(parts) + '\n')
(out / 'program_chapters.json').write_text(json.dumps(chapters, ensure_ascii=False, indent=1))
missing = [k for k in L if k not in used]
print(len(used), 'lessons;', sum(len(c['text']) for c in chapters), 'chars; not in any track:', missing)
