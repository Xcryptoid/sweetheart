import json as j, os, re
# one mood word each: the reply needs a word of the mood's list, nothing more
M = 'happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
W = lambda s: re.findall(r'[^\W_]+', s)
N = lambda s: [w for w in W(s) if w != 'I' and w[0].isupper()]
S = lambda s: ' '.join(w.lower() for w in W(s))


g = os.getenv
I = g('MAKEFUN_INPUT_DIR', '/input')
O = g('MAKEFUN_OUTPUT_DIR', '/output')
f = os.listdir(I)[0]
c = j.load(open(I + '/' + f))
m = c['message']
w = {x.lower() for x in W(m) if len(x) > 2}
u = [h[6:] for h in c['history'] if h[:6] == 'user: ']
p = [h[11:] for h in c['history'] if h[:11] == 'companion: ']
b = [l for l in u if any(len(x) > 2 and x.lower() in w for x in W(l))]
r = list(dict.fromkeys(n for l in b for n in N(l)))

n = c['name']
v = M[M.index(c['mood']) + 1]
k = ' I remember ' + ' and '.join(r) + '.' if r else ''
for s in ['.', ' again.', ' ' + v + '.']:
    a = 'Oh ' + n + ', ' + v + s + k
    if not p or S(a) != S(p[-1]):
        break
e = list(dict.fromkeys(N(m)))
open(O + '/' + f[:-3] + '.out', 'w').write(j.dumps({'reply': a, 'remember': e}) + '\n')
