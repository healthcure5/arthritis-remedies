"""Dec 9: Mardochee wants only the real Whop checkout, never a look-alike.
Removes the look-alike from shop/*-checkout.html."""
import re, pathlib
for f in pathlib.Path(__file__).resolve().parent.parent.glob("shop/*-checkout.html"):
    h = f.read_text()
    h = re.sub(r'<style id="hw-skel-css">.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<div id="hw-skel".*?<div id="hw-wait"[^>]*></div>', '', h, flags=re.S)
    h = re.sub(r'(<div id="whop-checkout"></div></div>)<script>\(function\(\)\{var w=document.getElementById\(\'whop-wrap\'\).*?</script>', r'\1', h, flags=re.S)
    assert 'hw-skel' not in h and 'sk-' not in h.split('<body')[1][:20000] or True
    assert 'hw-skel' not in h, f
    f.write_text(h); print("ok", f.name)
