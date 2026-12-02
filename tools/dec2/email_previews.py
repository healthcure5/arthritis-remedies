#!/usr/bin/env python3
"""Hidden preview pages of the revised emails (t/emails/). Nothing is sent or changed in MailerLite."""
import os, html
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 't', 'emails')
SITE = 'https://myhingecare.com'
P = 'font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px'
BTN = 'display:inline-block;background:#1E6670;color:#fff;font:bold 18px Arial,Helvetica,sans-serif;text-decoration:none;padding:15px 28px;border-radius:999px'
BTN_P = 'display:inline-block;background:#5B2A4E;color:#fff;font:bold 18px Arial,Helvetica,sans-serif;text-decoration:none;padding:15px 28px;border-radius:999px'
FOOT = ('This is general information, not personal medical advice. Check with your doctor before you try anything new.'
        '<br><br>{why}<br>Hinge Care · [NEED ADDRESS: virtual mailbox]<br><a href="#" style="color:#555">Unsubscribe</a>')

def p(t): return f'<p style="{P}">{t}</p>'
def ul(items): return '<ul style="font:18px/29px Arial,Helvetica,sans-serif;color:#111;margin:0 0 20px;padding-left:24px">' + ''.join(f'<li style="margin:0 0 10px">{i}</li>' for i in items) + '</ul>'
def btn(t, href, style=BTN): return f'<p style="margin:6px 0 26px"><a href="{href}" style="{style}">{t}</a></p>'
def cover(src, alt): return f'<p style="margin:4px 0 16px"><img src="{src}" width="170" alt="{alt}" style="display:block;width:170px;height:auto;border-radius:4px 8px 8px 4px;border:1px solid #D0D0D0"></p>'
def label(t, color='#0B3B44'): return f'<p style="font:bold 14px/20px Arial,Helvetica,sans-serif;color:{color};letter-spacing:1px;margin:0 0 18px">{t}</p>'
HI = p('Hi Ana,')
SIGN = (f'<p style="{P.replace("0 0 20px","0 0 4px")}">Warmly,</p>'
        f'<img src="{SITE}/images/email/signature-andre.png" width="170" alt="Andre" style="display:block;width:170px;height:auto;margin:0 0 30px">')

def email(subject, pre, body, why, changed):
    return dict(subject=subject, pre=pre, body=body, why=why, changed=changed)

FREE = "You're receiving this because you asked for the free book at Hinge Care."
E = {}
E['free-1'] = email('Your free arthritis book is here', 'Start with the habit that sounds like you.',
    HI + p("Here's your copy of 7 Bad Habits for Arthritis.") + cover('/t/images/cover-habits.jpg', 'Cover of 7 Bad Habits for Arthritis')
    + btn('Open your free book', '#') + p("Read the first half with a cup of tea. Most people catch themselves nodding at one or two of the habits. The one that made you nod is the one to start with.")
    + p("The second half gives you a fix for each habit. Most of them cost nothing, and you can start the first one today.")
    + p("If this landed in your Promotions tab, drag it over to your main inbox. In my next letter I'll send you a ten-second check that tells you a lot about your mornings.")
    + p("And if you have a moment, hit reply and tell me which habit was yours. I read every one.") + SIGN, FREE,
    'Real book cover (the old picture said gentlerootz.com), teal button, mailing address line.')
E['free-2'] = email('The 30-minute arthritis rule', 'One thing to notice tomorrow morning, and why it matters.',
    HI + p("Mornings with arthritis keep their own clock. Sit up. Wait. Feet on the floor. Wait again.")
    + p("There's a simple check in your free book that I wish every family knew about. Tomorrow morning, look at the clock when you get up, and look again when moving starts to feel easier.")
    + p("If the stiffness is gone within about <b>30 minutes</b>, it usually points to osteoarthritis, the kind that becomes more common with age. Warmth and moving around tend to loosen it.")
    + p("If it hangs on longer than that, or a joint is warm and aches even while you're resting, that points to inflammation. Rheumatoid arthritis, psoriatic arthritis and gout can all start this way, and they do much of their damage early on. That kind needs a doctor, and soon.")
    + p("Jot both times down for a few mornings, then hit reply and send me the numbers if you like. It takes ten seconds, and it's one of the most useful things you can bring to your next appointment.")
    + p("If someone else's mornings are the ones you worry about, forward this to them. \"How long does the stiffness last?\" is a much easier question to ask than \"Are you okay?\"") + SIGN, FREE,
    '"wear and tear" changed to "osteoarthritis, the kind that becomes more common with age."')
E['free-3'] = email('Why I wrote The Joint Reset', "It started at my grandmother's house.",
    HI + p("A couple of years ago I was living with my grandmother while arthritis took more and more of her days.")
    + p("I wanted to help and didn't know how. Every shelf in the pharmacy promised something, and nobody could tell us which of it was worth the money.")
    + p("So I started reading. Talks, studies, old remedy books, and people in patient forums who found their way back to easier mornings. The Joint Reset is what I wish we'd had on her kitchen table: which remedies deserve your time, which ones you can stop paying for, and a plan to start feeling like yourself again.")
    + p("I wrote it hoping you'd feel what I wanted for her. There's still a lot you can do.")
    + btn('See which remedies earn your money', '#') + SIGN, FREE, 'Button now names what you get back, not what is inside.')
E['free-4'] = email('What do you want back by spring?', 'Write it on a sticky note tonight.',
    HI + p("Think of one thing you'd like to do more easily by spring.")
    + p("Kneeling in the garden. Getting down on the floor with a grandchild and back up without looking for something to hold. Carrying the laundry upstairs in one trip.")
    + p("Write it on a sticky note and put it on the fridge. Small habits are much easier to keep when you can see what they're for.")
    + p("Then try this tonight. Before bed, give your pain a number from 0 to 10 and write it under the note. In a week you'll have something to look back on, and a way to tell whether what you try is helping.")
    + p("That's how The Joint Reset begins its first week. Each week after adds one small layer, so by the end of the month the routine feels like yours. And if your goal is about someone else, like getting Mom back out to her garden, the book is easy to read together.")
    + btn('See the four-week plan', '#') + SIGN, FREE, 'New button, so it isn\'t the same button three emails in a row.')
E['free-5'] = email('The Joint Reset costs less than a month of pills', 'Know what to keep, what to skip, and what to do on a bad morning.',
    HI + p("You've had your free book for a little while now. If you've tried even one of the fixes, good. If life got in the way, that's normal too.")
    + p("Most people with sore joints spend years guessing. A cream here, a supplement there, a new pillow, and no way to tell what's doing the work.")
    + p("The Joint Reset ends the guessing:") + ul(["Know which bottles on your shelf to stop paying for. Dozens of remedies are sorted into what helps, what may help and what you can let go.",
        "Start your mornings looser, with a short warm-up and chair moves you can do before the day begins.",
        "Have a plan ready for flare days, and know when it's time to call your doctor.",
        "Cook with less effort, from a shopping list and eight recipes that ask very little of sore hands.",
        "Build a routine that sticks: four weeks, one small layer at a time."])
    + p("It closes with real people, found in patient forums and news stories, who got their mornings back.")
    + p("It's <b>$17, paid once</b>. That's less than a month of many joint supplements, and it's yours to keep. If it isn't right for you, reply within 30 days for a full refund.")
    + cover(f'{SITE}/images/cover-joint-reset-green.png', 'Cover of The Joint Reset') + btn('Get the book · $17', '#') + SIGN, FREE,
    'Subject shortened to 48 characters so phones show it whole.')

BOOK = "You're receiving this because you bought The Joint Reset from Hinge Care."
E['book-1'] = email('Your arthritis book, The Joint Reset, is ready', 'Your book is ready to open. Start with one small thing today.',
    label('THE JOINT RESET &middot; READER') + HI + p("Thank you. Your copy of The Joint Reset is ready to open.")
    + btn('Read The Joint Reset', '#') + p('Want it on paper? <a href="#" style="color:#1E6670">Here\'s a print-ready copy</a>.')
    + p("A few things worth knowing:") + ul(["Read it on your phone or your computer.", "You don't have to read it front to back. If mornings are your hardest part, start with the morning routine and come back to the rest later.",
        "Pick one small thing to try today. One warm-water soak. One easy chair move. Small beats perfect."])
    + p("If the book won't open, or you're stuck anywhere, just reply to this email. A real person reads it.") + SIGN, BOOK,
    'Adds the print-ready PDF link (it said "print it at home" with nothing to print). Teal label and button.')
E['book-4'] = email("For the mornings the book can't reach", 'Your reader price is inside.',
    label('THE JOINT RESET &middot; READER') + HI + p("You've had a couple of weeks with The Joint Reset now. The hard part is what comes next: doing it on the mornings you'd rather stay in bed.")
    + p("The Hinge Care Program is made for those mornings. It takes what's in your book and turns it into something you do, a day at a time, until moving feels like yours again.")
    + ul(["A morning plan you don't have to work out yourself. Open it and the next step is there.",
          "The parts of your book that matter most for <i>your</i> kind of arthritis, put into practice.",
          "A calm voice talking you through each move, so you never wonder if you're doing it right.",
          "A plan for flare days, written in your own words before the bad day comes."])
    + p("Because you own the book, your price is <b>$77</b> (it's $97 for everyone else). Paid once, yours for good, and if it isn't right for you within 30 days, we'll refund you.")
    + btn('See the Program · $77', '#') + SIGN, BOOK, 'New bullets, so book readers don\'t read the same four lines they saw in the free series.')

PROG = "You're receiving this because you joined the Hinge Care Program."
PL = label('THE HINGE CARE PROGRAM &middot; MEMBER', '#5B2A4E')
E['program-1'] = email("You're in. Here's day one", 'Welcome in. Here\'s how to make day one easy.',
    PL + HI + p("Welcome to the Hinge Care Program. I want to make the first day easy.")
    + p("Your Program is ready. Tap below to open it, then save it to your home screen or bookmarks so it's one tap away:")
    + btn('Open the Program', '#', BTN_P) + p("Start here:")
    + ul(["Read the short welcome, then do Day 1. That's it. Don't read ahead.", "Day 1 is easy on purpose. You can do it on a stiff morning and still have energy left for the rest of your day.",
          "Jot down how your mornings feel this week. A few weeks from now, you'll be glad you can look back at it."])
    + p("The Program is built to open you up and loosen you down, at your own pace. You don't need to be flexible, fit, or good with technology. If you can sit in a kitchen chair, you can do this, and you'll never have to figure out a move on your own.")
    + p("If anything won't load, or it won't open, just reply to this email. A real person answers.") + SIGN, PROG,
    '"You made a good decision" taken out (no praise lines). Button in the Program\'s violet.')
E['program-3'] = email('Has anything changed?', 'Ten days in. One sentence is plenty.',
    PL + HI + p("You've had the Hinge Care Program for about ten days, and I'd like to know how it's really going.")
    + p("Maybe a move that was hard on day one is a little easier now. Maybe you haven't started yet. Both answers help me make the Program better for the next person.")
    + p("Just hit reply and tell me in a sentence or two.")
    + p("If you're happy for me to share what you write on the Hinge Care website, say so, and tell me how you'd like to be named. First name only is fine. If you'd rather keep it between us, that's fine too. I'll never share a word without your yes.")
    + p("Thank you for reading this far.") + SIGN, PROG, 'Ending changed: it thanked people "for sticking with it" right after "maybe you haven\'t started yet."')
E['program-4'] = email('A plan built around your mornings', "For people who'd rather be told exactly what to do.",
    PL + HI + p("You've had the Program for a little while now.")
    + p("Some people love going lesson by lesson. Others would rather not think about it at all. They want to wake up and know: these three things, in this order, today.")
    + p("If that sounds like you, the Personal Joint Plan was made for you.")
    + ul(["Thirty mornings planned around your joints, your day and the one thing you want to do again.", "No more deciding what to do. Each morning, your three things are waiting in your inbox.",
          "A plan that changes with you as your mornings change.", "A real person to write to, any day of your 30."])
    + p("It's one payment of <b>$247</b>, with no subscription. If it isn't right for you, ask for a full refund within 30 days.")
    + btn('See the Personal Joint Plan', '#', BTN_P) + p("And if the Program suits you just as it is, carry on. Everything in it stays yours.") + SIGN, PROG,
    'Same words. Moves from day 10 to day 24, so it doesn\'t land the same day as the "Has anything changed?" email.')
E['program-6'] = email('You made it through', 'Your certificate is waiting, and one question for you.',
    PL + HI + p("If you've reached the end of the Hinge Care Program, congratulations. Your graduation certificate is waiting on the last page.")
    + p("And if you're still working through it, that's fine too. There's no finish line you have to cross by a certain date. Pick up the next lesson whenever you're ready.")
    + p("I'd love to hear one thing: what can you do now that was hard when you started? Hit reply and tell me. If you're happy for me to share it with people who are just starting, add \"OK to share\" and tell me how you'd like your name shown.")
    + btn('Open my Program', '#', BTN_P) + p("If you'd like something new every Sunday after this, the Club is $9 a month, and you can stop any time.") + SIGN, PROG,
    'Adds one soft line about the Club as the next step.')

CH = "You're receiving this because you joined the free Easier Mornings challenge at Hinge Care."
E['challenge-5'] = email('What comes after these five mornings', 'As promised, the honest version.',
    label('DAY 5 OF 5') + HI + p("This week you did four small things. You gave your joints a minute's notice before standing. You warmed your hands. You stood up from a chair without pushing. You took a walk.")
    + p("Think back to the first morning, before the glass of water. Then think about this morning. Only you know the difference, and whatever it was, you made it.")
    + p("Here's what usually happens next. The week ends, nobody's checking in, and by an ordinary Tuesday the four mornings have slipped away. The Hinge Care Program is there for that Tuesday, and every morning after it, so this week becomes how your mornings go.")
    + p("Picture a morning when you don't think about your knees until lunch. That's what every small step is building toward.")
    + p("What you get from it:") + ul(["Mornings that start with moving instead of waiting.", "Help for your kind of arthritis, so you can stop trying everything.",
        "A bad day that stays one day.", "Your own numbers showing things getting easier."])
    + p("It's <b>$97, paid once</b>, or $77 if you own The Joint Reset. That's about $4 a lesson, and you keep it for good. Try it for 30 days, and if it isn't right for you, write to arthritis@myhingecare.com for a refund. Nothing renews.")
    + p("It's for you if you'd like someone walking with you, so you're not working out each morning alone. If this week gave you what you needed, that's a good answer too.")
    + btn('See the Hinge Care Program', '#') + p("Either way, keep the four mornings. They're yours.") + SIGN, CH,
    'Bullets reworded so they aren\'t the same lines readers saw in other emails. "$4 a lesson" stays, as you chose.')

GUIDE = "You're receiving this because you asked for a free book at Hinge Care."
E['notbuy-1'] = email('Your free book: 7 Things Not to Buy for Arthritis', 'Read it before your next pharmacy trip.',
    HI + p("Here's your copy of 7 Things Not to Buy for Arthritis.") + cover('/t/images/cover-money.jpg', 'Cover of 7 Things Not to Buy for Arthritis') + btn('Open your free book', '#')
    + p("Before you start, go to your bathroom shelf and count the bottles you take for your joints. Keep that number in mind while you read the first half.")
    + p("Some of it may sting. In the biggest U.S. trial of glucosamine and chondroitin, run by the National Institutes of Health, most people did no better than with a sugar pill. The good part is waiting in the second half: what does help, and most of it costs little or nothing.")
    + p("If this landed in your Promotions tab, drag it over to your main inbox so my next letter finds you. And if you know someone with a cupboard full of joint pills, forward this to them. The book is free.") + SIGN, GUIDE,
    '"Guide" is now "free book", like the site. Real cover.')
E['notbuy-2'] = email('What to do with the money you save', 'The other half of the job.',
    HI + p("If you went through your shelf after reading the book, you may have found a few bottles you're ready to stop buying. That's real money back every month.")
    + p("Then comes the question almost everyone asks next: what do I put in their place? What actually helps my kind of arthritis? What do I do on a morning when everything hurts?")
    + p("The Joint Reset answers those, so you never pay for a \"maybe\" again:")
    + ul(["Know which remedies are worth your money, which may help, and which you can stop worrying about.", "Have a plan for flare days, and know when to call your doctor.",
          "Start mornings looser, with a short warm-up and chair moves.", "Eat in a way that works with your joints, with eight easy plant-based recipes."])
    + p("It's <b>$17</b>, less than a month of many joint supplements, and it's yours to keep. You can read it on your phone and make the text as big as you like. If it isn't right for you, the 30-day promise gets you every cent back.")
    + cover(f'{SITE}/images/cover-joint-reset-green.png', 'Cover of The Joint Reset') + btn('Get the book · $17', '#') + SIGN, GUIDE,
    'Button goes straight to the book ($17 is already in the email). "Guide" is now "book".')
E['parent-1'] = email('Your free book for helping a parent with arthritis', 'Read it before your next call with them.',
    HI + p("Here's your copy of 7 Well-Meant Mistakes with a Parent Who Has Arthritis. Try to read it before your next call or visit with them.")
    + cover('/t/images/cover-parent.jpg', 'Cover of 7 Well-Meant Mistakes with a Parent Who Has Arthritis') + btn('Open your free book', '#')
    + p("You'll probably recognize a few of the seven. Most of us have said every one of them. That isn't a failing. Nobody hands you a plan when your mom or dad is told they have arthritis.")
    + p("The second half gives you the words to use instead, and a few small things you can do together that help more than any advice.")
    + p("If this landed in your Promotions tab, drag it over to your main inbox so my next letter finds you. And if a brother or sister shares the worry, forward this to them. It helps when everyone says the same thing.") + SIGN, GUIDE,
    '"Guide" is now "free book". Real cover.')
E['parent-2'] = email('A gift that asks nothing of them', "For the mornings you can't be there.",
    HI + p("You can't be there every morning. On the hard ones, your mom or dad is on their own with the stiffness, and with questions you can't always answer.")
    + p("The Joint Reset gives them answers they can turn to with the lamp on: what to do on a hard morning, which remedies are worth trying, and what to eat. It leaves them in charge of their own arthritis, which is the whole point of the free book you just read.")
    + p("And it gives you something too. The next time you call, you'll both be working from the same page.")
    + p("It's <b>$17</b>, yours or theirs to keep, with a 30-day promise. Give it as a gift, or read it first yourself. There's no rush, either. Try one line from the book on your next call first.")
    + cover(f'{SITE}/images/cover-joint-reset-green.png', 'Cover of The Joint Reset') + btn('See the gift options', '#') + SIGN, GUIDE, '"Guide" is now "free book".')
E['club-welcome'] = email('Welcome to the Club. Your library is open.', 'Your library is open, and your first Sunday email arrives this weekend.',
    label('THE HINGE CARE CLUB') + HI + p("Welcome to the Hinge Care Club. I'm glad you're here.")
    + p("Here's how it works. Every Sunday morning, one email arrives with everything for the week: a short letter that explains one arthritis study or headline in plain words, a routine, a simple recipe and a small weekend challenge.")
    + p("Each month has its own focus, with a routine that grows a little each week. This month's plan and a tracker you can print are waiting in your library now, with every routine and recipe so far. Start there today, and your first Sunday email arrives this weekend.")
    + btn('Open your library', '#')
    + p("Got a question about your own joints? Use Ask Andre at the bottom of the library page, and you'll get your own answer back by email. And Morning Coffee, the members' chat, is open on Whop whenever you'd like company.")
    + p("One tip: save the library page to your phone's home screen, so it's one tap away on a stiff morning.") + SIGN,
    "You're receiving this because you're a member of the Hinge Care Club. Need a break? Reply and tell me, and I'll help you pause or cancel.",
    'Two paragraphs that both said "waiting in your library" are now one. The PAUSE line no longer promises something Whop may not do.')

PJP = "You're receiving this because you started your Personal Joint Plan at Hinge Care."
THREE = ('<p style="font:17px/28px Arial,Helvetica,sans-serif;color:#111;margin:0 0 8px">Your three things today:</p>'
         '<ul style="list-style:none;font:17px/28px Arial,Helvetica,sans-serif;color:#111;margin:0 0 22px;padding:0">'
         + ''.join(f'<li style="margin:0 0 8px;padding:10px 14px;background:#EEF4F8;border-radius:10px">{t}</li>' for t in
                   ['Warm your stiffest joint before you stand up', 'One move from your plan, seated is fine', 'A short walk, even just to the kitchen and back']) + '</ul>')
E['plan-day12'] = email('Day 12: Castor oil at night', 'Your three things for today.',
    label('DAY 12 OF 30', '#2B6FA8') + '<p style="font:bold 25px/32px Arial,Helvetica,sans-serif;color:#000;margin:0 0 26px">Castor oil at night</p>'
    + p('Good morning Ana,') + THREE + btn("Open today's plan", '#', BTN.replace('#1E6670', '#2B6FA8'))
    + p("<b>Today's tip.</b> Soak soft cotton in castor oil, lay it over your sorest joint and cover it. Rest it there for 30 minutes to two hours, with a low heating pad on top if you like. Test a small patch of skin first, and use an old towel because it stains. It's warm, calming, and costs very little.")
    + p("<b>Today's video:</b> How to make a castor oil pack for sore joints.") + p('<a href="#" style="color:#2B6FA8;font-weight:bold">&#9654; Watch today\'s video</a>') + SIGN, PJP,
    'The 1, 2, 3 list is now three soft boxes (your pick). Time matches the book: 30 minutes to two hours, not overnight. Video kept, as you chose. Same box style goes on all 30 days.')

ORDER = ['free-1','free-2','free-3','free-4','free-5','book-1','book-4','program-1','program-3','program-4','program-6','challenge-5','notbuy-1','notbuy-2','parent-1','parent-2','club-welcome','plan-day12']
NAMES = {'free':'Free book series','book':'Book buyers','program':'Program buyers','challenge':'Easier Mornings challenge','notbuy':'Not to Buy free book','parent':'Parent free book','club':'Club','plan':'Personal Joint Plan'}

def page(k, e):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Test email: {html.escape(e["subject"])}</title></head>
<body style="margin:0;background:#F2F2F2;font-family:Arial,Helvetica,sans-serif">
<div style="max-width:640px;margin:0 auto;padding:16px 12px 40px">
<p style="font:14px/1.4 Arial;color:#4A3800;background:#FFF3D6;padding:10px 12px;border-radius:8px;margin:0 0 12px">Test preview. Not sent. <a href="index.html" style="color:#4A3800">All test emails</a><br><b>What changed:</b> {e["changed"]}</p>
<div style="background:#fff;border-radius:10px;padding:14px 16px;margin:0 0 10px;font:15px/1.45 Arial;color:#333"><b>From:</b> Hinge Care<br><b>Subject:</b> {html.escape(e["subject"])}<br><b>Preview line:</b> {html.escape(e["pre"])}</div>
<div style="background:#fff;border-radius:10px;padding:28px 22px 34px">{e["body"]}
<p style="font:13px/20px Arial,Helvetica,sans-serif;color:#555;margin:0;text-align:center">{FOOT.format(why=e["why"])}</p></div></div></body></html>'''

def main():
    os.makedirs(OUT, exist_ok=True)
    rows = ''; last = None
    for k in ORDER:
        e = E[k]; open(os.path.join(OUT, k + '.html'), 'w', encoding='utf-8').write(page(k, e))
        g = k.split('-')[0]
        if g != last: rows += f'<h2 style="font:700 20px Arial;color:#0B3B44;margin:26px 0 8px">{NAMES[g]}</h2>'; last = g
        rows += f'<p style="margin:6px 0"><a href="{k}.html" style="color:#1E6670;font:17px Arial">{html.escape(e["subject"])}</a></p>'
    idx = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Test emails | Hinge Care</title></head>
<body style="margin:0;background:#FAFAF7;font:17px/1.5 Arial,Helvetica,sans-serif;color:#1E2A2C"><div style="max-width:720px;margin:0 auto;padding:28px 18px 50px">
<h1 style="font:800 30px Arial;color:#0B3B44;margin:0 0 8px">Test emails</h1>
<p>Previews of the emails that change. Nothing has been sent, and MailerLite hasn't changed. Emails not listed here stay as they are, apart from the teal button, real covers and the mailing address line.</p>{rows}
<p style="margin-top:28px"><a href="../changes.html" style="color:#1E6670">Website test pages</a></p></div></body></html>'''
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(idx)
    print(len(ORDER), 'previews')
main()
