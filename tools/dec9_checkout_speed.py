import re
HEAD='''<link rel="preconnect" href="https://cdn.whop.com" crossorigin><link rel="preconnect" href="https://whop.com" crossorigin><link rel="preconnect" href="https://api.whop.com" crossorigin><link rel="preconnect" href="https://challenges.cloudflare.com" crossorigin><link rel="preload" as="script" href="https://cdn.whop.com/elements/amber/elements.js">'''
CSS='''<style id="hw-load-css">#whop-wrap{position:relative;margin-top:20px}#whop-wrap #whop-checkout{margin-top:0}.hw-load{position:absolute;inset:0;z-index:2;background:#FAFAF7;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:70px;gap:16px;transition:opacity .35s}.hw-load.gone{opacity:0;pointer-events:none}.hw-spin{width:42px;height:42px;border-radius:50%;border:4px solid #d8e6e3;border-top-color:#1E6670;animation:hwspin 1s linear infinite}.hw-load p{margin:0;font-size:18px;color:#3d4a48;text-align:center}@keyframes hwspin{to{transform:rotate(360deg)}}@media(prefers-reduced-motion:reduce){.hw-spin{animation:none}}.hw-get{margin:18px 0 0;padding-left:22px}.hw-get li{margin:6px 0}</style>'''
LOADER='<div id="whop-wrap"><div class="hw-load" id="hw-load" role="status" aria-live="polite"><div class="hw-spin" aria-hidden="true"></div><p>Getting your secure checkout ready&hellip;</p></div><div id="whop-checkout"></div></div>'
JS='''<script>(function(){var box=document.getElementById('whop-checkout'),ld=document.getElementById('hw-load');if(!box||!ld)return;function done(){ld.classList.add('gone');setTimeout(function(){ld.remove()},400)}var t=setTimeout(done,15000);new MutationObserver(function(m,o){var f=box.querySelector('iframe');if(f){o.disconnect();f.addEventListener('load',function(){clearTimeout(t);setTimeout(done,900)});}}).observe(box,{childList:true,subtree:true});})();</script>'''
GET={
 'book':['Steps for your kind of arthritis, with exactly what to do and for how long','A short routine to do before you stand up, for easier mornings','The audiobook too, read aloud, so you can listen'],
 'program':['Lessons lined up for your kind of arthritis','One small step a day, at your own pace','A toolkit with your pain log, weekly planner and flare-up plan'],
 'program77':['Lessons lined up for your kind of arthritis','One small step a day, at your own pace','A toolkit with your pain log, weekly planner and flare-up plan'],
 'plan':["Today's three steps every morning, with a short video for each",'Check-ins on days 7, 14 and 28, with an updated plan each time','Written answers from our team whenever you email us'],
}
for k in ['book','club','clubyear','plan','program','program77']:
    p=f'{k}-checkout.html'; t=open(p).read()
    if 'hw-load-css' in t: print('skip',k); continue
    t=t.replace('</head>',HEAD+CSS+'</head>',1)
    assert '<div id="whop-checkout"></div>' in t
    pre=''
    if k in GET: pre='<ul class="hw-get">'+''.join(f'<li>{x}</li>' for x in GET[k])+'</ul>'
    t=t.replace('<div id="whop-checkout"></div>',pre+LOADER,1)
    t=t.replace('<script src="https://cdn.whop.com/elements/amber/elements.js" data-whop-elements></script>',JS+'<script src="https://cdn.whop.com/elements/amber/elements.js" data-whop-elements></script>',1)
    if k=='plan':
        t=t.replace('Your Personal Joint Plan, $247','The Personal Circle, $247').replace('<title>Get Your Personal Joint Plan','<title>Get The Personal Circle')
    open(p,'w').write(t); print('ok',k)
