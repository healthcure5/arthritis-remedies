"""Dec 6: test page for three ideas borrowed from the AI Advantage and Tony Robbins pages.
Builds a hidden copy of the home page at preview-hero/index.html (noindex). Run from repo root.
Pass --live to apply the same changes to index.html instead (only after Mardochee's OK).
1. Headline about trying hard and still not getting results.
2. The free first step right under the headline.
3. Numbered steps in the "Start free" section."""
import sys, os, re
LIVE = '--live' in sys.argv
OUT = '.' if LIVE else 'preview-hero'
os.makedirs(OUT, exist_ok=True)

def rep(h, old, new):
    assert h.count(old) == 1, (old[:70], h.count(old))
    return h.replace(old, new)

h = open('index.html').read()

h = rep(h, '<h1>Move easier, stay independent, and stop guessing about arthritis.</h1>',
 '<h1>Most people with arthritis are trying something. Not many are getting their mornings back.</h1>'
 '<p class="hero-offer" style="order:1;margin:16px 0 0;font-size:clamp(19px,2vw,21px);font-weight:700;color:#fff">Start with a free book. You can read it in about 15 minutes.</p>')

h = rep(h, '<p class="lede">Clear answers about what helps stiff, sore joints, and a simple plan you can follow every day, even from a chair, so the things you love stay within reach.</p>',
 '<p class="lede">You’ve tried the pills and the creams, maybe a brace or a shot. Here you get clear answers about what really helps stiff, sore joints, and a simple plan you can follow every day, even from a chair.</p>')

h = rep(h, '<p class="eye">Free · start here</p>', '<p class="eye">Step 1 · Free, start here</p>')
h = rep(h, '<p class="eye">The Book</p><h3>The Joint Reset</h3>', '<p class="eye">Step 2 · The Book</p><h3>The Joint Reset</h3>')
h = rep(h, '<p class="eye">The Program</p><h3>The Hingewell Program</h3>', '<p class="eye">Step 3 · The Program</p><h3>The Hingewell Program</h3>')
h = rep(h, '<p class="sub">Every price is shown up front, with no hidden fees.</p>',
 '<p class="sub">Three steps, in order. Take the next one only if the last one helped. Every price is shown up front, with no hidden fees.</p>')

if not LIVE:
    h = re.sub(r'<head[^>]*>', lambda m: m.group(0) + '<base href="/">', h, count=1)
    h = h.replace('</head>', '<meta name="robots" content="noindex, nofollow"></head>', 1)
open(os.path.join(OUT, 'index.html'), 'w').write(h)
print('wrote', os.path.join(OUT, 'index.html'))
