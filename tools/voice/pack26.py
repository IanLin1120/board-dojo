"""把伺服器錄好的 g26 打包成 voices/g26/<角色>.bin ＋ index.json ＋ score.json（新舊分數），之後用 merge26.py 做成正式的 v9。用法：pack26.py <下載資料夾>"""
import os, sys, glob, json
D = sys.argv[1]; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'voices', os.environ.get('PK', 'g26')); os.makedirs(R, exist_ok=True); A = {}; S = {}
for f in sorted(glob.glob(os.path.join(D, '**', '*.ogg'), recursive=True)): c, k = os.path.basename(f)[:-4].split('_', 1); A.setdefault(c, {})[k] = open(f, 'rb').read()
for f in glob.glob(os.path.join(D, '**', '*.json'), recursive=True): S.setdefault(os.path.basename(f).split('_')[0], {}).update(json.load(open(f)))
ix = {}
for c, X in A.items():
    b = b''; ix[c] = {}
    for k, v in X.items(): ix[c][k] = [len(b), len(v)]; b += v
    open(os.path.join(R, c + '.bin'), 'wb').write(b)
json.dump(ix, open(os.path.join(R, 'index.json'), 'w'), separators=(',', ':')); json.dump(S, open(os.path.join(R, 'score.json'), 'w'), ensure_ascii=False); print({c: len(v) for c, v in ix.items()})
