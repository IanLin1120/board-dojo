"""每個遊戲的主畫面（沒有視窗時）：按鈕同高同寬對齊。main28.py [寬x高,…]"""
import sys; A=sys.argv[1:]; from h import App; from eq28 import EQ; from hud import MK
SZ=[tuple(map(int,x.split('x'))) for x in (A[0] if A else '356x732,412x892,844x390').split(',')]; tot=0
for W,H in SZ:
    a=App(W,H,scale=1); a.ev("S.voice=false;S.sound=false;S.nxSec='0';S.t3d=false;S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));0")
    for k in a.ev("Object.keys(PGS)")+['mo']:
        if k=='mo': a.ev("S.t3d=true;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else "")); a.ev(MK,['tw',.18,'']); a.wait(3000); a.ev("const g=MO.g;g.turn=0;MO.focus(0);MO.rq={p:g.P[0],aim:0,st:'idle',res(){}};MO.draw();0"); a.wait(1200)
        else: a.ev("""async([k,l])=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();if(l)S.ori={...(S.ori||{}),[k]:'l'};PT.open(k,{lv:2});await sleep(500);for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click();await sleep(120)}for(let i=0;i<30&&!PT.v;i++)await sleep(100)}""",[k,W>H]); a.wait(1800)
        r=[x for x in a.ev(EQ)]; tot+=len(r); print('BAD' if r else 'OK ',f'{W}x{H}',k,r,flush=True)
    a.close()
print('問題',tot)
