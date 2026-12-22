from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'tw',lap:15,dice:2,np:4,lv:2,catch:1})"); a.wait(4500)
a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())")
a.ev("document.querySelector('.moMoreB').click()"); a.wait(500); a.shot('menu')
a.ev("document.querySelector('.moMenu [data-m=cam]').click()"); a.wait(700); a.shot('cam')
a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())"); a.wait(300)
a.ev("document.querySelector('.moZ [data-m=view]').click()"); a.wait(2500); a.shot('ovm')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
