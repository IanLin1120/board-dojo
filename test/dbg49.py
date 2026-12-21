import sys
from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:2,lv:2,catch:1})"); a.wait(3000)
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,90000))}"); a.wait(2500); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())")
for k in sys.argv[1].split(','):
    a.ev("""(()=>{const Z=MO.Z;if(window.LMK)Z.s.remove(window.LMK);const G=MO.lmk('%s');const c=Z.cam,d=new THREE.Vector3();c.getWorldDirection(d);const p=c.position.clone().add(d.multiplyScalar(5.5));G.position.copy(p);G.position.y-=.6;G.lookAt(c.position.x,G.position.y,c.position.z);G.scale.multiplyScalar(2.2);Z.s.add(G);window.LMK=G})()"""%k)
    a.wait(800); a.shot('lmk_'+k)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
