"""快速跑完一局再回放，看回放會不會卡住、結果一不一樣。replay2.py [地圖] [圈數] [格數] [形狀]"""
from vt import *; import sys,time
mp=sys.argv[1] if len(sys.argv)>1 else 'jp'; lap=int(sys.argv[2]) if len(sys.argv)>2 else 6; bz=int(sys.argv[3]) if len(sys.argv)>3 else 38; sh=sys.argv[4] if len(sys.argv)>4 else 'star'
a=VA(scale=.3); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';S.moSp='fast';0")
a.ev("([m,l,b,h])=>{MO.start({map:m,lap:l,dice:2,np:4,lv:3,catch:1,bz:b,sh:h})}",[mp,lap,bz,sh]); a.wait(5000); a.on(); a.ev("{const b=Date.now()-__T.t;Date.now=()=>Math.round(b+__T.t)};0")
t0=time.time(); AF="()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}"
while time.time()-t0<130:
    a.step(3000,60); a.ev(AF)
    if a.ev("!MO.g||!!MO.g.over"): break
A=a.ev("MO.g.P.map(p=>[Math.round(p.cash),p.laps,p.out?1:0])"); print('結束',a.ev("[!!MO.g.over,MO.g.dec.length,MO.g.T.filter(x=>x.own>=0).length]"),A,round(time.time()-t0),'秒',flush=True)
a.ev("()=>{window.__old=MO.g;MO.afk=0;const r=MO.lastRec;MO.close&&MO.close();MO.replay(r)}"); t0=time.time(); last=None
while time.time()-t0<130:
    a.ev("()=>{const Z=MO.Z;if(Z&&Z.r&&!Z.__s){Z.__s=1;Z.r.render=()=>{}}}"); a.step(3000,60); s=a.ev("MO.g&&MO.g!==__old?[MO.g.tk,MO.g.dec.length,MO.rp&&MO.rp.i,!!MO.g.over,sheets.length,(sheets.slice(-1)[0]||{}).el&&sheets.slice(-1)[0].el.innerText.slice(0,40).replace(/\\n/g,' ')]:null")
    if s!=last and (not s or s[1]%5==0): print(round(__import__('time').time()-t0),s,flush=True)
    last=s
    if s and s[3]: break
B=a.ev("MO.g&&MO.g.P.map(p=>[Math.round(p.cash),p.laps,p.out?1:0])"); print('回放一致' if A==B and s and s[3] else '回放不一致',B); print([e[:300] for e in a.err if 'GL Driver' not in e][:6]); a.close()
