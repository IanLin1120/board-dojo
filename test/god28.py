"""天神惡魔連續出場四次，每次的身高都要一樣；中途按跳過、切簡單版再切回來也一樣。god28.py [寬x高]"""
import sys,time
from vt import VA,sheet; from hud import MK
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '356x732').split('x'))
a=VA(W,H,scale=1); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else "")); a.ev(MK,['us',.18,'']); a.wait(3500); a.on(); a.step(600)
a.ev("()=>{S.gnd=true;const T=__T,d0=T.dr;T.dr=()=>{const X=GND.X;if(X&&X.v)T.r0(X.s,X.cam);else d0()};MO.choose=async(p,L)=>0;if(MO.dec)MO.dec=async()=>null;MO.decAll=async()=>[];const q=GND.deity;GND.deity=async(...z)=>{const r=await q(...z);window.__D=r;return r}}")
ONLY=sys.argv[2:]; G=a.ev("[MO.GODS.map(x=>x[0]),MO.DEVS.map(x=>x[0])]"); F=[]; bad=0
for good,L in ((1,G[0]),(0,G[1])):
    for k in L:
        if ONLY and k not in ONLY: continue
        hs=[]
        for n in range(4):
            a.ev("([k,g])=>{const p=MO.gdPick;MO.gdPick=x=>[...MO.GODS,...MO.DEVS].find(z=>z[0]===k);window.__D=null;window.__dn=0;(async()=>{try{const D=await MO.descend(!!g);await D.go()}catch(e){console.error(e.stack||e)}finally{MO.gdPick=p;window.__dn=1}})();0}",[k,good])
            t=0; h=None
            while not a.ev("__dn") and t<30000:
                a.step(400,50); t+=400
                if h is None and a.ev("!!(window.__D&&GND.X&&GND.X.v&&GND.X.t>5)"):
                    h=a.ev("(()=>{const G=__D.G;G.updateMatrixWorld(true);const b=new THREE.Box3().setFromObject(__D.d.G);return +(b.max.y-b.min.y).toFixed(1)})()")
                    if n in(0,1): a.ev("__T.dr()"); f=f'/tmp/v28/g_{k}{n}.png'; a.pg.screenshot(path=f); F.append(f)
                    if n==2: a.ev("(document.querySelector('.gnSk')||{click(){}}).click()")
            hs.append(h)
            if n==2: # 中間插一次地圖上的簡單版
                a.ev("(k)=>{S.gnd=false;const p=MO.gdPick;MO.gdPick=x=>[...MO.GODS,...MO.DEVS].find(z=>z[0]===k);window.__dn=0;(async()=>{try{const D=await MO.descend(MO.GODS.some(z=>z[0]===k));await D.go()}catch(e){console.error(e.stack||e)}finally{MO.gdPick=p;window.__dn=1;S.gnd=true}})();0}",k); t=0
                while not a.ev("__dn") and t<20000: a.step(400,50); t+=400
        ok=None not in hs and max(hs)-min(hs)<1.2 and min(hs)>10; bad+=not ok; print('OK ' if ok else 'BAD',k,hs,flush=True)
print([e[:200] for e in a.err if 'GL Driver' not in e and 'willRead' not in e and 'proxy' not in e][:5]); a.close(); print('問題',bad)
sheet(F,'/tmp/v28/god28.jpg',6 if H>W else 3,300 if H>W else 560)
