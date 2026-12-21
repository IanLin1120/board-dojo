from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:2,lv:2,catch:1})"); a.wait(3000)
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,60000))}"); a.wait(2500); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())")
a.ev("setTimeout(()=>{const p=MO.g.P[0];MO.focus(0);window.V=null;const v3=MO.veh3;MO.veh3=k=>{const V=v3(k);window.V=V;return V};window.T0=performance.now();MO.rideFx(p,p.pos,(p.pos+6)%MO.g.T.length,'rail').then(()=>window.T1=performance.now())},50)")
a.wait(1500); a.shot('rr')
print(a.ev("[window.T1-window.T0, MO.sp()]")); print(a.ev("(()=>{const c=window.V.userData.cars[0];c.updateMatrixWorld(true);const d=MO.Z.D[0].G.position;return [c.position.toArray().map(x=>+x.toFixed(2)),[d.x,d.y,d.z].map(x=>+x.toFixed(2)),c.visible,window.V.parent===MO.Z.s, c.children[0].material.color.getHexString()]})()"))
a.close()
