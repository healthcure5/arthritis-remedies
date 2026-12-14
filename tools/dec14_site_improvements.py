"""Dec 14 website improvements (start page, matched free-book boxes, easier free-book forms, GA sign_up).
   python3 tools/dec14_site_improvements.py preview  -> hidden copies in /preview-dec14/ (noindex)
   python3 tools/dec14_site_improvements.py live     -> applies the same changes to the real pages"""
import re, sys, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
MODE = sys.argv[1]
OUT = R / "preview-dec14" if MODE == "preview" else R
OUT.mkdir(exist_ok=True)
INLINE = {"ankylosing-spondylitis":"general","arthritis-pain-at-night":"nights","arthritis-words-explained":"general","castor-oil-pack-for-joints":"money",
 "does-cold-weather-make-arthritis-worse":"general","does-glucosamine-or-turmeric-help-arthritis":"money","does-this-sound-like-arthritis":"general",
 "dropping-things-and-opening-jars":"hands","gentle-exercises-for-arthritis-seniors":"general","gifts-for-a-parent-with-arthritis":"parent","gout":"general",
 "heat-or-ice-for-arthritis":"general","help-parent-with-arthritis":"parent","joint-pain-what-does-it-mean":"general","morning-joint-stiffness":"mornings",
 "osteoarthritis":"general","parent-wont-do-their-exercises":"parent","psoriatic-arthritis":"general","rheumatoid-arthritis":"general",
 "stiff-hands-in-the-morning":"hands","stiff-hips-and-knees-when-walking":"stairs","tried-everything-nothing-works":"money","types-of-arthritis":"general",
 "why-are-stairs-so-hard-with-arthritis":"stairs","will-exercise-make-arthritis-worse":"general"}
FORMS = {"guide":"guide-habits","free-guide-money":"guide-money","free-guide-parent":"guide-parent"}

def preview_head(h):
    h = h.replace("<head>", '<head>\n<base href="/"><meta name="robots" content="noindex, nofollow">', 1)
    return re.sub(r'<link rel="canonical"[^>]*>', '', h)

def article(name, kind):
    h = (R / f"{name}.html").read_text()
    if "hw-moments.js" not in h:
        h = re.sub(r"\s*</body></html>\s*$", f'\n<script src="/hw-moments.js?v=1" data-inline="{kind}" defer></script></body></html>\n', h)
    assert "hw-moments.js" in h, name
    return h

def form_page(name, method):
    h = (R / f"{name}.html").read_text()
    h = h.replace('<label for="first">First name</label>', '<label for="first">First name <span style="font-weight:400">(optional)</span></label>')
    h = re.sub(r'<label class="check" for="tips"><input id="tips" type="checkbox" name="Wants tips by email" value="Yes"><span>[^<]*</span></label>',
               '<input type="hidden" name="Wants tips by email" value="Yes"><p class="fine" style="margin:0 0 4px">We\'ll email you the book, then joint-care tips. One click stops them.</p>', h)
    NEWV = "if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email)){msg='Please check your email address so we know where to send the book.';}\n"
    h = re.sub(r"if\(!first\|\|![^\n]*\n(else if\(!document\.getElementById\('tips'\)[^\n]*\n)?", lambda m: NEWV, h)
    h = h.replace("if(f.querySelector('[name=\"_honey\"]').value!==''||Date.now()-t0<2500){return;}",
                  "if(f.querySelector('[name=\"_honey\"]').value!==''){return;}var bt=f.querySelector('button[type=submit]');if(bt){bt.disabled=true;bt.textContent='Sending\\u2026';}"
                  f"try{{if(typeof gtag==='function'){{gtag('event','sign_up',{{method:'{method}',transport_type:'beacon'}});gtag('event','generate_lead',{{method:'{method}',transport_type:'beacon'}});}}}}catch(x){{}}")
    h = h.replace("ml.append('fields[name]',first);", "if(first){ml.append('fields[name]',first);}")
    for bad in ['id="tips"', "Date.now()-t0<2500", "getElementById('tips')"]:
        assert bad not in h, (name, bad)
    assert "gtag('event','sign_up'" in h and "(optional)" in h and "if(first){ml.append" in h, name
    return h

for n, k in INLINE.items():
    h = article(n, k)
    (OUT / f"{n}.html").write_text(preview_head(h) if MODE == "preview" else h)
for n, m in FORMS.items():
    h = form_page(n, m)
    (OUT / f"{n}.html").write_text(preview_head(h) if MODE == "preview" else h)
s = (R / "tools/dec14_start_page.html").read_text()
(OUT / "start.html").write_text(preview_head(s) if MODE == "preview" else s)
print(MODE, "done:", len(INLINE), "articles,", len(FORMS), "form pages, start.html ->", OUT)
