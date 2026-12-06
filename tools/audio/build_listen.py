"""Build listen/*.html audiobook pages from listen_tpl.html and listen_books.json."""
import json,html,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
B='https://d2ol7oe51mr4n9.cloudfront.net/user_3LEItPPXyE9nIyHVmOAD1tXaTYL/'
T=open('tools/audio/listen_tpl.html').read()
for b in json.load(open('tools/audio/listen_books.json')):
    rt='Open the book (PDF)' if b['read'].endswith('.pdf') else 'Open the book'
    pg=T.replace('>Open the book<','>'+rt+'<')
    for k,v in {'{{TITLE}}':html.escape(b['title']),'{{SUB}}':html.escape(b['sub']),'{{COVER}}':b['cover'],'{{MIN}}':str(b['min']),'{{READ}}':b['read'],'{{CFG}}':json.dumps({'src':B+b['file'],'key':b['slug']})}.items(): pg=pg.replace(k,v)
    assert '{{' not in pg
    open(f"listen/{b['slug']}.html",'w').write(pg); print(b['slug'])
