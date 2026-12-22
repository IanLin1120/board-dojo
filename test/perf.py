import sys
from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;0")
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,600000))};MO.start({map:'%s',lap:15,dice:2,np:%s,lv:2,catch:1});0"%(sys.argv[1],sys.argv[2])); a.wait(6000)
print(a.ev("()=>{const Z=MO.Z,r=Z.r;const o={};r.shadowMap.needsUpdate=true;r.render(Z.s,Z.cam);o.withShadow=[r.info.render.calls,r.info.render.triangles];r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=false;r.render(Z.s,Z.cam);o.noShadow=[r.info.render.calls,r.info.render.triangles];const C={};let n=0;Z.s.traverse(e=>{if(e.isMesh||e.isPoints||e.isLine){n++;let p=e;while(p.parent&&p.parent!==Z.s)p=p.parent;const k=Z.D.some(d=>d&&d.G===p)?'doll':(Z.V||[]).includes(p)?'veh':p===Z.geo?'geo':(Z.tg||[]).includes(p)?'tile':(Z.pads||[]).includes(p)?'pad':Object.values(Z.B).includes(p)?'bld':p===Z.jail||p===Z.hosp?'jh':'etc';C[k]=(C[k]||0)+1}});o.n=n;o.C=C;o.geos=r.info.memory;return o}"))
print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
