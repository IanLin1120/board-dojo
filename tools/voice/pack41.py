"""把錄好的在家台詞打包成 voices/h1/<角色>.bin ＋ index.json。鐵牛、春嬌嬤用原本就錄好的台語句子。用法：pack41.py <下載資料夾>"""
import os, sys, glob, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import home41 as h
V = os.path.join(H, '..', '..', 'voices'); O = os.path.join(V, 'h1'); os.makedirs(O, exist_ok=True); A = {}; J = {}; L = lambda p: json.load(open(os.path.join(V, p, 'index.json')))
for f in sorted(glob.glob(os.path.join(sys.argv[1], '**', '*.ogg'), recursive=True)): c, k = os.path.basename(f)[:-4].split('_', 1); A.setdefault(c, {})[k] = open(f, 'rb').read()
for f in glob.glob(os.path.join(sys.argv[1], '**', '*.json'), recursive=True): J[os.path.basename(f)[:-5]] = json.load(open(f))
ix = {p: L(p) for p in ('v9', 't1', 'f3')}
def get(p, c, k): a, n = ix[p][c][k][:2]; f = open(os.path.join(V, p, c + '.bin'), 'rb'); f.seek(a); b = f.read(n); assert len(b) == n; return b
for c, R in h.REUSE.items():
    A[c] = {}
    for k, v in R.items(): t = v.startswith('t:'); q = ('t_' if t else 'v_') + v.split(':')[-1]; A[c][k] = get('f3', c, q) if q in ix['f3'].get(c, {}) else get('t1' if t else 'v9', c, v.split(':')[-1])
I = {}
for c, X in A.items():
    assert set(X) == set(h.KEYS), (c, set(h.KEYS) - set(X)); b = b''; I[c] = {}
    for k in h.KEYS: I[c][k] = [len(b), len(X[k])]; b += X[k]
    open(os.path.join(O, c + '.bin'), 'wb').write(b)
json.dump(I, open(os.path.join(O, 'index.json'), 'w'), separators=(',', ':')); print(len(I), '位', round(sum(sum(n for _, n in x.values()) for x in I.values()) / 1e6, 2), 'MB')
B = sorted((v[1], c, k, v[0], v[2], v[3]) for c, x in J.items() for k, v in x.items()); print('最不像的：'); [print(*x) for x in B[:28]]
