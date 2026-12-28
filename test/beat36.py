"""走路和擲骰：聲音真的響的時間、震動的時間、落地的時間，差多少毫秒。beat36.py [速度 slow|mid|fast]；DIST=舊版資料夾 可比較"""
import sys; from h import App
sp=sys.argv[1] if len(sys.argv)>1 else 'mid'
a=App(412,892,scale=1,init="(()=>{const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced'])P[k]=function(){}})()"); a.ev("s=>{IDB.del('kv','mo:save');S.sound=true;S.voice=false;S.nxSec='0';S.moSp=s;saveS();0}",sp)
a.ev("()=>{MO.start({map:'tw',lap:40,dice:2,np:4,lv:3,catch:1,bz:28,sh:''})}"); a.pg.wait_for_function("MO.Z&&MO.Z.on",timeout=90000); a.pg.mouse.click(5,300); a.wait(2500)
a.ev("""()=>{window.__b=[];let on=null;const LT=()=>{const C=AC.ctx;return C?Math.min(250,Math.max(C.outputLatency||0,C.baseLatency||0,.008)*1000):20};
const s=Sfx.play;Sfx.play=function(k,at){if(on&&/^(tick|knock|card)$/.test(k))on.s.push([k,performance.now()+(at||0)*1000+LT()]);return s.apply(this,arguments)};const t=window.thud;window.thud=m=>{if(on)on.v.push(performance.now());return t(m)};
const h=MO.hop;MO.hop=async function(...a){const o=on={k:'hop',t0:performance.now(),s:[],v:[]};await h.apply(this,a);o.t1=performance.now();__b.push(o);if(on===o)on=null};
const an=MO.anim;let land=0;MO.anim=function(ms,f){return an.call(this,ms,k=>{f(k);if(k>=1&&on&&!on.l&&ms>60)on.l=performance.now()})};
const d=MO.dice;MO.dice=async function(){const o=on={k:'dice',t0:performance.now(),s:[],v:[]};await d.apply(this,arguments);o.t1=performance.now();__b.push(o);if(on===o)on=null};
setInterval(()=>{MO.afk=0;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}const b=document.querySelector('.shWrap.on .btn.pri');if(b)b.click()},300);0}""")
a.wait(45000); B=a.ev("__b"); H=[b for b in B if b['k']=='hop' and b.get('l')]; D=[b for b in B if b['k']=='dice']
med=lambda L: round(sorted(L)[len(L)//2]) if L else None
sv=[abs(b['s'][-1][1]-b['v'][-1]) for b in H if b['s'] and b['v']]; sl=[b['s'][-1][1]-b['l'] for b in H if b['s']]; vl=[b['v'][-1]-b['l'] for b in H if b['v']]
print(f"走了 {len(H)} 格，每格 {med([b['t1']-b['t0'] for b in H])} 毫秒；擲骰 {med([b['t1']-b['t0'] for b in D])} 毫秒（{len(D)} 次）")
print('同一格的聲音和震動差（中位數、最多）',med(sv),round(max(sv)) if sv else '','毫秒；聲音－落地',med(sl),'；震動－落地',med(vl)); 
ds=[[round(x[1]-b['t0']) for x in b['s']] for b in D][-2:]; dv=[[round(x-b['t0']) for x in b['v']] for b in D][-2:]; print('最後兩次擲骰：聲音',ds,'震動',dv)
ok=bool(sv) and med(sv)<=35 and abs(med(sl))<=35 and abs(med(vl))<=35 and len(H)==len(sv); print('✅ 對齊' if ok else '❌ 沒對齊'); print([e[:160] for e in a.err if 'GL' not in e and 'willRead' not in e and 'AudioContext' not in e][:4]); a.close(); sys.exit(not ok)
