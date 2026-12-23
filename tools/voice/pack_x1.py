"""打包 voices/x1：god.bin（神靈）、qc.bin（12 句預設訊息，所有角色）、index.json。用法：pack_x1.py <ogg 資料夾>"""
import os, sys, json, x1
O = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'voices', 'x1'); os.makedirs(D, exist_ok=True); ix = {}; bad = 0
for n, K in (('god', [f'{g}_say{j}{a}' for g in x1.GOD for j in range(len(x1.god(g))) for a in 'ab']), ('drv', [f'drv_{k}{a}' for k, _, _ in x1.drv() for a in 'ab']), ('qc', [f'{c}_qc{j}' for c in x1.ZH + x1.NN for j in range(12)])):
    X, buf, miss = {}, b'', []
    for k in K:
        p = os.path.join(O, k + '.ogg')
        if not os.path.exists(p): miss.append(k); continue
        b = open(p, 'rb').read(); X[k] = [len(buf), len(b)]; buf += b
    open(os.path.join(D, n + '.bin'), 'wb').write(buf); ix[n] = X; print(n, len(X), '段，缺', len(miss), miss[:20], len(buf) >> 10, 'KB'); bad |= len(miss) > 8
json.dump(ix, open(os.path.join(D, 'index.json'), 'w'), separators=(',', ':')); sys.exit(bad)
