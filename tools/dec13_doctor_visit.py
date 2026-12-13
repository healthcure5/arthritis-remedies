"""Dec 13: build doctor-visit.html (free Doctor Visit One-Pager) from the quiz page's header and footer."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
q = (R / "quiz.html").read_text()
head_end = q.index("<style>")
head = q[:head_end]
head = re.sub(r"<title>.*?</title>", "<title>Doctor Visit Page for Joint Pain: Free and Printable | Hingewell Co</title>", head, flags=re.S)
head = head.replace('href="https://www.hingewellco.com/quiz.html"', 'href="https://www.hingewellco.com/doctor-visit.html"')
desc = "A free tool: answer a few taps and print one page for your doctor with where it hurts, how long mornings stay stiff, what it stops you doing, what you've tried and your top questions. Nothing you type leaves your device."
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', head)
head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Walk into your appointment with your whole story on one page">', head)
head = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="A free, printable visit page for joint pain. Nothing you type leaves your device.">', head)
body_start = q.index("<body>"); hdr_end = q.index("</header>") + 9
foot_start = q.index("<footer"); foot_end = q.index("</footer>") + 9
tail_scripts = '<script src="/doctor-visit.js?v=1" defer></script>\n<script src="/smooth.js?v=2" defer></script>\n<script src="/menu.js?v=12" defer></script>\n<script src="/haptics.js?v=1" defer></script>\n<script src="/lang.js?v=16" defer></script>\n'
page = (head + '<link rel="stylesheet" href="doctor-visit.css?v=1">\n<script>document.documentElement.classList.add(\'js\')</script>\n'
        + '<meta name="twitter:card" content="summary_large_image">\n</head>' + q[body_start:hdr_end] + "\n"
        + (R / "tools/dec13_doctor_visit_body.html").read_text() + q[foot_start:foot_end] + "\n" + tail_scripts + "</body></html>\n")
(R / "doctor-visit.html").write_text(page)
print("wrote", len(page))
