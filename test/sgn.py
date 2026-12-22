from h import App
from hud import MK
a=App(356,732,scale=1); a.ev("S.voice=false;0"); a.ev(MK,['tw',.18,'']); a.wait(3000)
P="(()=>{const Z=MO.Z,t=Z.tgt,q=v=>{const p=v.clone().project(Z.cam);return [(p.x+1)*178,(1-p.y)*366]};Z.cam.updateMatrixWorld();const o=q(new THREE.Vector3(t.x,.95,t.z));return [[1,0],[0,1]].map(([x,z])=>{const p=q(new THREE.Vector3(t.x+x*.6,.95,t.z+z*.6));return +(Math.atan2(p[1]-o[1],p[0]-o[0])).toFixed(2)})})()"
print(a.ev(P)); a.ev("MO.turnBy(.5);0"); a.wait(1500); print('turnBy(+.5) 之後',a.ev(P)); a.close()
