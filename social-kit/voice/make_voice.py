"""Free narrator for Hingewell videos. Runs on GitHub Actions (no Claude credits).
Reads every social-kit/voice/requests/<id>.txt that has no matching out/<id>.mp3 yet.
Optional first lines:  voice: af_heart   speed: 0.95
The rest is the script, one sentence per line; {0.85} at the start of a line sets that line's pace. A blank line adds a short pause.
Writes out/<id>.mp3 and out/<id>.json (seconds of each line, total seconds)."""
import os, sys, json, glob, subprocess
import numpy as np, soundfile as sf
from kokoro import KPipeline

HERE = os.path.dirname(os.path.abspath(__file__))
REQ, OUT = os.path.join(HERE, 'requests'), os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)
SR = 24000
pipes = {}

def pipe_for(voice):
    lang = voice[0]  # a = American English, b = British English
    if lang not in pipes: pipes[lang] = KPipeline(lang_code=lang)
    return pipes[lang]

for req in sorted(glob.glob(os.path.join(REQ, '*.txt'))):
    rid = os.path.splitext(os.path.basename(req))[0]
    mp3 = os.path.join(OUT, rid + '.mp3')
    if os.path.exists(mp3) and os.path.getmtime(mp3) >= os.path.getmtime(req): continue
    voice, speed, lines = 'af_heart', 1.0, []
    for raw in open(req, encoding='utf-8').read().splitlines():
        low = raw.strip().lower()
        if low.startswith('voice:'): voice = raw.split(':', 1)[1].strip(); continue
        if low.startswith('speed:'): speed = float(raw.split(':', 1)[1]); continue
        lines.append(raw.strip())
    p = pipe_for(voice)
    chunks, timing = [], []
    gap = np.zeros(int(SR * 0.35), dtype=np.float32)
    for ln in lines:
        if not ln:
            chunks.append(np.zeros(int(SR * 0.5), dtype=np.float32)); continue
        sp, txt = speed, ln
        if ln.startswith('{') and '}' in ln:   # {0.85} at the start of a line: this line's own pace
            sp, txt = float(ln[1:ln.index('}')]), ln[ln.index('}') + 1:].strip()
        parts = [a for _, _, a in p(txt, voice=voice, speed=sp)]
        a = np.concatenate([np.asarray(x, dtype=np.float32) for x in parts]) if parts else gap
        timing.append({'line': txt, 'secs': round(len(a) / SR, 2)})
        chunks += [a, gap]
    audio = np.concatenate(chunks) if chunks else gap
    wav = os.path.join(OUT, rid + '.wav')
    sf.write(wav, audio, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
                    '-ar', '44100', '-b:a', '160k', mp3], check=True)
    os.remove(wav)
    json.dump({'voice': voice, 'speed': speed, 'total_secs': round(len(audio) / SR, 2), 'lines': timing},
              open(os.path.join(OUT, rid + '.json'), 'w'), indent=1)
    print('made', mp3)
