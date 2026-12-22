"""過曝量測：白天、晚上各一次，算畫面裡接近死白的比例，並逐一關掉光源看是誰造成的。expo.py [細拆]"""
import sys
from h import App
from hud import MK
a=App(356,732,scale=1); a.ev("S.voice=false;S.cast=['ala','wu','stu','mi'];0"); a.ev(MK,['tw',.18,'']); a.wait(3500)
a.ev("""(()=>{const g=MO.g;['cloud','pumpkin','rick','cloud'].forEach((v,i)=>g.P[i].veh=v);g.P.forEach((p,i)=>{p.cell=null;p.skip=0;p.pos=[1,2,3,3][i]});MO.vset();g.turn=0;MO.fp=0;MO.relay();
window.__px=()=>{const Z=MO.Z,c=Z.cv;Z.r.render(Z.s,Z.cam);const t=document.createElement('canvas');t.width=c.width;t.height=c.height;const x=t.getContext('2d',{willReadFrequently:true});x.drawImage(c,0,0);const d=x.getImageData(0,0,t.width,t.height).data,o={w250:0,w240:0,hot:0,n:0,mx:0};for(let i=0;i<d.length;i+=4){if(d[i+3]<250)continue;o.n++;const m=Math.min(d[i],d[i+1],d[i+2]),M=Math.max(d[i],d[i+1],d[i+2]);if(m>=250)o.w250++;if(m>=238)o.w240++;if(M>=254)o.hot++}
 /* 頭巾正面那一塊的顏色 */ const v=Z.D[0].G.position.clone();v.y+=.62;v.project(Z.cam);const X=Math.round((v.x+1)/2*t.width),Y=Math.round((1-v.y)/2*t.height),q=x.getImageData(X-3,Y-3,7,7).data;let s=[0,0,0];for(let i=0;i<q.length;i+=4)for(let j=0;j<3;j++)s[j]+=q[i+j]/49;return {死白:+(o.w250/o.n*100).toFixed(2),近白:+(o.w240/o.n*100).toFixed(2),爆色:+(o.hot/o.n*100).toFixed(2),頭巾:s.map(Math.round)}}})()""")
for nm,dn in (('白天',.18),('晚上',.75)):
    a.ev("d=>{MO.DN=d}",dn); a.wait(3000); print(nm,a.ev("__px()")); a.shot('e'+('d' if dn<.5 else 'n'))
    if len(sys.argv)>1:
        for k,on,off in (('主光','MO.Z.L.intensity=0',''),('半球光','MO.Z.hemi.intensity=0',''),('反射','MO.Z.s.environmentIntensity=0',''),('自發光','T3.nu.value=0',''),('邊光','T3.rim.value=0',''),('舞台燈','MO.Z.spl.visible=false','MO.Z.spl.visible=true'),('其他平行光','MO.Z.s.children.filter(o=>o.isDirectionalLight&&o!==MO.Z.L).forEach(o=>{o.__i=o.intensity;o.intensity=0})','MO.Z.s.children.filter(o=>o.__i).forEach(o=>o.intensity=o.__i)')):
            print('  關',k,a.ev("([x,y])=>{const Z=MO.Z,b=[Z.L.intensity,Z.hemi.intensity,Z.s.environmentIntensity,T3.nu.value,T3.rim.value];eval(x);const r=__px();[Z.L.intensity,Z.hemi.intensity,Z.s.environmentIntensity,T3.nu.value,T3.rim.value]=b;eval(y);return JSON.stringify([r,b.map(v=>+v.toFixed(2))])}",[on,off]))
print([e[:160] for e in a.err if 'GL Driver' not in e][:3]); a.close()
