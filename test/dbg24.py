"""環遊地王：30 種道具每一種都用一次（成功），不能出錯；卡片、彩券、貸款、破產"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,'' if c else x); c or F.append(n)
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.sp=()=>.05;MO.mount((()=>{const g=MOD.make({map:'tw',sz:'m',lap:20},[0,1,2,3].map(Cast.at),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=3;g.turn=1;g.started=1;g.first=1;let k=0;g.T.forEach(x=>{if(x.t==='prop'){x.own=k%4;x.lv=k%5;k++;}});g.P.forEach(p=>p.skip=99);return g})())"); a.wait(4500)
print(a.ev("""(async()=>{const g=MO.g,p=g.P[1],R0=Math.random,R1=MO.rnd;Math.random=()=>0.01;MO.rnd=()=>0.01;p.items=['free'];const x=g.T.find(y=>y.own>=0&&y.own!==1&&!g.P[y.own].out&&y.lv>0);const c0=p.cash;p.skip=0;const L0=g.log.length;await MO.prop(p,x);const r=[c0,p.cash,p.shield,p.items,g.log.slice(L0).map(l=>l.t)];Math.random=R0;MO.rnd=R1;return JSON.stringify(r)})()"""))
a.close()
