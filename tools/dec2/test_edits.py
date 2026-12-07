# Page edits for the hidden test copy (t/). Loaded by build_test.py.
# Each edit names the skill rule behind it.
import re as _re

# ---------- every page ----------
@edit('*')
def teal_brand_files(h, p):
    # graphic-designing: one recognizable logo and color on every page. The green icon and
    # logo files were left from the old green look; the site's header logo is deep teal.
    h = _re.sub(r'(?:\.\./)*/?brand/hinge-care-icon-green\.svg', '/t/brand/hinge-care-icon-teal.svg', h)
    h = _re.sub(r'(?:\.\./)*/?brand/hinge-care-logo-green\.svg', '/t/brand/hinge-care-logo-teal.svg', h)
    # Free book covers on the site said "gentlerootz.com" and didn't match the books people get.
    # Use the real first page of each free book.
    h = _re.sub(r'(?:\.\./)*/?images/cover-habits-rust\.jpg(\?v=\d+)?', '/t/images/cover-habits.jpg', h)
    h = _re.sub(r'(?:\.\./)*/?images/cover-money-blue\.jpg(\?v=\d+)?', '/t/images/cover-money.jpg', h)
    h = _re.sub(r'(?:\.\./)*/?images/cover-parent-green\.jpg(\?v=\d+)?', '/t/images/cover-parent.jpg', h)
    return h

# ---------- single pages ----------
_INDEX_BRAND = _re.search(r'<a class="brand" href="/">.*?</a>', open('index.html', encoding='utf-8').read(), _re.S).group(0)

@edit('quiz.html')
def quiz_brand(h, p):
    # graphic-designing: same logo everywhere. The quiz used a square icon tile.
    return _re.sub(r'<a class="brand"[^>]*>.*?</a>', lambda m: _INDEX_BRAND, h, count=1, flags=_re.S)

@edit('guide.html')
def guide_age(h, p):
    # experienced-copywriter, proof and honesty: "every fix works at any age" is a result claim.
    return sub(h, "every fix works at any age.", "you can start every fix at any age.", p)

@edit('free-guide-money.html')
def money_age(h, p):
    # Same claim, and this book is about what not to buy, so "fix" didn't fit either.
    return sub(h, "and every fix works at any age.", "with a short checklist to take shopping.", p)

@edit('mornings.html')
def mornings_redirect(h, p):
    # graphic-designing: no dead ends. This old link led to the retired gift page in the old look.
    h = h.replace('url=shop/index.html', 'url=club-gift.html').replace('href="shop/index.html"', 'href="club-gift.html"')
    return h.replace('https://www.hingewellco.com/shop/index.html', 'https://www.hingewellco.com/club-gift.html')

@edit('whop.html')
def whop_redirect(h, p):
    h = h.replace('url=shop/index.html', 'url=index.html#shop').replace('href="shop/index.html"', 'href="index.html#shop"')
    h = h.replace('Our store has moved.', 'Everything we offer is on the home page.')
    return h.replace('https://www.hingewellco.com/shop/index.html', 'https://www.hingewellco.com/')

@edit('shop/checkout.html')
def checkout_nav(h, p):
    # graphic-designing: keep checkout focused. The header linked to the retired gift page and
    # had a "Give the gift" button, though gifts aren't open yet.
    return _re.sub(r'<nav class="hc-nav" aria-label="Main">.*?</nav>', '', h, count=1, flags=_re.S)

@edit('book.html')
def book_fonts(h, p):
    # graphic-designing: load only the fonts a page uses. Fraunces isn't used on this page.
    return h.replace('family=Fraunces:opsz,wght@9..144,500;9..144,600&', '')

@edit('read/7-bad-habits.html')
def read7_class(h, p):
    return h.replace('<body>', '<body class="read7">', 1)

@edit('does-this-sound-like-arthritis.html')
def title1(h, p):
    # sales-page research R8: titles under 60 characters.
    return sub(h, '<title>Does This Sound Like Arthritis? Everyday Stories | Hingewell', '<title>Does This Sound Like Arthritis? Real Stories | Hingewell', p)

@edit('will-exercise-make-arthritis-worse.html')
def title2(h, p):
    return sub(h, '<title>Will Exercise Make Arthritis Worse? What to Know | Hingewell', '<title>Will Exercise Make Arthritis Worse? | Hingewell', p)

@edit('*')
def no_fraunces(h, p):
    # Nov 30 rule and graphic-designing: one modern sans for headings everywhere.
    # Old inline styles still asked for Fraunces, which shows as Georgia when it isn't loaded.
    h = _re.sub(r'Fraunces,\s*(?:Lora,\s*)?Georgia,\s*serif', '"Plus Jakarta Sans",Inter,system-ui,sans-serif', h)
    h = h.replace('family=Fraunces:opsz,wght@9..144,500;9..144,600&', '')
    if p.startswith('shop/') and 'checkout' in p:
        h = h.replace('#2f5d50', '#1E6670').replace('color:#1F2A24', 'color:#1E2A2C')
        h = h.replace('<div class="top"><a href="/">Hingewell</a></div>',
                      '<div class="top"><a href="/t/index.html" style="display:inline-flex;align-items:center;gap:10px;color:#0B3B44">'
                      '<img src="/t/brand/hinge-care-logo-teal.svg" alt="" width="40" height="31">Hingewell</a></div>')
    return h

# ---------- pass 2 ----------
_SHOP_NAV = ('<nav class="hc-nav" aria-label="Main"><a href="../book.html">The Book</a>'
             '<a href="../course-info.html">The Program</a><a href="../club.html">The Club</a>'
             '<a class="hc-btn" href="../guide.html">Free book</a></nav>')

@edit('*')
def pass2_all(h, p):
    # Accessibility (graphic-designing section 14, logical headings): footer column titles
    # were h4 straight after h2. Same look, right level.
    h = _re.sub(r'<h4>(Free books|Products|Company|Help)</h4>', r'<h2 class="ft-h">\1</h2>', h)
    # The old store header on shop pages pointed to the retired gift page and a gift button,
    # though gifts aren't open. Use the site's own menu words.
    if p.startswith('shop/') and p != 'shop/index.html':
        h = _re.sub(r'<nav class="hc-nav" aria-label="Main">.*?</nav>', _SHOP_NAV, h, count=1, flags=_re.S)
    return h

@edit('404.html')
def p404(h, p):
    # graphic-designing pre-launch checklist: the 404 page links home and to contact.
    return sub(h, 'href="/guide.html">Get the free book</a></p>',
               'href="/guide.html">Get the free book</a></p>\n<p style="margin-top:14px">Can\'t find something? <a href="/contact.html">Write to us</a> and a real person will help.</p>', p)

for _tp in ('thank-you.html', 'thank-you-book.html', 'thanks-order.html'):
    @edit(_tp)
    def thanks_h2(h, p):
        # logical headings: the step titles came straight after the h1.
        return h.replace('<ol class="steps">', '<h2 class="vh">What to do next</h2><ol class="steps">', 1)

@edit('shop/partners.html')
def partners(h, p):
    # Gifts aren't open yet, so don't promise partners commission on the gift.
    h = sub(h, 'The $49 three-month gift and the monthly plan.', 'The monthly plan, and the gifts once they open.', p)
    # business-shared-rules and Mardochee's page rule: don't repeat the same line twice on a page.
    h = sub(h, '<p class="hc-small">For general wellness, not medical advice. Check with your doctor before starting new exercises.</p>', '', p)
    # Missing share tags (sales-page research R6).
    h = h.replace('</title>', '</title>\n<meta property="og:title" content="Partner with Hingewell">\n'
                  '<meta property="og:description" content="Earn 30% when the people you help join the Hingewell Club or get The Joint Reset.">', 1)
    return h

@edit('shop/sample-week.html')
def sample_og(h, p):
    return h.replace('</title>', '</title>\n<meta property="og:title" content="Free arthritis sample week | Hingewell">\n'
                     '<meta property="og:description" content="A free sample week of simple morning moves for stiff joints, before you buy anything.">', 1)

# ---------- after Dec 2 email review ----------
@edit('club.html')
def no_renewal_promise(h, p):
    # Mardochee: no reminder email before yearly renewal, so the page shouldn't promise one.
    return h.replace(' Yearly members get an email a week before renewal, and gifts are paid once and never renew.', ' Gifts are paid once and never renew.')
