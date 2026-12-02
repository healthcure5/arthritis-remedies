# Rewritten email copy for the test previews (Dec 2). Loaded by email_previews.py.
# Skills: happy-writer (reader, one feeling, personality), ghostwriter (one person to one person),
# experienced-copywriter (grip the subject, preview and first two lines; plain where it's a delivery),
# anti-ai-writing last. Links and the book sit at the bottom unless noted.
import json as _json

def sign(close='Andre'):
    return (f'<p style="{P.replace("0 0 20px","0 0 4px")}">{close}</p>' if close else '') + \
           f'<img src="{SITE}/images/email/signature-andre.png" width="170" alt="Andre" style="display:block;width:170px;height:auto;margin:0 0 26px">'
def ps(t): return f'<p style="{P}"><b>P.S.</b> {t}</p>'
def rule(): return '<div style="border-top:1px solid #E3E3E3;margin:6px 0 22px"></div>'
def small(t): return f'<p style="font:16px/26px Arial,Helvetica,sans-serif;color:#444;margin:0 0 20px">{t}</p>'

E = {}
def add(key, when, who, subject, pre, body, why, changed):
    E[key] = dict(when=when, who=who, subject=subject, pre=pre, body=body, why=why, changed=changed)

JR = f'{SITE}/images/cover-joint-reset-green.png'
FREE = "You're receiving this because you asked for the free book at Hinge Care."
BOOK = "You're receiving this because you bought The Joint Reset from Hinge Care."
PROG = "You're receiving this because you joined the Hinge Care Program."
CH = "You're receiving this because you joined the free Easier Mornings challenge at Hinge Care."
GUIDE = "You're receiving this because you asked for a free book at Hinge Care."
CLUB = "You're receiving this because you're a member of the Hinge Care Club. Need a break? Reply and tell me, and I'll help you pause or cancel."
PJP = "You're receiving this because you started your Personal Joint Plan at Hinge Care."

# ---------------- Free book series ----------------
add('free-1', 'Right after sign-up', 'New reader, a little skeptical, curious. Feeling: curiosity.',
 'Your free book, and the habit that fools everyone', "It's at the bottom. Read this part first.",
 HI + p("Your copy of 7 Bad Habits for Arthritis is at the bottom of this email. Before you scroll, one thing.")
 + p("Habit two fools almost everyone. You rest a sore joint for days because it feels like the sensible thing. Then a good day comes, you catch up on everything at once, and you spend the next two days paying for it.")
 + p("If you've ever given a good Saturday to the garden and spent Sunday on the couch, that one's yours.")
 + p("Read the book with a cup of tea, then hit reply and tell me which of the seven you caught yourself doing. Most people find two. I read every reply.")
 + p("Tomorrow I'll send you a check you can do with a clock. It takes ten seconds and tells you something about your mornings most people never notice.")
 + sign('Andre') + ps("If this landed in Promotions, drag it to your main inbox so tomorrow's note finds you.")
 + rule() + cover('/t/images/cover-habits.jpg', 'Cover of 7 Bad Habits for Arthritis') + btn('Open your free book', '#'), FREE,
 'New opening that pays off right away with a real habit from the book (habit two). Book and button moved to the bottom. Tease for tomorrow kept.')

add('free-2', 'Day 1', 'Same reader, now wants something useful. Feeling: curiosity, then confidence. Plain and practical.',
 'Look at the clock tomorrow morning', 'Ten seconds and two numbers.',
 HI + p("Here's the check I promised. You need a clock and two glances.")
 + p("Tomorrow, note the time when you get out of bed. Note it again when moving stops feeling like work.")
 + p("If the gap is under about <b>30 minutes</b>, it usually points to osteoarthritis, the kind that gets more common with age. Warmth and moving around tend to shorten it.")
 + p("If it runs longer, or a joint is warm and sore even while you're resting, that points to inflammation. Rheumatoid arthritis, psoriatic arthritis and gout can start this way, and they do much of their damage early. That kind needs a doctor, and soon.")
 + p("Write both times down for a few mornings. Doctors ask about morning stiffness, and most of us answer with a shrug. You'll walk in with real numbers.")
 + p('If it\'s your mom\'s or dad\'s mornings you worry about, forward this. "How long does the stiffness last?" is an easier question than "Are you okay?"')
 + sign('Andre') + ps("Reply with your two times if you like. I'm curious what you find."), FREE,
 'Rewritten as a plain how-to: shorter subject, clock check first. "Wear and tear" became osteoarthritis. No product link in this one; it\'s pure value.')

add('free-3', 'Day 3', 'Reader who wants to know who is writing. Feeling: belonging. Slow and honest.',
 "My grandmother's kitchen table", 'Why I started all this.',
 HI + p("A couple of years ago I was living with my grandmother while arthritis took more and more of her days.")
 + p("I wanted to help and had no idea how. The pharmacy shelf had an answer for everything, and nobody could tell us which of those answers were worth the money.")
 + p("So I started reading. Studies, old remedy books, and people in patient forums who had found their way back to easier mornings. The more I read, the clearer one thing got: a handful of remedies have real evidence behind them, and a lot of what's sold for joints doesn't.")
 + p("The Joint Reset is what I wish we'd had on her kitchen table. Which remedies deserve your time. Which ones you can stop paying for. And a plan you can start on a Monday.")
 + p("I'm telling you this so you know who's on the other end of these emails. It's me, and I read what you send back.")
 + sign('Andre') + rule() + small('If you\'d like to see what\'s in it:') + btn('See which remedies earn your money', '#'), FREE,
 'Tighter story, ends on who is writing. The book link is a quiet line at the bottom instead of a sales button in the middle.')

add('free-4', 'Day 5', 'Reader starting to hope. Feeling: hope. Short and personal, asks for a reply.',
 'What do you want back by spring?', 'Write it on a sticky note tonight.',
 HI + p("Quick question, and I'd like a real answer: what's one thing you want to do more easily by spring?")
 + p("Kneeling in the garden. Getting down on the floor with a grandchild, and back up without hunting for something to hold. Carrying the laundry upstairs in one trip.")
 + p("Write yours on a sticky note and put it on the fridge. Habits stick better when you can see what they're for.")
 + p("Then tonight, give your pain a number from 0 to 10 and write it under the note. A week from now you'll know whether what you're trying is working, instead of guessing.")
 + p("That's how the first week of The Joint Reset starts, by the way. Each week adds one small layer, so by the end of the month the routine is yours.")
 + p("Hit reply and tell me what's on your note. I mean it.")
 + sign('Andre') + rule() + btn('See the four-week plan', '#'), FREE,
 'Opens with a direct question and asks for a reply. The book comes up once, in passing, with the button at the bottom.')

add('free-5', 'Day 7', 'Reader with a cupboard of half-used bottles. Practical buyer. Feeling: relief.',
 'The Joint Reset costs less than a month of pills', 'What to keep, what to skip, what to do on a bad morning.',
 HI + p("Count the bottles in your cupboard that you bought for your joints. Now count the ones you'd swear are doing something.")
 + p("For most people the second number is smaller. That gap is money, every month, and the worse part is not knowing which ones to drop.")
 + p("The Joint Reset sorts it out. It goes through dozens of remedies, from food and herbs to supplements, warm packs and movement, and gives a plain verdict on each with the study behind it. Then it gives you something to do with what you've learned:")
 + ul(["Know which bottles to stop buying, and which may be worth keeping.", "Looser mornings, from a short warm-up and chair moves.",
       "A plan for flare days, and a clear line on when to call your doctor.", "A shopping list and eight recipes that go easy on sore hands.",
       "Four weeks, one small layer at a time, so it sticks."])
 + p("It's $17, paid once. That's less than a month of many joint supplements, and you keep it. If it isn't for you, reply within 30 days and you get every cent back.")
 + sign('Andre') + ps("The last chapter is about real people, found in patient forums and news stories, who got their mornings back. It's a good one to save for a bad day.")
 + rule() + cover(JR, 'Cover of The Joint Reset') + btn('Get the book · $17', '#'), FREE,
 'Opens on the reader\'s own cupboard (problem, then cost), price given a reason. Book and button at the bottom.')

add('free-6', 'Day 9', 'Skeptical reader, tired of being sold to. Feeling: understood. Dry and honest.',
 '"I\'ve tried everything"', 'Fair enough. Here\'s my honest answer.',
 HI + p("If you've lived with sore joints for a while, you've probably tried a lot. Creams. A copper bracelet. The supplement your neighbor swore by. After enough of that, trying one more thing gets tiring all by itself.")
 + p("I'm not going to argue with that feeling. It's earned.")
 + p("What I will say is this. Most people try ten things at once, so they never find out which one helped. The Joint Reset starts you on the few with the best evidence, one at a time, so you can actually tell.")
 + p("People also ask if they can use it instead of their medicine. No. Any change to a medicine goes through your doctor. The book sits alongside your doctor's care, and it'll help you walk into your next visit with better questions.")
 + p("If you try it and it doesn't earn its place, reply within 30 days and I'll refund you. Your free book is yours either way.")
 + sign('Andre') + ps("Did you try one of the fixes from the free book? Tell me how it went, good or bad.")
 + rule() + btn('Get the book · $17', '#'), FREE,
 'Leads with the reader\'s doubt and doesn\'t argue with it (Voss). Straighter tone, less warm.')

add('free-7', 'Day 12', 'Reader who knows what helps but struggles to keep doing it. Feeling: relief. Program bridge.',
 'Knowing what helps is the easy part', 'The hard part is a cold morning after a bad night.',
 HI + p("You've picked up a lot about stiff joints over the last two weeks. Knowing what helps is the easy part.")
 + p("The hard part is a cold Tuesday after a bad night, when the warm-up feels like one more chore. A flare comes, the good habits slip, and getting back feels like starting over.")
 + p("That gap is what the Hinge Care Program is for. It turns what you've read into something you do, a day at a time, with a calm voice talking you through each move, until moving feels like yours again.")
 + ul(["Mornings that start with moving instead of waiting for your body to catch up.", "Help that fits your kind of arthritis, so you stop trying everything at once.",
       "A bad day that stays one bad day, instead of undoing a good week.", "Your own numbers showing it's getting easier."])
 + p("It's $97, paid once, or $77 if you have the book. That's about $4 a lesson, and it's yours to keep. Try it for 30 days, and if it isn't right, you get your money back. Nothing renews.")
 + sign('Andre') + rule() + btn('See the Program', '#'), FREE,
 'Same idea, cleaner opening, Tuesday scene. "$4 a lesson" stays as you chose. Button at the bottom.')

# ---------------- Book buyers ----------------
add('book-1', 'Right after purchase', 'New buyer, motivated, wants to start. Feeling: confidence. Plain delivery with one strong tip.',
 'Your copy of The Joint Reset', "Don't start at page one. Here's where to start.",
 label('THE JOINT RESET &middot; READER') + HI + p("Thank you. Your book is ready, and the link is at the bottom.")
 + p("One piece of advice before you open it: don't read it front to back. Go straight to the morning routine and try it tomorrow before your feet touch the floor. A few minutes. By the end of the week you'll know whether the rest of the book is worth your evenings.")
 + p("Read it on your phone or computer and make the text as big as you like. There's a print-ready copy too, if you'd rather hold paper.")
 + p("If anything won't open, reply to this email. A real person answers, and it's me.")
 + sign('Andre') + rule() + btn('Read The Joint Reset', '#') + small('<a href="#" style="color:#1E6670">Print-ready copy (PDF)</a>'), BOOK,
 'Preview line now gives a reason to open. One clear tip instead of a list. Adds the print-ready PDF.')

add('book-2', 'Day 3', 'Buyer who may not have opened it yet. Feeling: permission. Coach, short.',
 'Three days in', 'One question, and the page to start on.',
 label('THE JOINT RESET &middot; READER') + HI + p("It's been a few days since you got The Joint Reset. Quick check-in.")
 + p("If you've done even one small thing, good. Stiff joints don't turn around in a week, and the people who feel a difference are almost always the ones who kept it small enough to do on a bad morning.")
 + p("Haven't opened it yet? That's normal. Start with the morning routine, a few quiet minutes on the edge of the bed, and you'll see why the rest is worth reading.")
 + p("Tell me which joint bothers you most and I'll point you to the right page. Just reply.")
 + sign('Andre') + rule() + btn('Open The Joint Reset', '#'), BOOK, 'Shorter subject, tighter lines.')

add('book-3', 'Day 14', 'Buyer two weeks in. Feeling: being listened to. Plain, no selling.',
 'Has anything changed?', 'Two weeks in. One sentence is plenty.',
 label('THE JOINT RESET &middot; READER') + HI + p("Two weeks with The Joint Reset. I'd like to know how it's really going.")
 + p("Maybe one morning started a little easier. Maybe nothing's moved yet. Both answers help, and honestly the second one helps me more.")
 + p("Hit reply and tell me in a sentence or two.")
 + p("If you're happy for me to share your words on the Hinge Care website, say so, and tell me how you'd like to be named. First name only is fine. If you'd rather keep it between us, that's fine too. Nothing gets shared without your yes.")
 + sign('Thanks for reading it,'), BOOK, 'Same ask, warmer last line, standard 18px text.')

add('book-4', 'Day 17', 'Buyer who knows what helps. Driver/practical. Feeling: relief. Offer at $77.',
 "For the mornings the book can't reach", 'Your reader price is inside.',
 label('THE JOINT RESET &middot; READER') + HI + p("By now you probably know what helps. The question is whether you're still doing it on the mornings you'd rather stay in bed.")
 + p('If the honest answer is "some days," that\'s where the Hinge Care Program comes in. It takes what\'s in your book and turns it into a daily routine you don\'t have to plan.')
 + ul(["A morning plan that's already worked out. Open it and the next step is there.", "The parts of your book that matter most for <i>your</i> kind of arthritis, put into practice.",
       "A calm voice talking you through each move, so you never wonder if you're doing it right.", "A flare-day plan, written in your own words before the bad day comes."])
 + p("Because you own the book, it's $77 instead of $97. Paid once, yours to keep, with 30 days to change your mind.")
 + sign('Andre') + rule() + btn('See the Program · $77', '#'), BOOK, 'Opens on the honest question instead of a recap. New bullets.')

# ---------------- Program buyers ----------------
PL = label('THE HINGE CARE PROGRAM &middot; MEMBER', '#5B2A4E')
add('program-1', 'Right after purchase', 'New member, eager or nervous. Feeling: ease. Coach voice.',
 "You're in. Here's day one", 'Do this one thing today.',
 PL + HI + p("Welcome to the Hinge Care Program. Let's make today easy.")
 + p("Here's all I'd like you to do today:")
 + ul(["Read the short welcome.", "Do Day 1. It's easy on purpose, so you can do it on a stiff morning and still have energy left.",
       "Write a line or two about how your mornings feel this week. In three weeks you'll want to read it."])
 + p("That's it. Don't read ahead. Slow and steady beats a big first week.")
 + p("You don't need to be flexible, fit or good with technology. If you can sit in a kitchen chair, you can do this.")
 + p("Open it from the button below, then save it to your home screen so it's one tap away. If anything won't load, reply and I'll sort it out.")
 + sign('Andre') + rule() + btn('Open the Program', '#', BTN_P), PROG, 'No praise line. Three small steps for today. Button at the bottom.')

add('program-2', 'Day 5', 'Member who may have missed days. Feeling: relief. Coach, calm.',
 'The week most people drift', "If you've missed a few days, read this.",
 PL + HI + p("Week one is easy to start and easy to quit.")
 + p("The newness wears off. A bad morning shows up. You miss a day, then two, and it starts to feel like one more thing you didn't finish. If that's where you are, you haven't fallen behind. Lots of people hit this week.")
 + p("So here's the only rule for this week: aim for not-zero. One move. One soak. One minute. On the worst mornings, not-zero counts, and it keeps the door open.")
 + p("If you've already drifted, don't start over. Open the next day and carry on from there.")
 + sign('Andre') + rule() + btn('Open my Program', '#', BTN_P), PROG, 'Light edits; preview now speaks to people who drifted.')

add('program-3', 'Day 10', 'Member ten days in. Feeling: being listened to. Plain.',
 "Ten days in. How's it going?", 'One sentence is plenty.',
 PL + HI + p("You've had the Program for about ten days. I'd like the honest version of how it's going.")
 + p("Maybe a move that was hard on day one is a little easier now. Maybe you haven't started. Either answer helps me make the Program better, so don't dress it up.")
 + p("Just reply with a sentence or two.")
 + p("If you're happy for me to share what you write on the website, say so, and tell me how you'd like to be named. First name only is fine. Nothing goes up without your yes.")
 + sign('Andre'), PROG, 'New subject so it doesn\'t match the book email. Ending fixed.')

add('program-5', 'Day 21', 'Member three weeks in. Feeling: pride.',
 'Three weeks in', "Look back before today's lesson.",
 PL + HI + p("Three weeks ago you started. Before today's lesson, find that note from week one about your mornings and read it.")
 + p("If something's easier now, even a little, notice it. You did that, one morning at a time.")
 + p("If it's been a slow few weeks, that's fine. Open the next lesson and carry on from where you are.")
 + sign('Andre') + ps("Didn't write the note? Write one today. You'll want it at the end.") + rule() + btn('Open my Program', '#', BTN_P), PROG,
 'Ties back to the week-one note from the welcome email.')

add('program-4', 'Day 24 (moved from day 10)', 'Member who would rather be told what to do. Driver. Feeling: relief. $247 offer.',
 'Want me to plan your mornings?', "For people who'd rather be told exactly what to do.",
 PL + HI + p("Some people love going lesson by lesson. Others would rather wake up and be told: these three things, in this order, today.")
 + p("If you're the second kind, that's what the Personal Joint Plan is.")
 + p("You tell us which joints hurt and the one thing you want to do again. We build 30 mornings around it. Each morning your three things are in your inbox, with a short video for each, and the plan changes as your mornings do. Write to us any day of the 30 and a real person answers.")
 + p("It's one payment of $247, no subscription, with a full refund within 30 days if it isn't right.")
 + p("And if the Program suits you just as it is, ignore this and carry on. Everything in it stays yours.")
 + sign('Andre') + rule() + btn('See the Personal Joint Plan', '#', BTN_P), PROG,
 'Moved to day 24, after the three-week email. New subject in the reader\'s own words. Shorter.')

add('program-6', 'Day 45', 'Member at or near the end. Feeling: pride. Asks for their words.',
 'What can you do now?', 'Your certificate is waiting, plus one question.',
 PL + HI + p("If you've reached the end of the Program, your certificate is on the last page. Print it and stick it next to that week-one note.")
 + p("Still working through it? Good. There's no deadline.")
 + p("Either way, one question: what can you do now that was hard when you started? A jar lid. The stairs. The walk to the mailbox. Hit reply and tell me. If you're happy for me to share it with people who are just starting, add \"OK to share\" and how you'd like your name shown.")
 + sign('Andre') + ps("If you'd like something new every Sunday after this, the Club is $9 a month and you can stop any time.")
 + rule() + btn('Open my Program', '#', BTN_P), PROG, 'Subject is the question itself. Club mention moved to a P.S.')

# ---------------- Challenge ----------------
CL = lambda d: label(d)
add('challenge-0', 'Right after sign-up', 'Curious, low commitment. Feeling: ease.',
 'Five mornings, one small thing each', 'Starts tomorrow. One thing to do tonight.',
 CL('THE EASIER MORNINGS CHALLENGE') + HI + p("Mornings are where most of us feel it first. The first step out of bed. The jar lid. Hands that need a minute before they'll do what you ask.")
 + p("Starting tomorrow, I'll send you one small thing each morning for five days. Each takes a few minutes, and most you can do sitting on the edge of the bed while the kettle heats.")
 + p("I'd rather tell you now than surprise you later: on day five I'll tell you about the Hinge Care Program. It's $97, and it isn't for everyone. The first four mornings are yours either way.")
 + p("<b>Tonight:</b> put a glass of water by your bed. You'll want it in the morning.")
 + sign('Andre') + ps("If this is in Promotions, drag it to your main inbox so tomorrow's email finds you."), CH, 'Tighter. Promotions tip moved to a P.S.')
add('challenge-1', 'Day 1, morning', 'Same reader. Feeling: small relief. How-to stays plain.',
 'Before your feet touch the floor', 'One minute on the edge of the bed.',
 CL('DAY 1 OF 5') + HI + p("That first step out of bed can feel like walking on someone else's legs. Today's one thing comes before that step.")
 + ul(["Sit on the edge of the bed, feet flat on the floor.", "Open and close your hands slowly, ten times.", "Circle each ankle ten times, one way, then the other.",
       "Drink the glass of water you left out last night.", "Then stand up."])
 + p("Why it helps: the cartilage at the ends of your bones has no blood supply of its own. It's fed by the fluid inside the joint, and that fluid only moves when the joint moves. After a night lying still, a minute of slow movement is its breakfast.")
 + p("Take that first step and notice whether it feels a little more like yours. If anything feels sharp, stop.")
 + sign('Andre'), CH, 'Shorter opening; steps unchanged.')
add('challenge-2', 'Day 2, morning', 'Same reader, hands. Feeling: comfort.',
 'The bowl of warm water', 'Two minutes for stiff hands.',
 CL('DAY 2 OF 5') + HI + p("Some mornings your fingers won't close around the coffee mug the way they used to. Today is for them.")
 + p("Fill a bowl with comfortably warm water, about bath temperature (around 104°F), never hot enough to turn your skin red. Rest your hands in it for two or three minutes. While they soak, slowly open and close your fingers, then touch your thumb to each fingertip in turn.")
 + p("Warmth loosens stiffness, and moving while you're warm makes the most of it. Try it three mornings in a row and see whether the next hour comes easier.")
 + p("Want to go a step further? Fill a second bowl with cold water. Warm for three minutes, cold for 30 seconds, three times over, ending on cold.")
 + p("If your hands have numb patches, test the water with your elbow first, or skip this one and ask your doctor.")
 + p("Then pick up your mug, and notice how it sits in your hands.") + sign('Andre'), CH, 'Light edits only. This one already worked.')
add('challenge-3', 'Day 3, morning', 'Same reader, legs. Feeling: pride.',
 'Standing up without pushing', 'The move that keeps you independent.',
 CL('DAY 3 OF 5') + HI + p("Getting up from the sofa can turn into a small project. Rock forward, push on the armrests, hope the knees go along with it. Today's move makes that easier.")
 + ul(["Sit near the front of a sturdy chair, feet flat and hip-width apart.", "Cross your arms, or rest your hands on your thighs.", "Lean forward a little and stand up slowly.",
       "Sit back down just as slowly.", "Do it three times."])
 + p("Use the arms of the chair if you need them. Hold the counter if that feels safer. Doing it counts. Doing it perfectly doesn't.")
 + p("Strong thighs take load off sore knees with every step. When three feels easy, work up to five, then ten. Stop if you feel unsteady, and if your balance is unsure, ask your doctor or a physical therapist what's right for you.")
 + p("Next time you get up from the sofa, notice who's doing the work: your arms, or your legs.") + sign('Andre'), CH, 'Tighter.')
add('challenge-4', 'Day 4, morning', 'Same reader. Feeling: lightness. Asks one question.',
 'Hallways count', 'A short walk, and one question for you.',
 CL('DAY 4 OF 5') + HI + p("When your knees ache, the couch makes a very good argument for staying put. Today's answer is a walk.")
 + p("Down the hall and back. Around the block. Out to the mailbox. Whatever your body says yes to today counts.")
 + p("It warms your joints and steadies your balance, and you may come back in a better mood than you left. Take someone with you if you can. A walk with someone is a promise most of us keep.")
 + p("One question, with no wrong answer: of the four mornings so far, which was easiest? Hit reply and tell me the day.") + sign('Andre'), CH, 'Tighter.')
add('challenge-5', 'Day 5, morning', 'Reader who did the week. Feeling: pride, then a calm offer.',
 'Four mornings done. The honest offer.', 'As promised, plainly.',
 CL('DAY 5 OF 5') + HI + p("Four small things this week. You gave your joints a minute's notice before standing. You warmed your hands. You stood up without pushing. You took a walk.")
 + p("Think about the first morning, before the glass of water. Then think about this one. Only you know the difference, and whatever it is, you made it.")
 + p("Here's what usually happens next. The week ends, nobody checks in, and by an ordinary Tuesday the four mornings have slipped away. The Hinge Care Program is there for that Tuesday, and the mornings after it.")
 + ul(["Mornings that start with moving instead of waiting.", "Help for your kind of arthritis, so you can stop trying everything.", "A bad day that stays one day.", "Your own numbers showing things getting easier."])
 + p("It's $97, paid once, or $77 if you own The Joint Reset. About $4 a lesson, and yours to keep. Try it for 30 days, and if it isn't right, write to arthritis@myhingecare.com for a refund. Nothing renews.")
 + p("It's for you if you'd like someone walking with you each morning. If this week gave you what you needed, that's a good answer too. Keep the four mornings either way.")
 + sign('Andre') + rule() + btn('See the Hinge Care Program', '#'), CH, 'New subject. New bullets. Button at the bottom.')
add('challenge-6', 'Day 7, only to people who clicked', 'Reader still deciding. Feeling: no pressure.',
 'Still thinking it over?', "No pressure. I won't ask again.",
 HI + p("You had a look at the Hinge Care Program a couple of days ago. If you're still deciding, here's the only question I'd ask: are your mornings still feeling those four small things?")
 + p("If they are and you'd like to keep it that way, the Program's here, with 30 days to change your mind.")
 + p("If you've decided it isn't for you, that's completely fine. I won't bring it up again, and you're always welcome to write.")
 + sign('Andre') + rule() + btn('See the Hinge Care Program', '#'), CH, 'Shorter subject.')

# ---------------- Not to Buy ----------------
add('notbuy-1', 'Right after sign-up', 'Money-careful reader. Analytical. Feeling: curiosity.',
 'Your free book: 7 Things Not to Buy', 'Count your bottles first.',
 HI + p("Your copy of 7 Things Not to Buy for Arthritis is at the bottom. Do one thing before you open it.")
 + p("Go to your bathroom shelf and count the bottles you bought for your joints. Keep the number in your head while you read.")
 + p("Money waster one is the best seller: glucosamine and chondroitin. In the biggest U.S. trial, run by the National Institutes of Health, most people did no better than with a sugar pill. That one stings a little.")
 + p("The second half is the good part: what does help, and most of it costs little or nothing.")
 + sign('Andre') + ps("Know someone with a cupboard full of joint pills? Forward this. The book is free.")
 + rule() + cover('/t/images/cover-money.jpg', 'Cover of 7 Things Not to Buy for Arthritis') + btn('Open your free book', '#'), GUIDE,
 '"Free book" instead of "guide". Book at the bottom. Names the first money waster from the book.')
add('notbuy-2', 'Day 3', 'Reader who cleared some bottles. Practical. Feeling: relief.',
 'What to do with the money you save', 'The other half of the job.',
 HI + p("If you went through your shelf after reading, you may have a few bottles you're ready to stop buying. That's money back every month.")
 + p("Then the next question shows up: what goes in their place? What helps my kind of arthritis? What do I do on a morning when everything hurts?")
 + p('The Joint Reset answers those, so you never pay for a "maybe" again.')
 + ul(["Which remedies are worth your money, which may help, and which to stop worrying about.", "A flare-day plan, and when to call your doctor.",
       "A short warm-up and chair moves for looser mornings.", "Eight easy plant-based recipes that work with your joints."])
 + p("It's $17, less than a month of many joint supplements. Read it on your phone with the text as big as you like. If it isn't right, the 30-day promise gets you every cent back.")
 + sign('Andre') + rule() + cover(JR, 'Cover of The Joint Reset') + btn('Get the book · $17', '#'), GUIDE, 'Button goes straight to the book. Book at the bottom.')

# ---------------- Parent ----------------
add('parent-1', 'Right after sign-up', 'Grown son or daughter, worried. Caregiver. Feeling: understood.',
 'Before your next call with Mom or Dad', 'Your free book is at the bottom.',
 HI + p("Your copy of 7 Well-Meant Mistakes with a Parent Who Has Arthritis is at the bottom. Try to read it before your next call or visit.")
 + p('Fair warning: you\'ll recognize some of these. "You should really rest that." Doing the jar for them. Sending the miracle article. Most of us have done every one, out of love. Nobody hands you a plan when your mom or dad is told they have arthritis.')
 + p("The second half gives you better words, and small things you can do together that help more than advice.")
 + sign('Andre') + ps("If a brother or sister shares the worry, forward this. It helps when everyone says the same thing.")
 + rule() + cover('/t/images/cover-parent.jpg', 'Cover of 7 Well-Meant Mistakes with a Parent Who Has Arthritis') + btn('Open your free book', '#'), GUIDE,
 'New subject. Real mistakes from the book named. Book at the bottom.')
add('parent-2', 'Day 3', 'Same caregiver. Feeling: relief. Gift offer, no guilt.',
 'A gift that asks nothing of them', "For the mornings you can't be there.",
 HI + p("You can't be there every morning. On the hard ones, your mom or dad is on their own with the stiffness, and with questions you can't always answer.")
 + p("The Joint Reset gives them answers they can reach for with the lamp on: what to do on a hard morning, which remedies are worth trying, what to eat. It keeps them in charge of their own arthritis, which is the whole point of the free book.")
 + p("It gives you something too. Next time you call, you're both working from the same page.")
 + p("It's $17, theirs to keep, with a 30-day promise. Give it, or read it yourself first. No rush. Try one line from the free book on your next call before anything else.")
 + sign('Andre') + rule() + cover(JR, 'Cover of The Joint Reset') + btn('See the gift options', '#'), GUIDE, '"Guide" became "free book". Tighter.')

# ---------------- Club ----------------
add('club-welcome', 'Right after joining', 'New member. Social. Feeling: belonging.',
 'Your library is open', 'Start today. Your first Sunday email comes this weekend.',
 label('THE HINGE CARE CLUB') + HI + p("Welcome to the Club. I'm glad you're here.")
 + p("Every Sunday morning you'll get one email with everything for the week: a short letter that explains one arthritis study or headline in plain words, a routine, a simple recipe and a small weekend challenge.")
 + p("You don't have to wait for Sunday. This month's plan and a tracker you can print are in your library now, along with every routine and recipe so far.")
 + p("Got a question about your own joints? Use Ask Andre at the bottom of the library page and you'll get your own answer by email. Morning Coffee, the members' chat, is open on Whop whenever you'd like company.")
 + sign('Andre') + ps("Save the library to your phone's home screen. One tap on a stiff morning beats hunting for an email.") + rule() + btn('Open your library', '#'), CLUB,
 'Shorter subject. No repeated lines. PAUSE line no longer promises something Whop may not do.')

CLUB_OPEN = {
 '2026-12-w1': ('Your hands can\'t take a day off', 'What 80 women with sore hands did for three months.',
   ["You can rest a sore knee for an afternoon. You can't rest your hands. They open the jar, button the coat and turn the key before the day has properly started.",
    "So this month in the Club is about your hands. And the first question is whether a few minutes of hand exercise does anything at all.",
    "A team in Norway tested it with 80 women who had hand osteoarthritis. Half got information only. Half did a short home routine: a warm-up, finger stretches and work for the thumb and grip, about 37 times over three months, around 24 minutes each time.",
    "The exercise group ended up with a stronger grip in both hands, less joint pain and an easier time with everyday jobs. Their fingers kept their movement while the other group's got a little stiffer.",
    "It was a small study, shared at the American College of Rheumatology's 2013 meeting, so it isn't the final word. It fits what larger reviews have found: hand exercise helps a little, it's safe, and you can do it sitting down."],
   'Source: Hennig, Kjeken et al., Norway, ACR/ARHP Annual Meeting (2013)'),
 '2026-12-w2': ('Do arthritis gloves help?', '206 people, two kinds of gloves, one surprise.',
   ["You've seen them: snug, fingerless gloves sold to ease hand pain. They feel nice, and some people swear by them. A team at the University of Salford tested them properly.",
    "They gave 206 people with rheumatoid or similar inflammatory arthritis either snug compression gloves or loose gloves that looked the same but didn't squeeze. Nobody was told which was the 'real' one.",
    "After 12 weeks, both groups said their hands were a little better, about a point on a ten-point scale. The snug gloves did no better than the loose ones, for pain, stiffness or how well people used their hands. The study came out in BMC Musculoskeletal Disorders in 2021, and the researchers told the UK's health service to stop handing them out routinely.",
    "So if you own a pair and they feel warm, keep wearing them. Just don't spend much on new ones expecting the squeeze to fix anything."],
   'Source: Hammond et al., BMC Musculoskeletal Disorders (2021)'),
 '2026-12-w3': ('What really helped sore thumbs', '349 people, three groups, and a result the researchers didn\'t expect.',
   ["The joint at the base of the thumb is one of the most common places for hand arthritis. It's the one that complains when you turn a key or pinch something small.",
    "Thumb splints get handed out for it a lot, so a UK team tested whether they add anything. They enrolled 349 adults at 17 NHS hospitals. Everyone got a self-management program from a therapist: how to protect the joint, exercises, and easier ways to do daily jobs. Then one group also got a real splint, one a fake splint, and one no splint at all.",
    "All three groups got better, and the splint made no extra difference to hand pain. The study was published in Rheumatology in 2021.",
    "The part worth keeping: people improved because of the program itself, the exercises and the smarter ways of doing things. That's exactly what this month's routine and weekend challenges are. If a splint feels good, keep it. The daily habits are doing the heavy lifting."],
   'Source: Adams et al., Rheumatology (2021)'),
 '2026-12-w4': ('Count your ticks', "A month of warm hands, and the routine that's now yours.",
   ["Last week of hands month. Get your tracker out, because we're counting.",
    "Four weeks ago you started with two minutes of warm water and five small moves. Since then you've added thumb presses and wrist turns, made one kitchen job easier and found a new way around your hardest hand task.",
    "The three studies this month point the same way. A short daily hand routine meant a stronger grip and less pain. Snug gloves did no better than loose ones. And in the thumb trial, the splint added nothing, because the habits did the work.",
    "None of what helped costs much, which is part of why so few people hear about it. Keep the routine going after this month, even on days you skip everything else. Next month we move to your legs, and your hands come along for the ride."],
   'Source: A look back at this month\'s letters'),
 '2027-01-w1': ('The knees that moved did better', 'What 1,212 walkers showed over four years.',
   ["Happy New Year. When knees ache, the natural move is to move less. It feels like protecting them. This month is about why your legs need the opposite.",
    "A team led by Dr. Grace Lo at Baylor College of Medicine followed 1,212 people aged 50 and over who already had knee arthritis on X-ray. They compared people who walked for exercise with people who didn't, for about four years.",
    "The walkers were less likely to develop frequent knee pain, and the space inside the knee narrowed less often on their X-rays, a sign the cartilage was holding up better.",
    "It was an observational study, published in Arthritis & Rheumatology in 2022, so it shows a link, not proof. It matches what trials keep finding: moving and strengthening the legs helps arthritic knees, and resting them for good doesn't."],
   'Source: Lo et al., Osteoarthritis Initiative, Arthritis & Rheumatology (2022)'),
 '2027-01-w2': ('Four pounds for every one', 'A small change your knees feel with every step.',
   ["Every step you take, your knees carry more than your body weight. Climbing a stair or getting out of a chair multiplies it.",
    "Researchers at Wake Forest University measured how much this changes. They followed 142 older adults with knee arthritis for 18 months and measured the force inside their knees as they walked. For every pound a person lost, the load on the knee dropped by about four pounds with each step.",
    "Four pounds sounds small until you remember you take thousands of steps a day. The study was published in Arthritis & Rheumatism in 2005.",
    "This isn't a diet letter, and there's no number to hit. Strong legs help in the same way, because muscle soaks up force before it reaches the joint. So this week adds heel raises, and the recipe fills you up on plants."],
   'Source: Messier et al., Wake Forest University, Arthritis & Rheumatism (2005)'),
 '2027-01-w3': ('Tai chi or physical therapy?', '204 people with sore knees tried both.',
   ["Tai chi looks too slow to do anything. Slow steps, weight shifting from foot to foot, arms moving like you're pushing through water. A team at Tufts Medical Center wanted to know how it stacks up against physical therapy for knee arthritis.",
    "They took 204 people with painful knee arthritis. Half did group tai chi twice a week for 12 weeks. Half had physical therapy twice a week for six weeks, then six weeks of exercises at home.",
    "Both groups improved by about the same amount in pain and getting around, and it lasted the full year. The tai chi group also felt less down and rated their quality of life higher. The trial was in the Annals of Internal Medicine in 2016.",
    "Neither one won. What worked was slow, steady movement that people kept doing. That's why this week adds a walk, and the weekend challenge is a few minutes of tai chi from your chair or holding the counter."],
   'Source: Wang et al., Tufts Medical Center, Annals of Internal Medicine (2016)'),
 '2027-01-w4': ('Count your ticks, legs edition', "A month of stronger legs, and what comes next.",
   ["Last week of legs month. Tracker out, pen ready.",
    "Four weeks ago you started with a minute of marching and five slow chair stands. Since then you've added heel raises and a daily walk, and maybe a few minutes of tai chi.",
    "The month's three studies line up. People who walked had less knee pain over the years. Every pound your knees don't carry adds up over thousands of steps. And slow, steady movement did as well as a course of physical therapy.",
    "So the things that help are the ones you've been doing: using your legs every day, at your own pace, without waiting for a perfect day. Next month is better nights, because how you sleep shapes how your joints feel in the morning."],
   'Source: A look back at this month\'s letters'),
}
CLUB_DATES = {'2026-12-w1':'Sun Dec 6','2026-12-w2':'Sun Dec 13','2026-12-w3':'Sun Dec 20','2026-12-w4':'Sun Dec 27','2027-01-w1':'Sun Jan 3','2027-01-w2':'Sun Jan 10','2027-01-w3':'Sun Jan 17','2027-01-w4':'Sun Jan 24'}

def _club_rest(slug):
    import re as _re
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'club', 'out', f'email-{slug}.html')
    h = open(src, encoding='utf-8').read()
    i = h.find('IS IT TRUE?')
    if i < 0: i = h.find("THIS WEEK'S ROUTINE")
    start = h.rfind('<table', 0, i) if 'table' in h[max(0,i-400):i] else h.rfind('<p', 0, i)
    j = h.find('This is general information')
    end = h.rfind('<p', 0, j) if j > 0 else len(h)
    rest = h[start:end]
    rest = rest.replace('{$name|default(\'there\')}', 'Ana')
    rest = _re.sub(r'background:#FFC56B;color:#1F3A27', 'background:#1E6670;color:#fff', rest)
    rest = _re.sub(r'border-bottom:4px solid #F5B04A;?', '', rest)
    rest = _re.sub(r"(?:Fraunces|Georgia)[^;\"]*serif", 'Arial,Helvetica,sans-serif', rest)
    rest = rest.replace('#1F3A27', '#0B3B44')
    return rest

for slug, (subj, pre, paras, source) in CLUB_OPEN.items():
    body = (label('THE HINGE CARE CLUB') + p('Good morning Ana,') + ''.join(p(x) for x in paras)
            + f'<p style="font:14px/22px Arial,Helvetica,sans-serif;color:#666;margin:0 0 24px">{source}</p>'
            + _club_rest(slug))
    add(f'club-{slug}', CLUB_DATES[slug] + ', 8 am', 'Club member, settled in. Social and curious. Feeling: curiosity, then usefulness.',
        subj, pre, body, CLUB, 'Letter rewritten to open on the reader\'s life, then the study. Routine, recipe and challenge kept from the original.')

# ---------------- Personal Joint Plan ----------------
add('plan-delivery', 'Right after purchase', 'New $247 buyer, wants it done right. Feeling: being taken care of. Plain.',
 'One step before we write your plan', 'Short answers are fine.',
 label('YOUR PERSONAL JOINT PLAN', '#2B6FA8') + HI + p("Thank you for trusting us with this. Before we write your plan, we need to hear about you: which joints bother you, how your mornings go, and the one thing you want to get back to.")
 + p("What happens next:")
 + '<ol style="font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px;padding-left:24px">'
 + ''.join(f'<li style="margin:0 0 10px">{x}</li>' for x in ["Answer the questions. Short answers are fine.", "Make a free Hinge Care account with this same email, so your plan has a home. The questions page shows you how.",
   "Within 3 days your plan arrives, and your My Plan page opens with today's three things and a video for each.", "The next morning, your first daily email arrives."]) + '</ol>'
 + p("Rather tell me in your own words? Just reply. A real person reads every one.")
 + sign('Andre') + rule() + btn('Answer your plan questions', '#', BTN.replace('#1E6670', '#2B6FA8')), PJP,
 'Subject says what to do. Numbered steps kept here, since order matters.')
add('plan-day0', 'When the plan is ready', 'Buyer waiting for the plan. Feeling: anticipation.',
 'Your plan is ready', 'Day 1 starts tomorrow morning.',
 label('YOUR PERSONAL JOINT PLAN', '#2B6FA8') + HI + p("Your plan is written, and your My Plan page is open. Sign in with your Hinge Care account and you'll see day 1: your three things, a video for each, and a box to tick.")
 + p("Starting tomorrow, I'll send a short note each morning with that day's three things, one tip and one video. Your full plan, ready to print, comes by email too.")
 + p("Some days you'll do all three. Some days one. Both count.")
 + sign('Andre') + rule() + btn('Open My Plan', '#', BTN.replace('#1E6670', '#2B6FA8')), PJP, 'Shorter subject.')

_T3 = {
 1: ["Before you get up, circle each ankle five times under the covers.", "Sit on the edge of the bed and roll your shoulders back five times.", "Walk to the kitchen and back, then tick today on your sheet."],
 2: ["A warm shower or heat pack on your stiffest joint for 15 minutes.", "While it's still warm, bend and straighten that joint five slow times.", "Write down how stiff this morning felt, from 0 to 10."],
 3: ["A glass of water before breakfast, lunch and dinner.", "While you drink the first one, sit and point your toes up and down ten times.", "Leave a full glass where you'll see it this afternoon."],
 4: ["Rate how sore you feel right now, from 0 to 10.", "Do yesterday's moves at half the count.", "Check again two hours later. Back to normal? You got the amount right."],
 5: ["Five slow breaths before you sit up: in for 4, out for 6.", "Seated, lift your arms as high as is comfortable as you breathe in, lower them as you breathe out. Five times.", "Five more slow breaths in bed tonight."],
 6: ["One minute with your hands in a bowl of warm water.", "Touch your thumb to each fingertip, then make a loose fist and open wide. Five rounds.", "Do the fiddly job of the day right after: the jar, the buttons, the keys."],
 7: ["Count your ticks from this week.", "Repeat the move that felt easiest.", "Reply to our check-in email and name that move."],
 8: ["Warm up with ten seated marches.", "Five chair stands, three counts up and three down. Use your hands if you need to.", "One more short walk after lunch."],
 9: ["Add a handful of something green or colorful to breakfast.", "Ten seated marches while the kettle boils.", "Before bed, pick tomorrow's extra plant."],
 10: ["Decide today's amount before you start: how many stands, how long a walk.", "Do exactly that much, then stop.", "Tonight, write one line about how your joints feel."],
 11: ["Warm up first with a shower or heat pack.", "A five-minute walk after a meal. The hallway counts.", "Five chair stands when you get back."],
 12: ["Warm your sorest joint this morning, same as always.", "Five slow, gentle bends for that joint.", "Tonight, the castor oil pack for 30 minutes to two hours. Patch test first."],
 13: ["A spoon of ground flaxseed on your breakfast.", "Six slow chair stands.", "Cook with olive oil at one meal today."],
 14: ["Rate your morning stiffness from 0 to 10 and compare it with day 2.", "Do your favorite move from the first two weeks.", "Reply to our check-in email with what feels easier."],
 15: ["Carry today's bags on your forearm, not your fingers.", "Use two hands for the kettle and the pans.", "Slide one heavy thing instead of lifting it."],
 16: ["Hold the counter, feet close together, for 20 seconds while the kettle boils.", "Six slow chair stands.", "A short walk, eyes ahead instead of on your feet."],
 17: ["Warm your sorest joint before you stand up.", "If you'd like to try it, a thin layer of capsaicin cream on that joint. Wash your hands after.", "A five-minute walk."],
 18: ["Get up at the time you picked, even after a rough night.", "Five slow breaths and one gentle stretch on the edge of the bed.", "Lights out at the same time tonight, screens off half an hour before."],
 19: ["A few slices of fresh ginger in hot water with breakfast.", "Twenty seated marches.", "A pinch of turmeric with black pepper in lunch or dinner."],
 20: ["Ten minutes of morning daylight, outside or by a bright window.", "While you're there, roll your shoulders and circle your wrists.", "Balance at the counter for 20 seconds."],
 21: ["Read your week-one notes or tick sheet.", "Take your longest walk so far, at an easy pace.", "Write down one thing that's easier now."],
 22: ["Pick one job this week that wears your joints out.", "Ask one person to help with it, in one clear sentence.", "Spend the energy you save on a walk or your moves."],
 23: ["Hands or feet: warm water for 3 minutes, cold for 30 seconds, three times, ending on cold.", "While they're loose, do finger touches or ankle circles.", "Eight slow chair stands."],
 24: ["Swap one sweet drink for water with lemon.", "Walnuts or tart cherries instead of the afternoon cookie.", "A ten-minute walk."],
 25: ["Rate today from 0 to 10. If it's a bad day, plan to do half.", "Cold on what's hot and swollen, warm on what's stiff.", "One gentle move, then rest. Half still counts."],
 26: ["Ask someone to walk with you, or call a friend.", "March in your chair while you talk.", "Make a date to do it again next week."],
 27: ["Print the doctor sheet from My Plan.", "Write your three biggest questions on it.", "Put it in your bag for your next visit."],
 28: ["Look over four weeks of ticks and pain numbers.", "Mark what to keep, what to drop and what to work on next.", "Reply to our check-in email with your list."],
 29: ["After coffee: your bed moves.", "After lunch: your chair stands.", "After dinner: a short walk. Write these hooks on a note for the fridge."],
 30: ["Do your three favorite moves from the month.", "Open My Plan to see your report and certificate.", "Reply and tell me what you can do now that was hard on day 1."],
}
def three(n):
    return ('<p style="font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 8px">Your three things today:</p>'
         '<ul style="list-style:none;font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 22px;padding:0">'
         + ''.join(f'<li style="margin:0 0 8px;padding:10px 14px;background:#EEF4F8;border-radius:10px">{t}</li>' for t in _T3[n]) + '</ul>')
_DAYS = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'personal-plan', 'days.json'), encoding='utf-8'))
_OPEN = {1:"First morning. Keep it small on purpose.", 2:"Cold joints, first steps. Warm them first.", 3:"Something simple before breakfast.",
 4:"If you're a bit sore from yesterday, read this first.", 5:"A tool you can use lying in bed.", 6:"For the jar lids and buttons.",
 7:"One week. Look at your ticks.", 8:"The muscle that does your knees a favor.", 9:"One extra handful today.",
 10:"Good day? Here's how to keep it from costing you tomorrow.", 11:"The hallway counts. Really.", 12:"A warm one for tonight.",
 13:"A spoonful at breakfast.", 14:"Halfway. Tell us what's easier.", 15:"Small ways to save your joints all day.",
 16:"Twenty seconds while the kettle boils.", 17:"A cream with a little sting.", 18:"Same time tonight, same time tomorrow.",
 19:"Two spices worth a pinch.", 20:"Ten minutes by the window.", 21:"Three weeks. That's a habit now.",
 22:"One thing to ask for this week.", 23:"Warm, cool, warm, cool.", 24:"One sweet swap.",
 25:"For the bad days.", 26:"Move with someone today.", 27:"Take this to your next appointment.",
 28:"Look back at four weeks.", 29:"Hook your habits to something you already do.", 30:"Day 30."}
_FIX = {3: "Drink a glass of water before each meal today. Warm water with lemon is a nice way to start the morning, and a glass in your hand is a good reminder to sit and stretch for a minute while you drink it.",
 12: "Soak soft cotton in castor oil, lay it over your sorest joint and cover it. Rest it there for 30 minutes to two hours, with a low heating pad on top if you like. Test a small patch of skin first, and use an old towel because it stains. It's warm, calming, and costs very little.",
 30: "You did it. Open My Plan to see your 30-day report and your certificate. Then one question: what can you do now that was hard on day 1? Hit reply and tell me. If you're happy for me to share it, add \"OK to share\" and how you'd like your name shown."}
for d in _DAYS:
    n = d['d']; tip = _FIX.get(n, d['tip'])
    body = (label(f'DAY {n} OF 30', '#2B6FA8') + f'<p style="font:bold 25px/32px Arial,Helvetica,sans-serif;color:#000;margin:0 0 18px">{d["theme"]}</p>'
            + p(f'Good morning Ana. {_OPEN[n]}') + three(n) + p(f"<b>Today's tip.</b> {tip}")
            + p(f"<b>Today's video:</b> {d['video'][1]}, from {d['video'][2]}.")
            + sign('') + rule() + btn("Open today's plan", '#', BTN.replace('#1E6670', '#2B6FA8'))
            + small(f'<a href="#" style="color:#2B6FA8;font-weight:bold">&#9654; Watch today\'s video</a>'))
    why = 'Three new things each day, matched to the day\'s topic, as soft boxes. A short first line for each day, so 30 emails don\'t all open the same way. Links at the bottom.'
    if n == 3: why += ' Tip reworded: the old line said water keeps cartilage "soft and springy," which goes further than the evidence.'
    if n == 12: why += ' Time matches the book: 30 minutes to two hours, not overnight. Video kept, as you chose.'
    if n == 13: why += ' Note: this video is also from Barbara O\'Neill ("Fantastic Fats"). Kept for now; tell me if you want it swapped.'
    if n == 30: why += ' Adds the "what can you do now?" question with "OK to share."'
    add(f'plan-day{n:02d}', f'Day {n}, 7 am', 'Plan buyer, daily habit. Feeling: steady progress.', f'Day {n}: {d["theme"]}', _OPEN[n], body, PJP, why)

