from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moSp='mid';MO.loop=async()=>{}")
a.ev("MO.mount((()=>{const g=MOD.make({map:'tw',lap:20,np:4,veh:'car',dice:2},MO.ids(),Math.random);g.turn=0;g.started=1;g.first=0;return g})())"); a.wait(6000)
for i,k in enumerate(['buddha','jesus','angel','fallen','reaper','beel','yama']):
    good = 'true' if i<3 else 'false'
    a.ev(f"(()=>{{const R=Math.random;let n=0;Math.random=()=>{{n++;return n===1?{[0,1/3+.01,2/3+.01,0,.26,.51,.76][i]}:R()}};setTimeout(()=>{{MO.descend({good}).then(D=>{{Math.random=R;window.__D=D}})}},0)}})()"); a.wait(3600); a.shot('d'+str(i)); a.ev("window.__D&&window.__D.go()"); a.wait(2500)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
