"""環遊地王回放：AI 代打跑完一局，回放後每個人的現金、位置、地產都要一模一樣"""
import sys; from h import App
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');IDB.del('kv','mo:recs');S.voice=false;S.nxSec='0'")
a.ev("MO.dmF=1;MO.sp=()=>.08;MO.start({map:'tw',lap:2,dice:2,np:4,lv:3,catch:1});setTimeout(()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},2500)")
for i in range(200):
    a.wait(2000)
    if a.ev("!!(MO.g&&MO.g.over)"): break
st="JSON.stringify([MO.g.P.map(p=>[p.cash,p.pos,p.out,p.laps]),MO.g.T.map(x=>[x.own,x.lv])])"
A=a.ev(st); n=a.ev("MO.g.dec.length"); print("末日", a.ev("MO.g.log.filter(x=>/世界末日/.test(x.t)).length"));print("局結束", a.ev("!!MO.g.over"), '選擇數', n)
a.wait(1500); print('有記錄', a.ev("!!MO.lastRec"))
a.ev("MO.dmF=1;MO.replay(MO.lastRec)")
for i in range(200):
    a.wait(2000)
    if a.ev("!!(MO.g&&MO.g.over)") or not a.ev("!!MO.rp"): break
B=a.ev(st); print('回放結束', a.ev("!!(MO.g&&MO.g.over)"), '一致', A==B)
if A!=B: print(A[:300]); print(B[:300])
E=[e for e in a.err if 'GL Driver' not in e]; print('錯誤',E[:4]); a.close()
