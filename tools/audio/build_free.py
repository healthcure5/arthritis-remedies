import re, subprocess, json, html
BOOKS={'habits':('7-bad-habits-that-keep-you-stuck.pdf','7 Bad Habits That Keep Your Joints Stiff'),
       'notbuy':('7-things-not-to-buy-for-arthritis.pdf','7 Things Not to Buy for Arthritis'),
       'parent':('7-well-meant-mistakes-parent-with-arthritis.pdf','7 Well-Meant Mistakes with a Parent Who Has Arthritis')}
def sent(p):
    p=p.strip()
    return p if re.search(r'[.!?:"”)]$',p) else p+'.'
out={}
for k,(f,title) in BOOKS.items():
    t=subprocess.run(['pdftotext','/home/claude/arthritis-remedies/guide-files/'+f,'-'],capture_output=True,text=True).stdout
    t=re.sub(r'&[LR]SQU?O?;?',lambda m:'’' if 'R' in m.group(0) else '‘',t); t=re.sub(r'&[LR]DQU?O?;?','"',t); t=html.unescape(t)
    pages=t.split('\f')
    lines=[]
    for pg in pages[1:]:   # skip cover page
        for l in pg.split('\n'):
            l=l.strip()
            if re.search(r'myhingecare\.com',l) and '·' in l: continue
            if re.fullmatch(r'\d{1,3}',l) or l in ('Hinge Care','HINGE CARE'): continue
            lines.append(l)
        lines.append('')
    # build blocks: each line either a label (ALL CAPS), heading (no end punct, short) or text
    items=[];cur=[]
    def flush():
        global cur
        if cur: items.append(' '.join(cur)); cur=[]
    for i,l in enumerate(lines):
        if not l: flush(); continue
        if l.isupper() and len(l)>=45:
            l=l[0]+l[1:].lower(); l=re.sub(r'\b(i)(\b|’)',lambda m:'I'+m.group(2),l)
        if l.isupper() and len(l)<45:
            flush(); items.append(sent(l.capitalize())); continue
        if not re.search(r'[.!?:,;"”)\-–]$',l) and len(l)<70 and not cur:
            nxt=next((x for x in lines[i+1:] if x),'')
            if nxt[:1].isupper() or nxt[:1] in '“"‘':
                items.append(sent(l)); continue
        cur.append(l)
    flush()
    res=[]
    for p in items:
        p=re.sub(r'\s+',' ',p).replace('·',',').replace('→','')
        p=re.sub(r'\b[Tt]his guide\b',lambda m:m.group(0)[0]+'his book',p)
        p=re.sub(r'^(\d) (?=[A-Z])',r'Number \1. ',p)
        if p.startswith('Need bigger text') or p.startswith('Read this book online') or p.startswith('Read it with bigger text'): continue
        p=re.sub(r'([a-z]) (?=(You|Open|Read|The|They|Your|When|Most|Let|This|Here|Some|Think|What)\b)',r'\1. ',p)
        res.append(sent(p))
    intro=f"{title}. A free book from Hinge Care, read aloud. This is general information, not personal medical advice. Check with your doctor before you try anything new."
    outro=f"That's the end of {title}. Thank you for listening. Your printed copy, with every source listed, is in your email."
    out[k]=[intro]+res+[outro]
    print(k,sum(len(x)+1 for x in out[k]))
json.dump(out,open('free_books.json','w'),indent=1,ensure_ascii=False)
for k in out: open(f'{k}.txt','w').write('\n\n'.join(out[k]))
