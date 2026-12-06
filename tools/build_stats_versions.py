"""Builds three hidden (noindex) versions of the home page research section
to compare: preview-stats-a.html (bold, dark), -b (bright, airy), -c (warm,
soft). Same four sourced stats and small moving charts in each. Safe to re-run."""
import re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent

VIDS = {
    "laugh": dict(src="https://videos.pexels.com/video-files/6970139/6970139-sd_960_540_30fps.mp4",
                  poster="/images/couple-stretch-poster.webp",
                  cap="Two friends loosening up their shoulders together. Video from Pexels."),
    "partner": dict(src="https://videos.pexels.com/video-files/8171289/8171289-hd_1280_720_25fps.mp4",
                    poster="/images/partner-stretch-poster.webp",
                    cap="A slow seated stretch, done together. Video from Pexels."),
}

PERSON = '<svg viewBox="0 0 24 40"><circle cx="12" cy="7" r="6"/><path d="M2 40V24a10 10 0 0 1 20 0v16z"/></svg>'
PEOPLE = "".join(f'<span style="--i:{i}">{PERSON}</span>' for i in range(5))
DOTS = "".join(f'<i style="--i:{i}"{" class=on" if i < 39 else ""}></i>' for i in range(100))

STATS = f'''<div class="rs-stat">
<div class="rs-viz rs-years" aria-hidden="true"><span style="--h:26%"><b></b><em>1990</em></span><span style="--h:60%"><b></b><em>2020</em></span><span class="proj" style="--h:100%"><b></b><em>2050</em></span></div>
<div class="rs-body"><p class="rs-big"><span class="rs-count" data-to="595">595</span><span class="rs-u"> million</span></p>
<p class="rs-txt">people around the world had osteoarthritis in 2020, the most common kind. Researchers expect close to 1 billion by 2050.</p></div>
</div>
<div class="rs-stat">
<div class="rs-viz rs-people" aria-hidden="true">{PEOPLE}</div>
<div class="rs-body"><p class="rs-big"><span class="rs-count" data-to="21.3" data-dec="1">21.3</span><span class="rs-u">%</span></p>
<p class="rs-txt">of US adults, about 1 in 5, have been told by a doctor they have arthritis. You're far from the only one.</p></div>
</div>
<div class="rs-stat">
<div class="rs-viz rs-dots" aria-hidden="true">{DOTS}</div>
<div class="rs-body"><p class="rs-big"><span class="rs-count" data-to="39">39</span><span class="rs-u">%</span></p>
<p class="rs-txt">of 7,603 people with knee arthritis had a clear drop in pain a year after an 8-week exercise and education program. Among similar people who didn't take part, it was 27%.</p></div>
</div>
<div class="rs-stat">
<div class="rs-viz rs-bar" aria-hidden="true"><i style="--w:40%"></i></div>
<div class="rs-body"><p class="rs-big"><span class="rs-pre">about </span><span class="rs-count" data-to="40">40</span><span class="rs-u">%</span></p>
<p class="rs-txt">less pain and better movement. That's what the CDC says adults with arthritis can get from staying physically active.</p></div>
</div>'''

NOTE = '''<p class="rs-note">Hinge Care turns that research into gentle moves you can do sitting down, each morning, at your own pace. <a href="/course-info.html">See how the Program works</a></p>
<p class="rs-src">Sources: GBD 2021 Osteoarthritis Collaborators, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10477960/" rel="noopener" target="_blank">The Lancet Rheumatology, 2023</a>. CDC <a href="https://www.cdc.gov/nchs/fastats/arthritis.htm" rel="noopener" target="_blank">FastStats, 2024</a>. GLA:D registry study, <a href="https://www.mdpi.com/2077-0383/14/10/3406" rel="noopener" target="_blank">Journal of Clinical Medicine, 2025</a>. CDC <a href="https://www.cdc.gov/arthritis/communications/features/arthritis-exercise.html" rel="noopener" target="_blank">Exercise to ease arthritis pain</a>.</p>'''

HEAD = '''<p class="rs-eye">What the research says</p>
<h2 id="rs-h">Arthritis has no cure yet. Plenty of people still feel better.</h2>'''

PAUSE = '<button class="rs-pause" type="button" aria-label="Pause the video" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/><path class="i-play" d="M8 5l11 7-11 7z"/></svg></button>'


def video(key, cls=""):
    v = VIDS[key]
    return (f'<div class="rs-media {cls}"><video class="rs-vid" muted loop playsinline preload="none" '
            f'poster="{v["poster"]}" aria-hidden="true" tabindex="-1" data-src="{v["src"]}"></video>{PAUSE}</div>')


# Shared chart + motion CSS, driven by per-version colour variables.
BASE = '''
.rs{background:var(--bg);color:var(--ink);position:relative;overflow:hidden;overflow:clip}
.rs h2{color:var(--ink)!important;margin:0;letter-spacing:-.02em;line-height:1.1}
.rs-eye{color:var(--eye);font-weight:600;font-size:17px;margin:0 0 12px}
.rs-big{margin:0;font:800 clamp(44px,4.4vw,58px)/1 "Plus Jakarta Sans",Inter,sans-serif;letter-spacing:-.03em;font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--num)}
.rs-pre{font-size:.36em;font-weight:600;letter-spacing:0;color:var(--muted);margin-right:4px;vertical-align:.5em}
.rs-u{font-size:.5em;font-weight:700;color:var(--unit);margin-left:2px}
.rs-txt{margin:10px 0 0;font-size:18px;line-height:1.55;color:var(--text)}
.rs-viz{min-width:0;max-width:112px}
.rs-dots i,.rs-people span{min-width:0}
.rs-years{display:flex;align-items:flex-end;gap:7px;height:76px}
.rs-years span{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}
.rs-years b{display:block;width:100%;height:var(--h);background:var(--acc);border-radius:5px 5px 2px 2px}
.rs-years span:first-child b{opacity:.5}
.rs-years .proj b{background:repeating-linear-gradient(135deg,var(--acc) 0 4px,transparent 4px 8px);border:1px dashed var(--acc);opacity:.85}
.rs-years em{font:600 11px Inter,sans-serif;font-style:normal;color:var(--muted);margin-top:5px}
.rs-people{display:grid;grid-template-columns:repeat(5,1fr);gap:3px}
.rs-people svg{display:block;width:100%;fill:var(--track)}
.rs-people span:first-child svg{fill:var(--acc)}
.rs-dots{display:grid;grid-template-columns:repeat(10,1fr);gap:3px}
.rs-dots i{display:block;aspect-ratio:1;border-radius:50%;background:var(--track)}
.rs-dots i.on{background:var(--acc)}
.rs-bar{height:60px;border-radius:10px;background:var(--track);position:relative;overflow:hidden}
.rs-bar i{position:absolute;left:0;bottom:0;width:100%;height:var(--w);background:var(--acc);border-radius:0 0 10px 10px}
.rs-note{margin:0;font-size:19px;line-height:1.55;color:var(--ink)}
.rs-note a{color:var(--link);font-weight:700;text-underline-offset:4px;white-space:nowrap}
.rs-src{margin:14px 0 0;font-size:15px;line-height:1.55;color:var(--muted)}
.rs-src a{color:var(--text);text-underline-offset:3px}
.rs a:focus-visible,.rs-pause:focus-visible{outline:3px solid var(--acc);outline-offset:3px;border-radius:4px}
.rs-media{position:relative;overflow:hidden;background:#cfc8bd}
.rs-media .rs-vid{display:block;width:100%;height:100%;object-fit:cover;max-width:none!important;border-radius:0!important}
.rs-pause{position:absolute;z-index:3;right:16px;bottom:16px;width:48px;height:48px;border-radius:50%;border:1px solid rgba(255,255,255,.55);background:rgba(10,30,33,.55);color:#fff;display:grid;place-items:center;cursor:pointer;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.rs-pause svg{width:20px;height:20px;fill:currentColor}
.rs-pause .i-play,.rs-pause[aria-pressed="true"] .i-pause{display:none}
.rs-pause[aria-pressed="true"] .i-play{display:block}
.rs-cap{font-size:15px;line-height:1.5;color:var(--muted);margin:10px 0 0}
.js .rs .rs-years b{transform:scaleY(0);transform-origin:bottom;transition:transform 1.2s cubic-bezier(.16,1,.3,1)}
.js .rs .rs-years span:nth-child(2) b{transition-delay:.15s}.js .rs .rs-years span:nth-child(3) b{transition-delay:.3s}
.js .rs.on .rs-years b{transform:none}
.js .rs .rs-people span{opacity:0;transform:translateY(8px);transition:opacity .5s ease,transform .6s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--i)*90ms)}
.js .rs.on .rs-people span{opacity:1;transform:none}
.js .rs .rs-people span:first-child svg{fill:var(--track);transition:fill .6s ease .7s}
.js .rs.on .rs-people span:first-child svg{fill:var(--acc)}
.js .rs .rs-dots i.on{background:var(--track);transition:background .3s ease;transition-delay:calc(var(--i)*22ms + .3s)}
.js .rs.on .rs-dots i.on{background:var(--acc)}
.js .rs .rs-bar i{height:0}
.js .rs.on .rs-bar i{height:var(--w);transition:height 1.8s cubic-bezier(.16,1,.3,1) .3s}
@media (prefers-reduced-motion:reduce){
.js .rs .rs-years b,.js .rs .rs-people span{transform:none;opacity:1;transition:none}
.js .rs .rs-people span:first-child svg{fill:var(--acc);transition:none}
.js .rs .rs-dots i.on{background:var(--acc);transition:none}
.js .rs .rs-bar i{height:var(--w);transition:none}
}
'''

VERSIONS = {}

# A: bold and dark. Video fills the right side of the band edge to edge.
VERSIONS["a"] = dict(
    html=f'''<section class="rs rs-a" aria-labelledby="rs-h">
{video("laugh", "rs-bleed")}
<div class="w rs-a-in">
<div class="rs-a-head">{HEAD}</div>
<div class="rs-a-grid">{STATS}</div>
<div class="rs-a-foot">{NOTE}<p class="rs-cap">{VIDS["laugh"]["cap"]}</p></div>
</div>
</section>''',
    css='''
.rs-a{--bg:#0B2629;--ink:#fff;--eye:#9FDDE3;--num:#fff;--unit:#CFEDEF;--muted:#A9CDD1;--text:#DCEEEF;--acc:#8FDCE3;--track:rgba(255,255,255,.17);--link:#9FE0E6;padding:0 0 110px}
.rs-a .rs-bleed{position:relative;width:100%;height:min(78vh,720px);min-height:440px;background:#0B2629}
.rs-a .rs-bleed .rs-vid{object-position:50% 30%}
.rs-a .rs-bleed::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,38,41,.15) 0%,rgba(11,38,41,0) 35%,rgba(11,38,41,.55) 70%,#0B2629 100%);pointer-events:none}
.rs-a .rs-pause{top:96px;bottom:auto}
.rs-a-in{position:relative;z-index:2;margin-top:-220px}
.rs-a-head{max-width:760px}
.rs-a h2{font-size:clamp(34px,4.6vw,60px);text-shadow:0 2px 30px rgba(0,0,0,.35)}
.rs-a-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:44px}
.rs-a .rs-stat{background:rgba(16,50,54,.78);border:1px solid rgba(159,224,230,.22);border-radius:20px;padding:24px;-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.rs-a .rs-viz{width:104px;margin-bottom:18px}
.rs-a .rs-big{font-size:clamp(40px,3.6vw,52px)}
.rs-a .rs-txt{font-size:16px}
.rs-a-foot{max-width:720px;margin-top:40px}
@media (max-width:1000px){.rs-a-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){
.rs-a{padding:0 0 64px}
.rs-a .rs-bleed{height:auto;min-height:0;aspect-ratio:4/3}
.rs-a .rs-pause{top:auto;bottom:16px}
.rs-a-in{margin-top:-40px}
.rs-a-grid{grid-template-columns:1fr;gap:14px;margin-top:28px}
.rs-a .rs-stat{display:grid;grid-template-columns:96px 1fr;gap:16px;padding:20px}
.rs-a .rs-viz{width:auto;margin:6px 0 0}
}
''')

# B: bright and airy. Centered headline, wide video band, four stats in a row.
VERSIONS["b"] = dict(
    html=f'''<section class="rs rs-b" aria-labelledby="rs-h">
<div class="w">
<div class="rs-b-head">{HEAD}</div>
{video("partner", "rs-band")}
<p class="rs-cap rs-b-cap">{VIDS["partner"]["cap"]}</p>
<div class="rs-b-grid">{STATS}</div>
<div class="rs-b-foot">{NOTE}</div>
</div>
</section>''',
    css='''
.rs-b{--bg:#FFFFFF;--ink:#0E2A2E;--eye:#17575F;--num:#0E2A2E;--unit:#17575F;--muted:#58706F;--text:#334B4D;--acc:#17575F;--track:#E3ECEC;--link:#17575F;padding:110px 0;border-top:1px solid #E6EEEE}
.rs-b-head{text-align:center;max-width:820px;margin:0 auto}
.rs-b h2{font-size:clamp(34px,4.4vw,56px)}
.rs-b .rs-band{margin-top:48px;aspect-ratio:21/9;border-radius:28px}
.rs-b .rs-band .rs-vid{object-position:50% 45%}
.rs-b .rs-b-cap{text-align:center;max-width:none;margin-left:auto;margin-right:auto}
.rs-b-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:40px;margin-top:56px}
.rs-b .rs-viz{height:80px;display:flex;align-items:flex-end;margin-bottom:20px}
.rs-b .rs-viz.rs-people,.rs-b .rs-viz.rs-dots{display:grid;width:110px}
.rs-b .rs-viz.rs-dots{height:auto;min-height:80px;align-content:end}
.rs-b .rs-viz.rs-bar{width:110px}
.rs-b .rs-years{width:110px}
.rs-b .rs-txt{font-size:17px}
.rs-b-foot{max-width:760px;margin:56px auto 0;text-align:center;padding-top:32px;border-top:1px solid #E3ECEC}
@media (max-width:1000px){.rs-b-grid{grid-template-columns:repeat(2,1fr)}}
@media (max-width:640px){
.rs-b{padding:64px 0}
.rs-b .rs-band{aspect-ratio:4/3;border-radius:20px;margin-top:28px}
.rs-b-grid{grid-template-columns:1fr;gap:30px;margin-top:36px}
.rs-b .rs-stat{display:grid;grid-template-columns:96px 1fr;gap:16px}
.rs-b .rs-viz,.rs-b .rs-viz.rs-people,.rs-b .rs-viz.rs-dots,.rs-b .rs-viz.rs-bar,.rs-b .rs-years{width:auto;height:auto;min-height:0;margin:6px 0 0}
.rs-b .rs-years{height:64px}
.rs-b .rs-viz{align-self:start;align-content:start}
.rs-b-foot{text-align:left}
}
''')

# C: warm and soft. Cream band, tall rounded video on the right, stats as a calm list.
VERSIONS["c"] = dict(
    html=f'''<section class="rs rs-c" aria-labelledby="rs-h">
<div class="w rs-c-grid">
<div class="rs-c-text">
{HEAD}
<div class="rs-c-list">{STATS}</div>
{NOTE}
</div>
<figure class="rs-c-fig">{video("laugh", "rs-tall")}<figcaption class="rs-cap">{VIDS["laugh"]["cap"]}</figcaption></figure>
</div>
</section>''',
    css='''
.rs-c{--bg:#F5EFE6;--ink:#2B2620;--eye:#8A5A3C;--num:#1F4B50;--unit:#1F4B50;--muted:#7A6E62;--text:#4A4239;--acc:#2E7D80;--track:#E6DACB;--link:#1F6468;padding:110px 0}
.rs-c::before{content:"";position:absolute;right:-200px;top:-200px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(242,196,140,.35),rgba(242,196,140,0) 65%);pointer-events:none}
.rs-c-grid{position:relative;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:72px;align-items:start}
.rs-c h2{font-size:clamp(32px,3.8vw,48px)}
.rs-c-list{margin:36px 0 32px}
.rs-c .rs-stat{display:grid;grid-template-columns:100px 1fr;gap:24px;padding:24px 0;border-top:1px solid #E2D6C6}
.rs-c .rs-stat:last-child{border-bottom:1px solid #E2D6C6}
.rs-c .rs-viz{padding-top:6px}
.rs-c-fig{margin:0;position:sticky;top:110px}
.rs-c .rs-tall{aspect-ratio:1/1;border-radius:999px 999px 28px 28px;box-shadow:0 30px 60px rgba(90,60,30,.18)}
.rs-c .rs-tall .rs-vid{object-position:30% 0%}
@media (max-width:900px){
.rs-c{padding:64px 0}
.rs-c-grid{grid-template-columns:1fr;gap:28px}
.rs-c-fig{position:relative;top:0;order:-1;max-width:460px;width:100%;margin:0 auto}
.rs-c .rs-tall{border-radius:999px 999px 24px 24px}
.rs-c .rs-stat{grid-template-columns:96px 1fr;gap:16px}
.rs-c .rs-txt{font-size:17px}
}
''')

JS = '''<script>(function(){
var sec=document.querySelector('.rs');if(!sec)return;
var R=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var v=sec.querySelector('.rs-vid'),btn=sec.querySelector('.rs-pause'),media=sec.querySelector('.rs-media');
var userPaused=R,visible=false,loaded=false;
function load(){if(loaded)return;loaded=true;v.src=v.dataset.src;v.preload='auto'}
function play(){if(userPaused||!visible)return;load();var p=v.play();if(p&&p.catch)p.catch(function(){})}
if(R){btn.setAttribute('aria-pressed','true');btn.setAttribute('aria-label','Play the video')}
btn.addEventListener('click',function(){userPaused=!userPaused;btn.setAttribute('aria-pressed',userPaused);btn.setAttribute('aria-label',userPaused?'Play the video':'Pause the video');userPaused?v.pause():play()});
var nums=sec.querySelectorAll('.rs-count');
function count(){sec.classList.add('on');if(R)return;nums.forEach(function(el,i){var to=parseFloat(el.dataset.to),d=+(el.dataset.dec||0),dur=1900,t0=null;el.textContent=(0).toFixed(d);function st(t){if(!t0)t0=t+i*160;var k=Math.min(Math.max((t-t0)/dur,0),1),e=1-Math.pow(1-k,4);el.textContent=(to*e).toFixed(d);if(k<1)requestAnimationFrame(st)}requestAnimationFrame(st)})}
if(!('IntersectionObserver' in window)){visible=true;count();play();return}
if(!R)new IntersectionObserver(function(es,o){if(es[0].isIntersecting){load();o.disconnect()}},{rootMargin:'800px 0px'}).observe(media);
new IntersectionObserver(function(es){visible=es[0].isIntersecting;visible?play():v.pause()},{threshold:.25}).observe(media);
var first=sec.querySelector('.rs-stat');var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){count();io.disconnect()}},{threshold:.4});io.observe(first);
})();</script>
'''

src = (root / "index.html").read_text()
marker = '<section class="s sources">'
assert src.count(marker) == 1
for key, ver in VERSIONS.items():
    p = src.replace(marker, ver["html"] + "\n" + marker)
    p = p.replace("</head>", "<style>" + BASE + ver["css"] + "</style>\n</head>", 1)
    p = p.replace("</body>", JS + "</body>", 1)
    p = re.sub(r'<meta name="robots"[^>]*>', "", p)
    p = p.replace("<head>", '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
    p = re.sub(r'<link rel="canonical"[^>]*>', "", p)
    if __name__ == "__main__":
        (root / f"preview-stats-{key}.html").write_text(p)
        print("built", key, len(p))
