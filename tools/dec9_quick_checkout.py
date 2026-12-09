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
    cfg[k] = dict(plan=plan, ret=ret, head=HEAD[k])

css = ".hwq-mount{min-height:460px;max-width:100%}.hwq-mount iframe{max-width:100%!important}"
css += """
/* hidden: parked off to the side but still rendering, so Whop loads */
.hwq-sheet{position:fixed;left:0;top:0;width:100%;height:100vh;overflow:hidden;z-index:-1;background:#FAFAF7;opacity:0;pointer-events:none}
/* open: a normal part of the page, so the page itself scrolls (phones won't scroll a box around Whop's frame) */
.hwq-sheet.on{position:relative;height:auto;min-height:100vh;overflow:visible;z-index:1;opacity:1;pointer-events:auto;animation:hwqin .25s ease}
html.hwq-open body>:not(.hwq-sheet.on){display:none!important}
html.hwq-open body{overflow-x:clip}
@keyframes hwqin{from{opacity:0}to{opacity:1}}
.hwq-top{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #e8e0d0;display:flex;align-items:center;justify-content:space-between;padding:8px 12px 8px 18px}
.hwq-top span{display:inline-flex;align-items:center;gap:10px;color:#0B3B44;font:700 20px/1 "Plus Jakarta Sans",Inter,system-ui,sans-serif}
.hwq-x{min-height:44px;padding:0 14px;border:1px solid #d9d2c3;border-radius:10px;background:#fff;color:#1E2A2C;font:600 16px/1 Inter,system-ui,sans-serif;cursor:pointer}
.hwq-x:focus-visible{outline:3px solid #1E6670;outline-offset:2px}
.hwq-in{max-width:640px;margin:0 auto;padding:20px 18px 60px}
.hwq-h{font:800 clamp(26px,5.5vw,34px)/1.15 "Plus Jakarta Sans",Inter,system-ui,sans-serif;color:#1E2A2C;margin:.1em 0 .25em}
.hwq-note{margin:0;font:400 16px/1.5 Inter,system-ui,sans-serif;color:#5b6660}
"""

JS = r"""/* Hingewell quick checkout: built by tools/dec9_quick_checkout.py
   The real Whop checkout loads hidden behind the product page and opens in place on buy. No look-alike. */
(function(){
var C=__CFG__,CSS=__CSS__;
function keyOf(a){var h=a.getAttribute('href')||'',m=h.match(/shop\/([a-z0-9]+)-checkout\.html/);if(m&&C[m[1]])return m[1];m=h.match(/shop\/checkout\.html\?item=([a-z0-9]+)/);return m&&C[m[1]]?m[1]:null}
var links=[].slice.call(document.querySelectorAll('a[href*="checkout"]')).filter(keyOf);
if(!links.length)return;
var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);
var S={},openK=null,waiting=[],loading=false,order=[],backY=0;
links.forEach(function(a){var k=keyOf(a);if(order.indexOf(k)<0)order.push(k)});
function withWhop(cb){if(window.WhopElements)return cb();waiting.push(cb);if(loading)return;loading=true;var s=document.createElement('script');s.src='https://cdn.whop.com/elements/amber/elements.js';s.setAttribute('data-whop-elements','');s.onload=function(){var q=waiting;waiting=[];q.forEach(function(f){try{f()}catch(e){}})};document.head.appendChild(s)}
function build(k,done){if(S[k]){if(done)done();return S[k]}var c=C[k],d=document.createElement('div');d.className='hwq-sheet';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-label','Checkout');d.setAttribute('aria-hidden','true');d.inert=true;
d.innerHTML='<div class="hwq-top"><span><img src="/brand/hinge-care-logo-teal.svg" alt="" width="36" height="28">Hingewell</span><button type="button" class="hwq-x">&#10005;&nbsp;Close</button></div><div class="hwq-in"><h2 class="hwq-h"></h2><p class="hwq-note">30-day money-back promise. Paid securely through Whop, so we never see your card.</p><div class="hwq-mount" id="hwq-m-'+k+'"></div></div>';
d.querySelector('.hwq-h').textContent=c.head;document.body.appendChild(d);
d.querySelector('.hwq-x').addEventListener('click',function(){close(true)});
var fired=false;function fin(){if(fired)return;fired=true;if(done)done()}setTimeout(fin,30000);
withWhop(function(){var el=window.WhopElements().checkout.create({plan:c.plan,quantity:1,returnUrl:c.ret,locale:'en',onLoadingChange:function(l){if(!l)fin()}});el.create('checkout').mount('#hwq-m-'+k)});
S[k]=d;return d}
function open(k){var d=build(k);openK=k;d.inert=false;d.setAttribute('aria-hidden','false');backY=(document.scrollingElement||document.documentElement).scrollTop||0;d.classList.add('on');document.documentElement.classList.add('hwq-open');window.scrollTo({top:0,left:0,behavior:'instant'});try{history.pushState({hwq:k},'')}catch(e){}setTimeout(function(){var x=d.querySelector('.hwq-x');if(x)x.focus({preventScroll:true})},50);if(window.gtag)gtag('event','begin_checkout',{item_name:C[k].head})}
function close(fromBtn){if(!openK)return;var d=S[openK];openK=null;d.classList.remove('on');d.setAttribute('aria-hidden','true');d.inert=true;document.documentElement.classList.remove('hwq-open');window.scrollTo({top:backY,left:0,behavior:'instant'});if(fromBtn&&history.state&&history.state.hwq){try{history.back()}catch(e){}}}
window.addEventListener('popstate',function(){if(openK)close(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&openK)close(true)});
links.forEach(function(a){a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();open(keyOf(a))})});
/* load every product's checkout on this page, one after another */
function pre(i){if(i>=order.length)return;build(order[i],function(){setTimeout(function(){pre(i+1)},500)})}
function start(){setTimeout(function(){pre(0)},300)}
if(document.readyState==='complete')start();else window.addEventListener('load',start);
})();
"""
JS = JS.replace("__CFG__", json.dumps(cfg)).replace("__CSS__", json.dumps(css))
(ROOT / "hw-quick-checkout.js").write_text(JS)
print("wrote", len(JS))

for f in ["book.html", "course-info.html", "club.html", "personal-plan.html", "index.html", "club-gift.html", "thank-you.html", "thank-you-book.html", "program-offer.html"]:
    p = ROOT / f
    h = p.read_text()
    if "hw-quick-checkout.js" not in h:
        h = h.replace("</body>", '<script src="/hw-quick-checkout.js?v=6" defer></script>\n</body>', 1)
        p.write_text(h)
        print("added to", f)
