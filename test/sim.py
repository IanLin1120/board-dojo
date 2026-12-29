"""環遊地王規則模擬：沒有畫面、全部電腦，跑很多局，看破產時機、結算差距、金額有沒有算錯"""
import sys, json
from h import App
JS = r'''async (cfg)=>{ S.voice=false; const M0={}; const no=async()=>{}, keep=['w','anim','banner','say','build','hop','jump','dice','fly','fx','fxA','boom','shake','launch','hit','show','float','coins','flash','rumble','vib','tileFx','doomFx','rideFx','descend','relay','focus','home','mark','giftDraw','geoFx','draw','bar','save','hl','bubble'];
 keep.forEach(k=>{M0[k]=MO[k]; MO[k]=/^(banner|say|build|fx|fxA|boom|shake|float|coins|flash|rumble|vib|tileFx|relay|focus|home|mark|giftDraw|geoFx|draw|bar|save|hl|bubble)$/.test(k)?()=>{}:no;}); MO.descend=async()=>({nm:'神',ic:'',go:async()=>{}});
 const oldT=window.toast, sp=MO.sp; MO.Z=null; MO.el=null; MO.sp=()=>0.0001; const st0=window.setTimeout;
 const R=[]; const bad=new Set(); const ST={take:0,tax:0,taxN:0,warn:0,win:{},app:{},wr:{}}; const at=MOD.aiTake; MOD.aiTake=(...z)=>{const r=at(...z);if(r)ST.take++;return r}; const py=MO.pay; MO.pay=async(p,v,to,why)=>{if(why==='繳閒錢稅'){ST.tax+=v;ST.taxN+=to==='pot'?1:0}return py(p,v,to,why)}; const hd=MO.hoard; if(hd)MO.hoard=async p=>{const h=p.hd||0;await hd(p);if(p.hd===1&&!h)ST.warn++};
 for(let n=0;n<cfg.n;n++){ const o={map:cfg.maps[n%cfg.maps.length],lap:cfg.lap,dice:2,np:cfg.np,lv:cfg.lv||2,catch:1}; const ids=(cfg.ids||[]).concat(CAST.map(c=>c.id).filter(x=>!(cfg.ids||[]).includes(x)).sort(()=>Math.random()-.5)).slice(0,cfg.np).sort(()=>Math.random()-.5); const g=MOD.make(o,ids,Math.random); g.o.dice=2;g.o.catch=true;g.o.lv=o.lv;g.hs=g.P.map(()=>false); g.started=1; MO.g=g; MO.L=MO.lay(g); MO.dzPlan(g); MO.mine=()=>99; let turns=0; const H=[]; let lastTop=0; const busts=[]; const P0=g.P; g.P[99]=undefined; g.P.length=cfg.np; const mine=MO.mine; MO.mine=()=>g.P.findIndex(p=>!p.out); const dl=[]; let dn=0;
  try{ while(!g.over&&turns<6000){ const p=g.P[g.turn]; const o0=g.P.map(q=>q.out); await MO.turn(p); turns++; const top=Math.max(...g.P.map(q=>q.laps)); if(g.dm&&g.dm.n!==dn){dn=g.dm.n;dl.push(top+1)} g.P.forEach((q,i)=>{ if(q.out&&!o0[i]) busts.push(top+1); if(!Number.isFinite(q.cash)||q.cash<0||q.cash%10) bad.add('cash '+q.cash); if(q.items.length>3) bad.add('items>3 '+q.items.length); if(!(q.pos>=0&&q.pos<g.T.length)) bad.add('pos '+q.pos)}); g.T.forEach(x=>{ if(x.t==='prop'&&(x.own>=0&&g.P[x.own].out)) bad.add('own by out'); if(x.t==='prop'&&(x.lv<0||x.lv>5||!Number.isInteger(x.lv))) bad.add('lv '+x.lv); if(x.t==='prop'&&x.own<0&&x.lv>0) bad.add('lv no owner')}); if(!Number.isFinite(g.pot)||g.pot<0) bad.add('pot '+g.pot); if(top!==lastTop){lastTop=top; const W=g.P.filter(q=>!q.out).map(q=>MOD.worth(g,q)).sort((a,b)=>b-a); const T=g.T.filter(x=>x.t==='prop'&&x.own>=0); const rs=T.map(x=>MOD.rent(g,x)).sort((a,b)=>b-a); H.push([top+1,W[0],W[W.length-1],Math.round(W.reduce((a,b)=>a+b,0)/W.length),Math.round(rs.reduce((a,b)=>a+b,0)/Math.max(1,rs.length)),rs[0]||0,Math.round(g.P.filter(q=>!q.out).reduce((a,q)=>a+q.cash,0)/W.length)])} MO.after(p);} }catch(e){bad.add('ERR '+e.message+' '+(e.stack||'').split('\n')[1])}
  {const W=g.P.slice().sort((a,b)=>(a.out-b.out)||MOD.worth(g,b)-MOD.worth(g,a)); g.P.forEach(p=>ST.app[p.id]=(ST.app[p.id]||0)+1); ST.win[W[0].id]=(ST.win[W[0].id]||0)+1; const tot=g.P.reduce((a,p)=>a+(p.out?0:Math.max(0,MOD.worth(g,p))),0)||1; g.P.forEach(p=>ST.wr[p.id]=(ST.wr[p.id]||0)+(p.out?0:Math.max(0,MOD.worth(g,p))/tot));}
  R.push({turns,why:g.over&&g.over.why,top:Math.max(...g.P.map(q=>q.laps)),busts,dl,left:g.P.filter(q=>!q.out).length,H}); }
 keep.forEach(k=>MO[k]=M0[k]); MO.sp=sp; MOD.aiTake=at; MO.pay=py; if(hd)MO.hoard=hd; return {R,ST,bad:[...bad]}; }'''
if __name__=='__main__':
    cfg=dict(n=int(sys.argv[1]),lap=int(sys.argv[2]),np=int(sys.argv[3]),maps=(sys.argv[4] if len(sys.argv)>4 else 'tw,jp,eu,us,af').split(','),lv=int(sys.argv[5]) if len(sys.argv)>5 else 2, ids=sys.argv[6].split(',') if len(sys.argv)>6 else [])
    a=App(412,892,scale=1); import os
    if os.environ.get('OV'): a.ev('()=>{'+os.environ['OV']+'}')
    r=a.ev(JS,cfg); R=r['R']; n=len(R)
    print('異常',r['bad']); print('有人破產的局',sum(1 for x in R if x['busts']),'/',n,'提早結束',sum(1 for x in R if x['why']!='跑完圈數'),'平均回合',sum(x['turns'] for x in R)//n)
    b=sorted(y for x in R for y in x['busts']); print('破產圈數',b[:80]); print('末日圈數',[x['dl'] for x in R[:12]]); print('結束時圈數',[x['top'] for x in R][:30],'剩人',[x['left'] for x in R][:30])
    import collections; D=collections.defaultdict(list)
    for x in R:
        for h in x['H']: D[h[0]].append(h[1:])
    print('圈 [最多,最少,平均資產,平均過路費,最高過路費,平均現金] 現金占資產')
    for k in sorted(D): v=D[k]; m=[round(sum(c)/len(v)) for c in zip(*v)]; print(k,len(v),m,f'{m[5]/max(1,m[2]):.0%}')
    T=r['ST']; print('每局收購',round(T['take']/n,2),'閒錢警告',round(T['warn']/n,2),'課稅次數',round(T['taxN']/n,2),'每局稅額',round(T['tax']/n))
    print('角色勝率', ' '.join(f"{k}:{T['win'].get(k,0)/v:.2f}/{T['wr'][k]/v:.2f}({v})" for k,v in sorted(T['app'].items(),key=lambda x:-T['wr'][x[0]]/x[1])))
    print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
