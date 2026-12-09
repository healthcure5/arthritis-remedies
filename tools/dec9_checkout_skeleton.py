"""Dec 9: replace the full-screen video cover on the 6 checkout pages with a
look-alike of Whop's checkout form. The look-alike shows instantly, the real
Whop form loads hidden underneath, and they crossfade once Whop is ready."""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "shop"

ONE = dict(term="One-time payment.", methods=["ACH", "Bank Wire", "Pay with Crypto"], verb="purchasing")
PAGES = {
    "book": dict(name="The Joint Reset", sub="Take back your mornings, and your life, from arthritis", **ONE),
    "plan": dict(name="The Personal Circle", sub="A 30-day arthritis plan written around your joints, one morning at a time.", **ONE),
    "program": dict(name="The Hingewell Program", sub="Knowing what helps is the easy part. This helps you do it.", **ONE),
    "program77": dict(name="The Hingewell Program", sub="Knowing what helps is the easy part. This helps you do it.", **ONE),
    "club": dict(name="Subscribe to The Club", sub="One focus a month, and a plan to go with it", term="per month", methods=["ACH"], verb="subscribing"),
    "clubyear": dict(name="Subscribe to The Club", sub="One focus a month, and a plan to go with it", term="per year", methods=["ACH"], verb="subscribing"),
}

GPAY = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/>'
        '<path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>'
        '<path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l3.66-2.84z"/>'
        '<path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/></svg>')
APPLE = ('<svg viewBox="0 0 24 24" width="21" height="21" aria-hidden="true"><path fill="#fff" d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>')

ICON = {
    "Card": '<span class="sk-ic"><i style="width:14px;height:9px;border:1.6px solid #fff;border-radius:2px;display:block;box-sizing:border-box;background:linear-gradient(#fff,#fff) 0 2px/100% 1.6px no-repeat"></i></span>',
    "ACH": '<span class="sk-ic"><svg viewBox="0 0 16 16" width="13" height="13"><path fill="#fff" d="M8 1 1 4.5V6h14V4.5zM2.5 7h2v5h-2zm4.5 0h2v5H7zm4.5 0h2v5h-2zM1 13h14v2H1z"/></svg></span>',
    "Bank Wire": '<span class="sk-ic"><svg viewBox="0 0 16 16" width="13" height="13"><path fill="#fff" d="M8 1 2 4v1.5h12V4zM3.5 6.5h2v5h-2zm3.5 0h2v5H7zm3.5 0h2v5h-2zM2 12.5h12V14H2z"/></svg></span>',
    "Pay with Crypto": '<span class="sk-ic" style="background:#F7931A"><b style="color:#fff;font:700 12px/1 Inter,sans-serif">&#8383;</b></span>',
}

CSS = """<style id="hw-skel-css">
#whop-wrap{position:relative;margin-top:20px}
#whop-wrap #whop-checkout{position:absolute;left:0;right:0;top:0;margin:0;opacity:0;min-height:0}
#whop-wrap.hw-live #whop-checkout{position:relative;opacity:1;transition:opacity .5s ease}
#hw-skel{position:relative;z-index:2;font-family:Inter,system-ui,-apple-system,sans-serif;color:#1f1f1f;line-height:1.35;transition:opacity .5s ease;-webkit-user-select:none;user-select:none}
#whop-wrap.hw-live #hw-skel{position:absolute;left:0;right:0;top:0;opacity:0;pointer-events:none}
.sk-head{padding:16px 16px 26px;text-align:center}
.sk-bar{display:flex;justify-content:space-between;align-items:center;margin-bottom:20px}
.sk-brand{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:500;color:#555}
.sk-brand img{width:24px;height:24px;border-radius:6px;border:1px solid #e7e2d6;box-sizing:border-box}
.sk-promo{font-size:14px;color:#555;text-decoration:underline;text-underline-offset:3px}
.sk-name{font-size:14px;font-weight:500;color:#555;margin:0}
.sk-sub{font-size:12px;color:#777;margin:4px 0 0}
.sk-price{display:block;width:118px;height:34px;margin:16px auto 6px;border-radius:8px;background:linear-gradient(90deg,#ecebe6 0%,#f6f5f1 50%,#ecebe6 100%);background-size:200% 100%;animation:skshine 1.4s ease-in-out infinite}
.sk-term{font-size:12px;color:#777;margin:0}
.sk-card{background:#fff;padding:8px 20px 22px}
.sk-wal{height:54px;border-radius:6px;background:#000;display:flex;align-items:center;justify-content:center;gap:3px;color:#fff;font:400 21px/1 -apple-system,"SF Pro Display",Inter,system-ui,sans-serif;margin:0 0 12px}
.sk-wal b{font-weight:400;color:#fff}
.sk-or{display:flex;align-items:center;gap:12px;font-size:12px;color:#888;margin:10px 0 29px}
.sk-or:before,.sk-or:after{content:"";flex:1;height:1px;background:#e5e5e5}
.sk-lab{display:block;font-size:12px;font-weight:500;color:#555;margin:0 0 6px}
.sk-lab.big{font-size:14px}
.sk-in{height:44px;border:1px solid #e3e3e3;border-radius:6px;display:flex;align-items:center;padding:0 12px;font-size:14px;color:#9a9a9a;box-sizing:border-box;background:#fff;cursor:text}
.sk-stack{border:1px solid #e3e3e3;border-radius:6px;overflow:hidden}
.sk-stack .sk-in{border:0;border-radius:0}
.sk-stack .sk-in+.sk-in,.sk-row2{border-top:1px solid #e3e3e3}
.sk-row2{display:flex}.sk-row2 .sk-in{flex:1}.sk-row2 .sk-in+.sk-in{border-top:0;border-left:1px solid #e3e3e3}
.sk-in.dark{color:#1f1f1f;justify-content:space-between}
.sk-chev{width:6px;height:6px;border-right:1.3px solid #666;border-bottom:1.3px solid #666;transform:rotate(45deg);margin:-4px 4px 0 0}
.sk-brands{margin-left:auto;display:flex;gap:2px}.sk-brands i{width:12px;height:16px;border-radius:2px;display:block}
.sk-pm{border:1px solid #e3e3e3;border-radius:8px;margin-top:32px;overflow:hidden}
.sk-opt .sk-rad{margin-right:9px}.sk-opt{display:flex;align-items:center;gap:8px;padding:0 16px;height:50px;font-size:14px;color:#3b3b3b}
.sk-opt+.sk-opt,.sk-cardbody+.sk-opt{border-top:1px solid #e3e3e3}
.sk-opt.on{font-weight:600;color:#1f1f1f;height:50px}
.sk-rad{width:18px;height:18px;border-radius:50%;border:1.5px solid #8a8a8a;box-sizing:border-box;flex:0 0 18px}
.sk-opt.on .sk-rad{border:7px solid #1f1f1f;background:#fff}
.sk-ic{width:30px;height:20px;border-radius:3px;background:#344054;display:flex;align-items:center;justify-content:center;flex:0 0 30px}
.sk-cardbody{padding:4px 16px 12px}
.sk-man{display:inline-block;font-size:12px;color:#777;text-decoration:underline;margin-top:8px}
.sk-co{display:flex;align-items:center;gap:8px;font-size:14px;color:#3b3b3b;margin:17px 0 13px}
.sk-co i{width:15px;height:15px;border:1px solid #9a9a9a;border-radius:3px;display:block;box-sizing:border-box}
.sk-btn{height:54px;border-radius:8px;background:#1f1f1f;color:#fff;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:600}
.sk-fine{font-size:13px;color:#777;text-align:center;margin:12px auto 0;line-height:1.25;max-width:540px}
.sk-fine+.sk-fine{margin-top:14px}
.sk-pow{font-size:13px;color:#777;text-align:center;margin:6px 0 0}
.sk-mt{margin-top:10px}
#hw-wait{position:fixed;left:50%;bottom:22px;transform:translate(-50%,20px);background:#1f1f1f;color:#fff;font:500 16px/1.3 Inter,system-ui,sans-serif;padding:12px 18px;border-radius:10px;opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;z-index:50;max-width:88vw;text-align:center}
#hw-wait.on{opacity:1;transform:translate(-50%,0)}
@keyframes skshine{0%{background-position:100% 0}100%{background-position:-100% 0}}
@media(prefers-reduced-motion:reduce){.sk-price{animation:none}}
</style>"""


def skeleton(p):
    methods = "".join(f'<div class="sk-opt"><span class="sk-rad"></span>{ICON[m]}<span>{m}</span></div>' for m in p["methods"])
    return f"""<div id="hw-skel" aria-hidden="true">
<div class="sk-head"><div class="sk-bar"><span class="sk-brand"><img src="/brand/hinge-care-icon-cream.svg" alt="">Hingewell</span><span class="sk-promo">Promo code &amp; details</span></div>
<p class="sk-name">{p['name']}</p><p class="sk-sub">{p['sub']}</p><span class="sk-price"></span><p class="sk-term">{p['term']}</p></div>
<div class="sk-card">
<div class="sk-wal sk-g">{GPAY}<b>Pay</b></div><div class="sk-wal sk-a">{APPLE}<b>Pay</b></div>
<div class="sk-or">Or pay another way</div>
<span class="sk-lab">Email</span><div class="sk-in">you@example.com</div>
<div class="sk-pm"><div class="sk-opt on"><span class="sk-rad"></span>{ICON['Card']}<span>Card</span></div>
<div class="sk-cardbody"><span class="sk-lab big">Card information</span><div class="sk-stack"><div class="sk-in">1234 1234 1234 1234<span class="sk-brands"><i style="background:#1434CB"></i><i style="background:#EB001B"></i><i style="background:#2E77BC"></i><i style="background:#111"></i></span></div><div class="sk-row2"><div class="sk-in">MM / YY</div><div class="sk-in">CVC</div></div></div>
<span class="sk-lab big sk-mt">Billing details</span><div class="sk-stack"><div class="sk-in">Full name</div><div class="sk-in dark">United States<span class="sk-chev"></span></div><div class="sk-in">Address</div></div>
<span class="sk-man">Enter address manually</span></div>{methods}</div>
<div class="sk-co"><i></i>I&rsquo;m buying on behalf of a company</div>
<div class="sk-btn">Join</div>
<p class="sk-fine">By {p['verb']}, you agree to Hingewell&rsquo;s policies: Terms of Service, Privacy Policy, and Return Policy.</p>
<p class="sk-fine">By continuing, you agree to Whop&rsquo;s Buyer Terms of Service and Privacy Policy.</p>
<p class="sk-pow">Powered by <b style="font-weight:600;color:#888;letter-spacing:-.2px">Whop</b></p>
</div></div><div id="hw-wait" role="status" aria-live="polite"></div>"""


SCRIPT = """<script>(function(){var w=document.getElementById('whop-wrap'),s=document.getElementById('hw-skel'),t=document.getElementById('hw-wait');if(!w||!s)return;
var ua=navigator.userAgent,safari=/Safari\\//.test(ua)&&!/Chrome|CriOS|Chromium|Edg|Android|FxiOS|Firefox/.test(ua);if(safari){var g=s.querySelector('.sk-g');if(g)g.remove()}
var live=false,ht;function go(){if(live)return;live=true;w.classList.add('hw-live');setTimeout(function(){if(s.parentNode)s.remove()},700)}
var cap=setTimeout(go,40000);window.hwReady=function(){clearTimeout(cap);setTimeout(go,10000)};
s.addEventListener('click',function(){if(live||!t)return;t.textContent='The secure form is almost ready. One moment.';t.classList.add('on');clearTimeout(ht);ht=setTimeout(function(){t.classList.remove('on')},2200)});})();</script>"""


def patch(path, p):
    h = path.read_text()
    # 1. drop the video cover: its css, markup and two scripts
    h = re.sub(r'<style id="hw-cover-css">.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<div id="hw-cover".*?</script><script>.*?</script>\s*', '', h, count=1, flags=re.S)
    h = h.replace('<link rel="preconnect" href="https://d2ol7oe51mr4n9.cloudfront.net" crossorigin>', '')
    h = re.sub(r'<link rel="preload" as="image" href="https://d2ol7oe51mr4n9\.cloudfront\.net[^"]*">', '', h)
    assert 'hw-cover' not in h, path
    # 2. look-alike
    h = re.sub(r'<style id="hw-skel-css">.*?</style>', '', h, flags=re.S)
    h = h.replace('</head>', CSS + '</head>', 1)
    h = re.sub(r'<div id="hw-skel".*?<div id="hw-wait"[^>]*></div>', '', h, flags=re.S)
    h = h.replace('<div id="whop-wrap"><div id="whop-checkout"></div></div>',
                  '<div id="whop-wrap">' + skeleton(p) + '<div id="whop-checkout"></div></div>' + SCRIPT, 1)
    assert 'id="hw-skel"' in h and 'hw-live' in h, path
    path.write_text(h)


for k, p in PAGES.items():
    patch(ROOT / f"{k}-checkout.html", p)
    print("ok", k)
