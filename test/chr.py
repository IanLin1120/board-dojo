"""角色特寫：chr.py 角色,角色"""
import sys
from h import App
a=App(412,892,scale=2); a.ev("S.voice=false;0")
ids=sys.argv[1].split(',')
a.ev("""async(ids)=>{const c=document.createElement('canvas');c.style.cssText='position:fixed;inset:0;z-index:9999;width:412px;height:892px;background:linear-gradient(#cfe6f5,#f5e3c8)';document.body.append(c);const r=new THREE.WebGLRenderer({canvas:c,alpha:true,antialias:true});r.setPixelRatio(2);r.setSize(412,892,false);r.shadowMap.enabled=true;const s=new THREE.Scene(),cam=new THREE.PerspectiveCamera(26,412/892,.1,60);T3.light(s,false);T3.envOn&&T3.envOn(s,r,.5);cam.position.set(0,2.3,17);cam.lookAt(0,1.2,0);for(let i=0;i<ids.length;i++){const d=await T3.doll(ids[i]);d.s0=.62;d.y0=0;d.G.position.set((i%3-1)*1.2,(1-(i/3|0))*2.1,0);d.G.scale.setScalar(.5);d.G.rotation.y=i%2?-.5:.35;d.H.rotation.x=-.3;s.add(d.G)}r.render(s,cam)}""",ids)
a.wait(500); a.shot('chr'); print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
