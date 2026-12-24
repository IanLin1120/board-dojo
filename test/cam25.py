"""輪到下一位時，畫面有沒有真的對準他：擲骰那一刻量鏡頭和角色差多少；包含送監獄、醫院之後。cam25.py 地圖 回合"""
import sys; from vt import VA; from hud import MK
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; N=int(sys.argv[2]) if len(sys.argv)>2 else 14
a=VA(356,640,scale=1); a.ev("S.voice=false;S.sound=true;S.gnd=false;0"); a.ev("m=>{IDB.del('kv','mo:save');S.nxSec='0';S.moSp='mid';MO.start({map:m,lap:12,dice:2,np:4,lv:3,catch:1,bz:28})}",mp); a.wait(5000); a.on(); a.step(400)
a.ev("""()=>{window.__L=[];window.__sir=[];const g=MO.g;g.P.forEach(p=>{p.cash=300000});const d0=MO.dice;MO.dice=async function(p){const q=typeof p==='object'?p:g.P[g.turn];MO.dcA=null;const r=d0.apply(this,arguments);const f=()=>{const A=MO.dcA;if(!A)return requestAnimationFrame(f);__L.push([g.turn,+A.d.toFixed(2),+A.y.toFixed(2),+A.m.toFixed(3),Math.round(performance.now()-(window.__t0||performance.now()))])};f();return r};const t0=MO.turn;MO.turn=async p=>{window.__t0=performance.now();return t0(p)};const s=MO.siren;for(const k of ['go','start','play','stop'])if(s&&s[k]){const f=s[k];s[k]=function(...x){__sir.push(k+(x[0]||''));return f.apply(this,x)}};window.__n=0;0}""")
a.ev("()=>{window.__dn=0;const t1=MO.turn;MO.turn=async p=>{const i=__n++;if(i>=%d){window.__dn=1;return new Promise(()=>{})}if(i===2||i===6){await MO.lock(p,i===2?'jail':'hosp');return}return t1(p)};MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0,nd:2})}0}"%N)
k=0
while a.ev("__dn")==0 and k<2600:
    a.step(100,33); k+=1
    if k%20==0: a.ev("()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0,nd:2})}sheets.slice().forEach(s=>{if(s!==MO.me)s.close()});0}")
print('完成',a.ev("__dn"),'回合',a.ev("__n"),'秒',k/10); L=a.ev("__L"); [print(' ',x) for x in L]; print('對不準的',[x for x in L if x[1] is not None and (x[1]>1.2 or x[2]>.25)]); print('警笛',a.ev("[...new Set(__sir)]")); print([e[:160] for e in a.err if 'GL Driver' not in e and 'willRead' not in e and 'KHR' not in e][:4]); a.close()
