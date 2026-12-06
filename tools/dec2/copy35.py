#!/usr/bin/env python3
"""Dec 2 copy check: the line, order and spacing fixes from claude/copy-check-dec2.md."""
import re,os,glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
miss=[]; done=0
def ed(f,pairs):
    global done
    h=open(f,encoding='utf-8').read()
    for a,b in pairs:
        if a not in h: miss.append((f,a[:70])); continue
        h=h.replace(a,b); done+=1
    open(f,'w',encoding='utf-8').write(h)
def move(f,start,end_marker,before_marker):
    """cut the block from `start` up to (not incl.) end_marker and paste it before before_marker"""
    global done
    h=open(f,encoding='utf-8').read(); i=h.find(start); j=h.find(end_marker,i+1)
    if i<0 or j<0 or before_marker not in h: miss.append((f,'MOVE '+start[:50])); return
    blk=h[i:j]; h=h[:i]+h[j:]; k=h.find(before_marker); h=h[:k]+blk+h[k:]; done+=1
    open(f,'w',encoding='utf-8').write(h)

# ---------- home
ed('index.html',[
 ("Hingewell gives you short routines you can do sitting down, plus straight answers about what eases stiff, sore joints and what doesn't, so you can loosen up before the day asks anything of you.",
  "Hingewell gives you short routines and straight answers about what eases stiff, sore joints. So you can loosen up before the day asks anything of you."),
 ("So that's where we start: slow, easy moves","We start with that first hour: slow, easy moves"),
 ("The Hingewell Program is built to help you open up and loosen up, so the stiff start to the day gets shorter and your morning is yours again.",
  "The stiff start to the day gets shorter, and the morning is yours again."),
 ("The Program is meant to bring your hands back into your day, so holding a mug, turning a key and opening a jar get easier again.",
  "Holding a mug, turning a key, opening a jar. Built to bring your hands back into your day."),
 ("We build you up with short routines at your pace, in versions for different people and different kinds of arthritis, so you never have to overdo it.",
  "Short routines at your pace, with versions for different kinds of arthritis. You never have to overdo it."),
 ("<li>Built to make the first steps out of bed feel less like a test.</li>","<li>First steps out of bed that feel less like a test.</li>"),
 ("<li>Meant to help your hands with the lids you now pass to someone else.</li>","<li>Help for your hands with the lids you now pass to someone else.</li>"),
 ("And a real person to ask when you're stuck. Join for yourself","And a real person to ask when you're stuck.</p><p>Join for yourself"),
 ("<p>Start free today. Go further only if it helps.</p>","<p>The free book is in your inbox in a minute or two.</p>"),
])
# About box: out of the story, down beside the sources
h=open('index.html').read()
m=re.search(r'<div class="quote"><p class="eye">About Hingewell</p>.*?</div>\n',h,re.S)
if m and '<section class="s sources"><div class="w">' in h:
    blk=m.group(0); h=h.replace(blk,'',1)
    h=h.replace('<section class="s sources"><div class="w">','<section class="s"><div class="w">\n'+blk+'</div></section>\n<section class="s sources"><div class="w">',1)
    open('index.html','w').write(h); done+=1
else: miss.append(('index.html','MOVE about box'))

# ---------- free book pages
for f in ['guide.html','free-guide-money.html']:
    ed(f,[("Am I too old to start?","Is it easy to read?"),("No. It's in large, easy-to-read print, and every fix works at any age.","Yes. It's in large, easy-to-read print, and every fix works at any age.")])

# ---------- The Joint Reset
ed('book.html',[
 ("Stop spending money and hope on remedies that don't work. The Joint Reset goes through the ones people ask about most,","The Joint Reset goes through the remedies people ask about most,"),
 ("Something that eases today, with what's already in your kitchen","Something to ease today's pain, with what's already in your kitchen"),
 ("Four weeks of proof, in your own handwriting, of what's helping","Four weeks of notes in your own handwriting that show what's helping"),
 ("Moving again, starting from a sturdy chair","A way to start moving again, from a sturdy chair"),
 ("so your time and your expectations go to the things most likely to help.","so your time and your hope go to the things most likely to help."),
 ('<p class="bkpart">Welcome</p>','<p class="bkpart">A page from the book</p>'),
 ("<figcaption>A page from the book, as you'll read it. For people with arthritis who are done guessing and ready to get their days back.</figcaption>",""),
 ("start here. Each one uses what you already have at home","start here. Each of these uses what you already have at home"),
 ("I bought the book. Is there a next step?","Is there a next step after the book?"),
 ("Book readers can add the Program for $77 (normally $97).","Book readers can add the Program for $77."),
])

# ---------- Program
ed('course-info.html',[
 ("We built a system that helps you loosen your stiff joints and gives you the strength to move more easily.","Short routines loosen your stiff joints and build the strength to move more easily."),
 ("the things you do for the people you love, from the kitchen to the grandchildren, come back within reach.","the things you do for the people you love come back within reach, from the kitchen to the grandchildren."),
 ("There's no falling behind; you can pause and pick up again any time.","Yes. There's no falling behind. Pause and pick up again any time."),
 ("<small>paid once, yours to keep</small>","<small>paid once</small>"),
 ('Get the Program · <s class="was" aria-label="regular price $155">$155</s> $97</a>','Get the Program · $97</a>'),
 ('<section class="s"><div class="w"><div class="safe" id="safety"><p class="safeline">Move slowly, stop if it\'s sharp, and check with your doctor if a joint is hot, red or very swollen.</p></div></div></section>\n',''),
 ("Stop if anything feels sharp, and check with your doctor if you're unsure.","Stop if anything feels sharp, and check with your doctor if a joint is hot, red or very swollen."),
])
h=open('course-info.html').read()
m=re.search(r"(<h2>What's included</h2><ul class=\"ticks\">)(.*?)(</ul>)",h,re.S)
items=re.findall(r'<li>.*?</li>',m.group(2),re.S)
def pick(k): return next(i for i in items if k in i)
order=[pick('The Hingewell App'),pick('fit your kind of arthritis'),pick('Short lessons'),pick('Straight answers'),pick('Free videos'),pick('pain tracker'),pick('flare-up plan'),pick('Questions to take'),pick('certificate')]
assert len(order)==len(items)==9
h=h.replace(m.group(0),m.group(1)+''.join(order)+m.group(3)); open('course-info.html','w').write(h); done+=1

# ---------- Club
ed('club.html',[
 ("<small>a month for the first 50 members (about 30 cents a day), then $19</small>","<small>a month for as long as you stay, if you're among the first 50. Later members pay $19.</small>"),
 ("small steps. One email every Sunday, a members' library","small steps. You get one email every Sunday, a members' library"),
 ("is built to open you up and loosen you down, with the Hingewell App.","is built to loosen stiff joints a little more each morning, with the Hingewell App."),
])
move('club.html','<section class="s"><div class="w"><h2>Want a daily routine too?</h2>','<section class="s alt" id="gift">','</main>')

# ---------- Circle
ed('circle.html',[
 ("Nineteen others and me, live by video, five evenings in a row, Monday to Friday, at 7 pm Eastern.","Nineteen others and me, live by video. Monday to Friday at 7 pm Eastern."),
 ("Ask now and you'll hear first when it's full.","Ask now and you'll be first to hear when it's ready to start."),
 ("A note on how your week went, so the next evening starts where you are.","A note on how your day went, so the next evening starts where you are."),
 ("hear how the others got on.","hear how the others did."),
 ("That's all right. Life happens. Your group will still be there the next evening.","That's all right. Your group will still be there the next evening."),
])
# ---------- Plan, gift, quiz, thank-you, 404, sample week, other "loosen you down"
ed('personal-plan.html',[("Most people don't need more information. They need a plan for Tuesday.","You don't need more information. You need a plan for Tuesday.")])
ed('gift.html',[("Forward the email with both links to the person you're giving it to","Forward the book email to the person you're giving it to")])
ed('quiz.html',[("find the one that is likely costing you most, with a natural first step to try.","find the one that's likely costing you most, and a first step to try.")])
ed('thanks-order.html',[("You just took a real step toward easier days","You just took a step toward easier days"),("<h2>We're real people, and we're here</h2>","<h2>We're here if you need us</h2>")])
ed('404.html',[("or a letter may have slipped.","or the address may have a typo.")])
ed('shop/sample-week.html',[("<h1>Arthritis Morning Stiffness</h1>","<h1>A sample week: easier arthritis mornings</h1>")])
ed('program-offer.html',[("turn it into habits that open you up and loosen you down.","turn it into habits that loosen stiff joints a little more each morning.")])
ed('shop/index.html',[("Built to open you up and loosen you down, with the Hingewell App.","Built to loosen stiff joints a little more each morning, with the Hingewell App.")])
# ---------- one spelling of "Cancel any time"
for f in glob.glob('*.html')+glob.glob('shop/*.html'):
    h=open(f).read()
    if 'Cancel anytime' in h or 'cancel anytime' in h:
        open(f,'w').write(h.replace('Cancel anytime','Cancel any time').replace('cancel anytime','cancel any time')); done+=1
print('edits applied:',done); print('MISSING:'); [print('  ',m) for m in miss]
