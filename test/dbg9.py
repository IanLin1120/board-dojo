from h import App
a=App(412,892,scale=1); a.ev("window.addEventListener('unhandledrejection',e=>console.error('UR',e.reason&&e.reason.stack));IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.sp=()=>.12;MO.start({map:'tw',lap:2,dice:2,np:4,lv:3,catch:1});setTimeout(()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},3000)")
for i in range(4):
    a.wait(4000); print(a.ev("[MO.g.turn,MO.g.P.map(p=>[p.pos,p.laps]),MO.g.log.length,!!MO.rq,document.querySelector('.moBn')&&document.querySelector('.moBn').textContent,document.querySelector('.sheet')&&document.querySelector('.sheet').textContent.slice(0,80)]"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.shot('d9'); a.close()
