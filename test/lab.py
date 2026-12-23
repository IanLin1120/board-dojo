"""外星人研究中心：抓走→送進玻璃罩→休息一回合→回到原本那一格。用法 lab.py [地圖] [形狀]"""
import sys
from h import App; from hud import MK; from vt import VA
from PIL import Image
a=App(420,760,scale=1.3); a.ev("S.voice=false;0"); a.ev(MK,[sys.argv[1] if len(sys.argv)>1 else 'tpe',.3,'']); a.wait(5500)
print(a.ev("[MO.L.sh,MO.L.A.map(v=>+v.toFixed(1)),!!MO.Z.lab]"))
a.ev("""()=>{MO.sp=()=>.5;const g=MO.g;window.__r=[];(async()=>{const p=g.P[1],q=g.P[2];const p0=p.pos;p.cell=null;delete p.cell;p.skip=0;__r.push(['前',p0,MO.spot(1,p0).map(v=>+v.toFixed(2))]);await MO.disaster('ufo',p);__r.push(['抓走',p.pos,p.cell,p.skip,p.at,[MO.Z.D[1].G.position.x,MO.Z.D[1].G.position.z].map(v=>+v.toFixed(2)),MO.spot(1,p.pos).map(v=>+v.toFixed(2)),MO.Z.D[1].G.visible]);window.__a=1;await new Promise(r=>window.__go=r);await MO.labIn(Object.assign(q,{skip:1,at:'ufo'}));window.__a=2;await new Promise(r=>window.__go=r);p.skip=0;await MO.labOut(p);__r.push(['釋放',p.pos,p.cell||null,[MO.Z.D[1].G.position.x,MO.Z.D[1].G.position.z].map(v=>+v.toFixed(2)),MO.spot(1,p.pos).map(v=>+v.toFixed(2)),MO.Z.D[1].G.visible]);window.__a=3})().catch(e=>__r.push(String(e.stack)));return 0}""")
n=0
def till(k):
    global n
    for _ in range(90):
        a.wait(500)
        if a.ev("window.__a||0")>=k: break
till(1); a.wait(2500); a.shot('l0'); a.ev("MO.cs={t:performance.now()+9e5,v:new THREE.Vector3(MO.L.A[0],1.3,MO.L.A[1]),el:.42,f:5.2,yaw:MO.L.Ar+.35,q:1.2};0"); a.wait(3500); a.shot('l1'); a.ev("MO.cs=null;__go();0"); till(2); a.ev("MO.cs={t:performance.now()+9e5,v:new THREE.Vector3(MO.L.A[0],1.3,MO.L.A[1]),el:.62,f:5.6,yaw:MO.L.Ar-.5,q:1.2};0"); a.wait(3500); a.shot('l2'); a.ev("MO.cs=null;__go();0"); till(3); a.wait(1500); a.shot('l3')
for r in a.ev("__r"): print(r)
print([e[:240] for e in a.err if 'GL Driver' not in e][:6]); a.close()
W=375; c=Image.new('RGB',(W*4,int(W*760/420)))
for i in range(4): c.paste(Image.open(f'/tmp/s_l{i}.png').convert('RGB').resize((W,c.height)),(i*W,0))
c.save('/tmp/s_c.jpg',quality=88)
