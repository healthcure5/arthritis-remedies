import json,re
def norm(s): return ' '.join(re.sub(r'[^a-z0-9 ]',' ',s.lower().replace('’','').replace("'",'').replace('myhingecare','hingewell').replace('hinge care','hingewell')).split())
S=json.load(open('script.json')); E=json.load(open('/home/claude/arthritis-remedies/tools/audio/listen_edits.json'))
R={}
for k in S:
    old={norm(x['text']) for x in E[k] if x['keep']}
    new=[x for x in S[k]]
    miss=[(i,x['text']) for i,x in enumerate(new) if norm(x['text']) not in old]
    R[k]=miss
    print(k,'new/changed paras',len(miss),'chars',sum(len(t) for _,t in miss))
json.dump(R,open('changed.json','w'),ensure_ascii=False,indent=0)
