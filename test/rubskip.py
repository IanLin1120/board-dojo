"""搓牌：正常播完、點一下跳過、播到一半離開、關掉 3D 用平面版，都不會卡住"""
from h import App
a=App(412,892,scale=1); bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x); bad+=not c
a.ev("S.voice=false;S.sound=false;S.nxSec='0';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));0")
O="async k=>{const T=TB[k];PT.open(k,{o:T.opts?PT.optDef(k):undefined,resume:null});for(let i=0;i<99&&!(PT.v&&T3.R&&T3.R.f30);i++)await sleep(100);await sleep(3000);return 0}"
a.ev(O,'mj'); a.ev("()=>{window.__d=0;const t=performance.now();RUB.go(6,0).then(()=>window.__d=performance.now()-t)}"); a.wait(1500); ok('有 3D 搓牌畫面',a.ev("!!document.querySelector('.rub.r3')&&T3.R.c.parentElement.classList.contains('r3')")); a.pg.mouse.click(200,500)
for i in range(40):
    a.wait(400)
    if a.ev("__d"): break
ok('點一下就跳到結果，結束後畫面還給牌桌',a.ev("__d>0&&T3.R.c.parentElement===T3.R.h&&!T3.R.film"),a.ev("__d"))
a.wait(500); ok('搓牌畫面收掉',a.ev("!document.querySelector('.rub')"))
a.ev("()=>{window.__d=0;RUB.go(30,1).then(()=>window.__d=1)}"); a.wait(1200); a.ev("PT.close()"); 
for i in range(30):
    a.wait(300)
    if a.ev("__d"): break
ok('播到一半離開不會卡住',a.ev("__d===1&&!RUB.on&&!T3.R.film"))
a.ev(O,'xm'); a.wait(800); ok('離開後再開別的遊戲，牌桌正常',a.ev("T3.R.c.parentElement===T3.R.h&&T3.R.items.length>10"))
a.ev("()=>{S.t3d=false;PT.draw();window.__d=0;RUB.go(3,0,true).then(()=>window.__d=1)}"); a.wait(1200); ok('關掉 3D 用平面版',a.ev("!!document.querySelector('.rub:not(.r3)')")); a.wait(4500); ok('平面版會結束',a.ev("__d===1"))
print([e[:200] for e in a.err if 'GL Driver' not in e][:4],'問題',bad); a.close()
