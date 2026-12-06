import json,html
M=set("Alden Alexey Alistair Andre Archie Arthur Barrett Benji Bob Bram Brooks Callan Callum Caspian Cillian Cody Desmond Dylan Emmett Evan Fraser Gideon Grady Harrison Holden Ian Jasper John Julian Kevin Knox Landon Marcus Mark Miles Onyx Orion Reid Remy Sterling Vlad Xavier".split())
U=set("Ainsley Quinn Skye".split())
v=[l.split() for l in open('sorted.txt')]
u=dict(l.split() for l in open('urls.txt'))
base="https://d8j0ntlcm91z4.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/"
letters=sorted(set(n[0] for n,_ in v))
rows=[]
for i,(n,_) in enumerate(v):
    g='m' if n in M else ('u' if n in U else 'f')
    hue=int(letters.index(n[0])*360/len(letters))
    rows.append({'n':n,'g':g,'h':hue,'u':(base+u[str(i)]+'.mp3') if str(i) in u else ''})
data=json.dumps(rows)
done=sum(1 for r in rows if r['u'])
page=open('tpl.html').read().replace('__DATA__',data).replace('__DONE__',str(done))
open('index.html','w').write(page); print(done)
