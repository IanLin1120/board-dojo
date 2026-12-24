"""整局浸泡測試（虛擬時鐘、不畫圖、正常速度）：每一秒檢查格子、石台、角色、鏡頭的數值，抓「跑到一半格子不見」這種問題。soak.py [地圖] [虛擬分鐘] [圈數]"""
from vt import *; import sys,time
mp=sys.argv[1] if len(sys.argv)>1 else 'tpe'; mins=float(sys.argv[2]) if len(sys.argv)>2 else 12; lap=int(sys.argv[3]) if len(sys.argv)>3 else 10; bz=int(sys.argv[4]) if len(sys.argv)>4 else 28; sh=sys.argv[5] if len(sys.argv)>5 else ''; RP=len(sys.argv)>6
a=VA(scale=.3); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';S.moSp='mid';0")
a.ev("([m,l,b,h])=>{MO.start({map:m,lap:l,dice:2,np:4,lv:3,catch:1,bz:b,...(h?{sh:h}:{})})}",[mp,lap,bz,sh]); a.wait(5000); a.on()
a.ev("""()=>{window.__E=[];const L=(k,f)=>{const o=MO[f];MO[f]=async function(...a){__E.push([Math.round(__T.t/1000),f+(typeof a[0]==='string'?':'+a[0]:'')]);try{return await o.apply(this,a)}finally{__E.push([Math.round(__T.t/1000),'/'+f])}}};['disaster','doom','lock','jump','ride','wrath','saveDay','grace','evPlay'].forEach(f=>MO[f]&&L(0,f));
window.__CK=()=>{const Z=MO.Z;if(!Z)return 'noZ';if(window.IM&&0||typeof IM!=='undefined'&&IM.on)return 0;const B=[];Z.tg.forEach((G,i)=>{const L=MO.L.P[i],r=G.rotation;if(![G.position.x,G.position.y,G.position.z,r.x,r.y,r.z,G.scale.x].every(isFinite))B.push([i,'NaN',G.position.toArray(),r.y]);else if(!G.visible||!G.parent||Math.abs(G.position.y)>.9||Math.hypot(G.position.x-L[0],G.position.z-L[1])>.05)B.push([i,G.visible,!!G.parent,G.position.toArray()])});if(!isFinite(Z.yaw)||!Z.cam.position.toArray().every(isFinite))B.push(['cam',Z.yaw]);Z.D.forEach((d,i)=>{if(d&&!d.G.position.toArray().every(isFinite))B.push(['D',i])});return B.length?[B.length,B[0],Z.yaw,MO.fs,!!MO.cs]:0}}""")
a.ev("()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}"); t0=time.time(); bad=0
for s in range(int(mins*60/2)):
    a.step(2000,50); a.ev("()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}")
    c=a.ev("__CK()")
    if c and c!=0: print('壞了',s*2,c,a.ev("__E.slice(-12)"),a.ev("MO.g&&MO.g.log.slice(-6).map(x=>x.t)")); bad+=1
    if bad>2 or a.ev("!MO.g||!!MO.g.over"): break
print(mp,'虛擬秒',s*2,'實際',round(time.time()-t0),a.ev("MO.g?[MO.g.round,MO.g.P.map(p=>p.laps),!!MO.g.over]:0"),a.ev("__E.filter(e=>/disaster|doom/.test(e[1])&&e[1][0]!=='/').map(e=>e[1]+'@'+e[0]).join(' ')"))
print('格數',a.ev("[MO.g.T.length,MO.L.sh]"),'小遊戲',a.ev("__E.filter(e=>e[1]==='evPlay').length"),'任務批次',a.ev("MO.g.ms&&[MO.g.ms.S.map(L=>L.map(m=>MO.msNm(m.k)+m.t).join('、')),MO.g.P.map(p=>[p.mi,(p.mok||[]).join('')].join(':')),MO.g.P.map(p=>Math.round(MOD.worth(MO.g,p))),MO.g.P.map(p=>p.out?1:0)]"),'完成',a.ev("MO.g.log.filter(x=>/完成任務/.test(x.t)).length"),'前兩圈收購',a.ev("MO.g.log.filter(x=>/收購/.test(x.t)).length"),'小遊戲收入',a.ev("MO.g.log.filter(x=>/ 分，/.test(x.t)).length"))
if RP and a.ev("!!(MO.g&&MO.g.over)"):
    A=a.ev("MO.g.P.map(p=>[Math.round(p.cash),p.laps,p.out?1:0])"); a.ev("()=>{const r=MO.lastRec;MO.close&&MO.close();MO.replay(r)}"); 
    a.ev('()=>{window.__old=0}'); t1=time.time()
    for s in range(int(mins*60/2)):
        a.ev("()=>{const Z=MO.Z;if(Z&&Z.r&&!Z.__s){Z.__s=1;Z.r.render=()=>{}}}"); a.step(2000,50)
        if a.ev("!!(MO.g&&MO.rp&&MO.g.over&&MO.g.dec.length>=(MO.rpRec||{dec:[]}).dec.length)"): break
    B=a.ev("MO.g&&MO.g.P.map(p=>[Math.round(p.cash),p.laps,p.out?1:0])"); print('回放一致' if A==B else '回放不一致',A,B)
print([e[:300] for e in a.err if 'GL Driver' not in e][:6]); a.close()
