"""環遊地王高光：自動玩一局 → 有沒有記到、跳到那一刻回放結果一不一樣、短片。hm20.py [地圖] [圈數]"""
from vt import *; import sys,time,base64
mp=sys.argv[1] if len(sys.argv)>1 else 'jp'; lap=int(sys.argv[2]) if len(sys.argv)>2 else 5
a=VA(scale=.6); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';S.moSp='fast';S.lbOk=3;0")
a.ev("([m,l])=>{MO.start({map:m,lap:l,dice:2,np:4,lv:3,catch:1,bz:38,sh:'star'})}",[mp,lap]); a.wait(6000); a.on(); a.ev("{const b=Date.now()-__T.t;Date.now=()=>Math.round(b+__T.t)};HM.pic=x=>{window.__pc=(window.__pc||0)+1;if(window.__pc%3)return;__T.r0(MO.Z.s,MO.Z.cam);const c=MO.Z.r.domElement,w=432,h=540,z=Math.max(w/c.width,h/c.height),o=document.createElement('canvas');o.width=w;o.height=h;o.getContext('2d').drawImage(c,(w-c.width*z)/2,(h-c.height*z)/2,c.width*z,c.height*z);x.im=o.toDataURL('image/jpeg',.74)};0")
t0=time.time(); AF="()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}"
while time.time()-t0<200:
    a.step(3000,60); a.ev(AF)
    if a.ev("!MO.g||!!MO.g.over"): break
a.step(3000,60); print('結束',a.ev("[!!MO.g.over,MO.g.dec.length]"),round(time.time()-t0),'秒',flush=True)
r=a.ev("async()=>{const id=MO.g.t0+'';window.__f=JSON.stringify(MO.g.P.map(p=>[Math.round(p.cash),p.laps]));REC.MO=await IDB.get('kv','mo:recs');const x=REC.all().find(y=>y.src==='m'),d=await IDB.get('kv','mo:hl:'+x.id),H=await HL.of(x);window.__x=x;window.__H=H;return [d&&d.length,Object.keys(H.S).length,H.L.map(h=>[H.nm[h.p],h.lp,h.t,h.s,+h.v.toFixed(1),h.at,h.im?h.im.length:0])]}")
print('大小',r[0],'局面',r[1]); [print('  ',*x) for x in r[2]]
a.ev("()=>{MO.afk=0;MO.close&&MO.close();const L=__H.L.filter(h=>h.lp>=2&&!h.fin),h=L[Math.floor(L.length/2)]||__H.L[0];window.__h=h;HL.go(__x,h,__H)}"); t0=time.time()
while time.time()-t0<200:
    a.ev("()=>{const Z=MO.Z;if(Z&&Z.r&&!Z.__s){Z.__s=1;Z.r.render=()=>{}}}"); a.step(3000,60); s=a.ev("MO.g?[MO.g.dec.length,MO.rp&&MO.rp.i,!!MO.g.over,JSON.stringify(MO.g.P.map(p=>[Math.round(p.cash),p.laps]))]:null")
    if s and s[2]: break
print('從中間回放到底，結果一致' if s and s[2] and s[3]==a.ev("__f") else '不一致',s,a.ev("__f"),a.ev("[__h.t,__h.at]"))
print([e[:300] for e in a.err if 'GL Driver' not in e][:6]); 
r=a.ev("async()=>{try{MO.close()}catch(e){}__T.on=0;const q=__T.r,t=__T.s;__T.r=[];__T.s=[];sheets.slice().forEach(s=>s.close());const p=__H.w[0],b=await FILM.game(__x,__H,p);return b?[b.type,b.size,await OUT.b64(b)]:null}")
if r: open('/tmp/film_mo.mp4','wb').write(base64.b64decode(r[2])); print('短片',round(r[1]/1e6,1),'MB')
print([e[:300] for e in a.err if 'GL Driver' not in e][:6]); a.close()
