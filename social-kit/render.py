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
sunrise, charcoal, lavender, mustard, rose, ocean, sage, midnight, paper), "accent" one of teal, amber, coral, sage (default teal),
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

SIZES = {'ig': (1080, 1350), 'pin': (1000, 1500), 'x': (1600, 900)}
_cache = {}

def img(name):
    if name not in _cache:
        p = os.path.join(KIT, 'lib', name)
        ext = 'png' if name.lower().endswith('png') else 'jpeg'
        _cache[name] = f'data:image/{ext};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    return _cache[name]

def esc(s): return html.escape(s or '')

def base_css(w, h, acc, k):
    return f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;overflow:hidden;font-family:'Inter',sans-serif;color:var(--ink);background:var(--bg)}}
.c{{position:relative;width:{w}px;height:{h}px;overflow:hidden}}
.bg{{position:absolute;background-size:cover;background-position:center}}
.tag{{display:inline-block;align-self:flex-start;width:fit-content;background:var(--brand);color:var(--onbrand);font-weight:800;letter-spacing:.12em;font-size:{22*k:.0f}px;padding:.55em 1.1em;border-radius:999px;text-transform:uppercase}}
.tag.light{{background:#fff;color:#16302B}}
h1{{font-family:'Inter Display','Inter',sans-serif;font-weight:800;line-height:1.03;letter-spacing:-.035em}}
h1 em{{font-style:normal;color:{acc}}}
.onphoto h1 em{{color:var(--glow)}}
.sub{{line-height:1.38;color:var(--muted)}}
.src{{color:var(--faint);margin-top:{16*k:.0f}px;font-size:{21*k:.0f}px}}
.ft{{display:flex;align-items:center;justify-content:space-between}}
.br{{display:flex;align-items:center;gap:{12*k:.0f}px;font-weight:800;font-size:{32*k:.0f}px;letter-spacing:-.02em}}
.br svg{{width:{44*k:.0f}px;height:{44*k:.0f}px}}
.url{{font-weight:700;font-size:{27*k:.0f}px}}
.badge{{position:absolute;width:{190*k:.0f}px;height:{190*k:.0f}px;border-radius:50%;background:{acc};color:#fff;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:{30*k:.0f}px;line-height:1.05;padding:{18*k:.0f}px;transform:rotate(-8deg);box-shadow:0 {10*k:.0f}px {30*k:.0f}px rgba(0,0,0,.25)}}
"""

def footer(k, light=False):
    col = '#fff' if light else 'var(--ink)'
    url = '#fff' if light else 'var(--brand)'
    line = 'rgba(255,255,255,.35)' if light else 'var(--line)'
    icon = ICON.replace('fill="#2F4F36"', 'style="fill:rgba(255,255,255,.18)"') if light else ICON.replace('fill="#2F4F36"', 'style="fill:var(--brand)"')
    return f'<div class="ft" style="border-top:2px solid {line};padding-top:{26*k:.0f}px;color:{col}"><div class="br">{icon}<span>Hingewell Co</span></div><div class="url" style="color:{url}">hingewellco.com</div></div>'

def textblock(p, k, hsize, light=False, tagcls='tag'):
    subc = 'rgba(255,255,255,.88)' if light else 'var(--muted)'
    srcc = 'rgba(255,255,255,.65)' if light else 'var(--faint)'
    big = f'<div style="font-family:Inter Display,Inter;font-weight:800;font-size:{hsize*2.3:.0f}px;line-height:.9;letter-spacing:-.04em;color:var(--acc);margin-top:{24*k:.0f}px">{p["big"]}</div>' if p.get('big') else ''
    hs = hsize * (0.72 if p.get('big') else 1)
    src = f'<div class="src" style="color:{srcc}">{esc(p.get("source"))}</div>' if p.get('source') else ''
    return (f'<span class="{tagcls}">{esc(p.get("tag"))}</span>{big}'
            f'<h1 style="font-size:{hs:.0f}px;margin-top:{(16 if big else 30)*k:.0f}px">{p["headline"]}</h1>'
            f'<div class="sub" style="font-size:{33*k:.0f}px;margin-top:{20*k:.0f}px;color:{subc}">{esc(p.get("sub"))}</div>{src}')

def badge(p, k, style):
    return f'<div class="badge" style="{style}">{esc(p["badge"])}</div>' if p.get('badge') else ''

# ---------- layouts ----------
def L_classic(p, w, h, k, land):
    if land:
        ph = f'<div class="bg" style="left:0;top:0;width:{w*0.47:.0f}px;height:{h}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        tx = f'<div style="position:absolute;left:{w*0.47:.0f}px;top:0;right:0;bottom:0;padding:{60*k:.0f}px;display:flex;flex-direction:column">{textblock(p,k,78*k)}<div style="margin-top:auto">{footer(k)}</div></div>'
        return ph + tx + badge(p, k, f'left:{w*0.47-110*k:.0f}px;top:{40*k:.0f}px')
    phh = h * (0.52 if h / w < 1.3 else 0.55)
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
    circ = (f'<div class="bg" style="width:{d:.0f}px;height:{d:.0f}px;border-radius:50%;border:{12*k:.0f}px solid var(--acc);'
            + (f'right:{70*k:.0f}px;top:{(h-d)/2:.0f}px;' if land else f'right:{-d*0.12:.0f}px;top:{60*k:.0f}px;')
            + f'background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>')
    num = f'<div style="font-family:Inter Display,Inter;font-weight:800;font-size:{(230 if land else 250)*k:.0f}px;line-height:.85;letter-spacing:-.05em;color:var(--acc)">{p.get("big","")}</div>'
    hs = 70 * k if land else 74 * k
    src = f'<div class="src" style="color:rgba(255,255,255,.6)">{esc(p.get("source"))}</div>' if p.get('source') else ''
    body = (f'<span class="tag" style="background:var(--onbrand);color:var(--brand)">{esc(p.get("tag"))}</span><div style="height:{(30 if land else 40)*k:.0f}px"></div>{num}'
            f'<h1 style="color:var(--onbrand);font-size:{hs:.0f}px;margin-top:{24*k:.0f}px">{p["headline"]}</h1>'
            f'<div class="sub" style="color:var(--onbrand);opacity:.85;font-size:{32*k:.0f}px;margin-top:{18*k:.0f}px">{esc(p.get("sub"))}</div>{src}')
    if land:
        tx = f'<div style="position:absolute;left:0;top:0;bottom:0;width:{w-d-140*k:.0f}px;padding:{60*k:.0f}px;display:flex;flex-direction:column">{body}<div style="margin-top:auto">{footer(k,True)}</div></div>'
    else:
        tx = f'<div style="position:absolute;left:0;right:0;top:{d*0.62:.0f}px;bottom:0;padding:{62*k:.0f}px;display:flex;flex-direction:column">{body}<div style="margin-top:auto">{footer(k,True)}</div></div>'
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
    lab = lambda t, c: f'<span style="position:absolute;left:{24*k:.0f}px;bottom:{24*k:.0f}px;background:{c};color:#fff;font-weight:800;font-size:{28*k:.0f}px;padding:.45em .95em;border-radius:999px">{esc(t)}</span>'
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
            f'<div style="font-family:Inter Display,Inter;font-weight:700;font-size:{(46 if land else 52)*k:.0f}px;line-height:1.1;color:var(--faint);text-decoration:line-through;text-decoration-color:var(--acc);text-decoration-thickness:{6*k:.0f}px;margin-top:{10*k:.0f}px">{esc(p.get("myth"))}</div>'
            f'<div style="font-weight:800;font-size:{24*k:.0f}px;letter-spacing:.14em;color:var(--brand);text-transform:uppercase;margin-top:{(28 if land else 40)*k:.0f}px">What the research says</div>')
    hs = (66 if land else 74) * k
    src = f'<div class="src">{esc(p.get("source"))}</div>' if p.get('source') else ''
    body = (myth + f'<h1 style="font-size:{hs:.0f}px;margin-top:{12*k:.0f}px">{p["headline"]}</h1>'
            f'<div class="sub" style="font-size:{31*k:.0f}px;margin-top:{18*k:.0f}px">{esc(p.get("sub"))}</div>{src}')
    if land:
        ph = f'<div class="bg" style="right:0;top:0;width:{w*0.36:.0f}px;height:{h}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        tx = f'<div style="position:absolute;left:0;top:0;bottom:0;width:{w*0.64:.0f}px;padding:{56*k:.0f}px;display:flex;flex-direction:column">{body}<div style="margin-top:auto">{footer(k)}</div></div>'
    else:
        phh = h * 0.3
        ph = f'<div class="bg" style="left:0;bottom:0;width:{w}px;height:{phh:.0f}px;background-image:url({img(p["photo"])});background-position:{p.get("pos","center")}"></div>'
        tx = f'<div style="position:absolute;left:0;right:0;top:0;height:{h-phh:.0f}px;padding:{64*k:.0f}px {62*k:.0f}px {36*k:.0f}px;display:flex;flex-direction:column">{body}<div style="margin-top:auto">{footer(k)}</div></div>'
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

LAYOUTS = {'classic': L_classic, 'full': L_full, 'stat': L_stat, 'zoom': L_zoom,
           'compare': L_compare, 'myth': L_myth, 'layered': L_layered}

def page(p, kind):
    w, h = SIZES[kind]
    land = kind == 'x'
    k = (h / 900) if land else (w / 1080)
    t = dict(THEMES.get(p.get('theme', 'forest'), THEMES['forest']))
    if p.get('accent'): t['acc'] = ACCENTS.get(p['accent'], p['accent'])
    acc = t['acc']
    body = LAYOUTS[p.get('layout', 'classic')](p, w, h, k, land)
    def _lum(hx):
        hx = hx.lstrip('#')
        if len(hx) != 6: return 1
        r, g, b = (int(hx[i:i+2], 16) / 255 for i in (0, 2, 4))
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    t['glow'] = t['acc'] if _lum(t['acc']) > 0.45 else '#FFC56B'
    vars_ = ';'.join(f'--{a}:{b}' for a, b in t.items())
    return f'<!doctype html><html><head><meta charset=utf-8><style>:root{{{vars_}}}{base_css(w,h,acc,k)}</style></head><body><div class=c>{body}</div></body></html>'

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
