"""Dec 9: build /hw-quick-checkout.js.

On product pages (book, Program, Club, Personal Circle) this script loads
Whop's checkout hidden in the background while people read. Tapping a buy
link opens it in place, already loaded. If they tap before it's ready, the
same look-alike from the checkout pages shows until it is.
The shop/*-checkout.html pages stay as they are for emails and no-JS."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import importlib.util
spec = importlib.util.spec_from_file_location("sk", pathlib.Path(__file__).parent / "dec9_checkout_skeleton.py")
src = (pathlib.Path(__file__).parent / "dec9_checkout_skeleton.py").read_text()
# reuse the look-alike pieces without running the page patcher
ns = {"__file__": str(pathlib.Path(__file__).parent / "dec9_checkout_skeleton.py")}
exec(src.split("\nfor k, p in PAGES.items():")[0], ns)

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEAD = {
    "book": "The Joint Reset, $17",
    "program": "The Hingewell Program, $97",
    "program77": "The Hingewell Program, $77",
    "club": "Join the Club, $9 a month",
    "clubyear": "Join the Club, $90 a year",
    "plan": "The Personal Circle, $247",
}

cfg = {}
for k, p in ns["PAGES"].items():
    page = (ROOT / "shop" / f"{k}-checkout.html").read_text()
    plan = re.search(r'plan: "([^"]+)"', page).group(1)
    ret = re.search(r'returnUrl: "([^"]+)"', page).group(1)
    skel = ns["skeleton"](p)
    skel = skel.replace('id="hw-skel"', 'class="hwq-skel"').replace('<div id="hw-wait" role="status" aria-live="polite"></div>', '')
    cfg[k] = dict(plan=plan, ret=ret, head=HEAD[k], skel=skel)

css = ns["CSS"].replace('<style id="hw-skel-css">', '').replace('</style>', '')
css = (css.replace('#whop-wrap.hw-live #whop-checkout', '.hwq-wrap.hw-live .hwq-mount')
          .replace('#whop-wrap #whop-checkout', '.hwq-wrap .hwq-mount')
          .replace('#whop-wrap.hw-live #hw-skel', '.hwq-wrap.hw-live .hwq-skel')
          .replace('#whop-wrap', '.hwq-wrap').replace('#hw-skel', '.hwq-skel').replace('#hw-wait', '.hwq-wait'))
css += """
.hwq-sheet{position:fixed;inset:0;z-index:9990;background:#FAFAF7;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;opacity:0;pointer-events:none;transform:translateY(24px);transition:opacity .28s ease,transform .28s ease}
.hwq-sheet.on{opacity:1;pointer-events:auto;transform:none}
.hwq-top{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #e8e0d0;display:flex;align-items:center;justify-content:space-between;padding:8px 12px 8px 18px}
.hwq-top span{display:inline-flex;align-items:center;gap:10px;color:#0B3B44;font:700 20px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif}
.hwq-x{min-height:44px;padding:0 14px;border:1px solid #d9d2c3;border-radius:10px;background:#fff;color:#1E2A2C;font:600 16px/1 Inter,system-ui,sans-serif;cursor:pointer}
.hwq-x:focus-visible{outline:3px solid #1E6670;outline-offset:2px}
.hwq-in{max-width:640px;margin:0 auto;padding:20px 18px 60px}
.hwq-h{font:800 clamp(26px,5.5vw,34px)/1.15 "Plus Jakarta Sans",Inter,system-ui,sans-serif;color:#1E2A2C;margin:.1em 0 .25em}
.hwq-note{margin:0;font:400 16px/1.5 Inter,system-ui,sans-serif;color:#5b6660}
html.hwq-lock,html.hwq-lock body{overflow:hidden}
"""

JS = r"""/* Hingewell quick checkout: built by tools/dec9_quick_checkout.py */
(function(){
var C=__CFG__,CSS=__CSS__;
function keyOf(a){var m=(a.getAttribute('href')||'').match(/shop\/([a-z0-9]+)-checkout\.html/);return m&&C[m[1]]?m[1]:null}
var links=[].slice.call(document.querySelectorAll('a[href*="-checkout.html"]')).filter(keyOf);
if(!links.length)return;
var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);
var S={},openK=null,waiting=[],loading=false;
function withWhop(cb){if(window.WhopElements)return cb();waiting.push(cb);if(loading)return;loading=true;var s=document.createElement('script');s.src='https://cdn.whop.com/elements/amber/elements.js';s.setAttribute('data-whop-elements','');s.onload=function(){var q=waiting;waiting=[];q.forEach(function(f){try{f()}catch(e){}})};document.head.appendChild(s)}
function build(k){if(S[k])return S[k];var c=C[k],d=document.createElement('div');d.className='hwq-sheet';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-label','Checkout');d.setAttribute('aria-hidden','true');d.inert=true;
d.innerHTML='<div class="hwq-top"><span><img src="/brand/hinge-care-logo-teal.svg" alt="" width="36" height="28">Hingewell</span><button type="button" class="hwq-x">&#10005;&nbsp;Close</button></div><div class="hwq-in"><h2 class="hwq-h"></h2><p class="hwq-note">30-day money-back promise. Paid securely through Whop, so we never see your card.</p><div class="hwq-wrap">'+c.skel+'<div class="hwq-mount" id="hwq-m-'+k+'"></div></div></div><div class="hwq-wait" role="status" aria-live="polite"></div>';
d.querySelector('.hwq-h').textContent=c.head;document.body.appendChild(d);
var w=d.querySelector('.hwq-wrap'),sk=d.querySelector('.hwq-skel'),t=d.querySelector('.hwq-wait'),live=false,ht;
var ua=navigator.userAgent;if(/Safari\//.test(ua)&&!/Chrome|CriOS|Chromium|Edg|Android|FxiOS|Firefox/.test(ua)){var g=sk.querySelector('.sk-g');if(g)g.remove()}
function go(){if(live)return;live=true;w.classList.add('hw-live');setTimeout(function(){if(sk.parentNode)sk.remove()},700)}
var cap=setTimeout(go,40000),rd=false;
sk.addEventListener('click',function(){if(live)return;t.textContent='The secure form is almost ready. One moment.';t.classList.add('on');clearTimeout(ht);ht=setTimeout(function(){t.classList.remove('on')},2200)});
d.querySelector('.hwq-x').addEventListener('click',function(){close(true)});
withWhop(function(){var el=window.WhopElements().checkout.create({plan:c.plan,quantity:1,returnUrl:c.ret,locale:'en',onLoadingChange:function(l){if(!l&&!rd){rd=true;clearTimeout(cap);setTimeout(go,10000)}}});el.create('checkout').mount('#hwq-m-'+k)});
S[k]=d;return d}
function open(k){var d=build(k);openK=k;d.inert=false;d.setAttribute('aria-hidden','false');d.scrollTop=0;d.classList.add('on');document.documentElement.classList.add('hwq-lock');try{history.pushState({hwq:k},'')}catch(e){}setTimeout(function(){var x=d.querySelector('.hwq-x');if(x)x.focus({preventScroll:true})},50);if(window.gtag)gtag('event','begin_checkout',{item_name:C[k].head})}
function close(fromBtn){if(!openK)return;var d=S[openK];openK=null;d.classList.remove('on');d.setAttribute('aria-hidden','true');d.inert=true;document.documentElement.classList.remove('hwq-lock');if(fromBtn&&history.state&&history.state.hwq){try{history.back()}catch(e){}}}
window.addEventListener('popstate',function(){if(openK)close(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&openK)close(true)});
links.forEach(function(a){a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();open(keyOf(a))})});
function pre(){build(keyOf(links[0]))}
if(document.readyState==='complete')setTimeout(pre,600);else window.addEventListener('load',function(){setTimeout(pre,600)});
})();
"""
JS = JS.replace("__CFG__", json.dumps(cfg)).replace("__CSS__", json.dumps(css))
(ROOT / "hw-quick-checkout.js").write_text(JS)
print("wrote", len(JS))

for f in ["book.html", "course-info.html", "club.html", "personal-plan.html"]:
    p = ROOT / f
    h = p.read_text()
    if "hw-quick-checkout.js" not in h:
        h = h.replace("</body>", '<script src="/hw-quick-checkout.js?v=1" defer></script>\n</body>', 1)
        p.write_text(h)
        print("added to", f)
