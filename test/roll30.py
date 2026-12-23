"""擲骰倒數：30 秒、最後 10 秒的震動間隔、看資訊暫停 15 秒、時間到自動擲"""
from vt import *
a=VA(scale=1.5); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;0"); a.ev("MO.start({map:'tw',lap:10,dice:2,np:4,lv:2,catch:1});0"); a.wait(5000); a.on()
a.ev("()=>{window.__B=[];const b=window.buzz;window.buzz=d=>{__B.push([Math.round(performance.now()),d]);b(d)}}")
def rq():
    for i in range(80):
        if a.ev("!!MO.rq&&MO.g.turn===0"): return True
        a.step(500,50)
print('輪到我',rq(),a.ev("MO.rq&&MO.rq.left")); t0=a.ev("performance.now()"); a.step(5000,50); print('5 秒後',a.ev("MO.rq.left"))
a.ev("MO.info(MO.g.P[1]);0"); a.step(6000,50); print('看資產 6 秒',a.ev("[MO.rq.left,MO.cdS.hold.toFixed(1),MO.cdE&&MO.cdE.textContent]")); a.shot('r30a')
a.ev("sheets[sheets.length-1].close();0"); a.step(2000,50); print('關閉 2 秒後',a.ev("[MO.rq.left,MO.cdE]"))
a.ev("MO.info(MO.g.P[2]);0"); a.step(12000,50); print('再看 12 秒（只剩 9 秒額度）',a.ev("[MO.rq.left,MO.cdS.hold,MO.cdE&&MO.cdE.textContent]")); a.shot('r30b')
a.ev("__B.length=0"); 
for i in range(60):
    if not a.ev("!!MO.rq"): break
    a.step(500,50)
print('總共',round((a.ev("performance.now()")-t0)/1000,1),'秒；面板關了沒',a.ev("sheets.filter(s=>s!==MO.me&&!s.closed).length"),a.ev("MO.cdE")); B=a.ev("__B"); print('震動次數',len(B),'間隔',[B[i+1][0]-B[i][0] for i in range(len(B)-1)][:40]); print([e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
