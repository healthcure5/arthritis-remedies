"""Dec 6: sharper pain + cost of waiting. Builds hidden previews in preview-desire/ (noindex).
Run from repo root. Pass --live to apply the same changes to the live pages instead."""
import sys, os
LIVE = '--live' in sys.argv
OUT = '.' if LIVE else 'preview-desire'
os.makedirs(OUT, exist_ok=True)

CSS = """<style>
.road{margin-top:40px}
.road-in{font-size:20px;line-height:1.6;color:var(--text);max-width:62ch;margin:14px 0 0}
.road-cols{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:30px}
.road-col{border-radius:16px;padding:26px 26px 22px}
.road-col h3{margin:0 0 14px;font-size:16px;letter-spacing:.12em;text-transform:uppercase;font-weight:700}
.road-col ul{list-style:none;margin:0;padding:0}
.road-col li{position:relative;padding:0 0 0 34px;margin:0 0 14px;font-size:20px;line-height:1.45}
.road-col li:before{content:"";position:absolute;left:0;top:.28em;width:20px;height:20px;border-radius:50%}
.road-no{background:#F1ECE6;color:#5E554C}
.road-no h3{color:#665B50}
.road-no li:before{background:#D8CFC5}
.road-no li:after{content:"";position:absolute;left:5px;top:calc(.28em + 9px);width:10px;height:2px;background:#7A6E62}
.road-yes{background:#E2F0EF;color:var(--ink)}
.road-yes h3{color:#1F6468}
.road-yes li:before{background:#2E7D80}
.road-yes li:after{content:"";position:absolute;left:6px;top:calc(.28em + 4px);width:5px;height:9px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(45deg)}
.road-note{margin:18px 0 0;font-size:18px;line-height:1.55;color:var(--text);max-width:68ch}
.road-end{margin:30px 0 0;font-size:21px;line-height:1.55;color:var(--ink);max-width:60ch}
.road .btns{margin-top:18px}
@media (max-width:760px){.road-cols{grid-template-columns:1fr}.road-col{padding:22px 20px 16px}.road-col li,.road-in{font-size:19px}}
</style>"""

def rep(h, old, new, f):
    assert h.count(old) == 1, (f, old[:70], h.count(old))
    return h.replace(old, new)

def prev(h):
    if LIVE: return h
    import re as _re
    h = _re.sub(r'<head[^>]*>', lambda m: m.group(0) + '<base href="/">', h, count=1)
    return h.replace('</head>', '<meta name="robots" content="noindex, nofollow"></head>', 1)

# ---------------- home
f = 'index.html'; h = open(f).read()
old_story = ("""<div class="story-h"><h2>We know what the first hour with arthritis can look like.</h2></div><div><p style="margin-top:0">Hands that won't quite close around the coffee cup. The railing held a little tighter on the way down. A drawer of gels and pills that didn't help much.</p><p>And it rarely stays in the morning. The walk gets skipped. The jar gets handed to someone else. Bit by bit, the day starts bending around your joints.</p><p>Now picture that first hour going differently: you're up, dressed and holding your coffee before you've given your hands a thought.</p><p>We start with that first hour: slow, easy moves from the edge of the bed or a chair, built to open you up a little more each day.</p></div>""")
new_story = ("""<div class="story-h"><h2>You're not imagining it, and it isn't just your age.</h2></div><div><p style="margin-top:0">You wake up stiff. You shuffle to the bathroom before you can really walk, and some days the stiffness hangs on until lunch.</p><p>The stairs are where it shows. A hand on the rail, then both, one step at a time, hoping nobody's waiting behind you. The jar goes to someone else. Your ring stays in the dish because it won't slide over the knuckle anymore.</p><p>Then you mention it, and someone says it's just getting older, as if the only thing left is to put up with it. It isn't. There's a lot you can do, and it starts smaller than you'd think.</p></div>""")
i = h.index('<div class="story-h">'); j = h.index('<div class="vids slide"', i)
h = h[:i] + new_story + '\n' + h[j:]
road = ("""<section class="s alt"><div class="w road"><h2>Two ways the next year can go</h2>
<p class="road-in">Arthritis rarely takes much in a single day. It takes a little at a time. Moving hurts, so you move less. The muscles that hold the joint steady get weaker, the joint carries more of the load, and the next time hurts a bit more. That slow slide is why waiting feels free, and isn't.</p>
<div class="road-cols"><div class="road-col road-no"><h3>If nothing changes</h3><ul><li>Mornings that stay stiff until lunch</li><li>Stairs one at a time, both hands on the rail</li><li>Walks that get shorter, then get skipped</li><li>Plans picked by what your joints will allow</li></ul></div>
<div class="road-col road-yes"><h3>What we work toward with you</h3><ul><li>Up and moving before your coffee goes cold</li><li>A steady step on the stairs, one hand free</li><li>Back out the door, a little farther each week</li><li>Saying yes again, and working out the rest later</li></ul></div></div>
<p class="road-note">The CDC estimates that 25.7 million of the 58.5 million US adults with arthritis say it limits what they can do. Staying active is one of the best ways to keep doing the things you love.</p>
<p class="road-end">It turns around the same way it slid: a little at a time, starting with a few easy minutes tomorrow morning.</p>
<div class="btns"><a class="b b1" href="guide.html">Get the free book</a></div>
</div></section>
<section class="s"><div class="w"><h2>How Hingewell helps with arthritis</h2>""")
h = rep(h, '<section class="s"><div class="w"><h2>How Hingewell helps with arthritis</h2>', road, f)
h = rep(h, 'Hingewell turns that research into gentle moves you can do sitting down', 'Hingewell turns that research into moves you can do sitting down', f)
src_cdc = '<a href="https://www.cdc.gov/cdi/indicator-definitions/arthritis.html" rel="noopener" target="_blank">CDC Chronic Disease Indicators: arthritis and activity limitation</a><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3308081/" rel="noopener" target="_blank">Arthritis Research &amp; Therapy: thigh muscle weakness in knee arthritis (2011)</a>'
h = rep(h, '<div class="ft-src-list">', '<div class="ft-src-list">' + src_cdc, f)
h = rep(h, 'Holding a mug, turning a key, opening a jar. Built to bring your hands back into your day.', 'Holding a mug, turning a key, doing up a button. Built to bring your hands back into your day.', f)
h = rep(h, '<li>Your hands back on the jar lids you now pass to someone else.</li>', '<li>Your hands back on the small jobs you now hand to someone else.</li>', f)
h = h.replace('</head>', CSS + '</head>', 1)
open(os.path.join(OUT, f), 'w').write(prev(h))

# ---------------- book
f = 'book.html'; h = open(f).read()
old = ("""<h2>Because guessing wears you down.</h2><p>A neighbor swears by one thing, a video promises another. You try a few, they cost you time and hope, and you're never quite sure whether anything helps.</p><p>It adds up. A cupboard of half-used bottles, and the feeling that maybe nothing will work for you. That feeling costs more than the money, because it's what makes people stop trying.</p><p>We wrote The Joint Reset so your time and your hope go to the things most likely to help.</p>""")
new = ("""<h2>Guessing costs you more than money.</h2><p>A neighbor swears by one thing, a video promises another. You try a few. Meanwhile the mornings stay stiff, the stairs get a little harder, and you start to wonder whether anything will work for you.</p><p>The half-used bottles in the cupboard are the small cost. The bigger one is the months that slip by while your joints stiffen and trying starts to feel pointless.</p><p>The Joint Reset puts it in order for you, starting with what to do today when it hurts. By the last page, you know what to keep doing so your mornings get easier instead of harder.</p>""")
h = rep(h, old, new, f)
h = rep(h, "<h1>Stop guessing at arthritis remedies. Know what's worth trying, and start this week.</h1>", "<h1>Your joints can feel better than this. Here's where to start.</h1>", f)
ben_i = h.index('<section class="s alt"><div class="w"><h2>What you\'ll get from it</h2>')
ben_j = h.index('</section>', ben_i) + len('</section>')
benefits = h[ben_i:ben_j]
h = h[:ben_i] + h[ben_j:]
pain_i = h.index('<section class="s"><div class="w split">\n<div><h2>Guessing costs you more than money.</h2>')
pain_j = h.index('</section>', pain_i) + len('</section>')
h = h[:pain_j] + '\n' + benefits + h[pain_j:]
open(os.path.join(OUT, f), 'w').write(prev(h))

# ---------------- program
f = 'course-info.html'; h = open(f).read()
anchor = '<section class="s alt"><div class="w"><h2>What one day looks like</h2>'
wait = ("""<section class="s"><div class="w" style="max-width:780px"><h2>When moving hurts, it's tempting to wait it out.</h2><p style="font-size:20px;line-height:1.6">So you rest the knee, skip the walk and hope tomorrow's better. But joints that sit still stiffen, and the muscles around them weaken, so tomorrow can be harder instead of easier.</p><p style="font-size:20px;line-height:1.6">The Program starts turning that around on day one. A few easy minutes, seated if you like, then a little more as your body allows. Each morning you move makes the next one a bit easier to face.</p></div></section>
""" + anchor)
h = rep(h, anchor, wait, f)
open(os.path.join(OUT, f), 'w').write(prev(h))
print('done', OUT)
