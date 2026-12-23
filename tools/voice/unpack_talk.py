"""把 voices/t1 已經錄好的聲音拆回 ogg，合成時就只補新的句子。用法：unpack_talk.py <輸出資料夾> [要重錄的代號,...]"""
import os, sys, json
O = sys.argv[1]; redo = set((sys.argv[2] if len(sys.argv) > 2 else '').split(',')); D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'voices', 't1'); os.makedirs(O, exist_ok=True); n = 0
for c, X in json.load(open(os.path.join(D, 'index.json'))).items():
    b = open(os.path.join(D, c + '.bin'), 'rb').read()
    for k, (o, l) in X.items():
        f = f'{k}.ogg' if c == 'god' else f'{c}_{k}.ogg'
        if f[:-4] in redo: continue
        open(os.path.join(O, f), 'wb').write(b[o:o + l]); n += 1
print('沿用', n, '段')
