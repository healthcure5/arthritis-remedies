"""Dec 8: light Club mentions through the Program (user chose this over the Nov 25 no-selling rule)."""
import re, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'program-38d69f61/index.html')
t = open(P).read()
m = re.search(r'(?:const|let|var)\s+CN\s*=\s*', t)
o, e = json.JSONDecoder().raw_decode(t[m.end():])
L = o['lessons']
def before_example(k, para):
    b = L[k]['body']; a = '\n\n## For example'
    assert a in b and 'Hingewell Club' not in b, k
    L[k]['body'] = b.replace(a, '\n\n' + para + a, 1)
before_example('w5b', "If you like having a routine handed to you, that's what the Hingewell Club does after the Program. Each month it takes one part of the body, like sore knees, and gives you four weeks of small steps like these.")
before_example('w6b', "If your hands give you the most trouble, the Hingewell Club spends a whole month on warm hands, from the first warm-up to the jobs that hurt.")
before_example('w7a', "Better nights gets a whole month in the Hingewell Club too, if you ever want four weeks on it with a tracker.")
before_example('w8c', "You don't have to keep going alone. When you finish, the Hingewell Club can pick up where this leaves off. One email every Sunday tells you that week's small steps, everything waits in a members' library, and a real person answers your questions. It's $9 a month for the first 50 members, and you can cancel any time. You'll find it at hingewellco.com/club.html.")
g = o['grad']['body']
assert 'Club' not in g
o['grad']['body'] = g + "\n\nIf you'd like company for the next part, the Hingewell Club sends one email every Sunday with small steps for one part of the body each month. No pressure. It's there if you want it: hingewellco.com/club.html."
t = t[:m.end()] + json.dumps(o, ensure_ascii=False) + t[m.end() + e:]
open(P, 'w').write(t); print('ok')
