from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moSp='mid';MO.loop=async()=>{}")
a.ev("MO.mount((()=>{const g=MOD.make({map:'jp',lap:20,np:4,veh:'car',dice:2},MO.ids(),Math.random);g.turn=0;g.started=1;g.first=0;return g})())"); a.wait(6000); a.ev("MO.tok++")
a.ev("setTimeout(()=>MO.disaster('god',MO.g.P[1]),0)"); a.wait(1400); a.shot('g1'); a.wait(1500); a.shot('g2'); a.wait(12000)
a.ev("setTimeout(()=>MO.disaster('jinx',MO.g.P[1]),0)"); a.wait(1500); a.shot('g3'); a.wait(9000)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
