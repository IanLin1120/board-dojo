"""環遊地王：第一位破產的人復活，拿第一名總資產一半；復活那一圈過路費 5000～20000；其他落後的人補到一樣多"""
from h import App
a=App(356,732,scale=2)
a.ev("(()=>{S.voice=false;S.nxSec='0';IDB.del('kv','mo:save');MO.turn=async()=>{await new Promise(r=>setTimeout(r,6e5))};const g=MOD.make({map:'tw',lap:20,np:4,veh:'car',dice:2},MO.ids(),Math.random);g.o.dice=2;g.o.catch=1;g.started=1;g.turn=1;g.first=0;const Q=g.T.filter(x=>x.t==='prop');Q.forEach((x,i)=>{if(i<12){x.own=[0,0,0,0,1,1,1,2,0,0,3,0][i];x.lv=[4,3,5,2,3,2,1,0,1,0,0,5][i]}});g.P.forEach((p,i)=>{p.laps=[7,8,6,7][i];p.cash=[900000,300000,20000,0][i]});MO.mount(g)})()"); a.wait(6000)
print('破產前',a.ev("MO.g.P.map(p=>MOD.worth(MO.g,p))"))
a.ev("(()=>{window.__d=0;MO.bust(MO.g.P[3],MO.g.P[0]).then(()=>{window.__d=1})})()")
for i in range(60):
    a.wait(500)
    if a.ev("!!document.querySelector('.moBn b')&&/復活/.test(document.querySelector('.moBan').textContent)"): a.wait(500); a.shot('rev1'); break
for i in range(60):
    a.wait(400)
    if a.ev("window.__d"): break
W=a.ev("MO.g.P.map(p=>MOD.worth(MO.g,p))"); print('復活後',W,a.ev("MO.g.P[3].out")); assert abs(W[3]-W[0]/2)<2000 and abs(W[2]-W[3])<200,W
R=a.ev("(()=>{const g=MO.g,p=g.P[3];return g.T.filter(x=>x.own>=0&&x.own!==3).map(x=>[MOD.rent(g,x),MOD.rent(g,x,p)])})()"); print('過路費 平常→復活',R); assert all(5000<=r[1]<=20000 for r in R if r[0]>0)
a.ev("MO.g.P[3].laps++"); print('下一圈',a.ev("(()=>{const g=MO.g,p=g.P[3];return g.T.filter(x=>x.own>=0&&x.own!==3).map(x=>MOD.rent(g,x,p))})()")); print(a.ev("MO.g.log.slice(-3).map(x=>x.t)")); print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
