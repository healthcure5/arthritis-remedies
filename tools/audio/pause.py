import json,re,subprocess,sys
import difflib
NUM={'one':'1','two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7','eight':'8'}
def norm(s):
    w=re.sub(r'[^a-z0-9 ]',' ',s.lower().replace('’','').replace("'",'')).split()
    return [NUM.get(x,x) for x in w]
H=json.load(open('heads_free.json'))
def run(name,mp3):
    segs=json.load(open(mp3+'.json')); heads=H[name]; cuts=[]; si=0
    for h,gap in heads:
        hw=norm(h)[:3]; found=None
        for j in range(si,len(segs)):
            sw=norm(segs[j][2])
            # heading words appear at start of segment, or segment begins mid and contains them
            txt=' '.join(sw); key=' '.join(hw)
            def tok(a,b): return a==b or (not a.isdigit() and not b.isdigit() and difflib.SequenceMatcher(None,a,b).ratio()>=0.7)
            if len(sw)>=len(hw) and all(tok(a,b) for a,b in zip(sw,hw)):
                found=j;break
        if found is None: print('MISS',name,h); continue
        si=found+1
        st=segs[found][0]; prev_end=segs[found-1][1] if found>0 else 0
        if st<1: continue
        cut=max(prev_end,st-0.25) if prev_end<st else st-0.1
        cuts.append((round(cut,2),gap))
    # build filter: split at cuts, insert silence
    parts=[];last=0
    for c,g in cuts:
        parts.append(('a',last,c)); parts.append(('s',g)); last=c
    parts.append(('a',last,None))
    fc=[];labels=[]
    for i,p in enumerate(parts):
        if p[0]=='a':
            end=f':end={p[2]}' if p[2] else ''
            fc.append(f'[0:a]atrim=start={p[1]}{end},asetpts=PTS-STARTPTS[p{i}]')
        else:
            fc.append(f'anullsrc=r=44100:cl=mono,atrim=duration={p[1]}[p{i}]')
        labels.append(f'[p{i}]')
    fc.append(''.join(labels)+f'concat=n={len(parts)}:v=0:a=1[out]')
    open('fc.txt','w').write(';'.join(fc))
    out=mp3.replace('.mp3','-paused.mp3')
    subprocess.run(['ffmpeg','-v','error','-y','-i',mp3,'-filter_complex_script','fc.txt','-map','[out]','-ac','1','-ar','44100','-b:a','96k',out],check=True)
    d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip()
    print(name,len(cuts),'cuts',d)
for name,mp3 in [('habits','habits-arthur.mp3'),('notbuy','notbuy-arthur.mp3'),('parent','parent-arthur.mp3')]: run(name,mp3)
