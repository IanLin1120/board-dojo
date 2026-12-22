"""加新角色的語音：只多放 voices/v8/<角色>.bin，並把位置加進 index.json；原本角色的檔案一個位元都不動，
已經下載過語音包的手機不用重新下載。用法：python3 add.py <ogg 資料夾> 角色 [角色…]"""
import os, sys, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); from lines import *
O, IDS = sys.argv[1], sys.argv[2:]; D = os.path.join(here, '..', '..', 'voices', 'v8'); I = os.path.join(D, 'index.json'); ix = json.load(open(I)); bad = 0
for c in IDS:
    X = {}; miss = []; buf = b''
    for k in [f'{e}{j}' for e, A in L[c].items() for j in range(len(A))] + list(cards):
        p = os.path.join(O, f'{c}_{k}.ogg')
        if not os.path.exists(p): miss.append(k); continue
        b = open(p, 'rb').read(); X[k] = [len(buf), len(b)]; buf += b
    print(c, len(X), '段，缺', len(miss), miss[:8], len(buf) >> 10, 'KB')
    if len(miss) > 12: bad = 1; continue
    open(os.path.join(D, c + '.bin'), 'wb').write(buf); ix[c] = X
json.dump(ix, open(I, 'w'), separators=(',', ':')); sys.exit(bad)
