"""Joint Reset fixes, Dec 3, 2026 (from claude/books-rating-dec3.md). Run once, then rebuild the PDF."""
import re
P='read/the-joint-reset.html'
h=open(P).read(); miss=[]
def sub(o,n,cnt=1):
    global h
    c=h.count(o)
    if c!=cnt: miss.append((o[:60],c)); return
    h=h.replace(o,n)
def span(start,end,new,include_end=False):
    global h
    if h.count(start)!=1: miss.append(('SPAN '+start[:50],h.count(start))); return
    a=h.index(start); b=h.index(end,a+len(start))
    if include_end: b+=len(end)
    h=h[:a]+new+h[b:]

sub("Find the line that sounds most like you, and tap the chapter name to go straight there.","Find the line that sounds most like you, and go straight to the chapter it names.")
sub("When you finish it, I hope you feel something you may not have felt in a while: real hope.","When you finish it, I hope you feel ready to try again, maybe for the first time in a while.")
sub("<p>Even a booklet from 1948 said nine in ten people could be helped. You have far more to work with today: movement, weight loss, good medicines and the habits in this book.</p>","<p>A lot can be done, and you have more to work with than any generation before you: movement, weight loss, good medicines and the habits in this book.</p>")
span("<h3>The 80/20 plate</h3>","<h3>Carrot, celery",
 "<h3>A plate that's mostly plants</h3><p>You may see a rule that says to fill 70 to 80% of your plate with \"alkaline\" foods. Set the chemistry aside, and the advice still works: fill most of your plate with vegetables, fruit, beans, lentils, whole grains, nuts and seeds.</p><p>Walnuts, oats and chickpeas often land on the \"acid\" side of those lists, yet they're some of the best foods there are for your joints and your heart. Cooked greens count too. Cooking spinach doesn't make it acidic, and it's much easier to eat a big helping that way.</p>")
sub("For protein, look to beans, lentils, nuts and seeds, the cleanest-burning protein we know: lentils, chickpeas, beans, tofu and hummus.","For protein, look to beans, lentils, chickpeas, tofu, hummus, nuts and seeds.")
sub("Some people also rub fresh lemon juice into a sore joint. Stop if it stings.","Some people like to rub a little fresh lemon juice into the skin over a sore joint. Nobody has tested it, but it's harmless on unbroken skin. Rinse it off if it stings, and keep it away from cuts.")
sub("Please use hot tap water instead, and test it on the inside of your wrist first, because boiling water scalds.","Please use warm tap water instead, never hot, and test it on the inside of your wrist first. Boiling water scalds.")
sub("<p>Many people call this the best poultice for a sore joint. Use it straight after the hot and cold water.</p>","<p>A favorite with people who like home remedies. It works best straight after the hot and cold water, while the joint is still warm.</p>")
sub("<p>This one is worn overnight. One woman we know of wore one on a sore thumb joint every night for six months and says the tenderness went away.</p>","<p>You can wear this one overnight, or use the warm version below in the daytime. Some people wear one on a sore joint every night for months and say it eases the tenderness.</p>")
span("<b>Three ways to move without jarring your joints.</b>","</p>",
 "<b>Two ways to move without jarring your joints.</b> An exercise bike and a pool keep you moving without pounding your joints, and both have good research behind them. Swimming is the first choice when your joints are very sore, because the water carries your weight. If you can't swim, a kickboard or the pool edge is all you need. The bike suits anyone who's unsteady on their feet.")
span("<h3>Others you may come across</h3>","</p>",
 "<h3>Others you may come across</h3><p>You may also see teas and herb mixes such as burdock root, corn silk, parsley tea or Chinese formulas. None has been studied much for arthritis yet. If you try one, try it on its own for a few weeks, and keep it only if you feel a difference. Check with a pharmacist first if you're pregnant or take other medicines.")
sub(" It also comes from an animal, and your joints won't miss it.","")
sub("We heard of a couple in their late sixties, both carrying extra weight and both sore, had moved into a retirement home.","We know of a couple in their late sixties, both carrying extra weight and both sore, who had moved into a retirement home.")
sub("<li>Warmth before you get active. A wrapped cold pack on a hot, swollen joint, for up to 20 minutes.</li>","<li>Warmth on a stiff joint before you get active.</li><li>A wrapped cold pack on a hot, swollen joint, for up to 20 minutes.</li>")
sub("<ul><li>I've set a start date for week 1</li></ul>","<ul><li>I've set a start date for week 1</li><li>I know which chair moves I'll start with</li><li>I've picked one easy recipe to make this week</li><li>I know the signs that mean I should call my doctor</li></ul>")
sub("When treatment starts early, most people reach remission","When treatment starts early, many people reach remission")
sub("Most people with rheumatoid arthritis who are treated early now reach remission","Many people with rheumatoid arthritis who are treated early now reach remission")
sub("medicine that lowers uric acid is what stops them for good.","medicine that lowers uric acid is what stops them.")
sub("gout flares can stop for good once uric acid is kept low","gout flares can stop altogether once uric acid is kept low")
sub("Picture a daily routine that fits your life, surer footing about which moves are safe for you, the flare days handled in your own words, and the small things you'd started to skip back within reach.","Think about what that could look like: knowing which moves are safe for you, and getting back the small things you'd started to skip.")
sub(" That's the whole trick.","")
sub("<p>Imagine where you could be if you started.</p>","")
sub("Three months from now, I want you to look back at the person who opened this book and barely recognize how their days used to go. The stiff mornings that decided your plans. The jar you handed to someone else.","Three months from now, I hope the stiff mornings that used to decide your plans feel like a long time ago, and the jar you used to hand to someone else is one you open yourself.")
sub('<s class="was" aria-label="regular price $155">$155</s> $97','$97')
sub('(1960)</h3><p class="eye">Relax about this</p>','(1960)</h3><p class="eye">Yours to try</p>')
sub('(1975)</h3><p class="eye">Relax about this</p>','(1975)</h3><p class="eye">Only with your doctor</p>')
# trigger foods: two-week test first, bigger plans as one short note
a=h.index('<h3>The four-week test</h3>'); b=h.index('</section>',a)
h=h[:a]+("<h3>The simplest test: one food at a time</h3><p>Start with the two-week test in \"Food and drink.\" Leave one food out for two weeks, bring it back, and watch your joints for two days. It's the easiest way to learn something real about your own body, and it fits alongside everything else in this book.</p>"
 "<h3>Going further, with your doctor</h3><p>Some books suggest bigger tests. Dr. Barnard's <i>Foods That Fight Pain</i> has a four-week plan that cuts the common trigger foods all at once, among them dairy, eggs, meat, wheat, citrus, tomatoes and corn, then brings them back one at a time. Other nutrition books go stricter still and cut sugar, caffeine, most added fat and salt as well.</p>"
 "<p>Some people feel a clear difference on these plans, and some notice nothing. They're hard to do well, and it's easy to fall short on protein, calcium or vitamin B12. Try one only with your doctor or a dietitian, especially if you have diabetes, are underweight, take blood thinners or have struggled with eating in the past. Keep taking your medicines as prescribed.</p>"
 "<p>And you don't have to do any of this. If your joints feel the same whatever you eat, that's useful to know too, and you can enjoy your meals without worrying.</p>")+h[b:]
# supplement table with a verdict on every line
rows=[("Chondroitin","No need to start. If you already take it, 500 to 1,000 mg a day.","Little benefit in the biggest trials. Generally safe. Ask first if you take blood thinners."),
("Glucosamine sulfate","No need to start. If you already take it, as the label directs.","Little benefit in the biggest trials. Often made from shellfish, so check the label if you're allergic."),
("MSM","Yours to try. 500 to 1,000 mg, three times a day.","Can upset the stomach."),
("Algae oil or other omega-3 oils","May help in rheumatoid arthritis. As the label directs, twice a day with meals.","Ask first if you take blood thinners."),
("Bromelain","Yours to try. As the label directs, three times a day between meals.","Not with blood thinners or a pineapple allergy."),
("Vitamin C","Food first. If you take it, up to 2,000 mg a day, split up.","2,000 mg is the adult upper limit. More can upset the stomach. Not recommended for gout."),
("Vitamin E","Only if your doctor suggests it. 200 IU a day.","Ask first if you take blood thinners."),
("Vitamin D","Only if a blood test shows you're low. 800 IU a day.","Safe at this amount. The upper limit is 4,000 IU."),
("Calcium","Food first. No more than 2,000 mg a day, food included.","2,000 mg is the upper limit after 50."),
("Magnesium","May help if you're low. Up to 350 mg a day from supplements.","350 mg is the upper limit from supplements. More can cause diarrhea."),
("Zinc","Only if a blood test shows you're low. Up to 40 mg a day.","40 mg is the upper limit. Long use can lower copper."),
("Copper","Skip. Food gives you enough.","The upper limit is 10 mg a day."),
("Boron","Skip. Food gives you enough.","Found in prunes, raisins, apples, pears, avocados and nuts."),
("Selenium","Skip. Food gives you enough.","Don't go over 400 mcg a day from all sources."),
("Vitamin B12","Needed if you eat no animal foods. 1,000 mcg a day.","Generally safe. Ask your doctor to check your level once a year."),
("Folic acid","Only with your doctor. 400 mcg a day.","If you take the rheumatoid arthritis medicine methotrexate, your doctor sets this dose."),
("Niacin (vitamin B3)","Skip.","Can flush the skin. Avoid with liver disease, gout or high blood pressure."),
("Vitamin A","Skip extra. Food gives you enough.","10,000 IU a day from all sources is the adult upper limit. In older adults, high intakes have been linked to weaker bones."),
("Beta-carotene","Skip the pill. Eat carrots and leafy greens instead.","Smokers and former smokers should avoid it as a supplement. Trials linked it to more lung cancer in smokers."),
("Garlic","Eat it instead. The pills haven't been tested for arthritis.","Ask first if you take blood thinners."),
("DL-phenylalanine (DLPA)","Skip. The proof is thin.","Not if you're pregnant, or have panic attacks, diabetes, high blood pressure or the inherited condition PKU."),
("Kelp","Ask first. As the label directs.","Very high in iodine. Ask first if you have a thyroid condition.")]
import html as H
tbl="<table><tr><th>Supplement</th><th>Our verdict and amount</th><th>Safety note</th></tr>"+"".join(f"<tr><td>{H.escape(a,quote=False)}</td><td>{H.escape(b,quote=False)}</td><td>{H.escape(c,quote=False)}</td></tr>" for a,b,c in rows)+"</table>"
a=h.index('<h3>Supplement amounts</h3>'); t0=h.index('<table>',a); t1=h.index('</table>',t0)+len('</table>')
intro_old=h[a:t0]
h=h[:a]+"<h3>Supplement amounts</h3><p>Each line starts with our verdict. Where it says skip, there's no amount to take. The safety notes come from the US National Institutes of Health. If you decide to try any, start one at a time, show the list to your doctor or pharmacist first, and stop anything that doesn't agree with you.</p>"+tbl+h[t1:]
print('MISS',miss)
if not miss: open(P,'w').write(h); print('saved')
