#!/usr/bin/env python3
"""Build the Hingewell TEST SITE at /test-site/ from the live pages (Dec 14, 2026).

    python3 tools/test-site/build.py

Copies every top-level page into test-site/, points shared files (images, scripts, other folders) back at the live
paths, keeps local copies of hc.css and fixes.css, adds noindex, the test banner, test.css and test.js, then adds
the section 1 test pieces to the homepage and the night-pain article. Nothing outside test-site/ changes.
Re-run after live pages change so the test copy stays current.
"""
import re, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / 'test-site'
LOCAL = {'hc.css', 'fixes.css'}
SKIP_PREFIX = ('http:', 'https:', '/', '#', 'mailto:', 'tel:', 'data:', 'javascript:', '{', '$', "'")


def fix_ref(v):
    v = v.strip()
    if not v or v.startswith(SKIP_PREFIX):
        return v
    base = re.split(r'[?#]', v)[0]
    if base.endswith('.html') or base in LOCAL:
        return v
    return '/' + v.lstrip('./')


def fix_srcset(v):
    return ', '.join(' '.join([fix_ref(p.split()[0])] + p.split()[1:]) for p in v.split(',') if p.strip())


def rewrite(html):
    html = re.sub(r'(\s(?:href|src|poster|data-src))="([^"]*)"', lambda m: f'{m.group(1)}="{fix_ref(m.group(2))}"', html)
    html = re.sub(r'(\s(?:srcset|data-srcset))="([^"]*)"', lambda m: f'{m.group(1)}="{fix_srcset(m.group(2))}"', html)
    html = re.sub(r"url\((['\"]?)(?!data:|https?:|/|#)([^)'\"]+)\1\)", lambda m: f"url({m.group(1)}/{m.group(2)}{m.group(1)})", html)
    html = re.sub(r'<meta name="robots"[^>]*>', '', html)
    html = html.replace('href="/"', 'href="index.html"')
    html = re.sub(r'href="/([a-z0-9-]+\.html)([#?][^"]*)?"', lambda m: f'href="{m.group(1)}{m.group(2) or ""}"', html)
    head = ('<meta name="robots" content="noindex,nofollow">'
            '<link rel="stylesheet" href="test.css?v=3"><script src="test.js?v=3"></script>')
    return html.replace('</head>', head + '</head>', 1)


def floor_rules(css):
    sels = set()
    for m in re.finditer(r'([^{}]+)\{[^{}]*font-size:\s*1[0-6]px', css):
        sel = m.group(1).strip()
        if sel.startswith('@') or not sel:
            continue
        for s in sel.split(','):
            s = s.strip()
            if s and not s.startswith(('from', 'to', '@')) and '%' not in s:
                sels.add(s)
    return '\n/* generated: text floor */\n' + ''.join(f'html.t-floor {s}{{font-size:17px!important}}\n' for s in sorted(sels))


POSTER = '''<section class="poster" aria-label="Welcome"><div class="dots" aria-hidden="true"></div>
<span class="crn tl" aria-hidden="true">Hingewell Co &middot; No. 01</span><span class="crn tr" aria-hidden="true">The mornings issue</span>
<span class="crn bl" aria-hidden="true">Free book inside</span><span class="crn br" aria-hidden="true">www.hingewellco.com</span>
<div class="w"><div><span class="kicker">For stiff joints and sleepless nights</span>
<h1>Stiff mornings don't have to <em>win</em>.</h1>
<p class="lede">Straight answers about what helps sore joints, and a short daily plan you can follow at home, even from a chair. No gym, and no more guessing.</p>
<div class="btns"><a class="b b1" href="guide.html">Get the free book</a><a class="b b3" href="#shop">See prices</a></div>
<p class="trust">Free to start. 30-day money-back promise on anything you buy.</p></div>
<div class="fig"><img class="sil" src="img/couple-sil.webp" alt="" width="1147" height="1100"><img src="img/couple-halftone.webp" alt="A smiling older couple, printed in teal dots" width="1147" height="1100"></div>
</div></section>
'''

MOVES = [("Seated marching", "Lift one knee a few inches, lower it, then the other. It warms up the hips and knees.", "30 seconds"),
         ("Knee straightening", "Straighten one leg until it's level with the chair, hold for a breath, then lower it slowly.", "5 each side"),
         ("Ankle circles", "Lift one foot a little and draw slow circles. Then switch feet.", "5 each way"),
         ("Shoulder rolls", "Roll both shoulders up, back and down. Then go the other way.", "5 back, 5 forward"),
         ("Open and close", "Make a soft fist, then spread your fingers wide. It's good for stiff fingers.", "10 slow reps"),
         ("Sit to stand", "Scoot forward, lean over your feet, stand using your legs, and sit back down slowly.", "3 to start")]


def slide(n, cls, inner):
    return (f'<div class="sl {cls}" role="group" aria-roledescription="slide" aria-label="{n} of 10">'
            f'<span class="pg" aria-hidden="true">{n} / 10</span>{inner}'
            '<span class="mk" aria-hidden="true"><span>Hingewell Co</span><span>hingewellco.com</span></span></div>')


def carousel():
    s = [slide(1, 'cover', '<div class="big">5 min.</div><h3>One chair, six gentle moves.</h3><p>For stiff joints, done sitting down.</p>'),
         slide(2, 'stake', "<h3>Some activity is better than none.</h3><p>The CDC says that if you haven't been active, 3 to 5 minutes twice a day is a fine place to start.</p>")]
    for i, (t, d, c) in enumerate(MOVES):
        s.append(slide(i + 3, '', f'<div class="big">0{i + 1}</div><h3>{t}</h3><p>{d}</p><span class="tm">{c}</span>'))
    rec = ''.join(f'<li>{t}, {c}</li>' for t, _, c in MOVES)
    s.append(slide(9, 'recap', f'<h3>The whole routine on one card</h3><ol>{rec}</ol><p style="margin-top:10px;font-size:17px">Sit near the front of a firm chair with no wheels. Stop anything that causes sharp pain.</p>'))
    s.append(slide(10, 'cta', '<h3>Want an easy swap for each stiff habit?</h3><p>The free book shows seven habits that keep joints stiff, each with a small fix. Most cost nothing.</p><a class="b" href="guide.html">Get the free book</a>'))
    return ('<section class="s carousel" aria-label="Five minutes, one chair"><div class="w"><div class="head"><div>'
            '<h2>Five minutes, one chair.</h2><p>Swipe through a gentle routine you can do sitting down.</p></div>'
            '<div class="cv-nav"><button type="button" data-d="0" aria-label="Previous slide">&larr;</button>'
            '<button type="button" data-d="1" aria-label="Next slide">&rarr;</button></div></div>'
            f'<div class="cv" tabindex="0" aria-label="Slides, scroll sideways">{"".join(s)}</div>'
            '<p class="cv-src">The moves come from our guide to <a href="gentle-exercises-for-arthritis-seniors.html">gentle exercises for arthritis</a>. '
            'The advice on how much to do comes from the CDC.</p></div></section>\n')


HERO3D = """<section class="h3d" aria-label="Welcome"><div class="h3d-back" aria-hidden="true"></div><div class="h3d-grain" aria-hidden="true"></div>
<div class="h3d-word" aria-hidden="true">mornings</div>
<div class="w"><div class="h3d-copy"><h1>Stiff mornings and sleepless nights aren't something you just have to live with.</h1>
<p class="lede">Hingewell gives you straight answers about what helps sore joints, and a short daily plan you can follow at home, even from a chair. No gym, and no more guessing.</p>
<div class="btns"><a class="b b1" href="guide.html">Get the free book</a><a class="b b3" href="#shop">See prices</a></div>
<p class="trust">Free to start. 30-day money-back promise on anything you buy. <a href="refund.html">Refund policy</a></p></div>
<div class="h3d-stage"><img class="h3d-subj" src="img/hero-couple-cut.webp" alt="A smiling older couple, close together" width="836" height="797"></div></div></section>
<script type="module" src="fx/hero3d.js?v=3"></script>
"""


STRIPES = '<div class="stripes" aria-hidden="true"><img src="art/stripes.svg" alt="" width="1600" height="380"></div>\n'

INSIDE = '''<section class="s inside" aria-label="Inside the Program"><div class="w">
<div><h2>What the Program looks like inside</h2>
<p>Each day there's one small step, with every move talked through so you know you're doing it right. Next to the lessons sits a toolkit for the harder days.</p>
<p><a class="b b1" href="course-info.html">See the Program</a></p>
<p class="note">This is a simplified picture of the Program, not a screenshot.</p></div>
<div class="swiss"><img src="/images/px-woman-823560.jpg" alt="A smiling woman with long gray hair" width="640" height="480">
<div class="hot"><div class="phone" role="img" aria-label="Simplified picture of a Program screen"><div class="scr">
<div class="pt1">One small step a day.</div>
<div class="pcard"><div class="plab">Your plan</div><div class="pbar"></div><div class="pbar short"></div></div>
<div class="pcard"><div class="plab">Up next</div><div class="pbar"></div><div class="pbar short"></div></div>
<div class="pcard"><div class="plab">Your toolkit</div><span class="pchip">My pain log</span><span class="pchip">My flare-up plan</span><span class="pchip">Questions for my doctor</span></div>
<div class="pgo">Start today's step</div></div></div></div></div>
</div></section>
'''

KEYWORD = '''<section class="kw" aria-label="On Instagram"><div class="w"><b>MORNINGS</b>
<p>On Instagram? Comment the word MORNINGS under any of <a href="https://www.instagram.com/hingewell">our posts</a> and we'll reply with the free book.</p></div></section>
'''


def homepage(h):
    i = h.find('<section class="hero full">')
    h = h[:i] + POSTER + h[i:]
    h = h.replace('</body>', '<script type="module" src="fx/hero3d.js?v=3"></script></body>', 1)
    j = h.find('<section class="s alt">')          # after the first story section
    h = h[:j] + carousel() + h[j:]
    k = h.find('<section class="s alt" id="shop">')
    h = h[:k] + STRIPES + h[k:]
    m = h.find('</section>', k) + len('</section>')
    h = h[:m] + '\n' + INSIDE + h[m:]
    f = h.find('<section class="finale reveal">')
    return h[:f] + KEYWORD + h[f:]


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for d in ('fonts', 'img', 'art', 'fx'):
        shutil.copytree(HERE / d, OUT / d)
    css = (HERE / 'test.css').read_text()
    hc = (ROOT / 'hc.css').read_text()
    fx = (ROOT / 'fixes.css').read_text()
    (OUT / 'test.css').write_text(css + floor_rules(hc + fx))
    shutil.copy(HERE / 'test.js', OUT / 'test.js')
    for f in LOCAL:
        txt = (ROOT / f).read_text()
        txt = re.sub(r"url\((['\"]?)(?!data:|https?:|/|#)([^)'\"]+)\1\)", lambda m: f"url({m.group(1)}/{m.group(2)}{m.group(1)})", txt)
        (OUT / f).write_text(txt)
    n = 0
    for p in sorted(ROOT.glob('*.html')):
        if p.name.startswith('google'):
            continue
        h = rewrite(p.read_text())
        if p.name == 'index.html':
            h = homepage(h)
        if p.name == 'arthritis-pain-at-night.html':
            h = h.replace('<main id="main">', '<main id="main"><div class="nightart" aria-hidden="true"></div>', 1)
        (OUT / p.name).write_text(h)
        n += 1
    (OUT / 'README.md').write_text('# Test site (noindex)\nBuilt by tools/test-site/build.py. Do not edit by hand.\n'
                                   'Look: "Morning Print", a printed morning paper meets warm light.\n')
    print(f'{n} pages copied to test-site/')


if __name__ == '__main__':
    main()
