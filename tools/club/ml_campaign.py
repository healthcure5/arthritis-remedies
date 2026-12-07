"""Build Club Sunday campaign HTML in the MailerLite letter design (www.hingewellco.com)."""
import json, glob, os, html, sys
HERE = os.path.dirname(os.path.abspath(__file__))
D = 'https://www.hingewellco.com'
e = lambda s: html.escape(s, quote=False)

def box(label, inner, bg, extra=''):
    return ('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="margin:6px 0 24px"><tr>'
            '<td style="background:%s;border-radius:10px;padding:18px 20px;%s">'
            '<p style="font:bold 13px/18px Arial,Helvetica,sans-serif;color:#2F5D3A;letter-spacing:1px;margin:0 0 8px">%s</p>%s</td></tr></table>') % (bg, extra, label, inner)

def build(m, w):
    r, rc = m['routine'], w['recipe']
    letter = ''.join('<p class="p">%s</p>' % e(p) for p in w['letter'])
    src = '<p style="font:14px/22px Arial,Helvetica,sans-serif;color:#666;margin:0 0 24px">Source: %s</p>' % e(w['letter_source'])
    iit = ''
    if w.get('is_it_true'):
        q, a, v = w['is_it_true']
        iit = box('IS IT TRUE?', '<p style="font:bold 18px/26px Arial,Helvetica,sans-serif;color:#000;margin:0 0 8px">%s</p>'
                  '<p style="font:16px/26px Arial,Helvetica,sans-serif;color:#111;margin:0 0 8px">%s</p>'
                  '<p style="font:16px/26px Arial,Helvetica,sans-serif;color:#111;margin:0"><b>Verdict:</b> %s</p>' % (e(q), e(a), e(v)),
                  '#EEF5F5', 'border-left:4px solid #235560')
    li = lambda xs: ''.join('<li style="margin:0 0 8px">%s</li>' % e(x) for x in xs)
    routine = box("THIS WEEK'S ROUTINE", '<p style="font:16px/26px Arial,Helvetica,sans-serif;color:#111;margin:0 0 12px"><b>%s</b></p>'
                  '<ol style="font:17px/27px Arial,Helvetica,sans-serif;color:#111;margin:0;padding-left:22px">%s</ol>'
                  '<p style="font:15px/23px Arial,Helvetica,sans-serif;color:#46564B;margin:10px 0 0">%s</p>' % (e(w['routine_note']), li(r['steps']), e(r['safety'])), '#EEF4EA')
    recipe = box("THIS WEEK'S RECIPE", '<p style="font:bold 20px/28px Arial,Helvetica,sans-serif;color:#1A2A20;margin:0 0 2px">%s</p>'
                 '<p style="font:15px/22px Arial,Helvetica,sans-serif;color:#555;margin:0 0 10px">%s</p>'
                 '<p style="font:16px/26px Arial,Helvetica,sans-serif;color:#111;margin:0 0 10px">%s</p>'
                 '<p style="font:bold 16px Arial,sans-serif;margin:0 0 6px">You\'ll need</p>'
                 '<ul style="font:17px/27px Arial,Helvetica,sans-serif;color:#111;margin:0 0 12px;padding-left:22px">%s</ul>'
                 '<p style="font:bold 16px Arial,sans-serif;margin:0 0 6px">How to make it</p>'
                 '<ol style="font:17px/27px Arial,Helvetica,sans-serif;color:#111;margin:0;padding-left:22px">%s</ol>' % (
                     e(rc['title']), e(rc['serves']), e(rc['why']), li(rc['ingredients']), li(rc['steps'])), '#FBF6EC')
    ch = box("THIS WEEKEND'S CHALLENGE", '<p style="font:17px/27px Arial,Helvetica,sans-serif;color:#111;margin:0">%s</p>' % e(w['challenge']),
             '#FFF3D6', 'border-left:5px solid #F5B44E')
    turn = box('YOUR TURN', '<p style="font:16px/26px Arial,Helvetica,sans-serif;color:#111;margin:0">%s Hit reply and tell me, or send it through Ask Hingewell in your library.</p>' % e(w['your_turn']), '#F6F2EA')
    return ('<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<style>.p{font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px}.li{margin:0 0 10px}</style><title>%s</title></head>'
            '<body style="margin:0;padding:0;background:#FFFFFF"><div style="display:none;max-height:0;overflow:hidden;opacity:0">%s</div>'
            '<table role="presentation" width="100%%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:0;background:#8B714C">'
            '<img src="%s/images/email/hero-club.jpg" width="600" alt="Two hands wrapped around a warm mug of ginger tea" style="display:block;width:100%%;max-width:1200px;height:auto;border:0;margin:0 auto"></td></tr></table>'
            '<table role="presentation" width="100%%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:24px 22px 34px">'
            '<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%%;max-width:600px"><tr><td>'
            '<p style="font:bold 14px/20px Arial,Helvetica,sans-serif;color:#0B3B44;letter-spacing:1px;margin:0 0 18px">THE HINGEWELL CLUB &middot; %s, WEEK %d</p>'
            '<p class="p">Good morning {$name|default(\'there\')},</p>%s%s%s%s%s%s'
            '<p style="font:17px/28px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px">Everything from the Club, including this month\'s printable tracker and every past routine and recipe, is in your members\' library.</p>'
            '<p style="margin:0 0 24px"><a href="%s/club-members-11d834b9/" style="display:inline-block;background:#1E6670;color:#fff;font:bold 18px Arial,Helvetica,sans-serif;text-decoration:none;padding:14px 26px;border-radius:999px">Open your library</a></p>%s'
            '<img src="%s/images/email/signature-andre.png" width="170" alt="Andre" style="display:block;width:170px;height:auto;border:0;margin:0 0 26px">'
            '<div style="border-top:1px solid #DDD;margin:8px 0 16px"></div>'
            '<p style="font:13px/20px Arial,Helvetica,sans-serif;color:#555;margin:0;text-align:center">This is general information, not personal medical advice. Check with your doctor before you try anything new.<br><br>'
            'You\'re receiving this because you\'re a member of the Hingewell Club. Need a break? Reply and tell me, and I\'ll help you pause or cancel.<br>'
            '<a href="{$unsubscribe}" style="color:#555">Unsubscribe</a></p></td></tr></table></td></tr></table></body></html>') % (
        e(w['subject']), e(w['preheader']), D, m['month'].upper(), w['week'], letter, src, iit, routine, recipe, ch, D, turn, D)

if __name__ == '__main__':
    out = os.path.join(HERE, 'out', 'ml')
    os.makedirs(out, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(HERE, 'month*.json'))):
        m = json.load(open(f))
        for w in m['weeks']:
            h = build(m, w)
            bad = [b for b in ['—', 'gentle', 'P.S', 'myhingecare', ' cure'] if b in h]
            p = os.path.join(out, '%s-w%d.html' % (m['slug'], w['week']))
            open(p, 'w').write(h)
            print(os.path.basename(p), len(h), w['subject'], bad)
