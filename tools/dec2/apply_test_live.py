#!/usr/bin/env python3
"""Make the Dec 2 test-site changes live (Mardochee's go-ahead, Dec 2).

Runs the same page edits as build_test.py on the real pages, copies the teal logos and the
real free-book covers into brand/ and images/, and links fixes.css (the test-only styles
minus the test banner) on every page that was copied to t/.
"""
import os, re, glob, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)

def edit(page):
    def deco(fn):
        EDITS.setdefault(page, []).append(fn); return fn
    return deco
def sub(h, old, new, page, must=True, count=0):
    n = h.count(old)
    if n == 0:
        if must: raise SystemExit(f'MISSING in {page}: {old[:80]!r}')
        return h
    return h.replace(old, new) if not count else h.replace(old, new, count)
EDITS = {}
exec(open('tools/dec2/test_edits.py', encoding='utf-8').read())

SKIP = ('program', 'preview-text', 'tools/', 'gentle-roots', '_build', 'app/', 'assistant/', 'google449', 't/', '.git/')
pages = sorted(p for p in glob.glob('**/*.html', recursive=True)
               if not any(p.startswith(s) or ('/' + s) in ('/' + p) for s in SKIP))

# assets
shutil.copy('tools/dec2/t-assets/brand/hinge-care-icon-teal.svg', 'brand/hinge-care-icon-teal.svg')
shutil.copy('tools/dec2/t-assets/brand/hinge-care-logo-teal.svg', 'brand/hinge-care-logo-teal.svg')
for f in os.listdir('tools/dec2/t-assets/images'):
    shutil.copy(os.path.join('tools/dec2/t-assets/images', f), os.path.join('images', f))

# live stylesheet: the test fixes without the banner block
css = open('tools/dec2/t-fixes.css', encoding='utf-8').read()
css = re.sub(r'/\* Test banner \*/.*?\n\.t-banner a\{[^}]*\}\n', '', css, flags=re.S)
css = css.replace('Test-only fixes for the hidden t/ copy. Nothing here is on the live site.', 'Dec 2 site fixes (from the three skill passes on the test copy).')
open('fixes.css', 'w', encoding='utf-8').write(css)

done = 0
for p in pages:
    h0 = h = open(p, encoding='utf-8').read()
    for fn in EDITS.get(p, []) + EDITS.get('*', []):
        h = fn(h, p)
    h = h.replace('/t/brand/', '/brand/').replace('/t/images/', '/images/').replace('href="/t/index.html"', 'href="/"')
    h = re.sub(r'/t/((?:shop/)?[a-z0-9-]+\.html)', r'/\1', h)
    if 'fixes.css' not in h:
        r = '../' * p.count('/')
        links = list(re.finditer(r'<link[^>]+rel="stylesheet"[^>]*>', h))
        tag = f'<link rel="stylesheet" href="{r}fixes.css?v=1">'
        if links:
            e = links[-1].end(); h = h[:e] + '\n' + tag + h[e:]
        elif '</head>' in h:
            h = h.replace('</head>', tag + '\n</head>', 1)
    if h != h0:
        open(p, 'w', encoding='utf-8').write(h); done += 1
print(done, 'live pages updated')
