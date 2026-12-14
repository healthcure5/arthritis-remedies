"""Hingewell Co Shorts and Reels with real video, a voice and live captions (Dec 14).
Usage: python3 short.py days/<day>/shorts.json [id ...]
Each short: {"id", "voice": "voice/out/<id>.mp3" (from the free narrator; its .json gives the line timings),
  "shots": ["clips/stock/<id>/01-x.mp4", ...]   one clip per spoken line (reused in order if fewer),
  "words": ["caption for line 1", ...]            optional; default = the spoken line itself,
  "end": {"big": "...", "small": "hingewellco.com/yt"}}
Writes days/<day>/vid/<id>.mp4 (1080x1920, 30 fps, square pixels) and <id>-cover.jpg.
The video fills the whole screen; captions sit in the middle band, clear of the app buttons."""
import json, os, sys, subprocess, tempfile, shutil, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

KIT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
BOLD = os.path.join(KIT, 'fonts', 'plus-jakarta-sans-latin-800-normal.ttf')
SEMI = os.path.join(KIT, 'fonts', 'plus-jakarta-sans-latin-700-normal.ttf')
TEAL, CREAM = (14, 92, 92), (255, 248, 236)
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS)]
GAP, LEAD = 0.35, 0.3   # the narrator's pause after each line; voice starts 0.3 s in

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit('ffmpeg failed')

def caption_png(text, path, size=78, top=1080):
    """Big white words on a soft dark pill, centred, kept inside the safe middle band."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BOLD, size)
    lines = textwrap.wrap(text, width=18) or ['']
    lh = int(size * 1.22)
    widths = [d.textlength(l, font=f) for l in lines]
    bw, bh = max(widths) + 80, lh * len(lines) + 56
    x0, y0 = (W - bw) / 2, top - bh / 2
    shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([x0, y0 + 8, x0 + bw, y0 + bh + 8], 36, fill=(0, 0, 0, 110))
    im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 36, fill=(10, 32, 34, 200))
    for i, (l, w) in enumerate(zip(lines, widths)):
        d.text(((W - w) / 2, y0 + 28 + i * lh), l, font=f, fill=CREAM)
    im.save(path)

def end_png(big, small, path):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, H], fill=(10, 40, 40, 170))
    fb, fs = ImageFont.truetype(BOLD, 86), ImageFont.truetype(SEMI, 52)
    y = 760
    for l in textwrap.wrap(big, width=16):
        w = d.textlength(l, font=fb); d.text(((W - w) / 2, y), l, font=fb, fill=CREAM); y += 108
    y += 40
    w = d.textlength(small, font=fs)
    d.rounded_rectangle([(W - w) / 2 - 36, y - 14, (W + w) / 2 + 36, y + 74], 44, fill=TEAL)
    d.text(((W - w) / 2, y), small, font=fs, fill=CREAM)
    mark = 'Hingewell Co'; fm = ImageFont.truetype(SEMI, 40); w = d.textlength(mark, font=fm)
    d.text(((W - w) / 2, 600), mark, font=fm, fill=(255, 255, 255, 220))
    im.save(path)

def segment(clip, png, secs, out, first):
    vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},"
          f"trim=duration={secs:.2f},setpts=PTS-STARTPTS,eq=brightness=-0.04:saturation=1.05[b];"
          f"[1:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1[c];[b][c]overlay=0:0,"
          + ("fade=t=in:st=0:d=0.25," if first else "") + "format=yuv420p,setsar=1[o]")
    run(['ffmpeg', '-y', '-loglevel', 'error', '-stream_loop', '-1', '-i', clip, '-loop', '1', '-framerate', str(FPS),
         '-t', f'{secs:.2f}', '-i', png, '-filter_complex', vf, '-map', '[o]', '-t', f'{secs:.2f}', *ENC, out])

spec = sys.argv[1]; only = sys.argv[2:]
D = os.path.dirname(os.path.abspath(spec)); OUT = os.path.join(D, 'vid'); os.makedirs(OUT, exist_ok=True)
for s in json.load(open(spec)):
    if only and s['id'] not in only: continue
    tmp = tempfile.mkdtemp()
    vo = os.path.join(KIT, s['voice']); tj = json.load(open(vo.rsplit('.', 1)[0] + '.json'))
    lines = tj['lines']; words = s.get('words') or [l['line'] for l in lines]
    shots = [os.path.join(KIT, c) for c in s['shots']]
    parts = []
    for i, l in enumerate(lines):
        secs = l['secs'] + GAP + (LEAD if i == 0 else 0)
        png = os.path.join(tmp, f'c{i}.png'); caption_png(words[i] if i < len(words) else l['line'], png, size=104 if i == 0 else 78)
        o = os.path.join(tmp, f's{i}.mp4'); segment(shots[i % len(shots)], png, secs, o, i == 0); parts.append(o)
    e = s.get('end', {'big': 'Easier days start small.', 'small': 'hingewellco.com'})
    png = os.path.join(tmp, 'end.png'); end_png(e['big'], e['small'], png)
    o = os.path.join(tmp, 'end.mp4'); segment(shots[(len(lines)) % len(shots)], png, e.get('secs', 2.8), o, False); parts.append(o)
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    silent = os.path.join(tmp, 'silent.mp4')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent])
    dst = os.path.join(OUT, s['id'] + '.mp4')
    af = f"[1:a]adelay={int(LEAD*1000)}:all=1,apad[v]"
    ins = ['-i', silent, '-i', vo]
    if s.get('music'):
        ins += ['-stream_loop', '-1', '-i', os.path.join(KIT, s['music'])]
        af += f";[2:a]volume={s.get('music_vol', 0.1)}[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]"
    else: af += ';[v]anull[a]'
    run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-c:v', 'copy',
         '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', dst + '.tmp.mp4'])
    os.replace(dst + '.tmp.mp4', dst)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1', '-i', dst, '-frames:v', '1', '-q:v', '3', os.path.join(OUT, s['id'] + '-cover.jpg')])
    shutil.rmtree(tmp); print('made', dst)
