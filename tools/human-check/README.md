# Human check

Run before any post, caption, reply, comment or email goes out:

    python3 tools/human-check/check.py draft.txt
    python3 tools/human-check/check.py draft.txt --fix clean.txt   # removes hidden characters and em dashes

PASS needs an overall score of 70 or more, no score under 55, and no HARD line. Fix every HARD line first,
then the weakest score, and run it again. Two rounds is normal. If it takes five, write a new draft.

It follows the anti-ai-writing skill (Dec 14, 2026 additions). It's a filter, never proof of who wrote something.
Try it: example-bad.txt scores REVIEW 33, example-good.txt (a real Dec 13 reply) scores PASS 86.
