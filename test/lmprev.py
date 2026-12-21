import sys
from h import App
a=App(1000,800,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:2,lv:2,catch:1})"); a.wait(3000)
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,900000))};0"); a.wait(1500)
ks=sys.argv[1].split(',')
JS="""(()=>{const ks=%s;let cv=document.getElementById('lmpv');if(!cv){cv=document.createElement('canvas');cv.id='lmpv';cv.width=1000;cv.height=800;cv.style.cssText='position:fixed;left:0;top:0;z-index:99999;background:#9fd0ef';document.body.appendChild(cv);window.LR=new THREE.WebGLRenderer({canvas:cv,antialias:true});}const r=window.LR;r.setClearColor('#a8d4ee');const s=new THREE.Scene();s.add(new THREE.HemisphereLight('#ffffff','#8a7a6a',1.6));const dl=new THREE.DirectionalLight('#ffffff',1.6);dl.position.set(3,6,5);s.add(dl);const cam=new THREE.PerspectiveCamera(30,1000/800,.1,100);cam.position.set(0,7.5,9.5);cam.lookAt(0,.3,0);const out=[];ks.forEach((k,i)=>{let G;try{G=MO.lmk(k)}catch(e){out.push(k+':'+e.message);return}if(!G){out.push(k+':null');return}const c=i%%3,rw=i/3|0;G.position.set((c-1)*2.7,0,(rw-1)*2.5);G.scale.setScalar(1.4);s.add(G);const b=new THREE.Mesh(new THREE.CylinderGeometry(1.0,1.0,.05,24),new THREE.MeshStandardMaterial({color:'#7ab85a'}));b.position.set(G.position.x,-.03,G.position.z);s.add(b);});r.render(s,cam);return out})()"""
for b in range(0,len(ks),9):
    print(a.ev(JS%str(ks[b:b+9]))); a.wait(300); a.shot('lmg%d'%(b//9))
a.close()
