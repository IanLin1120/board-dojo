from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:4},MO.ids(),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=2;g.turn=0;g.started=1;g.first=0;g.P.forEach(p=>{p.pos=13;p.skip=99});return g})())"); a.wait(6000)
print(a.ev("(async()=>{try{await MO.ride(0,13,14,'train');return ['ok',MO.Z.D[0].G.position.toArray(),MO.L.P[14],MO.L.Y[13],MO.L.Y[14]]}catch(e){return 'ERR '+e.message+e.stack.slice(0,300)}})()"))
print(a.ev("(async()=>{try{await MO.dice([3,4]);return 'ok'}catch(e){return 'ERR '+e.message+e.stack.slice(0,300)}})()"))
print(a.err[:5]); a.close()
