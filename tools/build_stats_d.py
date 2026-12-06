"""Builds preview-stats-d.html (hidden, noindex): version C's cream colours,
the first version's video (the man with joint pinpoints), and the newest
four stats as four cards in a row. Reuses the pieces from
build_preview_stats_v1.py and build_stats_versions.py. Safe to re-run."""
import re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
tools = root / "tools"


def load(name):
    code = (tools / name).read_text()
    code = code.split('src = (root / "index.html")')[0].split('s = (root / "index.html")')[0]
    ns = {"__file__": str(tools / name)}
    exec(code, ns)
    return ns


v1 = load("build_preview_stats_v1.py")
import json as _j
_old = _j.dumps(_j.loads((tools / "hinge_track_v1.json").read_text()), separators=(",", ":"))
_new = _j.dumps(_j.loads((tools / "hinge_track_v2.json").read_text()), separators=(",", ":"))
assert _old in v1["JS"]
_js = v1["JS"].replace(_old, _new).replace("VW=1366", "VW=1280")
_js = _js.replace("TK=w<520?1.55:1;", "TK=w<520?1.55:(w>900?.72:1);")
_js = _js.replace("layout();addEventListener('resize',layout);",
  "layout();addEventListener('resize',layout);"
  "[[0,''],[4,'wr']].forEach(function(q){var pl=document.createElementNS(NS,'polyline');pl.setAttribute('class','hw-path '+q[1]);"
  "pl.setAttribute('points',T.f.map(function(f){return (f[q[0]]/100*VW).toFixed(1)+','+(f[q[0]+1]/100*VH).toFixed(1)}).join(' '));ov.insertBefore(pl,ov.firstChild)});"
  "")
_js = _js.replace("layout();addEventListener('resize',layout);", "layout();addEventListener('resize',layout);var FXH=sec.querySelector('.hw-fix-hip b'),FXS=sec.querySelector('.hw-fix-sh b');", 1)
_js = _js.replace("tagHv.textContent=", "if(FXH){FXH.textContent=Math.round(ang*180/Math.PI)+'\\u00b0';var b1=Math.atan2(H[1]-S[1],H[0]-S[0]),b2=Math.atan2(W[1]-S[1],W[0]-S[0]),sa=Math.abs(b1-b2);if(sa>Math.PI)sa=2*Math.PI-sa;FXS.textContent=Math.round(sa*180/Math.PI)+'\\u00b0'}tagHv.textContent=", 1)
_js = _js.replace("c.setAttribute('r',i==3||i==0?11:8)", "c.setAttribute('r',i==3||i==0?5.5:4);c.setAttribute('class',i==3||i==0?'jk':'js')")
_js = _js.replace("r.setAttribute('r',11);", "r.setAttribute('r',13);")
_js = _js.replace("rr=70", "rr=92")
_js = _js.replace("var FXH=sec.querySelector('.hw-fix-hip b')", "var W2=document.createElementNS(NS,'path');W2.setAttribute('class','hw-wedge hw-wedge2');ov.insertBefore(W2,dots);var FXH=sec.querySelector('.hw-fix-hip b')", 1)
_js = _js.replace("wedge.setAttribute('d',", "if(W2){var c1=Math.atan2(H[1]-S[1],H[0]-S[0]),c2=Math.atan2(W[1]-S[1],W[0]-S[0]),R2=78,cz=((H[0]-S[0])*(W[1]-S[1])-(H[1]-S[1])*(W[0]-S[0]))>0?1:0;W2.setAttribute('d','M'+S[0].toFixed(1)+','+S[1].toFixed(1)+' L'+(S[0]+R2*Math.cos(c1)).toFixed(1)+','+(S[1]+R2*Math.sin(c1)).toFixed(1)+' A'+R2+','+R2+' 0 0 '+cz+' '+(S[0]+R2*Math.cos(c2)).toFixed(1)+','+(S[1]+R2*Math.sin(c2)).toFixed(1)+' Z')}wedge.setAttribute('d',", 1)
assert "hw-wedge2" in _js and "rr=92" in _js
assert "FXS.textContent" in _js
assert "hw-path" in _js
v1["JS"] = _js
vs = load("build_stats_versions.py")

figure = re.search(r'<figure class="hw-stage">.*?</figure>', v1["SECTION"], re.S).group(0)
figure = figure.replace('data-crop="18,92,8,100"', 'data-crop="22,100,0,100"').replace('data-crop-sm="30,90,10,98"', 'data-crop-sm="26,96,0,100"')
# Dec 6: younger person (Pexels 9001922), new hand-checked joint track
figure = figure.replace("/images/stretch-reach-poster.webp", "/images/forward-reach-poster.webp")
figure = figure.replace("https://videos.pexels.com/video-files/6974977/6974977-hd_1366_720_25fps.mp4", "https://videos.pexels.com/video-files/9001922/9001922-hd_1280_720_25fps.mp4")
figure = figure.replace("https://videos.pexels.com/video-files/6974977/6974977-sd_960_506_25fps.mp4", "https://videos.pexels.com/video-files/9001922/9001922-sd_960_540_25fps.mp4")
figure = figure.replace('viewBox="0 0 1366 720"', 'viewBox="0 0 1280 720"')
assert "9001922-sd_960_540" in figure and "9001922-hd" in figure
figure = figure.replace("An example of one slow, gentle stretch.", "One slow, gentle stretch.")
figure = figure.replace('<div class="hw-chip">', '<div class="hw-fix hw-fix-sh" aria-hidden="true"><span>Shoulder</span><b>0\u00b0</b></div><div class="hw-fix hw-fix-hip" aria-hidden="true"><span>Hip hinge</span><b>0\u00b0</b></div><div class="hw-chip">', 1)
assert "hw-fix-hip" in figure
figure = re.sub(r"<figcaption>.*?</figcaption>", "", figure, flags=re.S)  # Dec 6: caption removed on request
stats = vs["STATS"].replace("rs-count", "hw-count")

SECTION = f'''<section class="hw rs rs-d" id="research" aria-labelledby="rs-h"><div class="w">
<div class="rs-d-head">{vs["HEAD"]}</div>
{figure}
<div class="hw-stats rs-d-grid">{stats}</div>
<div class="rs-d-foot">{vs["NOTE"].split('<p class="rs-src">')[0]}</div>
</div></section>
'''

# v1 CSS supplies the video frame and pinpoint overlay; drop its section
# colours and layout, then add the cream palette and card row.
v1css = v1["CSS"].replace("<style>", "").replace("</style>", "")
keep = []
for line in v1css.splitlines():
    if re.match(r"\.(hw-frame|hw-vid|hw-ov|hw-bone|hw-arm|hw-wedge|hw-dots|hw-tag|hw-tl|hw-tv|hw-chip|hw-live|hw-prog|hw-pause|hw-frame|hw-stage figcaption)", line) or line.startswith("@keyframes") or ".hw-frame .hw-vid" in line:
        keep.append(line)
keep.append("@media (prefers-reduced-motion:reduce){.hw-dots .ring,.hw-live{animation:none}}")

CSS = vs["BASE"] + "\n".join(keep) + '''
.rs-d .hw-bone{display:none}
.rs-d .hw-path{fill:none;stroke:#F6DDB4;stroke-width:3;stroke-dasharray:1 10;stroke-linecap:round;vector-effect:non-scaling-stroke;opacity:.95}
.rs-d .hw-path.wr{stroke:#BFEDEF}
.rs-d .hw-dots circle{fill:#F5EFE6;stroke:#2E7D80;stroke-width:4}
.rs-d .hw-dots .ring{fill:none;stroke:#F6DDB4;stroke-width:2.5}
.rs-d .hw-wedge{fill:rgba(246,221,180,.38);stroke:#F6DDB4;stroke-width:2.5}
.rs-d .hw-tag rect{fill:#FBF8F2;stroke:none}
.rs-d .hw-tl{fill:#7A6E62}
.rs-d .hw-tl2{fill:#1F4B50}
.rs-d .hw-tv{fill:#1F4B50}
.rs-d .hw-chip{background:rgba(251,248,242,.92);border-color:transparent;color:#1F4B50}
.rs-d .hw-live{background:#2E7D80;box-shadow:none;animation:none}
.rs-d .hw-prog{background:#E6DACB}.rs-d .hw-prog i{background:#2E7D80}

.rs-d .hw-tag{display:none}
.rs-d .hw-frame::after{background:linear-gradient(180deg,rgba(20,18,15,.42),rgba(20,18,15,0) 30%,rgba(20,18,15,0) 62%,rgba(20,18,15,.5))}
.rs-d .hw-chip{background:transparent!important;border:0!important;-webkit-backdrop-filter:none;backdrop-filter:none;color:#fff!important;padding:0;left:22px;top:20px;font-size:18px;text-shadow:0 1px 2px rgba(0,0,0,.6),0 0 16px rgba(0,0,0,.35)}
.rs-d .hw-live{background:#fff!important;box-shadow:0 0 0 2px rgba(0,0,0,.15)}
.rs-d .hw-prog{background:rgba(255,255,255,.35)!important}.rs-d .hw-prog i{background:#fff!important}
.rs-d .hw-prog,.rs-d .hw-live{display:none!important}
.rs-d .hw-chip{gap:0}
.rs-d .hw-path,.rs-d .hw-dots .ring{display:none!important}
.rs-d .hw-dots circle{fill:#fff;stroke:rgba(12,34,38,.55);stroke-width:1.5;filter:drop-shadow(0 1px 3px rgba(0,0,0,.45))}
.rs-d .hw-wedge{fill:rgba(255,255,255,.14);stroke:rgba(255,255,255,.92);stroke-width:1.5;stroke-linejoin:round;filter:drop-shadow(0 1px 2px rgba(0,0,0,.35))}
.rs-d .hw-bone{display:inline;stroke:rgba(255,255,255,.8);stroke-width:2;filter:drop-shadow(0 0 2px rgba(0,0,0,.55))}
.rs-d .hw-arm{stroke:rgba(255,255,255,.8)}
.rs-d .hw-dots circle{fill:#fff;stroke:none;filter:drop-shadow(0 1px 2px rgba(0,0,0,.55))}
.rs-d .hw-dots circle.js{fill:rgba(255,255,255,.95)}
.rs-d .hw-dots .ring:not(.d2){display:inline!important;fill:rgba(255,255,255,.1);stroke:rgba(255,255,255,.9);stroke-width:1.5;animation:none;filter:none}
.rs-d .hw-wedge{fill:rgba(255,255,255,.1)!important;stroke:#fff!important;stroke-width:2.25!important;stroke-linecap:round}
.hw-fix{position:absolute;z-index:2;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6),0 0 18px rgba(0,0,0,.4);pointer-events:none;line-height:1.05}
.hw-fix span{display:block;font:700 17px "Plus Jakarta Sans",Inter,sans-serif}
.hw-fix b{display:block;font:800 clamp(30px,3.4vw,44px) "Plus Jakarta Sans",Inter,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:-.02em;margin-top:4px}
.hw-fix-sh{right:24px;top:18px;text-align:right}
.hw-fix-hip{left:22px;bottom:18px}
@media (max-width:640px){.rs-d .hw-chip{font-size:14px;left:14px;top:12px}.hw-fix span{font-size:13px}.hw-fix b{font-size:24px}.hw-fix-sh{right:14px;top:34px}.hw-fix-hip{left:14px;bottom:12px}}

.rs-d{--bg:#F5EFE6;--ink:#2B2620;--eye:#8A5A3C;--num:#1F4B50;--unit:#1F4B50;--muted:#7A6E62;--text:#4A4239;--acc:#2E7D80;--track:#E6DACB;--link:#1F6468;padding:110px 0}
.rs-d::before{content:"";position:absolute;right:-200px;top:-220px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(242,196,140,.35),rgba(242,196,140,0) 65%);pointer-events:none}
.rs-d .w{position:relative}
.rs-d-head{max-width:820px}
.rs-d h2{font-size:clamp(32px,4vw,52px)}
.rs-d .hw-stage{margin:44px auto 0;max-width:860px}
.rs-d .hw-frame{aspect-ratio:998/720;border-radius:28px;box-shadow:0 30px 70px rgba(90,60,30,.2)}
.rs-d .hw-frame::after{background:linear-gradient(180deg,rgba(43,38,32,.18),rgba(43,38,32,0) 25%,rgba(43,38,32,0) 75%,rgba(43,38,32,.3))}
.rs-d .hw-stage figcaption{margin-top:12px;font-size:15px;line-height:1.5;color:var(--muted)}
.rs-d-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:40px}
.rs-d .rs-stat{background:#FBF8F2;border:1px solid #E7DCCD;border-radius:22px;padding:26px 24px;box-shadow:0 1px 0 rgba(255,255,255,.8) inset,0 10px 30px rgba(90,60,30,.06);transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s}
.rs-d .rs-stat:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(90,60,30,.12)}
.rs-d .rs-viz{width:104px;height:104px;display:flex;align-items:flex-end;margin-bottom:20px}
.rs-d .rs-viz.rs-people,.rs-d .rs-viz.rs-dots{display:grid;align-content:end}
.rs-d .rs-viz.rs-dots{height:104px;min-height:0}
.rs-d .rs-years{height:80px}
.rs-d .rs-big{font-size:clamp(40px,3.6vw,54px)}
.rs-d .rs-txt{font-size:16.5px}
.rs-d-foot{max-width:760px;margin-top:44px}
@media (max-width:1000px){.rs-d-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:900px){.rs-d .hw-frame{aspect-ratio:896/720;border-radius:20px}}
@media (max-width:640px){
.rs-d{padding:64px 0}
.rs-d .hw-stage{margin-top:28px}
.rs-d-grid{grid-template-columns:1fr;gap:14px;margin-top:28px}
.rs-d .rs-stat{display:grid;grid-template-columns:96px 1fr;gap:16px;padding:20px}
.rs-d .rs-viz,.rs-d .rs-viz.rs-dots{width:auto;height:auto;min-height:0;margin:6px 0 0;align-self:start;align-content:start}
.rs-d .rs-years{height:64px}
}
'''

import sys
LIVE = "--live" in sys.argv
if LIVE:
    SECTION = SECTION.replace('<div class="rs-d-head">' + vs["HEAD"] + '</div>\n', "")
    SECTION = SECTION.replace('aria-labelledby="rs-h"', 'aria-label="Arthritis research in numbers"')
    CSS = CSS + ".rs-d .hw-stage{margin-top:0}.rs-d{padding-top:72px}@media (max-width:640px){.rs-d{padding-top:40px}}"
src = (root / "index.html").read_text()
src = re.sub(r"<!--research-start-->.*?<!--research-end-->\n?", "", src, flags=re.S)
src = re.sub(r"<!--research-css-->.*?<!--/research-css-->\n?", "", src, flags=re.S)
src = re.sub(r"<!--research-js-->.*?<!--/research-js-->\n?", "", src, flags=re.S)
if LIVE:
    marker = '<section class="s sources">'
    assert src.count(marker) == 1
    js = v1["JS"]
    out = src.replace(marker, "<!--research-start-->" + SECTION + "<!--research-end-->\n" + marker)
    out = out.replace("</head>", "<!--research-css--><style>" + CSS + "</style><!--/research-css-->\n</head>", 1)
    out = out.replace("</body>", "<!--research-js-->" + js + "<!--/research-js-->\n</body>", 1)
    (root / "index.html").write_text(out)
    print("live section added", len(out))
    raise SystemExit
marker = '<section class="s sources">'
assert src.count(marker) == 1
p = src.replace(marker, SECTION + marker)
p = p.replace("</head>", "<style>" + CSS + "</style>\n</head>", 1)
p = p.replace("</body>", v1["JS"] + "</body>", 1)
p = re.sub(r'<meta name="robots"[^>]*>', "", p)
p = p.replace("<head>", '<head>\n<meta name="robots" content="noindex,nofollow">', 1)
p = re.sub(r'<link rel="canonical"[^>]*>', "", p)
(root / "preview-stats-d.html").write_text(p)
print("built d", len(p))
