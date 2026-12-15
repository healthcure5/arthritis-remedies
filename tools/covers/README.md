# Book covers (Dec 14, 2026)

The four book covers on the site, in the "grainy gradient" look from Charles Liu's charles-create-graphics (MIT).
Each folder: piece.html (live type), work/field.json (the colour field), grain.css.

Rebuild one (kit from the graphic-designing skill's kit folder, or charles-create-graphics):
  python3 -I <look>/field.py <dir>/work/field.json --out <dir>/pic/field.png
  CHROME_PATH=/usr/bin/google-chrome node <kit>/print.mjs render <dir> --scale 2
Then resize out/piece.png to 900 x 1200 into images/ (cover-joint-reset.jpg, cover-habits.jpg, cover-habits-rust.jpg,
cover-money.jpg, cover-parent.jpg; cover-joint-reset-green.png at 510 x 680 for emails) and bump ?v= on the pages.

reset = structure B (sunrise on a horizon), habits = D (glow from one side), money = A (bands over paper),
parent = C (dark over light).
