#!/usr/bin/env python3
"""Build the hidden test copy of the site in t/ (noindex, not linked).

Run from anywhere: python3 tools/dec2/build_test.py
Every page is copied into t/ with the same folders. Shared CSS files are copied too,
so test-only style changes live in t/t-fixes.css and never touch the live site.
Page wording changes live in EDITS below, one entry per page.
"""
import os, re, shutil, glob, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(ROOT)
OUT = 't'
SKIP = ('program', 'preview-text', 'tools/', 'gentle-roots', '_build', 'app/', 'assistant/',
        'google449', 't/', '.git/')
ASSET_DIRS = ('images/', 'journal-img/', 'brand/', 'guide-files/', 'read/the-joint-reset.pdf')
CSS = ['hc.css', 'journal.css', 'pages.css', 'wd.css', 'wd2.css', 'hc-whop.css', 'shop/shop.css']
EXTRA = ['my-plan/demo.json']

BANNER = ('<div class="t-banner" role="note">Test page. Nothing here is live yet. '
          'Forms on this page still send real emails. <a href="/t/changes.html">See what changed</a></div>')

def pages():
    out = []
    for p in glob.glob('**/*.html', recursive=True):
        if any(p.startswith(s) or ('/' + s) in ('/' + p) for s in SKIP):
            continue
        out.append(p)
    return sorted(out)

def rel_root(p):
    d = p.count('/')
    return '../' * d

def fix_assets(h, p):
    # make relative asset paths absolute so they load from the live folders
    for d in ASSET_DIRS:
        h = re.sub(r'((?:src|href|srcset|poster)=")(?:\.\./)*' + re.escape(d), r'\1/' + d, h)
        h = re.sub(r'(, ?)(?:\.\./)*' + re.escape(d), r'\1/' + d, h)  # srcset lists
        h = re.sub(r"(url\(['\"]?)(?:\.\./)*" + re.escape(d), r'\1/' + d, h)
    return h

def keep_in_test(h):
    # absolute links to site pages stay inside the test copy
    h = re.sub(r'((?:href|content)="|url=|\')/((?:shop/)?[a-z0-9-]+\.html)', r'\1/t/\2', h)
    h = h.replace('<a class="brand" href="/">', '<a class="brand" href="/t/index.html">')
    return h

def add_head(h, p):
    h = keep_in_test(h)
    r = rel_root(p)
    h = re.sub(r'<meta name="robots"[^>]*>', '', h)
    h = h.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
    # test-only stylesheet after the last stylesheet
    links = list(re.finditer(r'<link[^>]+rel="stylesheet"[^>]*>', h))
    tag = f'<link rel="stylesheet" href="{r}t-fixes.css?v=1">'
    if links:
        e = links[-1].end(); h = h[:e] + '\n' + tag + h[e:]
    else:
        h = h.replace('</head>', tag + '\n</head>', 1)
    h = re.sub(r'(<body[^>]*>)', r'\1' + BANNER, h, count=1)
    return h

# ---------- page edits (wording and markup), filled in pass by pass ----------
EDITS = {}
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

exec(open(os.path.join(os.path.dirname(__file__), 'test_edits.py'), encoding='utf-8').read())

def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for c in CSS:
        if os.path.exists(c):
            s = open(c, encoding='utf-8').read()
            s = fix_assets(s, c)
            s = re.sub(r'Fraunces,\s*(?:Lora,\s*)?Georgia,\s*serif', '"Plus Jakarta Sans",Inter,system-ui,sans-serif', s)
            s = s.replace('--ink:#1F3A27', '--ink:#1E2A2C').replace('--clay:#2F5D3A', '--clay:#1E6670').replace('--clay-dk:#1F3A27', '--clay-dk:#0B3B44')
            os.makedirs(os.path.dirname(os.path.join(OUT, c)) or OUT, exist_ok=True)
            open(os.path.join(OUT, c), 'w', encoding='utf-8').write(s)
    for e in EXTRA:
        if os.path.exists(e):
            os.makedirs(os.path.dirname(os.path.join(OUT, e)), exist_ok=True)
            shutil.copy(e, os.path.join(OUT, e))
    shutil.copy('tools/dec2/t-fixes.css', os.path.join(OUT, 't-fixes.css'))
    shutil.copytree('tools/dec2/t-assets', OUT, dirs_exist_ok=True)
    if os.path.exists('tools/dec2/t-changes.html'):
        shutil.copy('tools/dec2/t-changes.html', os.path.join(OUT, 'changes.html'))
    done = []
    for p in pages():
        h = open(p, encoding='utf-8').read()
        for fn in EDITS.get(p, []) + EDITS.get('*', []):
            h = fn(h, p)
        h = fix_assets(h, p)
        h = add_head(h, p)
        dst = os.path.join(OUT, p)
        os.makedirs(os.path.dirname(dst) or OUT, exist_ok=True)
        open(dst, 'w', encoding='utf-8').write(h)
        done.append(p)
    print(len(done), 'pages copied to t/')
    exec(open('tools/dec2/email_previews.py', encoding='utf-8').read(), {'__file__': os.path.abspath('tools/dec2/email_previews.py'), '__name__': 'x'})

if __name__ == '__main__':
    main()
