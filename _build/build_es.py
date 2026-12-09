#!/usr/bin/env python3
"""Build Spanish pages (/es/) from _build/content_es/*.txt. Same format as content/, plus `en:` (English twin slug).
Run: python3 _build/build_es.py"""
import os, re, json, glob, datetime, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_journal import parse, render_body, inline, px, e, ROOT, B, SITE
OUT = os.path.join(ROOT, 'es'); os.makedirs(OUT, exist_ok=True)
MESES = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
ALT = {
 'stiff-hands-in-the-morning': ('Dos manos con un suéter tejido alrededor de una taza de té con limón', 'Una taza caliente en las dos manos afloja los dedos rígidos antes de cualquier cosa que pida fuerza.'),
 'heat-or-ice-for-arthritis': ('Una pareja mayor descansando en una piscina tibia bajo techo', 'El calor alivia la rigidez a mucha gente. El hielo puede calmar el dolor y la hinchazón después de moverse.'),
 'rheumatoid-arthritis': ('Manos mayores tejiendo con lana azul', 'La artritis reumatoide suele empezar en las articulaciones pequeñas de las manos.'),
}
TOP = '''<header class="es-top" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:14px clamp(16px,4vw,40px);border-bottom:1px solid #e3ddd3;font:600 17px/1.3 system-ui,sans-serif"><a href="/es/" style="display:flex;align-items:center;gap:10px;color:#0B3B44;text-decoration:none"><img src="/brand/icon-192.png" alt="" width="34" height="34" style="border-radius:8px">Hingewell</a><nav style="display:flex;gap:18px;flex-wrap:wrap"><a href="/es/" style="color:#0B3B44">Artículos en español</a><a href="{en}" hreflang="en" lang="en" onclick="try{{localStorage.setItem('hcLang','en')}}catch(e){{}};var x='googtrans=;path=/;expires=Thu, 01 Jan 1970 00:00:00 GMT';document.cookie=x;document.cookie=x+';domain=.hingewellco.com'" style="color:#0B3B44">English</a></nav></header>'''
FOOT = '<footer style="padding:40px clamp(16px,4vw,40px);border-top:1px solid #e3ddd3;margin-top:40px;font:400 16px/1.6 system-ui,sans-serif;color:#4a4f4b"><p style="margin:0 0 6px"><b style="color:#0B3B44">Hingewell Co</b> · Orlando, Florida · <a href="mailto:arthritis@hingewellco.com">arthritis@hingewellco.com</a></p><p style="margin:0">Información general de bienestar, para usar junto con los consejos de su médico. <a href="/privacy.html" lang="en">Privacy</a> · <a href="/terms.html" lang="en">Terms</a></p></footer>'
def head(title, desc, url, en_url, img, typ, ld=''):
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-J2EM6YK5LY"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-J2EM6YK5LY');</script><script defer src="/hc-track.js"></script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{url}"><link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="x-default" href="{en_url}">
<link rel="icon" href="/favicon.ico?v=6" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=6">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,400&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<meta property="og:type" content="{typ}"><meta property="og:locale" content="es_US"><meta property="og:locale:alternate" content="en_US"><meta property="og:site_name" content="Hingewell"><meta property="og:title" content="{e(title.split(' | ')[0])}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@Hingewell"><meta name="twitter:image" content="{img}">
<link rel="stylesheet" href="/journal.css?v=22">
{ld}</head>'''
def build(path, reg):
    d = parse(path); slug = os.path.splitext(os.path.basename(path))[0]; en = d['en']
    title = d['title'] + ' | Hingewell'
    assert len(title) <= 65, (slug, len(title))
    alt, cap = ALT[en]; img = px(en)
    body, toc = render_body(d['body'])
    toc += [('faq', 'Preguntas frecuentes'), ('refs', 'Fuentes')]
    tocs = ''.join(f'<a href="#{i}">{inline(t)}</a>' for i, t in toc)
    upd = datetime.date.fromisoformat(d['updated']); nice = f'{upd.day} de {MESES[upd.month-1]} de {upd.year}'
    faq_html = ''.join(f'<details><summary>{inline(q)}</summary><p>{inline(a)}</p></details>' for q, a in d['faq'])
    refs = ''.join(f'<li id="r{i}"><a href="{u}" rel="noopener" hreflang="en">{e(a, quote=False)}</a></li>' for i, (a, u) in enumerate(d['refs'], 1))
    cards = ''.join(f'<a class="card" href="{r}.html"><img src="{px(reg[r]["en"], 600)}" alt="" loading="lazy" width="600" height="400"><span>{e(reg[r]["cat"])}</span><h3>{e(reg[r]["h1"])}</h3><p>{e(reg[r]["blurb"])}</p></a>' for r in [x.strip() for x in d.get('related','').split(',') if x.strip()] if r in reg)
    url = f'{SITE}/es/{slug}.html'; en_url = f'{SITE}/{en}.html'
    plain = lambda t: re.sub(r'<[^>]+>', '', re.sub(r'\[\^\d+\]', '', re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t))).replace('**', '')
    org = {"@type": "Organization", "@id": SITE + "/#organization", "name": "Hingewell Co", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/brand/hingewell-logo-profile-1080.png"}}
    art = {"@context": "https://schema.org", "@type": "Article", "inLanguage": "es", "headline": d['h1'], "description": d['desc'], "image": img, "datePublished": d['updated'], "dateModified": d['updated'], "author": org, "publisher": org, "mainEntityOfPage": url}
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "es", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in d['faq']]}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Hingewell en español", "item": SITE + "/es/"}, {"@type": "ListItem", "position": 2, "name": d['cat'], "item": url}]}
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (art, faqld, bc))
    take = ''.join(f'<li>{inline(t)}</li>' for t in d['take'])
    page = head(title, d['desc'], url, en_url, img, 'article', ld) + f'''<body><a class="skip" href="#main">Saltar al contenido</a><div id="prog"></div>{TOP.format(en='/'+en+'.html')}<main id="main"><header class="head"><div><div class="kick"><a href="/es/">Artículos</a> / {e(d['cat'])}</div><h1 class="t">{e(d['h1'], quote=False)}</h1><p class="dek">{inline(d['dek'])}</p><div class="by"><div class="av" aria-hidden="true"></div><div><b>El equipo de Hingewell</b><br>Actualizado el {nice}. <a class="chk" href="#refs">Cada dato enlazado a su fuente</a></div></div><details class="mtoc"><summary>En este artículo</summary>{tocs}</details></div><figure class="hero"><img src="{img}" srcset="{px(en, 800)} 800w, {img} 1200w, {px(en, 1800)} 1800w" sizes="(max-width:1240px) 100vw, 1160px" alt="{e(alt)}" width="1200" height="600" fetchpriority="high"><figcaption>{e(cap)} <small>Foto: Pexels</small></figcaption></figure></header><div class="wrap"><article class="body"><section class="take"><h2>La respuesta corta</h2><ul>{take}</ul></section><p class="lead">{inline(d['lead'])}</p>
{body}
<aside class="signup"><img src="/images/cover-habits-rust.jpg?v=9" alt="Portada del libro gratis 7 Bad Habits for Arthritis That Keep You Stuck" loading="lazy"><div><div class="lab">Libro gratis (por ahora en inglés)</div><h3>Un cambio pequeño para cada hábito que lo deja rígido</h3><p>Casi todos tenemos uno de estos siete hábitos sin saberlo. El libro gratis le muestra cada uno junto a un cambio fácil, y casi todos los cambios no cuestan nada. Letra grande y llega por correo. Lo estamos traduciendo al español.</p><a href="/guide.html" hreflang="en">Recibir el libro gratis</a></div></aside>
<h2 id="faq">Preguntas frecuentes</h2><div class="faq">{faq_html}</div><section class="refs" id="refs"><h2>Fuentes</h2><ol>{refs}</ol></section><section class="author"><h2>Sobre este artículo</h2><p>Lo escribió el equipo de Hingewell a partir de las fuentes de salud pública de arriba. Actualizamos la página cuando cambian las recomendaciones. Si algo no le parece correcto, <a href="mailto:arthritis@hingewellco.com">escríbanos</a> y revisamos la fuente.</p></section></article><aside class="side"><nav class="toc" aria-label="En este artículo"><p>En este artículo</p>{tocs}</nav><div class="sidecta"><span class="lab">Libro gratis</span><b>Los hábitos de cada día que lo mantienen rígido</b><p>Corto, gratis (por ahora en inglés) y algo que puede usar hoy mismo.</p><a href="/guide.html" hreflang="en">Recibir el libro gratis</a></div></aside></div><section class="rel"><h2>Siga leyendo</h2><div class="cards">{cards}</div></section></main>{FOOT}</body></html>
'''
    open(f'{OUT}/{slug}.html', 'w', encoding='utf-8').write(page)
    return slug, en
def index(reg):
    url = SITE + '/es/'
    cards = ''.join(f'<a class="card" href="{s}.html"><img src="{px(m["en"], 600)}" alt="" loading="lazy" width="600" height="400"><span>{e(m["cat"])}</span><h3>{e(m["h1"])}</h3><p>{e(m["blurb"])}</p></a>' for s, m in reg.items())
    img = px('stiff-hands-in-the-morning')
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "WebPage", "inLanguage": "es", "name": "Hingewell en español", "url": url, "publisher": {"@id": SITE + "/#organization"}}, ensure_ascii=False) + '</script>\n'
    page = head('Ayuda para la artritis y mañanas más fáciles | Hingewell', 'Respuestas claras sobre la artritis en español: manos rígidas, calor o frío, artritis reumatoide y más. Para usted o para ayudar a mamá o papá.', url, SITE + '/', img, 'website', ld) + f'''<body><a class="skip" href="#main">Saltar al contenido</a>{TOP.format(en='/')}<main id="main"><header class="head" style="display:block"><div style="max-width:760px;margin:0 auto;padding:24px clamp(16px,4vw,40px) 0"><div class="kick">Hingewell en español</div><h1 class="t">Mañanas más fáciles con artritis</h1><p class="dek">Respuestas claras y honestas, sin rodeos, para usted o para ayudar a mamá o papá. Cada dato viene de fuentes de salud pública, enlazadas al final de cada artículo.</p><p class="dek" style="font-size:18px">Somos Hingewell Co, de Orlando, Florida. Estamos pasando nuestras páginas al español poco a poco, empezando por las preguntas que más nos hacen. Si quiere que escribamos sobre algo en particular, <a href="mailto:arthritis@hingewellco.com">escríbanos</a>.</p></div></header><section class="rel"><h2>Artículos en español</h2><div class="cards">{cards}</div></section><div style="max-width:760px;margin:0 auto;padding:0 clamp(16px,4vw,40px)"><aside class="signup"><img src="/images/cover-habits-rust.jpg?v=9" alt="Portada del libro gratis" loading="lazy"><div><div class="lab">Libro gratis (por ahora en inglés)</div><h3>Siete hábitos que lo dejan rígido, y un cambio fácil para cada uno</h3><p>Letra grande y llega por correo. Lo estamos traduciendo al español.</p><a href="/guide.html" hreflang="en">Recibir el libro gratis</a></div></aside></div></main>{FOOT}</body></html>
'''
    open(f'{OUT}/index.html', 'w', encoding='utf-8').write(page)
if __name__ == '__main__':
    files = sorted(glob.glob(f'{B}/content_es/*.txt')); reg = {}
    for p in files:
        d = parse(p); reg[os.path.splitext(os.path.basename(p))[0]] = dict(h1=d['h1'], cat=d['cat'], blurb=d['blurb'], en=d['en'])
    pairs = [build(p, reg) for p in files]; index(reg)
    json.dump({en: s for s, en in pairs}, open(f'{B}/es_pairs.json', 'w'), indent=1)
    print('built', pairs)
