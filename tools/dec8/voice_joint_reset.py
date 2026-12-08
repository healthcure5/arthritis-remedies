"""Dec 8 voice pass on The Joint Reset (approved sample style). Exact swaps on read/the-joint-reset.html.
Facts, numbers and safety lines are untouched. Then rebuild the PDF with tools/dec2/build_book_pdf.py."""
import os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'read/the-joint-reset.html')

WHY = ''.join(f'<p>{x}</p>' for x in [
 "My grandma had a question she asked me more than any other. She'd find me wherever I was in the house and ask, \"Are you hungry?\" I'd say yes. Then came the follow-up, the one that really mattered to her: \"How hungry?\"",
 "It didn't matter what I answered. She'd nod, say, \"Come downstairs in 30 minutes,\" and walk out the door. Thirty minutes later there was food. Every time. That was Grandma.",
 "Then arthritis moved in, and it didn't ask how hungry anybody was.",
 "I watched her walk less like herself. Steps she used to take without thinking started to need thinking. And the nights were the worst part. She'd lie awake in pain, unable to fall asleep, and I'd sit up with her. If you've done that for someone you love, you know how long those hours are. If you've been the one lying awake, you know it even better.",
 "She didn't give up, and I want you to know that first. She made the effort to move more. She worked at her exercises to win back some of what she'd lost. We tried massage, too. Honestly, it didn't seem to do much.",
 "The movement was different. It helped. Not a lot at first, and not fast, but over time it helped. Looking back, the trouble wasn't that moving didn't work. It was that nobody gave her moves made for her joints, or told her how long and how often to keep at them. We were guessing. Guessing is slow, and slow is hard to stick with when you hurt.",
 "That's why this book exists. I put everything I wish we'd had back then in one place, in plain words: what eases pain today, what helps your joints heal over time, and exactly what to do and for how long. You shouldn't have to guess the way we did.",
 "So here's my version of Grandma's question. How tired are you of stiff mornings and long nights? However you answer, the book is ready for you. You don't even have to wait 30 minutes."])

S = [
# Before you begin
("Try the cream your neighbor swears by. Hurting is tiring enough.",
 "Try the cream your neighbor swears by. Your neighbor means well. Your neighbor is also not a rheumatologist. Hurting is tiring enough."),
# Why your joints hurt
("So every bend and stretch is a meal for your cartilage, and long spells of rest leave it hungry.",
 "So every bend and stretch is a meal for your cartilage, and long spells of rest leave it hungry. My grandma always asked me how hungry I was. Ask your cartilage, and the answer never changes: very."),
# Myths
("You'll hear these from friends, online, and sometimes in the doctor's waiting room.",
 "You'll hear these from friends, online, and sometimes in the doctor's waiting room. A few of them have been passed around longer than the magazines in that waiting room."),
# Movement
("Stillness is what makes joints stiffer, weaker and sorer.</p>",
 "Stillness is what makes joints stiffer, weaker and sorer.</p><p>I watched this with my grandma. When arthritis changed the way she walked, she didn't give up. She made herself move more, and over time it helped her win back some of what she'd lost. What held her back was that nobody gave her moves made for her joints, or told her how long and how often to do them. This chapter, and the movement guide later on, are the parts we were missing.</p>"),
# Food
("A serving was ten to twelve cherries, and frozen ones count.",
 "A serving was ten to twelve cherries, and frozen ones count. Eating them straight from the bag is between you and your freezer."),
# Supplements
("The supplement aisle makes a lot of promises.",
 "The supplement aisle makes a lot of promises, and the labels sound very sure of themselves for something that has never met your knees."),
# Nights (approved sample)
("For some people the day is the easy part. You keep busy, you keep moving, and your joints mostly behave. Then the house goes quiet. There's nothing left to take your mind off it, and a knee or a shoulder you barely noticed at lunch starts to throb.",
 "For a lot of people, the day is the easy part. You keep busy, you keep moving, and your joints mostly behave themselves. Then the house goes quiet. The TV's off, the dishes are done, and a knee or a shoulder you barely noticed at lunch decides it finally has your full attention."),
("Maybe you've started sleeping on the sofa because the bed hurts more. Maybe you lie awake at three in the morning, counting the hours until the alarm. It's easy to decide",
 "Maybe you've started sleeping on the sofa because the bed hurts more. Maybe you know 3 a.m. better than you'd like, lying there doing math: if I fall asleep right now, I'll still get four hours. I know those nights. I sat up through a lot of them with my grandma, and the clock never once moved faster because we watched it.</p><p>It's easy to decide"),
("keeps your joints from setting for the night.", "keeps your joints from setting like concrete for the night."),
("the big shop,", "the big grocery run,"),
("which is exactly when you need it most.</p>", "which is exactly when you need it most. It's a terrible roommate: helpful at first, then up at 2 a.m. making noise.</p>"),
("A pillow or two in the right place takes care of much of it.", "A pillow or two in the right place takes care of much of it. Think of your pillows as the night crew."),
("It only starts the sums.", "It only starts the math."),
("That way your bed stays linked with sleep.", "That way your bed stays linked with sleep, not with staring at the ceiling."),
("<p>Some nights will still be long. You'll meet them with a plan now, and every better night makes the next morning easier. The warm-up in",
 "<h3>Tonight</h3><p>Some nights will still be long. You'll meet them with a plan now, and every better night makes the next morning easier. Pick one thing from this chapter for tonight, just one. The pillow between the knees is a good place to start. It takes ten seconds and costs nothing.</p><p>If I could go back, this is what I'd hand my grandma: one small thing for tonight, and someone to check the next day whether it helped. This chapter gives you the first part. The second part is what the Hingewell Program is for. There's more about it at the end of the book. For now, the warm-up in"),
# Four weeks
("If you'd like someone to walk you through each day, that's what the Hingewell Program is for.",
 "If you'd like someone to walk you through each day, and check in the next day, that's what the Hingewell Program is for."),
# Movement guide
("Rather be shown than told? Reading a move is one thing, and watching someone do it is easier.",
 "Rather be shown than told? This is the part my grandma never had: someone showing her which moves suited her joints, and how long to keep at them. Reading a move is one thing, and watching someone do it is easier."),
# Kitchen
("Cook double and freeze half, so a meal is waiting on the days your joints need a rest.",
 "Cook double and freeze half, so a meal is waiting on the days your joints need a rest. Future you will be grateful, and future you is hard to impress."),
# You made it
("It has carried you a long way, and it answers kindness more than you might think.</p>",
 "It has carried you a long way, and it answers kindness more than you might think.</p><p>My grandma used to send me off with \"Come downstairs in 30 minutes,\" and there was always something good waiting. Your joints work slower than her kitchen did, but the idea holds. Keep showing up, and something good will be waiting.</p>"),
# Program chapter
("It takes the routine in this book and walks you through it, one small step a day, at the pace your body sets.</p>",
 "It takes the routine in this book and walks you through it, one small step a day, at the pace your body sets.</p><p>It's the part my grandma and I were missing. She moved more and it helped, but nobody chose the moves for her joints or checked in the next day. If someone had, I think her progress would have come a lot sooner.</p>"),
("The Program is the part that asks you the next day whether you did.", "The Program is the part that asks you the next day whether you did. Politely. Mostly."),
("Want company month after month?", "Want company once the Program is done?"),
# Story
("I knew that feeling from watching my grandmother, and it's why I wrote this book.",
 "I knew that feeling from the nights I sat up with my grandma while she was in too much pain to sleep, and it's why I wrote this book."),
]

def variants(s):
    yield s
    yield s.replace("'", '&#39;')
    yield s.replace("'", '’')
    yield s.replace('"', '&quot;').replace("'", '&#39;')

def main():
    t = open(P).read(); miss = []
    # Why I wrote this book: replace the section body
    m = re.search(r'(<section id="why-i-wrote-this-book">.*?<h2>Why I wrote this book</h2>)(.*?)(</section>)', t, re.S)
    t = t[:m.start(2)] + WHY + '<p>Andre</p>' + t[m.end(2):]
    for a, b in S:
        done = False
        for va, enc in zip(variants(a), ['plain', 'ent', 'curly', 'q']):
            if va in t:
                vb = {'plain': b, 'ent': b.replace("'", '&#39;'), 'curly': b.replace("'", '’'), 'q': b.replace('"', '&quot;').replace("'", '&#39;')}[enc]
                t = t.replace(va, vb, 1); done = True; break
        if not done: miss.append(a[:70])
    open(P, 'w').write(t)
    print('misses:', miss)
if __name__ == '__main__': main()
