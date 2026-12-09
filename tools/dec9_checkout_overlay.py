import glob,re
def wave(i,y,amp,op):
    a,b=y-amp,y+amp
    d=f"M0 {y} C 120 {a} 240 {a} 360 {y} S 600 {b} 720 {y} S 960 {a} 1080 {y} S 1320 {b} 1440 {y} S 1680 {a} 1800 {y} S 2040 {b} 2160 {y} S 2400 {a} 2520 {y} S 2760 {b} 2880 {y}"
    return f'<div class="hwv hwv{i}"><svg viewBox="0 0 2880 300" preserveAspectRatio="none"><path d="{d} V300 H0 Z" fill="rgba(205,237,240,{op})"/><path d="{d}" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="2"/></svg></div>'
WAVES=wave(1,140,46,.13)+wave(2,180,40,.11)+wave(3,216,30,.10)+wave(4,252,20,.12)
OVER=('<div id="hw-cover" role="status" aria-live="polite"><div class="hwc-sun" aria-hidden="true"></div>'
 '<div class="hwc-mid"><img src="/brand/hinge-care-icon-teal.svg?v=5" alt="" class="hwc-logo"><p class="hwc-t">Getting your secure checkout ready</p><p class="hwc-s">This takes a few seconds<span class="hwc-dots"><i>.</i><i>.</i><i>.</i></span></p></div>'
 f'<div class="hwc-sea" aria-hidden="true">{WAVES}</div></div>')
CSS=('<style id="hw-cover-css">#hw-cover{position:fixed;inset:0;z-index:9999;background:radial-gradient(120% 80% at 50% 110%,#17575F 0%,#0B3B44 55%,#06343D 100%);color:#EFE7D8;display:flex;align-items:center;justify-content:center;overflow:hidden;transition:opacity .6s ease}'
 '#hw-cover.gone{opacity:0;pointer-events:none}'
 '.hwc-mid{position:relative;z-index:3;text-align:center;padding:0 24px;margin-top:-12vh}'
 '.hwc-logo{width:64px;height:64px;padding:10px;border-radius:50%;background:#fff;box-shadow:0 0 0 6px rgba(255,255,255,.12);animation:hwcbreath 3s ease-in-out infinite}'
 '.hwc-t{font:800 clamp(24px,5vw,32px)/1.2 "Plus Jakarta Sans",Inter,system-ui,sans-serif;margin:20px 0 8px;color:#fff}'
 '.hwc-s{margin:0;font-size:18px;color:#CFE3E3}.hwc-dots i{font-style:normal;animation:hwcdot 1.4s infinite}.hwc-dots i:nth-child(2){animation-delay:.2s}.hwc-dots i:nth-child(3){animation-delay:.4s}'
 '.hwc-sun{position:absolute;left:50%;bottom:-22vmin;width:70vmin;height:70vmin;margin-left:-35vmin;border-radius:50%;background:radial-gradient(circle,rgba(246,221,180,.55) 0%,rgba(246,221,180,.18) 40%,rgba(246,221,180,0) 70%);animation:hwcsun 6s ease-out forwards;z-index:1}'
 '.hwc-sea{position:absolute;left:0;right:0;bottom:0;height:min(320px,46vh);z-index:2}'
 '.hwv{position:absolute;inset:0}.hwv svg{position:absolute;bottom:0;left:0;width:max(200%,3000px);height:100%;display:block;will-change:transform}'
 '.hwv1 svg{animation:hwcflow 14s linear infinite}.hwv2 svg{animation:hwcflow 19s linear infinite reverse}.hwv3 svg{animation:hwcflow 24s linear infinite}.hwv4 svg{animation:hwcflow 30s linear infinite reverse}'
 '.hwv1{animation:hwcbob 7s ease-in-out infinite}.hwv3{animation:hwcbob 9s ease-in-out infinite reverse}'
 '@keyframes hwcflow{from{transform:translateX(0)}to{transform:translateX(-50%)}}'
 '@keyframes hwcbob{50%{transform:translateY(-6%)}}'
 '@keyframes hwcsun{from{transform:translateY(18vmin);opacity:.4}to{transform:translateY(0);opacity:1}}'
 '@keyframes hwcbreath{50%{transform:scale(.92)}}@keyframes hwcdot{0%,80%,100%{opacity:.2}40%{opacity:1}}'
 '@media(prefers-reduced-motion:reduce){#hw-cover *{animation:none!important}}'
 'html.hw-lock,html.hw-lock body{overflow:hidden}</style>')
JS=("<script>(function(){var c=document.getElementById('hw-cover');if(!c)return;document.documentElement.classList.add('hw-lock');"
 "var shut=false;function done(){if(shut)return;shut=true;c.classList.add('gone');document.documentElement.classList.remove('hw-lock');setTimeout(function(){c.remove()},700)}"
 "var cap=setTimeout(done,30000);window.hwReady=function(){clearTimeout(cap);setTimeout(done,5000)};})();</script>")
for p in glob.glob('*-checkout.html'):
    t=open(p).read()
    if 'hw-cover' in t: print('skip',p); continue
    # remove old in-box loader + its script
    t=t.replace('<div class="hw-load" id="hw-load" role="status" aria-live="polite"><div class="hw-ring" aria-hidden="true"><div class="hw-spin"></div><img class="hw-logo" src="/brand/hinge-care-icon-teal.svg?v=5" alt=""></div><p>Getting your secure checkout ready&hellip;</p></div>','',1)
    t=re.sub(r"<script>\(function\(\)\{var box=document.getElementById\('whop-checkout'\).*?</script>", '', t, count=1, flags=re.S)
    assert 'hw-load"' not in t and 'var box=' not in t, p
    t=t.replace('</head>',CSS+'</head>',1)
    t=re.sub(r'<body([^>]*)>', lambda m: m.group(0)+OVER+JS, t, count=1)
    open(p,'w').write(t); print('ok',p)
