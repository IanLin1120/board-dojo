"""請 KataGo 探索一個起點：explore.py 代號[,代號…] 。輸出 out/<代號>.json。
主線：每一步都選「這一塊裡」最好的一手，直到兩邊都脫先比較好；另外把差不多好的分支也走出來"""
import sys, os, json, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from roots2 import R
KG, NET, CFG, V = os.environ['KG'], os.environ['NET'], os.environ['CFG'], int(os.environ.get('V', '240')); OUT = os.environ.get('OUT', 'out/'); os.makedirs(OUT, exist_ok=True)
X = 'ABCDEFGHJKLMNOPQRST'; P = subprocess.Popen([KG, 'analysis', '-config', CFG, '-model', NET], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, bufsize=1); n = [0]
def q(S, mv, tp, v, allow=None, own=False):
    n[0] += 1; o = dict(id=str(n[0]), initialStones=[['B', s] for s in S[0].split()] + [['W', s] for s in S[1].split()], initialPlayer=tp[0], moves=mv, rules='chinese', komi=7.5, boardXSize=19, boardYSize=19, maxVisits=v, includeOwnership=own, analysisPVLen=14)
    if allow: o['allowMoves'] = [dict(player=tp[1], moves=allow, untilDepth=1)]
    P.stdin.write(json.dumps(o) + '\n'); P.stdin.flush()
    while True:
        r = json.loads(P.stdout.readline())
        if r.get('id') == o['id'] and not r.get('isDuringSearch'): return r
        if 'error' in r: raise Exception(r['error'])
def run(i):
    D = R[i]; S, T, reg = D['S'], D['T'], D['R']; IN = [X[x - 1] + str(y) for x in range(reg[0], reg[2] + 1) for y in range(reg[1], reg[3] + 1)]; INs = set(IN); t0 = time.time(); other = {'B': 'W', 'W': 'B'}
    def turn(k): return T if k % 2 == 0 else other[T]
    def node(seq):
        mv = [[turn(k), 'pass' if m == 'T' else m] for k, m in enumerate(seq)]; tp = turn(len(seq)); sg = 1 if tp == 'B' else -1; r = q(S, mv, (T, tp), V); I = r['moveInfos']; f = lambda x: [x['move'], round(x['scoreLead'], 2), x['visits'], x['pv'][:12], round(x['prior'], 3)]
        occ = set(S[0].split() + S[1].split() + [m for m in seq]); L = [x for x in I if x['move'] in INs]; G = [x for x in I if x['move'] not in INs]; tot = r['rootInfo']['visits']
        if sum(x['visits'] for x in L) < V * .3 or not G:
            free = [m for m in IN if m not in occ]
            try: r2 = q(S, mv, (T, tp), max(80, V // 2), free) if sum(x['visits'] for x in L) < V * .3 else None
            except Exception: r2 = None
            if r2: L = r2['moveInfos']
            if not G and D.get('ten', 1):
                ot = [X[x] + str(y + 1) for x in range(19) for y in range(19) if X[x] + str(y + 1) not in INs and X[x] + str(y + 1) not in occ]
                try: G = q(S, mv, (T, tp), max(60, V // 4), ot)['moveInfos']
                except Exception: G = []
        L = sorted(L, key=lambda x: x['order'])[:6]; G = sorted(G, key=lambda x: x['order'])[:2]; ls = L[0]['scoreLead'] * sg if L else -99; gs = G[0]['scoreLead'] * sg if G else -99
        return dict(tp=tp, s=round(r['rootInfo']['scoreLead'], 2), w=round(r['rootInfo']['winrate'], 3), L=[f(x) for x in L], G=[f(x) for x in G], gap=round(gs - ls, 2)), sg
    LINES = []; seen = {}
    def walk(seq, depth):
        N = []; done = 0
        while len(seq) < depth:
            k = ' '.join(seq); nd, sg = seen[k] if k in seen else node(seq); seen[k] = (nd, sg); N.append(dict(at=len(seq), **nd)); print(i, len(seq), nd['tp'], nd['s'], [x[:3] for x in nd['L'][:3]], '外', [x[:2] for x in nd['G'][:1]], nd['gap'], round(time.time() - t0), flush=True)
            if not nd['L']: break
            if nd['gap'] > (.6 if len(seq) > len(pre) + 1 else 2.5):   # 脫先比較好：這一塊告一段落
                done += 1
                if done >= 1: break
            seq = seq + [nd['L'][0][0]]
        return seq, N
    p0 = [] ; pre = D['P'];
    H = []                                      # 起點前每一手的評分
    for k in range(len(pre) + 1): nd, sg = node(pre[:k]); seen[' '.join(pre[:k])] = (nd, sg); H.append(dict(at=k, **nd))
    main, N = walk(list(pre), len(pre) + int(os.environ.get('DP', '34'))); LINES.append(dict(seq=main, N=N)); cand = []
    for z in N[:9]:
        sg = 1 if z['tp'] == 'B' else -1
        for x in z['L'][1:4]:
            loss = (z['L'][0][1] - x[1]) * sg
            if loss < 1.6 and x[2] >= 4: cand.append((loss + z['at'] * .02, main[:z['at']] + [x[0]]))
    cand.sort(key=lambda c: c[0])
    for _, s in cand[:int(os.environ.get('NB', '4'))]:
        if time.time() - t0 > float(os.environ.get('TL', '5400')): break
        e, N2 = walk(s, len(pre) + 30); LINES.append(dict(seq=e, N=N2, br=len(s)))
    json.dump(dict(id=i, D=D, H=H, LINES=LINES), open(f'{OUT}{i}.json', 'w'), ensure_ascii=False); print(i, '完成', round(time.time() - t0), flush=True)
for i in sys.argv[1].split(','):
    try: run(i)
    except Exception as e: print(i, '失敗', repr(e), flush=True)
