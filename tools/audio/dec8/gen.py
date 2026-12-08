"""Make clean spoken scripts (what Arthur says) from the current books, with pause/chapter markers."""
import re,json,html
SRC='/tmp/new'
def paras(f): return [p.strip() for p in re.split(r'\n\s*\n',open(f).read()) if p.strip()]
DROP={'Start here.','Your quick win.','Want even bigger text?','Keep this page handy.','Print this page for the fridge.','Welcome.','Hurting right now?'}
SEC=re.compile(r"^(Bad habit \w+|Fix \w+\.|Money waster \w+|Worth it \w+|Mistake \w+\.|Instead of mistake \w+|Your next step|The 30-day promise|If you saw yourself|Now for the good part|Now count the bottles|Here’s the good part|So how many|Here’s the part that matters|Your shelf check|Do these together|Your relief kit|A warm castor oil pack, step|One to ask about first)")
OUTRO_FREE="That's the end of this book. Thank you for listening. Your copy of the book is in your email."
def fix(p):
    p=p.replace(' Turn the page.','').replace('Before you turn the page, count','Before you go on, count')
    p=p.replace('Tick off each one','Notice each one')
    p=re.sub(r'\s*www\.hingewellco\.com/book\.html\.',' You’ll find it at hingewellco.com.',p)
    p=re.sub(r'\s*www\.hingewellco\.com/gift\.html\.',' You’ll find it at hingewellco.com.',p)
    p=p.replace('Your printed copy, with every source listed, is in your email.','Your copy of the book is in your email.')
    p=p.replace('Your printed copy, with every source and the fill-in pages, is in your email.','Your copy of the book is in your email.')
    p=p.replace('One thing before you turn the page.','One thing before you go on.').replace('Try it now, before you turn the page.','Try it now, before you go on.')
    p=re.sub(r'^Add the Program for \$77 , www\.hingewellco\.com/program-offer\.html\.$','You’ll find it at hingewellco.com.',p)
    p=re.sub(r'\s*www\.hingewellco\.com/club\.html\.','',p)
    return p
def free(k):
    out=[];skip=False
    for p in paras(f'{SRC}/{k}.txt'):
        if skip: skip=False; continue
        if p in DROP: continue
        if re.match(r'Try it (today|this week) , ',p): continue
        if p.endswith(':') and len(p)<110 and (p.startswith('This week') or p.startswith('The one thing')): continue
        b=[]
        if re.fullmatch(r'Part (one|two|three)\.',p): b=[['pause',3.5]]; skip=True
        elif SEC.match(p) and len(p)<70: b=[['pause',2.2]]
        out.append({'text':fix(p),'before':b})
    out[-1]['text']=OUTRO_FREE
    return out
def jr():
    ch=json.load(open(f'{SRC}/jr_chapters.json'))
    h=open('/home/claude/arthritis-remedies/read/the-joint-reset.html').read()
    i=h.find('<h2>Contents</h2>'); cont=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','|',h[i:i+8000]))
    toc=[html.unescape(x.strip()) for x in cont.split('|') if x.strip()]
    a=toc.index('Part one · Understand'); b=toc.index('Extra reading')
    numbered=[t for t in toc[a:b] if not t.startswith('Part ')]
    parts={t for t in toc[a:b] if t.startswith('Part ')}
    nm=lambda s:s.replace("'","’").rstrip('.').strip()
    numbered_n=[nm(t) for t in numbered]
    out=[];n=0
    intro="The Joint Reset. A Hingewell book, read aloud. This book sits alongside your medical care and never replaces it. If you take prescription medicine, change it only after speaking with your doctor."
    out.append({'text':intro,'before':[]})
    # part headings: find in html order which chapter starts each part
    part_before={}
    cur=None
    for t in toc[a:b]:
        if t.startswith('Part '): cur=t
        elif cur: part_before[nm(t)]=cur; cur=None
    for title,ps in ch:
        if title in ('Sources',): continue
        t=nm(title); before=[]
        if t in part_before:
            pt=part_before[t].split(' · ')[0]  # "Part one"
            out.append({'text':pt+'.','before':[['pause',3.5]]})
        if t in numbered_n:
            n+=1; before=[['pause',3.0 if t not in part_before else 1.5],['say',f'Chapter {n}.']]
        elif title=='Extra reading' or t in ('A story that stays with me','Other voices worth hearing','Three hundred years of remedies'):
            before=[['pause',3.0]]
        elif out: before=[['pause',3.0]]
        for j,p in enumerate(ps):
            if p in DROP: continue
            if p.startswith('Go straight to Relief today') or p.startswith('Join the free challenge ,'): continue
            if re.match(r'Print the (weekly|one-page) tracker',p): continue
            if re.fullmatch(r'Part \w+ , .+\.',p): continue
            p=p.replace('Print the one-page tracker, or copy these six lines','Copy these six lines')
            q=fix(p)
            out.append({'text':q,'before':before if j==0 else []})
    out.append({'text':"That's the end of The Joint Reset. Thank you for listening. Your copy of the book is in your email.",'before':[['pause',3.0]]})
    return out,numbered
S={k:free(k) for k in ['habits','notbuy','parent']}
S['the-joint-reset'],numbered=jr()
json.dump(S,open('script.json','w'),ensure_ascii=False,indent=0)
for k,v in S.items(): print(k,len(v),'paras',sum(len(x['text'])+1 for x in v),'chars')
print(len(numbered),'numbered chapters')
