#!/usr/bin/env python3
"""Dec 2 site pass. `apply.py preview` writes hidden pv-*.html copies; `apply.py live` changes the real pages."""
import re,sys,os,json
MODE=sys.argv[1] if len(sys.argv)>1 else 'preview'
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
log=[]
def sub(h,old,new,f,count=None,must=True):
    n=h.count(old)
    if n==0:
        if must: raise SystemExit(f'MISSING in {f}: {old[:70]!r}')
        return h
    log.append((f,n,old[:60])); return h.replace(old,new) if count is None else h.replace(old,new,count)

SOFT="No. It's general wellness information, to use alongside your doctor's care."
def disclaim(h,f):
    for old in ["No. It's general wellness information, to use alongside your own doctor's care. We never claim to treat or cure anything.",
                "No. It\\u2019s general wellness information, to use alongside your own doctor\\u2019s care. We never claim to treat or cure anything."]:
        h=sub(h,old,SOFT,f,must=False)
    h=sub(h,"Hinge Care makes no cure claims, and the book works alongside your doctor's care.","General wellness information, to use alongside your doctor's care.",f,must=False)
    h=sub(h,"Hinge Care makes no cure claims, and everything here works alongside your doctor's care.","General wellness information, to use alongside your doctor's care.",f,must=False)
    return h
def giftbtn(h,f):
    return re.sub(r'(<a [^>]*href="[^"]*item=gift(?:6|12)?"[^>]*>)(.*?)(</a>)',lambda m:m.group(1)+'Tell me when gifts open'+m.group(3),h)

def index(h,f):
    h=sub(h,"<p>Join for yourself, or give it to Mom or Dad. The first 50 members","<p>One part of your body each month, with a small step every Sunday. And a real person to ask when you're stuck. Join for yourself, or give it to Mom or Dad. The first 50 members",f)
    h=sub(h,"We read the studies so you don't have to, and we say where each answer comes from. These are some of the places we look.","We say where each answer comes from. These are some of the places we look.",f)
    h=sub(h,"Hinge Care lists every price on this page, and nothing is added at checkout.","Every price is shown up front, with no hidden fees.",f)
    h=sub(h,"<b>The engine that keeps you going</b>","<b>Stronger, at your own pace</b>",f)
    h=sub(h,"Gifts: 3, 6 or 12 months, paid once. No renewals.","Gifts open soon: 3, 6 or 12 months, paid once. No renewals.",f)
    n=len(h); h=re.sub(r'<div class="stats reveal">.*?</div>\n</div>\n(?=</div></section>)','',h,flags=re.S)
    if len(h)==n: raise SystemExit('stats row not removed')
    return h
def book(h,f):
    h=sub(h,"<h2>Who it's for</h2>","<h2>This is for you if</h2>",f)
    h=sub(h,"<h2>Who it isn't for</h2>","<h2>It's not for you if</h2>",f)
    return h
def program(h,f):
    return sub(h,"<h1>Knowing what helps is the easy part. This helps you do it.</h1>","<h1>How to loosen stiff joints a little more each morning</h1>",f)
def club(h,f):
    h=giftbtn(h,f)
    h=sub(h,"Pick a length, add a note and choose the day it arrives. Paid once, and nothing renews.</p>","Pick a length, add a note and choose the day it arrives. Paid once, and nothing renews. Gifts open soon. Leave your email and we'll write to you the day they do.</p>",f)
    h=sub(h,"You pay once for 3, 6 or 12 months and tell us their first name and email. You get a printable gift card, and they get one simple welcome email on the day you pick, or within one day.","Gifts aren't open yet. Leave your email and we'll tell you the day they are. Then you pay once for 3, 6 or 12 months and tell us their first name and email. You get a printable gift card, and they get one simple welcome email on the day you pick, or within one day.",f)
    return h
def circle(h,f):
    for a,b in [("<li>You've started the Program","<li>you've started the Program"),("<li>You'd rather ask","<li>you'd rather ask"),("<li>You can join most","<li>you can join most"),
                ("<li>You're looking for medical","<li>you're looking for medical"),("<li>You're hoping one week","<li>you're hoping one week"),("<li>Evenings that week","<li>evenings that week")]:
        h=sub(h,a,b,f)
    return h
def gift(h,f):
    h=sub(h,"The Joint Reset is $17, paid once. The Hinge Care Program is $97, paid once. Both are yours to keep, and either can be given the same way.","Give them a book that says which home remedies are worth trying, with a daily routine to start on. The Joint Reset is $17, paid once, and theirs to keep. The Hinge Care Program is $97 and can be given the same way.",f)
    h=sub(h,'<p>To make it feel like a gift, <a href="shop/gift-card.pdf">print the free gift card</a>, write a few words on it, and tuck it in with the book.</p>','',f)
    return h
def refund(h,f):
    h=sub(h,"The book, the Program and the bundle</h2>","The book and the Program</h2>",f)
    h=sub(h,'<h2 style="font-size:28px;margin-top:22px">The Circle</h2>','<h2 style="font-size:28px;margin-top:22px">Your Personal Joint Plan</h2>\n<p>Ask for a full refund within 30 days of buying. It\'s one payment, so nothing renews.</p>\n<h2 style="font-size:28px;margin-top:22px">The Circle</h2>',f)
    return h
def about(h,f):
    c=open('contact.html').read(); a=c.find('<main'); b=c.find('</main>')+7
    head=c[:a]; tail=c[b:]
    head=sub(head,"<title>Contact | Hinge Care</title>","<title>About Hinge Care: Plain Help for Arthritis</title>",f)
    head=sub(head,'https://myhingecare.com/contact.html','https://myhingecare.com/about-hinge-care.html',f)
    d="About Hinge Care, a small US wellness company: short routines and straight answers for arthritis, free books, a book, a Program and a Club."
    head=sub(head,"Write to Hinge Care. A real person replies to every note.",d,f)
    head=sub(head,'<meta property="og:title" content="Contact">','<meta property="og:title" content="About Hinge Care">',f)
    ld=re.search(r'<script type="application/ld\+json">.*?</script>',h,re.S)
    if ld: head=head.replace('</head>',ld.group(0)+'\n</head>',1)
    main='''<main id="main">
<section class="hero"><div class="w">
<div><p class="eye">About Hinge Care</p><h1>About Hinge Care</h1>
<p class="lede">Most people with arthritis start the day stiff and sore. Hinge Care gives you short routines and straight answers, so your mornings feel like yours again.</p></div>
</div></section>
<section class="s"><div class="w">
<h2>Who we are</h2>
<p>Hinge Care is a small, independent wellness company in the US. We write for people living with arthritis, and for the grown children who worry about them. We're not doctors, and we don't sell pills, creams or braces.</p>
<h2>Where our answers come from</h2>
<p>We read what the NIH, the CDC, the Mayo Clinic and the Arthritis Foundation say, and put it in words you can use at the kitchen table. Every journal page links its sources. If a fact on a page looks wrong, tell us and we'll check the source.</p>
<h2>Start here, free</h2>
<ul class="ticks">
<li><a href="guide.html"><b>7 Bad Habits for Arthritis That Keep You Stuck</b></a>: a free book on seven everyday habits and the fix for each.</li>
<li><a href="challenge.html"><b>Easier Mornings</b></a>: a free five-day email challenge to start building easier mornings.</li>
<li><a href="articles.html"><b>The Hinge Care Journal</b></a> and the <a href="arthritis-questions.html">full list of questions answered</a>.</li>
</ul>
<h2>If you want more</h2>
<ul class="ticks">
<li><a href="book.html"><b>The Joint Reset</b></a>: know which home remedies are worth your money, in large print. <s class="was" aria-label="regular price $30">$30</s> $17.</li>
<li><a href="course-info.html"><b>The Hinge Care Program</b></a>: move through your day without bracing for it, with lessons for your kind of arthritis and the Hinge App. <s class="was" aria-label="regular price $155">$155</s> $97, paid once.</li>
<li><a href="club.html"><b>The Club</b></a>: a little more ease each month, one part of your body at a time, with a Sunday email, a members' library and your own questions answered. $9 a month for founding members.</li>
<li><a href="circle.html"><b>The Circle</b></a>: a small live group of twenty. The founding round starts as soon as all 20 seats are filled.</li>
</ul>
<h2>Talk to us</h2>
<p>A real person reads every note. Write to <a href="mailto:arthritis@myhingecare.com">arthritis@myhingecare.com</a> or use <a href="contact.html">our contact page</a>.</p>
</div></section>
</main>'''
    log.append((f,1,'rebuilt in main site look'))
    return head+main+tail
def guideword(h,f):
    h=sub(h,"Cover of the free guide,","Cover of the free book,",f,must=False)
    h=sub(h,"The 7 Bad Habits for Arthritis guide is free","The 7 Bad Habits for Arthritis book is free",f,must=False)
    return h

PAGES={ # file: (transforms, gets a preview copy)
 'index.html':([index,disclaim],True),'book.html':([book,disclaim],True),'course-info.html':([program,disclaim],True),
 'club.html':([club,disclaim],True),'circle.html':([circle,disclaim],True),'gift.html':([gift,disclaim],True),
 'refund.html':([refund],True),'about-hinge-care.html':([about],True),
 'guide.html':([guideword,disclaim],False),'free-guide-money.html':([guideword,disclaim],False),'free-guide-parent.html':([guideword,disclaim],False),
 'challenge.html':([disclaim],False),'thank-you.html':([disclaim],False),'thank-you-book.html':([disclaim],False),'thanks-order.html':([disclaim],False),
 'shop/index.html':([giftbtn,disclaim],False),'shop/sample-week.html':([giftbtn],False),'shop/checkout.html':([guideword],False),
}
PV={p for p,(t,pv) in PAGES.items() if pv}
def pvname(p): d,b=os.path.split(p); return os.path.join(d,'pv-'+b)
for p,(ts,pv) in PAGES.items():
    h=open(p,encoding='utf-8').read()
    for t in ts: h=t(h,p)
    if MODE=='live':
        open(p,'w',encoding='utf-8').write(h)
    elif pv:
        h=re.sub(r'<link rel="canonical"[^>]*>','',h)
        h=h.replace('<meta name="viewport"','<meta name="robots" content="noindex,nofollow"><meta name="viewport"',1) if 'noindex' not in h else h
        for q in PV:
            h=re.sub(r'href="(/?)'+re.escape(q)+r'(["#?])',lambda m:'href="'+m.group(1)+pvname(q)+m.group(2),h)
        h=re.sub(r'href="(index\.html)?#shop"','href="pv-index.html#shop"',h) if p!='index.html' else h
        open(pvname(p),'w',encoding='utf-8').write(h)
if MODE=='live':
    s=open('sitemap.xml').read(); s2=re.sub(r'\s*<url>\s*<loc>https://myhingecare\.com/partners\.html</loc>.*?</url>','',s,flags=re.S)
    open('sitemap.xml','w').write(s2); log.append(('sitemap.xml',int(s!=s2),'removed partners.html stub'))
    for p,a,b in [('does-glucosamine-or-turmeric-help-arthritis.html','free guide','free book'),('parent-wont-do-their-exercises.html','free guide','free book'),('privacy.html','free guide','free book')]:
        h=open(p).read(); n=len(re.findall(a,h,flags=re.I)); h=re.sub(a,b,h); h=re.sub('Free guide','Free book',h); open(p,'w').write(h); log.append((p,n,a))
print(MODE,'done'); [print(' ',*l) for l in log]
