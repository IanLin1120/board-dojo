"""所有天災、末日從頭跑到尾：檢查會結束、鏡頭和地圖回到原位、沒有殘留物件、分數規則不變。fxall.py [地圖] [速度]"""
from vt import *; from hud import MK; import sys
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; sp=sys.argv[2] if len(sys.argv)>2 else 'mid'
a=VA(scale=.5); a.ev("s=>{S.voice=false;S.sound=false;S.moSp=s}",sp); a.ev(MK,[mp,.18,'']); a.wait(3000); a.on(); a.step(1500,60)
S0="(()=>{const Z=MO.Z;return {n:Z.s.children.length,y:Z.geo.position.toArray().map(v=>+v.toFixed(3)),ev:Z.ev,cs:!!MO.cs,tw:Z.tw.length,em:(Z.em3||[]).filter(e=>e.end<1e8).length,loop:(Z.em3||[]).filter(e=>e.end>1e8).length,t0:+Z.tg[3].position.y.toFixed(3),view:MO.view}})()"
print('開始',a.ev(S0))
for k in ('quake','wind','meteor','ufo','crash','quake0','meteor0','wind0','wave','lava','comet'):
    nob=k.endswith('0'); q=k.rstrip('0')
    if nob: a.ev("()=>{window.__o=MO.g.T.map(x=>[x.own,x.lv]);MO.g.T.forEach(x=>{if(x.own===3)x.own=0})}")
    a.ev("([k,i])=>{window.__d=0;const g=MO.g;g.P.forEach(p=>{p.skip=0;p.cell=null;p.at=null});const f=['wave','lava','comet'].includes(k)?(MO.doomK=k,MO.doom()):MO.disaster(k,g.P[i]);f.then(()=>window.__d=1,e=>window.__d='錯 '+e.message+e.stack)}",[q,3 if nob else 0 if q!='crash' else 1])
    t=0
    while not a.ev("__d") and t<30000: a.step(1000,50); t+=1000
    a.step(3500,60); print(k,'耗時',t,a.ev("__d"),a.ev(S0),flush=True)
    if nob: a.ev("()=>{MO.g.T.forEach((x,i)=>{x.own=__o[i][0]})}")
print(a.ev("JSON.stringify(MO.g.sc)"),a.ev("MO.g.T.filter(x=>x.scar).map(x=>[x.n,x.scar])")); print([e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close()
