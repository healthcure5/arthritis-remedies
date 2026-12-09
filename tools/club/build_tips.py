"""Build the short Mon/Wed/Fri Club member emails in the Sunday letter design."""
import html, os, json
from tips import TIPS
e = lambda s: html.escape(s, quote=False)
os.makedirs('out/tips', exist_ok=True)
LIB = 'https://hingewellco.com/club-members-11d834b9/'
def build(t):
    paras = ''.join('<p class="p">%s</p>' % e(p) for p in t['paras'])
    bl, bt = t['box']
    box = ('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="margin:6px 0 24px"><tr>'
           '<td style="background:#EEF4EA;border-radius:10px;padding:18px 20px;">'
           '<p style="font:bold 13px/18px Arial,Helvetica,sans-serif;color:#2F5D3A;letter-spacing:1px;margin:0 0 8px">%s</p>'
           '<p style="font:17px/27px Arial,Helvetica,sans-serif;color:#111;margin:0">%s</p></td></tr></table>') % (bl, e(bt))
    note = '<p class="p">%s</p>' % e(t['note']) if t['note'] else ''
    return f'''<!DOCTYPE html>
<html>
<head>
<!--{{$head_top}}-->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
.p{{font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px}}
</style>
<title>{e(t['subject'])}</title>
<!--{{$head_bottom}}-->
</head>
<body class="" style="margin:0;padding:0;background:#FFFFFF">
<!--{{$body_top}}-->
<div style="display:none;max-height:0;overflow:hidden;opacity:0">{e(t['pre'])}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0">
<tr>
<td align="center" style="padding:28px 22px 34px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px">
<tr>
<td>
<p style="font:bold 14px/20px Arial,Helvetica,sans-serif;color:#0B3B44;letter-spacing:1px;margin:0 0 18px">THE HINGEWELL CLUB · {t['label']}</p>
<p class="p">Good morning {{$name|default('there')}},</p>
{paras}
{box}
{note}
<p style="font:16px/26px Arial,Helvetica,sans-serif;color:#111;margin:0 0 22px">This week's full routine and recipe are in <a builder-link-id="-1" href="{LIB}" style="color:#1E6670;font-weight:bold">your members' library</a>.</p>
<img src="https://hingewellco.com/images/email/signature-andre.png" width="170" alt="Andre" style="display:block;width:170px;height:auto;border:0;margin:0 0 26px">
<div style="border-top:1px solid #DDD;margin:8px 0 16px"></div>
<p style="font:13px/20px Arial,Helvetica,sans-serif;color:#555;margin:0;text-align:center">This is general information, not personal medical advice. Check with your doctor before you try anything new.<br>
<br>
You're receiving this because you're a member of the Hingewell Club. Need a break? Reply and tell me, and I'll help you pause or cancel.<br>
<a builder-link-id="-2" href="{{$unsubscribe}}" style="color:#555">Unsubscribe</a></p>
</td>
</tr>
</table>
</td>
</tr>
</table>
<!--{{$body_bottom}}-->
</body>
</html>'''
idx = []
for t in TIPS:
    h = build(t); f = 'out/tips/%s-%s.html' % (t['date'], t['day'][:3].lower())
    open(f, 'w').write(h)
    md = t['date'][5:]; mon = {'12':'Dec','01':'Jan'}[md[:2]]
    idx.append(dict(file=f, date=t['date'], subject=t['subject'],
        name='Club member emails · %s · %s %d · %s' % (t['day'], mon, int(md[3:]), t['subject'])))
json.dump(idx, open('out/tips/index.json', 'w'), indent=1)
print(len(idx), idx[0]['name'])
