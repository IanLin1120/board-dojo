"""把對話語音打包成 voices/t1：每位角色一個檔、一份位置表。用法：pack_talk.py <ogg 資料夾>"""
import os, sys, json, talk
O = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'voices', 't1'); os.makedirs(D, exist_ok=True); I = os.path.join(D, 'index.json'); ix = json.load(open(I)) if os.path.exists(I) else {}; bad = 0
R = {c: [r[0] for r in talk.rows(c)] for c in talk.T}; R['god'] = [f'{g}_say{j}' for g, q in talk.GOD.items() for j in range(len(q['L'].split('|')))] + [f'sys_say{j}' for j in range(len(talk.SYS.split('|')))]
for c, K in R.items():
    X, buf, miss = {}, b'', []; F = os.path.join(D, c + '.bin'); old = open(F, 'rb').read() if c in ix and os.path.exists(F) else None
    for k in K:
        p = os.path.join(O, f'{k}.ogg' if c == 'god' else f'{c}_{k}.ogg')
        q = ix[c].get(k) if old else None  # 這次沒有重錄的，沿用原本的
        if not os.path.exists(p) and not q: miss.append(k); continue
        b = open(p, 'rb').read() if os.path.exists(p) else old[q[0]:q[0] + q[1]]; X[k] = [len(buf), len(b)]; buf += b
    print(c, len(X), '段，缺', len(miss), miss, len(buf) >> 10, 'KB')
    if len(miss) > 5: bad = 1; continue
    open(os.path.join(D, c + '.bin'), 'wb').write(buf); ix[c] = X
json.dump(ix, open(I, 'w'), separators=(',', ':')); sys.exit(bad)
