"""Dec 8 voice pass on the three free books (approved sample style).
Applies exact text swaps to tools/dec3/free_books.py and read/7-bad-habits.html. Every fact and safety line stays."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
GRANDMA = ('One more thing before we start. My grandma lived with arthritis, and I watched her guess her way through it. '
           'She had one question for me, “How hungry are you?”, and one answer for everything: “Come downstairs in 30 minutes.” '
           'Most of the fixes in this book take less time than her cooking did.')
S = [
# ---------- 7 Bad Habits
('Maybe the jar lid has started to win, or you’ve begun taking the stairs one at a time and hoping nobody notices.',
 'Maybe the jar lid has started winning, or you take the stairs one at a time and hope nobody’s counting.'),
('About 53 million American adults live with arthritis, and more than half of them are under 65, and many of us were never told',
 'About 53 million American adults live with arthritis, more than half of them are under 65, and most of us were never told'),
('your own two legs, warmth and a few plant remedies with real research behind them. Small things, done most days, add up to easier mornings.',
 'your own two legs, a little warmth and a few plant remedies with real research behind them. Small things, done most days, add up to easier mornings.@@GRANDMA@@'),
('You’ve probably said it to a doctor, a friend, or yourself in the mirror.', 'You’ve probably said it to a doctor, a friend, or the bathroom mirror.'),
('It sounds sensible, and it lets the arthritis off the hook.', 'It sounds sensible, and it lets the arthritis completely off the hook. Arthritis loves that line. It would put it on a T-shirt.'),
('Then a good day comes. You feel like your old self, so you clean the whole house, weed the garden and carry the shopping in one trip.',
 'Then a good day shows up. You feel like your old self, so you clean the whole house, weed the garden and carry every grocery bag in one heroic trip.'),
('Either way, a good night’s sleep has become something that happens to other people.',
 'I sat up through a lot of those quiet-house nights with my grandma. Either way, a good night’s sleep starts to feel like something that happens to other people.'),
('So the soda, the bacon and the beer after work all stay.', 'So the soda, the bacon and the beer after work all keep their reserved seats.'),
('sitting in your shoulders and your jaw all day.', 'parked in your shoulders and your jaw all day.'),
('These seven habits are what guessing looks like.', 'These seven habits are simply what guessing looks like.'),
('and these seven habits are what guessing looks like.', 'and these seven habits are simply what guessing looks like.'),
('In a Tufts study of 204 people with knee arthritis, tai chi helped as much as physical therapy.\',\'On a good day, resist',
 'In a Tufts study of 204 people with knee arthritis, tai chi helped as much as physical therapy.\',\'My grandma is proof that this works, and proof of what’s missing. She made herself move more, and over time it helped. But her exercises weren’t made for her joints, and nobody told her how long or how often to keep at them, so the progress came slower than it should have. Moving is the medicine. Knowing exactly which moves, and how much, is the dose.\',\'On a good day, resist'),
('<h2>You don’t have to work this out alone</h2></div>\'\n \'<p>That’s why <i>The Joint Reset</i> exists. The seven fixes will take you a long way, but you probably finished reading with new questions:</p>\'\n \'<ul class="ticks"><li>Which remedies are worth trying for my kind of arthritis?</li>',
 '<h2>You don’t have to guess anymore</h2></div>\'\n \'<p>The seven fixes will take you further than you think. But if you’re like most people, you finished with new questions:</p>\'\n \'<ul class="ticks"><li>Which moves are right for my joints, and how long should I do them?</li><li>Which remedies are worth trying for my kind of arthritis?</li>'),
('<li>What do I actually cook this week?</li></ul>\'\n + offer(\'Get The Joint Reset\',\'https://www.hingewellco.com/book.html\',\'That’s less than one month of most joint supplements, and you keep it for good.\'',
 '<li>What do I actually cook this week?</li></ul>\'\n \'<p>Those are the exact questions my grandma and I never had answers to. We knew moving helped. We just didn’t know which moves, or how much, so we guessed. <i>The Joint Reset</i> is the book I wish she’d had: relief for today right at the front, the steps that suit your kind of arthritis, and exactly what to do and for how long, so you stop guessing and start getting better.</p>\'\n + offer(\'Get The Joint Reset\',\'https://www.hingewellco.com/book.html\',\'That’s less than one month of most joint supplements, and you keep it for good. It lands in your inbox in a minute or two. In Grandma’s terms, that’s well under 30 minutes.\''),
# ---------- 7 Things Not to Buy
('Years of trying, and the stairs still aren’t any easier.\',\'Arthritis products fill whole aisles',
 'Years of trying, and the stairs still aren’t any easier.\',\'My grandma and I tried things too. Massage was one of them, and honestly, it didn’t seem to do much. What helped her was moving more, slowly, over time. I wish someone had handed us a list like this one first.\',\'Arthritis products fill whole aisles'),
('Read them all before you turn to the second half, which covers what does help. Most of it costs little or nothing.\'))',
 'Read them all before you turn to the second half, which covers what does help. Most of it costs little or nothing.\',\'@@GRANDMA2@@\'))'),
('Plenty of people take it for years on hope alone.', 'Plenty of people take it for years on hope alone. Hope is a lovely thing. It just isn’t a supplement.'),
('copper knee sleeves and copper socks, usually sold with a story from someone who swears by theirs.',
 'copper knee sleeves and copper socks. If you have a body part, someone sells it in copper, usually with a story from a person who swears by theirs.'),
('for a machine that ends up in the closet.', 'for a machine that ends up living in the closet.'),
('<h2>You know what to stop buying. Here’s what to do instead, step by step.</h2></div>\'\n \'<p>Skipping the waste is half the job. The other half is knowing what to put in its place, and that’s where most people get stuck:</p>\'\n \'<ul class="ticks"><li>Which remedies',
 '<h2>You know what to stop buying. Here’s what to do instead, step by step.</h2></div>\'\n \'<p>Skipping the waste is half the job. The other half is knowing what to put in its place, and that’s where most people get stuck:</p>\'\n \'<ul class="ticks"><li>Which moves are right for my joints, and how long should I do them?</li><li>Which remedies'),
('<li>What do I cook this week?</li></ul>\'\n + offer(\'Get The Joint Reset\',\'https://www.hingewellco.com/book.html\',\'That’s less than one month of most joint supplements, and you keep it for good.\'',
 '<li>What do I cook this week?</li></ul>\'\n \'<p>My grandma and I spent money on guesses. What we were missing was a plan: which moves for her joints, how long, how often, and what to eat and skip. <i>The Joint Reset</i> is that plan, with relief for today right at the front, so the next thing you spend on actually pays you back.</p>\'\n + offer(\'Get The Joint Reset\',\'https://www.hingewellco.com/book.html\',\'That’s less than one month of most joint supplements, and you keep it for good. It lands in your inbox in a minute or two. In Grandma’s terms, that’s well under 30 minutes.\''),
# ---------- 7 Well-Meant Mistakes
('There’s no blame here. Most of us have said every one.\'', 'There’s no blame here. Most of us have said every one, some of us before breakfast.\''),
('a husband or wife who doesn’t quite get it comes up all the time.\'))',
 'a husband or wife who doesn’t quite get it comes up all the time.\',\'I come at this as a grandson. My grandma lived with arthritis, and on her worst nights she was in too much pain to sleep, so I sat up with her. I said some of the things on these pages before I knew better. Those long nights taught me that being there says more than any advice.\'))'),
('Most people with arthritis have already been handed a hundred ideas: the turmeric post, the article, the bottle someone swore by. One more can feel like homework.',
 'Most people with arthritis have already been handed a hundred ideas: the turmeric post, the article, the bottle someone swore by. One more can feel like homework, and nobody signed up for homework at this age of life.'),
('<p>You now know what to say. But your parent still faces stiff mornings on their own, with questions you can’t always answer:</p>',
 '<p>You now know what to say. But your parent still faces stiff mornings on their own, and long nights too. I know those nights; I sat up through plenty with my grandma. They come with questions you can’t always answer:</p>'),
('<li>What should I eat for this kind of arthritis?</li></ul>\'\n + offer(',
 '<li>What should I eat for this kind of arthritis?</li><li>Which moves are safe for my joints, and how long should I do them?</li></ul>\'\n \'<p>That last one was our missing piece. My grandma moved more and it helped, slowly, but nobody told her which moves suited her joints or how long to keep at them. <i>The Joint Reset</i> answers all of it in plain words, so on the mornings you can’t be there, they still know exactly what to do.</p>\'\n + offer('),
]
S2 = [('@@GRANDMA@@','</p><p>'+GRANDMA)]  # inside P(): the BH intro is one P() call with three strings
def apply(path, pairs, html_mode=False):
    t = open(path).read(); miss = []
    for a, b in pairs:
        b = b.replace('@@GRANDMA@@', ('\',\'' if not html_mode else '</p><p>') + GRANDMA)
        b = b.replace('@@GRANDMA2@@', 'Before we start, one thing about my grandma. Whenever she asked if I was hungry, the next words were always “Come downstairs in 30 minutes.” She was never late. I promise the same for this book: what helps is quicker and cheaper than what’s on your shelf.')
        if html_mode: a, b = a.replace('\',\'', '</p><p>'), b.replace('\',\'', '</p><p>')
        if a in t: t = t.replace(a, b, 1)
        else: miss.append(a[:70])
    open(path, 'w').write(t); return miss
if __name__ == '__main__':
    m = apply(os.path.join(ROOT, 'tools/dec3/free_books.py'), S)
    print('free_books.py misses:', m)
