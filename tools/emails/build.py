"""Build Hingewell emails from plain source files.

Source format (src/*.txt), one email per block, blocks separated by a line '====':
    key: fg-e5
    auto: 203767797390510004      (MailerLite automation id, optional)
    step: 4                       (flow index, optional)
    group: free | notbuy | parent | book | program | challenge | club | plan
    subject: ...
    pre: ...
    label: THE JOINT RESET · READER   (optional small header)
    cover: joint-reset | habits | money | parent   (optional, shown above button)
    button: Text | https://...     (optional, repeatable; first is solid, second outline)
    lead: If you'd like to see what's in it:   (optional line above the button)
    ---
    Hi {$name|default('there')},

    Paragraph...

    - bullet
    - bullet

Writes out/<key>.html and out/<key>.txt and prints a check report.
"""
import html, re, sys, json, pathlib

ROOT = pathlib.Path(__file__).parent
SITE = 'https://hingewellco.com'
HERO = {
    'free': ('hero-free.jpg', 'A woman in a green fleece out on a morning walk', '#195760'),
    'notbuy': ('hero-notbuy.jpg', 'A smiling woman with long silver hair', '#914B31'),
    'parent': ('hero-parent.jpg', 'An older couple smiling together', '#3C5C48'),
    'challenge': ('hero-challenge.jpg', 'A man on a kitchen chair lifting one leg in a slow stretch', '#223E69'),
    'club': ('hero-club.jpg', 'Two hands wrapped around a warm mug of ginger tea', '#8B714C'),
    'book': ('hero-book.jpg', 'A cozy armchair with a blanket, a lamp and an open notebook', '#D2CBBB'),
    'program': ('hero-program.jpg', 'An older couple on a leafy path, and walking shoes by an open door', '#4E2343'),
    'plan': ('hero-plan.jpg', 'A couple walking a country path, and morning light through a window', '#245281'),
}
REASON = {
    'free': "You're receiving this because you asked for the free book at Hingewell.",
    'notbuy': "You're receiving this because you asked for a free book at Hingewell.",
    'parent': "You're receiving this because you asked for a free book at Hingewell.",
    'challenge': "You're receiving this because you joined the free Easier Mornings challenge at Hingewell.",
    'book': "You're receiving this because you bought The Joint Reset from Hingewell.",
    'program': "You're receiving this because you joined the Hingewell Program.",
    'club': "You're receiving this because you're a member of the Hingewell Club.",
    'plan': "You're receiving this because you bought a Personal Joint Plan from Hingewell.",
}
COVER = {
    'joint-reset': ('cover-joint-reset-green.png', 'Cover of The Joint Reset'),
    'habits': ('cover-habits.jpg', 'Cover of 7 Bad Habits for Arthritis'),
    'money': ('cover-money.jpg', 'Cover of 7 Things Not to Buy for Arthritis'),
    'parent': ('cover-parent.jpg', 'Cover of 7 Well-Meant Mistakes with a Parent Who Has Arthritis'),
}
DISCLAIMER = 'This is general information, not personal medical advice. Check with your doctor before you try anything new.'
P = 'font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px'


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return t


def parse(path):
    out = []
    for block in path.read_text().split('\n====\n'):
        if not block.strip():
            continue
        head, _, body = block.partition('\n---\n')
        e = {'buttons': [], 'file': path.name}
        for line in head.strip().splitlines():
            if not line.strip() or line.startswith('#'):
                continue
            k, _, v = line.partition(':')
            k, v = k.strip(), v.strip()
            if k == 'button':
                txt, _, url = v.partition('|')
                e['buttons'].append((txt.strip(), url.strip()))
            else:
                e[k] = v
        e['body'] = body.strip()
        out.append(e)
    return out


def paras(body):
    blocks = [b.strip('\n') for b in re.split(r'\n\s*\n', body) if b.strip()]
    res = []
    for b in blocks:
        lines = b.splitlines()
        if all(l.startswith('- ') for l in lines):
            res.append(('ul', [l[2:] for l in lines]))
        else:
            res.append(('p', ' '.join(l.strip() for l in lines)))
    return res


def render(e):
    hf, alt, bg = HERO[e['group']]
    ps = paras(e['body'])
    h = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">',
         f'<style>.p{{{P}}}.li{{margin:0 0 10px}}</style></head><body style="margin:0;padding:0;background:#FFFFFF">',
         f'<div style="display:none;max-height:0;overflow:hidden;opacity:0">{inline(e.get("pre",""))}</div>',
         f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:0;background:{bg}"><img src="{SITE}/images/email/{hf}" width="600" alt="{alt}" style="display:block;width:100%;max-width:1200px;height:auto;border:0;margin:0 auto"></td></tr></table>',
         '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:28px 22px 34px"><table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px"><tr><td>']
    if e.get('label'):
        h.append(f'<p style="font:bold 14px/20px Arial,Helvetica,sans-serif;color:#0B3B44;letter-spacing:1px;margin:0 0 18px">{inline(e["label"])}</p>')
    sign = None
    for kind, val in ps:
        if kind == 'ul':
            h.append('<ul style="font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px;padding-left:24px">' + ''.join(f'<li style="margin:0 0 10px">{inline(x)}</li>' for x in val) + '</ul>')
        elif val == 'Andre':
            sign = True
            h.append('<p style="font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 4px">Andre</p>')
            h.append(f'<img src="{SITE}/images/email/signature-andre.png" width="170" alt="Andre" style="display:block;width:170px;height:auto;margin:0 0 26px">')
        else:
            h.append(f'<p class="p">{inline(val)}</p>')
    if e['buttons'] or e.get('cover') or e.get('lead'):
        h.append('<div style="border-top:1px solid #E3E3E3;margin:6px 0 22px"></div>')
    if e.get('lead'):
        h.append(f'<p style="font:16px/26px Arial,Helvetica,sans-serif;color:#444;margin:0 0 14px">{inline(e["lead"])}</p>')
    if e.get('cover'):
        cf, calt = COVER[e['cover']]
        h.append(f'<p style="margin:4px 0 16px"><img src="{SITE}/images/{cf}" width="170" alt="{calt}" style="display:block;width:170px;height:auto;border-radius:4px 8px 8px 4px;border:1px solid #D0D0D0"></p>')
    for i, (txt, url) in enumerate(e['buttons']):
        if i == 0:
            h.append(f'<p style="margin:6px 0 26px"><a href="{url}" style="display:inline-block;background:#1E6670;color:#fff;font:bold 18px Arial,Helvetica,sans-serif;text-decoration:none;padding:15px 28px;border-radius:999px">{inline(txt)}</a></p>')
        else:
            h.append(f'<p style="margin:-12px 0 26px"><a href="{url}" style="display:inline-block;background:#FFFFFF;color:#1E6670;font:bold 18px Arial,Helvetica,sans-serif;text-decoration:none;padding:13px 26px;border-radius:999px;border:2px solid #1E6670">{inline(txt)}</a></p>')
    h.append(f'<p style="font:13px/20px Arial,Helvetica,sans-serif;color:#555;margin:0;text-align:center">{DISCLAIMER}<br><br>{REASON[e["group"]]}<br><a href="{{$unsubscribe}}" style="color:#555">Unsubscribe</a></p>')
    h.append('</td></tr></table></td></tr></table></body></html>')
    # plain text
    t = []
    for kind, val in ps:
        if kind == 'ul':
            t.append('\n'.join('- ' + re.sub(r'\*\*', '', x) for x in val))
        else:
            t.append(re.sub(r'\*\*', '', val))
    for txt, url in e['buttons']:
        t.append(f'{txt.replace(" · ", " (").rstrip()}{")" if " · " in txt else ""}: {url}')
    t.append('Unsubscribe: {$unsubscribe}')
    full = '\n\n'.join(t)
    # MailerLite caps plain text at 1000 characters: keep whole paragraphs in order,
    # then point to the web version.
    tail = []
    for txt, url in e['buttons']:
        tail.append(f'{txt.replace("🎧 ", "").replace(" · ", " (").rstrip()}{")" if " · " in txt else ""}: {url}')
    tail.append('Unsubscribe: {$unsubscribe}')
    body = [re.sub(r'\*\*', '', v) if k == 'p' else '\n'.join('- ' + re.sub(r'\*\*', '', x) for x in v) for k, v in ps]
    short = '\n\n'.join(body + tail)
    if len(short) > 990:
        keep = []
        more = 'Read the full email: {$url}'
        sig = 'Andre'
        budget = 990 - len('\n\n'.join([more, sig] + tail)) - 4
        for b in body:
            if b == 'Andre':
                continue
            if len('\n\n'.join(keep + [b])) > budget:
                break
            keep.append(b)
        short = '\n\n'.join(keep + [more, sig] + tail)
    e['plain_short'] = short
    return ''.join(h), full, sign


BANNED = [r'—', r'\bgentle\b', r'\bcure[sd]?\b', r'P\.S\.', r'\bunlock', r'\bjourney\b', r'\bdelve', r'\bseamless',
          r'\bempower', r'\bgame-changer', r'\belevate', r"isn't about", r'\bnot just\b', r"It's not\b", r'\bnot one more\b',
          r'move, eat, rest and live', r'stays one bad day', r'\bcalm voice\b', r'10 minutes at a time', r'15 minutes to read',
          r'reply "got it"', r'checked against the research', r'Hinge Care', r'myhingecare']


def check(e, txt):
    probs = []
    full = e.get('subject', '') + '\n' + e.get('pre', '') + '\n' + txt
    for b in BANNED:
        for m in re.finditer(b, full, flags=re.I):
            probs.append(f'banned "{m.group(0)}"')
    if len(e.get('subject', '')) > 55:
        probs.append(f'subject {len(e["subject"])} chars')
    if 'Andre' not in txt:
        probs.append('no sign-off')
    words = len(re.findall(r"\b\w+\b", e['body']))
    return probs, words


def main(files):
    outdir = ROOT / 'out'
    outdir.mkdir(exist_ok=True)
    allm = []
    for f in files:
        for e in parse(pathlib.Path(f)):
            htm, txt, _ = render(e)
            (outdir / f'{e["key"]}.html').write_text(htm)
            (outdir / f'{e["key"]}.txt').write_text(e['plain_short'])
            probs, words = check(e, txt)
            allm.append({k: e.get(k) for k in ('key', 'auto', 'step', 'group', 'subject', 'pre')} | {'words': words})
            flag = ('  !! ' + '; '.join(probs)) if probs else ''
            print(f'{e["key"]:<10} {words:>4}w  {e.get("subject","")}{flag}')
    (outdir / 'manifest.json').write_text(json.dumps(allm, indent=1))


if __name__ == '__main__':
    main(sys.argv[1:] or sorted(str(p) for p in (ROOT / 'src').glob('*.txt')))
