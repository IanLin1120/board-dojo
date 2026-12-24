"""實景舞台：一格一格推進，拍每個階段。gnd.py 場景 秒,秒,… [寬x高] [地圖] [倍率]"""
import sys,time
from vt import VA,sheet; from hud import MK
K=sys.argv[1]; AT=[float(x) for x in sys.argv[2].split(',')]; W,H=map(int,(sys.argv[3] if len(sys.argv)>3 else '356x732').split('x')); mp=sys.argv[4] if len(sys.argv)>4 else 'tw'; sc=float(sys.argv[5]) if len(sys.argv)>5 else 1.4
a=VA(W,H,scale=sc); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else "")); a.ev(MK,[mp,.18,'']); a.wait(3500); a.on(); a.step(600)
a.ev("()=>{const T=__T,d0=T.dr;T.dr=()=>{const X=GND.X;if(X&&X.v)T.r0(X.s,X.cam);else d0()};window.__sd=1;const c=console.info;console.info=(...a)=>{(window.__inf=window.__inf||[]).push(a.join(' ').slice(0,500));c(...a)};0}")
JS={'god':"GND.play('god',{nm:'天神',k:'%s',good:1})",'dev':"GND.play('dev',{nm:'惡魔',k:'%s'})"}
k,_,v=K.partition(':'); js=JS[k]%v if k in JS else f"GND.play('{k}',{{nm:'{ {'quake':'地震','wind':'颱風','meteor':'隕石','wave':'大海嘯','lava':'火山爆發','comet':'彗星撞地球','twist':'超級龍捲風','cold':'超級寒流','alien':'外星人入侵地球','war':'世界大戰'}.get(k,k)}',sub:'台中',T:MO.g.P[0],sd:3}})"
t0=time.time(); a.ev("()=>{window.__dn=0;"+js+".then(r=>{window.__dn=r?1:2}).catch(e=>{window.__dn='x '+(e.stack||e)});0}")
for i in range(60):
    a.step(100,33)
    if a.ev("!!(GND.X&&GND.X.v&&GND.X.t>0)"): break
print('開場',i*100,'ms',round(time.time()-t0,1),'秒',a.ev("[window.__dn,(window.__inf||[]).slice(-3)]")); F=[]
if a.ev("!GND.X||!GND.X.v"): print(a.err[-4:]); a.close(); sys.exit()
print(a.ev("(()=>{const X=GND.X;let m=0,t=0;X.s.traverse(e=>{if(e.isMesh&&e.visible){m++;const g=e.geometry;t+=(g.index?g.index.count:g.attributes.position.count)/3*(e.isInstancedMesh?e.count:g.isInstancedBufferGeometry?g.instanceCount:1)}});return '網格 '+m+' 三角形 '+Math.round(t)})()"))
for i,at in enumerate(AT):
    while a.ev("GND.X?GND.X.t:99")<at-.02: a.step(66,33)
    if a.ev("!GND.X"): break
    a.ev("()=>{__T.dr()}"); f=f'/tmp/s_g{i}.png'; a.pg.screenshot(path=f); F.append(f)
t=0
while a.ev("window.__dn===0") and t<20000: a.step(200,50); t+=200
print('結束',a.ev("[window.__dn,MO.Z.hold,IM.on,GND.on,MO.Z.D.map(d=>+d.G.scale.x.toFixed(2)),(window.__inf||[]).filter(x=>/實景/.test(x)).slice(-4)]")); a.step(1200); F.append(a.pic('gz')); print([e[:260] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:5]); a.close(); sheet(F,'/tmp/s_gnd.jpg',5 if H>W else 3,380 if H>W else 640)
