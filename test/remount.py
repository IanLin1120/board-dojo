"""天災運鏡中重新進場，格子不能消失；角度被弄壞也要自己恢復"""
import sys
from h import App
from hud import MK
a=App(356,732); a.ev("S.voice=false;0"); a.ev(MK,[sys.argv[1] if len(sys.argv)>1 else 'tpe',.18,'']); a.wait(4500)
BAD="MO.Z.tg.filter(G=>![G.position.x,G.position.y,G.position.z,G.rotation.x,G.rotation.y,G.rotation.z,G.scale.x].every(isFinite)||!G.visible||!G.parent).length"
a.ev("MO.cs={t:performance.now()+3000,v:new THREE.Vector3(),el:.9,f:14,yaw:0,q:1.6};MO.mount(JSON.parse(JSON.stringify(MO.g)));0"); a.wait(7000); r1=a.ev(BAD)
a.ev("MO.Z.tg.forEach((G,i)=>{if(i%3==0)G.rotation.y=NaN;if(i%4==0)G.position.y=-9;if(i%5==0)G.visible=false});0"); a.ev("for(let i=0;i<12;i++)MO.heal();0"); r2=a.ev(BAD+"+MO.Z.tg.filter(G=>Math.abs(G.position.y)>.01).length")
er=[e[:200] for e in a.err if 'GL Driver' not in e]; a.close(); print('remount',r1,'heal',r2,er[:4]); assert r1==0 and r2==0
