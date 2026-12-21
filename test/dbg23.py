from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moSp='mid';MO.loop=async()=>{}")
a.ev("MO.mount((()=>{const g=MOD.make({map:'jp',lap:20,np:4,veh:'car',dice:2},MO.ids(),Math.random);g.turn=0;g.started=1;g.first=0;return g})())"); a.wait(6000)
print(a.ev("(async()=>{try{const t=performance.now();await MO.disaster('god',MO.g.P[1]);return 'ok '+(performance.now()-t)}catch(e){return e.stack}})()"))
a.close()
