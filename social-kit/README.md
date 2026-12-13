# Hingewell Co daily social kit

## START HERE (Dec 13, 2026): the modern formats lead
Mardochee approved the new post styles on Dec 13. Use `modern.py` for posts from now on; `render.py` layouts are the fallback.
- `python3 modern.py days/dMMDD` reads `days/dMMDD/modern.json` and writes `days/dMMDD/img/ID.jpg` (1080x1350, used on every platform). It needs Playwright with Chromium.
- Formats: cover (magazine cover, real person), search (search bar with real suggestions), texts (phone thread, an illustration, never a real customer), number (giant number and a teaching bar), marker (handwritten notes and arrows on a photo), note (phone note), poll, book (product post led by what the reader gets), slidecover and slide (swipe sets).
- One of each, ready to copy: `days/samples1213/modern.json`.
- Handwritten marker notes and drawings on photos are allowed (Mardochee, Dec 13). The old "real photos only, no drawings" rule is removed.
- No two posts in a day share a format, except slides of one swipe set. Only the corner mark, the brand fonts and the voice stay the same.
- A new format is welcome whenever a post has a better idea. Add it to modern.py.
- Posts per day and the per-platform plan are in the project doc `claude/post-redesign-dec13.md`.

Used by the daily posting task. The rules (voice, mix, value ladder) are in the claude.ai project doc `claude/daily-posting-playbook.md`.

## Design variety (Mardochee, Dec 9)
Use the graphic-designing skill every day. Mix the layouts: no more than 2 posts of the same layout in a day, and change the accent color from post to post. The footer (icon, Hingewell Co, hingewellco.com) keeps the brand recognizable.
Layouts in render.py: classic, full, stat, zoom (magnified circle pointing at a detail), compare (two photos with labels), myth (struck-through myth, then the fact), layered (second photo as a framed card on top). Extras: "badge", "accent" (teal, amber, coral, sage), "photo2". See days/demo/posts.json for one of each.
Combining photos is welcome when it makes the point clearer (a zoomed detail, side-by-side, a photo card on a scene). Keep it honest: never fake a result, a before/after or a study. New layouts can be added to render.py if a post needs one.
Color themes (Mardochee, Dec 9): every post sets "theme". 28 choices: forest, navy, plum, terracotta, sky, sunrise, charcoal, lavender, mustard, rose, ocean, sage, midnight, paper, berry, olive, clay, slate, peach, mint, wine, denim, sand, butter, blush, espresso, pine, aubergine. With 10 posts a day, use 10 different themes: no theme twice in one day, and don't reuse yesterday's order. New themes can be added to render.py (bg, ink, brand, onbrand, acc); render.py fixes weak contrast by itself.
Type styles (Mardochee, Dec 9: different fonts are welcome): every post sets "type". 10 choices: modern (Inter), editorial (Lora, italic highlight), classic (Crimson Text), slab (Bitter), poster (Anton, capitals), heavy (Archivo Black), round (Poppins), geo (Montserrat), human (Fira Sans), bookish (Cardo). Use at least 5 a day and match the feeling: serif styles for calm or evening posts, poster and heavy for stats and myths, round for questions. All are free Google Fonts already installed. The footer always stays in Inter so the brand is recognizable.
More layouts: words (text only on a color page), arch (photo in an arch), steps (numbered list, field "steps": 3 short lines), duotone (photo tinted in one color with a frame), bubble (question in a speech bubble), strip (three photos, field "photos"). 13 layouts in all. See days/styles/posts.json for all 28 themes with every layout and type style.
Photos: easy-kitchen.jpg, dawn-bedroom.jpg and sunrise-hills.jpg are illustrations too. Prefer real photos.
Surprise posts (Mardochee, Dec 9): the lists above are a starting kit, not a cage. Every now and then (about 1 post a day, some days 2, some days none) make something that isn't on the lists: a new layout, a new color mix, a new font pairing, a new way of combining photos. Don't plan it on a fixed schedule; do it when a post gives you a good idea. If it turns out well, keep it in render.py so it can be used again. It still has to be easy to read, honest, and carry the same footer.

## Make a day
1. `days/dMMDD/posts.json`: 10 posts. Fields: id, time ("8:00 AM"), page (site page, or "" for no link), photo (file in `lib/`), pos, tag, headline (`<em>` for the teal words), sub, source, text (FB/IG body, ends with a lead-in line for the link), x (short, under 255 chars before the link), tags (IG hashtags), pin_title, pin_desc. Copy `days/d1209/posts.json` as the model.
2. `python3 render.py dMMDD` makes `days/dMMDD/img/NN-ig.jpg` (1080x1350), `NN-pin.jpg` (1000x1500) and `NN-x.jpg` (1600x900).
3. Copy the images to `/social/YYYY-MM-DD/` in the site repo, add `send.html` (copy from `/social/2026-12-09/send.html`), commit, push, wait about a minute for GitHub Pages.

## Times (ET, browser time)
8:00, 9:30, 11:00 AM, 12:30, 2:00, 3:30, 5:00, 6:30, 8:00, 9:00 PM. Friday: finish before sundown (about 4:00 PM in winter), so squeeze the 10 between 7:00 AM and 4:00 PM. No posts on Saturday.

## Links
`https://www.hingewellco.com/PAGE?utm_source=facebook|x|pinterest|youtube&utm_medium=post|pin&utm_campaign=dMMDD_NN`. Instagram gets "Link in bio: hingewellco.com" plus hashtags instead.

## Getting images into the composers (Chrome)
Sites block fetches to hingewellco.com, so add a red button to the page with JS whose onclick runs `window.open('https://www.hingewellco.com/social/DATE/send.html?f=01-ig.jpg,02-ig.jpg,...')`, plus a `message` listener that stores `e.data.files` (name and buf). Click the button with a real click (popups need a gesture). Then either set the files on the file input with DataTransfer and dispatch `change`, or override `HTMLInputElement.prototype.click` so the site's own "add photo" click receives the file.

## Platform notes
- Pinterest: ca.pinterest.com/pin-creation-tool/. Set the image on `input[type=file]`, type title, description, link, turn on "Publish at a later date", pick the time from the list (`button` whose text is "08:00 AM"), Schedule, confirm. Check the toast "Scheduled for Dec N at ...".
- X: open composer with the sidebar Post button (no page reload), set image on `[role=dialog] input[data-testid=fileInput]`, paste text with a ClipboardEvent on `[data-testid=tweetTextarea_0]`, click `[data-testid=scheduleOption]`, set the 6 selects (month, day, year, hour, minute, am/pm) with the native value setter plus `change`, click `[data-testid=scheduledConfirmationPrimaryAction]`, wait until `[data-testid=tweetButton]` is enabled, click it. Wait for the selects to appear before setting them.
- Facebook + Instagram: business.facebook.com composer. "Add photo/video" (file input via the click override), tick "Customize post for Facebook and Instagram", paste FB text into the editor, click the Instagram tab (role=tab), paste IG text, tick "Set date and time". Focus each `input[placeholder="mm/dd/yyyy"]` with JS, then keyboard: ctrl+a, type 12/09/2026, Tab, hour, Tab, minutes, Tab, A or P. Click Schedule, then "Maybe later" on the boost box.
- YouTube Posts: channel Posts tab composer. Paste text into `#contenteditable-root`, Image > "select from your computer", Post dropdown > Schedule post, pick time from `tp-yt-paper-item` (text uses a narrow space before AM/PM). The channel needs phone verification (youtube.com/verify) to get past the daily post limit and to make links clickable.

## Never
Mention the old names or myhingecare.com. Use the AI-looking illustrated people images (chair-exercise, walk-together, warm-mug-hands). Post the same day twice.

## Video posts (Mardochee, Dec 9)
- Some days, not every day, a few posts can be short vertical videos (1080x1920) made with video.py: words appear in timed blocks over moving photos or stock clips, ending on a brand card. See days/vdemo/videos.json.
- Clips must be beautiful, worth stopping the scroll for, and free for business use: Pixabay first (Pixabay Content License), Pexels or Mixkit also fine. No AI-generated, cartoon or iStock (paid, sponsored) clips. Never take clips from YouTube or other sites without a free license.
- The workspace can't reach pixabay.com. What works in Mardochee's Chrome (tested Dec 9): a pixabay.com tab can read search pages; a hingewellco.com page can fetch cdn.pixabay.com video files (URL pattern cdn.pixabay.com/video/YYYY/MM/DD/ID-HASH_{tiny,small,medium,large}.mp4, same path as the _tiny.jpg thumbnail). GitHub's upload page (signed in as healthcure5) can receive them by postMessage when it opens the hingewellco.com page itself (button click). Pixabay and GitHub pages can't talk to each other directly.
- Route works (Dec 9, 9:50 am): small batches (2 to 9 clips) uploaded and committed to branch clips-inbox, folder inbox/. Big batches stall. Commit button: "Commit changes".
- Reviewed Dec 9 (tiny versions): keep 153821 mountain sunrise (vertical), 170258 sunset coast silhouette, 205422 misty sunrise village, 78735 woman with mug, 6096 park couple walking; maybe 217105 rain window, 44096 seniors exercising; check AI tag first on 285759 coffee steam window; reject 349995 (looks AI), 243647 and 270538 (illustrated). Still to review: 133333, 44289, 139364, 106674, 34971, 11596, 282995, 108179 (batch was mid-upload).
- Earlier problem: the GitHub web upload stalled on Dec 9 (stuck at "Uploading 1 of 19") while Chrome was very slow. Until a reliable route is found, Mardochee can download chosen clips and attach them in chat; put them in clips/ (re-encoded short and small) and use "clip" in videos.json.
- Candidate clips picked Dec 9 (Pixabay IDs): 285759 coffee steam sunrise, 153821 mountain sunrise, 205422 sunrise mountain village, 78735 woman with hot mug, 270538 senior couple travel, 243647 couple together, 6096 park couple walking, 44096 senior adult, 349995 tai chi, 217105 rain on window, 133333 autumn road walk, 170258 woman at sunset coast, 44289 sunset beach, 139364 beach sunrise, 106674 cabin fireplace, 34971 tea making, 11596 cooking garlic, 282995 hiking trail, 108179 forest path. Check each one by eye before use.
