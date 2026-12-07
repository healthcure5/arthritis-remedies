#!/usr/bin/env python3
"""Turn the approved test emails into send-ready HTML + plain text for MailerLite (Dec 2).
Writes tools/dec2/live/<key>.html and <key>.txt."""
import os, re, html as _h, json
HERE = os.path.dirname(os.path.abspath(__file__))
ns = {'__file__': os.path.join(HERE, 'email_previews.py')}
src = open(os.path.join(HERE, 'email_previews.py'), encoding='utf-8').read().replace('\nmain()', '\n')
exec(src, ns)
E = ns['E']; S = 'https://www.hingewellco.com'
OUT = os.path.join(HERE, 'live'); os.makedirs(OUT, exist_ok=True)

L = {  # links, in the order the '#' links appear in each email
 'free-1': [f'{S}/guide-files/7-bad-habits-that-keep-you-stuck.pdf'], 'free-3': [f'{S}/book.html'], 'free-4': [f'{S}/book.html'],
 'free-5': [f'{S}/shop/book-checkout.html'], 'free-6': [f'{S}/shop/book-checkout.html'], 'free-7': [f'{S}/course-info.html'],
 'book-1': [f'{S}/read/the-joint-reset.html', f'{S}/read/the-joint-reset.pdf'], 'book-2': [f'{S}/read/the-joint-reset.html'], 'book-4': [f'{S}/program-offer.html'],
 'program-1': [f'{S}/program-38d69f61/'], 'program-2': [f'{S}/program-38d69f61/'], 'program-5': [f'{S}/program-38d69f61/'],
 'program-4': [f'{S}/personal-plan.html'], 'program-6': [f'{S}/program-38d69f61/'],
 'challenge-5': [f'{S}/course-info.html'], 'challenge-6': [f'{S}/course-info.html'],
 'notbuy-1': [f'{S}/guide-files/7-things-not-to-buy-for-arthritis.pdf'], 'notbuy-2': [f'{S}/shop/book-checkout.html'],
 'parent-1': [f'{S}/guide-files/7-well-meant-mistakes-parent-with-arthritis.pdf'], 'parent-2': [f'{S}/gift.html'],
 'club-welcome': [f'{S}/club-members-11d834b9/'], 'plan-delivery': [f'{S}/personal-plan-start.html'], 'plan-day0': [f'{S}/my-plan/'],
}
DAYS = json.load(open(os.path.join(HERE, '..', 'personal-plan', 'days.json'), encoding='utf-8'))
for d in DAYS:
    L[f'plan-day{d["d"]:02d}'] = [f'{S}/my-plan/', f'https://www.youtube.com/watch?v={d["video"][0]}']

NAME = "{$name|default('there')}"
FOOT = ('This is general information, not personal medical advice. Check with your doctor before you try anything new.<br><br>'
        '{why}<br><a href="{{$unsubscribe}}" style="color:#555">Unsubscribe</a>')

def body_live(k, b):
    links = list(L.get(k, []))
    def rep(m):
        if not links: raise SystemExit(f'{k}: more # links than mapped')
        return 'href="' + links.pop(0) + '"'
    b = re.sub(r'href="#"', rep, b)
    if links: raise SystemExit(f'{k}: unused links {links}')
    b = b.replace('Hi Ana,', f'Hi {NAME},').replace('Good morning Ana', f'Good morning {NAME}')
    b = b.replace('/t/images/', f'{S}/images/')
    return b

def wrap(e, body, k):
    hf, alt, edge = ns['hero_for'](k)
    PST = 'font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px'
    body = body.replace(f'style="{PST}"', 'class="p"')
    body = body.replace('style="margin:0 0 10px"', 'class="li"')
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<style>.p{font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px}.li{margin:0 0 10px}</style></head>'
            '<body style="margin:0;padding:0;background:#FFFFFF">'
            f'<div style="display:none;max-height:0;overflow:hidden;opacity:0">{_h.escape(e["pre"])}</div>'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:0;background:{edge}">'
            f'<img src="{S}/images/email/{hf}" width="600" alt="{alt}" style="display:block;width:100%;max-width:1200px;height:auto;border:0;margin:0 auto"></td></tr></table>'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:24px 22px 34px">'
            '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px"><tr><td>'
            + body +
            f'<p style="font:13px/20px Arial,Helvetica,sans-serif;color:#555;margin:0;text-align:center">{FOOT.format(why=e["why"])}</p>'
            '</td></tr></table></td></tr></table></body></html>')

def plain(k, e, body):
    t = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: re.sub('<[^>]+>', '', m.group(2)) + ': ' + m.group(1), body, flags=re.S)
    t = re.sub(r'<li[^>]*>', '\n- ', t); t = re.sub(r'</(p|ol|ul|div)>', '\n\n', t); 
    t = re.sub(r'<img[^>]*>', '', t); t = _h.unescape(re.sub(r'<[^>]+>', '', t))
    t = re.sub(r'[ \t]+', ' ', t); t = re.sub(r'\n\s*\n\s*\n+', '\n\n', t).strip()
    tail = '\n\nUnsubscribe: {$unsubscribe}'
    if len(t) + len(tail) > 1000:
        cut = t[:1000 - len(tail) - 60]; cut = cut[:cut.rfind('\n')]
        t = cut.strip() + '\n\nRead the rest: {$url}'
    return t + tail

def main():
    keys = list(E)
    for k in keys:
        b = body_live(k, E[k]['body'])
        open(os.path.join(OUT, k + '.html'), 'w', encoding='utf-8').write(wrap(E[k], b, k))
        open(os.path.join(OUT, k + '.txt'), 'w', encoding='utf-8').write(plain(k, E[k], b))
    print(len(keys), 'emails written')
main()
