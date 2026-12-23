"""不用付、少付過路費之後，還是會問要不要收購：免租卡、減租卡、防護罩、冷凍地產、悟空技能；地標、第一圈不問。電腦也會收購"""
from h import App; from hud import MK
a=App(356,732,scale=1); a.ev("S.voice=false;S.sound=false;S.haptic=false;0"); a.ev(MK,['tw',.18,'']); a.wait(4000)
JS="""async ([k,lv,laps])=>{const g=MO.g,p=g.P[0],O=g.P[1];MO.tok++;if(MO.rq){clearInterval(MO.rq.ti);MO.rq=null}g.P.forEach(q=>{q.items=[];q.shield=0;q.cash=300000;q.laps=laps;q.out=0;q.frz=0});const x=g.T.find(t=>t.t==='prop'&&t.g!=null);g.T.forEach(t=>{if(t.t==='prop'&&t!==x){t.own=-1;t.lv=0}});x.own=1;x.lv=lv;x.angel=0;x.gold=0;x.fest=0;p.pos=x.i;p.id='man';MO.okP=()=>1;const r0=MO.rnd;
if(k==='free'||k==='half')p.items=[k];if(k==='shield')p.shield=1;if(k==='wu'){p.id='wu';MO.rnd=()=>0}const rent=MOD.rent;if(k==='freeze')MOD.rent=(G,X,P)=>P?0:rent(G,X,P);const Q=[],ch=MO.choose;MO.choose=async(t,h,b)=>{Q.push(t);return b[0][0]};const c0=p.cash,hint=(()=>{p.pos=(x.i-3+g.T.length)%g.T.length;const s=MOD.peek(g,p,3).st;p.pos=x.i;return s})();try{await MO.land(p)}finally{MO.choose=ch;MOD.rent=rent;MO.rnd=r0}return [Q,x.own===0,c0-p.cash,hint,(MO.HTX[hint]||[])[1]]}"""
bad=0
for k,lv,laps,want in (('free',2,3,1),('half',2,3,1),('shield',2,3,1),('freeze',2,3,1),('wu',2,3,1),('none',2,3,1),('free',5,3,0),('free',2,0,0)):
    r=a.ev(JS,[k,lv,laps]); ok=r[1]==bool(want) and any('收購' in t for t in r[0])==bool(want); bad+=not ok; print('✅' if ok else '❌',k,'等級',lv,'圈',laps,r)
print('問題',bad,[e[:260] for e in a.err if 'GL Driver' not in e][:4]); a.close()
