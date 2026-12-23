"""擲骰倒數（真實時間）"""
from h import App
import time
a=App(356,732,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;MO.start({map:'tw',lap:10,dice:2,np:4,lv:2,catch:1});0"); a.wait(4000)
for i in range(60):
    if a.ev("!!MO.rq&&MO.g.turn===0"): break
    a.wait(500)
a.ev("()=>{MO.Z.r.render=()=>{};window.__B=[];const b=window.buzz;window.buzz=(d)=>{__B.push([Math.round(performance.now()),d]);b(d)};window.__q=MO.rq;const r=__q.res;__q.res=v=>{window.__e=performance.now();r(v)};window.__t0=performance.now()-(30-MO.cdS.left)*1000}")
a.wait(3000); a.ev("MO.info(MO.g.P[1]);0"); a.wait(18000); print('看 18 秒後',a.ev("[MO.rq&&MO.rq.left,MO.cdS.hold,MO.cdE&&MO.cdE.textContent]")); a.ev("sheets[sheets.length-1].close();__B.length=0;0"); a.wait(27000)
B=a.ev("__B"); print('總共',a.ev("Math.round((__e-__t0)/100)/10"),'秒；最後震動',len(B),[B[i+1][0]-B[i][0] for i in range(len(B)-1)],[b[1] for b in B]); a.close()
