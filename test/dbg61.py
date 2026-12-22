from h import App
a=App(780,360,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false")
a.ev("MO.start({map:'eu',lap:15,dice:2,np:6,lv:2,catch:1});0"); a.wait(5500); a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close());0"); a.wait(500); a.shot('lm6')
a.ev("MO.close();0"); a.wait(500); a.close()
b=App(360,780,scale=1); b.ev("S.voice=false;showTab('Home');0"); b.wait(800); b.shot('home'); b.ev("setGame('go');showTab('Play');PL.setup();0"); b.wait(800); b.shot('setup'); b.close()
