from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:4,lv:2,catch:1})"); a.wait(4500)
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,60000))};0"); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());const s0=MO.sky;MO.sky=dt=>{MO.Z.dn=.75;s0(0)};0"); a.wait(3000); a.shot('night'); print(a.ev("[MO.Z.dGlow, MO.Z.D.map(d=>d.gm&&d.gm.length), MO.Z.D[0].gm&&MO.Z.D[0].gm.slice(0,3).map(m=>[m.type,m.emissiveIntensity,m.emissive.getHexString()])]")); a.ev("MO.focus(0)"); a.wait(1500); a.shot('night2')
a.close()
