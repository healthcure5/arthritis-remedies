#!/usr/bin/env python3
"""Rebuild read/the-joint-reset.pdf from read/the-joint-reset.html (letter pages, page numbers, old cover kept).
Run from the repo root: python3 tools/dec2/build_book_pdf.py"""
import re, subprocess, threading, http.server, socketserver, functools, pathlib, sys
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "read" / "the-joint-reset.html"
OUT = ROOT / "read" / "the-joint-reset.pdf"
PORT = 8765
CSS = """
@page{size:letter;margin:.95in 1.05in 1in}
html,body{background:#fff!important}
.top,.hero,.screen-only{display:none!important}
main{max-width:none!important;margin:0!important;padding:0!important;font-size:12.6pt!important;line-height:1.6!important}
section{border-top:0!important;margin-top:0!important;padding-top:0!important;break-before:page}
main>section:first-of-type{break-before:page}
h2,h3,.eye{break-after:avoid}p,li{orphans:3;widows:3}li,tr,figure{break-inside:avoid}
.ph img{height:3.4in!important;aspect-ratio:auto!important;max-height:none!important}
.pn,.pg{display:inline!important}
a{color:inherit;text-decoration:none}
.mk{position:absolute;font-size:1px;color:transparent}
"""
FOOT = '<div style="width:100%;text-align:center;font:7pt Helvetica,Arial,sans-serif;color:#777">The Joint Reset · <span class="pageNumber"></span></div>'

def render(page, pages, markers, path):
    page.goto(f"http://127.0.0.1:{PORT}/read/the-joint-reset.html", wait_until="load")
    page.add_style_tag(content=CSS)
    page.evaluate("""([pages,markers])=>{
      const m=document.querySelector('main');
      const blank=document.createElement('div');blank.innerHTML='&nbsp;';m.insertBefore(blank,m.firstChild);
      document.querySelectorAll('.pn').forEach(e=>{e.textContent=pages[e.dataset.for]||'000'});
      document.querySelectorAll('.pg').forEach(e=>{e.textContent=' (page '+(pages[e.dataset.for]||'000')+')'});
      if(markers)document.querySelectorAll('main section[id]').forEach(s=>{const k=document.createElement('span');k.className='mk';k.textContent='QQ'+s.id+'QQ';const h=s.querySelector('h2');h.insertBefore(k,h.firstChild)});
    }""", [pages, markers])
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(800)
    page.pdf(path=path, format="Letter", print_background=True, display_header_footer=True,
             header_template="<span></span>", footer_template=FOOT, prefer_css_page_size=True)

def find_pages(path):
    n = len(PdfReader(path).pages); out = {}
    for i in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), path, "-"], capture_output=True, text=True).stdout
        for sid in re.findall(r"QQ([a-z0-9-]+)QQ", t.replace("\n", "")):
            out.setdefault(sid, str(i))
    return out

H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
H.log_message = lambda *a: None
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", PORT), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page()
    pg.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url else r.abort())
    render(pg, {}, True, "/tmp/jr1.pdf"); pages = find_pages("/tmp/jr1.pdf")
    render(pg, pages, True, "/tmp/jr2.pdf"); pages2 = find_pages("/tmp/jr2.pdf")
    assert pages == pages2, "page numbers moved between passes"
    render(pg, pages2, False, "/tmp/jr3.pdf")
    b.close()
srv.shutdown()
ids = re.findall(r'<section id="([^"]+)"', SRC.read_text())
missing = [i for i in ids if i not in pages2]
assert not missing, missing
old = PdfReader(str(OUT)); new = PdfReader("/tmp/jr3.pdf")
w = PdfWriter(); w.add_page(old.pages[0])
for q in new.pages[1:]: w.add_page(q)
w.add_metadata({"/Title": "The Joint Reset", "/Author": "Hinge Care"})
w.write("/tmp/jr-final.pdf")
print(len(new.pages), "pages;", pages2)
if "--write" in sys.argv:
    OUT.write_bytes(open("/tmp/jr-final.pdf", "rb").read()); print("written")
