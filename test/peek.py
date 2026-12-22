"""擲骰提示跟實際流程是否一致：隨機局面，先看 MOD.peek 的預測，再真的走 MO.pass＋MO.prop，比對跳出哪個視窗。peek.py [次數]"""
import sys,json; from h import App; from hud import MK
n=int(sys.argv[1]) if len(sys.argv)>1 else 1500
a=App(356,732,scale=1); a.ev(MK,['eu',.2,'']); a.wait(3500)
r=a.ev("""async n=>{const g=MO.g,N=g.T.length,rnd=k=>Math.random()*k|0,pick=A=>A[rnd(A.length)],keep=JSON.stringify(g),no=()=>{},wait=async()=>{};let asked='';
MO.w=wait;MO.banner=MO.say=MO.log=MO.float=MO.draw=MO.vib=MO.flash=MO.fx=MO.fxA=MO.coins=MO.hl=MO.skFx=no;MO.build=wait;MO.goUp=wait;MO.hum=()=>true;MO.choose=async(t,s,L)=>{asked=t;return L[L.length-1][0]};MO.raise=async()=>{asked='不夠';throw 1};Sfx.play=no;FX.burst=no;
const T={},bad=[],SK=['man','jun','gin','yo','yue','niu','mi','bao','pri','jie','cai','ma','wang','bo','shi','gu'];let tot=0,go=0;
for(let t=0;t<n;t++){const S=JSON.parse(keep);g.T.forEach((x,i)=>{Object.assign(x,S.T[i]);if(x.t==='prop'){x.own=rnd(6)?rnd(4):-1;x.lv=x.own<0?0:rnd(6);x.gold=rnd(12)?0:2;x.fest=rnd(12)?0:2;x.angel=rnd(12)?0:2}});g.marks={};const top=1+rnd(21);g.o.lap=22;g.P.forEach((q,i)=>{q.id=pick(SK);q.out=false;q.cash=Math.round(Math.exp(6.5+Math.random()*6.5)/10)*10;q.loan=rnd(3)?0:10800;q.laps=Math.max(0,top-rnd(4));q.items=[];q.hd=rnd(3);q.inv=rnd(2)*rnd(20000);q.shield=0;q.skip=0;q.rv=null;q.l1=1;q.fx={}});
 const p=g.P[0],props=g.T.filter(x=>x.t==='prop'),x=pick(props),v=2+rnd(11);p.pos=(x.i-v+N)%N;p.items=rnd(5)?[]:[pick(['half','shoe'])].filter(k=>k==='half'&&MO.okP(p,'half')>=1);if(rnd(10)===0)p.rv=p.laps;
 const before=JSON.stringify([g.P.map(q=>[q.cash,q.laps]),g.T.map(y=>[y.own,y.lv])]),k=MOD.peek(g,p,v);if(before!==JSON.stringify([g.P.map(q=>[q.cash,q.laps]),g.T.map(y=>[y.own,y.lv])])){bad.push('改到局面');break}
 const cross=p.pos+v>=N;asked='';try{if(cross){go++;await MO.pass(p,false);asked='';p.items=p.items.filter(i=>i==='half')}p.pos=x.i;await MO.prop(p,x)}catch(e){if(e!==1){bad.push(String(e));break}}
 const real=/收購/.test(asked)?'take':/買這塊/.test(asked)?'buy':/升級/.test(asked)?'up':asked==='不夠'?'poor':'-',exp={take:'take',buy:'buy',up:'up',poor:'poor'}[k.st]||'-';tot++;T[k.st]=(T[k.st]||0)+1;if(real!==exp)bad.push([k.st,'實際',real,cross?'過起點':'',p.id,'hd'+p.hd,'差',k.cost,k.rent].join(' '))}
return JSON.stringify({tot,過起點:go,各種:T,不一致:bad.length,例:bad.slice(0,8)})}""",n); print(r); print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
