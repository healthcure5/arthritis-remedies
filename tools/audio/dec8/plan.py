import json,re
def norm(s): return ' '.join(re.sub(r'[^a-z0-9 ]',' ',s.lower().replace('’','').replace("'",'').replace('myhingecare','hingewell').replace('hinge care','hingewell')).split())
S=json.load(open('script.json')); E=json.load(open('/home/claude/arthritis-remedies/tools/audio/listen_edits.json'))
P={};REQ=[]
for k in S:
    oldkept=[x for x in E[k] if x['keep']]
    oldidx={}
    for j,x in enumerate(oldkept): oldidx.setdefault(norm(x['text']),j)
    units=[];run=None
    for i,x in enumerate(S[k]):
        n=norm(x['text'])
        if n in oldidx:
            units.append({'i':i,'old':oldidx[n],'before':x['before']}); run=None
        else:
            if run is None or x['before']:
                run={'i':i,'new':len(REQ),'before':x['before'],'texts':[]}
                units.append(run); REQ.append({'book':k,'unit':len(units)-1,'texts':run['texts']})
            run['texts'].append(x['text'])
    P[k]=units
REQ.append({'book':'the-joint-reset','unit':None,'texts':['Chapter 28.']})
for r in REQ: r['text']='\n\n'.join(r['texts'])
json.dump({'plan':P,'req':REQ},open('plan.json','w'),ensure_ascii=False,indent=0)
print(len(REQ),'requests', sum(len(r['text']) for r in REQ),'chars')
import collections; print(collections.Counter(r['book'] for r in REQ))
print(max(len(r['text']) for r in REQ))
# estimate credits: 0.15 per 50 chars rounded up?
import math; print('est credits', sum(math.ceil(len(r['text'])/50)*0.15 for r in REQ))
