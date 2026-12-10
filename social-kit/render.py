"""Hingewell Co social image renderer.

Usage: python3 render.py dMMDD [ids...]
Reads days/dMMDD/posts.json and writes days/dMMDD/img/NN-{ig,pin,x}.jpg

Each post may set "layout" (default "classic"). Layouts:
  classic  photo on top (left on X), cream panel with tag, headline, sub, source
  full     photo fills the frame, dark fade, white text over it
  stat     solid brand color, giant number ("big"), photo in a circle
  zoom     big photo plus a magnified circle of one detail ("zoom": {"x":60,"y":40,"scale":2.6})
           joined by a line, to point at the thing that matters
  compare  two photos side by side ("photo2"), with "label1" and "label2" chips
  myth     "Myth" line struck through ("myth"), then the fact ("headline"), photo strip
  layered  main photo with a second photo ("photo2") as a framed card on top
Optional on any post: "theme" (a color theme from THEMES: forest, navy, plum, terracotta, sky,
sunrise, charcoal, lavender, mustard, rose, ocean, sage, midnight, paper), "type" (modern, editorial, classic, slab, poster, heavy, round, geo, human, bookish), "accent" one of teal, amber, coral, sage,
"photo2", "pos2", "badge" (short text in a round sticker).
All photos come from lib/. Keep them real photos of real people or things.
"""
import json, sys, os, base64, html
from playwright.sync_api import sync_playwright

KIT = os.path.dirname(os.path.abspath(__file__))
day = sys.argv[1]
D = os.path.join(KIT, 'days', day)
posts = json.load(open(f'{D}/posts.json'))
ICON = open(os.path.join(KIT, 'icon.svg')).read()

ACCENTS = {'teal': '#2E8079', 'amber': '#E3A33B', 'coral': '#D9694F', 'sage': '#6E9B6A'}
GREEN = '#1E4A44'; DARK = '#16302B'; CREAM = '#F6F0E6'

# Color themes: bg (page), ink (text), brand (tags, stat background), onbrand (text on brand),
# acc (highlight), muted (sub line), faint (source, myth), line (footer rule).
THEMES = {
 'hw-day':    dict(bg='#FAFAF7', ink='#1E2A2C', brand='#0B3B44', onbrand='#FFFFFF', acc='#1E6670', muted='#455659', faint='#5E7174', line='#DAE6E8'),
 'hw-sky':    dict(bg='#EAF2F3', ink='#0B3B44', brand='#1E6670', onbrand='#FFFFFF', acc='#1E6670', muted='#3C5459', faint='#56707A', line='#CFE0E2'),
 'hw-deep':   dict(bg='#0B3B44', ink='#FAFAF7', brand='#FFC56B', onbrand='#0B3B44', acc='#FFC56B', muted='#D3E3E5', faint='#A9C3C7', line='#24525B'),
 'hw-gold':   dict(bg='#FFC56B', ink='#0B3B44', brand='#0B3B44', onbrand='#FFFFFF', acc='#0B3B44', muted='#173F47', faint='#2E5157', line='#E5A94F'),
 'hw-night':  dict(bg='#0E2230', ink='#F3F1EA', brand='#F2C46D', onbrand='#0E2230', acc='#F2C46D', muted='#C9D2DA', faint='#97A6B2', line='#253A4B'),
 'hw-clay':   dict(bg='#F6EDE4', ink='#2B2620', brand='#8A5A3C', onbrand='#FFFFFF', acc='#1E6670', muted='#4A4239', faint='#6E6257', line='#E6DACB'),
 'forest':    dict(bg='#F6F0E6', ink='#16302B', brand='#1E4A44', onbrand='#FFFFFF', acc='#2E8079', muted='#3D4B47', faint='#7A8582', line='#DCD3C5'),
 'navy':      dict(bg='#EEF3F8', ink='#14233B', brand='#1F3A5F', onbrand='#FFFFFF', acc='#D9952B', muted='#3B4A5E', faint='#7D8898', line='#D3DCE6'),
 'plum':      dict(bg='#F7EEF2', ink='#2E1A2B', brand='#5B2A4E', onbrand='#FFFFFF', acc='#D9694F', muted='#5A4656', faint='#957F8F', line='#E8D6DE'),
 'terracotta':dict(bg='#F8EDE3', ink='#3A2418', brand='#A8492A', onbrand='#FFFFFF', acc='#2E6E6A', muted='#5C4335', faint='#9A8170', line='#EAD7C6'),
 'sky':       dict(bg='#EAF4FB', ink='#0F2D44', brand='#1F6FA8', onbrand='#FFFFFF', acc='#E39B12', muted='#36526A', faint='#7892A6', line='#CFE2EF'),
 'sunrise':   dict(bg='#FFF3E6', ink='#3B2312', brand='#D9622B', onbrand='#FFFFFF', acc='#1E4A44', muted='#5E4433', faint='#A08670', line='#F2DCC4'),
 'charcoal':  dict(bg='#F2F2EF', ink='#1C1C1C', brand='#2B2B2B', onbrand='#FFFFFF', acc='#7C9A1E', muted='#484848', faint='#8A8A86', line='#DCDCD6'),
 'lavender':  dict(bg='#F2EFFA', ink='#26203D', brand='#5A4B9B', onbrand='#FFFFFF', acc='#C9577A', muted='#4E4766', faint='#8E88A6', line='#DDD7EE'),
 'mustard':   dict(bg='#FBF5E1', ink='#2A2A1F', brand='#B88A12', onbrand='#FFFFFF', acc='#2D4B73', muted='#4D4A39', faint='#8F8A70', line='#EDE3BF'),
 'rose':      dict(bg='#FBEFEF', ink='#3A1E22', brand='#9E3B4A', onbrand='#FFFFFF', acc='#3E7D73', muted='#5E4246', faint='#A08589', line='#F0D9DA'),
 'ocean':     dict(bg='#E7F3F2', ink='#0E3B3A', brand='#0F6C6A', onbrand='#FFFFFF', acc='#E8733F', muted='#355957', faint='#7A9997', line='#CDE4E2'),
 'sage':      dict(bg='#F1F4EE', ink='#1F2D24', brand='#56764F', onbrand='#FFFFFF', acc='#C9573E', muted='#45523F', faint='#87927F', line='#DCE3D5'),
 'midnight':  dict(bg='#141A2B', ink='#F3F1EA', brand='#E3A33B', onbrand='#141A2B', acc='#F2C46D', muted='#C9CCD6', faint='#8E94A6', line='#2C3550'),
 'paper':     dict(bg='#FFFFFF', ink='#111111', brand='#111111', onbrand='#FFFFFF', acc='#D7352B', muted='#3E3E3E', faint='#8A8A8A', line='#E6E6E6'),
}

# Short themes: muted, faint and line are worked out from ink and bg.
for _n, _t in {
 'berry':    ('#FBEDF3', '#35142A', '#A3195B', '#FFFFFF', '#E0862D'),
 'olive':    ('#F4F3E4', '#2A2C17', '#5F6B1E', '#FFFFFF', '#B5472B'),
 'clay':     ('#F3E7DE', '#33221C', '#8A4B3A', '#FFFFFF', '#2F6F8F'),
 'slate':    ('#EDF0F2', '#1E2A33', '#3F5565', '#FFFFFF', '#D2553F'),
 'peach':    ('#FFEEE3', '#40231A', '#E06B4A', '#FFFFFF', '#3B5BA5'),
 'mint':     ('#E8F6EE', '#12352A', '#1E8A63', '#FFFFFF', '#D6457A'),
 'wine':     ('#F6ECEC', '#2E1216', '#6E1F2E', '#FFFFFF', '#C9962B'),
 'denim':    ('#E9EEF7', '#162442', '#2F4FA0', '#FFFFFF', '#E0603A'),
 'sand':     ('#F5EEDD', '#2F2A1E', '#8C7341', '#FFFFFF', '#1F6F78'),
 'butter':   ('#FFF6C9', '#2B2610', '#2B2610', '#FFF6C9', '#C9472B'),
 'blush':    ('#FCE9E4', '#3A1F25', '#C2566B', '#FFFFFF', '#2E7D6E'),
 'espresso': ('#2A1D17', '#F7EFE6', '#E8B36A', '#2A1D17', '#F0C98A'),
 'pine':     ('#10302A', '#F1F5EE', '#9FD3A8', '#10302A', '#F2C46D'),
 'aubergine':('#2B1836', '#F6EEF8', '#F29CB7', '#2B1836', '#FFC56B'),
}.items():
    THEMES[_n] = dict(bg=_t[0], ink=_t[1], brand=_t[2], onbrand=_t[3], acc=_t[4])

# Type styles: hf heading font, hw weight, ls letter spacing, lh line height, tt transform,
# sc size multiplier, ems/emw style and weight of the highlighted words, bf body font.
TYPES = {
 'brand':    dict(hf="'Plus Jakarta Sans'", hw=800, ls='-.03em', lh=1.04, tt='none', sc=1.0, ems='normal', emw=800, bf="'Plus Jakarta Sans'"),
 'story':    dict(hf="'Fraunces'", hw=600, ls='-.015em', lh=1.06, tt='none', sc=1.0, ems='italic', emw=600, bf="'Plus Jakarta Sans'"),
 'modern':   dict(hf="'Inter Display','Inter'", hw=800, ls='-.035em', lh=1.03, tt='none', sc=1.0, ems='normal', emw=800, bf="'Inter'"),
 'editorial':dict(hf="'Lora'", hw=700, ls='-.015em', lh=1.08, tt='none', sc=.95, ems='italic', emw=700, bf="'Inter'"),
 'classic':  dict(hf="'Crimson Text'", hw=700, ls='-.01em', lh=1.02, tt='none', sc=1.12, ems='italic', emw=700, bf="'Source Sans 3'"),
 'slab':     dict(hf="'Bitter'", hw=800, ls='-.02em', lh=1.06, tt='none', sc=.92, ems='normal', emw=800, bf="'Source Sans 3'"),
 'poster':   dict(hf="'Anton'", hw=400, ls='.005em', lh=1.04, tt='uppercase', sc=1.05, ems='normal', emw=400, bf="'DM Sans'"),
 'heavy':    dict(hf="'Archivo Black'", hw=400, ls='-.02em', lh=1.05, tt='none', sc=.86, ems='normal', emw=400, bf="'Inter'"),
 'round':    dict(hf="'Poppins'", hw=700, ls='-.025em', lh=1.08, tt='none', sc=.9, ems='normal', emw=700, bf="'DM Sans'"),
 'geo':      dict(hf="'Montserrat'", hw=800, ls='-.03em', lh=1.06, tt='none', sc=.88, ems='normal', emw=800, bf="'Open Sans'"),
 'human':    dict(hf="'Fira Sans'", hw=800, ls='-.02em', lh=1.05, tt='none', sc=.97, ems='normal', emw=800, bf="'Fira Sans'"),
 'bookish':  dict(hf="'Cardo'", hw=700, ls='-.01em', lh=1.06, tt='none', sc=1.0, ems='italic', emw=400, bf="'Inter'"),
}

def _rgb(hx):
    hx = hx.lstrip('#'); return [int(hx[i:i+2], 16) for i in (0, 2, 4)]
def _hex(c): return '#%02X%02X%02X' % tuple(max(0, min(255, round(v))) for v in c)
def _lum(hx):
    f = lambda v: (v/255/12.92) if v/255 <= .03928 else ((v/255+.055)/1.055) ** 2.4
    r, g, b = (f(v) for v in _rgb(hx)); return .2126*r + .7152*g + .0722*b
def _con(a, b):
    la, lb = _lum(a), _lum(b); return (max(la, lb) + .05) / (min(la, lb) + .05)
def _mix(a, b, t): return _hex([x + (y - x) * t for x, y in zip(_rgb(a), _rgb(b))])
def _ensure(fg, bg, target):
    # move fg away from bg (darker on light pages, lighter on dark pages) until it reads
    to = '#000000' if _lum(bg) > .4 else '#FFFFFF'
    n = 0
    while _con(fg, bg) < target and n < 40:
        fg = _mix(fg, to, .08); n += 1
    return fg

SIZES = {'ig': (1080, 1350), 'pin': (1000, 1500), 'x': (1600, 900)}
_cache = {}

def img(name):
    if name not in _cache:
        p = os.path.join(KIT, 'lib', name)
        ext = 'png' if name.lower().endswith('png') else 'jpeg'
        _cache[name] = f'data:image/{ext};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    return _cache[name]

def esc(s): return html.escape(s or '')

FONTS = [('Plus Jakarta Sans', 'plus-jakarta-sans-latin-%d-normal.woff2', 'normal', w) for w in (400, 500, 700, 800)] + \
        [('Fraunces', 'fraunces-latin-%d-' + st + '.woff2', st, w) for w in (600, 700) for st in ('normal', 'italic')]
_ff = None
def fontface():
    global _ff
    if _ff is None:
        out = []
        for fam, pat, st, wt in FONTS:
            fp = os.path.join(KIT, 'fonts', pat % wt)
            if os.path.exists(fp):
                data = base64.b64encode(open(fp, 'rb').read()).decode()
                out.append(f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{wt};src:url(data:font/woff2;base64,{data}) format('woff2')}}")
        _ff = ''.join(out)
    return _ff

def base_css(w, h, acc, k):
    return fontface() + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;overflow:hidden;font-family:var(--bf),'Inter',sans-serif;color:var(--ink);background:var(--bg)}}
.c{{position:relative;width:{w}px;height:{h}px;overflow:hidden}}
.bg{{position:absolute;background-size:cover;background-position:center}}
.tag{{display:inline-block;align-self:flex-start;width:fit-content;background:var(--brand);color:var(--onbrand);font-weight:800;letter-spacing:.12em;font-size:{22*k:.0f}px;padding:.55em 1.1em;border-radius:999px;text-transform:uppercase}}
.tag.light{{background:#fff;color:#16302B}}
h1{{font-family:var(--hf),sans-serif;font-weight:var(--hw);line-height:var(--hlh);letter-spacing:var(--hls);text-transform:var(--htt)}}
h1 em{{font-style:var(--ems);font-weight:var(--emw);color:var(--acc)}}
.onbrand h1 em{{color:var(--pop);text-decoration:var(--popdec);text-decoration-thickness:.08em;text-underline-offset:.12em}}
.tag,.br,.url{{font-family:'Inter',sans-serif}}
.ctr{{text-align:center}}.ctr .tag{{align-self:center}}
.onphoto h1 em{{color:var(--glow)}}
.sub{{line-height:1.38;color:var(--muted)}}
.src{{color:var(--faint);margin-top:{16*k:.0f}px;font-size:{24*k:.0f}px}}
.ft{{display:flex;align-items:center;justify-content:space-between}}
.br{{display:flex;align-items:center;gap:{12*k:.0f}px;font-weight:800;font-size:{29*k:.0f}px;letter-spacing:-.02em}}
.br svg{{width:{44*k:.0f}px;height:{44*k:.0f}px}}
.url{{font-weight:700;font-size:{25*k:.0f}px}}
.badge{{position:absolute;width:{190*k:.0f}px;height:{190*k:.0f}px;border-radius:50%;background:var(--acc);color:var(--onacc);font-family:'Inter';display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:{30*k:.0f}px;line-height:1.05;padding:{18*k:.0f}px;transform:rotate(-8deg);box-shadow:0 {10*k:.0f}px {30*k:.0f}px rgba(0,0,0,.25)}}
"""

CUR = {}
def footer(k, light=False):
    if CUR.get('mark') == 'corner':
        # Dec 10: modern posts carry a small brand mark, not a footer bar
        col = '#fff' if light is True else ('var(--onbrand)' if light == 'brand' else 'var(--ink)')
        fill = 'rgba(255,255,255,.22)' if light is True else ('color-mix(in srgb,var(--onbrand) 22%,transparent)' if light == 'brand' else 'var(--brand)')
        icon = ICON.replace('fill="#0B3B44"', f'style="fill:{fill}"')
        return f'<div class="ft" style="color:{col};opacity:.9"><div class="br" style="font-size:{24*k:.0f}px">{icon}<span>Hingewell Co</span></div></div>'
    if light == 'brand':
        col = url = 'var(--onbrand)'; line = 'color-mix(in srgb,var(--onbrand) 35%,transparent)'
        icon = ICON.replace('fill="#0B3B44"', 'style="fill:color-mix(in srgb,var(--onbrand) 20%,transparent)"')
    elif light:
        col = url = '#fff'; line = 'rgba(255,255,255,.35)'
        icon = ICON.replace('fill="#0B3B44"', 'style="fill:rgba(255,255,255,.18)"')
    else:
        col = 'var(--ink)'; url = 'var(--brand)'; line = 'var(--line)'
        icon = ICON.replace('fill="#0B3B44"', 'style="fill:var(--brand)"')
    return f'<div class="ft" style="border-top:2px solid {line};padding-top:{26*k:.0f}px;color:{col}"><div class="br">{icon}<span>Hingewell Co</span></div><div class="url" style="color:{url}">hingewellco.com</div></div>'

def textblock(p, k, hsize, light=False, tagcls='tag'):
    subc = 'rgba(255,255,255,.88)' if light else 'var(--muted)'
    srcc = 'rgba(255,255,255,.65)' if light else 'var(--faint)'
    big = f'<div style="font-family:var(--hf);font-weight:var(--hw);font-size:{hsize*2.3:.0f}px;line-height:.9;letter-spacing:-.04em;color:var(--acc);margin-top:{24*k:.0f}px">{p["big"]}</div>' if p.get('big') else ''
    hs = hsize * (0.72 if p.get('big') else 1)
    src = f'<div class="src" style="color:{srcc}">{esc(p.get("source"))}</div>' if p.get('source') else ''
    tagh = f'<span class="{tagcls}">{esc(p.get("tag"))}</span>' if p.get('tag') else ''
    return (f'{tagh}{big}'
            f'<h1 style="font-size:{hs:.0f}px;margin-top:{(16 if big else (30 if p.get("tag") else 0))*k:.0f}px">{p["headline"]}</h1>'
            f'<div class="sub" style="font-size:{38*k:.0f}px;margin-top:{20*k:.0f}px;color:{subc}">{esc(p.get("sub"))}</div>{src}')

def badge(p, k, style):
    return f'<div class="badge" style="{style}">{esc(p["badge"])}</div>' if p.get('badge') else ''

# ---------- layouts ----------
def L_classic(p, w, h, k, land):
    if land:
        ph = f'<div class="bg" style="left:0;top:0;width:{w*0.47:.0f}px;height:{h}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        tx = f'<div style="position:absolute;left:{w*0.47:.0f}px;top:0;right:0;bottom:0;padding:{60*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,78*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
        return ph + tx + badge(p, k, f'left:{w*0.47-110*k:.0f}px;top:{40*k:.0f}px')
    phh = h * (0.58 if h / w < 1.3 else 0.60) if not p.get('sub') or len(p.get('sub','')) < 90 else h * (0.52 if h / w < 1.3 else 0.55)
    ph = f'<div class="bg" style="left:0;top:0;width:{w}px;height:{phh:.0f}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
    tx = f'<div style="position:absolute;left:0;right:0;top:{phh-24*k:.0f}px;bottom:0;padding:0 {62*k:.0f}px {50*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,82*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    return ph + tx + badge(p, k, f'right:{50*k:.0f}px;top:{phh-150*k:.0f}px')

def L_full(p, w, h, k, land):
    ph = f'<div class="bg" style="inset:0;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
    if land:
        shade = f'<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,34,31,.92) 0%,rgba(14,34,31,.75) 42%,rgba(14,34,31,0) 75%)"></div>'
        tx = f'<div style="position:absolute;left:0;top:0;bottom:0;width:{w*0.55:.0f}px;padding:{60*k:.0f}px;display:flex;flex-direction:column;color:#fff" class="onphoto">{textblock(p,k,80*k,True,"tag light")}<div style="margin-top:auto">{footer(k,True)}</div></div>'
    else:
        shade = f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,31,0) 25%,rgba(14,34,31,.6) 50%,rgba(14,34,31,.94) 78%)"></div>'
        tx = f'<div style="position:absolute;left:0;right:0;bottom:0;padding:{62*k:.0f}px;display:flex;flex-direction:column;color:#fff" class="onphoto">{textblock(p,k,90*k,True,"tag light")}<div style="margin-top:{40*k:.0f}px">{footer(k,True)}</div></div>'
    return ph + shade + tx + badge(p, k, f'right:{50*k:.0f}px;top:{50*k:.0f}px')

def L_stat(p, w, h, k, land):
    bgc = f'<div style="position:absolute;inset:0;background:var(--brand)"></div>'
    d = (h * 0.62 if land else w * 0.5)
    circ = (f'<div class="bg" style="width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;border:{12*k:.0f}px solid var(--pop);'
            + (f'right:{70*k:.0f}px;top:{(h-d)/2:.0f}px;' if land else f'right:{-d*0.12:.0f}px;top:{60*k:.0f}px;')
            + f'background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>')
    num = f'<div style="font-family:var(--hf);font-weight:var(--hw);font-size:{(230 if land else 250)*k:.0f}px;line-height:.85;letter-spacing:-.05em;color:var(--pop)">{p.get("big","")}</div>'
    hs = 70 * k if land else 74 * k
    src = f'<div class="src" style="color:var(--onbrand);opacity:.7">{esc(p.get("source"))}</div>' if p.get('source') else ''
    body = (f'{_tagb(p)}<div style="height:{(30 if land else 40)*k:.0f}px"></div>{num}'
            f'<h1 style="color:var(--onbrand);font-size:{hs:.0f}px;margin-top:{24*k:.0f}px">{p["headline"]}</h1>'
            f'<div class="sub" style="color:var(--onbrand);opacity:.85;font-size:{32*k:.0f}px;margin-top:{18*k:.0f}px">{esc(p.get("sub"))}</div>{src}')
    if land:
        tx = f'<div style="position:absolute;left:0;top:0;bottom:0;width:{w-d-140*k:.0f}px;padding:{60*k:.0f}px;display:flex;flex-direction:column">{body}<div style="margin-top:auto">{footer(k,'brand')}</div></div>'
    else:
        tx = f'<div style="position:absolute;left:0;right:0;top:{d*0.62 + (d*0.38 if len(p.get("big",""))>4 else 0):.0f}px;bottom:0;padding:{62*k:.0f}px;display:flex;flex-direction:column">{body}<div style="margin-top:auto">{footer(k,'brand')}</div></div>'
    return bgc + circ + tx

def L_zoom(p, w, h, k, land):
    z = p.get('zoom', {'x': 50, 'y': 50, 'scale': 2.5})
    if land:
        pw_, ph_ = w * 0.55, h
    else:
        pw_, ph_ = w, h * 0.56
    ph = f'<div class="bg" style="left:0;top:0;width:{pw_:.0f}px;height:{ph_:.0f}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
    d = (h * 0.42 if land else w * 0.42)
    # target point in the photo frame
    tx_, ty_ = pw_ * z['x'] / 100, ph_ * z['y'] / 100
    cx = (pw_ - d - 40 * k) if land else (w - d - 50 * k)
    cy = (h - d - 50 * k) if land else (ph_ - d - 30 * k)
    sc = z.get('scale', 2.5)
    bs = f'{pw_*sc:.0f}px {ph_*sc:.0f}px'
    bp = f'{-(tx_*sc - d/2):.0f}px {-(ty_*sc - d/2):.0f}px'
    ring = (f'<div style="position:absolute;left:{tx_-40*k:.0f}px;top:{ty_-40*k:.0f}px;width:{80*k:.0f}px;height:{80*k:.0f}px;border-radius:50%;border:{6*k:.0f}px solid #fff;box-shadow:0 0 0 {3*k:.0f}px var(--acc)"></div>')
    line = (f'<svg style="position:absolute;left:0;top:0" width="{w}" height="{h}"><line x1="{tx_:.0f}" y1="{ty_:.0f}" x2="{cx+d/2:.0f}" y2="{cy+d/2:.0f}" stroke="white" stroke-width="{6*k:.0f}" stroke-dasharray="{14*k:.0f} {10*k:.0f}"/></svg>')
    circ = (f'<div style="position:absolute;left:{cx:.0f}px;top:{cy:.0f}px;width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;'
            f'background-image:url({img(p["photo"])});background-size:{bs};background-position:{bp};border:{12*k:.0f}px solid #fff;box-shadow:0 0 0 {6*k:.0f}px var(--acc),0 {14*k:.0f}px {40*k:.0f}px rgba(0,0,0,.35)"></div>')
    if land:
        tx = f'<div style="position:absolute;left:{w*0.55:.0f}px;top:0;right:0;bottom:0;padding:{56*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,72*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    else:
        tx = f'<div style="position:absolute;left:0;right:0;top:{ph_+40*k:.0f}px;bottom:0;padding:0 {62*k:.0f}px {50*k:.0f}px;display:flex;flex-direction:column;width:{w}px">{textblock(p,k,78*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    return ph + tx + line + ring + circ

def L_compare(p, w, h, k, land):
    lab = lambda t, c: f'<span style="position:absolute;left:{24*k:.0f}px;bottom:{24*k:.0f}px;background:{c};color:{"var(--onacc)" if "acc" in c else "#fff"};font-family:Inter;font-weight:800;font-size:{28*k:.0f}px;padding:.45em .95em;border-radius:999px">{esc(t)}</span>'
    if land:
        cw, chh = w * 0.3, h
        a = f'<div class="bg" style="left:0;top:0;width:{cw:.0f}px;height:{chh:.0f}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}">{lab(p.get("label1",""),"rgba(30,30,30,.72)")}</div>'
        b = f'<div class="bg" style="left:{cw+8*k:.0f}px;top:0;width:{cw:.0f}px;height:{chh:.0f}px;background-image:url({img(p["photo2"])});background-position:{p.get("pos2","center")}">{lab(p.get("label2",""),"var(--acc)")}</div>'
        tx = f'<div style="position:absolute;left:{cw*2+8*k:.0f}px;top:0;right:0;bottom:0;padding:{56*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,64*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    else:
        cw, chh = (w - 8 * k) / 2, h * 0.5
        a = f'<div class="bg" style="left:0;top:0;width:{cw:.0f}px;height:{chh:.0f}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}">{lab(p.get("label1",""),"rgba(30,30,30,.72)")}</div>'
        b = f'<div class="bg" style="left:{cw+8*k:.0f}px;top:0;width:{cw:.0f}px;height:{chh:.0f}px;background-image:url({img(p["photo2"])});background-position:{p.get("pos2","center")}">{lab(p.get("label2",""),"var(--acc)")}</div>'
        tx = f'<div style="position:absolute;left:0;right:0;top:{chh+44*k:.0f}px;bottom:0;padding:0 {62*k:.0f}px {50*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,80*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    return a + b + tx

def L_myth(p, w, h, k, land):
    myth = (f'<div style="font-weight:800;font-size:{24*k:.0f}px;letter-spacing:.14em;color:var(--acc);text-transform:uppercase">Myth</div>'
            f'<div style="font-family:var(--hf);font-weight:var(--hw);font-size:{(46 if land else 52)*k:.0f}px;line-height:1.1;color:var(--faint);text-decoration:line-through;text-decoration-color:var(--acc);text-decoration-thickness:{6*k:.0f}px;margin-top:{10*k:.0f}px">{esc(p.get("myth"))}</div>'
            f'<div style="font-weight:800;font-size:{24*k:.0f}px;letter-spacing:.14em;color:var(--brand);text-transform:uppercase;margin-top:{(28 if land else 40)*k:.0f}px">What the research says</div>')
    hs = (66 if land else 86) * k
    src = f'<div class="src">{esc(p.get("source"))}</div>' if p.get('source') else ''
    body = (myth + f'<h1 style="font-size:{hs:.0f}px;margin-top:{12*k:.0f}px">{p["headline"]}</h1>'
            f'<div class="sub" style="font-size:{31*k:.0f}px;margin-top:{18*k:.0f}px">{esc(p.get("sub"))}</div>{src}')
    if land:
        ph = f'<div class="bg" style="right:0;top:0;width:{w*0.36:.0f}px;height:{h}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        tx = f'<div style="position:absolute;left:0;top:0;bottom:0;width:{w*0.64:.0f}px;padding:{56*k:.0f}px;display:flex;flex-direction:column">{body}<div style="margin-top:auto">{footer(k)}</div></div>'
    else:
        phh = h * 0.3
        ph = f'<div class="bg" style="left:0;bottom:0;width:{w}px;height:{phh:.0f}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        tx = f'<div style="position:absolute;left:0;right:0;top:0;height:{h-phh:.0f}px;padding:{64*k:.0f}px {62*k:.0f}px {36*k:.0f}px;display:flex;flex-direction:column"><div style="margin:auto 0">{body}</div><div>{footer(k)}</div></div>'
    return ph + tx

def L_layered(p, w, h, k, land):
    ph = f'<div class="bg" style="inset:0;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")};filter:saturate(.9)"></div>'
    if land:
        card_w, card_h = w * 0.26, h * 0.62
        card = (f'<div class="bg" style="left:{w*0.06:.0f}px;top:{(h-card_h)/2:.0f}px;width:{card_w:.0f}px;height:{card_h:.0f}px;background-image:url({img(p["photo2"])});background-position:{p.get("pos2","center")};'
                f'border:{14*k:.0f}px solid #fff;transform:rotate(-4deg);box-shadow:0 {18*k:.0f}px {50*k:.0f}px rgba(0,0,0,.4)"></div>')
        panel = f'<div style="position:absolute;right:{40*k:.0f}px;top:{40*k:.0f}px;bottom:{40*k:.0f}px;width:{w*0.5:.0f}px;background:var(--bg);border-radius:{28*k:.0f}px;padding:{50*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,64*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    else:
        card_w, card_h = w * 0.44, w * 0.52
        card = (f'<div class="bg" style="right:{50*k:.0f}px;top:{60*k:.0f}px;width:{card_w:.0f}px;height:{card_h:.0f}px;background-image:url({img(p["photo2"])});background-position:{p.get("pos2","center")};'
                f'border:{14*k:.0f}px solid #fff;transform:rotate(4deg);box-shadow:0 {18*k:.0f}px {50*k:.0f}px rgba(0,0,0,.4)"></div>')
        panel = f'<div style="position:absolute;left:{40*k:.0f}px;right:{40*k:.0f}px;bottom:{40*k:.0f}px;background:var(--bg);border-radius:{28*k:.0f}px;padding:{50*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,72*k)}<div style="margin-top:{36*k:.0f}px">{footer(k)}</div></div>'
    return ph + card + panel

def _tagb(p):
    if not p.get('tag'): return ''
    return f'<span class="tag" style="background:var(--onbrand);color:var(--brand)">{esc(p.get("tag"))}</span>'

def L_words(p, w, h, k, land):
    d = h * 0.95 if land else w * 0.95
    deco = (f'<div style="position:absolute;inset:0;background:var(--brand)"></div>'
            f'<div style="position:absolute;right:{-d*0.3:.0f}px;top:{-d*0.32:.0f}px;width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;background:var(--pop);opacity:.16"></div>'
            f'<div style="position:absolute;left:{-d*0.18:.0f}px;bottom:{-d*0.3:.0f}px;width:{d*0.6:.0f}px;height:{d*0.6:.0f}px;border-radius:50%;border:{10*k:.0f}px solid var(--pop);opacity:.3"></div>')
    hs = (100 if land else 122) * k
    body = (f'{_tagb(p)}<h1 style="color:var(--onbrand);font-size:{hs:.0f}px;margin-top:{36*k:.0f}px">{p["headline"]}</h1>'
            f'<div class="sub" style="color:var(--onbrand);opacity:.9;font-size:{(34 if land else 38)*k:.0f}px;margin-top:{28*k:.0f}px;max-width:{(w*0.7 if land else w):.0f}px">{esc(p.get("sub"))}</div>')
    return deco + f'<div class="onbrand" style="position:absolute;inset:0;padding:{70*k:.0f}px;display:flex;flex-direction:column"><div style="margin:auto 0;display:flex;flex-direction:column">{body}</div>{footer(k,"brand")}</div>'

def L_arch(p, w, h, k, land):
    if land:
        aw, ah = w * 0.3, h * 0.84; ax, ay = 80 * k, h - ah
    else:
        aw, ah = w * 0.66, h * 0.5; ax, ay = (w - aw) / 2, 70 * k
    rad = f'{aw/2:.0f}px {aw/2:.0f}px 0 0'
    arch = (f'<div style="position:absolute;left:{ax+20*k:.0f}px;top:{ay-20*k:.0f}px;width:{aw:.0f}px;height:{ah:.0f}px;border-radius:{rad};border:{7*k:.0f}px solid var(--acc)"></div>'
            f'<div class="bg" style="left:{ax:.0f}px;top:{ay:.0f}px;width:{aw:.0f}px;height:{ah:.0f}px;border-radius:{rad};background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>')
    if land:
        tx = f'<div style="position:absolute;left:{ax+aw+90*k:.0f}px;top:0;right:0;bottom:0;padding:{60*k:.0f}px {60*k:.0f}px {60*k:.0f}px 0;display:flex;flex-direction:column">{textblock(p,k,76*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    else:
        tx = f'<div class="ctr" style="position:absolute;left:0;right:0;top:{ay+ah+44*k:.0f}px;bottom:0;padding:0 {62*k:.0f}px {50*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,88*k)}<div style="margin-top:auto;text-align:left">{footer(k)}</div></div>'
    return arch + tx

def L_steps(p, w, h, k, land):
    fs = (34 if land else 46) * k
    rows = ''.join(
        f'<div style="display:flex;align-items:center;gap:{22*k:.0f}px;margin-top:{(20 if land else 34)*k:.0f}px">'
        f'<div style="flex:none;width:{(66 if land else 88)*k:.0f}px;height:{(66 if land else 88)*k:.0f}px;border-radius:50%;background:var(--brand);color:var(--onbrand);display:flex;align-items:center;justify-content:center;font-family:var(--hf);font-weight:var(--hw);font-size:{(34 if land else 44)*k:.0f}px">{i+1}</div>'
        f'<div style="font-size:{fs:.0f}px;font-weight:600;line-height:1.25">{esc(t)}</div></div>' for i, t in enumerate(p.get('steps', [])))
    head = f'<span class="tag">{esc(p.get("tag"))}</span><h1 style="font-size:{(60 if land else 84)*k:.0f}px;margin:{(22 if land else 30)*k:.0f}px 0 {(8 if land else 16)*k:.0f}px">{p["headline"]}</h1>'
    if land:
        ph = f'<div class="bg" style="left:0;top:0;width:{w*0.38:.0f}px;height:{h}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        tx = f'<div style="position:absolute;left:{w*0.38:.0f}px;top:0;right:0;bottom:0;padding:{54*k:.0f}px;display:flex;flex-direction:column">{head}{rows}<div style="margin-top:auto">{footer(k)}</div></div>'
    else:
        phh = h * 0.36
        ph = f'<div class="bg" style="left:0;top:0;width:{w}px;height:{phh:.0f}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        tx = f'<div style="position:absolute;left:0;right:0;top:{phh-24*k:.0f}px;bottom:0;padding:0 {62*k:.0f}px {50*k:.0f}px;display:flex;flex-direction:column">{head}{rows}<div style="margin-top:auto">{footer(k)}</div></div>'
    return ph + tx

def L_duotone(p, w, h, k, land):
    ph = (f'<div class="bg" style="inset:0;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")};filter:grayscale(1) contrast(1.15)"></div>'
          f'<div style="position:absolute;inset:0;background:var(--tint);mix-blend-mode:color"></div>'
          f'<div style="position:absolute;inset:0;background:var(--tint);opacity:.28"></div>')
    fr = f'<div style="position:absolute;inset:{26*k:.0f}px;border:{4*k:.0f}px solid rgba(255,255,255,.75)"></div>'
    if land:
        shade = '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.78) 0%,rgba(0,0,0,.55) 45%,rgba(0,0,0,0) 78%)"></div>'
        tx = f'<div class="onphoto" style="position:absolute;left:0;top:0;bottom:0;width:{w*0.58:.0f}px;padding:{76*k:.0f}px;display:flex;flex-direction:column;color:#fff">{textblock(p,k,78*k,True,"tag light")}<div style="margin-top:auto">{footer(k,True)}</div></div>'
    else:
        shade = '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 22%,rgba(0,0,0,.55) 50%,rgba(0,0,0,.86) 80%)"></div>'
        tx = f'<div class="onphoto" style="position:absolute;left:0;right:0;bottom:0;padding:{80*k:.0f}px;display:flex;flex-direction:column;color:#fff">{textblock(p,k,86*k,True,"tag light")}<div style="margin-top:{40*k:.0f}px">{footer(k,True)}</div></div>'
    return ph + shade + fr + tx

def L_bubble(p, w, h, k, land):
    hs = (66 if land else 98) * k
    bub = (f'<div class="onbrand" style="position:relative;background:var(--brand);border-radius:{56*k:.0f}px;padding:{(46 if land else 60)*k:.0f}px;display:flex;flex-direction:column;{f"width:{w*0.6:.0f}px" if land else ""}">'
           f'{_tagb(p)}<h1 style="color:var(--onbrand);font-size:{hs:.0f}px;margin-top:{28*k:.0f}px">{p["headline"]}</h1>'
           f'<div style="position:absolute;left:{110*k:.0f}px;bottom:{-58*k:.0f}px;width:0;height:0;border-right:{80*k:.0f}px solid transparent;border-top:{60*k:.0f}px solid var(--brand)"></div></div>')
    sub = f'<div class="sub" style="font-size:{(32 if land else 42)*k:.0f}px">{esc(p.get("sub"))}</div>'
    if land:
        d = h * 0.52
        circ = f'<div class="bg" style="right:{80*k:.0f}px;top:{(h-d)/2-50*k:.0f}px;width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;border:{12*k:.0f}px solid var(--acc);background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        return circ + f'<div style="position:absolute;inset:0;padding:{56*k:.0f}px;display:flex;flex-direction:column">{bub}<div style="margin-top:{84*k:.0f}px;max-width:{w*0.58:.0f}px">{sub}</div><div style="margin-top:auto">{footer(k)}</div></div>'
    d = 380 * k
    row = (f'<div style="display:flex;align-items:center;gap:{40*k:.0f}px;margin-top:{96*k:.0f}px">'
           f'<div style="flex:none;width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;border:{10*k:.0f}px solid var(--acc);background:url({img(p["photo"])}) {p.get("pos","center")}/cover"></div>{sub}</div>')
    return f'<div style="position:absolute;inset:0;padding:{84*k:.0f}px {62*k:.0f}px {50*k:.0f}px;display:flex;flex-direction:column">{bub}{row}<div style="margin-top:auto">{footer(k)}</div></div>'

def L_strip(p, w, h, k, land):
    names = p.get('photos') or [p['photo'], p.get('photo2', p['photo']), p.get('photo3', p['photo'])]
    poss = [p.get('pos', 'center'), p.get('pos2', 'center'), p.get('pos3', 'center')]
    gap = 18 * k
    if land:
        x0, y0, aw, ah = 56 * k, 56 * k, w * 0.46, h - 112 * k
    else:
        x0, y0, aw, ah = 62 * k, 60 * k, w - 124 * k, h * 0.52
    cw = (aw - 2 * gap) / 3
    offs = [0, 56 * k, 24 * k]
    cols = ''.join(
        f'<div class="bg" style="left:{x0+i*(cw+gap):.0f}px;top:{y0+offs[i]:.0f}px;width:{cw:.0f}px;height:{ah-56*k:.0f}px;border-radius:{cw/2 if i==1 else 30*k:.0f}px;'
        f'background-image:url({img(n)});background-position:{poss[i]}"></div>' for i, n in enumerate(names[:3]))
    dot = f'<div style="position:absolute;left:{x0+aw-70*k:.0f}px;top:{y0+ah-90*k:.0f}px;width:{110*k:.0f}px;height:{110*k:.0f}px;border-radius:50%;background:var(--acc);opacity:.9"></div>'
    if land:
        tx = f'<div style="position:absolute;left:{x0+aw+60*k:.0f}px;top:0;right:0;bottom:0;padding:{60*k:.0f}px {56*k:.0f}px {56*k:.0f}px 0;display:flex;flex-direction:column">{textblock(p,k,72*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    else:
        tx = f'<div style="position:absolute;left:0;right:0;top:{y0+ah+40*k:.0f}px;bottom:0;padding:0 {62*k:.0f}px {50*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,84*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
    return dot + cols + tx

def L_quiet(p, w, h, k, land):
    # Dec 10: a calm post with room to breathe. Photo does the work, a few words, small footer, no tag.
    ph = f'<div class="bg" style="inset:0;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
    if land:
        shade = '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,20,28,.82) 0%,rgba(8,20,28,.45) 40%,rgba(8,20,28,0) 65%)"></div>'
        box = f'position:absolute;left:0;top:0;bottom:0;width:{w*0.5:.0f}px;padding:{60*k:.0f}px'
        hs = 76 * k
    else:
        shade = '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,20,28,0) 52%,rgba(8,20,28,.55) 72%,rgba(8,20,28,.86) 100%)"></div>'
        box = f'position:absolute;left:0;right:0;bottom:0;top:0;padding:{64*k:.0f}px'
        hs = 84 * k
    sub = f'<div class="sub" style="font-size:{34*k:.0f}px;margin-top:{18*k:.0f}px;color:rgba(255,255,255,.9)">{esc(p.get("sub"))}</div>' if p.get('sub') else ''
    tx = (f'<div class="onphoto" style="{box};display:flex;flex-direction:column;color:#fff"><div style="margin-top:auto">'
          f'<h1 style="font-size:{hs:.0f}px;color:#fff">{p["headline"]}</h1>{sub}</div>'
          f'<div style="margin-top:{34*k:.0f}px;opacity:.92">{footer(k,True)}</div></div>')
    return ph + shade + tx

def L_card(p, w, h, k, land):
    # Dec 10: a text post from Hingewell Co, styled like a social post card (one voice, few words)
    icon = ICON.replace('fill="#0B3B44"', 'style="fill:var(--brand)"')
    fs = (52 if land else 64) * k
    card = (f'<div style="background:#fff;color:#16222A;border-radius:{36*k:.0f}px;padding:{(50 if land else 60)*k:.0f}px;box-shadow:0 {16*k:.0f}px {50*k:.0f}px rgba(0,0,0,.18);max-width:{(w*0.78 if land else w):.0f}px">'
            f'<div style="display:flex;align-items:center;gap:{18*k:.0f}px;font-family:Inter;margin-bottom:{30*k:.0f}px">'
            f'<div style="width:{84*k:.0f}px;height:{84*k:.0f}px;border-radius:50%;background:#EAF2F3;display:flex;align-items:center;justify-content:center"><div style="width:{52*k:.0f}px;height:{52*k:.0f}px">{icon}</div></div>'
            f'<div><div style="font-weight:800;font-size:{32*k:.0f}px">Hingewell Co</div><div style="color:#5E7174;font-size:{26*k:.0f}px">@hingewell</div></div></div>'
            f'<div style="font-family:var(--bf);font-weight:500;font-size:{fs:.0f}px;line-height:1.28;letter-spacing:-.01em">{p["headline"]}</div></div>')
    return f'<div style="position:absolute;inset:0;background:var(--bg);display:flex;align-items:center;justify-content:center;padding:{70*k:.0f}px">{card}</div>'

def L_cover(p, w, h, k, land):
    # Dec 10: first slide of a swipe set. The headline is the picture; small line and an arrow invite the swipe.
    hs = (96 if land else 118) * k
    sub = f'<div class="sub" style="font-size:{(32 if land else 38)*k:.0f}px;margin-top:{26*k:.0f}px">{esc(p.get("sub"))} <b style="color:var(--acc)">&rarr;</b></div>'
    ph = ''
    if p.get('photo'):
        d = (h * 0.42 if land else w * 0.46)
        ph = f'<div class="bg" style="width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;{f"right:{70*k:.0f}px;top:{(h-d)/2:.0f}px" if land else f"left:{(w-d)/2:.0f}px;bottom:{110*k:.0f}px"};background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
    box = f'position:absolute;left:0;top:0;bottom:0;width:{(w*0.62 if land else w):.0f}px;padding:{70*k:.0f}px'
    return ph + f'<div style="{box};display:flex;flex-direction:column{";text-align:center;align-items:center" if not land else ""}"><div style="margin:{("auto 0" if land else "0")}">{_tagb(p) if p.get("tag") else ""}<h1 style="font-size:{hs:.0f}px;margin-top:{20*k:.0f}px">{p["headline"]}</h1>{sub}</div><div style="margin-top:auto;width:100%">{footer(k)}</div></div>'

LAYOUTS = {'card': L_card, 'cover': L_cover, 'quiet': L_quiet, 'classic': L_classic, 'full': L_full, 'stat': L_stat, 'zoom': L_zoom,
           'compare': L_compare, 'myth': L_myth, 'layered': L_layered,
           'words': L_words, 'arch': L_arch, 'steps': L_steps, 'duotone': L_duotone, 'bubble': L_bubble, 'strip': L_strip}

def page(p, kind):
    import re
    w, h = SIZES[kind]
    land = kind == 'x'
    k = (h / 900) if land else (w / 1080)
    t = dict(THEMES.get(p.get('theme', 'forest'), THEMES['forest']))
    if p.get('accent'): t['acc'] = ACCENTS.get(p['accent'], p['accent'])
    bg, ink = t['bg'], t['ink']
    # readable by rule: every color is nudged until it passes contrast
    t['acc'] = _ensure(t['acc'], bg, 3)
    t['brand'] = _ensure(t['brand'], t['onbrand'], 4.5)
    t['muted'] = _ensure(t.get('muted') or _mix(ink, bg, .2), bg, 7)
    t['faint'] = _ensure(t.get('faint') or _mix(ink, bg, .45), bg, 4.5)
    t['line'] = t.get('line') or _mix(ink, bg, .86)
    t['onacc'] = '#FFFFFF' if _con('#FFFFFF', t['acc']) >= 3 else '#1A1A1A'
    t['glow'] = t['acc'] if _lum(t['acc']) > .4 else '#FFC56B'
    if _con(t['acc'], t['brand']) >= 3: t['pop'], t['popdec'] = t['acc'], 'none'
    elif _con('#FFD98A', t['brand']) >= 3: t['pop'], t['popdec'] = '#FFD98A', 'none'
    else: t['pop'], t['popdec'] = t['onbrand'], 'underline'
    t['tint'] = t['brand'] if _lum(t['brand']) < .4 else t['acc'] if _lum(t['acc']) < .4 else '#3A2A1E'
    ty = TYPES.get(p.get('type', 'modern'), TYPES['modern'])
    t.update(hf=ty['hf'], hw=ty['hw'], hls=ty['ls'], hlh=ty['lh'], htt=ty['tt'], ems=ty['ems'], emw=ty['emw'], bf=ty['bf'])
    CUR.clear(); CUR['mark'] = p.get('mark', 'bar')
    body = LAYOUTS[p.get('layout', 'classic')](p, w, h, k, land)
    body = re.sub(r'(<h1 style="[^"]*?font-size:)(\d+)px', lambda m: f'{m.group(1)}{int(m.group(2))*ty["sc"]:.0f}px', body)
    vars_ = ';'.join(f'--{a}:{b}' for a, b in t.items())
    return f'<!doctype html><html><head><meta charset=utf-8><style>:root{{{vars_}}}{base_css(w,h,t["acc"],k)}</style></head><body><div class=c>{body}</div></body></html>'

os.makedirs(f'{D}/img', exist_ok=True)
only = sys.argv[2:] or None
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for p in posts:
        if only and p['id'] not in only: continue
        for kind, (w, h) in SIZES.items():
            pg = b.new_page(viewport={'width': w, 'height': h})
            pg.set_content(page(p, kind))
            pg.wait_for_timeout(150)
            pg.screenshot(path=f'{D}/img/{p["id"]}-{kind}.jpg', type='jpeg', quality=88)
            pg.close()
    b.close()
print('ok')
