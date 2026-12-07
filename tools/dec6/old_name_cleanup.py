"""Dec 6: last traces of the old Hinge Care name. German locks, About page address, book anchor, sitemap dates."""
import json, os, re, subprocess, glob
# 1. German locked translations
p = 'lang/de.json'; d = json.load(open(p, encoding='utf-8'))
d['The Hingewell team'] = 'Das Hingewell-Team'; d['The Hingewell Program'] = 'Das Hingewell-Programm'
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# 2. About page: about-hinge-care.html -> about-hingewell.html, old address forwards
if os.path.exists('about-hinge-care.html') and not os.path.exists('about-hingewell.html'):
    subprocess.run(['git', 'mv', 'about-hinge-care.html', 'about-hingewell.html'], check=True)
files = [f for f in glob.glob('**/*', recursive=True) if os.path.isfile(f) and not f.startswith(('tools/', '.git')) and f.endswith(('.html', '.xml', '.js', '.json', '.py', '.txt', '.webmanifest', '.css'))]
n = 0
for f in files:
    s = open(f, encoding='utf-8', errors='surrogateescape').read()
    t = s.replace('about-hinge-care', 'about-hingewell').replace('your-next-step-the-hinge-care-program', 'your-next-step-the-hingewell-program')
    if t != s:
        open(f, 'w', encoding='utf-8', errors='surrogateescape').write(t); n += 1
print('files updated:', n)
open('about-hinge-care.html', 'w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>About Hingewell</title>'
 '<meta name="robots" content="noindex, follow"><link rel="canonical" href="https://www.hingewellco.com/about-hingewell.html">'
 '<meta http-equiv="refresh" content="0; url=/about-hingewell.html"><script>location.replace("/about-hingewell.html"+location.hash)</script></head>'
 '<body><p>This page has moved to <a href="/about-hingewell.html">About Hingewell</a>.</p></body></html>')
# 3. sitemap lastmod from each page's last commit
sm = open('sitemap.xml').read()
def last(path):
    f = (path + 'index.html') if (path == '' or path.endswith('/')) else path
    out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f], capture_output=True, text=True).stdout.strip()
    return out or '2026-12-06'
sm = re.sub(r'<url><loc>https://www.hingewellco.com/([^<]*)</loc><lastmod>[^<]*</lastmod></url>',
            lambda m: f'<url><loc>https://www.hingewellco.com/{m.group(1)}</loc><lastmod>{last(m.group(1))}</lastmod></url>', sm)
open('sitemap.xml', 'w').write(sm)
print(sorted(set(re.findall(r'<lastmod>([^<]*)', sm))))
