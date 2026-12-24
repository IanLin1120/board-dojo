"""每種牌桌自動打一局，把紀錄存成 /tmp/recs/<k>.json（高光時刻的測試資料）。dumprec.py [遊戲,…]"""
import sys,json,time
from vt import *
KS=(sys.argv[1] if len(sys.argv)>1 else 'b2,s7,bj,n9,ht,cc,om,lb,dk,te,gm,mj,xm').split(',')
a=VA(scale=.5); a.ev("(()=>{S.voice=false;S.sound=false;S.t3d=false;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ptSp='fast'})()")
for k in KS:
    a.ev("(()=>{const T=__T;T.on=0;const s=T.s,r=T.r;T.s=[];T.r=[];s.forEach(e=>setTimeout(e.f,0));r.forEach(f=>requestAnimationFrame(f))})()")
    a.ev("k=>{REC.last=null;const T=TB[k];PT.open(k,{o:T.opts?PT.optDef(k):undefined,resume:null})}",k); a.wait(2500)
    a.ev("(()=>{__T.t=performance.now();__T.on=1})()"); a.ev("async()=>{CLK.afk&&CLK.afk(true)}"); t=time.time(); r=None
    while time.time()-t<70:
        a.step(4000,80); r=a.ev("()=>REC.last&&REC.last.r?JSON.stringify(REC.last,(k,v)=>ArrayBuffer.isView(v)?Array.from(v):v):null")
        if r: break
    if r: open(f'/tmp/recs/{k}.json','w').write(r); d=json.loads(r); print(k,'格數',len(d['F']),'結果',json.dumps(d['r'],ensure_ascii=False)[:200],round(time.time()-t),'秒',flush=True)
    else: print(k,'沒打完',a.ev("()=>[PT.k,REC.cur&&REC.cur.F.length]"),flush=True)
    a.ev("()=>{try{PT.close()}catch(e){}sheets.slice().forEach(s=>s.close())}")
print([e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
