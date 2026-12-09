import glob,re
OVER=('<div id="hw-cover" role="status" aria-live="polite">'
 '<div class="hs-sky" aria-hidden="true"></div><div class="hs-sun" aria-hidden="true"><i></i></div>'
 '<svg class="hs-hill hs-h1" viewBox="0 0 1440 320" preserveAspectRatio="none" aria-hidden="true"><path d="M0 220 C 240 150 420 150 640 200 S 1080 280 1440 190 V320 H0 Z"/></svg>'
 '<svg class="hs-hill hs-h2" viewBox="0 0 1440 320" preserveAspectRatio="none" aria-hidden="true"><path d="M0 250 C 300 210 520 280 820 240 S 1260 190 1440 230 V320 H0 Z"/></svg>'
 '<svg class="hs-hill hs-h3" viewBox="0 0 1440 320" preserveAspectRatio="none" aria-hidden="true"><path d="M0 290 C 360 260 700 300 1000 280 S 1320 262 1440 276 V320 H0 Z"/></svg>'
 '<div class="hs-copy"><p class="hs-k">One moment</p><h2 class="hs-t">Setting up your secure checkout</h2>'
 '<ul class="hs-list"><li>What you buy arrives by email in minutes</li><li>30-day money-back promise</li><li>Paid securely through Whop. We never see your card</li></ul></div>'
 '<div class="hs-bar" aria-hidden="true"><i></i></div></div>')
CSS=('<style id="hw-cover-css">#hw-cover{position:fixed;inset:0;z-index:9999;overflow:hidden;display:flex;align-items:flex-start;justify-content:center;transition:opacity .8s ease,transform .8s ease}'
 '#hw-cover.gone{opacity:0;transform:scale(1.03);pointer-events:none}'
 '.hs-sky{position:absolute;inset:0;background:linear-gradient(180deg,#0B2E3A 0%,#16505A 45%,#2E6E73 70%,#C98A5B 100%);animation:hsdawn 9s ease-out forwards}'
 '.hs-sky::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#5C9AA0 0%,#A9CFCB 40%,#F3D9B1 75%,#F6C99A 100%);opacity:0;animation:hsday 9s ease-out forwards}'
 '.hs-sun{position:absolute;left:50%;bottom:16vh;width:min(34vmin,240px);aspect-ratio:1;margin-left:calc(min(34vmin,240px)/-2);animation:hsrise 8s cubic-bezier(.2,.7,.2,1) forwards;transform:translateY(40vh)}'
 '.hs-sun i{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle,#FFF4D6 0%,#F8D49A 45%,#F2B36F 70%,rgba(242,179,111,0) 72%);box-shadow:0 0 120px 60px rgba(248,212,154,.35)}'
 '.hs-hill{position:absolute;left:-5%;width:110%;bottom:0;height:34vh;display:block}'
 '.hs-h1 path{fill:#2F6B5E}.hs-h2 path{fill:#24574D}.hs-h3 path{fill:#183F38}'
 '.hs-h1{animation:hsinL 2.4s cubic-bezier(.2,.8,.2,1) .2s both}.hs-h2{animation:hsinR 2.4s cubic-bezier(.2,.8,.2,1) .45s both}.hs-h3{animation:hsup 2s cubic-bezier(.2,.8,.2,1) .7s both}'
 '.hs-copy{position:relative;z-index:3;text-align:center;padding:16vh 24px 0;max-width:560px;color:#fff}'
 '.hs-k{margin:0 0 6px;font:700 14px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#FDE7C4;animation:hsfade 1s ease .3s both}'
 '.hs-t{margin:0 0 22px;font:800 clamp(26px,5.4vw,40px)/1.15 "Plus Jakarta Sans",Inter,system-ui,sans-serif;text-shadow:0 2px 18px rgba(0,0,0,.25);animation:hsfade 1s ease .6s both}'
 '.hs-list{list-style:none;margin:0;padding:0;display:grid;gap:10px;font-size:18px}'
 '.hs-list li{display:flex;align-items:center;justify-content:center;gap:10px;padding:10px 16px;border-radius:999px;background:rgba(255,255,255,.14);backdrop-filter:blur(4px);opacity:0;animation:hsfade .9s ease forwards}'
 '.hs-list li::before{content:"";width:20px;height:20px;flex:0 0 20px;border-radius:50%;background:#FDE7C4 url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 20 20%27%3E%3Cpath d=%27M5 10.5l3 3 7-7%27 fill=%27none%27 stroke=%27%230B3B44%27 stroke-width=%272.4%27 stroke-linecap=%27round%27 stroke-linejoin=%27round%27/%3E%3C/svg%3E") center/14px no-repeat}'
 '.hs-list li:nth-child(1){animation-delay:1.6s}.hs-list li:nth-child(2){animation-delay:3s}.hs-list li:nth-child(3){animation-delay:4.4s}'
 '.hs-bar{position:absolute;left:0;right:0;bottom:0;height:5px;background:rgba(255,255,255,.18);z-index:4}.hs-bar i{display:block;height:100%;width:8%;background:#FDE7C4;transition:width 1.2s ease}'
 '@keyframes hsdawn{to{filter:saturate(1.1)}}@keyframes hsday{to{opacity:1}}'
 '@keyframes hsrise{to{transform:translateY(0)}}'
 '@keyframes hsinL{from{transform:translateX(-30%);opacity:0}to{transform:none;opacity:1}}@keyframes hsinR{from{transform:translateX(30%);opacity:0}to{transform:none;opacity:1}}@keyframes hsup{from{transform:translateY(40%);opacity:0}to{transform:none;opacity:1}}'
 '@keyframes hsfade{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}'
 '@media(max-width:600px){.hs-copy{padding-top:12vh}.hs-list{font-size:16px}}'
 '@media(prefers-reduced-motion:reduce){#hw-cover *{animation-duration:1ms!important;animation-delay:0s!important}}'
 'html.hw-lock,html.hw-lock body{overflow:hidden}</style>')
JS=("<script>(function(){var c=document.getElementById('hw-cover');if(!c)return;document.documentElement.classList.add('hw-lock');"
 "var bar=c.querySelector('.hs-bar i'),p=8,ready=false;var tick=setInterval(function(){if(!ready&&p<60){p+=3;bar.style.width=p+'%'}},700);"
 "var shut=false;function done(){if(shut)return;shut=true;clearInterval(tick);bar.style.width='100%';setTimeout(function(){c.classList.add('gone');document.documentElement.classList.remove('hw-lock');setTimeout(function(){c.remove()},900)},400)}"
 "var cap=setTimeout(done,40000);window.hwReady=function(){if(ready)return;ready=true;clearTimeout(cap);var start=p,steps=0;var g=setInterval(function(){steps++;p=Math.min(97,start+(97-start)*steps/12);bar.style.width=p+'%';if(steps>=12)clearInterval(g)},800);setTimeout(done,10000)};})();</script>")
for p in glob.glob('*-checkout.html'):
    t=open(p).read()
    t=re.sub(r'<style id="hw-cover-css">.*?</style>', lambda m:CSS, t, count=1, flags=re.S)
    t=re.sub(r'<div id="hw-cover".*?</div></div></div>(?=<script>\(function\(\)\{var c=)', lambda m:OVER, t, count=1, flags=re.S)
    t=re.sub(r"<script>\(function\(\)\{var c=document.getElementById\('hw-cover'\).*?</script>", lambda m:JS, t, count=1, flags=re.S)
    assert 'hs-sun' in t and 'setTimeout(done,10000)' in t and 'hwc-logo' not in t, p
    open(p,'w').write(t); print('ok',p)
