"""把重錄的 g26 和原本的語音合成正式的 v9＋f3。每一句挑比較準的：新的分數不輸舊的就用新的，否則留舊的。
用法：merge26.py（在 voices/ 下讀 g26、v8、f2，寫出 v9、f3 和 cur.json）。台語句子和沒重錄的角色照舊"""
import os, json
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'voices'); L = lambda p: json.load(open(os.path.join(V, p, 'index.json')))
ix = {p: L(p) for p in ('v8', 'f2', 'g26')}; SC = json.load(open(os.path.join(V, 'g26', 'score.json'))); B = {}
# 補錄的（g26b）：併進來一起挑
if os.path.exists(os.path.join(V, 'g26b', 'index.json')): ix['g26b'] = L('g26b'); [SC.setdefault(c, {}).update(z) for c, z in json.load(open(os.path.join(V, 'g26b', 'score.json'))).items()]
else: ix['g26b'] = {}
def get(p, c, k):
    if (p, c) not in B: B[p, c] = open(os.path.join(V, p, c + '.bin'), 'rb').read()
    a, n = ix[p][c][k][:2]; b = B[p, c][a:a + n]; assert len(b) == n; return b
def old(c, k): return get('f2', c, 'v_' + k) if 'v_' + k in ix['f2'].get(c, {}) else get('v8', c, k) if k in ix['v8'].get(c, {}) else None
def better(c, k):
    s = SC.get(c, {}).get(k)
    if not s: return False
    o = s[-1]
    if o is None: return True
    return s[2] >= o - .02 if not isinstance(o, list) else s[1] >= o[0] - .15 or s[2] > o[1] + .2
def put(d, X):
    os.makedirs(os.path.join(V, d), exist_ok=True); J = {}
    for c, K in X.items():
        b = b''; J[c] = {}
        for k, v in K.items(): J[c][k] = [len(b), len(v)]; b += v
        if K: open(os.path.join(V, d, c + '.bin'), 'wb').write(b)
        else: J.pop(c)
    json.dump(J, open(os.path.join(V, d, 'index.json'), 'w'), separators=(',', ':')); return sum(len(v) for K in X.values() for v in K.values())
N = {}; st = {}
for c in ix['v8']:
    ks = list(dict.fromkeys(list(ix['v8'][c]) + [k[2:] for k in ix['f2'].get(c, {}) if k.startswith('v_')] + list(ix['g26'].get(c, {})))); N[c] = {}; n = 0
    for k in ks:
        q = 'g26b' if k in ix['g26b'].get(c, {}) else 'g26'; w = k in ix[q].get(c, {}) and better(c, k) or old(c, k) is None; N[c][k] = get(q, c, k) if w else old(c, k); n += w
    st[c] = (n, len(ks))
F = {c: {k: get('f2', c, k) for k in K if not k.startswith('v_')} for c, K in ix['f2'].items()}
print('v9', round(put('v9', N) / 1e6, 1), 'MB  f3', round(put('f3', F) / 1e6, 1), 'MB'); print('新／全部', st); json.dump({'v': 'v9', 'f': 'f3'}, open(os.path.join(V, 'cur.json'), 'w'), separators=(',', ':'))
