"""閒錢稅、收購視窗、開局設定：真人操作一次，看金額對不對、畫面放不放得下"""
import sys; from h import App; from hud import MK
from PIL import Image
a=App(356,732,scale=2); a.ev(MK,['tw',.25,'']); a.wait(4500); L=[]
def shot(n): a.pg.screenshot(path=f'/tmp/q_{n}.png'); L.append(Image.open(f'/tmp/q_{n}.png').convert('RGB'))
def tap(t): a.ev("t=>{const b=[...document.querySelectorAll('.sheet button')].filter(b=>b.textContent.includes(t)).pop();b&&b.click();return !!b}",t); a.wait(700)
a.ev("MO.sp=()=>.05;const g=MO.g,p=g.P[0];p.hd=1;p.inv=0;p.cash=227480;window.S0=[p.cash,g.pot,MOD.safe(g,p),MOD.hdTax(g,p,1)];window.T0=g.T.filter(x=>x.own===0).map(x=>[x.n,x.lv]);g.turn=0;MO.hoard(p).then(()=>window.DN=1);1"); a.wait(1200); print('開始',a.ev("window.S0")); shot('tax'); tap('升級我的地'); shot('pick')
a.ev("(()=>{const b=document.querySelector('.sheet .moTl button');b.click()})()"); a.wait(1500); print('選了一塊後', a.ev("document.querySelector('.shHead,.sheet h2,.sheet b')&&[...document.querySelectorAll('.sheet')].pop().textContent.slice(0,40)")); tap('夠了'); a.wait(1500)
print('結果',a.ev("(()=>{const g=MO.g,p=g.P[0];return {完成:window.DN,現金:p.cash,彩池:g.pot,hd:p.hd,地:g.T.filter(x=>x.own===0).map(x=>[x.n,x.lv]),原:window.T0,紀錄:g.log.slice(-4).map(x=>x.t)}})()"))
a.ev("(()=>{const g=MO.g,p=g.P[0],x=g.T.find(x=>x.t==='prop'&&x.own===1&&x.lv<5);p.pos=x.i;MO.land(p)})()"); a.wait(3500); shot('take'); a.ev("sheets.slice().forEach(x=>x!==MO.me&&x.close())"); a.wait(800)
a.ev("MO.rules()"); a.wait(900); shot('rules'); a.ev("sheets.slice().forEach(x=>x!==MO.me&&x.close())"); a.wait(600); a.ev("MO.info(MO.g.P[3])"); a.wait(900); shot('info'); a.ev("sheets.slice().forEach(x=>x!==MO.me&&x.close())"); a.wait(600)
a.ev("MO.close();S.moO={np:5,lap:30,map:'eu'};MO.setup()"); a.wait(900); a.ev("(()=>{const b=[...document.querySelectorAll('.sheet')].pop();const s=b.querySelector('.shBody')||b;s.scrollTop=430})()"); a.wait(400); shot('setup')
print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
W,H=L[0].size; S=Image.new('RGB',(W*len(L),H)); [S.paste(m,(W*i,0)) for i,m in enumerate(L)]; S.save('/tmp/q.png')
