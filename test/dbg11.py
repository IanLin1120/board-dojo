from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.moO=null"); a.ev("MO.setup()"); a.wait(1500); a.shot('setup')
a.ev("document.querySelector('.sheet [data-go]')&&0"); 
a.ev("document.querySelectorAll('.sheet .seg')[0].querySelectorAll('button')[4].click()"); a.wait(300)
a.ev("[...document.querySelectorAll('.sheet .seg')].find(s=>s.dataset.k==='np').querySelectorAll('button')[4].click()"); a.wait(300)
a.ev("document.querySelector('.sheet [data-go]').click()"); a.wait(7000); a.shot('six')
print(a.ev("MO.g.P.map(p=>p.veh)"), [e for e in a.err if 'GL Driver' not in e][:3]); a.close()
