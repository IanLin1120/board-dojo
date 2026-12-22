from h import App
a=App(600,600,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moZm=.5")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:2},MO.ids(),Math.random);g.o.dice=2;g.turn=0;g.started=1;g.first=0;g.P.forEach(p=>{p.pos=18;p.skip=0});return g})())"); a.wait(5000); a.ev("MO.tok++")
print(a.ev("(()=>{const ms=['car','boat','plane','train','mrt'];const r=[];ms.forEach((m,i)=>{const V=MO.veh(m,'man');V.scale.setScalar(1.9);const d=MO.Z.D[0].G.position;V.position.set(d.x-1+i*.5,d.y+.3,d.z+.6);MO.Z.s.add(V);let n=0;V.traverse(o=>{if(o.isMesh)n++});r.push(n)});MO.Z.D.forEach(d=>d.G.visible=false);return r})()"))
a.wait(800); a.pg.screenshot(path='/tmp/v2.png'); a.close()
