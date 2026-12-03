"""Builds preview-stats.html (hidden, noindex) from index.html with the
research section: a morning stretch video in an arch with light trails that
follow the hands, a step timeline, and four sourced stats drawn as small
charts. Safe to re-run. (First version: build_preview_stats_v1.py.)"""
import json, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
track = json.loads((root / "tools" / "morning_track.json").read_text())

PERSON = '<svg viewBox="0 0 24 40"><circle cx="12" cy="7" r="6"/><path d="M2 40V24a10 10 0 0 1 20 0v16z"/></svg>'
people = "".join(f'<span style="--i:{i}">{PERSON}</span>' for i in range(5))
dots = "".join(f'<i style="--i:{i}"{" class=on" if i < 39 else ""}></i>' for i in range(100))

SECTION = f'''<section class="hw" id="research" aria-labelledby="hw-h"><div class="w hw-grid">
<div class="hw-head">
<p class="hw-eye">What the research says</p>
<h2 id="hw-h">Arthritis has no cure yet. Plenty of people still feel better.</h2>
</div>
<figure class="hw-stage">
<div class="hw-arch">
<video class="hw-vid" muted playsinline preload="none" poster="/images/morning-stretch-poster.webp" aria-hidden="true" tabindex="-1" data-hd="https://videos.pexels.com/video-files/5983672/5983672-hd_1280_720_25fps.mp4" data-sd="https://videos.pexels.com/video-files/5983672/5983672-sd_960_540_25fps.mp4"></video>
<svg class="hw-ov" viewBox="0 0 1280 720" aria-hidden="true">
<defs><radialGradient id="hwOrb"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#DFF8FA" stop-opacity=".95"/><stop offset="1" stop-color="#7FE0E8" stop-opacity="0"/></radialGradient></defs>
<g class="hw-trail"></g><g class="hw-trail"></g>
<circle class="hw-orb" r="34" fill="url(#hwOrb)"/><circle class="hw-orb" r="34" fill="url(#hwOrb)"/>
</svg>
<button class="hw-pause" type="button" aria-label="Pause the video" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/><path class="i-play" d="M8 5l11 7-11 7z"/></svg></button>
</div>
<ol class="hw-steps" aria-label="The stretch, step by step">
<li style="--d:2.3"><span class="hw-sbar"><i></i></span>Reach up</li>
<li style="--d:3.1"><span class="hw-sbar"><i></i></span>Open wide</li>
<li style="--d:1.2"><span class="hw-sbar"><i></i></span>Come back up</li>
</ol>
<figcaption>A morning stretch you can do sitting on the edge of the bed. The light follows his hands. Video from Pexels.</figcaption>
</figure>
<div class="hw-stats">
<div class="hw-row">
<div class="hw-viz hw-years" aria-hidden="true"><span style="--h:26%"><b></b><em>1990</em></span><span style="--h:60%"><b></b><em>2020</em></span><span class="proj" style="--h:100%"><b></b><em>2050</em></span></div>
<div><p class="hw-big"><span class="hw-count" data-to="595">595</span><span class="hw-u"> million</span></p>
<p class="hw-txt">people around the world had osteoarthritis in 2020, the most common kind. Researchers expect close to 1 billion by 2050.</p></div>
</div>
<div class="hw-row">
<div class="hw-viz hw-people" aria-hidden="true">{people}</div>
<div><p class="hw-big"><span class="hw-count" data-to="21.3" data-dec="1">21.3</span><span class="hw-u">%</span></p>
<p class="hw-txt">of US adults, about 1 in 5, have been told by a doctor they have arthritis. You're far from the only one.</p></div>
</div>
<div class="hw-row">
<div class="hw-viz hw-dots" aria-hidden="true">{dots}</div>
<div><p class="hw-big"><span class="hw-count" data-to="39">39</span><span class="hw-u">%</span></p>
<p class="hw-txt">of 7,603 people with knee arthritis had a clear drop in pain a year after an 8-week exercise and education program. Among similar people who didn't take part, it was 27%.</p></div>
</div>
<div class="hw-row">
<div class="hw-viz hw-bar" aria-hidden="true"><i style="--w:40%"></i></div>
<div><p class="hw-big"><span class="hw-pre">about </span><span class="hw-count" data-to="40">40</span><span class="hw-u">%</span></p>
<p class="hw-txt">less pain and better movement. That's what the CDC says adults with arthritis can get from staying physically active.</p></div>
</div>
<p class="hw-note">Hinge Care turns that research into gentle moves you can do sitting down, each morning, at your own pace. <a href="/course-info.html">See how the Program works</a></p>
<p class="hw-src">Sources: GBD 2021 Osteoarthritis Collaborators, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10477960/" rel="noopener" target="_blank">The Lancet Rheumatology, 2023</a>. CDC <a href="https://www.cdc.gov/nchs/fastats/arthritis.htm" rel="noopener" target="_blank">FastStats, 2024</a>. GLA:D registry study, <a href="https://www.mdpi.com/2077-0383/14/10/3406" rel="noopener" target="_blank">Journal of Clinical Medicine, 2025</a>. CDC <a href="https://www.cdc.gov/arthritis/communications/features/arthritis-exercise.html" rel="noopener" target="_blank">Exercise to ease arthritis pain</a>.</p>
</div>
</div></section>
'''

CSS = '''<style>
.hw{background:#0C2B30;color:#fff;padding:104px 0;position:relative;overflow:hidden}
.hw::before{content:"";position:absolute;width:900px;height:900px;left:-280px;top:-360px;border-radius:50%;background:radial-gradient(circle,rgba(127,224,232,.13),rgba(127,224,232,0) 62%);pointer-events:none}
.hw-grid{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);grid-template-areas:"head head" "stage stats";column-gap:64px;row-gap:44px;align-items:start}
.hw-head{grid-area:head;max-width:860px}
.hw-eye{color:#9FDDE3;font-weight:600;font-size:17px;margin:0 0 12px}
.hw h2{color:#fff!important;font-size:clamp(30px,3.8vw,48px);line-height:1.12;margin:0;letter-spacing:-.02em}
.hw-stage{grid-area:stage;margin:0;position:sticky;top:96px}
.hw-arch{position:relative;overflow:hidden;aspect-ratio:768/720;border-radius:999px 999px 26px 26px;background:#d9d6d1;box-shadow:0 30px 80px rgba(0,0,0,.35);isolation:isolate}
.hw-arch .hw-vid,.hw-arch .hw-ov{position:absolute;left:0;top:0;max-width:none!important;max-height:none!important;border-radius:0!important}
.hw-vid{object-fit:fill}
.hw-arch::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,43,48,.18),rgba(12,43,48,0) 30%,rgba(12,43,48,0) 72%,rgba(12,43,48,.35));pointer-events:none;z-index:1}
.hw-ov{z-index:2;overflow:visible}
.hw-trail line{stroke:#BFF1F5;stroke-linecap:round;vector-effect:non-scaling-stroke}
.hw-orb{mix-blend-mode:screen}
.hw-pause{position:absolute;z-index:3;right:18px;bottom:18px;width:48px;height:48px;border-radius:50%;border:1px solid rgba(255,255,255,.5);background:rgba(8,32,35,.6);color:#fff;display:grid;place-items:center;cursor:pointer;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.hw-pause svg{width:20px;height:20px;fill:currentColor}
.hw-pause .i-play,.hw-pause[aria-pressed="true"] .i-pause{display:none}
.hw-pause[aria-pressed="true"] .i-play{display:block}
.hw-pause:focus-visible{outline:3px solid #9FE0E6;outline-offset:3px}
.hw-steps{list-style:none;margin:18px 0 0;padding:0;display:flex;gap:8px}
.hw-steps li{flex:var(--d) 1 0;font:600 15px "Plus Jakarta Sans",Inter,sans-serif;color:#9FC4C8;transition:color .3s}
.hw-steps li.now{color:#fff}
.hw-sbar{display:block;height:4px;border-radius:4px;background:rgba(255,255,255,.16);overflow:hidden;margin-bottom:9px}
.hw-sbar i{display:block;height:100%;width:0;background:#9FE0E6;border-radius:4px}
.hw-stage figcaption{margin-top:12px;font-size:16px;line-height:1.5;color:#BFDCDF}
.hw-stats{grid-area:stats}
.hw-row{display:grid;grid-template-columns:104px 1fr;gap:24px;align-items:start;padding:26px 0;border-top:1px solid rgba(255,255,255,.14)}
.hw-row:first-child{border-top:0;padding-top:4px}
.hw-big{margin:0;font:800 clamp(44px,4.6vw,60px)/1 "Plus Jakarta Sans",Inter,sans-serif;letter-spacing:-.03em;font-variant-numeric:tabular-nums;white-space:nowrap;color:#fff}
.hw-pre{font-size:.36em;font-weight:600;letter-spacing:0;color:#BFE6EA;margin-right:4px;vertical-align:.5em}
.hw-u{font-size:.5em;font-weight:700;color:#CFEDEF;margin-left:2px}
.hw-txt{margin:10px 0 0;font-size:18px;line-height:1.55;color:#DCEEEF}
.hw-viz{padding-top:6px}
.hw-years{display:flex;align-items:flex-end;gap:7px;height:78px}
.hw-years span{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}
.hw-years b{display:block;width:100%;height:var(--h);background:#9FE0E6;border-radius:5px 5px 2px 2px}
.hw-years span:first-child b{background:rgba(159,224,230,.45)}
.hw-years .proj b{background:repeating-linear-gradient(135deg,rgba(159,224,230,.55) 0 4px,rgba(159,224,230,.15) 4px 8px);border:1px dashed rgba(159,224,230,.8)}
.hw-years em{font:600 11px Inter,sans-serif;font-style:normal;color:#A9CDD1;margin-top:5px}
.hw-people{display:grid;grid-template-columns:repeat(5,1fr);gap:3px}
.hw-people svg{display:block;width:100%;fill:rgba(255,255,255,.2)}
.hw-people span:first-child svg{fill:#9FE0E6}
.hw-dots{display:grid;grid-template-columns:repeat(10,1fr);gap:3px}
.hw-dots i{display:block;aspect-ratio:1;border-radius:50%;background:rgba(255,255,255,.16)}
.hw-dots i.on{background:#9FE0E6}
.hw-bar{height:60px;border-radius:10px;background:rgba(255,255,255,.1);position:relative;overflow:hidden;margin-top:4px}
.hw-bar i{position:absolute;left:0;bottom:0;width:100%;height:var(--w);background:linear-gradient(0deg,#5FC9D3,#9FE0E6);border-radius:0 0 10px 10px}
.hw-note{margin:8px 0 0;padding-top:24px;border-top:1px solid rgba(255,255,255,.14);font-size:19px;line-height:1.55;color:#fff}
.hw-note a{color:#9FE0E6;font-weight:700;text-underline-offset:4px;white-space:nowrap}
.hw-src{margin:16px 0 0;font-size:15px;line-height:1.55;color:#A9CDD1}
.hw-src a{color:#DCEEEF;text-underline-offset:3px}
.hw a:focus-visible{outline:3px solid #9FE0E6;outline-offset:2px;border-radius:3px}
.js .hw .hw-years b{transform:scaleY(0);transform-origin:bottom;transition:transform 1.2s cubic-bezier(.16,1,.3,1)}
.js .hw .hw-years span:nth-child(2) b{transition-delay:.15s}.js .hw .hw-years span:nth-child(3) b{transition-delay:.3s}
.js .hw.on .hw-years b{transform:none}
.js .hw .hw-people span{opacity:0;transform:translateY(8px);transition:opacity .5s ease,transform .6s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--i)*90ms)}
.js .hw.on .hw-people span{opacity:1;transform:none}
.js .hw .hw-people span:first-child svg{fill:rgba(255,255,255,.2);transition:fill .6s ease .7s}
.js .hw.on .hw-people span:first-child svg{fill:#9FE0E6}
.js .hw .hw-dots i.on{background:rgba(255,255,255,.16);transition:background .3s ease;transition-delay:calc(var(--i)*22ms + .3s)}
.js .hw.on .hw-dots i.on{background:#9FE0E6}
.js .hw .hw-bar i{height:0}
.js .hw.on .hw-bar i{height:var(--w);transition:height 1.8s cubic-bezier(.16,1,.3,1) .3s}
@media (max-width:900px){
.hw{padding:64px 0}
.hw-grid{grid-template-columns:1fr;grid-template-areas:"head" "stage" "stats";row-gap:28px}
.hw-stage{position:relative;top:0;max-width:520px;width:100%;margin:0 auto}
.hw-row{grid-template-columns:80px 1fr;gap:16px}
.hw-txt{font-size:17px}
.hw-steps li{font-size:14px}
}
@media (prefers-reduced-motion:reduce){
.js .hw .hw-years b{transform:none;transition:none}
.js .hw .hw-people span{opacity:1;transform:none;transition:none}
.js .hw .hw-people span:first-child svg{fill:#9FE0E6;transition:none}
.js .hw .hw-dots i.on{background:#9FE0E6;transition:none}
.js .hw .hw-bar i{height:var(--w);transition:none}
}
</style>
'''

JS = '''<script>(function(){
var sec=document.querySelector('.hw');if(!sec)return;
var T=TRACK,R=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var arch=sec.querySelector('.hw-arch'),v=sec.querySelector('.hw-vid'),ov=sec.querySelector('.hw-ov');
var trails=ov.querySelectorAll('.hw-trail'),orbs=ov.querySelectorAll('.hw-orb'),btn=sec.querySelector('.hw-pause');
var steps=sec.querySelectorAll('.hw-steps li');
var NS='http://www.w3.org/2000/svg',VW=1280,VH=720,T0=T.t0,DT=T.dt,N=T.f.length,TEND=T0+DT*(N-1);
var CROP=[25,85,0,100],SEG=34,STEP=0.045,PH=[T0,4.3,7.4,TEND],SC=1;
var L=[[],[]];
[0,1].forEach(function(h){for(var k=0;k<SEG;k++){var ln=document.createElementNS(NS,'line');trails[h].appendChild(ln);L[h].push(ln)}});
function cr(p0,p1,p2,p3,t){var t2=t*t,t3=t2*t;return .5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t2+(-p0+3*p1-3*p2+p3)*t3)}
function hand(t,h){var u=Math.min(Math.max((t-T0)/DT,0),N-1.0001),i=Math.floor(u),f=u-i,o=h*2,F=T.f;
function g(k,c){return F[Math.min(Math.max(k,0),N-1)][o+c]}
return [cr(g(i-1,0),g(i,0),g(i+1,0),g(i+2,0),f)/100*VW,cr(g(i-1,1),g(i,1),g(i+1,1),g(i+2,1),f)/100*VH]}
function draw(t){[0,1].forEach(function(h){var prev=hand(t,h);orbs[h].setAttribute('cx',prev[0].toFixed(1));orbs[h].setAttribute('cy',prev[1].toFixed(1));
for(var k=0;k<SEG;k++){var tt=t-(k+1)*STEP,ln=L[h][k];if(tt<T0){ln.setAttribute('stroke-opacity','0');continue}var p=hand(tt,h),a=1-k/SEG;
ln.setAttribute('x1',prev[0].toFixed(1));ln.setAttribute('y1',prev[1].toFixed(1));ln.setAttribute('x2',p[0].toFixed(1));ln.setAttribute('y2',p[1].toFixed(1));
ln.setAttribute('stroke-opacity',(a*a*.95).toFixed(3));ln.setAttribute('stroke-width',(1+a*7*SC).toFixed(2));prev=p}});
for(var s=0;s<3;s++){var k=Math.min(Math.max((t-PH[s])/(PH[s+1]-PH[s]),0),1);steps[s].querySelector('i').style.width=(k*100).toFixed(1)+'%';steps[s].classList.toggle('now',t>=PH[s]&&t<PH[s+1])}}
function layout(){var w=arch.clientWidth,sc=w/((CROP[1]-CROP[0])/100*VW),bw=VW*sc,bh=VH*sc;SC=Math.max(.7,Math.min(1.3,w/520));
[v,ov].forEach(function(el){el.style.width=bw+'px';el.style.height=bh+'px';el.style.left=(-CROP[0]/100*bw)+'px';el.style.top=(-CROP[2]/100*bh)+'px'})}
layout();addEventListener('resize',layout);draw(T0+0.01);
var userPaused=false,visible=false,loaded=false,raf=0;
function tick(){if(v.currentTime>=TEND-0.04||v.currentTime<T0-0.2){v.currentTime=T0}draw(v.currentTime);raf=requestAnimationFrame(tick)}
function load(){if(loaded)return;loaded=true;v.src=(innerWidth>1200&&devicePixelRatio>1.5&&!(navigator.connection&&navigator.connection.saveData))?v.dataset.hd:v.dataset.sd;v.preload='auto';v.addEventListener('loadedmetadata',function(){v.currentTime=T0},{once:true})}
function play(){if(R||userPaused||!visible)return;load();var p=v.play();if(p&&p.catch)p.catch(function(){});cancelAnimationFrame(raf);raf=requestAnimationFrame(tick)}
function stop(){v.pause();cancelAnimationFrame(raf)}
btn.addEventListener('click',function(){userPaused=!userPaused;btn.setAttribute('aria-pressed',userPaused);btn.setAttribute('aria-label',userPaused?'Play the video':'Pause the video');if(userPaused){stop()}else{play()}});
if(R){userPaused=true;btn.setAttribute('aria-pressed','true');btn.setAttribute('aria-label','Play the video')}
var nums=sec.querySelectorAll('.hw-count');
function count(){sec.classList.add('on');if(R)return;nums.forEach(function(el,i){var to=parseFloat(el.dataset.to),d=+(el.dataset.dec||0),dur=1900,t0=null;el.textContent=(0).toFixed(d);function st(t){if(!t0)t0=t+i*160;var k=Math.min(Math.max((t-t0)/dur,0),1),e=1-Math.pow(1-k,4);el.textContent=(to*e).toFixed(d);if(k<1)requestAnimationFrame(st)}requestAnimationFrame(st)})}
if(!('IntersectionObserver' in window)){visible=true;count();play();return}
if(!R)new IntersectionObserver(function(es,o){if(es[0].isIntersecting){load();o.disconnect()}},{rootMargin:'800px 0px'}).observe(arch);
new IntersectionObserver(function(es){visible=es[0].isIntersecting;visible?play():stop()},{threshold:.25}).observe(arch);
var io2=new IntersectionObserver(function(es){if(es[0].isIntersecting){count();io2.disconnect()}},{threshold:.2});io2.observe(sec.querySelector('.hw-stats'));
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
