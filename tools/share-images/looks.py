"""Two more looks for make.py, so the share pictures and pins don't all look alike:
supergraphics (flat 1970s stripes on cream card) and neo-Swiss (the page's own real photograph in one ink, under a
bold grotesk statement on one hot colour). Both follow their pages in the poster kit's references/.
"""
import html, os, re, shutil, subprocess, sys
from pathlib import Path
from PIL import ImageFont

FONTS = Path.home() / '.cache/charles-print/fonts'


def fit_font(text, width, max_lines, sizes, file, axes):
    """Largest size whose greedy word wrap fits `width` in `max_lines` lines."""
    lines = [text]
    for sz in sizes:
        f = ImageFont.truetype(str(FONTS / file), sz)
        try:
            f.set_variation_by_axes(axes)
        except Exception:
            pass
        lines, cur = [], ''
        for wd in text.split():
            t = (cur + ' ' + wd).strip()
            if f.getlength(t) * 1.04 <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = wd
        lines.append(cur)
        if len(lines) <= max_lines and all(f.getlength(l) * 1.04 <= width for l in lines):
            return sz, lines
    return sizes[-1], lines


def split_title(title):
    """The soft Fraunces voice sets one part bold and one light: split at a colon, question mark or comma."""
    for mark in (':', '?', ','):
        i = title.find(mark)
        if 0 < i < len(title) - 3:
            return title[:i + 1], title[i + 1:].strip()
    return title, ''


BEND_INKS = "#f4c23e,#f29b2e,#ec6f2a,#da4a2b,#b8302f,#7c2433"     # a bend takes the whole run, in order
ARC_INKS = "#7c2433,none,#da4a2b,#ec6f2a,none,#f4c23e"           # an arc takes a cut with gaps; bands grow outward, so gold (last) faces the type


def _dirs(outdir, slug):
    d = outdir / slug
    for sub in ('pic', 'work', 'out'):
        (d / sub).mkdir(parents=True, exist_ok=True)
    return d


def super_piece(slug, title, w, h, outdir, n, kit):
    d = _dirs(outdir, slug)
    style = Path(kit) / 'style/supergraphics'
    shutil.copy(style / 'super.css', d / 'super.css')
    land = w > h
    M = 64 if land else 60
    if n % 2 == 0:   # THE BEND: in from one edge, one turn, out by another, clear of the type
        path, stripe = ("820,720 990,300 1320,130", 48) if land else ("-80,1300 430,1300 1100,840", 56)
        cmd = [sys.executable, str(style / 'bend.py'), '--w', str(w), '--h', str(h), '--path', path,
               '--stripe', str(stripe), '--colors', BEND_INKS]
    else:            # THE ARC: centre off the sheet, inner radius wider than the sheet
        cen, r0, widths = ("2000,1700", 1250, "110,30,60,70,30,120") if land else \
                          ("1450,2350", 1300, "150,36,80,70,36,140")
        cmd = [sys.executable, str(style / 'arc.py'), '--w', str(w), '--h', str(h), '--center', cen,
               '--r0', str(r0), '--widths', widths, '--colors', ARC_INKS]
    subprocess.run(cmd + ['--out', str(d / 'pic/device.svg')], check=True, capture_output=True)
    bold, light = split_title(title)
    tw = w * (0.50 if land else 0.86)
    full = bold + (' ' + light if light else '')
    size, _ = fit_font(full, tw, 4 if land else 5, list(range(84 if land else 104, 40, -2)),
                       'Fraunces[SOFT,WONK,opsz,wght].ttf', [144, 800, 100, 1])
    seed = (sum(map(ord, slug)) % 89) + 3
    top = M + (70 if land else 96)
    facts_top = (h - M - 70) if land else (M - 6)
    head = html.escape(bold) + (f' <em>{html.escape(light)}</em>' if light else '')
    doc = f'''<!doctype html>
<html lang="en" data-fonts="jost fraunces archivo">
<head><meta charset="utf-8"><title>{html.escape(slug)}</title>
<link rel="stylesheet" href="/kit/lib/print.css"><script src="/kit/lib/print.js"></script>
<link rel="stylesheet" href="super.css">
</head><body>
<print-canvas w="{w}" h="{h}" ground="#efe3c9" ground-texture="paper" seed="{seed}">
  <print-paper class="fill" color="#efe3c9" fibre="1.2" mottle="1.2" seed="{seed}"></print-paper>
  <div class="device ink-field misreg" data-step="1"><img src="pic/device.svg" alt=""></div>
  <div class="soft ink-press" style="left:{M}px;top:{top}px;width:{round(tw)}px;font-size:{size}px;line-height:1.02;white-space:normal" data-step="3">{head}</div>
  <p class="tracked ink" style="left:{M}px;top:{facts_top}px;font-size:{26 if land else 30}px;line-height:1.35" data-step="4">Hingewell Co<br>www.hingewellco.com</p>
  <print-grain amount="0.10" size="1.2"></print-grain>
</print-canvas></body></html>
'''
    (d / 'piece.html').write_text(doc)
    return d


# One hot colour a sheet (neo-swiss.md, step 4), with a paler step for the bottom of its field. Black type on each.
SWISS_HOT = [("#FFDD12", "#FFE97A"), ("#F0431F", "#F58A6C"), ("#39AC9E", "#86CEC5"), ("#FF3F86", "#FF8DB6")]


def swiss_piece(slug, title, w, h, outdir, n, photo):
    d = _dirs(outdir, slug)
    shutil.copy(photo, d / 'pic/photo.jpg')
    land = w > h
    u = w / 100
    M = round(5.3 * u)
    hot, lite = SWISS_HOT[n % len(SWISS_HOT)]
    if land:   # COLUMN: the photograph down the left, the colour field and the statement on the right
        pw, ph = round(w * 0.46), h
        fx, fy, fw, fh = pw, 0, w - pw, h
        tx, ty, tw, maxl = pw + M, M, w - pw - 2 * M, 4
    else:      # BAND: the photograph across the top, the field below
        pw, ph = w, round(h * 0.50)
        fx, fy, fw, fh = 0, ph, w, h - ph
        tx, ty, tw, maxl = M, ph + M, w - 2 * M, 6
    top_size = round((8.2 if land else 11) * u)
    size, lines = fit_font(title, tw, maxl, list(range(top_size, 38, -2)), 'Archivo[wdth,wght].ttf', [100, 700])
    small = round(2.8 * u)
    sy = fy + fh - M - round(small * 1.34 * 2)
    title_html = '<br>'.join(html.escape(l) for l in lines)
    doc = f'''<!doctype html>
<html lang="en" data-fonts="archivo">
<head><meta charset="utf-8"><title>{html.escape(slug)}</title>
<link rel="stylesheet" href="/kit/lib/print.css"><script src="/kit/lib/print.js"></script>
<style>
  :root {{ --ink: oklch(0.19 0.006 95); --paper: #E8E5DC; }}
  .statement {{ position:absolute; margin:0; font-family: var(--grot); font-stretch: 100%; font-weight: 700;
               letter-spacing: -0.03em; word-spacing: 0.06em; line-height: 1.0; color: var(--ink); }}
  .small {{ position:absolute; margin:0; font-family: var(--grot); font-stretch: 100%; font-weight: 500;
           letter-spacing: -0.005em; line-height: 1.34; color: var(--ink); }}
</style></head><body>
<print-canvas w="{w}" h="{h}">
  <print-paper class="fill" color="var(--paper)">
    <print-photo src="pic/photo.jpg" mode="mono" pos="50% 40%" contrast="1.2" black="0.06" white="0.92" grain="0.5" size="1.2"
      style="left:0;top:0;width:{pw}px;height:{ph}px" data-step="1"></print-photo>
    <print-gradient class="overprint" stops="0:{hot}, 0.62:{hot}, 1:{lite}" angle="180" warp="0.08" grain="0.09" coarse="1.6"
      style="left:{fx}px;top:{fy}px;width:{fw}px;height:{fh}px" data-step="2"></print-gradient>
    <h1 class="statement ink-solid" style="left:{tx}px;top:{ty}px;font-size:{size}px" data-step="3">{title_html}</h1>
    <p class="small" style="left:{tx}px;top:{sy}px;font-size:{small}px" data-step="4">Hingewell Co<br>www.hingewellco.com</p>
  </print-paper>
  <print-grain amount="0.1" size="1.3" data-step="6"></print-grain>
</print-canvas></body></html>
'''
    (d / 'piece.html').write_text(doc)
    return d


def render_plain(kit, d, scale=1):
    env = dict(os.environ, CHROME_PATH=os.environ.get('CHROME_PATH', '/usr/bin/google-chrome'))
    r = subprocess.run(['node', str(Path(kit) / 'kit/print.mjs'), 'render', str(d), '--scale', str(scale)],
                       env=env, capture_output=True, text=True)
    (d / 'work/render.txt').write_text(r.stdout + r.stderr)
    if r.returncode:
        raise SystemExit(f'render failed for {d}:\n{r.stderr[-800:]}')
    return [l for l in (r.stdout + r.stderr).splitlines() if 'PROBLEM' in l and 'overlap' not in l]


def hero_photo(path, cache):
    """The page's own real photograph: its hero image, else the first Pexels picture on the page."""
    s = path.read_text(encoding='utf-8')
    m = (re.search(r'<img [^>]*src="(https://images\.pexels\.com/[^"?]+)[^>]*fetchpriority="high"', s)
         or re.search(r'<img [^>]*fetchpriority="high"[^>]*src="(https://images\.pexels\.com/[^"?]+)', s)
         or re.search(r'<img [^>]*src="(https://images\.pexels\.com/[^"?]+)', s))
    if not m:
        return None
    cache.mkdir(parents=True, exist_ok=True)
    out = cache / (re.sub(r'\W+', '-', m.group(1).split('/photos/')[-1]) + '.jpg')
    if not out.exists():
        r = subprocess.run(['curl', '-sfL', '-o', str(out), m.group(1) + '?auto=compress&cs=tinysrgb&w=1600'])
        if r.returncode:
            return None
    return out
