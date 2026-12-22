"""擲骰提示一行放不放得下（最長地名、各種狀態）＋玩家頁、選地點畫面。hint.py"""
from h import App; from hud import MK
from PIL import Image
HJ="""()=>{const g=MO.g,P=g.P[0],N=g.T.length,H=()=>document.querySelector('.moHint'),out=[];g.turn=0;MO.focus(0);MO.rq={p:P,aim:2,st:'idle',res(){}};MO.draw();let w=0,sm=99,names=[];for(const x of g.T){if(x.t!=='prop')continue;for(const st of [[-1,0,1e6],[0,3,1e6],[1,5,1e6],[2,4,1e6],[2,4,0]]){const s=[x.own,x.lv,P.cash,P.pos];x.own=st[0];x.lv=st[1];P.cash=st[2]||MOD.rent(g,x,P)+500;P.pos=(x.i-12+N)%N;MO.rq.aim=12;P.combo=3;MO.bar();const h=H(),f=parseFloat(getComputedStyle(h).fontSize);if(h.scrollWidth>h.clientWidth+1)w++;if(f<sm){sm=f;names=[h.textContent]}[x.own,x.lv,P.cash,P.pos]=s}}P.combo=0;const r=H().getBoundingClientRect();return JSON.stringify({放不下:w,最小字級:sm,最長:names,高:Math.round(r.height),一行:r.height<32})}"""
for w,h in ((356,732),(732,356),(320,640)):
    a=App(w,h,scale=2); 
    for mp in (('eu','af','us') if w==356 else ('af',)):
        a.ev("()=>{window.MO&&MO.el&&MO.close()}"); a.ev(MK,[mp,.2,'']); a.wait(3500); print(w,mp,a.ev(HJ))
    a.ev("(()=>{const g=MO.g,P=g.P[0],x=g.T.find(x=>x.t==='prop');x.own=1;x.lv=4;P.cash=90000;P.pos=(x.i-7+g.T.length)%g.T.length;MO.rq.aim=7;MO.draw()})()"); a.wait(900); a.shot(f'hi_{w}')
    if w==320: a.close(); continue
    a.ev("(()=>{const g=MO.g,L=g.T.filter(x=>x.t==='prop');L.forEach((x,i)=>{x.own=i%3?1+i%3:0;x.lv=[0,5,1,4,2,3][i%6]});L.filter(x=>x.own===0).forEach((x,i)=>{x.lv=[5,4,1,0,3,2][i%6];if(i===1)x.angel=2});g.P[0].cash=214550;g.P[0].loan=18000;g.P[0].laps=20;g.P[0].hd=1;g.P[0].items=['shoe','free'];MO.draw();MO.info(g.P[0])})()"); a.wait(1300); a.shot(f'if_{w}')
    a.ev("document.querySelector('.shWrap.on .shBody,.shWrap.on [class*=Body]')?.scrollTo(0,9999);sheets.at(-1).body.scrollTop=9999;0"); a.wait(400); a.shot(f'if2_{w}'); print('頁面溢出',a.ev("[...document.querySelectorAll('.moIf *,.moDd *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.className+e.textContent.slice(0,12)).slice(0,6)"))
    a.ev("sheets.at(-1).close();MO.pickTile('✈️ 要飛到哪裡？',MO.g.T.map(x=>x.i).filter(i=>i%2||MO.g.T[i].t!=='prop'),'不搭了');0"); a.wait(1200); a.shot(f'pk_{w}'); print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
