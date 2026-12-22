from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.start({map:'tw',lap:20,dice:2,np:3,lv:2,catch:1})"); a.wait(3500)
a.ev("MO.turn=async()=>{await new Promise(r=>setTimeout(r,90000))};MO.g.P.forEach(p=>p.laps=6)"); a.wait(2000)
a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())")
# aid: P1 owes 50000 to P2
a.ev("const g=MO.g;g.P[0].cash=90000;g.P[1].cash=1000;g.P[1].loans=1;setTimeout(async()=>{window.R1=await MO.pay(g.P[1],50000,g.P[2],'test');window.D1=1},50)"); a.wait(2500)
print('sheet', a.ev("[...document.querySelectorAll('.sheet button')].map(b=>b.textContent.trim()).slice(-4)"))
a.shot('aid')
a.ev("const b=[...document.querySelectorAll('.sheet button')].find(x=>/送/.test(x.textContent));b&&b.click()"); a.wait(2500)
print('after aid', a.ev("[MO.g.P.map(p=>[p.cash,p.out,!!p.aid]),window.R1]"))
# revive: P2 bust
a.ev("const g=MO.g;g.P[2].cash=100;g.P[2].loans=1;g.T.filter(x=>x.own===2).forEach(x=>x.own=-1);setTimeout(async()=>{await MO.pay(g.P[2],90000,g.P[1],'test2');window.D2=1},50)"); a.wait(6000)
print('after bust', a.ev("[MO.g.P.map(p=>[p.cash,p.out,p.rv]),window.D2,MO.g.rvd]"))
# insurance + missile
a.ev("const g=MO.g,p=g.P[1];const xs=g.T.filter(x=>x.t==='prop').slice(0,3);xs.forEach(x=>{x.own=1;x.lv=2;MO.build(x)});p.ins={to:p.laps+6};g.P[0].items=['missile','mega','calam'];setTimeout(async()=>{MO.rnd0=MO.rnd;MO.rnd=()=>0.01;await MO.apply(g.P[0],'missile',xs[0]);await MO.apply(g.P[0],'missile',xs[0]);MO.rnd=MO.rnd0;window.D3=1},50)"); a.wait(9000)
a.ev("sheets.filter(x=>x!==MO.me).slice().forEach(x=>x.close())")
print('missile', a.ev("[window.D3,MO.g.T.filter(x=>x.own===1).map(x=>x.lv),MO.g.P[1].cash,MO.g.log.slice(-5).map(x=>x.t)]"))
a.ev("const g=MO.g;const x=g.T.find(x=>x.own===1&&x.lv>0);x.lv=5;g.P[0].cash=90000;setTimeout(async()=>{MO.rnd0=MO.rnd;MO.rnd=()=>0.01;await MO.apply(g.P[0],'mega',x);MO.rnd=MO.rnd0;window.D4=x.own},50)"); a.wait(6000)
print('mega', a.ev("[window.D4,MO.g.P[0].cash]"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
