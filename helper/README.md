# Hingewell Co free helper

Gathers the raw material the scheduled tasks need, for free, on GitHub Actions
(public repo = free minutes). No Claude credits, and it runs even when the laptop is asleep.

- `daily_brief.py morning` (about 4:05 am ET, Sun to Fri): new studies from PubMed (trials,
  reviews, cohorts, last 3 days), arthritis news, cold snaps and pressure drops in 12 US cities,
  dates in the next 7 days, real Google search suggestions, fresh Reddit questions, our posts from
  the last 8 days, and a check of the site's links and sitemap.
  Writes `helper/briefs/YYYY-MM-DD.md` (+ `.json`) and `helper/briefs/latest.md`.
- `daily_brief.py refresh`: fresh Reddit questions only (not scheduled: Reddit refuses GitHub's servers),
  in `helper/briefs/latest-forums.md`, before the midday and evening answer runs.

The brief is leads, not facts: tasks still open the primary source before anything goes out.
Any source that can't be reached is listed under "Couldn't reach" so the task checks it itself.
Briefs older than 21 days are deleted. Run it by hand from the Actions tab (Run workflow).
