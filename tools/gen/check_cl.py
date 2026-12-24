"""用外部引擎重驗殘局題庫。check_cl.py chess|xq|sg [毫秒] → 印出有問題的題目，結果存 /tmp/chk_<g>.json"""
import sys,json,subprocess,re,time
g=sys.argv[1]; MS=int(sys.argv[2]) if len(sys.argv)>2 else 700; E='/home/claude/eng/'
BIN={'chess':E+'sf/src/stockfish','xq':E+'pf/src/pikafish','sg':E+'fs/src/stockfish'}[g]
src=open('/home/claude/bd18/web/parts/m_pz_data.js',encoding='utf-8').read() if g!='sg' else ''
if g=='sg':
    d=json.load(open('/tmp/pzd.json'))['sg']
else:
    L=[l for l in src.split('\n') if l.startswith('const PZD = ')][0]; d=json.loads(L[12:].rstrip().rstrip(';'))[g]
P=subprocess.Popen([BIN],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,bufsize=1)
def w(s): P.stdin.write(s+'\n')
def until(k):
    o=[]
    while True:
        l=P.stdout.readline()
        if not l: raise SystemExit('引擎停了')
        o.append(l.strip())
        if l.startswith(k): return o
w('uci'); until('uciok'); w('setoption name Threads value 1'); w('setoption name Hash value 128'); w('setoption name MultiPV value 3')
if g=='chess': w('setoption name EvalFile value '+E+'nets/nn-1c0000000000.nnue'); w('setoption name EvalFileSmall value '+E+'nets/nn-37f18f62d772.nnue')
if g=='xq': w('setoption name EvalFile value '+E+'nets/pikafish.nnue')
if g=='sg': w('setoption name UCI_Variant value shogi')
w('isready'); until('readyok')
def an(fen,mv=[],ms=MS):
    w('ucinewgame'); w('position fen '+fen+(' moves '+' '.join(mv) if mv else '')); w(f'go movetime {ms}'); R={}
    for l in until('bestmove'):
        m=re.search(r'multipv (\d+) score (cp|mate) (-?\d+).* pv (.+)$',l) or re.search(r'score (cp|mate) (-?\d+).* pv (.+)$',l)
        if not m: continue
        x=m.groups(); 
        if len(x)==3: x=('1',)+x
        s=int(x[2]); s=(100000-abs(s))*(1 if s>0 else -1) if x[1]=='mate' else s; R[int(x[0])]=(s,x[3].split())
    return [R[k] for k in sorted(R)]
out={}; t0=time.time(); bad=0
for i,p in enumerate(d):
    fen=p['init']['fen']; 
    try: R=an(fen)
    except Exception as e: print(p['id'],'錯',e); continue
    if not R: out[p['id']]='no'; print(p['id'],p['cat'],'沒有棋可走',flush=True); bad+=1; continue
    sol=(p.get('ok') or p.get('sol') or ['?']); s=sol[0]; b=R[0]; why=''
    mt=lambda v: 100000-abs(v) if abs(v)>90000 else 0
    row=[x for x in R if x[1][0]==s]; v=row[0][0] if row else None
    if v is None and s!='?': q=an(fen,[s],MS); v=-q[0][0] if q else 100000; v=v-(1 if v>90000 else 0)
    if p['type']=='mate':
        if not (v is not None and v>90000 and mt(v)<=p['mn']+0): 
            q=an(fen,[s],MS*4); v=-q[0][0]-1 if q and -q[0][0]>90000 else (-q[0][0] if q else 99999)
            if not (v>90000 and mt(v)<=p['mn']): why=f'正解 {s} 不是 {p["mn"]} 步殺（{("殺 "+str(mt(v))) if v>90000 else v}）'
        n=sum(1 for x in R if x[0]>90000 and mt(x[0])<=p['mn'] and x[1][0]!=s)
        if not why and b[0]>90000 and mt(b[0])<p['mn']: why=f'有更快的殺：{b[1][0]} {mt(b[0])} 步（題目 {p["mn"]}）'
        elif not why and n: why=f'副解 {[x[1][0] for x in R if x[0]>90000 and mt(x[0])<=p["mn"] and x[1][0]!=s]}'
    elif p['type'] in('win','play'):
        if b[0]-(v if v is not None else -9999)>90 and not (v or 0)>90000: why=f'{b[1][0]} 更好 {b[0]} 對 {v}'
        elif (v or 0)<140: why=f'優勢不夠 {v}'
        elif len(R)>1 and p['type']=='win' and [x for x in R if x[1][0]!=s and x[0]>min(400,(p.get('s') or 400)-130)]: why='副解 '+str([(x[1][0],x[0]) for x in R if x[1][0]!=s and x[0]>min(400,(p.get('s') or 400)-130)])+f' 正解 {v}'
    elif p['type']=='draw':
        if v is None or v<-90: why=f'守不住 {v}'
        elif b[0]>150: why=f'其實能贏 {b[0]}'
        elif [x for x in R if x[1][0]!=s and x[0]>-90]: why='副解 '+str([(x[1][0],x[0]) for x in R if x[1][0]!=s and x[0]>-90])
    if why: bad+=1; out[p['id']]=why; print(p['id'],p['cat'],p.get('name',''),why,flush=True)
    if i%100==99: print('…',i+1,round(time.time()-t0),'秒',flush=True)
print('共',len(d),'有問題',bad); json.dump(out,open(f'/tmp/chk_{g}.json','w'),ensure_ascii=False)
