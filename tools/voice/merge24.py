"""v3.24：把伺服器錄好的 g24（六位新角色＋悠悠、薇姐、春嬌嬤整套）和 f2b（補錄）整理進正式語音包。
新角色放進 v8（台詞報牌）和 t1（大富翁對話）；三位重錄的不動原本的檔案（手機可能已經下載過，位置表換了會對不起來），
整套放進覆蓋用的 f2；f2 ＝ f1 ＋ 補錄 ＋ 三位整套 ＋ 新角色的預設訊息。用法：merge24.py <g24 資料夾> <f2b 資料夾> [本機補錄的 角色_代號.ogg 資料夾]"""
import glob, json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'voices'); G, F = sys.argv[1:3]; NEW = ['fu', 'hong', 'bi', 'fei', 'hai', 'tang']; FULL = ['yo', 'jie', 'ma']
def load(d):
    ix = json.load(open(os.path.join(d, 'index.json'))); O = {}
    for c, X in ix.items(): b = open(os.path.join(d, c + '.bin'), 'rb').read(); O[c] = {k: b[o:o + l] for k, (o, l) in X.items()}
    return ix, O
def save(d, c, X):
    b = b''; ix = {}
    for k, v in X.items(): ix[k] = [len(b), len(v)]; b += v
    open(os.path.join(R, d, c + '.bin'), 'wb').write(b); return ix
def put(d, ix): json.dump(ix, open(os.path.join(R, d, 'index.json'), 'w'), separators=(',', ':'), sort_keys=False)
gi, g = load(G); fi, f = load(F); v8 = json.load(open(R + '/v8/index.json')); t1 = json.load(open(R + '/t1/index.json')); _, f1 = load(R + '/f1')
for p in glob.glob(sys.argv[3] + '/*.ogg') if len(sys.argv) > 3 else []: c, k = os.path.basename(p)[:-4].split('_', 1); assert 'v_' + k in g[c], p; g[c]['v_' + k] = open(p, 'rb').read()
os.makedirs(R + '/f2', exist_ok=True); f2 = {}; vk, tk = set(v8['man']), set(t1['man'])
for c in NEW:
    V = {k[2:]: v for k, v in g[c].items() if k.startswith('v_')}; T = {k[2:]: v for k, v in g[c].items() if k.startswith('t_')}
    print(c, '台詞', len(V), '少', sorted(vk - set(V))[:6], '對話', len(T), '少', sorted(tk - set(T))[:6], '預設訊息', sum(k.startswith('x_') for k in g[c]), sum(map(len, g[c].values())) >> 10, 'KB')
    v8[c] = save('v8', c, V); t1[c] = save('t1', c, T); f2[c] = {k: v for k, v in g[c].items() if k.startswith('x_')}
for c, X in f1.items(): f2[c] = dict(X)
for c, X in f.items(): f2.setdefault(c, {}).update(X)
for c in FULL:
    X = g[c]; print(c, '整套', len(X), '台詞少', sorted(set(v8[c]) - {k[2:] for k in X if k.startswith('v_')})[:8], '對話少', sorted(set(t1[c]) - {k[2:] for k in X if k.startswith('t_')})[:8]); f2.setdefault(c, {}).update(X)
put('v8', v8); put('t1', t1); put('f2', {c: save('f2', c, X) for c, X in sorted(f2.items())}); print('f2', {c: len(X) for c, X in f2.items()})
