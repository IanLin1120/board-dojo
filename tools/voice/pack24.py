"""v3.24：把伺服器錄好的聲音打包成 voices/g24/<角色>.bin ＋ index.json（代號：v_ 台詞報牌、t_ 大富翁對話、x_ 預設訊息），之後在本機整理進正式的語音包
用法：pack24.py <下載資料夾>；裡面 out/ 台詞報牌、talk/ 對話、qc/ 預設訊息"""
import os, sys, glob, json, re
D = sys.argv[1]; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'voices', 'g24'); os.makedirs(R, exist_ok=True); A = {}
for sub, pre in (('out', 'v_'), ('talk', 't_'), ('qc', 'x_')):
    for f in sorted(glob.glob(os.path.join(D, '**', sub, '*.ogg'), recursive=True)):
        c, k = os.path.basename(f)[:-4].split('_', 1); A.setdefault(c, {})[pre + (c + '_' + k if sub == 'qc' else k)] = open(f, 'rb').read()
ix = {}
for c, X in A.items():
    b = b''; ix[c] = {}
    for k, v in X.items(): ix[c][k] = [len(b), len(v)]; b += v
    open(os.path.join(R, c + '.bin'), 'wb').write(b)
json.dump(ix, open(os.path.join(R, 'index.json'), 'w'), separators=(',', ':')); print({c: len(v) for c, v in ix.items()})
