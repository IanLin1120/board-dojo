"""比對新舊發音表，列出讀音有改、要重錄的句子。用法：redo23.py <舊的發音表> → /tmp/redo.json"""
import sys, re, json, twcheck as T, lines
def rd(f):
    L = {}
    for l in open(f, encoding='utf-8'):
        w, p = l.rstrip('\n').split(' ', 1); L[w] = [x.strip().replace('0 ', '').replace(' ', '') for x in re.findall(r'(?:\S+0 )?\S+[1-5](?= |$)', p)]
    return L
A, B = rd(sys.argv[1]), T.lex(); O = []
for s, c, k, t in T.corpus():
    d = []
    for part in re.findall(r'[一-鿿]+', t):
        a, b = T.ours(part, A), T.ours(part, B); d += [f'{ch}{x[0]}→{y[0]}' for ch, x, y in zip(part, a, b) if x[0] != y[0] and ch not in '一不']
    if d: O.append((s, c, k, t, d))
json.dump(O, open('/tmp/redo.json', 'w'), ensure_ascii=False)
import collections; print(len(O), '句'); n = 0
for s, c, k, t, d in O: print(s, c, k, t, ' '.join(d))
