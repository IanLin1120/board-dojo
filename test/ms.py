"""特色任務：三個都做完才換新的三個、沒做完的留著、20 圈以上才會一直換、獎金金額、存檔接續"""
from h import App
a=App(356,732); bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x); bad+=not c
a.ev("S.voice=false;S.sound=false;0")
def st(lap):
    a.ev("()=>{if(MO.el)MO.close();IDB.del('kv','mo:save')}"); a.wait(500); a.ev("l=>{MO.start({map:'tw',lap:l,dice:2,np:4,lv:2,catch:1})}",lap); a.wait(4500)
    for i in range(60):
        if a.ev("!!(MO.g&&MO.g.ms&&MO.g.ms.S)"): break
        a.wait(400)
    a.ev("()=>{MO.Z.r.render=()=>{};MO.w=()=>Promise.resolve();MO.tok++}")
G="p=>{const g=MO.g;return {n:g.ms.S.length,k:g.P.map(q=>MO.msL(q).map(m=>m.k)),mi:g.P.map(q=>q.mi),mc:g.P.map(q=>[...q.mc]),ok:g.P.map(q=>[...q.mok]),cash:g.P.map(q=>q.cash),v:MO.msL(g.P[0]).map(m=>MO.msV(m.k)),t:MO.msL(g.P[0]).map(m=>m.t)}}"
for lap in (10,20,30):
    st(lap); s=a.ev(G); ok(f'{lap} 圈：每人三個、獎金都 ≥ 15000',len(s['k'][0])==3 and min(s['v'])>=15000 and len(set(map(tuple,s['k'])))==1,s)
    c0=s['cash'][0]
    a.ev("async()=>{const p=MO.g.P[0];p.mlp=p.laps;const L=MO.msL(p);for(const j of [0,1]){p.mc[j]=L[j].t;if(L[j].k==='lap')p.mlp=p.laps-L[j].t}await MO.msChk()}"); t=a.ev(G)
    ok('  做完兩個：拿兩份獎金、第三個留著、不換新的',t['mi'][0]==0 and sum(t['ok'][0])==2 and t['cash'][0]-c0==s['v'][0]+s['v'][1],t)
    a.ev("async()=>{const p=MO.g.P[0],L=MO.msL(p);p.mc[2]=L[2].t;if(L[2].k==='lap')p.mlp=p.laps-L[2].t;await MO.msChk()}"); u=a.ev(G)
    ok('  第三個完成：獎金再加 50000',u['cash'][0]-t['cash'][0]==s['v'][2]+50000,u)
    ok('  '+('換成新的三個、別人的不動' if lap>=20 else '不到 20 圈，不再給新的'),(u['mi']==[1,0,0,0] and u['mc'][0]==[0,0,0] and not set(u['k'][0])&set(s['k'][0])) if lap>=20 else u['mi']==[0,0,0,0],u)
    if lap==30:
        a.ev("async()=>{const p=MO.g.P[1];for(let n=0;n<2;n++){const L=MO.msL(p);L.forEach((m,j)=>{p.mc[j]=m.t;if(m.k==='lap')p.mlp=p.laps-m.t});await MO.msChk()}}"); w=a.ev(G); ok('  第二位也拿到同一組新任務，再換第三組',w['mi'][:2]==[1,2] and w['n']==3 and w['k'][0]!=w['k'][1],w)
        r=a.ev("()=>{const g=JSON.parse(JSON.stringify(MO.g.ms));return g.S.length}"); ok('  任務可以存檔',r==3,r)
print([e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close(); print('問題',bad)
