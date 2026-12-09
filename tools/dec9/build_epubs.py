"""Build EPUBs of the four Hingewell Co books for Google Play Books (Dec 9, 2026).

Google's auto-narrated audiobook tool reads the EPUB, so web/print-only bits are left out
(text-size bar, download/listen buttons, the contents page, "Want even bigger text?", nav labels),
and each Part label is turned into one Part heading instead of repeating above every chapter.
Output: tools/dec9/epub/<name>.epub (not published on the site).
Run from the repo root:  python3 tools/dec9/build_epubs.py
"""
import os, re, sys, html, subprocess, tempfile, shutil

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(os.path.dirname(__file__), 'epub')
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'tools', 'dec3'))
import free_books as fb  # noqa: E402  (only defines the book parts; build() is not run)

DROP_EYES = {'start here', 'your quick win', 'want even bigger text?', 'keep this page handy',
             'print this page for the fridge', 'welcome', 'hurting right now?'}

CSS = """
body { font-family: serif; line-height: 1.5; }
h1 { font-size: 1.6em; margin: 1.2em 0 .6em; }
h2 { font-size: 1.35em; margin: 1.1em 0 .5em; }
h3 { font-size: 1.15em; margin: 1em 0 .4em; }
.eye, .lab, .tag { font-weight: bold; font-size: .85em; letter-spacing: .06em; text-transform: uppercase; margin-bottom: .2em; }
.box, .offer, .say { border-left: 3px solid #2E5233; padding-left: .8em; margin: 1em 0; }
.fine, .small { font-size: .9em; }
figure { margin: 1em 0; } img { max-width: 100%; }
"""

def drop_eye_labels(h):
    def rep(m):
        t = re.sub(r'<[^>]+>', '', m.group(2)).strip().lower().rstrip('.')
        return '' if t in DROP_EYES else m.group(0)
    return re.sub(r'<p class="(eye|lab)"[^>]*>(.*?)</p>', rep, h, flags=re.S)

def clean_common(h):
    h = re.sub(r'<script.*?</script>', '', h, flags=re.S)
    h = re.sub(r'<svg.*?</svg>', '', h, flags=re.S)
    h = re.sub(r'<button.*?</button>', '', h, flags=re.S)
    # buttons styled as links become plain links
    h = re.sub(r'<a ([^>]*?)class="btn"([^>]*)>', r'<a \1\2>', h)
    h = re.sub(r'src="/images/', 'src="' + os.path.join(ROOT, 'images') + '/', h)
    h = re.sub(r'src="(?:https://www\.hingewellco\.com)?/journal-img/', 'src="' + os.path.join(ROOT, 'journal-img') + '/', h)
    # unwrap layout wrappers so every h1/h2 starts its own chapter in the EPUB
    h = re.sub(r'</?(div|section)\b[^>]*>', '', h)
    # a photo placed just before a chapter title goes just after it
    h = re.sub(r'(<figure\b.*?</figure>)\s*(<h2\b.*?</h2>)', r'\2\1', h, flags=re.S)
    return h

def free_book_html(parts):
    h = ''.join(parts)
    # the "Want even bigger text? Read it online" box is web-only
    h = re.sub(r'<div class="box"><p class="eye">Want even bigger text\?</p>.*?</div>', '', h, flags=re.S)
    h = drop_eye_labels(h)
    h = clean_common(h)
    return h

def joint_reset_html():
    src = open(os.path.join(ROOT, 'read', 'the-joint-reset.html'), encoding='utf-8').read()
    main = src[src.find('<main>') + 6: src.find('</main>')]
    main = re.sub(r'<div class="hero">.*?</div>(?=<section)', '', main, count=1, flags=re.S)
    main = re.sub(r'<section id="contents">.*?</section>', '', main, count=1, flags=re.S)
    main = main.replace('<p>Andre</p>', '<p>Hingewell Co</p>')  # never show a personal name
    out, last_part = [], None
    for m in re.finditer(r'<section id="([^"]+)">(.*?)</section>', main, re.S):
        sid, body = m.group(1), m.group(2)
        eyes = re.findall(r'<p class="eye"(?: id="[^"]*")?>(.*?)</p>', body[:body.find('<h2>')] if '<h2>' in body else '')
        label = eyes[0] if eyes else None
        if label and label != 'Welcome' and label != last_part:
            out.append(f'<h1>{html.escape(html.unescape(label)).replace(" · ", ": ")}</h1>')
            last_part = label
        # drop the part/welcome label above the chapter title
        if label:
            body = body.replace(f'<p class="eye">{label}</p>', '', 1)
        out.append(f'<section id="{sid}">{body}</section>')
    h = ''.join(out)
    h = drop_eye_labels(h)
    h = clean_common(h)
    # Welcome chapters come before any Part heading: make them top-level too
    return h

def cover_from_pdf(pdf, png):
    base = png[:-4]
    subprocess.run(['pdftoppm', '-f', '1', '-l', '1', '-png', '-scale-to-y', '2400', '-scale-to-x', '-1', pdf, base], check=True)
    made = [f for f in os.listdir(os.path.dirname(png)) if f.startswith(os.path.basename(base)) and f.endswith('.png')]
    shutil.move(os.path.join(os.path.dirname(png), made[0]), png)

def make(name, title, subtitle, body_html, cover, split=2):
    tmp = tempfile.mkdtemp()
    doc = f'<!doctype html><html lang="en-US"><head><meta charset="utf-8"><title>{html.escape(title)}</title></head><body>{body_html}</body></html>'
    src = os.path.join(tmp, 'book.html'); open(src, 'w', encoding='utf-8').write(doc)
    css = os.path.join(tmp, 'book.css'); open(css, 'w').write(CSS)
    meta = os.path.join(tmp, 'meta.yaml')
    open(meta, 'w', encoding='utf-8').write(
        f'---\ntitle:\n- type: main\n  text: "{title}"\n- type: subtitle\n  text: "{subtitle}"\n'
        'creator:\n- role: author\n  text: Hingewell Co\npublisher: Hingewell Co\nlang: en-US\n'
        'rights: "Copyright 2026 Hingewell Co. All rights reserved."\n---\n')
    out = os.path.join(OUT, name + '.epub')
    subprocess.run(['pandoc', src, f'--metadata-file={meta}', '-f', 'html', '-t', 'epub3', '-o', out, f'--split-level={split}',
                    '--toc-depth=2', f'--css={css}', f'--epub-cover-image={cover}',
                    f'--resource-path={ROOT}'], check=True, cwd=tmp)
    print(out, os.path.getsize(out) // 1024, 'KB')
    return out

if __name__ == '__main__':
    covers = os.path.join(OUT, 'covers'); os.makedirs(covers, exist_ok=True)
    for fname, short, tl, sub, parts in fb.BOOKS:
        cv = os.path.join(covers, fname + '.png')
        cover_from_pdf(os.path.join(ROOT, 'guide-files', fname + '.pdf'), cv)
        title = ' '.join(tl)
        make(fname, title, sub, free_book_html(parts), cv, split=2)
    make('the-joint-reset', 'The Joint Reset', 'Take back your mornings from arthritis',
         joint_reset_html(), os.path.join(ROOT, 'images', 'cover-joint-reset-green.png'), split=2)
