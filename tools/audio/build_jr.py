import re, html, json
h=open('/home/claude/arthritis-remedies/read/the-joint-reset.html').read()
body=h[h.find('<body'):]
body=re.sub(r'<(script|style|svg|figure|nav|header|footer)[^>]*>.*?</\1>','',body,flags=re.S)
secs=re.split(r'(?=<h2\b)',body)[1:]
SKIP={'Contents','Find your page fast','Further reading','Sources','Your weekly tracker','Your weekly action plan'}
NOTE={'Find your page fast':None,
 'Your weekly tracker':'Your weekly tracker. This page is a fill-in chart, so it lives in your printed and on-screen copy. Each week, tick the days you did your routine and write down your morning stiffness from 0 to 10.',
 'Your weekly action plan':'Your weekly action plan. This is a fill-in page too, in your printed and on-screen copy. Each week, write down one thing to keep, one thing to try, and one thing to drop.',
 'Sources':'Sources. Every study and source mentioned in this book is listed at the back of your printed and on-screen copy.'}
def clean(s):
    s=re.sub(r'<br\s*/?>',' ',s); s=re.sub(r'<[^>]+>','',s); s=html.unescape(s)
    s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r'\s*\((?:see )?(?:page|p\.)\s*\d+\)','',s,flags=re.I)
    s=re.sub(r',? (?:on|see) page \d+','',s,flags=re.I)
    s=s.replace('·',',').replace('→','').replace('&','and')
    return s
def end(s): return s if re.search(r'[.!?:"”)]$',s) else s+'.'
chapters=[]
for sec in secs:
    title=clean(re.match(r'<h2[^>]*>(.*?)</h2>',sec,re.S).group(1))
    if title in SKIP:
        if NOTE.get(title): chapters.append((title,[NOTE[title]]))
        continue
    out=[end(title)]
    for m in re.finditer(r'<(h3|p|li|tr)\b[^>]*>(.*?)</\1>',sec,re.S):
        tag,inner=m.groups()
        if tag=='tr':
            cells=[clean(c) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',inner,re.S)]
            cells=[c for c in cells if c]
            if cells: out.append(end(cells[0]+': '+', '.join(cells[1:])) if len(cells)>1 else end(cells[0]))
            continue
        if tag=='li' and '<p' in inner: continue
        t=clean(inner)
        if not t or re.fullmatch(r'[\d\s·,.]+',t): continue
        if re.fullmatch(r'The Joint Reset , \d+',t): continue
        out.append(end(t))
    # dedupe consecutive
    ded=[]
    for x in out:
        if not ded or ded[-1]!=x: ded.append(x)
    chapters.append((title,ded))
json.dump(chapters,open('jr_chapters.json','w'),indent=1,ensure_ascii=False)
tot=0
for t,ps in chapters:
    n=sum(len(p)+1 for p in ps); tot+=n; print(f'{n:6d}  {t}')
print('TOTAL',tot)
