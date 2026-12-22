"""閃電、祝福光柱停格"""
from h import App
from hud import MK
a=App(356,732,scale=2); a.ev("S.voice=false;S.cast=['wu','ala','man','gin'];0"); a.ev(MK,['tw',.18,'']); a.wait(3500)
a.ev("(()=>{const g=MO.g;g.P.forEach((p,i)=>{p.cell=null;p.skip=0;p.veh=['cloud','carpet','car','pumpkin'][i]});MO.vset();MO.fp=0;MO.focus(0);window.__an=MO.anim;})()"); a.wait(2500)
a.ev("(()=>{MO.flash=()=>{};MO.anim=async(ms,f)=>{for(let i=0;i<60;i++){f(.1);await sleep(90)}};0})()"); a.wait(100)
a.ev("(()=>{MO.anim=async(ms,f)=>{for(let i=0;i<60;i++){f(.4);await sleep(90)}};MO.grace(0);setTimeout(()=>{window.__b=MO.Z.s.children.filter(o=>o.geometry&&o.geometry.type==='PlaneGeometry'&&o.geometry.parameters.height===4.6).map(o=>[o.position.toArray(),o.material.opacity,o.rotation.y,o.visible,!!o.material.map])},2000)})()"); a.wait(3000); a.shot('w1'); a.wait(8000)
print(a.ev('window.__b'));print([e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
