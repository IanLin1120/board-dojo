"""特色任務：每三圈新增、沒做完的留著、累積 3/6/9 個給大獎、大家的第 n 批都一樣。ms.py"""
from h import App
from hud import MK
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✓' if v else '✗',n,x,flush=True)
G="()=>{const g=MO.g;return {n:g.ms.S.length,k:g.P.map(q=>MO.msL(q).map(m=>m.k)),ok:g.P.map(q=>MO.msL(q).map(m=>m.ok)),mn:g.P.map(q=>q.mn),cash:g.P.map(q=>q.cash),mi:g.P.map(q=>q.mi)}}"
DO="async([i,n])=>{const p=MO.g.P[i];let k=0;for(const m of MO.msL(p)){if(k>=n)break;if(m.ok)continue;m.c=m.t;if(m.k==='lap')m.lp=p.laps-m.t;k++}await MO.msChk()}"
for mp,lap in (('tw',15),('jp',25),('vc',10)):
    a=App(356,732,scale=1); a.ev(MK,[mp,.18,'']); a.wait(3500); a.ev("l=>{MO.sp=()=>.02;const g=MO.g;g.o.lap=l;g.P.forEach(p=>{p.laps=0;p.ml=null});g.ms=null;MO.msNew()}",lap); s=a.ev(G)
    ok(mp+' 開局每人三個、都一樣',all(len(k)==3 for k in s['k']) and all(k==s['k'][0] for k in s['k']),s['k'][0])
    c0=s['cash'][0]; a.ev(DO,[0,2]); t=a.ev(G); ok('  做完兩個，沒有大獎',t['mn'][0]==2 and 30000<=t['cash'][0]-c0<50000,t['cash'][0]-c0)
    a.ev("async()=>{MO.g.P.forEach(p=>p.laps=3);await MO.msChk()}"); u=a.ev(G); ok('  第三圈新增三個，沒做完的那個留著',3<=len(u['k'][0])<=4 and len(u['k'][1])>=3 and u['mi']==[1]*4,(u['k'][0],u['k'][1]))
    c1=u['cash'][0]; a.ev(DO,[0,1]); w=a.ev(G); ok('  累積第三個拿到大獎',w['mn'][0]==3 and w['cash'][0]-c1>=65000,w['cash'][0]-c1)
    a.ev(DO,[0,3]); x=a.ev(G); ok('  累積第六個再拿一次',x['mn'][0]>=5,(x['mn'][0],x['cash'][0]-w['cash'][0]))
    for L in range(6,lap,3): a.ev("async l=>{MO.g.P.forEach(p=>p.laps=l);await MO.msChk()}",L)
    y=a.ev(G); ok('  不會超過六個、沒有重複',all(len(k)<=6 for k in y['k']) and all(len({z for z,o in zip(k,q) if not o})==sum(1 for o in q if not o) for k,q in zip(y['k'],y['ok'])),y['k'][1])
    a.ev("()=>{MO.draw();MO.msSheet()}"); a.wait(700); a.pg.screenshot(path=f'/tmp/s_ms_{mp}.png'); ok('  沒有錯誤',not [e for e in a.err if 'GL Driver' not in e],[e[:200] for e in a.err if 'GL Driver' not in e][:2]); a.close()
print(sum(R),'/',len(R))
