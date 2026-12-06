"""Make listening edits: which paragraphs of each recorded script to keep, where to add pauses and spoken clips."""
import re,json
def paras(f): return [p.strip() for p in re.split(r'\n\s*\n',open(f).read()) if p.strip()]
DROP_LABELS={'Start here.','Your quick win.','Want even bigger text?','Keep this page handy.','Print this page for the fridge.','Welcome.','Hurting right now?'}
SEC=re.compile(r"^(Bad habit \w+|Fix \w+\.|Money waster \w+|Worth it \w+|Mistake \w+\.|Instead of mistake \w+|Your next step|The 30-day promise|If you saw yourself|Now for the good part|Now count the bottles|Here’s the good part|So how many|Here’s the part that matters|Your shelf check|Do these together|Your relief kit|A warm castor oil pack)")
spec={}
for f in ['habits','notbuy','parent']:
    ps=paras(f+'.txt'); items=[]; skip_next=False
    for i,p in enumerate(ps):
        it={'i':i,'text':p,'keep':True,'before':[]}
        if skip_next: it['keep']=False; skip_next=False
        if p in DROP_LABELS or (p.endswith(':') and len(p)<90): it['keep']=False
        if re.fullmatch(r'Part (one|two|three)\.',p): it['before']=[['pause',4.0]]; skip_next=True
        elif SEC.match(p) and len(p)<60: it['before']=[['pause',2.5]]
        items.append(it)
    spec[f]=items
# Joint Reset
ps=paras('the-joint-reset.txt')
h=open('/home/claude/arthritis-remedies/read/the-joint-reset.html').read()
i=h.find('<h2>Contents</h2>'); cont=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','|',h[i:i+7000]))
toc=[x.strip() for x in cont.split('|') if x.strip()]
a=toc.index('Part one · Understand'); b=toc.index('Extra reading')
chap=[t for t in toc[a:b] if not t.startswith('Part ')]
import html as H
chap=[H.unescape(t) for t in chap]
print('chapters',len(chap))
OTHER={t for t,_ in json.load(open('jr_chapters.json'))}-set(chap)
items=[];seen_parts=set();n=0;skip=False
for i,p in enumerate(ps):
    it={'i':i,'text':p,'keep':True,'before':[]}
    if skip: it['keep']=False; skip=False
    m=re.fullmatch(r'Part (\w+) , (.+)\.',p)
    if m:
        if p in seen_parts: it['keep']=False
        else: seen_parts.add(p); it['before']=[['pause',4.0]]
    q=p.replace("'","’")
    if any(q==c.replace("'","’")+'.' or q==c.replace("'","’") or q.startswith(c.replace("'","’")+'. ') for c in chap):
        n+=1; it['before']=it['before']+[['pause',3.0],['clip',f'Chapter {n}.']] if not m else it['before']
    if p in ('Welcome.','Hurting right now?'): it['keep']=False
    if p.startswith('Go straight to Relief today'): it['keep']=False
    if p.startswith('Sources. Every study'): it['keep']=False
    if p=='Extra reading.' : it['before']=[['pause',4.0]]
    if not it['before'] and i>0 and p.rstrip('.') in OTHER: it['before']=[['pause',3.0]]
    items.append(it)
print('numbered',n)
# chapter title right after a kept Part line: put clip after the part line pause
spec['the-joint-reset']=items
json.dump(spec,open('listen_edits.json','w'),ensure_ascii=False,indent=0)
for k,v in spec.items():
    print(k,'drop:',[x['text'][:40] for x in v if not x['keep']][:30])
    print(k,'clips:',[ (x['text'][:30],x['before']) for x in v if any(b[0]=='clip' for b in x['before'])][:4])
