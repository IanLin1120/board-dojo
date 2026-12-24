"""小遊戲觸發規則和機會命運金額"""
import json; from h import App
a=App(412,892,scale=1)
r=a.ev(r'''async()=>{ S.voice=false; const no=async()=>{}; const K=['anim','banner','say','build','hop','jump','dice','fly','fx','fxA','boom','shake','launch','hit','show','float','coins','flash','rumble','vib','tileFx','doomFx','rideFx','descend','relay','focus','home','mark','giftDraw','geoFx','draw','bar','save','hl','bubble','w'];K.forEach(k=>{MO[k]=/^(banner|say|build|fx|fxA|boom|shake|float|coins|flash|rumble|vib|tileFx|relay|focus|home|mark|giftDraw|geoFx|draw|bar|save|hl|bubble)$/.test(k)?()=>{}:no;});MO.descend=async()=>({nm:'',ic:'',go:no});MO.Z=null;MO.el=null;MO.sp=()=>.0001;
 const g=MOD.make({map:'tw',lap:12,dice:2,np:4,lv:2,catch:1},['man','jun','gin','mi'],Math.random);g.hs=g.P.map(()=>false);g.started=1;g.o.dice=2;MO.g=g;MO.L=MO.lay(g);MO.dzPlan(g);MO.mine=()=>0; const LOG=[]; const ep=MO.evPlay; let n=0; MO.evPlay=async(p,d)=>{LOG.push([d?'自動':'踩到',MOD.lapMin(g),g.P.map(q=>q.laps).join('/')]);g.evt=null;g.evH=1;};
 const ev=g.T.find(x=>x.t==='ev').i, out=[]; /* 真的玩 */ let t=0; while(!g.over&&t<2000){const q=g.P[g.turn];await MO.turn(q);MO.after(q);t++;} 
 const C=[1,3,6,12].map(l=>{g.P.forEach(p=>{p.laps=l-1});return [l,MOD.cardW(g,1000),MOD.cardW(g,3000),MOD.cardW(g,6000)]}); return {LOG,C,t,ev} }''')
print('觸發',len(r['LOG'])); [print(' ',x) for x in r['LOG']]; print('機會命運 [圈,小,中,大]',r['C']); print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
