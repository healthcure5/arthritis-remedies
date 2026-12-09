import json, sys, os, base64, html
from playwright.sync_api import sync_playwright
import os
KIT=os.path.dirname(os.path.abspath(__file__))

day = sys.argv[1]
D = os.path.join(KIT,'days',day)
posts = json.load(open(f'{D}/posts.json'))
icon = open(os.path.join(KIT,'icon.svg')).read()

def b64(p):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter','DM Sans',sans-serif;background:#F6F0E6;color:#16302B}
.c{width:%(w)spx;height:%(h)spx;position:relative;overflow:hidden;background:#F6F0E6;display:flex;%(dir)s}
.ph{%(phs)s;background-size:cover;background-position:center;position:relative}
.tx{flex:1;display:flex;flex-direction:column;padding:%(pad)spx;position:relative}
.tag{position:absolute;top:-%(tagoff)spx;left:%(pad)spx;background:#1E4A44;color:#fff;font-weight:800;letter-spacing:.12em;font-size:%(tag)spx;padding:.55em 1.1em;border-radius:999px}
.xtag{position:static;display:inline-block;align-self:flex-start;margin-bottom:28px}
h1{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:%(h1)spx;line-height:1.02;letter-spacing:-.035em;margin-top:%(h1top)spx}
h1 em{font-style:normal;color:#2E8079}
.big{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:%(big)spx;line-height:.9;letter-spacing:-.04em;color:#2E8079;margin-top:%(h1top)spx}
.sub{font-size:%(sub)spx;line-height:1.35;color:#3D4B47;margin-top:%(subtop)spx}
.src{font-size:%(src)spx;color:#7A8582;margin-top:18px}
.ft{margin-top:auto;border-top:2px solid #DCD3C5;padding-top:%(ftpad)spx;display:flex;align-items:center;justify-content:space-between}
.br{display:flex;align-items:center;gap:14px;font-weight:800;font-size:%(br)spx;color:#16302B;letter-spacing:-.02em}
.br svg{width:%(ic)spx;height:%(ic)spx}
.url{font-weight:700;font-size:%(url)spx;color:#1E4A44}
"""

SIZES = {
 'ig':  dict(w=1080,h=1350,dir='flex-direction:column',phs='height:700px',pad=64,tagoff=24,tag=22,h1=84,h1top=40,big=200,sub=34,subtop=22,src=22,ftpad=30,br=34,ic=46,url=28),
 'pin': dict(w=1000,h=1500,dir='flex-direction:column',phs='height:820px',pad=60,tagoff=24,tag=22,h1=82,h1top=42,big=200,sub=34,subtop=22,src=22,ftpad=30,br=34,ic=46,url=28),
 'x':   dict(w=1600,h=900,dir='flex-direction:row',phs='width:760px;height:900px',pad=64,tagoff=0,tag=22,h1=80,h1top=0,big=190,sub=34,subtop=24,src=22,ftpad=28,br=34,ic=46,url=28),
}

def page(p, kind):
    s = SIZES[kind]
    css = CSS % s
    tag_cls = 'tag xtag' if kind == 'x' else 'tag'
    head = f'<div class="big">{p["big"]}</div><h1 style="font-size:{int(s["h1"]*0.7)}px;margin-top:14px">{p["headline"]}</h1>' if p.get('big') else f'<h1>{p["headline"]}</h1>'
    src = f'<div class="src">{html.escape(p["source"])}</div>' if p.get('source') else ''
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>
<div class=c><div class=ph style="background-image:url('{b64(os.path.join(KIT,'lib',p['photo']))}');background-position:{p.get('pos','center')}"></div>
<div class=tx><span class="{tag_cls}">{html.escape(p['tag'])}</span>{head}<div class=sub>{html.escape(p['sub'])}</div>{src}
<div class=ft><div class=br>{icon}<span>Hingewell Co</span></div><div class=url>hingewellco.com</div></div></div></div></body></html>"""

os.makedirs(f'{D}/img', exist_ok=True)
only = sys.argv[2:] or None
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for p in posts:
        if only and p['id'] not in only: continue
        for kind in ('ig', 'pin', 'x'):
            s = SIZES[kind]
            pg = b.new_page(viewport={'width': s['w'], 'height': s['h']})
            pg.set_content(page(p, kind))
            pg.wait_for_timeout(150)
            pg.screenshot(path=f'{D}/img/{p["id"]}-{kind}.jpg', type='jpeg', quality=88)
            pg.close()
    b.close()
print('ok')
