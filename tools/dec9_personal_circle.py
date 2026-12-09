"""Dec 9: rename Personal Joint Plan -> The Personal Circle; hide the old $297 Circle; voice touches."""
import re, os
R = '/home/claude/arthritis-remedies/'
def edit(f, pairs):
    p = R + f; t = open(p).read()
    for a, b in pairs:
        assert a in t, (f, a[:60]); t = t.replace(a, b)
    open(p, 'w').write(t)

edit('personal-plan.html', [
 ('<title>Your Personal Joint Plan | Hingewell</title>', '<title>The Personal Circle | Hingewell</title>'),
 ('content="Your Personal Joint Plan | Hingewell"', 'content="The Personal Circle | Hingewell"'),
 ('Your Personal Joint Plan · 30 days with our team', 'The Personal Circle · 30 days with our team'),
 ("<p>That's the part we do for you. One plan, built from your answers, that fits the life you already have.</p></div>",
  "<p>That's the part we do for you. One plan, built from your answers, that fits the life you already have.</p>"
  "<p>I learned this with my grandma. She worked hard to move more, and it helped, slowly. But nobody told her which moves fit her joints, or how long to do them, so we guessed. The Personal Circle is the answer we never had: you, plus a small team that knows your joints by name and adjusts the plan as you go.</p>"
  "<p>We call it a circle because that's how it works. You talk, we listen, the plan changes, round and round for 30 days. No lectures. Just you and the people on your side.</p></div>"),
 ('Your plan for Tuesday, and our team working on it with you for the 29 days after.',
  'Your plan for Tuesday, and your circle working on it with you for the 29 days after.'),
])
edit('personal-plan-start.html', [('your Personal Joint Plan will be in your inbox', 'your first Personal Circle plan will be in your inbox')])
edit('my-plan/demo.json', [('what a Personal Joint Plan looks like', 'what a Personal Circle plan looks like')])
edit('my-plan/index.html', [('completed a 30-day Personal Joint Plan', 'completed 30 days in The Personal Circle')])
edit('refund.html', [
 ('<h2 style="font-size:28px;margin-top:22px">Your Personal Joint Plan</h2>', '<h2 style="font-size:28px;margin-top:22px">The Personal Circle</h2>'),
 ('<h2 style="font-size:28px;margin-top:22px">The Circle</h2>\n<p>Change your mind before the first call and we refund you in full. After the first call, if it isn\'t what you hoped, tell us within 7 days and we refund you in full then too.</p>\n', ''),
])
edit('about-hingewell.html', [('<li><a href="circle.html"><b>The Circle</b></a>: five live evenings by video with an arthritis group who get it. $297.</li>', '')])
# hide old Circle from search
p = R + 'circle.html'; t = open(p).read()
if 'noindex' not in t:
    t = t.replace('<head>', '<head><meta name="robots" content="noindex">', 1); open(p, 'w').write(t)
sm = R + 'sitemap.xml'
if os.path.exists(sm):
    t = open(sm).read(); t2 = re.sub(r'\s*<url>\s*<loc>[^<]*/circle\.html</loc>.*?</url>', '', t, flags=re.S)
    open(sm, 'w').write(t2); print('sitemap', t != t2)
print('ok')
