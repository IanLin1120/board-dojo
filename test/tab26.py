from h import App
a=App(356,732,scale=2); a.ev("S.voice=false;S.nxSec='0';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));0")
for i,k in enumerate(['mj','te']):
    a.ev("""async k=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();PT.open(k,{lv:2});await sleep(1200);for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click();await sleep(150)}for(let i=0;i<40&&!PT.v;i++)await sleep(100);await sleep(4500)}""",k); a.shot(f't{i}')
a.ev("PT.close();0"); a.ev("INV.room&&INV.room('1ABCDE','mj');0"); a.wait(6000); a.shot('t2'); print([e[:160] for e in a.err if 'GL Driver' not in e][:4]); a.close()
