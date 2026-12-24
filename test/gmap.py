"""每張地圖的街景：gmap.py 場景 秒 [地圖,地圖…] [寬x高] [倍率] → /tmp/s_gmap.jpg"""
import sys,time
from vt import VA,sheet; from hud import MK
k=sys.argv[1]; at=float(sys.argv[2]); ALL='tw,tpe,jp,kr,cn,eu,us,sea,af,au,vc,dg,gx,ck'; MP=(sys.argv[3] if len(sys.argv)>3 and sys.argv[3]!='all' else ALL).split(','); W,H=map(int,(sys.argv[4] if len(sys.argv)>4 else '356x732').split('x')); sc=float(sys.argv[5]) if len(sys.argv)>5 else 1.2
F=[]
for n in range(0,len(MP),5):
    a=VA(W,H,scale=sc); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else "")); a.ev(MK,[MP[n],.18,'']); a.wait(3000); a.on(); a.step(400)
    a.ev("()=>{const T=__T,d0=T.dr;T.dr=()=>{const X=GND.X;if(X&&X.v)T.r0(X.s,X.cam);else d0()};window.__sd=1;const c=console.info;console.info=(...a)=>{(window.__inf=window.__inf||[]).push(a.join(' ').slice(0,300));c(...a)};0}")
    for m in MP[n:n+5]:
        t0=time.time(); a.ev("([k,m])=>{MO.g.o.map=m;window.__dn=0;GND.play(k,{nm:'x',sub:'y',T:MO.g.P[0],sd:3}).then(r=>{window.__dn=r?1:2}).catch(e=>{window.__dn='x '+(e.stack||e)});0}",[k,m])
        for i in range(60):
            a.step(100,33)
            if a.ev("!!(GND.X&&GND.X.v&&GND.X.t>0)"): break
        if a.ev("!GND.X||!GND.X.v"): print(m,'開不起來',a.ev("[window.__dn,(window.__inf||[]).slice(-3)]"),a.err[-3:]); continue
        while a.ev("GND.X?GND.X.t:99")<at-.02: a.step(66,33)
        tr=a.ev("(()=>{const X=GND.X;let m=0,t=0;X.s.traverse(e=>{if(e.isMesh&&e.visible){m++;const g=e.geometry;t+=(g.index?g.index.count:g.attributes.position.count)/3*(e.isInstancedMesh?e.count:g.isInstancedBufferGeometry?g.instanceCount:1)}});return [m,Math.round(t/1000)]})()")
        a.ev("()=>{__T.dr()}"); f=f'/tmp/s_gm_{m}.png'; a.pg.screenshot(path=f); F.append(f); print(m,'網格',tr[0],'千面',tr[1],a.ev("(window.__inf||[]).splice(0).filter(x=>/街景|實景/.test(x)).slice(0,3)"),round(time.time()-t0),'秒')
        a.ev("()=>{const X=GND.X;if(X&&X.done)X.done();0}"); t=0
        while a.ev("window.__dn===0") and t<4000: a.step(200,50); t+=200
    e=[x[:200] for x in a.err if 'GL Driver' not in x and 'willRead' not in x][:4]; e and print(e); a.close()
sheet(F,'/tmp/s_gmap.jpg',7 if H>W else 4,300 if H>W else 520)
