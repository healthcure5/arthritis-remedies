"""Rebuild the three free book PDFs (Dec 3, 2026).

Same look as the Nov 24 originals (green cover, Lora headings, Inter body, cream offer box),
with the fixes from claude/books-rating-dec3.md. Body text is 14pt for older readers.
Run from the repo root:  python3 tools/dec3/free_books.py
Writes guide-files/<name>.pdf (same file names, so every email and page link still works).
"""
import re, os, io, html
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SVG = re.search(r'<svg class="lg".*?</svg>', open(os.path.join(ROOT, 'index.html')).read(), re.S).group(0)
SVG = SVG.replace('class="lg"', 'class="lg" style="width:34px;height:26px;color:#fff"')

GREEN = '#2E5233'
CSS = """
@page { size: Letter; margin: 0.8in 0.85in 0.95in 0.85in; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: Inter, 'Helvetica Neue', Arial, sans-serif; font-size: 14pt; line-height: 1.5; color: #262626; }
h1, h2, h3 { font-family: Lora, Georgia, serif; font-weight: 400; color: #2E5233; margin: 0; text-wrap: balance; }
h2 { font-size: 24pt; line-height: 1.2; margin: 2px 0 10px; }
h3 { font-size: 18pt; line-height: 1.25; margin: 2px 0 6px; }
p { margin: 0 0 10px; }
.eye { font-weight: 600; font-size: 9.5pt; letter-spacing: .12em; text-transform: uppercase; color: #3E6B47; margin: 0 0 2px; break-after: avoid; }
.lab { font-weight: 600; font-size: 9pt; letter-spacing: .12em; text-transform: uppercase; color: #3E6B47; margin: 10px 0 2px; break-after: avoid; }
.sec { break-inside: avoid; margin: 0 0 22px; }
.head { break-inside: avoid; break-after: avoid; }
.num { font-family: Lora, Georgia, serif; color: #2E5233; margin-right: 8px; }
.sub { font-style: italic; font-family: Lora, Georgia, serif; color: #555; margin: -2px 0 8px; }
.pair { margin: 0 0 8px; }
.pair b { font-weight: 600; color: #2E5233; }
.box { border-left: 3px solid #2E5233; padding: 6px 0 6px 16px; margin: 16px 0 22px; break-inside: avoid; }
.box .eye { margin-bottom: 4px; }
.box a { color: #2E5233; font-weight: 600; }
.tag { font-weight: 600; font-size: 9pt; letter-spacing: .1em; text-transform: uppercase; color: #8A6A1F; margin: 4px 0 0; }
.say { margin: 8px 0 0; padding: 8px 12px; background: #F3EEE3; border-radius: 6px; }
.say .k { display: block; font-weight: 600; font-size: 9pt; letter-spacing: .12em; text-transform: uppercase; color: #8A6A1F; }
.say .q { font-family: Lora, Georgia, serif; font-style: italic; font-size: 14pt; color: #262626; }
.brk { break-before: page; }
.part { margin-top: 18px; }
ul.ticks { list-style: none; padding: 0; margin: 6px 0 14px; }
ul.ticks li { padding-left: 22px; position: relative; margin: 0 0 6px; color: #2E5233; }
ul.ticks li:before { content: ""; position: absolute; left: 4px; top: .62em; width: 7px; height: 7px; border-radius: 50%; background: #2E5233; }
.offer { background: #F6F1E6; border: 1.5px solid #2E5233; border-radius: 10px; padding: 14px 18px 16px; margin: 14px 0 8px; break-inside: avoid; }
.offer .eye { color: #2E5233; }
.price { font-family: Lora, Georgia, serif; font-size: 28pt; color: #2E5233; }
.price small { font-family: Inter, sans-serif; font-size: 11pt; color: #555; margin-left: 6px; }
.btn { display: inline-block; background: #2E5233; color: #fff !important; text-decoration: none; font-weight: 600; font-size: 13pt; padding: 9px 22px; border-radius: 999px; margin-top: 8px; white-space: nowrap; }
.small { font-size: 11pt; color: #555; }
.gl { margin: 0 0 6px; } .gl dt { display: inline; font-weight: 600; color: #2E5233; } .gl dt:after { content: '. '; } .gl dd { display: inline; margin: 0; } .gl dd:after { content: ''; display: block; margin-bottom: 5px; }
.gets { break-before: page; } .gets .gl dd:after { margin-bottom: 10px; }
.fine { font-size: 10.5pt; color: #555; margin-top: 18px; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0 26px; }
.cols ul { list-style: none; padding: 0; margin: 4px 0 0; }
.cols li { margin: 0 0 9px; }
.line { display: inline-block; border-bottom: 1px solid #888; width: 3.2in; height: 1em; }
.write p { margin-top: 14px; }
.bad .eye, .bad .lab, .bad h2, .bad h3, .bad .num, .bad .pair b { color: #A4282C; }
.bad.sec { border-left: 3px solid #A4282C; padding-left: 14px; }
.good.sec { border-left: 3px solid #2E5233; padding-left: 14px; }
"""

COVER_CSS = """
@page { size: Letter; margin: 0; }
html, body { margin: 0; height: 100%; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.cv { width: 8.5in; height: 11in; background: linear-gradient(160deg, #2F5E3A 0%, #1E4129 100%); color: #fff; position: relative; font-family: Inter, sans-serif; }
.brand { position: absolute; top: 0.75in; left: 0.75in; display: flex; align-items: center; gap: 10px; font-weight: 600; letter-spacing: .16em; font-size: 12pt; }
.t { position: absolute; top: 3.3in; left: 0.9in; right: 0.9in; text-align: center; }
.t h1 { font-family: Lora, Georgia, serif; font-weight: 400; font-size: 44pt; line-height: 1.12; margin: 0; letter-spacing: .01em; }
.t .s { margin-top: 30px; color: #E1BE63; font-weight: 600; letter-spacing: .16em; font-size: 13pt; text-transform: uppercase; }
.t .rule { width: 46px; height: 2px; background: #E1BE63; margin: 14px auto 0; }
.foot { position: absolute; bottom: 0.8in; left: 0; right: 0; text-align: center; font-family: Lora, Georgia, serif; font-style: italic; font-size: 12pt; color: #DCE6DE; letter-spacing: .04em; }
"""

def cover(title_lines, subtitle):
    t = '<br>'.join(html.escape(x) for x in title_lines)
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{COVER_CSS}</style></head><body><div class="cv"><div class="brand">{SVG}<span>HINGEWELL</span></div><div class="t"><h1>{t}</h1><div class="s">{html.escape(subtitle)}</div><div class="rule"></div></div><div class="foot">Hingewell</div></div></body></html>'

def footer(short):
    return ('<div style="width:100%;font-family:Inter,Arial,sans-serif;font-size:8pt;color:#777;padding:0 0.85in;display:flex;justify-content:space-between;">'
            f'<span>Hingewell · {html.escape(short)} · hingewellco.com</span><span class="pageNumber"></span></div>')

DISCLAIMER = 'General wellness information, to use alongside your doctor’s care. © 2026 Hingewell · hingewellco.com'

GETS = """<div class="gets"><p class="eye">Inside The Joint Reset</p><h2>What you get</h2><dl class="gl">
<dt>Relief for today</dt><dd>What to do on a bad arthritis morning, right at the front, so you’re not left waiting.</dd>
<dt>Know your arthritis</dt><dd>The main kinds side by side, and the steps that suit yours.</dd>
<dt>Dozens of remedies with a plain verdict</dt><dd>From ginger, turmeric and castor oil packs to cherries, so you know what’s worth your time and what to skip.</dd>
<dt>A four-week plan and a flare-day plan</dt><dd>So you always know what to do next.</dd>
<dt>A chapter on nights</dt><dd>What to do when pain keeps you awake, joint by joint.</dd>
<dt>Chair moves and easy plant-based recipes</dt><dd>Written for real kitchens and real knees.</dd>
<dt>Read it your way</dt><dd>Online at any text size, or as a PDF you can print.</dd></dl>
<p class="lab">The 30-day promise</p><p>Read it for a full month. If it isn’t right for you, email arthritis@hingewellco.com and you’ll get every cent back. No forms, no hard feelings.</p></div>"""

def offer(button, href, line, url):
    return (f'<div class="offer"><p class="eye">The Joint Reset · arthritis book</p><div class="price">$17<small>· yours to keep</small></div>'
            f'<a class="btn" href="{href}">{button}</a></div><p class="small">{line}<br>{url}</p>')

def item(eye, n, title, body, cost_label=None, cost=None, sub=None, extra=''):
    bad = eye.lower().startswith(('bad habit','money waster','mistake'))
    s = f'<div class="sec {"bad" if bad else "good"}"><div class="head"><p class="eye">{eye}</p><h3><span class="num">{n}</span>{title}</h3></div>'
    if sub: s += f'<p class="sub">{sub}</p>'
    s += body
    if cost: s += f'<p class="lab">{cost_label}</p><p>{cost}</p>'
    return s + extra + '</div>'

def P(*ps): return ''.join(f'<p>{p}</p>' for p in ps)

# ---------------------------------------------------------------- 7 Bad Habits
BH = []
BH.append('<div class="head"><p class="eye">Start here</p><h2>If arthritis makes your mornings stiff, this is for you</h2></div>')
BH.append(P('You know the routine. Sit up. Wait. Feet on the floor. Wait again. Maybe the jar lid has started to win, or you’ve begun taking the stairs one at a time and hoping nobody notices.',
 'If that sounds like your mornings, you’re in good company. About 53 million American adults live with arthritis, and more than half of them are under 65, and many of us were never told which everyday habits make it worse. This book names seven. You’ll probably recognize a few, and that’s good news, because a habit you can see is a habit you can change.',
 'Nothing here needs special equipment or much money. The answers come from your kitchen, your own two legs, warmth and a few plant remedies with real research behind them. Small things, done most days, add up to easier mornings.'))
BH.append('<div class="box"><p class="eye">Want even bigger text?</p><p>Read this book online, where you can make the words as big or small as you like. <a href="https://hingewellco.com/read/7-bad-habits.html">Read it online</a></p></div>')
BH.append('<div class="part bad"><div class="head"><p class="eye">Part one</p><h2>The seven habits that keep arthritis stuck</h2></div>'+P('None of them looks dangerous on its own. That’s the trouble. They feel normal, they stack on top of each other, and year by year they make arthritis stiffer and harder to live with.')+'</div>')
CY = 'What it costs you'
BH.append(item('Bad habit one',1,'Telling yourself arthritis is just your age',P('“My knees are just old.” “My mother had it too.” You’ve probably said it to a doctor, a friend, or yourself in the mirror. Sometimes it’s a doctor who says it, and it’s easy to take that as the final word. It sounds sensible, and it lets the arthritis off the hook.','Age raises the risk, but it doesn’t decide what happens next. The National Institutes of Health says osteoarthritis isn’t simply wear and tear, and about 300,000 American children have arthritis. Pain also rises and falls with things you can change: sleep, stress and long spells of sitting still.'),CY,'Once you believe nothing can be done, you stop doing the things that help. Stanford researchers found that people who believed they could manage their arthritis had less pain and fewer doctor visits than people who didn’t. Belief isn’t everything, but it’s where the doing starts.'))
BH.append(item('Bad habit two',2,'Resting for weeks, then overdoing it on a good day',P('When a joint hurts, keeping still feels safe. Then a good day comes. You feel like your old self, so you clean the whole house, weed the garden and carry the shopping in one trip. And you pay for it all week.','Cartilage, the cushion that osteoarthritis wears down, has no blood supply. It’s fed by joint fluid, and that fluid only moves when the joint does. Weeks of rest weaken the muscles that carry the load, and one big push is a common trigger of flares.'),CY,'Stiffness builds, and the joint bends a little less each month. Range you lose over months takes far longer to win back, so it’s worth keeping what you have.'))
BH.append(item('Bad habit three',3,'Treating sleep as a luxury',P('The hip aches, so you lie awake. You give up around five and run the day on coffee. Or you stay up late, because evening is the only time nothing hurts. Or the day goes fine, and the pain gets louder once the house goes quiet. Either way, a good night’s sleep has become something that happens to other people.','Pain and poor sleep feed each other. In a Johns Hopkins study, healthy adults whose sleep was broken up through the night felt pain more strongly the next day, and their bodies were worse at turning pain down.'),CY,'Every short night lowers your pain threshold for the next day, and a sore day makes the next night harder. The loop tightens a little more each week, until tired and sore feel like the same thing.'))
BH.append(item('Bad habit four',4,'Eating as if food doesn’t matter',P('Plenty of us were told diet has nothing to do with arthritis. So the soda, the bacon and the beer after work all stay.','For gout, food matters a great deal: sugary drinks, alcohol, red meat and organ meats push uric acid up. For rheumatoid arthritis, in a 2022 trial, 16 weeks on a low-fat vegan diet cut swollen joints from about seven to about three.'),CY,'The flares keep coming, and you miss one of the cheapest changes there is: what’s already on your plate.'))
BH.append(item('Bad habit five',5,'Reaching for a pain pill first, every day',P('A sore morning, two ibuprofen with your coffee, and you get on with your day. It works, so tomorrow you do it again. Before long, you can’t remember the last morning you started without one.','I’m not asking you to give up pain pills. They help, and there will be days you need them. The trouble starts when the pill is the only thing you do. Ibuprofen, naproxen and aspirin dull pain for a few hours, but they don’t touch what keeps arthritis going.'),CY,'Pain is how a joint tells you something is wrong. When the pill quiets it every day, you stop hearing the warning, the habits behind the pain carry on, and the joint can get worse without you noticing.'))
BH.append(item('Bad habit six',6,'Waiting for a swollen joint to settle',P('A knee swells. A knuckle stays warm and puffy for weeks. Most of us shrug and wait. Nobody wants to make a fuss.','But arthritis isn’t one illness. Osteoarthritis, rheumatoid arthritis, gout and arthritis after a tick bite each need something different. A useful rule: stiffness that clears within 30 minutes of getting up usually points to wear and tear. Stiffness that lasts longer, the same joints sore on both sides, or pain that wakes you at night points to inflammation.'),CY,'With inflammatory arthritis, the first months matter most, and a damaged joint doesn’t grow back. You can’t choose the right steps until you know which kind you have. The good news is that knowing is one appointment away.'))
BH.append(item('Bad habit seven',7,'Carrying stress, and carrying it alone',P('You don’t want to be a bother, so when someone asks, you say “I’m fine.” The worry about what comes next stays with you, sitting in your shoulders and your jaw all day.','Stress tightens the muscles around sore joints and turns up how strongly the body feels pain, and many people with rheumatoid arthritis notice flares after a hard stretch. Keeping quiet makes it heavier. Stanford’s research on arthritis self-management found that people who learned to manage their arthritis, often alongside others, had less pain.'),CY,'A tense body hurts more, and when nobody knows how hard the mornings are, nobody can help with them.'))
BH.append('<div class="sec bad"><h3>If you saw yourself in these pages</h3>'+P('Maybe it was one habit. Maybe it was most of them. Either way, notice how they lean on each other. “It’s just my age” makes trying feel pointless, so you rest, then overdo it on a good day. The pain steals your sleep, and short nights turn the pain up. The pill quiets the warning signs, so the swollen joint gets one more week, then another. And through all of it, you keep telling everyone you’re fine. No wonder the mornings keep getting harder.','None of this means you did something wrong. Nobody hands you a plan the day you’re told you have arthritis. You were left to guess, like almost everyone else, and these seven habits are what guessing looks like.')+'</div>')
BH.append('<div class="sec"><p class="eye">Now for the good part</p><h3>Every one of these can be turned around</h3><p>Most of the fixes are small enough to start today. Turn the page.</p></div>')
BH.append('<div class="brk"><div class="head"><p class="eye">Part two</p><h2>The fixes: what to do instead</h2></div><p>For each habit you just read, here’s what to do instead.</p></div>')
BH.append(item('Fix one',1,'Ask, “What’s my next step?”',P('The next time you hear yourself say “it’s just my age,” finish the sentence out loud: “so what can I do today?” Changing that one question is where everything else in this book begins.','Then start collecting proof that your body can still change. Keep a small notebook by your bed, and each evening write down one thing your body let you do that day: the jar you opened, the walk to the mailbox, the step you took without holding the rail. On a hard morning, read it back. Belief like that grows from small wins you can see.','It also helps to stop guessing about what you have. Once you know which kind of arthritis you’re dealing with, “just my age” turns into a plan. Fix six shows you how to find out.'),sub='Instead of telling yourself arthritis is just your age.'))
BH.append(item('Fix two',2,'Move a little, often',P('The answer to resting too long and doing too much is the same: a little, often. Stand up and move every half hour, even if it’s only to the kitchen and back. Walk for five or ten minutes a few times a day, and let that grow slowly toward about 150 minutes a week. If walking is hard on you, tai chi, water exercise or an exercise bike are easy on sore joints. In a Tufts study of 204 people with knee arthritis, tai chi helped as much as physical therapy.','On a good day, resist the urge to catch up on everything at once. Break the big jobs into short blocks with real rests in between. And if a joint is clearly sorer two hours after moving than it was before, do a little less next time, but don’t stop. Muscles get stronger with regular exercise at any age, from your 20s to your 90s. It isn’t too late for you, and it’s never too early.'),sub='Instead of resting for weeks, then overdoing it on a good day.'))
BH.append(item('Fix three',3,'Guard your sleep like medicine',P('A rested body is better at turning pain down, so a good night is one of the kindest things you can do for your joints. Start by going to bed and getting up at the same times every day, weekends included, and get a few minutes of daylight soon after you wake. Your body settles into a rhythm faster than you’d think.','Before bed, take a warm shower or put a warm pack on your stiffest joint so it loosens enough to let you rest, and tuck a pillow between or under your knees to take the strain off. Keep coffee and caffeinated tea to the morning. If pain wakes you, change position before anything else, and move your ankles and hands a little under the covers. If pain wakes you most nights, tell your doctor, because night pain can point to inflammation.'),sub='Instead of treating sleep as a luxury.'))
BH.append(item('Fix four',4,'Fill your plate from the garden',P('Plants carry fiber and the fats that calm inflammation, without the purines that drive gout. Aim to fill half your plate with vegetables and fruit, and build the rest around beans, lentils and whole grains. People who eat the most fiber have been found to have up to a 61% lower risk of painful knee arthritis.','Each morning, stir a spoonful of ground flaxseed or chia into your breakfast for plant omega-3s, and keep cherries or fresh pineapple close by. Cut back on red and processed meat, and swap one sugary drink a day for water. Don’t be surprised if the scale moves too. In the vegan diet trial, people lost about 14 pounds without counting calories, and every pound lost takes about four pounds of load off your knees with each step.'),sub='Instead of eating as if food doesn’t matter.'))
BH.append(item('Fix five',5,'Start with warmth and your kitchen',P('Before you reach for the bottle, reach for warmth. A hot shower first thing, a heat pack, or a warm castor oil pack in the evening loosens stiff joints and often takes the edge off. The castor oil pack is explained step by step in the relief kit at the end of this part. Capsaicin cream, made from cayenne pepper, comes next. Arthritis guidelines recommend it for sore knees, and it works on hands too.','Keep fresh ginger tea going through the day, and cook with ginger, garlic and turmeric. On a blood thinner, or told to avoid ibuprofen? Ask your pharmacist which pain relievers and creams are safe with your medicines. If you still need a pain pill, take it with food and tell your doctor how often you use it. The same goes for supplements: one at a time, and only after speaking with your doctor. And if you take prescribed medicine for rheumatoid arthritis or gout, keep taking it. Change it only after speaking with your doctor.'),sub='Instead of reaching for a pain pill first, every day.'))
BH.append(item('Fix six',6,'Get it checked, then choose your steps',P('Knowing which kind of arthritis you have tells you which steps will help, so a swollen joint deserves an appointment, not a wait. See your doctor if a joint stays swollen or warm for more than a few weeks, or if your morning stiffness lasts longer than 30 minutes.','Go in prepared. Jot down which joints hurt, when it started and how long your mornings take to loosen up, then ask plainly, “Which kind of arthritis could this be?” And don’t wait for an appointment at all if a single joint turns suddenly hot, red and very painful, especially with a fever. Get care the same day, because it can be an infection. And if anyone, even a doctor, tells you it’s just your age, it’s fair to ask, “What else could it be?” and “Could I see a specialist or a physical therapist?”'),sub='Instead of waiting for a swollen joint to settle.'))
BH.append(item('Fix seven',7,'Loosen the knot, and let someone in',P('When pain spikes, slow your breathing before anything else: ten slow breaths, letting each one out a little longer than the one in. It helps loosen the muscles that tighten around a sore joint. Give yourself a little time outside every day too, whether that’s a short walk, the garden or a seat on the porch, and make room for whatever settles you, be it prayer, music or a quiet cup of tea.','Then let someone in. Tell one person what a hard morning is really like. You may be surprised how much lighter it feels to say it out loud. And ask your local YMCA, community center or Area Agency on Aging about a free arthritis self-management workshop. Many now run online too, so you can join from home, where you’ll sit with people who know exactly what you mean.'),sub='Instead of carrying stress, and carrying it alone.'))
BH.append('<div class="brk"><div class="head"><p class="eye">Keep this page handy</p><h2>Your relief kit for a hard arthritis morning</h2></div>'
 '<p><b>A warm castor oil pack.</b> Warm a few tablespoons of castor oil in a pan, but don’t let it boil. Soak a piece of white cotton cloth in it, lay it on the sore joint, cover it with plastic wrap, and put a heating pad on low on top. Rest for 30 minutes to an hour. The warmth loosens stiff joints, and many people find the pack soothing. Test a little oil on your skin first.</p>'
 '<p><b>Warmth and cold.</b> A hot shower or bath first thing loosens stiff joints. On a hot, swollen joint, use a cold gel pack wrapped in a cloth for 15 minutes, then switch back to warmth once it calms.</p>'
 '<p><b>From the kitchen.</b> Fresh ginger tea, a warm turmeric drink with a pinch of black pepper, a bowl of cherries or fresh pineapple, and a meal of beans, garlic and greens.</p>'
 '<p><b>On the skin.</b> Capsaicin cream on sore knees and hands. Wash your hands afterward, and keep it off broken skin.</p></div>')
BH.append('<div class="brk"><div class="head"><p class="eye">Your next step</p><h2>You don’t have to work this out alone</h2></div>'
 '<p>That’s why <i>The Joint Reset</i> exists. The seven fixes will take you a long way, but you probably finished reading with new questions:</p>'
 '<ul class="ticks"><li>Which remedies are worth trying for my kind of arthritis?</li><li>What do I do on a morning when everything hurts?</li><li>What helps when pain keeps me up at night?</li><li>How much turmeric or ginger, and how often?</li><li>What do I actually cook this week?</li></ul>'
 + offer('Get The Joint Reset','https://hingewellco.com/book.html','That’s less than one month of most joint supplements, and you keep it for good.','hingewellco.com/book.html') + '<p><b>P.S.</b> You’ve already done the hardest part. You know which habits to drop. The book shows you what to put in their place, one morning at a time.</p>' + GETS +
 ''
 f'<p class="fine">{DISCLAIMER}</p></div>')

# ---------------------------------------------------------------- 7 Things Not to Buy
NB = []
NB.append('<div class="head"><p class="eye">Start here</p><h2>If your shelf keeps filling up and your joints don’t feel better, start here</h2></div>')
NB.append(P('Open the cabinet and count. A bottle for cartilage. A bracelet from the county fair. Drops that promised to melt the acid away. Five years of trying, and the stairs still aren’t any easier.','Arthritis products fill whole aisles at the pharmacy, and the ads promise a lot. Some of what’s sold helps. A lot of it doesn’t, and a little of it is dangerous.','This book comes in two halves. The first names seven things people with arthritis buy that research says don’t earn their money. Read them all before you turn to the second half, which covers what does help. Most of it costs little or nothing.'))
NB.append('<div class="box"><p class="eye">Your quick win</p><p>Before you turn the page, count the bottles you take for your joints. Keep the number in mind.</p></div>')
NB.append('<div class="part bad"><div class="head"><p class="eye">Part one</p><h2>Seven things that waste your money</h2></div>'+P('Read these slowly. Tick off each one you’ve bought, or are buying now.','None of them sounds silly in the store. That’s how they sell. Each one comes with a confident label, a few happy stories, and a price that seems small until you add up the months.')+'</div>')
WC = 'What it costs'
NB.append(item('Money waster one',1,'Glucosamine and chondroitin',P('It’s the best-selling joint supplement in America, and the bottle often promises to “support cartilage.” Plenty of people take it for years on hope alone.','The biggest US study, the NIH’s GAIT trial, followed 1,583 people with knee arthritis. Overall, glucosamine, chondroitin or both did no better than a sugar pill. A two-year Dutch study of hip arthritis found the same thing.'),WC,'Month after month of money, and a feeling that you’re “doing something” that keeps you from the steps that would really help.'))
NB.append(item('Money waster two',2,'Shark cartilage and other cartilage pills',P('The idea sounds logical: swallow cartilage to grow cartilage. Your body doesn’t work that way. Your stomach breaks it down like any other food.','There’s no good evidence that shark cartilage helps arthritis. It was tested in large cancer trials, where it did nothing, and it can upset the stomach.'),WC,'Expensive pills with nothing to show for them.'))
NB.append(item('Money waster three',3,'Copper and magnetic bracelets',P('They’re sold at checkout counters and county fairs, usually with a story from someone who swears by theirs.','In a University of York study, 70 people with rheumatoid arthritis wore copper bracelets and magnetic wrist straps for months. Pain, swelling and blood tests didn’t change any more than with dummy bracelets.'),WC,'Money and false comfort, while inflammation that needs real attention carries on.'))
NB.append(item('Money waster four',4,'Alkaline water and “alkalizing” products',P('Machines, drops and powders promise to “neutralize the acid” that supposedly eats your joints.','Your body keeps your blood’s acid balance in a narrow range by itself, through your lungs and kidneys. Water and powders don’t shift it in any way that matters for arthritis, and no study shows alkaline water helps it.'),WC,'Some water machines cost hundreds, even thousands, of dollars. Plain tap water does the same job.'))
NB.append(item('Money waster five',5,'Hair mineral tests',P('You mail in a lock of hair and get back a chart of “deficiencies,” usually with a list of supplements to fix them, often sold by the same company.','When researchers sent samples of the same hair to six labs, the results disagreed with each other, and so did the advice.'),WC,'You pay for the test, then for a stack of pills chosen from results nobody can rely on.'))
NB.append(item('Money waster six',6,'Imported “miracle” arthritis pills',P('They turn up online, at flea markets and in some small shops, promising fast, all-natural relief.','The FDA has found that many of these products secretly contain prescription drugs that aren’t on the label, like steroids and diclofenac. One brand, Artri King, was linked to serious side effects, including liver damage and dangerous withdrawal when people stopped taking it.'),WC,'Hidden steroids and pain drugs, with none of the checks that come with a prescription.'))
NB.append(item('Money waster seven',7,'Vitamin D pills without a blood test',P('They sound like a safe bet, so many people take vitamin D for their knees without a blood test or a reason.','In the large VITAL study, more than 1,300 adults with knee pain took vitamin D or a dummy pill for about five years. The vitamin D didn’t ease their knee pain. Very high doses can also build up in the body and raise calcium levels.','Fish oil is a different story. It eases joint pain a little in rheumatoid arthritis, so it isn’t on this list.'),WC,'If your blood level is fine, more vitamin D doesn’t help your joints. It just adds to the pile.'))
NB.append('<div class="sec bad"><h3>Now count the bottles</h3>'+P('Think of the number you counted at the start. If it was three or four, you’re in good company, and it isn’t foolish. The ads are good, the shelves are full, and nobody at the register tells you which products failed in the studies.','Americans have spent hundreds of millions of dollars a year on glucosamine and chondroitin alone, long among the country’s best-selling supplements, and the largest trials found no real benefit.','Now add up a year of your own: the bottles, the bracelets, the tests. Most people are surprised by the total, and their joints feel no different for it.')+'</div>')
NB.append('<div class="sec"><p class="eye">Here’s the good part</p><h3>What helps costs far less</h3><p>Much of what helps arthritis is already in your kitchen and your closet. That’s the second half of this book.</p></div>')
NB.append('<div class="brk"><div class="head"><p class="eye">Part two</p><h2>What works instead</h2></div><p>Here’s where your money and your time do the most good for arthritis. Most of these cost little or nothing. Start with one, keep it up for a couple of weeks, then add another.</p></div>')
def tag(t): return f'<p class="tag">{t}</p>'
NB.append(item('Worth it one',1,'Move a little every day',P('Walk for five or ten minutes a few times a day. Every arthritis guideline puts movement first.','Try tai chi or water exercise. In a Tufts study of 204 people with knee arthritis, tai chi helped as much as physical therapy. Many YMCAs, community centers and senior centers run arthritis classes for little or nothing.'),extra=tag('Try it today · costs nothing')))
NB.append(item('Worth it two',2,'Use warmth on stiff joints',P('Start stiff mornings with a hot shower or a microwavable heat pack. Try a warm castor oil pack in the evening (the how-to is near the back). The warmth loosens stiff joints, and many people find the pack soothing.','On a hot, swollen joint, use a cold pack wrapped in a cloth for 15 minutes instead.'),extra=tag('Try it today · costs a few dollars')))
NB.append(item('Worth it three',3,'Rub in capsaicin cream',P('Capsaicin cream is made from cayenne pepper. Arthritis guidelines recommend it for sore knees. It stings a little at first, and the sting fades with daily use.','Wash your hands afterward, and keep it away from your eyes and broken skin.'),extra=tag('Try it this week · costs less than a month of glucosamine')))
NB.append(item('Worth it four',4,'Cook with ginger and turmeric',P('Both have early research for arthritis pain, and both are cheap in the spice aisle. Grate fresh ginger into hot water for tea, or into soups and stir-fries. Add turmeric with a pinch of black pepper, which helps your body take it in.'),extra=tag('Try it today · costs pennies')))
NB.append(item('Worth it five',5,'Fill your plate from the garden',P('In a 2022 trial, 16 weeks on a low-fat vegan diet cut swollen joints in rheumatoid arthritis from about seven to about three. Make half your plate vegetables and fruit, plus beans, lentils and whole grains, and add cherries or fresh pineapple most days.','If you have gout, cut back on red and processed meat and sugary drinks, which push flares up.'),extra=tag('Try it today · one meatless meal')))
NB.append(item('Worth it six',6,'Buy the right shoes, and a cane if you need one',P('Arthritis guidelines strongly recommend a cane for knee and hip arthritis when walking hurts. Hold it in the hand opposite the sore side. Wear supportive shoes with a cushioned sole, and skip high heels. A jar opener and a long-handled reacher keep everyday jobs yours.'),extra=tag('Try it today · check your most-worn shoes')))
NB.append(item('Worth it seven',7,'Ask before you buy',P('Take every bottle to your pharmacist and ask which ones clash with your medicines, and which you can drop. Ask your doctor to check your vitamin D level before you buy more.','Still want to try a supplement? Try one at a time, for two months, and only after speaking with your doctor. If you notice nothing, stop buying it.'),extra=tag('Try it this week · bag your bottles for the pharmacy')))
NB.append('<div class="brk"><div class="head"><p class="eye">Keep this page handy</p><h2>A warm castor oil pack, step by step</h2></div><ol>'
 '<li>Warm a few tablespoons of castor oil in a pan, but don’t let it boil.</li><li>Soak a piece of white cotton cloth in it, and lay it on the sore joint.</li><li>Cover it with plastic wrap, and put a heating pad on low or a hot water bottle on top.</li><li>Rest for 30 minutes to an hour, then wipe the skin.</li></ol>'
 '<p>Keep the cloth in a sealed jar in the fridge and reuse it a few times. Test a little oil on your skin first.</p></div>')
NB.append('<div class="brk"><div class="head"><p class="eye">Print this page for the fridge</p><h2>Your shelf check</h2></div><p>Go through your shelf with this list. For anything in the first column, ask your doctor or pharmacist whether you still need it.</p>'
 '<div class="cols"><div><p class="lab">Ask before you buy again</p><ul><li>☐ Glucosamine or chondroitin</li><li>☐ Shark cartilage</li><li>☐ Copper or magnetic bracelet</li><li>☐ Alkaline water or drops</li><li>☐ Hair mineral test</li><li>☐ Imported “miracle” pills</li><li>☐ Vitamin D, without a blood test</li></ul></div>'
 '<div><p class="lab">Worth having</p><ul><li>☐ Walking shoes</li><li>☐ Heat pack</li><li>☐ Castor oil and a cotton cloth</li><li>☐ Capsaicin cream</li><li>☐ Fresh ginger and turmeric</li><li>☐ Beans, greens and fruit</li><li>☐ A cane, if walking hurts</li></ul></div></div>'
 '<div class="write"><p><b>This week.</b> The one thing I’ll stop buying: <span class="line"></span></p><p>The one thing I’ll start doing: <span class="line"></span></p></div></div>')
NB.append('<div class="brk"><div class="head"><p class="eye">Your next step</p><h2>You know what to stop buying. Here’s what to do instead, step by step.</h2></div>'
 '<p>Skipping the waste is half the job. The other half is knowing what to put in its place, and that’s where most people get stuck:</p>'
 '<ul class="ticks"><li>Which remedies are worth it for my kind of arthritis?</li><li>What do I do on a morning when everything hurts?</li><li>How much ginger or turmeric, and how often?</li><li>What do I cook this week?</li></ul>'
 + offer('Get The Joint Reset','https://hingewellco.com/book.html','That’s less than one month of most joint supplements, and you keep it for good.','hingewellco.com/book.html') + '<p><b>P.S.</b> A bottle of joint pills runs out in a month. This book is yours for good.</p>' + GETS +
 ''
 f'<p class="fine">{DISCLAIMER}</p></div>')

# ---------------------------------------------------------------- 7 Well-Meant Mistakes
PM = []
PM.append('<div class="head"><p class="eye">Start here</p><h2>If you love someone with arthritis, start here</h2></div>')
PM.append(P('You’ve watched your mom or dad get up from a chair a little slower. Maybe they’ve stopped mentioning it. Maybe they say “I’m fine” in a voice that ends the conversation.','So you do what loving people do. You send an article. You buy a supplement. You say, “You should rest.” You mean every word, and sometimes it lands as the opposite of what you meant.','This book comes in two halves. The first names seven things almost every caring son or daughter does, and what each one can cost. Read them all before you turn to the second half, where each one gets something better to say and do. There’s no blame here. Most of us have said every one.'))
PM.append('<div class="box"><p class="eye">Your quick win</p><p>Next time you talk, ask one question and don’t follow it with advice: “What’s the hardest part of your day?”</p></div>')
PM.append('<div class="part bad"><div class="head"><p class="eye">Part one</p><h2>Seven things we say and do, and how they land</h2></div>'+P('Read these slowly, and be honest with yourself about which ones you’ve said.','Each one starts with love. That’s why they’re so easy to keep doing, and so hard to notice.')+'</div>')
def pair(m,h): return f'<p class="pair"><b>What you mean:</b> {m}</p><p class="pair"><b>What they may hear:</b> {h}</p>'
PM.append(item('Mistake one',1,'“You should really rest that.”',pair('I don’t want you hurting.','You’re breakable.')+P('Rest feels like the loving answer, and on a bad flare day it can be. As a habit, it backfires. Joints that sit still get stiffer, and the muscles around them get weaker, so every step takes more out of the joint.'),WC,'A parent who rests “for their own good” gets stiffer and weaker, and every walk to the mailbox gets harder.'))
PM.append(item('Mistake two',2,'Doing it for them',pair('Let me carry that. Let me open that.','You can’t anymore.')+P('Taking over the jar, the groceries or the garden is a kindness on a hard day. Done every day, it quietly tells a person that the things they love aren’t theirs anymore.'),WC,'Hands and knees that are used less get weaker, and a parent who feels useless often stops trying.'))
PM.append(item('Mistake three',3,'Sending the miracle article',pair('I found something that might help.','You haven’t tried hard enough.')+P('Most parents with arthritis have already been handed a hundred ideas. One more link can feel like homework. And not everything online is safe: some products secretly contain prescription drugs, and some programs tell people to stop their prescribed medicine.'),WC,'Your parent tunes out, including the next time you have something that really would help.'))
PM.append(item('Mistake four',4,'Buying them the supplement',pair('This one is supposed to be the best.','Another bottle for the cupboard.')+P('Glucosamine and chondroitin are the best-selling joint supplements in the country, and the largest study found they did no better overall than a sugar pill. Pills can also clash with medicines like blood thinners.'),WC,'A bottle that sits unopened can make a parent feel they’ve let you down, and you’ve spent money on something that doesn’t help.'))
PM.append(item('Mistake five',5,'“It’s just your age.”',pair('It’s normal, so don’t worry.','There’s nothing to be done, so stop asking.')+P('Age raises the risk of arthritis, but it doesn’t decide the future. There are more than 100 kinds of arthritis, about 300,000 American children have it, and some kinds do their damage early unless a doctor catches them.'),WC,'Your parent stops mentioning the pain, and a swollen joint that needed a doctor goes unchecked.'))
PM.append(item('Mistake six',6,'Checking up on every call',pair('Did you do your exercises? Did you take your pills?','I’m being supervised.')+P('Each question is fair on its own. Asked on every call, they turn the phone into an inspection.'),WC,'A parent who dreads the questions starts to dread the call, and tells you less.'))
PM.append(item('Mistake seven',7,'Waiting for them to ask',pair('They’ll tell me when they need me.','Nothing, because they never ask.')+P('This is the hardest one. A parent who never asks for help isn’t a parent who doesn’t need it. Many would rather say “I’m fine” than watch your face change.'),WC,'By the time they ask, a lot of strength and confidence can already be gone.'))
PM.append('<div class="sec bad"><h3>So how many have you said?</h3>'+P('Most of us recognize more than one. Some of us have said all seven this month. Put them together and you can see how a parent ends up doing less, saying less and hurting more, while everyone around them is trying to help.','None of it comes from a bad place. It comes from love and from guessing, because nobody hands you a plan when your mom or dad is told they have arthritis.')+'</div>')
PM.append('<div class="sec"><p class="eye">Here’s the part that matters</p><h3>Every one can be turned around</h3><p>A few different words, and a few small things done together, go a long way. That’s the second half of this book.</p></div>')
PM.append('<div class="brk"><div class="head"><p class="eye">Part two</p><h2>What to say and do instead</h2></div><p>Your parent wants to stay in charge of their own life, arthritis and all. The kindest help leaves them in charge. Pick the mistake you make most, and try the new words this week.</p></div>')
def say(q): return f'<div class="say"><span class="k">Try saying</span><span class="q">“{q}”</span></div>'
PM.append(item('Instead of mistake one',1,'Instead of “rest,” invite them to move',P('Every arthritis guideline puts movement first. A walk is easier to keep up when someone’s walking with you. The hallway counts, and so does the end of the street and back.'),extra=say('Want to walk to the corner with me?')))
PM.append(item('Instead of mistake two',2,'Instead of taking over, do it together',P('Ask before you take over. Then share the job: you hold the bowl, they stir. A jar opener or a long-handled reacher keeps a job theirs.'),extra=say('Do you want a hand with that, or should I wait?')))
PM.append(item('Instead of mistake three',3,'Instead of sending an article, do one thing together',P('Cook a pot of lentil soup with garlic and greens. Bring fresh ginger over for tea. If they want to try something new, offer to go with them to ask the pharmacist.'),extra=say('I’m making soup Saturday. Want to cook it with me?')))
PM.append(item('Instead of mistake four',4,'Instead of a bottle, give comfort that works',P('A microwavable heat pack. A tube of capsaicin cream, made from cayenne pepper, for sore knees. Castor oil and a cotton cloth for a warm pack. Fresh ginger and turmeric for a warm drink. Or a book they can read at their own pace.'),extra=say('I got you a heat pack for the mornings. Try it once and tell me what you think.')))
PM.append(item('Instead of mistake five',5,'Instead of “it’s your age,” ask and listen',P('Ask one question and don’t follow it with advice. And encourage a doctor visit if a joint stays swollen for weeks, or morning stiffness lasts longer than 30 minutes. If one joint is suddenly hot, red and very painful, especially with a fever, they need care the same day.'),extra=say('What’s the hardest part of your day?')+'<p class="small" style="margin-top:6px">Then listen.</p>'))
PM.append(item('Instead of mistake six',6,'Instead of checking up, catch up',P('One question at a time, and never first. Ask about the garden, the neighbor or the game. Then, near the end of the call, one easy question about how they’re doing.'),extra=say('How have the mornings been?')))
PM.append(item('Instead of mistake seven',7,'Instead of waiting, make a specific offer',P('“Let me know if you need anything” is easy to say no to. A specific offer is easy to say yes to.'),extra=say('I’m coming Saturday. Want me to bring lunch so we can eat together?')))
PM.append('<div class="brk"><div class="head"><p class="eye">Do these together</p><h2>Five things that help arthritis, better shared</h2></div>'
 '<p><b>Walk together.</b> A short walk at their pace. Movement is the most proven help for arthritis.</p>'
 '<p><b>Cook a plant-rich meal.</b> Beans or lentils, garlic, onions and greens, with cherries or fresh pineapple for dessert.</p>'
 '<p><b>Make a warm pack.</b> A heat pack before they move, or a warm castor oil pack in the evening.</p>'
 '<p><b>Try a class.</b> Tai chi or water exercise at the YMCA, a community center or the senior center. Go with them the first time.</p>'
 '<p><b>Brew something warm.</b> Fresh ginger tea, or a warm turmeric drink with a pinch of black pepper.</p>'
 '<div class="write"><p><b>This week.</b> The one thing I’ll stop saying, and what I’ll say instead:</p><p><span class="line" style="width:100%"></span></p></div></div>')
PM.append('<div class="brk"><div class="head"><p class="eye">Your next step</p><h2>You can’t be there every morning. This book can.</h2></div>'
 '<p>You now know what to say. But your parent still faces stiff mornings on their own, with questions you can’t always answer:</p>'
 '<ul class="ticks"><li>What do I do on a morning when everything hurts?</li><li>Which remedies are worth trying, and which are a waste?</li><li>What should I eat for this kind of arthritis?</li></ul>'
 + offer('Give The Joint Reset','https://hingewellco.com/gift.html','A gift they keep for good. Less than a bunch of flowers that’s gone in a week.','hingewellco.com/gift.html') + '<p><b>P.S.</b> Give it as a gift, or read it first yourself. Either way, you’ll both know what to do on the hard mornings.</p>' + GETS +
 ''
 f'<p class="fine">{DISCLAIMER}</p></div>')

BOOKS = [
 ('7-bad-habits-that-keep-you-stuck', '7 Bad Habits for Arthritis', ['7 Bad Habits','for Arthritis','that keep you stuck'], 'And how to fix each one', BH),
 ('7-things-not-to-buy-for-arthritis', '7 Things Not to Buy for Arthritis', ['7 Things','Not to Buy','for Arthritis'], 'And what works instead', NB),
 ('7-well-meant-mistakes-parent-with-arthritis', '7 Well-Meant Mistakes', ['7 Well-Meant','Mistakes with','a Parent Who','Has Arthritis'], 'And what to say instead', PM),
]

def build(only=None, outdir=None):
    outdir = outdir or os.path.join(ROOT, 'guide-files')
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        for fname, short, tl, sub, parts in BOOKS:
            if only and fname not in only: continue
            title = ' '.join(tl)
            pg.set_content(cover(tl, sub), wait_until='load'); pg.wait_for_timeout(200)
            cv = pg.pdf(width='8.5in', height='11in', print_background=True, prefer_css_page_size=True)
            body = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{"".join(parts)}</body></html>'
            pg.set_content(body, wait_until='load'); pg.wait_for_timeout(200)
            bd = pg.pdf(format='Letter', print_background=True, display_header_footer=True,
                        header_template='<div></div>', footer_template=footer(short),
                        margin={'top':'0.8in','bottom':'0.95in','left':'0.85in','right':'0.85in'})
            w = PdfWriter()
            for src in (cv, bd):
                for p in PdfReader(io.BytesIO(src)).pages: w.add_page(p)
            w.add_metadata({'/Title': title, '/Author': 'Hingewell', '/Subject': 'A free book from Hingewell'})
            out = os.path.join(outdir, fname + '.pdf')
            with open(out, 'wb') as f: w.write(f)
            print(out, len(w.pages), 'pages')
        b.close()

if __name__ == '__main__':
    import sys
    build(sys.argv[1:] or None, os.environ.get('OUTDIR'))
