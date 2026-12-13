"""Hingewell Co modern post formats (approved by Mardochee Dec 13, 2026).
Usage: python3 modern.py days/dMMDD   (reads days/dMMDD/modern.json, writes days/dMMDD/img/ID.jpg at 1080x1350)
Formats: cover, search, texts, number, marker, note, poll, book, slidecover, slide. See days/samples1213/modern.json for one of each.
In text fields, <i>..</i> = gold or accent italic words, <em>..</em> = highlighter. Keep every fact sourced and true."""
import asyncio, os, base64
from playwright.async_api import async_playwright
import sys, json
K=os.path.dirname(os.path.abspath(__file__))+'/'
LIB=K+'lib/'; F=K+'fonts/'
ICON=open(K+'icon-mark.svg').read()
def ff(name,path,w,style='normal'): return f"@font-face{{font-family:'{name}';src:url('file://{path}');font-weight:{w};font-style:{style}}}"
CSS=''.join([ff('J',F+f'plus-jakarta-sans-latin-{w}-normal.woff2',w) for w in (400,500,700,800)]+
 [ff('Fr',F+'fraunces-latin-600-normal.woff2',600),ff('Fr',F+'fraunces-latin-700-normal.woff2',700),ff('Fr',F+'fraunces-latin-600-italic.woff2',600,'italic'),
  ff('Cv',F+'caveat-latin-700-normal.woff2',700),ff('AB',F+'archivo-black-latin-400-normal.woff2',400)]+
 [ff('In',F+f'inter-latin-{w}-normal.woff2',w) for w in (400,500,600)])+'''
*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1350px;overflow:hidden;font-family:J;position:relative;-webkit-font-smoothing:antialiased}
.mark{position:absolute;display:flex;align-items:center;gap:12px;font:700 26px J;letter-spacing:-.01em}.mark svg{width:40px;height:40px;border-radius:9px}
.bl{left:64px;bottom:56px}.br{right:64px;bottom:56px}.tl{left:64px;top:56px}
'''
def mark(pos='bl',color='#0B3B44',inv=False):
    ic=ICON
    if inv: ic=ic.replace('fill="#0B3B44"','fill="#ffffff"',1).replace('fill="#ffffff" fill-rule','fill="#0B3B44" fill-rule')
    return f'<div class="mark {pos}" style="color:{color}">{ic}<span>Hingewell Co</span></div>'

ARROW={'up':'<path d="M10 170 C 90 180, 200 150, 250 30" fill="none" stroke="#F6C766" stroke-width="9" stroke-linecap="round"/><path d="M206 62 L252 26 L270 80" fill="none" stroke="#F6C766" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
 'down':'<path d="M240 20 C 170 10, 80 40, 40 120" fill="none" stroke="#F6C766" stroke-width="9" stroke-linecap="round"/><path d="M22 76 L38 124 L84 108" fill="none" stroke="#F6C766" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'}
def cover(d): return f"""<style>body{{background:#111}}.ph{{position:absolute;inset:0;background:url('file://{LIB}{d['photo']}') {d.get('pos','center 30%')}/cover}}
.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,30,34,.55) 0,rgba(8,30,34,0) 22%,rgba(8,30,34,0) 46%,rgba(8,30,34,.93) 82%)}}
.top{{position:absolute;top:60px;left:64px;right:64px;display:flex;justify-content:space-between;color:#fff;font:700 24px J;letter-spacing:.16em;text-transform:uppercase}}
h1{{position:absolute;left:64px;right:64px;bottom:250px;color:#fff;font:600 {d.get('size',118)}px/0.98 Fr;letter-spacing:-.025em}}h1 i{{color:#F6C766}}
p{{position:absolute;left:64px;right:140px;bottom:140px;color:#EAF2F1;font:500 35px/1.35 J}}</style>
<div class="ph"></div><div class="g"></div><div class="top"><span>{d.get('kicker','Hingewell')}</span><span>{d.get('kicker2','')}</span></div>
<h1>{d['headline']}</h1><p>{d.get('sub','')}</p>{mark('bl','#fff',True)}"""
def search(d):
    rows=''.join(f'<div class="r"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7" fill="none" stroke="#8a9391" stroke-width="2"/><path d="M16.5 16.5L21 21" stroke="#8a9391" stroke-width="2" stroke-linecap="round"/></svg><span>{d["typed"]} <b>{s}</b></span></div>' for s in d['suggestions'])
    return f"""<style>body{{background:#F3EEE4}}.bar{{position:absolute;top:120px;left:64px;right:64px;background:#fff;border-radius:44px 44px 0 0;padding:34px 44px;font:400 44px In;color:#14201F;display:flex;align-items:center;gap:22px;box-shadow:0 18px 50px rgba(20,32,31,.12)}}
.bar svg{{width:44px;height:44px;flex:none}}.cur{{display:inline-block;width:3px;height:52px;background:#0B3B44;margin-left:2px;vertical-align:-10px}}
.dd{{position:absolute;top:232px;left:64px;right:64px;background:#fff;border-radius:0 0 44px 44px;padding:8px 44px 30px;border-top:2px solid #EEF0EF;box-shadow:0 30px 50px rgba(20,32,31,.12)}}
.r{{display:flex;align-items:center;gap:22px;padding:19px 0;font:400 39px In;color:#3c4745}}.r svg{{width:34px;height:34px;flex:none}}.r b{{font-weight:600;color:#14201F}}
h1{{position:absolute;left:64px;right:64px;top:790px;font:800 92px/1.02 J;letter-spacing:-.035em;color:#0B3B44}}h1 em{{font-style:normal;background:linear-gradient(transparent 62%,#F6C766 62%)}}
p{{position:absolute;left:64px;right:64px;top:1030px;font:500 36px/1.35 J;color:#4a5553}}</style>
<div class="bar"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7" fill="none" stroke="#0B3B44" stroke-width="2.2"/><path d="M16.5 16.5L21 21" stroke="#0B3B44" stroke-width="2.2" stroke-linecap="round"/></svg><span>{d['typed']}<span class="cur"></span></span></div>
<div class="dd">{rows}</div><h1>{d['headline']}</h1><p>{d.get('sub','')}</p>{mark('bl')}"""
def texts(d):
    ms=''.join(f'<div class="m {"b" if s=="me" else "a"}">{t}</div>' for s,t in d['messages'])
    return f"""<style>body{{background:#0B3B44}}.ph{{position:absolute;top:70px;left:90px;right:90px;height:800px;background:#fff;border-radius:56px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.35)}}
.hd{{height:130px;background:#F4F5F5;border-bottom:1px solid #e2e5e4;display:flex;flex-direction:column;align-items:center;justify-content:center;font:600 30px In;color:#14201F;gap:6px}}.av{{width:58px;height:58px;border-radius:50%;background:linear-gradient(#c9d3d1,#9fb0ad);color:#fff;font:600 28px In;display:grid;place-items:center}}
.m{{max-width:640px;padding:24px 32px;border-radius:38px;font:400 38px/1.25 In;margin:26px 34px 0;width:fit-content}}.a{{background:#E9E9EB;color:#111}}.b{{background:#1B7F79;color:#fff;margin-left:auto}}
.t{{display:flex;gap:10px;padding:30px 32px}}.t i{{width:16px;height:16px;border-radius:50%;background:#a3a7a6}}.ts{{text-align:center;font:500 22px In;color:#8b9391;margin-top:22px}}
h1{{position:absolute;left:90px;right:90px;top:930px;font:600 86px/1.02 Fr;color:#fff;letter-spacing:-.02em}}h1 i{{color:#F6C766}}
p{{position:absolute;left:90px;right:90px;top:1135px;font:500 34px/1.3 J;color:#CFE1DF}}.sw{{position:absolute;right:90px;bottom:60px;font:700 28px J;color:#F6C766}}</style>
<div class="ph"><div class="hd"><div class="av">{d['name'][0]}</div>{d['name']}</div><div class="ts">{d.get('time','Today 9:41 AM')}</div>{ms}{'<div class="m a t"><i></i><i></i><i></i></div>' if d.get('typing',True) else ''}</div>
<h1>{d['headline']}</h1><p>{d.get('sub','')}</p><div class="sw">{d.get('foot','')}</div>{mark('bl','#fff',True)}"""
def number(d):
    bg=d.get('bg','#F6C766'); w=d.get('split',42)
    return f"""<style>body{{background:{bg};color:#14201F}}.n{{position:absolute;top:70px;left:50px;font:400 {d.get('size',560)}px/1 AB;letter-spacing:-.05em}}.u{{position:absolute;top:455px;left:{d.get('unit_x',800)}px;font:400 78px AB}}
h1{{position:absolute;top:660px;left:64px;right:64px;font:800 70px/1.05 J;letter-spacing:-.03em}}
.bar{{position:absolute;top:880px;left:64px;right:64px;height:150px;display:flex;border-radius:22px;overflow:hidden;font:700 31px/1.2 J}}.bar div{{padding:26px 30px;display:flex;flex-direction:column;justify-content:center}}
.l{{width:{w}%;background:#14201F;color:#fff}}.rr{{flex:1;background:#C8452F;color:#fff}}.bar small{{font:500 24px J;opacity:.85}}
.tk{{position:absolute;top:1040px;left:64px;right:64px;font:700 24px J;display:flex}}.tk span:first-child{{width:{w}%}}
p{{position:absolute;top:1105px;left:64px;right:64px;font:500 31px/1.35 J}}.src{{position:absolute;right:64px;bottom:62px;font:500 22px J;opacity:.75}}</style>
<div class="n">{d['big']}</div><div class="u">{d.get('unit','')}</div><h1>{d['headline']}</h1>
<div class="bar"><div class="l">{d['left'][0]}<small>{d['left'][1]}</small></div><div class="rr">{d['right'][0]}<small>{d['right'][1]}</small></div></div>
<div class="tk"><span>{d.get('tick',['',''])[0]}</span><span>{d.get('tick',['',''])[1]}</span></div>
<p>{d.get('sub','')}</p><div class="src">{d.get('source','')}</div>{mark('bl','#14201F')}"""
def marker(d):
    notes=''.join(f'<div class="h" style="top:{n["y"]}px;{"right" if n.get("align")=="right" else "left"}:{n["x"]}px;font-size:{n.get("size",84)}px;line-height:.95;text-align:{n.get("align","left")};transform:rotate({n.get("rot",-3)}deg)">{n["text"]}</div>' for n in d['notes'])
    arrows=''.join(f'<svg class="ar" style="left:{a["x"]}px;top:{a["y"]}px" width="300" height="200">{ARROW[a["dir"]]}</svg>' for a in d.get('arrows',[]))
    return f"""<style>body{{background:#222}}.ph{{position:absolute;inset:0;background:url('file://{LIB}{d['photo']}') {d.get('pos','center')}/cover;filter:saturate(.9) brightness(.82)}}
.g{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0) 30%,rgba(0,0,0,0) 60%,rgba(0,0,0,.75))}}
.h{{position:absolute;font-family:Cv;color:#fff;text-shadow:0 3px 18px rgba(0,0,0,.6)}}.h i{{font-style:normal;color:#F6C766}}.ti{{top:70px;left:70px;font-size:150px;line-height:.9;transform:rotate(-3deg)}}
svg.ar{{position:absolute;overflow:visible}}p{{position:absolute;left:64px;right:64px;bottom:140px;color:#fff;font:500 33px/1.35 J}}</style>
<div class="ph"></div><div class="g"></div><div class="h ti">{d['title']}</div>{notes}{arrows}<p>{d.get('sub','')}</p>{mark('bl','#fff',True)}"""
def note(d):
    li=''.join(f'<div class="i"><span class="c">✓</span>{t}</div>' for t in d['items'])
    return f"""<style>body{{background:#FBFAF6;font-family:In;color:#1b1b1b}}.bk{{position:absolute;top:64px;left:60px;font:500 34px In;color:#D99A00}}.dt{{position:absolute;top:150px;left:0;right:0;text-align:center;font:400 26px In;color:#9b9b95}}
h1{{position:absolute;top:215px;left:64px;right:64px;font:600 76px/1.05 In;letter-spacing:-.03em}}.ls{{position:absolute;top:500px;left:64px;right:64px}}
.i{{display:flex;gap:26px;align-items:flex-start;font:400 43px/1.25 In;padding:20px 0;border-bottom:1.5px solid #ECEAE2}}.c{{flex:none;width:52px;height:52px;border-radius:50%;background:#E8A800;color:#fff;font:600 30px In;display:grid;place-items:center;margin-top:2px}}
.i:last-child{{color:#9b9b95;border:0}}.i:last-child .c{{background:none;border:3px solid #cfcdc4}}
.hw{{position:absolute;left:520px;bottom:120px;font:700 62px Cv;color:#C8452F;transform:rotate(-4deg)}}</style>
<div class="bk">‹ Notes</div><div class="dt">{d.get('date','')}</div><h1>{d['title']}</h1>
<div class="ls">{li}<div class="i"><span class="c"></span>{d.get('add','Add yours…')}</div></div><div class="hw">{d.get('script','')}</div>{mark('bl')}"""
def poll(d):
    ol=''.join(f'<div class="o"><b>{"ABCDEF"[i]}</b>{t}</div>' for i,t in enumerate(d['options']))
    return f"""<style>body{{background:#0B3B44;color:#fff}}.k{{position:absolute;top:70px;left:64px;background:#F6C766;color:#14201F;font:800 26px J;letter-spacing:.14em;padding:12px 22px;border-radius:40px}}
h1{{position:absolute;top:170px;left:64px;right:64px;font:800 96px/1.0 J;letter-spacing:-.04em}}h1 i{{font:600 italic 100px Fr;color:#F6C766;letter-spacing:-.02em}}
.os{{position:absolute;top:560px;left:64px;right:64px;display:grid;gap:24px}}.o{{background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.22);border-radius:28px;padding:36px 34px;font:700 46px J;display:flex;gap:28px;align-items:center}}
.o b{{flex:none;width:64px;height:64px;border-radius:50%;background:#fff;color:#0B3B44;display:grid;place-items:center;font:800 32px J}}.o:last-child{{background:#F6C766;color:#14201F;border-color:#F6C766}}
.c{{position:absolute;right:64px;bottom:62px;font:700 28px J;color:#CFE1DF}}</style>
<div class="k">POLL</div><h1>{d['headline']}</h1><div class="os">{ol}</div><div class="c">{d.get('foot','Answer with a letter ↓')}</div>{mark('bl','#fff',True)}"""
def book(d): return f"""<style>body{{background:#F3EEE4;color:#14201F}}.blob{{position:absolute;top:-330px;right:-240px;width:900px;height:900px;border-radius:50%;background:{d.get('blob','#C8553D')}}}
.bk{{position:absolute;top:70px;right:110px;width:370px;transform:rotate(6deg);box-shadow:-30px 40px 70px rgba(20,32,31,.38);border-radius:6px}}
.k{{position:absolute;top:130px;left:64px;font:800 26px J;letter-spacing:.16em;color:#C8452F}}
.n{{position:absolute;top:210px;left:52px;font:400 400px/1 AB;letter-spacing:-.04em;color:#0B3B44}}
h1{{position:absolute;top:680px;left:64px;right:64px;font:800 88px/1.0 J;letter-spacing:-.04em;color:#0B3B44}}h1 i{{font:600 italic 92px Fr;color:#C8452F;letter-spacing:-.02em}}
p{{position:absolute;top:985px;left:64px;right:120px;font:500 35px/1.35 J;color:#3c4745}}
.cta{{position:absolute;left:64px;top:1135px;background:#0B3B44;color:#fff;font:800 34px J;padding:26px 40px;border-radius:60px}}.cta i{{font-style:normal;color:#F6C766}}</style>
<div class="blob"></div><img class="bk" src="file://{LIB}{d['cover']}"><div class="k">{d.get('kicker','FREE BOOK')}</div><div class="n">{d.get('number','')}</div>
<h1>{d['headline']}</h1><p>{d.get('sub','')}</p><div class="cta">{d['cta']}</div>{mark('br')}"""
def slidecover(d): return f"""<style>body{{background:#0B3B44;color:#fff}}.pg{{position:absolute;top:66px;right:64px;font:700 26px J;opacity:.7}}
.a{{position:absolute;top:150px;left:54px;font:400 {d.get('size',290)}px/0.86 AB;letter-spacing:-.045em}}.a i{{font-style:normal;color:#F28C5B}}.a u{{text-decoration:none;color:#8FD3E8}}
.d{{position:absolute;top:900px;left:64px;right:64px;font:600 italic 80px/1.04 Fr;color:#F6C766}}.sw{{position:absolute;right:64px;bottom:60px;font:700 28px J}}</style>
<div class="pg">1 / {d['total']}</div><div class="a">{d['lines']}</div><div class="d">{d.get('sub','')}</div><div class="sw">Swipe →</div>{mark('bl','#fff',True)}"""
def slide(d):
    bg=d.get('bg','#F28C5B'); fg=d.get('fg','#14201F'); acc=d.get('acc',fg)
    return f"""<style>body{{background:{bg};color:{fg}}}.pg{{position:absolute;top:66px;right:64px;font:700 26px J;opacity:.7}}.q{{position:absolute;top:210px;left:64px;right:64px;font:600 italic 74px/1.05 Fr}}
.a{{position:absolute;top:430px;left:54px;font:400 {d.get('size',300)}px/0.9 AB;letter-spacing:-.04em;color:{acc}}}.d{{position:absolute;top:860px;left:64px;right:64px;font:700 52px/1.18 J;letter-spacing:-.02em}}
.sw{{position:absolute;right:64px;bottom:60px;font:700 28px J}}</style><div class="pg">{d['n']} / {d['total']}</div><div class="q">{d['q']}</div><div class="a">{d['a']}</div><div class="d">{d['d']}</div><div class="sw">{d.get('foot','Swipe →')}</div>{mark('bl',fg,fg=='#fff')}"""
FORMATS=dict(cover=cover,search=search,texts=texts,number=number,marker=marker,note=note,poll=poll,book=book,slidecover=slidecover,slide=slide)
async def main(day):
    posts=json.load(open(f'{day}/modern.json',encoding='utf-8')); os.makedirs(f'{day}/img',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for d in posts:
            h=f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{FORMATS[d["format"]](d)}</body>'
            f=os.path.abspath(f'{day}/img/{d["id"]}.html'); open(f,'w',encoding='utf-8').write(h)
            await pg.goto('file://'+f); await pg.wait_for_timeout(350)
            await pg.screenshot(path=f'{day}/img/{d["id"]}.jpg',type='jpeg',quality=92); os.remove(f); print('made',d['id'],d['format'])
        await b.close()
if __name__=='__main__': asyncio.run(main(sys.argv[1].rstrip('/')))
