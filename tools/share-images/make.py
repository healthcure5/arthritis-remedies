#!/usr/bin/env python3
"""Share pictures (1200 x 630) and Pinterest pins (1000 x 1500) for hingewellco.com, in the grainy gradient look
from the poster kit (graphic-designing skill, poster-kit/; originally Charles Liu's charles-create-graphics, MIT).

    python3 tools/share-images/make.py --kit <poster-kit dir> --out /tmp/share [--only slug,slug] [--pins]

Writes, per page, a work folder (field.json, piece.html) under --out, renders it with the kit, and saves
images/share/<slug>.jpg (and images/pins/<slug>.jpg for articles with --pins).
Titles come from each page's og:title. Every word is live type set in Bodoni Moda; the field is drawn by field.py.
"""
import argparse, html, json, os, re, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from looks import super_piece, swiss_piece, render_plain, hero_photo  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
FONT = Path.home() / '.cache/charles-print/fonts/BodoniModa[opsz,wght].ttf'

# Pages that get their own picture. Utility pages share one brand card.
SKIP = {'404', 'google449f63fa54968e97', 'library', 'mornings', 'partners', 'personal-plan', 'personal-plan-start',
        'privacy', 'refund', 'review', 'terms', 'thank-you', 'thank-you-book', 'thanks-order', 'whop',
        'program-test', 'your-words', 'about-hinge-care'}
BOOKS = {'book': 'cover-joint-reset.jpg', 'guide': 'cover-habits.jpg', 'free-guide-money': 'cover-money.jpg',
         'free-guide-parent': 'cover-parent.jpg'}

# Four structures from grain-gradient.md, landscape and portrait. Core is always red-orange; companions rotate.
COMP = [("#E7A97B", "#B45170", "#DBD2E1"), ("#7FD3EE", "#3096E2", "#ECE5E1"), ("#E7A97B", "#60999D", "#ECE5E1"),
        ("#C87BA7", "#876DAE", "#DBD2E1")]


def field(struct, comp, w, h, seed, calm=None):
    pale, deep, paper = comp
    c = calm if calm is not None else (0.30 if struct != 'C' else 0.42)
    hz = min(0.86, c + 0.26)
    if struct == 'B':   # pale sky, horizon low, a wide low sun
        return {"size": [w, h], "paper": paper, "seed": seed, "layers": [
            {"kind": "bands", "from": c, "to": hz, "edge": ["soft", "hard"], "fade": 0.04, "bow": 0.05,
             "sides": 0.12, "centre": hz, "stops": [[c, paper], [c + (hz - c) * 0.4, pale], [hz - 0.03, "#F23C14"], [hz, "#F23C14"]]},
            {"kind": "glow", "at": [0.62, hz], "r": [0.7, 0.18], "clip": [0, hz],
             "stops": [[0, "#DC2008"], [0.5, "#F23C14", 0.8], [1, pale, 0]]},
            {"kind": "bands", "from": hz, "to": 1.0, "edge": ["hard", "soft"], "fade": 0.02, "bow": 0, "sides": 0.08,
             "centre": hz, "stops": [[hz, "#C8341E"], [hz + (1 - hz) * 0.6, "#B45170"], [1.0, "#9A8A9E"]]},
            {"kind": "blur", "sigma": 0.0015}], "grain": {"sigma": 4}}
    if struct == 'D':   # one orb from the right side
        return {"size": [w, h], "paper": paper, "seed": seed, "layers": [
            {"kind": "glow", "at": [0.88 if w > h else 0.76, 0.62 if w > h else 0.82], "r": [0.40 if w > h else 0.56] * 2,
             "stops": [[0, "#7A1A10"], [0.5, "#C8261A"], [0.8, "#F23C14"], [0.93, pale, 0.5], [1, pale, 0]]},
            {"kind": "blur", "sigma": 0.002}], "grain": {"sigma": 4}}
    if struct == 'A':   # bands over paper, type on the paper at the foot
        return {"size": [w, h], "paper": paper, "seed": seed, "layers": [
            {"kind": "bands", "from": 0.0, "to": c, "edge": "soft", "fade": 0.10, "bow": 0.06,
             "sides": 0.12, "centre": 0.95, "stops": [[0.0, deep], [0.2, "#C9DCE6" if deep == "#3096E2" else pale],
                                                       [0.40, "#F23C14"], [0.56, pale]]}],
            "grain": {"sigma": 4, "fade": [[0.85, 1], [0.98, 0.3]]}}
    # C: dark over light
    return {"size": [w, h], "paper": "#180C0C", "seed": seed, "layers": [
        {"kind": "bands", "from": c, "to": 1.0, "edge": "soft", "fade": 0.04, "bow": 0.07,
         "sides": 0.16, "centre": c, "stops": [[c, "#5B1408"], [c + (1 - c) * 0.22, "#DC2008"], [c + (1 - c) * 0.42, "#F23C14"],
                                                  [c + (1 - c) * 0.66, "#A99F99"], [1.0, "#3E9096"]]}], "grain": {"sigma": 4}}


def fit(text, width, max_lines, sizes):
    """Largest size from `sizes` whose greedy word wrap fits `width` in `max_lines`; returns (size, lines)."""
    for s in sizes:
        f = ImageFont.truetype(str(FONT), s)
        try:
            f.set_variation_by_axes([500, 28])
        except Exception:
            pass
        lines, cur = [], ''
        for wd in text.split():
            t = (cur + ' ' + wd).strip()
            if f.getlength(t) * 1.03 <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = wd
        lines.append(cur)
        if len(lines) <= max_lines and all(f.getlength(l) * 1.03 <= width for l in lines):
            return s, lines
    return sizes[-1], lines


def page_title(path):
    s = path.read_text(encoding='utf-8')
    m = re.search(r'og:title" content="([^"]*)"', s) or re.search(r'<title>([^<|]*)', s)
    return html.unescape(m.group(1)).strip() if m else 'Hingewell Co'


def piece(slug, title, struct, comp, w, h, outdir, cover=None, lang='en'):
    d = outdir / slug
    for sub in ('pic', 'work', 'out'):
        (d / sub).mkdir(parents=True, exist_ok=True)
    seed = sum(map(ord, slug)) % 97
    land = w > h
    M = round(w * 0.05)
    dark = struct == 'C'
    ink = 'var(--ink-pale)' if dark else 'var(--ink-warm)'
    url = 'www.hingewellco.com'
    # where the title sits, by structure
    if land:
        tw = w * 0.50 if cover else w * (0.46 if struct == 'D' else 0.80)
        size, lines = fit(title, tw, 3, list(range(80, 45, -2)))
    else:
        tw = w * 0.88
        size, lines = fit(title, tw, 4 if struct == 'D' else 6, list(range(110, 61, -3)))
    lh = round(size * 1.06)
    th = lh * len(lines)
    if struct == 'A':
        top = h - M - (50 if land else 70) - th
        calm = (top - 34) / h
    elif struct == 'D':
        top = M + (40 if land else 64)
        calm = None
    else:
        top = M + (40 if land else 64)
        calm = (top + th + 30) / h
    brand_top = M - 6
    foot_top = h - M - (22 if land else 26)
    url_css = f'left: {M}px; top: {foot_top}px; color: var(--ink-warm);'
    if land and struct in ('B', 'C') and not cover:
        url_css = f'right: {M}px; top: {M - 6}px; color: {ink};'
    (d / 'work/field.json').write_text(json.dumps(field(struct, comp, w, h, seed, calm)))
    small = 22 if land else 26
    title_html = '<br>'.join(html.escape(l) for l in lines)
    foot_ink = 'var(--ink-warm)' if struct in ('A', 'D', 'B') or not land else 'var(--ink-warm)'
    cover_html = ''
    if cover:
        shutil.copy(ROOT / 'images' / cover, d / 'pic' / cover)
        ch = round(h * 0.80)
        cw = round(ch * 0.75)
        cover_html = (f'<img src="pic/{cover}" alt="" style="position:absolute;right:{M + 20}px;top:{round((h - ch) / 2)}px;'
                      f'width:{cw}px;height:{ch}px;box-shadow:0 18px 40px rgb(0 0 0 / 0.28)" data-step="2">')
    brand_ink = ink
    doc = f'''<!doctype html>
<html lang="{lang}" data-fonts="bodoni-moda archivo">
<head><meta charset="utf-8"><title>{html.escape(slug)}</title>
<link rel="stylesheet" href="/kit/lib/print.css"><script src="/kit/lib/print.js"></script>
<link rel="stylesheet" href="grain.css">
<style>
  .t {{ left: {M}px; top: {top}px; font-size: {size}px; line-height: {lh}px; color: {ink}; letter-spacing: 0; font-optical-sizing: none; font-variation-settings: "opsz" 28; }}
  .b {{ left: {M}px; top: {brand_top}px; font-size: {small}px; color: {brand_ink}; }}
  .u {{ {url_css} font-size: {small}px; }}
</style></head>
<body>
<print-canvas w="{w}" h="{h}" ground="{field(struct, comp, w, h, 0, calm)['paper']}" ground-texture="flat">
  <img class="field" src="pic/field.png" alt="" data-bleed data-step="1">
  {cover_html}
  <div class="gg gg-serif gg-small gg-caps b" data-step="4">Hingewell Co</div>
  <div class="gg gg-serif t" data-step="3">{title_html}</div>
  <div class="gg gg-serif gg-small u" data-step="4">{url}</div>
</print-canvas></body></html>
'''
    (d / 'piece.html').write_text(doc)
    return d


def render(kit, d, scale=1):
    style = Path(kit) / 'style/grain-gradient'
    shutil.copy(style / 'grain.css', d / 'grain.css')
    subprocess.run([sys.executable, '-I', str(style / 'field.py'), str(d / 'work/field.json'), '--out',
                    str(d / 'pic/field.png')], check=True, capture_output=True)
    env = dict(os.environ, CHROME_PATH=os.environ.get('CHROME_PATH', '/usr/bin/google-chrome'))
    r = subprocess.run(['node', str(Path(kit) / 'kit/print.mjs'), 'render', str(d), '--scale', str(scale)],
                       env=env, capture_output=True, text=True)
    (d / 'work/render.txt').write_text(r.stdout + r.stderr)
    if r.returncode:
        raise SystemExit(f'render failed for {d}:\n{r.stderr[-800:]}')
    return [l for l in (r.stdout + r.stderr).splitlines() if 'PROBLEM' in l and 'overlap' not in l]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kit', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--only', default='')
    ap.add_argument('--pins', action='store_true')
    a = ap.parse_args()
    out = Path(a.out)
    pages = sorted(ROOT.glob('*.html')) + sorted((ROOT / 'es').glob('*.html'))
    only = set(filter(None, a.only.split(',')))
    (ROOT / 'images/share').mkdir(exist_ok=True)
    (ROOT / 'images/pins').mkdir(exist_ok=True)
    if not only or 'hingewell' in only:
        d = piece('share-hingewell', 'Arthritis help for easier mornings', 'B', COMP[0], 1200, 630, out)
        render(a.kit, d)
        Image.open(d / 'out/piece.png').convert('RGB').save(ROOT / 'images/share/hingewell.jpg', quality=86, progressive=True)
        print('share hingewell (utility pages)')
    i = 0
    for p in pages:
        slug = ('es-' if p.parent.name == 'es' else '') + p.stem
        if p.stem in SKIP and p.parent.name != 'es':
            continue
        if only and slug not in only:
            continue
        title = page_title(p)
        if slug == 'index':
            title = 'Stiff mornings and sleepless nights aren’t something you just have to live with'
        lang = 'es' if p.parent.name == 'es' else 'en'
        cover = BOOKS.get(p.stem)
        is_article = 'og:type" content="article' in p.read_text(encoding='utf-8')
        photo = hero_photo(p, out / '_photos')
        looks = ['grain', 'super', 'swiss']
        look = 'grain' if cover else looks[i % 3]
        if look == 'swiss' and not photo:
            look = 'super'
        struct = 'BDAC'[(i // 3) % 4]
        comp = COMP[(i // 4) % 4]
        if cover and struct == 'C':
            struct = 'B'
        if look == 'grain':
            d = piece('share-' + slug, title, struct, comp, 1200, 630, out, cover, lang)
            probs = render(a.kit, d)
        elif look == 'super':
            d = super_piece('share-' + slug, title, 1200, 630, out, i // 3, a.kit)
            probs = render_plain(a.kit, d)
        else:
            d = swiss_piece('share-' + slug, title, 1200, 630, out, i // 3, photo)
            probs = render_plain(a.kit, d)
        Image.open(d / 'out/piece.png').convert('RGB').save(ROOT / f'images/share/{slug}.jpg', quality=86, progressive=True)
        print(f'share {slug}: {look} {title!r}', *probs, sep='\n  ' if probs else '')
        if a.pins and is_article:
            plook = looks[(i + 1) % 3]
            if plook == 'swiss' and not photo:
                plook = 'grain'
            if plook == 'grain':
                d = piece('pin-' + slug, title, 'BDAC'[(i // 3 + 1) % 4], comp, 1000, 1500, out, None, lang)
                probs = render(a.kit, d)
            elif plook == 'super':
                d = super_piece('pin-' + slug, title, 1000, 1500, out, i // 3 + 1, a.kit)
                probs = render_plain(a.kit, d)
            else:
                d = swiss_piece('pin-' + slug, title, 1000, 1500, out, i // 3 + 1, photo)
                probs = render_plain(a.kit, d)
            Image.open(d / 'out/piece.png').convert('RGB').save(ROOT / f'images/pins/{slug}.jpg', quality=86,
                                                                 progressive=True)
            print(f'pin   {slug}: {plook}', *probs, sep='\n  ' if probs else '')
        i += 1


if __name__ == '__main__':
    main()
