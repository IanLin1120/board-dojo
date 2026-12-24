"""把補錄的句子打包成 voices/f1/<角色>.bin 和位置表。用法：pack_fix.py <fix 資料夾>；已經下載過語音包的手機只要多抓這一小包"""
import os, sys, json
H = os.path.dirname(os.path.abspath(__file__)); I = sys.argv[1]; D = os.path.join(H, '..', '..', 'voices', sys.argv[2] if len(sys.argv) > 2 else 'f1'); os.makedirs(D, exist_ok=True); ix = {}; n = 0
for c in sorted(os.listdir(I)):
    X, buf = {}, b''
    for f in sorted(os.listdir(os.path.join(I, c))):
        if f.endswith('.ogg'): b = open(os.path.join(I, c, f), 'rb').read(); X[f[:-4]] = [len(buf), len(b)]; buf += b; n += 1
    open(os.path.join(D, c + '.bin'), 'wb').write(buf); ix[c] = X; print(c, len(X), len(buf) >> 10, 'KB')
json.dump(ix, open(os.path.join(D, 'index.json'), 'w'), separators=(',', ':')); print('共', n, '段')
