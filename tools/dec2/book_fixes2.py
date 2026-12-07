#!/usr/bin/env python3
"""Dec 2, second pass: Barbara O'Neill named once (nine habits); story moved to Extra reading with a made-up name; Club line."""
import re, sys, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "read" / "the-joint-reset.html"
h = P.read_text(); fails = []
def rep(old, new, n=1):
    global h
    if h.count(old) != n: fails.append((h.count(old), n, old[:90])); return
    h = h.replace(old, new)
def cut(pat):
    global h
    h2, n = re.subn(pat, "", h, flags=re.S)
    if n != 1: fails.append((n, 1, pat[:80]))
    h = h2

# the story, pulled out of the old chapter
old = re.search(r'<section id="where-these-remedies-come-from">.*?</section>', h, re.S).group(0)
story = re.search(r"<p>This happened more than fifty years ago.*?eased its grip\.</p>", old, re.S).group(0)
reass = re.search(r"<p>The ending would be different today\..*?</p>", old, re.S).group(0)
assert "Barbara was in her early twenties" in story and "Barbara's father" in story
story = story.replace("<p>This happened more than fifty years ago, before the medicines we have now. Barbara was", "<p>Ruth was").replace("Barbara's father", "Ruth's father")
new = ('<section id="a-story-that-stays-with-me"><p class="eye">Extra reading</p><h2>A story that stays with me</h2>'
 "<p>This is a story I heard some time ago, and it has never left me. It happened more than fifty years ago, before the medicines we have now.</p>"
 + story + reass +
 "<p>What stays with me isn't the illness. It's the daughter standing beside that bed. If you've ever watched someone you love hurt and felt there was nothing in your hands to give them, you know exactly how she felt. I knew that feeling from watching my grandmother, and it's why I wrote this book. Nobody should be left with empty hands.</p></section>")
h = h.replace(old, "")
rep('<section id="other-voices-worth-hearing">', new + '<section id="other-voices-worth-hearing">')
t = re.search(r'<a class="tl" href="#where-these-remedies-come-from">.*?</a>', h, re.S).group(0)
h = h.replace(t, "")
t2 = t.replace("where-these-remedies-come-from", "a-story-that-stays-with-me").replace("Where these remedies come from", "A story that stays with me")
rep('<a class="tl" href="#other-voices-worth-hearing">', t2 + '<a class="tl" href="#other-voices-worth-hearing">')

R = [
("Barbara O'Neill, whose talks shaped much of this book, puts it simply: movement brings blood", "Put simply, movement brings blood"),
("Underneath every remedy in this book sit nine daily habits. Barbara O'Neill calls them the laws of health, and they're a good frame whether or not you follow the rest of her teaching. Their first letters",
 "Underneath every remedy in this book sit nine daily habits. I learned them from a woman named Barbara O'Neill. Their first letters"),
("<p>Barbara uses a routine that's worth borrowing. Look back", "<p>One routine is worth making your own. Look back"),
("Her test is one question:", "The test is one question:"),
("<b>Celtic salt in water.</b> Barbara O'Neill likes it for its trace minerals.", "<b>Celtic salt in water.</b> We like it for its trace minerals."),
("Barbara O'Neill eats only plants, and so did the guests at her retreat. For protein, she points to beans, lentils, nuts and seeds, which she calls the cleanest-burning protein: lentils, chickpeas, beans, tofu and hummus. Her oils come from plants too. Olive oil goes into cooking and salads, and the rest of her fat comes from avocado, nuts and seeds. She steers people away from cheap refined seed oils.",
 "The way of eating in this book is plants only. For protein, look to beans, lentils, nuts and seeds, the cleanest-burning protein we know: lentils, chickpeas, beans, tofu and hummus. Your oils can come from plants too. Olive oil goes into cooking and salads, and the rest of your fat comes from avocado, nuts and seeds. Steer away from cheap refined seed oils."),
("If you like a little salt with your water, Barbara O'Neill uses Celtic salt, the gray, slightly damp sea salt from the coast of France, and no other. She chooses it because it's unrefined. It keeps",
 "If you like a little salt with your water, the one we use is Celtic salt, the gray, slightly damp sea salt from the coast of France. We choose it because it's unrefined. It keeps"),
("She means a single crystal on the tongue before a glass of water.", "A single crystal on the tongue before a glass of water is all it takes."),
("<p>Barbara O'Neill's swap is beans, lentils, nuts and seeds.", "<p>The swap is beans, lentils, nuts and seeds."),
("Barbara O'Neill wore one on a sore thumb joint every night for six months and says the tenderness went away.", "One woman we know of wore one on a sore thumb joint every night for six months and says the tenderness went away."),
("Food still comes first, as Barbara O'Neill teaches: a spoonful", "Food still comes first: a spoonful"),
("<p>You read earlier how Barbara O'Neill's mother held on to anger about a move she never wanted, and how her family came to believe it fed her illness.",
 '<p>"A story that stays with me," at the back of this book, tells of a mother who held on to anger about a move she never wanted, and a family who came to believe it fed her illness.'),
("<p>Barbara O'Neill isn't the only person with a following for natural arthritis care.", "<p>Plenty of people have a following for natural arthritis care."),
("Some talks suggest up to 8,000 mg a day.", "You may hear advice to take up to 8,000 mg a day."),
("<p><b>One couple's story.</b> A couple in their late sixties,", "<p><b>A story we know.</b> We heard of a couple in their late sixties,"),
("<p><b>Not ready for the Program?</b>", "<p><b>Want company month after month?</b> The Hingewell Club takes one part of arthritis life each month, like stiff hands or sore knees, and sends you one email every Sunday with small steps for the week. It's $9 a month, and you can cancel any time. www.hingewellco.com/club.html</p><p><b>Not ready for the Program?</b>"),
]
for a, b in R: rep(a, b)
cut(r"<li>Barbara O'Neill, \"Natural Remedies for Arthritis\".*?</li>")
cut(r"<li>A second Barbara O'Neill talk.*?</li>")
cut(r"<li>Barbara O'Neill, <i>Self Heal By Design</i>.*?</li>")
if fails:
    for f in fails: print("FAIL", f)
    sys.exit(1)
assert h.count("Barbara") == 1 and h.count("O'Neill") == 1, (h.count("Barbara"), h.count("O'Neill"))
P.write_text(h); print("written", len(h))
