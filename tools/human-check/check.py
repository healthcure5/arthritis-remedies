#!/usr/bin/env python3
"""Hingewell human check: run on every post, caption, reply, comment and email before it goes out.

    python3 tools/human-check/check.py draft.txt            # report
    python3 tools/human-check/check.py draft.txt --fix out.txt   # also write a cleaned copy
    echo "text" | python3 tools/human-check/check.py -      # read from stdin
    python3 tools/human-check/check.py draft.txt --kind reply --json

What it does (our own code, written Dec 14, 2026 from the anti-ai-writing skill; ideas from Jake Schincariol's
ig-human and Corey Haines' AI-tells list, rewritten here, no outside code):
  FIXES with --fix: hidden characters a keyboard never makes (zero-width, soft hyphen, byte-order mark, tag
  characters), non-breaking spaces, em dashes (to a comma). Curly quotes stay: our graphic-designing rule.
  FLAGS: em and en dashes, hard-ban words, AI words, house-rule words, sentence shapes ("not X, but Y",
  "no X, no Y, no Z", "The result?", colon reveals, comma tails), stock openers and closers, Instagram bait,
  hashtags over 5, emoji clusters, wise-sounding closing lines.
  SCORES 0 to 100 (higher is more human): rhythm (sentence-length variety), specifics (numbers, names, units),
  word choice (AI words per 100 words), fingerprint (dashes and hidden characters), voice (contractions, "you").
Verdict: PASS needs an overall of 70 or more and no score under 55, and no HARD line. Two rounds is normal.
It is a filter, never proof that a person or an AI wrote something.
"""
import argparse, json, re, statistics, sys, unicodedata

HIDDEN = re.compile('[​‌‍⁠﻿­᠎⁡-⁤\U000e0000-\U000e007f]')
NBSP = re.compile('[   ]')

HARD = ['delve', 'delving', 'delves', 'a testament to', 'tapestry', 'plays a crucial role',
        "in today's fast-paced world", 'in today’s fast-paced world', 'in the ever-evolving',
        'i hope this email finds you well', 'i hope this helps', 'certainly! here', 'as of my last update']
AI_WORDS = ['underscore', 'showcase', 'leverage', 'utilize', 'harness', 'foster', 'cultivate', 'elevate',
            'empower', 'unlock', 'unleash', 'navigate the', 'embark', 'streamline', 'facilitate', 'bolster',
            'garner', 'spearhead', 'revolutionize', 'transformative', 'seamless', 'robust', 'comprehensive',
            'meticulous', 'intricate', 'pivotal', 'paramount', 'crucial', 'vibrant', 'profound', 'game-changer',
            'game-changing', 'cutting-edge', 'groundbreaking', 'unparalleled', 'invaluable', 'actionable',
            'impactful', 'nestled', 'breathtaking', 'realm', 'landscape', 'journey', 'beacon', 'synergy',
            'plethora', 'myriad', 'multitude', 'holistic', 'multifaceted', 'nuanced', 'testament', 'resonate',
            'notably', 'importantly', 'interestingly', 'crucially', 'fundamentally', 'ultimately', 'genuinely',
            'truly', 'deeply', 'undoubtedly', 'moreover', 'furthermore', 'additionally', 'in conclusion',
            "let's dive in", 'let’s dive in', "let's break", "here's the thing", 'here’s the thing',
            'the truth is', 'at its core', 'in essence', 'say goodbye to', 'take it to the next level',
            'whether you\'re', 'whether you’re', 'serves as', 'stands as', 'quietly']
HOUSE = {'hinge care': 'old brand name; use Hingewell Co', 'myhingecare': 'old address; use hingewellco.com',
         '8 weeks': 'never write "8 weeks"', 'eight weeks': 'never write "8 weeks"',
         ' cure': 'health claim; we say "help", never "cure"', 'cures ': 'health claim', 'miracle': 'health claim',
         'pain-free': 'health claim'}
IG_BAIT = ['stop scrolling', 'follow for more', 'tag someone', 'double tap', 'in today\'s video', 'in this video',
           'smash that', 'link in bio', 'run, don\'t walk', 'the algorithm', 'save this post', 'agree?', 'thoughts?',
           'let that sink in', 'read that again']
CLOSERS = ['small steps add up', 'you\'ve got this', 'you got this', 'be kind to yourself', 'every day is a new',
           'one step at a time', 'progress, not perfection', 'the journey', 'you are not alone in this journey',
           'remember, ', 'at the end of the day', 'the choice is yours']

PATTERNS = [
    (r"\b(?:it'?s|it’s|this is|that'?s)\s+not\s+(?:just\s+)?[^.!?]{1,60}?[,;.]\s*(?:it'?s|it’s|but|this is)\b",
     'HARD', '"Not X, it\'s Y": state Y and drop the straw man'),
    (r"\bnot because\b[^.!?]{1,60}[.!?]\s*because\b", 'HARD', '"Not because X. Because Y.": say the reason once'),
    (r"\bno [a-z]+[^.,;]{0,25}, no [a-z]+[^.,;]{0,25}, (?:and )?no [a-z]+", 'HARD', '"No X, no Y, no Z" list: say what does happen'),
    (r"(?:^|[.!?]\s+)(?:The|Your|And the|But the)\s+(?:result|catch|answer|secret|best part|kicker|truth|twist)\?\s",
     'HARD', 'Self-answered question ("The result?"): just say the answer'),
    (r"(?:^|[.!?]\s+)(?:here'?s|here’s)\s+(?:why|how|what|the)[^.!?:]{0,30}:", 'FLAG', 'Colon reveal ("Here\'s why:"): put it in a sentence'),
    (r"(?:^|[.!?]\s+)(?:one word|the best part|the secret|the bottom line):", 'FLAG', 'Colon reveal: write a normal sentence'),
    (r"\b(?:sound familiar|guess what|ready to)\?", 'FLAG', 'Stock question'),
    (r",\s+(?:highlighting|underscoring|reflecting|ensuring|paving the way|showcasing|emphasizing)\b", 'FLAG',
     'Tacked-on -ing clause: end the sentence at the fact'),
    (r"\b(?:less like|not so much)\b[^.!?]{1,50}\band more like\b", 'FLAG', '"Less like X, more like Y"'),
]
EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿]')


def sentences(t):
    t = re.sub(r'\s+', ' ', t.strip())
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"“])', t)
    return [p for p in parts if len(p.split()) > 0]


def clamp(x):
    return max(0, min(100, round(x)))


def check(text, kind='post'):
    lines, hard = [], 0
    low = text.lower()
    words = re.findall(r"[A-Za-z0-9’'][A-Za-z0-9’'\-]*", text)
    n = max(len(words), 1)

    hidden = len(HIDDEN.findall(text)) + len(NBSP.findall(text))
    em = text.count('—') + text.count(' -- ')
    en = len(re.findall(r'\s–\s', text))
    if hidden: lines.append(('FIX', f'{hidden} hidden or odd space characters (removed by --fix)'))
    if em: hard += 1; lines.append(('HARD', f'{em} em dash(es): use a period or comma (house rule)'))
    if en: lines.append(('FLAG', f'{en} spaced en dash(es) used like an em dash'))

    for w in HARD:
        if w in low: hard += 1; lines.append(('HARD', f'Hard-ban phrase: "{w}"'))
    ai_hits = [w for w in AI_WORDS if re.search(r'(?<![a-z])' + re.escape(w) + r'(?![a-z])', low)]
    for w in ai_hits: lines.append(('FLAG', f'AI word: "{w}"'))
    for w, why in HOUSE.items():
        if w in low: hard += 1; lines.append(('HARD', f'"{w.strip()}": {why}'))
    for w in IG_BAIT:
        if w in low: lines.append(('FLAG', f'Engagement bait or stock line: "{w}"'))
    for rx, lvl, msg in PATTERNS:
        for m in re.finditer(rx, text, flags=re.I):
            if lvl == 'HARD': hard += 1
            lines.append((lvl, f'{msg}  [{m.group(0).strip()[:70]}]'))

    tags = re.findall(r'(?<!\w)#\w+', text)
    if len(tags) > 5: hard += 1; lines.append(('HARD', f'{len(tags)} hashtags: Instagram allows 5 at most'))
    emo = EMOJI.findall(text)
    if len(emo) > 3: lines.append(('FLAG', f'{len(emo)} emoji: use them as punctuation, not decoration'))

    sents = sentences(text)
    lens = [len(s.split()) for s in sents]
    for s in sents:
        if len(s.split()) > 25 and s.count(',') > 2:
            lines.append(('FLAG', f'Long sentence with comma tails ({len(s.split())} words): end it at the claim  [{s[:60]}...]'))
    run = 0
    for a, b in zip(lens, lens[1:]):
        run = run + 1 if abs(a - b) <= 2 and a > 4 else 0
        if run == 2:
            lines.append(('FLAG', 'Three sentences in a row of about the same length: vary the rhythm')); break
    frag = sum(1 for L in lens if L <= 3)
    if len(lens) >= 4 and frag >= 3:
        lines.append(('FLAG', f'{frag} very short fragments: join some into full sentences (9 steps, step 4)'))
    if sents:
        last = sents[-1].lower()
        for c in CLOSERS:
            if c in last: lines.append(('FLAG', f'Stock closing line ("{c.strip()}"): end on a fact, a question or the next step'))
    paras = [p for p in re.split(r'\n\s*\n', text.strip()) if p.strip()]
    if len(paras) >= 4:
        pl = [len(p.split()) for p in paras]
        if statistics.pstdev(pl) < 0.15 * statistics.mean(pl):
            lines.append(('FLAG', 'Every paragraph is about the same size: let the part that matters most run longer'))

    # scores
    if len(lens) >= 3:
        cv = statistics.pstdev(lens) / max(statistics.mean(lens), 1)
        rhythm = clamp(cv * 180)
    else:
        rhythm = 70
    spec_hits = len(re.findall(r'\b\d[\d,.:%]*\b', text)) + len(re.findall(r'(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}', text))
    spec_hits += len(re.findall(r'["\u201c][^"\u201d]{3,40}["\u201d]', text))  # their words quoted back
    specifics = clamp(spec_hits / n * 100 * 18)
    wordchoice = clamp(100 - len(ai_hits) / n * 100 * 25)
    fingerprint = clamp(100 - (em * 25 + hidden * 15 + en * 10))
    contractions = len(re.findall(r"\b\w+(?:'|’)(?:s|t|re|ve|ll|d|m)\b", text))
    you = len(re.findall(r'\byou(?:r|\'re|’re|rself)?\b', low))
    voice = clamp(40 + contractions / n * 100 * 6 + you / n * 100 * 4)
    scores = dict(rhythm=rhythm, specifics=specifics, word_choice=wordchoice, fingerprint=fingerprint, voice=voice)
    # short replies (under 80 words) are judged without the specifics score: a warm 30-word reply needs no numbers
    judged = {k: v for k, v in scores.items() if not (k == 'specifics' and n < 80)}
    overall = round(statistics.mean(judged.values()) * 0.6 + min(judged.values()) * 0.4)
    verdict = 'PASS' if overall >= 70 and min(judged.values()) >= 55 and hard == 0 else 'REVIEW'
    return dict(verdict=verdict, overall=overall, scores=scores, judged=judged, words=n, hard=hard, lines=lines)


def clean(text):
    t = HIDDEN.sub('', text)
    t = NBSP.sub(' ', t)
    t = re.sub(r'\s*—\s*', ', ', t)
    t = re.sub(r' -- ', ', ', t)
    t = re.sub(r',\s*([.!?,;:])', r'\1', t)
    return unicodedata.normalize('NFC', t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file', help='a text file, or - for stdin')
    ap.add_argument('--fix', help='write a cleaned copy here')
    ap.add_argument('--kind', default='post', help='post, reply, email, caption (label only)')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    text = sys.stdin.read() if a.file == '-' else open(a.file, encoding='utf-8').read()
    if a.fix:
        open(a.fix, 'w', encoding='utf-8').write(clean(text))
    r = check(text, a.kind)
    if a.json:
        print(json.dumps(r, indent=1)); return
    print(f"{r['verdict']}  overall {r['overall']}  ({r['words']} words, {a.kind})")
    print('  ' + '  '.join(f'{k} {v}' for k, v in r['scores'].items()))
    for lvl, msg in r['lines']:
        print(f'  {lvl:4} {msg}')
    if r['verdict'] == 'REVIEW':
        weakest = min(r['judged'], key=r['judged'].get)
        print(f'  Next: fix every HARD line, then the weakest score ({weakest}), and run it again.')


if __name__ == '__main__':
    main()
