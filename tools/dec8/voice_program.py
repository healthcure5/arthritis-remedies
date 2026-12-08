"""Dec 8 voice pass on the Hingewell Program (program-38d69f61/index.html, CN data). Facts and safety lines unchanged."""
import re, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'program-38d69f61/index.html')
t = open(P).read()
m = re.search(r'(?:const|let|var)\s+CN\s*=\s*', t)
obj, end = json.JSONDecoder().raw_decode(t[m.end():])
blob = t[m.end():m.end() + end]
asc = '\\u' in blob
L = obj['lessons']
def ins_after(text, anchor, new):
    assert anchor in text, anchor[:40]; return text.replace(anchor, anchor + new, 1)

W = obj['welcome']
W['body'] = ins_after(W['body'], "Most people who find this Program have already tried a lot.",
  "\n\nI'm Andre. My grandma lived with arthritis. She worked hard to move more, and it helped, slowly. But nobody told her which moves fit her joints, or how long to do them, so we guessed. This Program is the part we never had. It shows you what to do, one small step at a time, so you don't have to guess the way we did.")

L['mv1']['body'] = ins_after(L['mv1']['body'], "Sitting still is what makes them stiff and weak.",
  "\n\nI saw this with my grandma. When arthritis changed the way she walked, she made herself move more, and over time she won back some of what she'd lost. Moving was never the problem. Not knowing which moves, or how much, was. That's what the rest of this Program gives you.")

L['w7a']['body'] = "I spent a lot of nights sitting up with my grandma when pain kept her awake. So this lesson matters to me. Small changes really can make the nights shorter.\n\n" + L['w7a']['body']
L['w7a']['body'] = L['w7a']['body'].replace("so you aren't wrestling with them at midnight.", "so you aren't wrestling with them at midnight. The pillows always win that fight.")

L['w6c']['body'] = ins_after(L['w6c']['body'], "Giving them a clear job is a kindness to them too.",
  "\n\nMy grandma was a helper like that. She'd find me in the house, ask \"How hungry are you?\", and tell me to come downstairs in 30 minutes. If you're that kind of person, letting someone help you back can feel strange. It's still allowed.")

L['w2c']['body'] = L['w2c']['body'].replace("Good days just feel too good to waste.", "Good days just feel too good to waste. On a good day, everyone thinks they can repaint the house before lunch.")

L['w8c']['body'] = ins_after(L['w8c']['body'], "That's a lot.",
  "\n\nMy grandma used to say, \"Come downstairs in 30 minutes,\" and something good was always waiting. Your joints are slower than her kitchen. But keep showing up, and something good will be waiting for you too.")

obj['grad']['body'] = (obj['grad']['body'] + " Most people who start a program like this stop somewhere in the middle. You didn't. My grandma would have had a plate waiting for you. Keep the small steps going, come back to any lesson whenever you need it, and be proud of how far you've come.")

new = json.dumps(obj, ensure_ascii=asc)
t = t[:m.end()] + new + t[m.end() + end:]
open(P, 'w').write(t)
print('done; ascii', asc, len(blob), len(new))
