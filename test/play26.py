"""遊戲裡實際畫面：座駕、舞台燈、監獄醫院"""
import sys
from h import App
from hud import MK
w,h=(356,732) if 'p' in sys.argv[1] else (732,356)
a=App(w,h,scale=2.2); a.ev("S.voice=false;S.cast=['wu','ala','man','gin'];0"); a.ev(MK,['tw',float(sys.argv[2]) if len(sys.argv)>2 else .18,'']); a.wait(2500)
VK=['cloud','carpet','car','bike','rick','pumpkin']
a.ev("(()=>{const g=MO.g;['cloud','carpet','car','bike'].forEach((v,i)=>{if(g.P[i])g.P[i].veh=v});g.P.forEach((p,i)=>{p.pos=i?i*2:1});MO.vset();MO.relay();MO.fp=0;g.turn=0;})()"); a.wait(3500); a.shot('g1'+sys.argv[1])
a.ev("(()=>{const g=MO.g;['rick','pumpkin'].forEach((v,i)=>{g.P[i].veh=v});g.P.forEach(p=>p.pos=3);MO.vset();MO.relay();MO.fp=1;g.turn=1;})()"); a.wait(3500); a.shot('g2'+sys.argv[1])
a.ev("(()=>{const g=MO.g,L=MO.L;g.P.forEach(p=>{p.cell='jail';p.skip=1;p.pos=L.jx});MO.relay();g.P.forEach((p,i)=>{const [x,z]=MO.spot(i,p.pos),d=MO.Z.D[i];d.G.position.x=x;d.G.position.z=z});MO.fp=0;})()"); a.wait(4500); a.shot('g3'+sys.argv[1])
a.ev("(()=>{const g=MO.g,L=MO.L;g.P.forEach(p=>{p.cell='hosp';p.pos=L.hx});g.P.forEach((p,i)=>{const [x,z]=MO.spot(i,p.pos),d=MO.Z.D[i];d.G.position.x=x;d.G.position.z=z});MO.fp=0;})()"); a.wait(4500); a.shot('g4'+sys.argv[1])
print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
