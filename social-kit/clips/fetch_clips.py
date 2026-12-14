"""Free clip fetcher for Hingewell videos. Runs on GitHub Actions (no Claude credits).
Reads social-kit/clips/requests/<id>.txt: one search per line, e.g. "warm water hands | 2"
(the number is how many clips to keep, default 2). Searches free-for-business sites:
Pexels and Pixabay when their free API keys are saved as repo secrets (PEXELS_KEY, PIXABAY_KEY),
and Mixkit (no key needed). Saves short, light copies to clips/stock/<id>/ plus SOURCES.md
(site, page, license) so every clip can be traced. Vertical clips are preferred."""
import os, re, json, glob, subprocess, urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
REQ, OUT = os.path.join(HERE, 'requests'), os.path.join(HERE, 'stock')
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'}
USED = set()  # the same clip is never used twice in one request
PEX, PIX = os.environ.get('PEXELS_KEY'), os.environ.get('PIXABAY_KEY')

def get(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=40) as r: return r.read()

def pexels(q, n):
    if not PEX: return []
    d = json.loads(get('https://api.pexels.com/videos/search?' + urllib.parse.urlencode({'query': q, 'per_page': 15, 'orientation': 'portrait'}), {'Authorization': PEX}))
    out = []
    for v in d.get('videos', []):
        files = sorted([f for f in v['video_files'] if f.get('height') and f['height'] >= 1280], key=lambda f: f['height'])
        if files: out.append({'site': 'Pexels', 'page': v['url'], 'url': files[0]['link'], 'license': 'Pexels License (free for commercial use)'})
        if len(out) >= n: break
    return out

def pixabay(q, n):
    if not PIX: return []
    d = json.loads(get('https://pixabay.com/api/videos/?' + urllib.parse.urlencode({'key': PIX, 'q': q, 'per_page': 20, 'safesearch': 'true'})))
    out = []
    for h in d.get('hits', []):
        f = h['videos'].get('large') or h['videos'].get('medium')
        if f and f.get('url'): out.append({'site': 'Pixabay', 'page': h['pageURL'], 'url': f['url'], 'license': 'Pixabay Content License (free for commercial use)'})
        if len(out) >= n: break
    return out

def mixkit(q, n):
    slug = re.sub(r'[^a-z0-9]+', '-', q.lower()).strip('-')
    page = f'https://mixkit.co/free-stock-video/{slug}/'
    try: html = get(page).decode('utf-8', 'ignore')
    except Exception as e: print('mixkit failed', q, e); return []
    urls, seen = [], set()
    for u in re.findall(r'https://assets\.mixkit\.co/[^"\'\s]+?\.mp4', html):
        m = re.search(r'/videos/(?:preview/[^/]*?-)?(\d+)', u) or re.search(r'(\d{3,})', u)
        key = m.group(1) if m else u
        if key in seen or key in USED: continue
        seen.add(key); USED.add(key); urls.append(u)
    return [{'site': 'Mixkit', 'page': page, 'url': u, 'license': 'Mixkit Stock Video Free License (free for commercial use, no attribution needed)'} for u in urls[:n]]

for req in sorted(glob.glob(os.path.join(REQ, '*.txt'))):
    rid = os.path.splitext(os.path.basename(req))[0]
    dst = os.path.join(OUT, rid); src_md = os.path.join(dst, 'SOURCES.md')
    if os.path.exists(src_md) and os.path.getmtime(src_md) >= os.path.getmtime(req): continue
    os.makedirs(dst, exist_ok=True)
    lines = ['# Clip sources for ' + rid, '', 'Every clip below is free for business use under the license named.', '']
    k = 0
    USED.clear()
    for raw in open(req, encoding='utf-8').read().splitlines():
        if not raw.strip() or raw.strip().startswith('#'): continue
        q, _, num = raw.partition('|'); q = q.strip(); n = int(num.strip() or 2)
        found = []
        for fn in (pexels, pixabay, mixkit):
            try: found += fn(q, n - len(found))
            except Exception as e: print(fn.__name__, 'failed', q, e)
            if len(found) >= n: break
        if not found: lines.append(f'- "{q}": nothing found'); continue
        for c in found:
            k += 1
            raw_f = os.path.join(dst, f'raw{k}.mp4'); name = f'{k:02d}-' + re.sub(r'[^a-z0-9]+', '-', q.lower()).strip('-')[:40] + '.mp4'
            try:
                open(raw_f, 'wb').write(get(c['url']))
                # keep up to 10 s, fill a vertical 1080x1920 frame (trim, never squeeze), no sound, light file
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw_f, '-t', '10', '-an',
                                '-vf', 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30',
                                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                                os.path.join(dst, name)], check=True)
                lines.append(f'- {name}: "{q}", {c["site"]}, {c["page"]}, {c["license"]}')
            except Exception as e:
                lines.append(f'- "{q}" ({c["site"]}): download failed: {e}')
            finally:
                if os.path.exists(raw_f): os.remove(raw_f)
    open(src_md, 'w').write('\n'.join(lines) + '\n')
    print(open(src_md).read())
