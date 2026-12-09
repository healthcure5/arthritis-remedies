# Email improvement plan (Dec 8) - working notes
Mardochee's decisions (pop-ups, Dec 8):
- Keep what was working; change angle without changing the plan. Emails exist to build trust, give value (some how, never the whole how), be there for them, and nudge up the ladder (free -> $17 book -> $77/$97 Program -> $9 Club / $247 plan).
- Each set feels like a fresh voice/new person now and then; new topic, new side the reader didn't see; feels like we keep learning, but never like we're bad at our job.
- Ask him with pop-up questions whenever unsure.
- 7 Things follow-ups: BLEND (money-saving door first: bottle count, label check, cheap cream that works, pays for itself; then into getting better and the book).
- Restore old lines: cupboard count + "less than a month of pills" (FG5, 7T welcome), "ten things at once" (FG6), "pays for itself" (7T last), Club Dec 13 title "Do arthritis gloves help?".
- Boomerang: "doesn't matter".
- Plan day 12 Barbara O'Neill video: LEAVE IT.
- Heal: keep as is.
- New free-reader emails: THREE SEPARATE series (one per free book), 14 each, EVERY OTHER DAY, voice "Letters and questions", 2 of every 7 are honest offers (the $17 book; parent series = book as gift).
- Grandmother detail (real, from Mardochee): she talked about what she couldn't do anymore; she loved to garden and couldn't garden for a while; for a while she couldn't walk up the stairs; it started in her hip and moved down to her knees and ankles.
- Fix all: live bugs, lost details, repeated phrases ("move, eat, rest and live", "bad day stays one bad day": max once per series), banned not-X-but-Y shapes, carry-overs (except day 12), plain-text sync.
- Then pass 2 (re-read skills fully, review all) and pass 3 (re-read skills, review all), target 9/10.
- At the end DELETE project doc claude/email-rating-old-vs-new-dec8.md.

Done so far (Dec 8):
- 7T delivery: bottle count restored (HTML). Plain text still to sync.
- FG E1: Promotions tip back in body (HTML). Plain to sync (also remove stale P.S. in plain).
- Challenge follow-up: "A couple of days ago I told you about the Hingewell Program" + plain synced; alt text "gentle stretch" -> "slow stretch" (other challenge emails still have "gentle stretch" in alt text: fix all).
- Pass 1 pushed (Dec 8): FG E3 (grandmother details + pharmacy-shelf line), E5 (cupboard count, less than a month of pills, flare-plan bullet), E6 (ten things at once, no slogans); FG plain texts synced (1000-char cap: trimmed + "Read the full email: {$url}").
- 7T delivery + D1-D6 blended and pushed with subjects back to originals (The cheapest thing that helps / How to read a supplement label / The bracelet, the magnet and the cream / The move that keeps you independent / What I'd spend $17 on / Save more than you spend).
- Parent E5: repeated phrase replaced. Member B8: "keep the money" restored; B2 + reader A10 plain synced. Challenge alt text fixed in all 7.
- Club Dec 13 campaign: "Do arthritis gloves help?" + NHS line restored, overreach removed, rescheduled 13:00 UTC Dec 13.
NEXT: write src/30-fg-letters.txt, 31-nb-letters.txt, 32-parent-letters.txt (14 each, every other day, letters-and-questions voice, 2 offers per 7), then create groups + automations + hook end of existing follow-ups. Then pass 2 and pass 3.

## Dec 8 (later): letters series live
- New groups: Letters 7 Bad Habits 206293723288438770, Letters 7 Things 206293723979449517, Letters parent 206293724535194931.
- New automations (live, every other day, 08:00 subscriber time, exclude buyers, exit if removed from group):
  - fgl 01-14 (src/30-fg-letters.txt): 206293758202873712
  - nbl 01-14 (src/31-nb-letters.txt): 206293782532982491
  - pl 01-14 (src/32-parent-letters.txt): 206293813853947075
- Hand-offs: copy_to_group added at end of Free Guide, 7T follow-ups and Parent follow-ups.
- Buyers: remove_from_group (all 3 letters groups) added at start of JR welcome, Program welcome, PJP delivery.
- Fixed live: fg-e7 bullet ("One rough day that doesn't undo a good week."), nb-d5 flare bullet + stale plain text.
- Passes 2 and 3 done on all new letters (value framing in offers, varied guarantee lines, repeat-phrase scan, rhythm scan, fact check against club/site sources).
- DONE: Morning Coffee removed (Mardochee: no longer part of the Club) from Club welcome, member B13 and the library page.

## Dec 8 evening: F Formula pass (sections 1-5 done, live)
- Free Guide (7), 7 Things follow-ups (2 touched), parent follow-ups (6 rewritten fuller: src/21-parent-followups.txt, order fixed to match live steps), letters (jokes in fgl-05, pl-09; thank-you gift = free Club sample week in fgl-13, nbl-13, pl-13).
- Book: welcome gift (sample week), touches in A1, A3, A4, A7, A9, A14.
- Program: welcome offers a personal reply pointing to the right lessons; touches in B1, B2, B3, B7, B14.
- Book/Program/member edits were done live only (no src files for those series).
- NEXT: Section 6, Club welcome + Sunday campaigns (tools/club/month1.json, build_club.py, ml_campaign.py).

## Dec 8: Personal Joint Plan F Formula pass (live)
- Automation 205027652819485850: a personal note from Andre added before the signature on all 31 emails (welcome + Days 1-30), plain texts updated with the note and "Andre".
- Notes live in tools/personal-plan/andre_notes.py (not yet wired into tools/dec2/email_copy.py; rebuild would drop them).
- Milestones: Day 7 reply offer (Andre writes back with a next-week tip), Day 14 asks what's still hard, Day 21 affirmation, Day 25 serious, Day 30 thank-you personal note promise.
- These replies need answers from Andre: Day 0, 4, 7, 14, 30.
- Delivery email (205116438038448025): added "The more you tell us, the better it fits..." paragraph.

## Dec 8: Easier Mornings Challenge F Formula pass (live, 204873280085034566)
- One personal line added before "Andre" on the invitation and Days 1 to 5 (HTML and plain text). The follow-up email was left as is.
- Invitation: the "side-eye" line for people who have tried everything. Day 1: offer to swap a move by reply (Andre answers these). Day 2: warm-water joke. Day 3: credit for the stands. Day 4: fridge joke. Day 5: "you showed up" affirmation.

## Dec 8 evening: one-offs F Formula pass (live)
- 7 Things delivery (204884739190949614): "labels are very good at hope" line; plain text shortened and the audiobook link fixed to match the HTML (2c0c5288).
- Parent delivery (204884747555439969): caregiver affirmation line.
- Program (204521847128065833): day 10 adds "no lecture... I'll write back with the single lesson I'd open first"; Plan offer adds "Someone else does the planning, and you do the moving"; day 45 adds "weeks of real attention" affirmation.
- Book (204521844701660717) day 14 check-in: offer of one small thing to try first, by reply.
- Inbox assistant instructions updated to answer these two new promises (signed Andre).

## Dec 9: send times and Sabbath pause (live)
- Every series delay that lands an email now waits for 5:00 a.m. subscriber time, Sunday to Friday only (next_weekday Mon-Fri+Sun, hour 5). Saturday emails roll to Sunday 5 a.m.
- Fixed waits (Free Guide Series, Book day 14, Program day 10/plan offer/day 45, Challenge follow-up) were converted to hours (24N-20) with a 5 a.m. Sun-Fri step added after each, so spacing stays the same.
- Instant emails (deliveries, welcomes, "Your plan is ready") still send the moment someone signs up or buys.
- All 7 Club Sunday letters (Dec 13 to Jan 24) rescheduled to 5:00 a.m. in each reader's time zone.

## Dec 9: move-forward rule and "Club member emails" section
- Upgrade stops the old series (exit when no longer matches):
  - 7T follow-ups, Parent follow-ups, 3 Letters series: stop on Book, Program, Club or Plan.
  - Reader series: stops on Program, Club or Plan.
  - Member (Program) series: stops on Club or Plan.
- Not applied to deliveries/welcomes (they deliver a bought product), Free Guide Series or Challenge (step 0 delivers what they asked for).
- Club items renamed with prefix "Club member emails": welcome automation, 2 old series (off), Dec 6 draft (held), 7 Sunday campaigns Dec 13 to Jan 24 (rescheduled 05:00 subscriber time).

## Dec 9: Club member emails, one weekly rhythm
- Sunday letter (7 scheduled, Dec 13 to Jan 24) plus short Monday move, Wednesday kitchen and Friday weekend tips.
- 21 new short campaigns, Dec 14 to Jan 29, same calendar dates for every member, 05:00 subscriber time. Source: tools/club/tips.py, build_tips.py, out/tips/index.json (campaign ids).
- Written with the hyperskill (ghostwriter, happy-writer, experienced-copywriter, sales-page research, anti-ai-writing last, business-shared-rules).
- Old Sunday-letter and Mon-Wed-Fri automations stay off.

## Dec 9: standing send time is 8 am (subscriber time) for every email
- All 131 weekday wait steps across 12 automations moved from 05:00 to 08:00 (verified). Sabbath pause unchanged (Sun to Fri only).
- All 28 Club member campaigns (Dec 13 to Jan 29) rescheduled to 08:00 timezone-based.
- Rule for all future emails and campaigns: 8 am in the reader's time zone, Sunday to Friday, never Friday sundown to Saturday sundown.
- Exceptions by design: purchase deliveries and first welcome emails send right away.
