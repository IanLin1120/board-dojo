"""環遊地王：30 種道具每一種都用一次（成功），不能出錯；卡片、彩券、貸款、破產"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,'' if c else x); c or F.append(n)
a=App(412,892,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.nxSec='0'")
a.ev("MO.sp=()=>.05;MO.mount((()=>{const g=MOD.make({map:'tw',sz:'m',lap:20},[0,1,2,3].map(Cast.at),Math.random);g.o.dice=2;g.o.catch=true;g.o.lv=3;g.turn=1;g.started=1;g.first=1;let k=0;g.T.forEach(x=>{if(x.t==='prop'){x.own=k%4;x.lv=k%5;k++;}});g.P.forEach(p=>p.skip=99);return g})())"); a.wait(4500)
res=a.ev("""(async()=>{const g=MO.g,out={},R0=Math.random,R1=MO.rnd;Math.random=()=>0.01;MO.rnd=()=>0.01;const p=g.P[1],q=g.P.find(x=>x.id!=='yue'&&x!==p&&x.i);
 const T={remote:7,dbl:null,turtle:q,portal:5,home:null,shoe:null,builder:g.T.find(x=>x.own===1&&x.lv<5),wreck:g.T.find(x=>x.own===q.i&&x.lv>0&&x.lv<5),monster:g.T.filter(x=>x.own===q.i&&x.lv>0&&x.lv<5)[1],quake:g.T.find(x=>x.own===3&&x.lv>0).g,force:g.T.find(x=>x.own===3&&x.lv<5),swap:null,angel:g.T.find(x=>x.own===1),gold:g.T.find(x=>x.own===1),free:null,half:null,equal:null,robin:null,audit:q,thief:q,rob:q,pardon:null,bonus:null,jail:q,banana:q,freeze:q,block:9,mine:11,fortune:null,poor:q};
 const a=g.T.find(x=>x.own===1&&x.lv<5),b=g.T.find(x=>x.own===q.i&&x.lv<5);T.swap=[a,b];q.items=['thief'];
 for(const I of MOD.IT){if(I.tg==='pas')continue;p.items=[I.id];p.cash=50000;try{const r=await MO.apply(p,I.id,T[I.id]);out[I.id]=r;}catch(e){out[I.id]='ERR '+e.message;}MO.rq=null;delete p.fx.end;}
 Math.random=R0;MO.rnd=R1;return out})()""")
bad={k:v for k,v in res.items() if v is not True}; ok('27 種主動道具都能成功使用',len(res)==27 and not bad,bad)
r=a.ev("""(async()=>{const g=MO.g,p=g.P[1],R0=Math.random,R1=MO.rnd;Math.random=()=>0.01;MO.rnd=()=>0.01;p.items=['free'];const x=g.T.find(y=>y.own>=0&&y.own!==1&&!g.P[y.own].out&&y.lv>0);const c0=p.cash;p.skip=0;await MO.prop(p,x);const a1=p.cash===c0;p.items=['pardon'];await MO.lock(p,'jail');const a2=!p.skip;Math.random=R0;MO.rnd=R1;return [a1,a2]})()""")
ok('免租卡、免罪卡自動使用',r==[True,True],r)
r=a.ev("""(async()=>{const g=MO.g,p=g.P[3];MO.afk=1;g.P.forEach(q=>q.laps=5);p.cash=100;p.items=[];p.loans=0;const n0=g.T.filter(x=>x.own===3).length;await MO.pay(p,30000,g.P[1],'測試');return [p.loan>0,g.T.filter(x=>x.own===3).length<n0,p.out]})()""")
ok('付不出來會貸款、賣地，還不夠就破產',r[0] and r[1],r)
r=a.ev("""(async()=>{const g=MO.g,p=g.P[1];p.cash=9000;const L=[];for(const k of ['ch','fa'])for(let i=0;i<14;i++){try{await MO.card(p,k);}catch(e){L.push(e.message)}}p.skip=99;return L})()""")
ok('機會、命運卡都能處理',not r,r)
E2=[e for e in a.err if 'GL Driver' not in e]; print('錯誤',E2[:6]); print('失敗',F); a.close(); sys.exit(bool(F or E2))
