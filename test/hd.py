from h import App
a=App(356,732,scale=2); a.ev("S.voice=false;S.nxSec='0';S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));0")
for w in (356,320):
    a.pg.set_viewport_size({'width':w,'height':732})
    for k in ('te','ht','mj','n9'):
        a.ev("k=>{PT.el&&PT.close();S.ori={[k]:'p'};PT.open(k,{lv:2})}",k); a.wait(1500); print(w,k,a.ev("""()=>{for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click()}const H=document.querySelector('#pt8 .ptH'),g=H.querySelector('.grow');for(const x of []){const b=document.createElement('button');b.className='ic';b.innerHTML=MO.IC[x];H.insertBefore(b,g)}document.querySelector('#ptS').textContent='手牌 12 張・中間 1 張・分數 1,200';PT.hFit(PT.el);const r=e=>e.getBoundingClientRect();return {標題寬:Math.round(r(g).width),溢出:[...g.children].filter(e=>e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+2).length,框內:g.scrollHeight<=g.clientHeight+1,兩行:document.querySelector('#ptS').className,字級:getComputedStyle(document.querySelector('#ptS')).fontSize,出界:[...H.children].filter(e=>!e.hidden&&r(e).right>innerWidth).length}}"""))
a.pg.screenshot(path='/tmp/hd.png',clip={'x':0,'y':0,'width':320,'height':80}); print(a.err[:2]); a.close()
