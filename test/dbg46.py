from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:4,lv:2,catch:1})"); a.wait(4000)
print(a.ev("""(()=>{const Z=MO.Z;const bb=o=>{o.updateMatrixWorld(true);let mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];o.traverse(e=>{if(!e.isMesh||!e.visible)return;const g=e.geometry;if(!g.boundingBox)g.computeBoundingBox();const b=g.boundingBox;for(const x of [b.min.x,b.max.x])for(const y of [b.min.y,b.max.y])for(const z of [b.min.z,b.max.z]){const v=new THREE.Vector3(x,y,z).applyMatrix4(e.matrixWorld);[v.x,v.y,v.z].forEach((c,k)=>{mn[k]=Math.min(mn[k],c);mx[k]=Math.max(mx[k],c)})}});return mx.map((c,k)=>+(c-mn[k]).toFixed(2)).concat([+mn[1].toFixed(2)])};return Z.D.map((d,i)=>[MO.g.P[i].veh,bb(d.G),+d.G.position.y.toFixed(2),'V',bb(Z.V[i])])})()"""))
a.close()
