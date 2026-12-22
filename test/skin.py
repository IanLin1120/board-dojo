"""夜晚膚色：每位角色臉部正中的顏色，白天、黃昏、晚上比較；畫成一張圖。skin.py"""
import sys; from h import App
from hud import MK
a=App(356,732,scale=2); a.ev("S.voice=false;S.cast=['shi','man','jie','niu'];0"); a.ev(MK,['jp',.18,'']); a.wait(3500)
a.ev("""(()=>{const g=MO.g;['car','cloud','bike','rick'].forEach((v,i)=>g.P[i].veh=v);g.P.forEach((p,i)=>{p.cell=null;p.skip=0;p.pos=[2,3,4,5][i]});MO.vset();g.turn=1;MO.fp=1;MO.relay();MO.ry=Math.PI*.86;MO.tl=-.22;MO.zoom(.72,1);
window.__sk=()=>{const Z=MO.Z,c=Z.cv;Z.r.render(Z.s,Z.cam);const t=document.createElement('canvas');t.width=c.width;t.height=c.height;const x=t.getContext('2d',{willReadFrequently:true});x.drawImage(c,0,0);return Z.D.map((d,i)=>{const v=d.H.localToWorld(new THREE.Vector3(.1,-.12,1.0)).project(Z.cam),X=Math.round((v.x+1)/2*t.width),Y=Math.round((1-v.y)/2*t.height);if(X<4||Y<4||X>t.width-4||Y>t.height-4)return null;const q=x.getImageData(X-3,Y-3,7,7).data;let s=[0,0,0];for(let k=0;k<q.length;k+=4)for(let j=0;j<3;j++)s[j]+=q[k+j]/49;return s.map(Math.round)})}})()""")
for nm,dn in (('白天',.18),('黃昏',.5),('晚上',.75),('日出',.98)):
    a.ev("d=>{MO.DN=d}",dn); a.wait(2600); print(nm,a.ev("__sk()"),a.ev("T3.fill.value.toArray().map(v=>+v.toFixed(2))")); a.shot('k'+str(int(dn*100)))
print([e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close()
from PIL import Image
c=Image.new('RGB',(1840,946))
for i,n in enumerate((18,50,75,98)): c.paste(Image.open(f'/tmp/s_k{n}.png').resize((460,946)),(i*460,0))
c.save('/tmp/s_c.png')
