"""Hingewell Co video posts (vertical 1080x1920, 30 fps) for Reels, Shorts, Facebook, X, Pinterest.

Usage: python3 video.py days/<day>/videos.json [id ...]
Each video: {"id", "theme", "type", "scenes": [...], "end": {...}}
A scene: {"photo" (lib/ file) or "clip" (a video file in clips/), "pos" ("center", "left", "right"),
          "tag", "headline" (<em> for highlight), "sub", "secs" (default 5), "move" ("in" | "out" | "left" | "right")}
End card: {"headline", "sub", "secs" (default 3)}
Sound (Dec 14): "voice": "voice/out/<id>.mp3" (free narrator), "voice_start" (default 0.4 s),
"music": "music/<file>.mp3" (free for business use), "music_vol" (default 0.12 under a voice).
Writes days/<day>/vid/<id>.mp4 plus a cover <id>-cover.jpg.
Uses the same THEMES and TYPES as render.py. Words appear one block at a time so people can read them.
"""
import json, os, sys, subprocess, shutil, tempfile, html
from playwright.sync_api import sync_playwright

KIT = os.path.dirname(os.path.abspath(__file__))
spec_path = sys.argv[1]
only = sys.argv[2:] or None
D = os.path.dirname(os.path.abspath(spec_path))
OUT = os.path.join(D, 'vid'); os.makedirs(OUT, exist_ok=True)
videos = json.load(open(spec_path))

# borrow themes, type styles and the contrast helpers from render.py without running it
src = open(os.path.join(KIT, 'render.py')).read()
cut = src.index('SIZES = {')
ns = {}
exec(src[src.index('ACCENTS ='):cut], ns)
THEMES, TYPES = ns['THEMES'], ns['TYPES']
_ensure, _mix, _con, _lum = ns['_ensure'], ns['_mix'], ns['_con'], ns['_lum']
ICON = open(os.path.join(KIT, 'icon.svg')).read()
W, H, FPS = 1080, 1920, 30
PH = 1060  # photo area height

def theme(v):
    t = dict(THEMES.get(v.get('theme', 'forest'), THEMES['forest']))
    bg, ink = t['bg'], t['ink']
    t['acc'] = _ensure(t['acc'], bg, 3)
    t['brand'] = _ensure(t['brand'], t['onbrand'], 4.5)
    t['muted'] = _ensure(t.get('muted') or _mix(ink, bg, .2), bg, 7)
    t['line'] = t.get('line') or _mix(ink, bg, .86)
    t['pop'] = t['acc'] if _con(t['acc'], t['brand']) >= 3 else ('#FFD98A' if _con('#FFD98A', t['brand']) >= 3 else t['onbrand'])
    ty = TYPES.get(v.get('type', 'modern'), TYPES['modern'])
    return t, ty

def css(t, ty):
    vars_ = ';'.join(f'--{a}:{b}' for a, b in t.items() if isinstance(b, str))
    return f"""<style>:root{{{vars_}}}*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;background:transparent;overflow:hidden}}
.p{{position:absolute;left:0;right:0;padding:0 80px}}
.tag{{display:inline-block;background:var(--brand);color:var(--onbrand);font:800 30px Inter;letter-spacing:.12em;padding:.55em 1.1em;border-radius:999px;text-transform:uppercase}}
h1{{font-family:{ty['hf']};font-weight:{ty['hw']};letter-spacing:{ty['ls']};line-height:{ty['lh']};text-transform:{ty['tt']};color:var(--ink);font-size:{112*ty['sc']:.0f}px}}
h1 em{{font-style:{ty['ems']};font-weight:{ty['emw']};color:var(--acc)}}
.sub{{font-family:{ty['bf']};font-size:46px;line-height:1.35;color:var(--muted)}}
.ft{{display:flex;align-items:center;justify-content:space-between;border-top:3px solid var(--line);padding-top:34px;font-family:Inter;color:var(--ink)}}
.br{{display:flex;align-items:center;gap:16px;font-weight:800;font-size:42px;letter-spacing:-.02em}}
.br svg{{width:58px;height:58px}}.url{{font-weight:700;font-size:36px;color:var(--brand)}}
.end h1{{color:var(--onbrand);font-size:{128*ty['sc']:.0f}px}}.end h1 em{{color:var(--pop)}}
.end .sub{{color:var(--onbrand);opacity:.9}}.end .ft{{color:var(--onbrand);border-color:color-mix(in srgb,var(--onbrand) 35%,transparent)}}.end .url{{color:var(--onbrand)}}
</style>"""

def footer(end=False):
    fill = 'color-mix(in srgb,var(--onbrand) 20%,transparent)' if end else 'var(--brand)'
    icon = ICON.replace('fill="#0B3B44"', f'style="fill:{fill}"')
    return f'<div class="ft"><div class="br">{icon}<span>Hingewell Co</span></div><div class="url">hingewellco.com</div></div>'

def layers(v, t, ty, pg, tmp):
    """Draw transparent PNG layers: base panel, then tag, headline, sub for each scene; and the end card."""
    files = []
    head = '<!doctype html><html><head><meta charset=utf-8>' + css(t, ty) + '</head><body>'
    def shot(body, name):
        pg.set_content(head + body + '</body></html>')
        pg.wait_for_timeout(120)
        f = os.path.join(tmp, name); pg.screenshot(path=f, omit_background=True); return f
    base = shot(f'<div style="position:absolute;left:0;right:0;top:{PH-50}px;bottom:0;background:var(--bg);border-radius:56px 56px 0 0"></div>'
                f'<div class="p" style="bottom:80px">{footer()}</div>', 'base.png')
    out = []
    for i, s in enumerate(v['scenes']):
        top = PH + 30
        tag = shot(f'<div class="p" style="top:{top}px"><span class="tag">{html.escape(s.get("tag",""))}</span></div>', f's{i}a.png') if s.get('tag') else None
        h1 = shot(f'<div class="p" style="top:{top+92}px"><h1>{s["headline"]}</h1></div>', f's{i}b.png')
        sub = shot(f'<div class="p" style="top:{top+92}px"><h1 style="visibility:hidden">{s["headline"]}</h1><div class="sub" style="margin-top:30px">{html.escape(s.get("sub",""))}</div></div>', f's{i}c.png') if s.get('sub') else None
        out.append((tag, h1, sub))
    e = v.get('end')
    endf = None
    if e:
        endf = shot(f'<div class="end" style="position:absolute;inset:0;background:var(--brand)">'
                    f'<div style="position:absolute;right:-300px;top:-260px;width:1000px;height:1000px;border-radius:50%;background:var(--pop);opacity:.16"></div>'
                    f'<div class="p" style="top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">'
                    f'<h1>{e["headline"]}</h1><div class="sub" style="margin-top:40px">{html.escape(e.get("sub",""))}</div></div>'
                    f'<div class="p" style="bottom:80px">{footer(True)}</div></div>', 'end.png')
    return base, out, endf

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit('ffmpeg failed')

ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS)]

def motion(s, secs):
    n = int(secs * FPS)
    mv = s.get('move', 'in')
    z = {'in': f"1.0+0.12*on/{n}", 'out': f"1.12-0.12*on/{n}"}.get(mv, '1.1')
    x = {'left': f"(iw-iw/zoom)*(1-on/{n})", 'right': f"(iw-iw/zoom)*on/{n}"}.get(mv, f"(iw-iw/zoom)*{ {'left':0,'center':.5,'right':1}.get(s.get('pos','center'),.5) }")
    return f"scale={W*2}:{PH*2}:force_original_aspect_ratio=increase,crop={W*2}:{PH*2},setsar=1,zoompan=z='{z}':x='{x}':y='(ih-ih/zoom)/2':d={n}:s={W}x{PH}:fps={FPS}"

def scene_file(v, t, i, s, base, lay, tmp, first):
    secs = s.get('secs', 5)
    tag, h1, sub = lay
    srcf = os.path.join(KIT, 'lib', s['photo']) if s.get('photo') else os.path.join(KIT, 'clips', s['clip'])
    inputs = ['-f', 'lavfi', '-i', f"color=c={t['bg']}:s={W}x{H}:r={FPS}:d={secs}"]
    if s.get('photo'):
        inputs += ['-loop', '1', '-framerate', str(FPS), '-t', str(secs), '-i', srcf]
        vf0 = f"[1:v]{motion(s, secs)},trim=duration={secs},setpts=PTS-STARTPTS[ph]"
    else:
        inputs += ['-stream_loop', '-1', '-t', str(secs), '-i', srcf]
        vf0 = f"[1:v]scale={W}:{PH}:force_original_aspect_ratio=increase,crop={W}:{PH},fps={FPS},trim=duration={secs},setpts=PTS-STARTPTS[ph]"
    pngs = [base] + [p for p in (tag, h1, sub) if p]
    for p in pngs: inputs += ['-loop', '1', '-framerate', str(FPS), '-t', str(secs), '-i', p]
    f = [vf0, '[0:v][ph]overlay=0:0[v0]', '[v0][2:v]overlay=0:0[v1]']
    starts = {'tag': .3, 'h1': .7, 'sub': 2.0}
    k, idx = 1, 3
    for key, p in (('tag', tag), ('h1', h1), ('sub', sub)):
        if not p: continue
        st = starts[key]
        f.append(f"[{idx}:v]format=rgba,fade=t=in:st={st}:d=0.5:alpha=1[l{idx}]")
        f.append(f"[v{k}][l{idx}]overlay=0:0[v{k+1}]"); k += 1; idx += 1
    fin = f"[v{k}]" + ("fade=t=in:st=0:d=0.4," if first else "fade=t=in:st=0:d=0.25,") + f"fade=t=out:st={secs-0.25:.2f}:d=0.25,format=yuv420p,setsar=1[out]"
    f.append(fin)
    o = os.path.join(tmp, f'scene{i}.tmp.mp4')
    run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(f), '-map', '[out]', '-t', str(secs), *ENC, o])
    final = o.replace('.tmp.mp4', '.mp4'); os.replace(o, final); return final

def end_file(endf, e, tmp):
    secs = e.get('secs', 3)
    o = os.path.join(tmp, 'end.tmp.mp4')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', endf,
         '-vf', f"format=yuv420p,loop=-1:1,trim=duration={secs},fade=t=in:st=0:d=0.3,fade=t=out:st={secs-0.4}:d=0.4", *ENC, o])
    final = os.path.join(tmp, 'end.mp4'); os.replace(o, final); return final

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={'width': W, 'height': H})
    for v in videos:
        if only and v['id'] not in only: continue
        t, ty = theme(v)
        tmp = tempfile.mkdtemp()
        base, lays, endf = layers(v, t, ty, pg, tmp)
        parts = [scene_file(v, t, i, s, base, lays[i], tmp, i == 0) for i, s in enumerate(v['scenes'])]
        if endf: parts.append(end_file(endf, v['end'], tmp))
        lst = os.path.join(tmp, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
        dst = os.path.join(OUT, f"{v['id']}.mp4")
        run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', dst + '.tmp.mp4'])
        os.replace(dst + '.tmp.mp4', dst)
        # Dec 14: voice-over and music. "voice": a file from voice/out (made by the free narrator),
        # "music": a file in music/ that is free for business use. Music sits quietly under the voice.
        vo = v.get('voice'); mu = v.get('music')
        if vo or mu:
            dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst],
                                       capture_output=True, text=True).stdout.strip())
            ins, fl, n = ['-i', dst], [], 1
            if vo:
                vp = vo if os.path.isabs(vo) else os.path.join(KIT, vo)
                ins += ['-i', vp]; fl.append(f"[{n}:a]adelay={int(v.get('voice_start', 0.4)*1000)}:all=1,apad[vo]"); n += 1
            if mu:
                mp = mu if os.path.isabs(mu) else os.path.join(KIT, mu)
                ins += ['-stream_loop', '-1', '-i', mp]
                fl.append(f"[{n}:a]volume={v.get('music_vol', 0.12 if vo else 0.5)},afade=t=out:st={max(dur-1.5,0):.2f}:d=1.5[mu]"); n += 1
            if vo and mu: fl.append('[vo][mu]amix=inputs=2:duration=first:normalize=0[a]')
            else: fl.append(('[vo]' if vo else '[mu]') + 'anull[a]')
            run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]',
                 '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', f'{dur:.2f}', '-movflags', '+faststart', dst + '.tmp.mp4'])
            os.replace(dst + '.tmp.mp4', dst)
            if vo:
                vd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vp],
                                          capture_output=True, text=True).stdout.strip())
                if vd + v.get('voice_start', 0.4) > dur: print(f"WARNING {v['id']}: voice is {vd:.1f}s, video {dur:.1f}s; lengthen scenes")
        run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '3', '-i', dst, '-frames:v', '1', '-q:v', '3', os.path.join(OUT, f"{v['id']}-cover.jpg")])
        shutil.rmtree(tmp)
        print('made', dst)
    b.close()
