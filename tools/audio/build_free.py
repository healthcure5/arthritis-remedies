import sys, re, html, json, importlib.util
spec=importlib.util.spec_from_file_location('fb','/home/claude/arthritis-remedies/tools/dec3/free_books.py')
fb=importlib.util.module_from_spec(spec); spec.loader.exec_module(fb)
TITLES={'habits':('7 Bad Habits for Arthritis, that keep you stuck, and how to fix each one',fb.BH),
        'notbuy':('7 Things Not to Buy for Arthritis, and what works instead',fb.NB),
        'parent':('7 Well-Meant Mistakes with a Parent Who Has Arthritis, and what to say instead',fb.PM)}
def clean(s):
    s=re.sub(r'<br\s*/?>',' ',s); s=re.sub(r'<span class="num">\d+</span>','',s)
    s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s); s=re.sub(r'\s+',' ',s).strip()
    s=s.replace('·',',').replace('→','').replace('☐','').replace('&','and')
    s=re.sub(r'\b[Tt]his guide\b',lambda m:m.group(0)[0]+'his book',s)
    return s.strip()
def end(s): return s if re.search(r'[.!?:"”’)]$',s) else s+'.'
out={}
for k,(title,parts) in TITLES.items():
    h=''.join(parts)
    h=re.sub(r'<div class="say"><span class="k">Try saying</span><span class="q">(.*?)</span></div>',r'<p>Try saying: \1</p>',h,flags=re.S)
    h=re.sub(r'<span class="line"[^>]*></span>','',h)
    res=[]
    for m in re.finditer(r'<(h2|h3|p|li)\b([^>]*)>(.*?)</\1>',h,re.S):
        tag,attrs,inner=m.groups()
        if 'class="fine"' in attrs: continue
        if re.search(r'href=|myhingecare\.com',inner) and tag!='li': 
            t=clean(re.sub(r'<a [^>]*>.*?</a>','',inner))
            if len(t)<15: continue
        else: t=clean(inner)
        if not t or t.startswith(('Need bigger text','Read this book online','Read it with bigger text')): continue
        if tag=='p' and 'class="eye"' in attrs or 'class="lab"' in attrs or 'class="tag"' in attrs: t=t[0].upper()+t[1:].lower() if t.isupper() else t
        res.append(end(t))
    import re as _r
    res=[_r.sub(r'\s*myhingecare\.com/\S*','',x).strip() for x in res]
    res=[x for x in res if x and not _r.fullmatch(r'(The Joint Reset , .*|Inside The Joint Reset\.|What you get\.)',x)]
    ded=[]
    for x in res:
        if not ded or ded[-1]!=x: ded.append(x)
    intro=f"{title}. A free book from Hinge Care, read aloud. This is general information, not personal medical advice. Check with your doctor before you try anything new."
    outro="That's the end of this book. Thank you for listening. Your printed copy, with every source listed, is in your email."
    out[k]=[intro]+ded+[outro]
    print(k,sum(len(x)+1 for x in out[k]))
json.dump(out,open('free_books.json','w'),indent=1,ensure_ascii=False)
for k in out: open(f'{k}.txt','w').write('\n\n'.join(out[k]))
