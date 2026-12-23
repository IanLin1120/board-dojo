"""天災後格子有沒有復原：每種天災、每位玩家、不同位置都跑一次，檢查每一格的位置、角度、顯示、數值正常。tilechk.py [地圖] [張步毫秒]"""
from vt import *; from hud import MK; import sys
mp=sys.argv[1] if len(sys.argv)>1 else 'tpe'; fr=int(sys.argv[2]) if len(sys.argv)>2 else 50
a=VA(scale=.4); a.ev("()=>{S.voice=false;S.sound=false;S.moSp='mid'}"); a.ev(MK,[mp,.18,'']); a.wait(3500); a.on(); a.step(1500,60)
CK="""()=>{const Z=MO.Z,B=[];Z.tg.forEach((G,i)=>{G.updateMatrixWorld(true);const e=G.matrixWorld.elements,bad=e.some(v=>!isFinite(v)),L=MO.L.P[i];if(bad||!G.visible||!G.parent||Math.abs(G.position.y)>.05||Math.abs(G.rotation.z)>.02||Math.hypot(G.position.x-L[0],G.position.z-L[1])>.05)B.push([i,bad?'NaN':'',G.visible,!!G.parent,+G.position.y.toFixed(2),+G.rotation.z.toFixed(2),+G.rotation.y.toFixed(2)])});const c=Z.tg.map(G=>G.children.filter(o=>o.visible).length);return {bad:B.length,ex:B.slice(0,3),yaw:Z.yaw,fs:MO.fs,kids:Math.min(...c)+'~'+Math.max(...c),pads:Z.pads.filter(G=>Math.abs(G.position.y)>.05).length}}"""
print('開始',a.ev(CK))
for k in ('quake','wind','meteor','ufo','crash','god','jinx','wave','lava','comet'):
    a.ev("([k,i])=>{window.__d=0;const g=MO.g;g.P.forEach(p=>{p.skip=0;p.cell=null;p.at=null});const f=['wave','lava','comet'].includes(k)?(MO.doomK=k,MO.doom()):MO.disaster(k,g.P[i]);f.then(()=>window.__d=1,e=>window.__d='錯 '+e.message+e.stack)}",[k,1])
    t=0
    while not a.ev("__d") and t<40000: a.step(1000,fr); t+=1000
    print(k,t,a.ev("__d"),a.ev(CK),flush=True); a.step(2500,fr); r=a.ev(CK); print('   之後',r['bad'],r['ex'],flush=True)
print([e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close()
