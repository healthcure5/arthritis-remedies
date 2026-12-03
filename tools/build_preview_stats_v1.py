"""Builds preview-stats.html (hidden, noindex) from index.html with the
"watch the hinge" section: a looping video with joint pinpoints that follow
the man, plus three CDC stats drawn as small charts. Safe to re-run."""
import json, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
track = json.loads((root / "tools" / "hinge_track_v1.json").read_text())

SECTION = r'''<section class="hw" id="research" aria-labelledby="hw-h"><div class="w hw-grid">
<div class="hw-head">
<p class="hw-eye">What the research says</p>
<h2 id="hw-h">Moving a little each day can ease arthritis pain by about 40%.</h2>
</div>
<figure class="hw-stage">
<div class="hw-frame" data-crop="18,92,8,100" data-crop-sm="30,90,10,98">
<video class="hw-vid" muted playsinline preload="none" poster="/images/stretch-reach-poster.webp" aria-hidden="true" tabindex="-1" data-hd="https://videos.pexels.com/video-files/6974977/6974977-hd_1366_720_25fps.mp4" data-sd="https://videos.pexels.com/video-files/6974977/6974977-sd_960_506_25fps.mp4"></video>
<svg class="hw-ov" viewBox="0 0 1366 720" aria-hidden="true">
<path class="hw-wedge" d=""/>
<polyline class="hw-bone" points=""/>
<polyline class="hw-bone hw-arm" points=""/>
<g class="hw-dots"></g>
<g class="hw-tag hw-tag-hip"><rect rx="22" width="250" height="96"/><text class="hw-tl" x="24" y="38">Hip hinge</text><text class="hw-tv" x="24" y="80">62°</text></g>
<g class="hw-tag hw-tag-sh"><rect rx="22" width="200" height="58"/><text class="hw-tl hw-tl2" x="24" y="39">Shoulder</text></g>
</svg>
<div class="hw-chip"><span class="hw-live" aria-hidden="true"></span>Seated forward reach<span class="hw-prog" aria-hidden="true"><i></i></span></div>
<button class="hw-pause" type="button" aria-label="Pause the video" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/><path class="i-play" d="M8 5l11 7-11 7z"/></svg></button>
</div>
<figcaption>An example of one slow, gentle stretch. The dots follow the joints it works: shoulder, hip and knee. Video from Pexels.</figcaption>
</figure>
<div class="hw-stats">
<div class="hw-row">
<div class="hw-viz hw-people" aria-hidden="true">PEOPLE</div>
<div><p class="hw-big"><span class="hw-count" data-to="21.3" data-dec="1">21.3</span><span class="hw-u">%</span></p>
<p class="hw-txt">of US adults, about 1 in 5, have been told by a doctor they have arthritis. You're far from the only one.</p></div>
</div>
<div class="hw-row">
<div class="hw-viz hw-bar" aria-hidden="true"><i style="--w:40%"></i></div>
<div><p class="hw-big"><span class="hw-pre">about </span><span class="hw-count" data-to="40">40</span><span class="hw-u">%</span></p>
<p class="hw-txt">less pain and better movement. That's what the CDC says adults with arthritis can get from staying physically active.</p></div>
</div>
<div class="hw-row">
<div class="hw-viz hw-cup" aria-hidden="true"><svg viewBox="0 0 48 48"><path d="M10 16h22v14a9 9 0 0 1-9 9h-4a9 9 0 0 1-9-9z"/><path d="M32 20h3a5 5 0 0 1 0 10h-3"/><path class="st" d="M16 6c0 3 3 3 3 6M23 6c0 3 3 3 3 6"/></svg></div>
<div><p class="hw-big"><span class="hw-pre">nearly </span><span class="hw-count" data-to="26">26</span><span class="hw-u"> million</span></p>
<p class="hw-txt">US adults have trouble with everyday things because of arthritis, like holding a cup or lifting a grocery bag.</p></div>
</div>
<p class="hw-note">Hinge Care turns that research into gentle moves you can do sitting down, each morning, at your own pace. <a href="/course-info.html">See how the Program works</a></p>
<p class="hw-src">Sources: CDC <a href="https://www.cdc.gov/nchs/fastats/arthritis.htm" rel="noopener" target="_blank">FastStats, 2024</a>, CDC <a href="https://www.cdc.gov/arthritis/communications/features/arthritis-exercise.html" rel="noopener" target="_blank">Exercise to ease arthritis pain</a>, CDC <a href="https://www.cdc.gov/arthritis/communications/features/arthritis-awareness.html" rel="noopener" target="_blank">Arthritis awareness</a>.</p>
</div>
</div></section>
'''

PERSON = '<svg viewBox="0 0 24 40"><circle cx="12" cy="7" r="6"/><path d="M2 40V24a10 10 0 0 1 20 0v16z"/></svg>'
SECTION = SECTION.replace("PEOPLE", "".join(f'<span style="--i:{i}">{PERSON}</span>' for i in range(5)))

CSS = '''<style>
.hw{background:#0C2B30;color:#fff;padding:104px 0;position:relative;overflow:hidden}
.hw::before{content:"";position:absolute;width:900px;height:900px;left:-300px;top:-380px;border-radius:50%;background:radial-gradient(circle,rgba(127,224,232,.13),rgba(127,224,232,0) 62%);pointer-events:none}
.hw-grid{position:relative;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);grid-template-areas:"head head" "stage stats";column-gap:56px;row-gap:40px;align-items:start}
.hw-head{grid-area:head;max-width:860px}
.hw-eye{color:#9FDDE3;font-weight:600;font-size:17px;margin:0 0 12px}
.hw h2{color:#fff!important;font-size:clamp(30px,3.8vw,48px);line-height:1.12;margin:0;letter-spacing:-.02em}
.hw-stage{grid-area:stage;margin:0;position:sticky;top:96px}
.hw-frame{position:relative;overflow:hidden;border-radius:22px;background:#08201f;aspect-ratio:1011/662;box-shadow:0 30px 80px rgba(0,0,0,.35)}
.hw-vid,.hw-ov{position:absolute;left:0;top:0;width:100%;height:100%}
.hw-vid{object-fit:fill}
.hw-frame .hw-vid,.hw-frame .hw-ov{max-width:none!important;max-height:none!important;border-radius:0!important}
.hw-frame::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,43,48,.28),rgba(12,43,48,0) 26%,rgba(12,43,48,0) 70%,rgba(12,43,48,.45));pointer-events:none}
.hw-ov{z-index:1;overflow:visible}
.hw-bone{fill:none;stroke:rgba(255,255,255,.85);stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round;vector-effect:non-scaling-stroke}
.hw-arm{stroke:rgba(159,224,230,.9)}
.hw-wedge{fill:rgba(127,224,232,.22);stroke:#9FE0E6;stroke-width:2;vector-effect:non-scaling-stroke}
.hw-dots circle{fill:#fff;stroke:#0C2B30;stroke-width:3;vector-effect:non-scaling-stroke}
.hw-dots .ring{fill:none;stroke:#9FE0E6;stroke-width:2;transform-box:fill-box;transform-origin:center;animation:hwpulse 2.4s ease-out infinite}
.hw-dots .ring.d2{animation-delay:1.2s}
@keyframes hwpulse{from{opacity:.9;transform:scale(1)}to{opacity:0;transform:scale(3.2)}}
.hw-tag rect{fill:rgba(8,32,35,.78);stroke:rgba(159,224,230,.5);stroke-width:1;vector-effect:non-scaling-stroke}
.hw-tl{fill:#BFE6EA;font:600 26px "Plus Jakarta Sans",Inter,sans-serif}
.hw-tl2{fill:#fff;font-size:28px}
.hw-tv{fill:#fff;font:800 40px "Plus Jakarta Sans",Inter,sans-serif;font-variant-numeric:tabular-nums}
.hw-chip{position:absolute;z-index:2;left:18px;top:18px;display:flex;align-items:center;gap:10px;padding:10px 16px 10px 14px;border-radius:999px;background:rgba(8,32,35,.72);border:1px solid rgba(159,224,230,.35);font:600 16px "Plus Jakarta Sans",Inter,sans-serif;color:#fff;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.hw-live{width:9px;height:9px;border-radius:50%;background:#7FE0E8;box-shadow:0 0 0 0 rgba(127,224,232,.7);animation:hwlive 2s infinite}
@keyframes hwlive{70%{box-shadow:0 0 0 9px rgba(127,224,232,0)}100%{box-shadow:0 0 0 0 rgba(127,224,232,0)}}
.hw-prog{width:54px;height:4px;border-radius:4px;background:rgba(255,255,255,.18);overflow:hidden;margin-left:4px}
.hw-prog i{display:block;height:100%;width:0;background:#9FE0E6;border-radius:4px}
.hw-pause{position:absolute;z-index:2;right:16px;bottom:16px;width:48px;height:48px;border-radius:50%;border:1px solid rgba(255,255,255,.4);background:rgba(8,32,35,.65);color:#fff;display:grid;place-items:center;cursor:pointer;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.hw-pause svg{width:20px;height:20px;fill:currentColor}
.hw-pause .i-play,.hw-pause[aria-pressed="true"] .i-pause{display:none}
.hw-pause[aria-pressed="true"] .i-play{display:block}
.hw-pause:focus-visible{outline:3px solid #9FE0E6;outline-offset:3px}
.hw-stage figcaption{margin-top:14px;font-size:16px;line-height:1.5;color:#BFDCDF}
.hw-stats{grid-area:stats}
.hw-row{display:grid;grid-template-columns:96px 1fr;gap:22px;align-items:start;padding:26px 0;border-top:1px solid rgba(255,255,255,.14)}
.hw-row:first-child{border-top:0;padding-top:4px}
.hw-big{margin:0;font:800 clamp(44px,4.6vw,60px)/1 "Plus Jakarta Sans",Inter,sans-serif;letter-spacing:-.03em;font-variant-numeric:tabular-nums;white-space:nowrap;color:#fff}
.hw-pre{font-size:.36em;font-weight:600;letter-spacing:0;color:#BFE6EA;margin-right:4px;vertical-align:.5em}
.hw-u{font-size:.5em;font-weight:700;color:#CFEDEF;margin-left:2px}
.hw-txt{margin:10px 0 0;font-size:18px;line-height:1.55;color:#DCEEEF}
.hw-viz{padding-top:6px}
.hw-people{display:grid;grid-template-columns:repeat(5,1fr);gap:3px}
.hw-people svg{display:block;width:100%;fill:rgba(255,255,255,.2)}
.hw-people span:first-child svg{fill:#9FE0E6}
.hw-bar{height:56px;border-radius:10px;background:rgba(255,255,255,.1);position:relative;overflow:hidden;margin-top:4px}
.hw-bar i{position:absolute;left:0;bottom:0;width:100%;height:var(--w);background:linear-gradient(0deg,#5FC9D3,#9FE0E6);border-radius:0 0 10px 10px}
.hw-cup svg{width:56px;height:56px;fill:none;stroke:#9FE0E6;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.hw-note{margin:8px 0 0;padding-top:24px;border-top:1px solid rgba(255,255,255,.14);font-size:19px;line-height:1.55;color:#fff}
.hw-note a{color:#9FE0E6;font-weight:700;text-underline-offset:4px;white-space:nowrap}
.hw-src{margin:16px 0 0;font-size:15px;line-height:1.5;color:#A9CDD1}
.hw-src a{color:#DCEEEF;text-underline-offset:3px}
.hw a:focus-visible{outline:3px solid #9FE0E6;outline-offset:2px;border-radius:3px}
.js .hw .hw-people span{opacity:0;transform:translateY(8px);transition:opacity .5s ease,transform .6s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--i)*90ms)}
.js .hw.on .hw-people span{opacity:1;transform:none}
.js .hw .hw-people span:first-child svg{fill:rgba(255,255,255,.2);transition:fill .6s ease .7s}
.js .hw.on .hw-people span:first-child svg{fill:#9FE0E6}
.js .hw .hw-bar i{height:0}
.js .hw.on .hw-bar i{height:var(--w);transition:height 1.8s cubic-bezier(.16,1,.3,1) .3s}
.js .hw .hw-cup .st{stroke-dasharray:12;stroke-dashoffset:12}
.js .hw.on .hw-cup .st{stroke-dashoffset:0;transition:stroke-dashoffset 1.4s ease .5s}
@media (max-width:900px){
.hw{padding:64px 0}
.hw-stage{position:relative;top:0}
.hw-grid{grid-template-columns:1fr;grid-template-areas:"head" "stage" "stats";row-gap:28px}
.hw-frame{aspect-ratio:792/634;border-radius:18px}
.hw-chip{font-size:14px;left:12px;top:12px;padding:8px 12px}
.hw-row{grid-template-columns:72px 1fr;gap:16px}
.hw-txt{font-size:17px}
}
@media (prefers-reduced-motion:reduce){
.hw-dots .ring,.hw-live{animation:none}
.js .hw .hw-people span{opacity:1;transform:none;transition:none}
.js .hw .hw-people span:first-child svg{fill:#9FE0E6;transition:none}
.js .hw .hw-bar i{height:var(--w);transition:none}
.js .hw .hw-cup .st{stroke-dashoffset:0;transition:none}
}
</style>
'''

JS = '''<script>(function(){
var sec=document.querySelector('.hw');if(!sec)return;
var T=TRACK,R=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var frame=sec.querySelector('.hw-frame'),v=sec.querySelector('.hw-vid'),ov=sec.querySelector('.hw-ov');
var bone=ov.querySelector('.hw-bone:not(.hw-arm)'),arm=ov.querySelector('.hw-arm'),wedge=ov.querySelector('.hw-wedge'),dots=ov.querySelector('.hw-dots');
var tagH=ov.querySelector('.hw-tag-hip'),tagHv=tagH.querySelector('.hw-tv'),tagS=ov.querySelector('.hw-tag-sh');
var prog=sec.querySelector('.hw-prog i'),btn=sec.querySelector('.hw-pause');
var NS='http://www.w3.org/2000/svg',VW=1366,VH=720,T0=T.t0,DT=T.dt,N=T.f.length,TEND=T0+DT*(N-1);
var J=[],RING=[];
[0,1,2,3,4,5].forEach(function(i){var c=document.createElementNS(NS,'circle');c.setAttribute('r',i==3||i==0?11:8);dots.appendChild(c);J.push(c)});
[0,3].forEach(function(j){['','d2'].forEach(function(k){var r=document.createElementNS(NS,'circle');r.setAttribute('r',11);r.setAttribute('class','ring '+k);dots.insertBefore(r,dots.firstChild);RING.push([r,j])})});
function cr(p0,p1,p2,p3,t){var t2=t*t,t3=t2*t;return .5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t2+(-p0+3*p1-3*p2+p3)*t3)}
function pose(t){var u=Math.min(Math.max((t-T0)/DT,0),N-1.0001),i=Math.floor(u),f=u-i,out=[];for(var k=0;k<12;k++){var a=T.f[Math.max(i-1,0)][k],b=T.f[i][k],c=T.f[Math.min(i+1,N-1)][k],d=T.f[Math.min(i+2,N-1)][k];out.push(cr(a,b,c,d,f))}var P=[];for(var j=0;j<6;j++)P.push([out[2*j]/100*VW,out[2*j+1]/100*VH]);return P}
function draw(t){var P=pose(t),S=P[0],E=P[1],W=P[2],H=P[3],K=P[4],A=P[5];
bone.setAttribute('points',[S,H,K,A].map(function(p){return p[0].toFixed(1)+','+p[1].toFixed(1)}).join(' '));
arm.setAttribute('points',[S,E,W].map(function(p){return p[0].toFixed(1)+','+p[1].toFixed(1)}).join(' '));
J.forEach(function(c,i){c.setAttribute('cx',P[i][0].toFixed(1));c.setAttribute('cy',P[i][1].toFixed(1))});
RING.forEach(function(r){r[0].setAttribute('cx',P[r[1]][0].toFixed(1));r[0].setAttribute('cy',P[r[1]][1].toFixed(1))});
var a1=Math.atan2(S[1]-H[1],S[0]-H[0]),a2=Math.atan2(K[1]-H[1],K[0]-H[0]),rr=70;
var ang=Math.abs(a1-a2);if(ang>Math.PI)ang=2*Math.PI-ang;
var x1=H[0]+rr*Math.cos(a1),y1=H[1]+rr*Math.sin(a1),x2=H[0]+rr*Math.cos(a2),y2=H[1]+rr*Math.sin(a2);
wedge.setAttribute('d','M'+H[0].toFixed(1)+','+H[1].toFixed(1)+' L'+x1.toFixed(1)+','+y1.toFixed(1)+' A'+rr+','+rr+' 0 0 0 '+x2.toFixed(1)+','+y2.toFixed(1)+' Z');
tagHv.textContent=Math.round(ang*180/Math.PI)+'\\u00b0';
tagH.setAttribute('transform','translate('+Math.max(H[0]-40-250*TK,crop[0]/100*VW+14).toFixed(1)+','+(H[1]+30).toFixed(1)+') scale('+TK+')');
var mx=crop[1]/100*VW-200*TK-14,sx=Math.min(S[0]+28,mx),sy=S[1]-22-58*TK;if(sx<S[0]+28)sy=S[1]-34-58*TK;tagS.setAttribute('transform','translate('+sx.toFixed(1)+','+sy.toFixed(1)+') scale('+TK+')');
if(prog)prog.style.width=((t-T0)/(TEND-T0)*100).toFixed(1)+'%'}
var crop=[18,92,8,100],TK=1;
function layout(){var small=innerWidth<=900,c=(frame.getAttribute(small?'data-crop-sm':'data-crop')).split(',').map(Number);crop=c;
var w=frame.clientWidth;TK=w<520?1.55:1;var sc=w/((c[1]-c[0])/100*VW),bw=VW*sc,bh=VH*sc;
[v,ov].forEach(function(el){el.style.width=bw+'px';el.style.height=bh+'px';el.style.left=(-c[0]/100*bw)+'px';el.style.top=(-c[2]/100*bh)+'px'})}
layout();addEventListener('resize',layout);
draw(T0);
var userPaused=false,visible=false,loaded=false,raf=0;
function tick(){if(v.currentTime>=TEND-0.04||v.currentTime<T0-0.2){v.currentTime=T0}draw(v.currentTime);raf=requestAnimationFrame(tick)}
function load(){if(loaded)return;loaded=true;v.src=(innerWidth>1200&&devicePixelRatio>1.5&&!(navigator.connection&&navigator.connection.saveData))?v.dataset.hd:v.dataset.sd;v.preload='auto';v.addEventListener('loadedmetadata',function(){v.currentTime=T0},{once:true});}
function play(){if(R||userPaused||!visible)return;load();var p=v.play();if(p&&p.catch)p.catch(function(){});cancelAnimationFrame(raf);raf=requestAnimationFrame(tick)}
function stop(){v.pause();cancelAnimationFrame(raf)}
btn.addEventListener('click',function(){userPaused=!userPaused;btn.setAttribute('aria-pressed',userPaused);btn.setAttribute('aria-label',userPaused?'Play the video':'Pause the video');if(userPaused){stop();sec.classList.add('paused')}else{sec.classList.remove('paused');play()}});
if(R){userPaused=true;btn.setAttribute('aria-pressed','true');btn.setAttribute('aria-label','Play the video');load();sec.classList.add('paused')}
var nums=sec.querySelectorAll('.hw-count');
function count(){sec.classList.add('on');if(R)return;nums.forEach(function(el,i){var to=parseFloat(el.dataset.to),d=+(el.dataset.dec||0),dur=1900,t0=null;el.textContent=(0).toFixed(d);function st(t){if(!t0)t0=t+i*160;var k=Math.min(Math.max((t-t0)/dur,0),1),e=1-Math.pow(1-k,4);el.textContent=(to*e).toFixed(d);if(k<1)requestAnimationFrame(st)}requestAnimationFrame(st)})}
if(!('IntersectionObserver' in window)){visible=true;count();play();return}
var counted=false;
if(!R)new IntersectionObserver(function(es,o){if(es[0].isIntersecting){load();o.disconnect()}},{rootMargin:'800px 0px'}).observe(frame);
new IntersectionObserver(function(es){es.forEach(function(e){if(e.target===frame){visible=e.isIntersecting;visible?play():stop()}else if(e.isIntersecting&&!counted){counted=true;count()}})},{threshold:.25}).observe(frame);
var io2=new IntersectionObserver(function(es){if(es[0].isIntersecting&&!counted){counted=true;count();io2.disconnect()}},{threshold:.3});io2.observe(sec.querySelector('.hw-stats'));
})();</script>
'''.replace("TRACK", json.dumps(track, separators=(",", ":")))

s = (root / "index.html").read_text()
marker = '<section class="s sources">'
assert s.count(marker) == 1
p = s.replace(marker, SECTION + marker)
p = p.replace("</head>", CSS + "</head>", 1)
p = p.replace("</body>", JS + "</body>", 1)
p = re.sub(r'<meta name="robots"[^>]*>', "", p)
p = p.replace("<head>", '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
p = re.sub(r'<link rel="canonical"[^>]*>', "", p)
(root / "preview-stats.html").write_text(p)
print("built", len(p))
