from h import App
a=App(412,892,scale=2); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:4,lv:2,catch:1});0"); a.wait(5500)
a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());MO.turn=()=>{};0"); a.wait(800); a.shot('tile1')
a.ev("MO.zm=1.8;MO.size&&MO.size();0"); a.wait(1200); a.shot('tile2')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
