"""Hingewell Co monogram concepts, as real vector SVGs (letters converted to outlines, no font needed)."""
import math, subprocess
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib.instancer import instantiateVariableFont

F = Path.home() / '.cache/charles-print/fonts'
OUT = Path('/home/claude/mono')
TEAL, CREAM, GOLD = '#0B3B44', '#F8F4EA', '#C9A25B'

_fonts = {}


def font(name, **axes):
    key = (name, tuple(sorted(axes.items())))
    if key not in _fonts:
        _fonts[key] = instantiateVariableFont(TTFont(F / name), axes, inplace=False)
    return _fonts[key]


def text_path(txt, f, size, x, y, tracking=0.0):
    """SVG path data for txt, baseline at y, starting at x. Returns (d, advance width)."""
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f['hmtx']
    upm = f['head'].unitsPerEm
    s = size / upm
    pen = SVGPathPen(gs)
    cx = x
    for ch in txt:
        g = cmap.get(ord(ch))
        if g is None:
            cx += size * 0.3
            continue
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        cx += hmtx[g][0] * s + tracking * size
    return pen.getCommands(), cx - x - tracking * size


def width(txt, f, size, tracking=0.0):
    return text_path(txt, f, size, 0, 0, tracking)[1]


def arc_text(txt, f, size, cx, cy, r, center_deg, tracking=0.12, bottom=False):
    """Letters set along a circle, centred on center_deg (0 = top). Bottom text reads left to right too."""
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f['hmtx']
    upm = f['head'].unitsPerEm
    s = size / upm
    advs = [(hmtx[cmap[ord(c)]][0] * s if ord(c) in cmap else size * 0.3) + tracking * size for c in txt]
    total = sum(advs) - tracking * size
    span = total / r                                  # radians
    a = math.radians(center_deg) + (-span / 2 if not bottom else span / 2)
    parts = []
    for c, adv in zip(txt, advs):
        mid = a + (adv / 2 / r) * (1 if not bottom else -1)
        if ord(c) in cmap:
            pen = SVGPathPen(gs)
            gs[cmap[ord(c)]].draw(TransformPen(pen, (s, 0, 0, -s, -adv / 2 + tracking * size / 2, 0)))
            px, py = cx + r * math.sin(mid), cy - r * math.cos(mid)
            rot = math.degrees(mid) + (180 if bottom else 0)
            parts.append(f'<path transform="translate({px:.2f} {py:.2f}) rotate({rot:.2f})" d="{pen.getCommands()}"/>')
        a += (adv / r) * (1 if not bottom else -1)
    return '\n'.join(parts)


def svg(body, w=512, h=512, bg=None, rx=0):
    rect = f'<rect width="{w}" height="{h}" rx="{rx}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{rect}{body}</svg>'


# ------------------------------------------------------------------ A: the hinge H inside a C
def hinge_h(ink, cut):
    """A sturdy H whose crossbar is a hinge barrel: three knuckles and two pins, like the current icon."""
    L, R, T, B, sw = 172, 340, 146, 366, 38       # uprights' outer edges, top, bottom, stroke
    up = (f'<rect x="{L}" y="{T}" width="{sw}" height="{B - T}" rx="7" fill="{ink}"/>'
          f'<rect x="{R - sw}" y="{T}" width="{sw}" height="{B - T}" rx="7" fill="{ink}"/>')
    # horizontal barrel between the uprights
    bx, by, bw, bh = L + sw - 6, 233, (R - sw) - (L + sw) + 12, 46
    barrel = f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="{bh / 2}" fill="{ink}"/>'
    k = bw / 3
    seams = ''.join(f'<rect x="{bx + k * i - 2.5:.1f}" y="{by - 1}" width="5" height="{bh + 2}" fill="{cut}"/>' for i in (1, 2))
    pins = ''.join(f'<circle cx="{bx + k * i + k / 2:.1f}" cy="{by + bh / 2}" r="6.5" fill="{cut}"/>' for i in (0, 2))
    return up + barrel + seams + pins


def ring_c(ink, cx=256, cy=256, r=176, sw=22, gap_deg=58):
    """A C: a ring open to the right."""
    a0, a1 = math.radians(gap_deg / 2), math.radians(360 - gap_deg / 2)
    p = lambda a, rr: (cx + rr * math.cos(a), cy - rr * math.sin(a))
    ro, ri = r + sw / 2, r - sw / 2
    x0, y0 = p(a0, ro); x1, y1 = p(a1, ro); x2, y2 = p(a1, ri); x3, y3 = p(a0, ri)
    d = (f'M{x0:.2f} {y0:.2f} A{ro} {ro} 0 1 0 {x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f} '
         f'A{ri} {ri} 0 1 1 {x3:.2f} {y3:.2f} Z')
    caps = ''.join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{sw / 2}" fill="{ink}"/>'
                   for x, y in (p(a0, r), p(a1, r)))
    return f'<path d="{d}" fill="{ink}"/>' + caps


def concept_a(ink, bg):
    return ring_c(ink) + hinge_h(ink, bg or CREAM)


# ------------------------------------------------------------------ B: the publisher's H with "co"
def concept_b(ink, bg):
    bod = font('BodoniModa[opsz,wght].ttf', wght=700, opsz=11)
    bod_i = font('BodoniModa-Italic[opsz,wght].ttf', wght=600, opsz=11)
    size = 290
    w = width('H', bod, size)
    cw = width('co', bod_i, 104)
    x = 256 - (w + cw + 4) / 2
    d, _ = text_path('H', bod, size, x, 362)
    co, _ = text_path('co', bod_i, 104, x + w + 4, 362)
    rule = f'<rect x="{x:.1f}" y="392" width="{w + cw + 4:.1f}" height="7" fill="{ink}"/>'
    return f'<path d="{d}" fill="{ink}"/><path d="{co}" fill="{ink}"/>' + rule


# ------------------------------------------------------------------ C: a round seal
def concept_c(ink, bg):
    bod = font('BodoniModa[opsz,wght].ttf', wght=700, opsz=11)
    jost = font('Jost[wght].ttf', wght=500)
    rings = (f'<circle cx="256" cy="256" r="236" fill="none" stroke="{ink}" stroke-width="6"/>'
             f'<circle cx="256" cy="256" r="168" fill="none" stroke="{ink}" stroke-width="4"/>')
    top = arc_text('HINGEWELL CO', jost, 40, 256, 256, 190, 0, tracking=0.20)
    bot = arc_text('EASIER MORNINGS', jost, 30, 256, 256, 214, 180, tracking=0.20, bottom=True)
    dots = ''.join(f'<circle cx="{256 + 204 * math.cos(math.radians(a)):.1f}" cy="{256 + 204 * math.sin(math.radians(a)):.1f}" r="5" fill="{ink}"/>'
                   for a in (0, 180))
    hw = width('H', bod, 170)
    cw = width('c', bod, 110)
    x = 256 - (hw + cw + 4) / 2
    h, _ = text_path('H', bod, 170, x, 318)
    c, _ = text_path('c', bod, 110, x + hw + 4, 318)
    return rings + f'<g fill="{ink}">{top}{bot}</g>' + dots + f'<path d="{h}" fill="{ink}"/><path d="{c}" fill="{GOLD if ink == TEAL else ink}"/>'


CONCEPTS = {'a-hinge-h': concept_a, 'b-publisher-h': concept_b, 'c-seal': concept_c}

for name, fn in CONCEPTS.items():
    files = {
        f'hingewell-monogram-{name}.svg': svg(fn(TEAL, CREAM), bg=CREAM),
        f'hingewell-monogram-{name}-reversed.svg': svg(fn(CREAM, TEAL), bg=TEAL),
        f'hingewell-monogram-{name}-transparent.svg': svg(fn(TEAL, None)),
        f'hingewell-monogram-{name}-icon.svg': svg(fn(CREAM, TEAL), bg=TEAL, rx=110),
    }
    for fname, s in files.items():
        (OUT / fname).write_text(s)
        subprocess.run(['rsvg-convert', '-w', '1024', str(OUT / fname), '-o', str(OUT / fname.replace('.svg', '.png'))],
                       check=True)
print('ok')
