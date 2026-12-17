"""More Hingewell Co monogram styles: twelve different directions, each a real vector SVG (letters as outlines)."""
import math, subprocess, sys
from pathlib import Path
sys.path.insert(0, '/home/claude/mono')
from make import font, text_path, width, arc_text, svg, hinge_h, ring_c  # noqa: E402

OUT = Path('/home/claude/mono/more')
OUT.mkdir(exist_ok=True)
TEAL, CREAM, GOLD, RUST, SAGE, INK = '#0B3B44', '#F8F4EA', '#C9A25B', '#B8572F', '#7E9A7A', '#1F2A2C'

bod = lambda w=700: font('BodoniModa[opsz,wght].ttf', wght=w, opsz=11)
bod_i = lambda w=600: font('BodoniModa-Italic[opsz,wght].ttf', wght=w, opsz=11)
fra = lambda w=800, soft=100, wonk=0: font('Fraunces[SOFT,WONK,opsz,wght].ttf', wght=w, SOFT=soft, WONK=wonk, opsz=72)
fra_i = lambda w=600: font('Fraunces-Italic[SOFT,WONK,opsz,wght].ttf', wght=w, SOFT=100, WONK=1, opsz=72)
jost = lambda w=500: font('Jost[wght].ttf', wght=w)
arch = lambda w=800, wd=62: font('Archivo[wdth,wght].ttf', wght=w, wdth=wd)


def word(txt, f, size, cx, base, fill, tracking=0.0):
    w = width(txt, f, size, tracking)
    d, _ = text_path(txt, f, size, cx - w / 2, base, tracking)
    return f'<path d="{d}" fill="{fill}"/>'


def pair(a, fa, sa, b, fb, sb, cx, base, ca, cb, gap=0, dy=0):
    wa, wb = width(a, fa, sa), width(b, fb, sb)
    x = cx - (wa + wb + gap) / 2
    da, _ = text_path(a, fa, sa, x, base)
    db, _ = text_path(b, fb, sb, x + wa + gap, base + dy)
    return f'<path d="{da}" fill="{ca}"/><path d="{db}" fill="{cb}"/>'


styles = {}

# 1. Soft and friendly: rounded Fraunces "Hc" on a cream disc
styles['01-soft-friendly'] = (TEAL, f'<circle cx="256" cy="256" r="210" fill="{CREAM}"/>'
                              + pair('H', fra(800), 230, 'c', fra(800), 170, 256, 330, TEAL, RUST, gap=2))

# 2. Modern geometric: Jost "HC" stacked over a thin rule and "HINGEWELL CO"
styles['02-modern-geometric'] = (CREAM, word('HC', jost(600), 220, 256, 300, TEAL, 0.02)
                                 + f'<rect x="146" y="336" width="220" height="4" fill="{TEAL}"/>'
                                 + word('HINGEWELL CO', jost(500), 26, 256, 382, TEAL, 0.32))

# 3. Interlocked: a big gold italic C behind a teal serif H
c3, _ = text_path('C', bod_i(500), 400, 120, 400)
styles['03-interlocked'] = (CREAM, f'<path d="{c3}" fill="{GOLD}"/>' + word('H', bod(800), 270, 270, 352, TEAL))

# 4. 1970s stripes: an H drawn as three stacked inline strokes, gold outside, red inside
hp = 'M180 140 L180 372 M332 140 L332 372 M180 256 L332 256'
s4 = ''.join(f'<path d="{hp}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
             for c, w in [('#f4c23e', 74), ('#efe3c9', 54), ('#ec6f2a', 40), ('#efe3c9', 22), ('#b8302f', 10)])
styles['04-seventies-stripes'] = ('#efe3c9', s4 + word('HINGEWELL CO', jost(600), 24, 256, 448, '#7c2433', 0.3))

# 5. Leaf crest: a shield with the H and the two leaves from today's icon
leaf = lambda sx: (f'<path transform="translate(256 168) scale({sx} 1)" d="M6 0 C 40 -60 110 -70 150 -60 '
                   f'C 140 -10 80 20 6 0 Z" fill="{SAGE}"/>')
styles['05-leaf-crest'] = (CREAM, '<path d="M256 52 L420 104 L420 260 C420 360 340 430 256 470 C172 430 92 360 92 260 '
                           f'L92 104 Z" fill="{TEAL}"/>' + leaf(0.85) + leaf(-0.85)
                           + word('H', bod(800), 210, 256, 372, CREAM)
                           + word('CO', jost(600), 30, 256, 420, GOLD, 0.3))

# 6. Diamond badge: HC inside a turned square with a double line
styles['06-diamond'] = (TEAL, '<rect x="106" y="106" width="300" height="300" transform="rotate(45 256 256)" '
                        f'fill="none" stroke="{GOLD}" stroke-width="8"/>'
                        '<rect x="128" y="128" width="256" height="256" transform="rotate(45 256 256)" '
                        f'fill="none" stroke="{GOLD}" stroke-width="2.5"/>'
                        + pair('H', bod(700), 150, 'C', bod(700), 150, 256, 308, CREAM, CREAM, gap=-6))

# 7. Handwritten feel: lowercase italic "hw" joined, with a dot for "co"
styles['07-lowercase-italic'] = (CREAM, pair('h', fra_i(600), 250, 'w', fra_i(600), 250, 250, 330, TEAL, TEAL, gap=6)
                                 + f'<circle cx="398" cy="320" r="12" fill="{RUST}"/>'
                                 + word('hingewell co', fra_i(500), 40, 256, 420, TEAL))

# 8. Fine line: the hinge H drawn as an outline in a thin circle
line_h = (f'<g fill="none" stroke="{TEAL}" stroke-width="7" stroke-linejoin="round">'
          '<rect x="182" y="150" width="36" height="212" rx="10"/><rect x="294" y="150" width="36" height="212" rx="10"/>'
          '<rect x="212" y="233" width="88" height="46" rx="23"/></g>'
          f'<line x1="241" y1="233" x2="241" y2="279" stroke="{TEAL}" stroke-width="6"/>'
          f'<line x1="271" y1="233" x2="271" y2="279" stroke="{TEAL}" stroke-width="6"/>'
          f'<circle cx="256" cy="256" r="196" fill="none" stroke="{TEAL}" stroke-width="5"/>')
styles['08-fine-line'] = (CREAM, line_h)

# 9. Art deco: tall condensed HC between rules, with corner steps
deco = (f'<rect x="120" y="128" width="272" height="6" fill="{GOLD}"/><rect x="120" y="140" width="272" height="2" fill="{GOLD}"/>'
        f'<rect x="120" y="378" width="272" height="2" fill="{GOLD}"/><rect x="120" y="386" width="272" height="6" fill="{GOLD}"/>'
        + word('HC', arch(700, 62), 250, 256, 352, CREAM, 0.04))
styles['09-art-deco'] = (INK, deco)

# 10. Block stamp: H W / C O in a 2 by 2 grid
blk = f'<rect x="96" y="96" width="320" height="320" fill="none" stroke="{TEAL}" stroke-width="10"/>'
blk += f'<rect x="251" y="96" width="10" height="320" fill="{TEAL}"/><rect x="96" y="251" width="320" height="10" fill="{TEAL}"/>'
for ch, cx, cy, col in [('H', 176, 232, TEAL), ('W', 336, 232, TEAL), ('C', 176, 392, RUST), ('O', 336, 392, RUST)]:
    blk += word(ch, arch(800, 100), 130, cx, cy, col)
styles['10-block-stamp'] = (CREAM, blk)

# 11. Sunrise: an H standing in front of a low half sun
sun = (f'<clipPath id="k"><rect x="0" y="0" width="512" height="330"/></clipPath>'
       f'<circle cx="256" cy="330" r="150" fill="{GOLD}" clip-path="url(#k)"/>'
       f'<rect x="80" y="330" width="352" height="6" fill="{TEAL}"/>'
       + word('H', bod(800), 250, 256, 330, TEAL)
       + word('HINGEWELL CO', jost(600), 26, 256, 390, TEAL, 0.3))
styles['11-sunrise'] = (CREAM, sun)

# 12. Joined serif: H and C sharing one stem, with a gold dot
styles['12-joined-serif'] = (TEAL, pair('H', bod(700), 240, 'C', bod(700), 240, 256, 338, CREAM, GOLD, gap=-58)
                             + f'<circle cx="256" cy="400" r="7" fill="{GOLD}"/>')

for name, (bg, body) in styles.items():
    p = OUT / f'hingewell-monogram-{name}.svg'
    p.write_text(svg(body, bg=bg))
    subprocess.run(['rsvg-convert', '-w', '600', str(p), '-o', str(p.with_suffix('.png'))], check=True)
print(len(styles), 'styles')
