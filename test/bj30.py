"""21 點打到一半的畫面、大老二多張、排七中盤。bj30.py 寬x高"""
import sys; from h import App
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x')); a=App(W,H,scale=2); a.ev("S.voice=false;S.sound=false;S.nxSec='0';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));if(innerWidth>innerHeight)S.oriAll=1;0")
op="""async k=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();PT.open(k,{lv:2});await sleep(900);for(let i=0;i<4;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了|開始玩)/.test(x.textContent.trim()));b&&b.click();await sleep(150)}for(let i=0;i<50&&!PT.v;i++)await sleep(100);await sleep(1200);return 0}"""
a.ev(op,'bj')
for i in range(6):
    t=a.ev("[...document.querySelectorAll('.pty .ptK button')].map(b=>b.textContent.trim()+(b.disabled?'x':''))"); print(t)
    if any('停牌' in x for x in t): break
    a.ev("()=>{const b=[...document.querySelectorAll('.pty button')].find(b=>/下注|發牌|確定|押/.test(b.textContent)&&!b.disabled);b&&b.click();return 0}"); a.wait(1500)
a.wait(2500); a.pg.screenshot(path=f'/tmp/v28/bj_{W}.png'); print(a.ev("[PT.v.phase,!!document.querySelector('.bjL')&&document.querySelector('.bjL').getBoundingClientRect().toJSON()]"))
a.ev(op,'s7'); a.ev("()=>{const v=JSON.parse(JSON.stringify(PT.v));v.row=[[2,9],[5,12],[0,7],[6,6]];PT.k==='s7'&&(PT.auto=0);const o=PT.v;PT.v=v;PT.draw();return 0}"); a.wait(1500); a.pg.screenshot(path=f'/tmp/v28/s7_{W}.png')
a.ev(op,'b2'); a.ev("()=>{const v=JSON.parse(JSON.stringify(PT.v));v.last=[8,12,17,22,25];v.by=1;PT.v=v;PT.draw();return 0}"); a.wait(1500); a.pg.screenshot(path=f'/tmp/v28/b2_{W}.png')
print([e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
