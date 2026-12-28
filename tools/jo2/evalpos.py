"""量每一個局面的形勢：evalpos.py 清單.json 第幾份 共幾份。清單＝[{id,b,w,t,m,own,v}]；m 是從 t 先下的著手（T＝脫先）"""
import sys, os, json, subprocess, time
KG, NET, CFG = os.environ['KG'], os.environ['NET'], os.environ['CFG']; J = json.load(open(sys.argv[1])); a, n = int(sys.argv[2]), int(sys.argv[3]); J = J[a::n]
P = subprocess.Popen([KG, 'analysis', '-config', CFG, '-model', NET], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, bufsize=1); R = {}; t0 = time.time(); o2 = {'B': 'W', 'W': 'B'}
for k, x in enumerate(J):
    mv = []; t = x['t']
    for m in x.get('m', '').split(): mv.append([t, 'pass' if m == 'T' else m]); t = o2[t]
    q = dict(id=x['id'], initialStones=[['B', s] for s in x.get('b', '').split()] + [['W', s] for s in x.get('w', '').split()], initialPlayer=x['t'], moves=mv, rules='chinese', komi=x.get('k', 7.5), boardXSize=19, boardYSize=19, maxVisits=x.get('v', 200), includeOwnership=bool(x.get('own')))
    P.stdin.write(json.dumps(q) + '\n'); P.stdin.flush()
    while True:
        r = json.loads(P.stdout.readline())
        if r.get('id') == x['id'] and not r.get('isDuringSearch'): break
        if 'error' in r: print(x['id'], r['error'], flush=True); r = None; break
    if not r: continue
    R[x['id']] = dict(s=round(r['rootInfo']['scoreLead'], 2), w=round(r['rootInfo']['winrate'], 3), tp=t, B=[[m['move'], round(m['scoreLead'], 2), m['visits'], m['pv'][:12]] for m in r['moveInfos'][:5]])
    if x.get('own'): R[x['id']]['own'] = [round(v * 9) for v in r['ownership']]
    if k % 20 == 0: print(k, len(J), x['id'], R[x['id']]['s'], round(time.time() - t0), flush=True)
os.makedirs('out', exist_ok=True); json.dump(R, open(f'out/ev_{a}.json', 'w'))
