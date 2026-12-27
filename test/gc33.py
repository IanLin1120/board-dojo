"""清潔工安不安全：把保留時間縮到 2 秒，同一個小遊戲、天災、救護車、玩家小卡各跑兩次，第二次要跟第一次一樣正常。gc33.py → /tmp/v33/gc.jpg"""
from vt import *; import sys; from hud import MK
a=VA(412,892,scale=.7); a.ev("S.voice=false;S.sound=false;S.ovTip=1;0"); a.ev(MK.replace("lap:20","lap:20,vs:1"),['tw',.2,'']); a.wait(6000); a.on(); F=[]; bad=0
a.ev("()=>{MO.swp.keep=2000;const Z=MO.Z;/* 每一格都真的畫 */let n=0;window.__R=1;Z.r.render=(s,c)=>{if(n++%6&&!__R)return;MO.swp.S.set(s||Z.s,performance.now());__T.r0(s||Z.s,c||Z.cam)};window.__clean=()=>{MO.swp.at=0;const n=MO.swp.n;MO.swpRun();return MO.swp.n-n}}")
def pic(n): a.ev("window.__R=1;0"); a.step(100,50); a.ev("window.__R=0;0"); f=f'/tmp/v33/gc_{n}.png'; a.pg.screenshot(path=f); F.append(f)
def mem(): return a.ev("({g:MO.Z.r.info.memory.geometries,t:MO.Z.r.info.memory.textures,p:MO.Z.r.info.programs.length,清:MO.swp.n})")
print('開始',mem())
for k in (1,2):
    a.ev("()=>{window.__d=0;MO.disaster('quake',MO.g.P[0]).then(()=>window.__d=1).catch(e=>window.__d='E '+e.message)}"); a.step(5000,66); pic(f'q{k}'); a.step(16000,80); print('地震',k,a.ev("__d"),mem()); a.step(6000,80); a.ev("__clean()"); a.step(9000,80)
    a.ev("()=>{window.__d=0;MG.run('jp',12345).then(()=>window.__d=1).catch(e=>window.__d='E '+e.message)}"); a.step(7000,66); pic(f'm{k}'); a.step(40000,100); print('小遊戲',k,a.ev("__d"),mem()); a.step(4000,80); a.ev("__clean()"); a.step(5000,80)
    a.ev("()=>{MO.info(MO.g.P[1])}"); a.step(1500,50); a.wait(600); pic(f'c{k}'); a.ev("sheets[sheets.length-1].close();0"); a.step(4000,80); a.ev("__clean()"); a.step(6000,80)
    pic(f'b{k}'); print('清完',k,mem())
E=[e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e and 'parallel' not in e]; print('錯誤',E[:5]); a.close(); sheet(F,'/tmp/v33/gc.jpg',4,400)
