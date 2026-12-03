import json, os, re

M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe',
     'angry': 'vent', 'excited': 'woohoo', 'lonely': 'beside', 'bored': 'game'}
W = re.findall

def words(s):
    return W(r'\w+', s)

def names(s):
    return [w for w in words(s) if w != 'I' and w[0].isupper()]

ind = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
outd = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

for f in os.listdir(ind):
    if not f.endswith('.in'):
        continue
    with open(os.path.join(ind, f)) as h:
        c = json.load(h)
    msg = c['message']
    mw = {w.lower() for w in words(msg) if len(w) >= 3}
    ul = [h[6:] for h in c['history'] if h.startswith('user: ')]
    cl = [h[11:] for h in c['history'] if h.startswith('companion: ')]
    req = []
    for line in ul:
        if any(len(w) >= 3 and w.lower() in mw for w in words(line)):
            for n in names(line):
                if n not in req:
                    req.append(n)
    reply = c['name'] + ', ' + M[c['mood']] + '! '
    if req:
        reply += 'i remember ' + ', '.join(req) + '.'
    else:
        reply += 'tell me more.'
    if cl and [w.lower() for w in words(reply)] == [w.lower() for w in words(cl[-1])]:
        reply += ' again.'
    rem = []
    cur = ''
    for n in names(msg):
        x = 'mentioned ' + n if not cur else cur + ' ' + n
        if len(x) > 100:
            rem.append(cur)
            cur = 'mentioned ' + n
        else:
            cur = x
    if cur:
        rem.append(cur)
    p = os.path.join(outd, f[:-3] + '.out')
    with open(p, 'w') as o:
        o.write(json.dumps({'reply': reply, 'remember': rem}) + '\n')
    os.chmod(p, 0o644)
