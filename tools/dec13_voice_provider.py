"""Dec 13: Mardochee's rule: Hingewell is the provider, not "the research". Rewrites what-we-do lines; evidence articles and sources stay."""
import glob, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
REP = {
 "We read the research on what helps joints heal and move again, from how you eat to how you move, rest and live, so you don't have to. Then we turn it into steps you can take at home, starting small.":
 "We show you what helps joints heal and move again, from how you eat to how you move, rest and live. Then we break it into steps you can take at home, starting small.",
 "Our team reads the research on arthritis, keeps only what holds up and turns it into steps you can take at home, with the source behind every one.":
 "We give you clear steps you can take at home, only the ones that hold up, with the source behind every one.",
 "Hingewell turns that research into a plan you can follow each morning, at your own pace.":
 "Hingewell gives you a plan you can follow each morning, at your own pace.",
 "Chair stands, a longer walk and what the research says about knees.":
 "Chair stands, a longer walk and simple ways to ease your knees.",
 "What the research says about exercise, soreness and starting late in life.":
 "Straight answers on exercise, soreness and starting late in life.",
 'See <a href="does-glucosamine-or-turmeric-help-arthritis.html">what the research says</a>.':
 'See <a href="does-glucosamine-or-turmeric-help-arthritis.html">what we found</a>.',
 "Built from what the American College of Rheumatology, the Arthritis Foundation and the Agency for Healthcare Research and Quality suggest people bring to a joint appointment.":
 "We built this page around what the American College of Rheumatology, the Arthritis Foundation and the Agency for Healthcare Research and Quality suggest people bring to a joint appointment.",
 "What the research says is more hopeful than you might expect, and it comes with a few rules that keep you safe.":
 "The answer is more hopeful than you might expect, and it comes with a few rules that keep you safe.",
}
files = [p for p in glob.glob(str(R/'*.html')) + glob.glob(str(R/'shop/*.html')) + [str(R/'tools/dec13_doctor_visit_body.html')]]
hits = {k: 0 for k in REP}
for f in files:
    s = open(f).read(); o = s
    for a, b in REP.items():
        if a in s: hits[a] += s.count(a); s = s.replace(a, b)
    if s != o: open(f, 'w').write(s); print("updated", pathlib.Path(f).name)
for a, n in hits.items(): print(n, "x", a[:60])
