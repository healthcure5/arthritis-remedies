#!/usr/bin/env python3
"""Hidden preview pages of the revised emails (t/emails/). Nothing is sent or changed in MailerLite."""
import os, html
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 't', 'emails')
SITE = 'https://www.hingewellco.com'
P = 'font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px'
BTN = 'display:inline-block;background:#1E6670;color:#fff;font:bold 18px Arial,Helvetica,sans-serif;text-decoration:none;padding:15px 28px;border-radius:999px'
BTN_P = 'display:inline-block;background:#5B2A4E;color:#fff;font:bold 18px Arial,Helvetica,sans-serif;text-decoration:none;padding:15px 28px;border-radius:999px'
FOOT = ('This is general information, not personal medical advice. Check with your doctor before you try anything new.'
        '<br><br>{why}<br>Hingewell · [NEED ADDRESS: virtual mailbox]<br><a href="#" style="color:#555">Unsubscribe</a>')

def p(t): return f'<p style="{P}">{t}</p>'
def ul(items): return '<ul style="font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px;padding-left:24px">' + ''.join(f'<li style="margin:0 0 10px">{i}</li>' for i in items) + '</ul>'
def btn(t, href, style=BTN): return f'<p style="margin:6px 0 26px"><a href="{href}" style="{style}">{t}</a></p>'
def cover(src, alt): return f'<p style="margin:4px 0 16px"><img src="{src}" width="170" alt="{alt}" style="display:block;width:170px;height:auto;border-radius:4px 8px 8px 4px;border:1px solid #D0D0D0"></p>'
def label(t, color='#0B3B44'): return f'<p style="font:bold 14px/20px Arial,Helvetica,sans-serif;color:{color};letter-spacing:1px;margin:0 0 18px">{t}</p>'
HI = p('Hi Ana,')
SIGN = (f'<p style="{P.replace("0 0 20px","0 0 4px")}">Warmly,</p>'
        f'<img src="{SITE}/images/email/signature-andre.png" width="170" alt="Andre" style="display:block;width:170px;height:auto;margin:0 0 30px">')

def email(subject, pre, body, why, changed):
    return dict(subject=subject, pre=pre, body=body, why=why, changed=changed)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'email_copy.py'),encoding='utf-8').read())


HERO = {  # banner per email group: (file, alt, edge color)
 'free': ('hero-free.jpg', 'A woman in a green fleece out on a morning walk', '#195760'),
 'notbuy': ('hero-notbuy.jpg', 'A smiling woman with long silver hair', '#914B31'),
 'parent': ('hero-parent.jpg', 'An older couple smiling together', '#3C5C48'),
 'challenge': ('hero-challenge.jpg', 'A man on a kitchen chair lifting one leg in a gentle stretch', '#223E69'),
 'club': ('hero-club.jpg', 'Two hands wrapped around a warm mug of ginger tea', '#8B714C'),
 'book': ('hero-book.jpg', 'A cozy armchair with a blanket, a lamp and an open notebook', '#D2CBBB'),
 'program': ('hero-program.jpg', 'An older couple on a leafy path, and walking shoes by an open door', '#4E2343'),
 'plan': ('hero-plan.jpg', 'A couple walking a country path, and morning light through a window', '#245281'),
}
def hero_for(k):
    return HERO[k.split('-')[0]]

NAMES = {'free':'Free book series','book':'Book buyers','program':'Program buyers','challenge':'Easier Mornings challenge','notbuy':'Not to Buy free book','parent':'Parent free book','club':'Club','plan':'Personal Joint Plan'}

def page(k, e):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Test email: {html.escape(e["subject"])}</title></head>
<body style="margin:0;background:#F2F2F2;font-family:Arial,Helvetica,sans-serif">
<div style="max-width:640px;margin:0 auto;padding:16px 12px 40px">
<p style="font:14px/1.4 Arial;color:#4A3800;background:#FFF3D6;padding:10px 12px;border-radius:8px;margin:0 0 12px">Test preview. Not sent. <a href="index.html" style="color:#4A3800">All test emails</a><br><b>Sends:</b> {e["when"]}<br><b>Written for:</b> {e["who"]}<br><b>What changed:</b> {e["changed"]}</p>
<div style="background:#fff;border-radius:10px;padding:14px 16px;margin:0 0 10px;font:15px/1.45 Arial;color:#333"><b>From:</b> Hingewell<br><b>Subject:</b> {html.escape(e["subject"])}<br><b>Preview line:</b> {html.escape(e["pre"])}</div>
<div style="background:#fff;border-radius:10px;overflow:hidden"><img src="{SITE}/images/email/{hero_for(k)[0]}" alt="{hero_for(k)[1]}" style="display:block;width:100%;height:auto"><div style="padding:24px 22px 34px">{e["body"]}
<p style="font:13px/20px Arial,Helvetica,sans-serif;color:#555;margin:0;text-align:center">{FOOT.format(why=e["why"])}</p></div></div></div></body></html>'''

def main():
    os.makedirs(OUT, exist_ok=True)
    rows = ''; last = None
    for k in E:
        e = E[k]; open(os.path.join(OUT, k + '.html'), 'w', encoding='utf-8').write(page(k, e))
        g = k.split('-')[0]
        if g != last: rows += f'<h2 style="font:700 20px Arial;color:#0B3B44;margin:26px 0 8px">{NAMES[g]}</h2>'; last = g
        rows += f'<p style="margin:6px 0"><a href="{k}.html" style="color:#1E6670;font:17px Arial">{html.escape(e["subject"])}</a> <span style="color:#666;font-size:15px">· {html.escape(e["when"])}</span></p>'
    idx = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Test emails | Hingewell</title></head>
<body style="margin:0;background:#FAFAF7;font:17px/1.5 Arial,Helvetica,sans-serif;color:#1E2A2C"><div style="max-width:720px;margin:0 auto;padding:28px 18px 50px">
<h1 style="font:800 30px Arial;color:#0B3B44;margin:0 0 8px">Test emails</h1>
<p>Every email, rewritten with the skills: who each one is for, when it sends, and what changed. Books and links sit at the bottom. Nothing has been sent, and MailerLite hasn't changed.</p><p style="color:#555;font-size:15px">Not here: the Christmas email (already sent today). The buyer-sorting automation sends no emails.</p>{rows}
<p style="margin-top:28px"><a href="../changes.html" style="color:#1E6670">Website test pages</a></p></div></body></html>'''
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(idx)
    print(len(E), 'previews')
main()
