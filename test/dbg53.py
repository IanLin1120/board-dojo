import sys
from h import App
a=App(892,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:2,lv:2,catch:1})"); a.wait(3000)
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,900000))};0"); a.wait(2500); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());document.querySelectorAll('.moPs,.moH,.moB,.moT,.moZ').forEach(e=>e.style.display='none')")
ks=sys.argv[1].split(',')
for b in range(0,len(ks),16):
    grp=ks[b:b+16]
    a.ev("""(()=>{const Z=MO.Z;(window.LL||[]).forEach(g=>Z.s.remove(g));window.LL=[];const ks=%s;const c=Z.cam,d=new THREE.Vector3();c.getWorldDirection(d);const f=new THREE.Vector3(d.x,0,d.z).normalize(),r=new THREE.Vector3(-f.z,0,f.x);const O=c.position.clone().add(d.clone().multiplyScalar(9));ks.forEach((k,i)=>{let G;try{G=MO.lmk(k)}catch(e){console.error(k+' '+e.message);return}if(!G)return;const col=i%%4,row=i/4|0;G.position.copy(O).add(r.clone().multiplyScalar((col-1.5)*1.9)).add(f.clone().multiplyScalar((row-1.5)*-1.5));G.position.y=O.y-1.8+ (1.5-row)*1.2;G.lookAt(c.position.x,G.position.y,c.position.z);G.scale.multiplyScalar(1.25);Z.s.add(G);window.LL.push(G)})})()"""%str(grp))
    a.wait(1200); a.shot('lmg%d'%(b//16))
print([e for e in a.err if 'GL Driver' not in e][:6]); a.close()
