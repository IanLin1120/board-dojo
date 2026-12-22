"""加新角色的語音：只多放 voices/v8/<角色>.bin，並把位置加進 index.json；原本角色的檔案一個位元都不動，
已經下載過語音包的手機不用重新下載。重錄時只換掉分數比原本高的句子（分數在 log 裡）。用法：python3 add.py <ogg 資料夾> 角色 [角色…]"""
import os, sys, json, re, glob
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); from lines import *
O, IDS = sys.argv[1], sys.argv[2:]; D = os.path.join(here, '..', '..', 'voices', 'v8'); I = os.path.join(D, 'index.json'); ix = json.load(open(I)); bad = 0
def sc(F): return {(m[1], m[2]): float(m[3]) for f in F for l in open(f, encoding='utf-8') for m in [re.match(r'(\S+) (\S+) .* 相似 ([\d.]+)', l)] if m}
S0, S1 = sc([D + '/log-add.txt'] if os.path.exists(D + '/log-add.txt') else []), sc(glob.glob(os.path.join(O, '..', 'log-*.txt')))
for c in IDS:
    X = {}; miss = []; buf = b''; old = open(os.path.join(D, c + '.bin'), 'rb').read() if c in ix and os.path.exists(os.path.join(D, c + '.bin')) else None; sw = 0
    for k in [f'{e}{j}' for e, A in L[c].items() for j in range(len(A))] + list(cards):
        p = os.path.join(O, f'{c}_{k}.ogg')
        q = ix[c].get(k) if old else None; nw = os.path.exists(p) and not (q and S1.get((c, k), 1) <= S0.get((c, k), 0)); sw += nw
        if not nw and not q: miss.append(k); continue
        b = open(p, 'rb').read() if nw else old[q[0]:q[0] + q[1]]; X[k] = [len(buf), len(b)]; buf += b
    print(c, len(X), '段，缺', len(miss), miss[:8], len(buf) >> 10, 'KB', '換新', sw)
    if len(miss) > 12: bad = 1; continue
    open(os.path.join(D, c + '.bin'), 'wb').write(buf); ix[c] = X
json.dump(ix, open(I, 'w'), separators=(',', ':')); sys.exit(bad)
