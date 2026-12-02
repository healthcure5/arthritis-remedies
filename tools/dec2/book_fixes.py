#!/usr/bin/env python3
"""Dec 2 book fixes for read/the-joint-reset.html (see claude/joint-reset-book-check-dec2.md)."""
import re, sys, pathlib

P = pathlib.Path(__file__).resolve().parents[2] / "read" / "the-joint-reset.html"
h = P.read_text()
fails = []


def rep(old, new, n=1):
    global h
    c = h.count(old)
    if c != n:
        fails.append((c, n, old[:90]))
        return
    h = h.replace(old, new)


def section(i):
    m = re.search(r'<section id="%s">.*?</section>\s*' % re.escape(i), h, re.S)
    assert m, i
    return m.group(0)


def toc(i):
    m = re.search(r'<a class="tl" href="#%s">.*?</a>' % re.escape(i), h, re.S)
    assert m, i
    return m.group(0)


# ---------- structure ----------
# Movement opens Part two
mv = section("movement-your-strongest-medicine")
h = h.replace(mv, "")
fig2 = re.search(r'<figure class="ph"><img src="/images/part-2\.jpg"[^>]*></figure>', h).group(0)
h = h.replace(fig2, "")
mv = mv.replace('<section id="movement-your-strongest-medicine">', '<section id="movement-your-strongest-medicine">' + fig2)
h = h.replace('<section id="food-and-drink">', mv + '<section id="food-and-drink">')
t = toc("movement-your-strongest-medicine")
h = h.replace(t, "")
h = h.replace(toc("food-and-drink"), t + toc("food-and-drink"))

# First four weeks before the full day
fw = section("your-first-four-weeks")
h = h.replace(fw, "")
fig3 = re.search(r'<figure class="ph"><img src="/images/part-3\.jpg"[^>]*></figure>', h).group(0)
h = h.replace(fig3, "")
fw = fw.replace('<section id="your-first-four-weeks">', '<section id="your-first-four-weeks">' + fig3)
h = h.replace('<section id="a-safe-daily-routine">', fw + '<section id="a-safe-daily-routine">')
t = toc("your-first-four-weeks")
h = h.replace(t, "")
h = h.replace(toc("a-safe-daily-routine"), t + toc("a-safe-daily-routine"))

# "Programs with proof behind them" removed
h = h.replace(section("programs-with-proof-behind-them"), "")
h = h.replace(toc("programs-with-proof-behind-them"), "")

# ---------- labels: one set ----------
E = '<p class="eye">%s</p>'
labels = {
    "You can keep them": "Relax about this",
    "Keep the food, drop the worry": "Relax about this",
    "The water is what matters": "May help",
    "Less is better": "Swap it out",
    "Swap them for plants": "Swap it out",
    "May help in rheumatoid arthritis": "May help",
    "Relax about these": "Relax about this",
    "Only if you're low": "Only with your doctor",
    "Only if a blood test shows you're low": "Only with your doctor",
    "Not shown to help": "Skip it",
    "May help a little, on the skin": "May help",
    "Only with a trained professional": "Only with your doctor",
    "Not reliable": "Skip it",
    "Not shown to help joints": "Skip it",
    "Avoid if you have lupus or another immune condition": "Skip it",
    "Please avoid": "Skip it",
    "Relax about this one": "Relax about this",
}
for a, b in labels.items():
    c = h.count(E % a)
    if not c:
        fails.append((0, ">=1", "label " + a))
    h = h.replace(E % a, E % b)

# ---------- wording ----------
R = [
# front
('<p class="screen-only note">In the printed book, each line also shows its page number.</p>', ''),
('I put what we learned in one place', 'I put what my grandmother and I learned in one place'),
('real hope.</p><p class="eye">Andre</p>', 'real hope.</p>'),
("<b>Picture this.</b> Before you turn the page, choose one thing you'd love to do with more ease three months from now.",
 "<b>One thing before you turn the page.</b> Choose something you'd love to do with more ease three months from now."),
('rest a heat pack or wheat bag on the joint', 'rest a heat pack on the joint'),
# joints
("Barbara O'Neill, whose talks shaped much of this book, puts it simply: movement brings blood",
 "Movement also brings blood to the muscles, tendons and lining around the joint. Barbara O'Neill, whose talks shaped much of this book, puts it simply: movement brings blood"),
# know your arthritis
('Popular talks often lump them together under one cause, like "acidity" or "toxins." They\'re really different conditions, and',
 'It\'s tempting to put them all down to one cause, like "acidity" or "toxins." They\'re different conditions, and'),
("<p>Two more things are worth knowing about rheumatoid arthritis. Women who breastfed, especially for a year or more in total, turn out to be less likely to develop it. And people with rheumatoid arthritis often run low",
 "<p>One more thing is worth knowing about rheumatoid arthritis. People who have it often run low"),
("<p><b>Does where you live matter?</b> No. The countries where", "<p>Where you live doesn't decide this. The countries where"),
# reversed
("doesn't change much. Here's what's possible for each.", "doesn't change much."),
("<p>The nutrition reference book I drew on for parts of this edition goes further. It says some forms of arthritis can be reversed, even cured, with the right food and habits, easing inflammation and pain, stopping the breakdown and renewing the joint. The first part, easing pain and inflammation through food, weight and movement, has good research behind it. Renewing worn cartilage hasn't been proven yet, so hold that part as a hope.</p>",
 "<p>Some nutrition teachers go further. They say arthritis can be reversed, even cured, with the right food and habits: the inflammation and pain ease, the breakdown stops and the joint renews itself. Easing pain and inflammation through food, weight and movement has good research behind it. Renewing worn cartilage is the part still waiting to be shown, so hold it as a hope.</p>"),
# Barbara
('This edition draws directly on two of her talks', 'This book draws directly on two of her talks'),
("<p>Barbara was in her early twenties when she watched her mother begin to slip away.",
 "<p>This happened more than fifty years ago, before the medicines we have now. Barbara was in her early twenties when she watched her mother begin to slip away."),
("That's why this book exists. Nobody should be left with empty hands.",
 "I knew that feeling from watching my grandmother, and it's why I wrote this book. Nobody should be left with empty hands."),
("<p>Listen closely and much of what she says is plain good sense. Drink water.", "<p>So much of what she teaches is plain good sense. Drink water."),
("<p>She's a teacher, not a medical doctor, and she tells her audiences to watch how their own bodies respond. This book takes her at her word. Her ideas are sorted for you, so you know which ones to start with and which are yours to try if you like. A few, mostly about medicines, are best talked over with your doctor first, and the next chapter points those out.</p>",
 "<p>She tells her audiences to watch how their own bodies respond, and this book takes her at her word. Her ideas are sorted for you, so you know which ones to start with and which are yours to try if you like. Anything that touches your medicines goes to your doctor first, and the next chapter names the three things to bring.</p>"),
# myths
("<p>The biggest trials found it did very little, and rheumatology guidelines advise against it.</p>",
 "<p>The biggest trials found it did very little for pain, and it doesn't rebuild cartilage. It's safe for most people, so if you already take it and feel it helps, carry on. There's no need to start.</p>"),
("<p>Some nutrition books say this, including the reference book I drew from. In fact your body holds", "<p>You'll read this in some nutrition books. Your body holds"),
("you'd be seriously ill in hospital, not sore at home", "you'd be seriously ill in the hospital, not sore at home"),
# glance
("<p>Here's the whole picture on one page, so you can see", "<p>The whole picture fits on one page, so you can see"),
("<b>Castor oil packs.</b> Not proven, but the warmth and the rest can feel lovely.", "<b>Castor oil packs.</b> Not tested yet, but the warmth and the rest feel good."),
("A pleasant drink with no proven effect on joints. Whole vegetables do more.", "A pleasant drink. Whole vegetables do more."),
("<b>Glucosamine.</b> Safe for most people, but the biggest trials found little or no benefit.",
 "<b>Glucosamine.</b> The biggest trials found little benefit. It's safe for most people, so carry on if you feel it helps, and there's no need to start."),
("Nothing shows these worsen arthritis, so keep them.", "These are fine for your joints, so keep them."),
("<p>You now know more about arthritis remedies than most people ever do. Take a breath, and tick these off:</p>", "<p>That's the groundwork done. Take a breath, and tick these off:</p>"),
("I know which three ideas to talk over with my doctor first", "I know which three things to take to my doctor first"),
("<p>Next comes relief you can feel, starting in your own kitchen.</p>", "<p>Next comes relief you can feel, starting with the one thing that helps most.</p>"),
# food
("The change came slowly, and it was real.", "The change came slowly, and it lasted."),
("<p>Still, people differ, and your own body has the final say. If you suspect a food, leave it out for two weeks, bring it back, and see what happens. Peeling and deseeding tomatoes and peppers does no harm if you want to try it.</p>",
 "<p>Still, people differ, and your own body has the final say. Peeling and deseeding tomatoes and peppers does no harm if you want to try it.</p>\n<p><b>The two-week test.</b> If you suspect any food, leave it out completely for two weeks. Then bring it back in a normal helping and watch your joints for the next two days. If nothing changes, keep the food. If a flare follows, you've found one of your triggers. Test one food at a time, so you know which one did it.</p>"),
("It hasn't been shown to ease joints, clear uric acid or change your body's acidity, though, and juice has more sugar and less fiber than whole vegetables. One small glass is plenty.",
 "It hasn't been tested for joints yet, and juice has more sugar and less fiber than whole vegetables, so one small glass is plenty."),
("Nothing good shows that a normal amount of tea or coffee causes arthritis or makes it worse, and both count", "A normal amount of tea or coffee doesn't cause arthritis or make it worse, and both count"),
("Nothing shows wheat makes arthritis worse unless you have celiac disease", "Wheat is fine for your joints unless you have celiac disease"),
("but acid isn't the real reason to cut back.", "but acid isn't the reason to cut back."),
("The nutrition reference book I drew on advises cutting dairy for arthritis, and some people find dairy is one of their own trigger foods. The two-week test in the next chapter shows you how to check.",
 'Cutting dairy is common advice for arthritis, and some people find it\'s one of their own trigger foods. The two-week test under "Nightshades," earlier in this chapter, shows you how to check.'),
("The reference book suggests about 20 a day, and frozen ones are fine.", "About 20 a day is a common suggestion, and frozen ones are fine."),
("It isn't proven, but it's a pleasant thing to try. Vitamin C tablets aren't recommended.", "It's one study, and a pleasant thing to try. Vitamin C pills aren't recommended for gout."),
# triggers
("with the two-week method from the food chapter.", 'with the two-week test in "Food and drink."'),
("<p>Some nutrition books, including the reference book I drew on, go much further. They advise", "<p>Some nutrition books go much further. They advise"),
("The book says they contain solanine, which some people with arthritis are sensitive to and which may cause muscle pain.", "They contain solanine, which some people with arthritis seem to be sensitive to."),
("<p>No trial has shown that everyone with arthritis needs to cut all of these, and some people who try it notice no change. Others feel a real difference. If you want",
 "<p>Not everyone needs to cut all of these. Some people who try it notice no change, and others feel a clear difference. If you want"),
# poultices
("with a heat pack, a warm shower or a wheat bag.", "with a heat pack or a warm shower."),
("about 40°C (104°F)", "about 104°F (40°C)"),
("Research on switching baths is thin, so take that as their experience rather than a promise.", "That's their experience, not a promise."),
("about 20 cm (8 inches) square", "about 8 inches (20 cm) square"),
("<p>This one works overnight.", "<p>This one is worn overnight."),
("on top for 30 minutes to two hours.", "on top for up to 20 minutes."),
("<p>Castor oil packs haven't been tested in arthritis trials, and one person's experience can't tell us whether the oil, the warmth or simply time did the work. It's mild on unbroken skin, though, and many people find the warmth and stillness a real comfort. You may also hear that it breaks up scar tissue, bone spurs and calcified joints. Nothing backs that up, so use it for comfort.",
 "<p>Castor oil packs haven't been tested in arthritis trials yet, so nobody can say how much of the relief is the oil and how much is the warmth and the rest. It's mild on unbroken skin, and many people find the warmth and stillness a comfort. You may also hear that it breaks up scar tissue, bone spurs and calcified joints. That hasn't been shown, so use it for comfort."),
("Nothing good shows that magnesium soaks in through the skin, so the relief comes from the warm water. Add the salts if you enjoy them.", "The relief comes from the warm water, so add the salts if you enjoy them."),
("and this one has some real support.", "and this one has a trial behind it."),
("far more than a dummy cream", "far more than a look-alike cream"),
("Don't leave a ginger or cayenne poultice on overnight", "Don't leave a ginger poultice on overnight"),
("<li>Never use heat or cold for more than 20 minutes at a time.</li>", "<li>Keep a heat pack, heating pad or cold pack to 20 minutes at a time.</li>"),
# herbs
("Here's what each one offers, what the studies found, and what to watch out for.", "For each one, you'll see what it offers and what to watch out for."),
("positive, though it wants better studies. A 2025 review that pooled 17 trials landed in the same place: turmeric does seem to ease knee osteoarthritis pain, but the proof is still weak. Cooking with turmeric, or stirring it into warm oat or almond milk, is a lovely habit. Just know it gives you far less curcumin than the extracts",
 "positive, and a 2025 review that pooled 17 trials landed in the same place: turmeric does seem to ease knee osteoarthritis pain. Bigger studies are still to come. Cooking with turmeric, or stirring it into warm oat or almond milk, is a good habit. Just know it gives you far less curcumin, the active part of turmeric, than the extracts"),
("found a small but real drop in pain and disability", "found a small drop in pain and disability"),
("boswellic acids, especially one called AKBA, eased", "boswellic acids eased"),
("worked better than a dummy pill", "worked better than a sugar pill"),
("take blood thinners or anti-inflammatory tablets", "take blood thinners or anti-inflammatory pills"),
("As a tea or tablet, the evidence is thin.", "As a tea or pill, it hasn't been tested much yet."),
("<p>The reference book pairs feverfew with ginger for pain and soreness. Feverfew is better known for migraine, and in a rheumatoid arthritis trial it did no better than a dummy pill.",
 "<p>Feverfew is often paired with ginger for pain and soreness. It's better known for migraine, and in a rheumatoid arthritis trial it did no better than a sugar pill."),
("Ginger, above, has the better evidence.", "Ginger, above, is the better choice."),
("<p>The reference book suggests it for arthritis caused by infection, because compounds in the leaf kill germs in the lab. There are no good arthritis trials. A joint",
 "<p>Olive leaf is sometimes suggested for arthritis caused by infection, because compounds in the leaf kill germs in the lab. It hasn't been tested in people with arthritis yet. A joint"),
("and the reference book says it may help arthritis. Nothing good shows that it does. Alfalfa seeds", "and it's an old suggestion for arthritis. The trouble is that alfalfa seeds"),
("sold as tablets or tea. There are no good trials.", "sold as pills or tea. People use it for comfort, and it hasn't been tested yet."),
("There are no good arthritis trials. It's very high", "It hasn't been tested for arthritis yet. It's very high"),
("<h3>Others the reference book names</h3>", "<h3>Others you may come across</h3>"),
("<p>The same reference book also lists brigham tea,", "<p>You may also see brigham tea,"),
("Each has very little research behind it for arthritis.", "None has been studied much for arthritis yet."),
# supplements
("on a dummy capsule managed the same. These oils haven't been shown to help osteoarthritis.", "on a look-alike capsule managed the same. For osteoarthritis, these oils haven't shown the same benefit."),
("There was no dummy group, though, so call it a promising sign rather than proof.", "There was no comparison group, so take it as a promising sign."),
("The evidence is thin, so give it two months", "Give it two months"),
("did no better than a dummy pill, either", "did no better than a sugar pill, either"),
("found no real benefit for hips or knees, and osteoarthritis guidelines don't recommend glucosamine. If you want to try it, give it two months. If nothing has changed by then, it won't. They're safe for most people, so if you feel they help, carry on. If you've been buying them for years and never felt a difference, you're just as free to stop.",
 "found little benefit for hips or knees, and osteoarthritis guidelines don't recommend glucosamine. Both are safe for most people, so if you already take them and feel they help, carry on. If you've been buying them for years and never felt a difference, you're just as free to stop. And if you've never taken them, there's no need to start."),
("Taking extra hasn't been shown to ease arthritis pain.", "If your level is already fine, extra won't do more for your joints."),
("<p>The nutrition reference book I drew on advises against iron supplements, and against multivitamins with iron in them, because iron is suspected of adding to pain, swelling and joint damage. It suggests getting iron from food instead: blackstrap",
 "<p>Get your iron from food where you can: blackstrap"),
("lentils, lima beans and peas. Check one thing first, though.", "lentils, lima beans and peas. Extra iron from pills, including multivitamins with iron in them, is suspected of adding to pain and swelling in the joints. Check one thing first, though."),
("<p>It's sold to ease pain and repair joints. The reference book suggests starting at 1 gram for every 15 pounds of body weight a day, split into three doses. That's a lot of capsules, and there are no good trials showing it helps arthritis.",
 "<p>It's sold to ease pain and repair joints, at doses as high as 1 gram for every 15 pounds of body weight a day. That's a lot of capsules, and it hasn't been shown to help arthritis."),
("<h3>Supplement amounts from a nutrition reference</h3>", "<h3>Supplement amounts</h3>"),
("<p>These are the amounts the nutrition reference book suggests. The safety notes are mine, from the US National Institutes of Health.", "<p>These are commonly suggested amounts, with safety notes from the US National Institutes of Health."),
("<td>Chondroitin</td><td>500 to 1,000 mg a day</td><td>Generally safe.", "<td>Chondroitin</td><td>500 to 1,000 mg a day</td><td>Little benefit in the biggest trials. Generally safe."),
("<td>Often made from shellfish. Check the label if you're allergic.</td>", "<td>Little benefit in the biggest trials. Often made from shellfish, so check the label if you're allergic.</td>"),
("2,000 mg is the adult upper limit. More can upset the stomach.", "2,000 mg is the adult upper limit. More can upset the stomach. Not recommended for gout."),
("If you take methotrexate, your doctor sets this dose.", "If you take the rheumatoid arthritis medicine methotrexate, your doctor sets this dose."),
("high blood pressure or PKU.", "high blood pressure or the inherited condition PKU."),
("give it eight to twelve weeks", "give it two to three months"),
# movement
("Here's the good news: sensible movement doesn't speed up arthritis.", "The good news is that sensible movement doesn't speed up arthritis."),
("Tai chi is strongly recommended for knee and hip osteoarthritis, and yoga is suggested for knees.",
 "Tai chi is strongly recommended for knee and hip osteoarthritis, and yoga is suggested for knees. In a Tufts University trial of 204 people with knee osteoarthritis, tai chi twice a week worked as well as physical therapy. Many community centers and YMCAs run classes, and there are seated versions too."),
# lighter load
("In one careful eighteen-month trial, people with knee osteoarthritis who paired lighter eating with exercise cut their pain by about half, far more than food or exercise managed on their own.",
 'In the eighteen-month trial you read about in "Can arthritis be reversed?", the people who paired lighter eating with exercise did far better than those who tried food or exercise on their own.'),
("had moved into a care home.", "had moved into a retirement home."),
("A year later they left the care home, bought a camper van and set off", "A year later they moved out, bought a camper and set off"),
("A walking stick, held in the hand opposite your sore leg, takes real load off", "A cane, held in the hand opposite your sore leg, takes load off"),
("<p>You have all the pieces now. Next, you'll see them come together into one simple day you can start tomorrow morning.</p>", "<p>You have all the pieces now. Next, you'll put them together one small week at a time.</p>"),
# part three
("so by the end of the month the routine feels like yours.", "so by the end of the month you have a routine that feels like yours."),
("Do the movement guide twice this week", 'Do the ten moves in "A movement guide for sore joints" twice this week'),
("<p><b>Picture this.</b> It's four weeks from today. You've just come in", "<p><b>Four weeks from today.</b> You've just come in"),
("<p>Here's a day built from everything in this book that helps. It sits alongside whatever your doctor has prescribed, so make it your own.</p>",
 "<p>This is the full day your first four weeks lead to, built from everything in this book that helps. You don't need all of it at once. It sits alongside whatever your doctor has prescribed, so make it your own.</p>"),
("Here's a simple shopping list and eight recipes that ask very little of sore hands.", "Below is a simple shopping list, with eight recipes that ask very little of sore hands."),
("</ul><h3>Eight easy recipes</h3>", "</ul><p>If your trigger test showed that one of these foods bothers you, leave that one out.</p><h3>Eight easy recipes</h3>"),
("<b>One-tray chickpeas.</b>", "<b>Sheet-pan chickpeas.</b>"),
("on a baking tray with", "on a baking sheet with"),
("Bake at 200°C (400°F)", "Bake at 400°F (200°C)"),
("Tablets, steroid injections and", "Pills, steroid injections and"),
("<b>Anti-inflammatory tablets</b> like ibuprofen and naproxen help many people. Taken every day, though, they can cause stomach ulcers or bleeding, raise blood pressure and strain the kidneys. Take them with food,",
 "<b>Anti-inflammatory pills</b> like ibuprofen and naproxen help many people. Leaning on them every day has a cost, though. They quiet the pain without slowing the arthritis, so the signs that a joint needs attention can stay hidden while it gets worse. Daily use can also be hard on the stomach, raise blood pressure and strain the kidneys. Take them with food,"),
("<p>You have a routine, a month mapped out, moves you can do beside a chair and meals that go easy on your hands. Most people never get this far.</p>",
 "<p>You have a month mapped out, a full day to grow into, moves you can do beside a chair and meals that go easy on your hands.</p>"),
("A plan is only as good as its worst day.", "A plan is only as good as it is on your worst day."),
# part four
("Would a splint, brace or walking stick help me?", "Would a splint, brace or cane help me?"),
("<p>The most studied idea in arthritis self-care isn't a food or a stretch. It's believing you can manage", "<p>The most studied idea in arthritis self-care is believing you can manage"),
("Stillness is what joints should worry about.", "Stillness is what stiffens them."),
("No two paths look the same, and most of them leaned on their doctor along the way. What they have in common is that the day they were having stopped being the day they kept having.",
 "No two paths look the same. What they have in common is that the hard days stopped being every day."),
("he hadn't needed a pain tablet in six months", "he hadn't needed a pain pill in six months"),
("You reached the last chapter, and that says something about you. Reading", "You reached the last chapter. Reading"),
("That's real progress, and it belongs to you.", "That's progress, and it belongs to you."),
("<b>Remember your picture?</b> On the very first page, I asked you to choose one thing you'd love to do with more ease. Kneeling in the garden. Walking to the corner store. Getting down on the floor with a grandchild, and getting back up. Bring it back to mind now.",
 '<b>Remember your picture?</b> In "Before you begin," I asked you to choose one thing you\'d love to do with more ease. Bring it back to mind now.'),
# program chapter
("That's not a failing. It's what happens when nobody checks in.", "That happens to most of us when nobody checks in."),
("<h3>Remember your picture?</h3>", "<h3>Toward the thing you pictured</h3>"),
("<p>On the first page I asked you to name one thing you'd love to do with more ease. Kneeling in the garden. Walking to the corner store. Getting down on the floor with a grandchild, and getting back up. The Program is built to carry you toward that on the ordinary days, the ones where reading about it is easy and starting isn't. Picture a daily routine that fits your real life, more sure footing",
 '<p>Whatever you chose in "Before you begin," the Program is built to carry you toward it on the ordinary days, the ones where reading about it is easy and starting isn\'t. Picture a daily routine that fits your life, surer footing'),
("That's the whole trick. Not more to do, but never having to decide what to do or wonder whether you're doing it right.", "That's the whole trick. You never have to decide what to do or wonder whether you're doing it right."),
("<p>Imagine where you could be if you started.</p><p>Andre</p>", "<p>Imagine where you could be if you started.</p>"),
# extra reading
("Here's what each one teaches, and what's worth taking from it.", "For each, you'll find what they teach and what's worth taking from it."),
("If you have rheumatoid arthritis, your medicine is what prevents lasting joint damage, so talk to your doctor before starting a program like this and keep taking what you've been prescribed.",
 "Talk to your doctor before starting a program like this, and keep taking what you've been prescribed."),
("It hasn't been tested as a program in large trials. The habits it asks for, though, like", "It hasn't been tested as a whole program yet. The habits it asks for, like"),
("No trials show it helps joints. If you enjoy it,", "It hasn't been tested for joints. If you enjoy it,"),
("said the real value of the book was its case histories", "said the value of the book was in its case histories"),
("You can hear the same idea a century later when Barbara O'Neill talks about breaking up calcification. No study has shown that food, poultices or oils dissolve bone spurs. Gout crystals can dissolve, but it's medicine that lowers uric acid that does it.",
 "The idea is still around a century later. Bone spurs haven't been shown to dissolve with food, poultices or oils. Gout crystals can dissolve, and medicine that lowers uric acid is what does it."),
# sources
("summarized throughout this edition.", "summarized throughout this book."),
("Mel and Christine (", "Mel ("),
("safety notes for herbs in this edition.", "safety notes for herbs in this book."),
]
for old, new in R:
    rep(old, new)
rep("wholegrain", "whole-grain", 3)  # wheat line handled below

# paragraphs and list items removed whole
def cut(pat):
    global h
    h2, n = re.subn(pat, "", h, flags=re.S)
    if n != 1:
        fails.append((n, 1, pat[:80]))
    h = h2

cut(r'<p><b>Want a flare plan in your own words\?</b>.*?</p>\s*')
cut(r'<p><b>Rather not keep it on paper\?</b>.*?</p>\s*')
cut(r'<li>Karlson EW,.*?</li>\s*')
cut(r'<li>GLA:D \(Good Life with Arthritis\).*?</li>\s*')

# her mother's story: the reassurance moves up beside the hard details
m = re.search(r"<p>One thing has changed since then, and it changes the ending for you\. Barbara's mother was treated more than fifty years ago, before the medicines we have now\. (Today's rheumatoid arthritis) drugs (.*?</p>)\s*", h, re.S)
if not m:
    fails.append((0, 1, "one thing has changed"))
else:
    h = h.replace(m.group(0), "")
    newp = "<p>The ending would be different now. " + m.group(1) + " medicines " + m.group(2) + "\n"
    rep("<p>What stays with me isn't the illness.", newp + "<p>What stays with me isn't the illness.")

# three things for the doctor, stated directly
m = re.search(r'<h3>Three ideas from the talks to take to your doctor first</h3>\s*<ul>.*?</ul>', h, re.S)
if not m:
    fails.append((0, 1, "three ideas"))
else:
    h = h.replace(m.group(0), """<h3>Three things to take to your doctor first</h3>
<ul><li><b>Your medicines.</b> As your habits change, you may feel ready for less medicine. Change a dose only after speaking with your doctor, who can lower it safely as you improve. In rheumatoid arthritis, today's medicines protect your joints from permanent damage, so they stay in place while the habits do their part.</li>
<li><b>Your diagnosis.</b> Rheumatoid arthritis and its cousins show up in blood tests and scans, so ask which kind you have. They can go quiet for long stretches, which doctors call remission, and that's most often reached with treatment.</li>
<li><b>Any new lump or bony bump.</b> A castor oil pack is for comfort. A lump that's new needs a doctor's eyes first.</li>
</ul>""")

if fails:
    for f in fails:
        print("FAIL found=%s want=%s :: %s" % f)
    sys.exit(1)
if "--write" in sys.argv:
    P.write_text(h)
    print("written", len(h))
else:
    print("dry run ok", len(h))
