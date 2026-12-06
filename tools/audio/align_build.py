"""Run in Higgsfield sandbox ~/ab. Align script paragraphs to recorded parts, then rebuild books with cuts, pauses and clips."""
import json,re,difflib,subprocess,sys
NUM={'one':'1','two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7','eight':'8','nine':'9','ten':'10'}
def norm(s): return [NUM.get(x,x) for x in re.sub(r'[^a-z0-9 ]',' ',s.lower().replace('’','').replace("'",'')).split()]
req=json.load(open('all.json'))['requests']; E=json.load(open('listen_edits.json'))
BOOK={'habits':[0,1],'notbuy':[2,3],'parent':[4],'the-joint-reset':list(range(5,16))}
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def align(k):
    paras=[p.strip() for p in re.split(r'\n\s*\n',req[k]['params']['dialogue'][0]['text']) if p.strip()]
    W=json.load(open(f'p{k}.mp3.w.json')); ww=[norm(w[2]) for w in W]; flat=[]
    for i,t in enumerate(ww):
        for x in t: flat.append((x,i))
    words=[x for x,_ in flat]; D=dur(f'p{k}.mp3'); starts=[0.0]; cur=0; miss=0
    total=sum(len(norm(p)) for p in paras); acc=len(norm(paras[0]))
    for p in paras[1:]:
        key=norm(p)[:6]; n=len(key); exp=int(acc*len(words)/max(total,1)); acc+=len(norm(p))
        lo=max(cur,exp-60); hi=min(len(words)-n+1,exp+60); best=(0,None)
        for j in range(max(cur,lo-40),max(hi,cur+1)):
            r=difflib.SequenceMatcher(None,' '.join(words[j:j+n]),' '.join(key)).ratio()-abs(j-exp)*0.0015
            if r>best[0]: best=(r,j)
        if best[1] is None or best[0]<0.6: miss+=1; starts.append(None); continue
        j=best[1]; wi=flat[j][1]; cur=j+1
        prev_end=W[wi-1][1] if wi>0 else 0; st=W[wi][0]
        starts.append(round((prev_end+st)/2 if st-prev_end<1.5 else st-0.3,2))
    # fill misses by interpolation of neighbours
    for i,s in enumerate(starts):
        if s is None:
            a=next(x for x in reversed(starts[:i]) if x is not None); b=next((x for x in starts[i+1:] if x is not None),D); starts[i]=(a+b)/2
    return paras,starts,D,miss
silence={}
def sil(g):
    f=f'sil{g}.mp3'
    if g not in silence: subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t',str(g),'-b:a','96k',f]); silence[g]=f
    return f
clips=json.load(open('clips.json')) if len(sys.argv)>2 else {}
for book in sys.argv[1].split(','):
    edits=E[book]; pieces=[]; pi=0; report=[]
    for k in BOOK[book]:
        paras,starts,D,miss=align(k); report.append((k,len(paras),miss))
        for j,p in enumerate(paras):
            ed=edits[pi]; pi+=1
            assert ed['text']==p,(book,pi,ed['text'][:30],p[:30])
            for b in ed['before']:
                if b[0]=='pause': pieces.append(('f',sil(b[1])))
                elif b[0]=='clip': pieces.append(('f',clips[b[1]]))
            if ed['keep']:
                e=starts[j+1] if j+1<len(paras) else D
                pieces.append(('t',f'p{k}.mp3',starts[j],e))
        pieces.append(('f',sil(1.5)))
    # merge adjacent spans of same file
    m=[]
    for x in pieces:
        if m and x[0]=='t' and m[-1][0]=='t' and m[-1][1]==x[1] and abs(m[-1][3]-x[2])<0.01: m[-1]=('t',x[1],m[-1][2],x[3])
        else: m.append(x)
    ins=[];fc=[];n=0;idx={}
    for x in m:
        src=x[1]
        if src not in idx: idx[src]=len(ins); ins+=['-i',src]
        if x[0]=='t': fc.append(f'[{idx[src]}:a]atrim=start={x[2]}:end={x[3]},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono[s{n}]')
        else: fc.append(f'[{idx[src]}:a]asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono[s{n}]')
        n+=1
    # same input used multiple times needs asplit; simpler: use separate -i per piece
    ins=[];fc=[]
    for n,x in enumerate(m):
        if x[0]=='t': ins+=['-ss',str(x[2]),'-to',str(x[3]),'-i',x[1]]
        else: ins+=['-i',x[1]]
        fc.append(f'[{n}:a]aformat=sample_rates=44100:channel_layouts=mono[s{n}]')
    fc.append(''.join(f'[s{n}]' for n in range(len(m)))+f'concat=n={len(m)}:v=0:a=1[out]')
    open('fc.txt','w').write(';'.join(fc))
    out=f'{book}-final.mp3'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex_script','fc.txt','-map','[out]','-b:a','64k' if book=='the-joint-reset' else '96k',out],check=True)
    print(book,'pieces',len(m),'align',report,'dur',round(dur(out)/60,1),'min',flush=True)
