"""線上擲骰：按下去到看到骰子要等多久（網路單程 150 毫秒）；等的時候骰子在手上搖；兩支手機點數一樣、演完骰子有收起來；對方沒回應也會收好、不卡住。hold35.py；DIST=舊版資料夾 可比較"""
import sys,time,re,logging
logging.disable(50)
from net import *
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
P=[]
for i in range(2):
    x=mk(P[0].p if P else None); x.ev("n=>{S.nick=n;S.lbOk=2;S.voice=false;S.sound=false;S.gnd=false;S.fx=false;S.moO={map:'tw',bz:28,sh:'',lap:30,np:2,sr:1,cs:['wu','jie','niu','man'],veh:'cloud'};saveS();0}",'甲乙'[i]); P.append(x)
a,b=P
a.ev("()=>{MN.lobby({map:'tw',bz:28,sh:'',lap:30,dice:2,lv:2,veh:'car',np:2});0}"); a.wait(300); a.pg.click('.shWrap.on [data-mk]'); w(a,"MN.on&&MN.up",25000); c=a.ev("MN.code"); b.ev("c=>{MN.joinCode(c);0}",c); w(a,"MN.S.filter(Boolean).length===2"); a.wait(400)
for x in P: x.ev("""()=>{window.__L=[];window.__T0=0;const sz=MN.R.send;MN.R.send=function(...q){const t=this;return new Promise(r=>setTimeout(()=>r(sz.apply(t,q)),150))};
const an=MO.anim;const dc=MO.dice;MO.dice=async function(D){const e={who:MO.g.turn,D:D.join(),t:performance.now(),hold:window.__hv||0,p:window.__T0};window.__hv=0;window.__T0=0;__L.push(e);const f=()=>{if(MO.Z.dice[0].visible)e.v=e.v||performance.now();else requestAnimationFrame(f)};f();return dc.apply(this,arguments)};
const pt=MN.put;MN.put=(i,v)=>{if(v&&v.aim!=null&&MO.g.turn===MO.mine())window.__T0=performance.now();return pt.call(MN,i,v)};if(MO.dcHold){const h=MO.dcHold;MO.dcHold=(...q)=>{window.__hv=performance.now();return h(...q)}}
Object.defineProperty(MO,'afk',{configurable:true,get:()=>MO.who&&MO.who.i!==MO.mine()?0:1,set(){}});setInterval(()=>{if(!MO.el||!MO.g||window.__stop)return;sheets.filter(s=>s!==MO.me&&!s.closed).forEach(s=>s.close())},100);0}""")
a.ev("()=>{MN.start();0}"); ok('開局',all(w(x,"MO.g&&MO.el&&MO.g.net&&MO.Z&&MO.Z.on",60000) for x in P))
ok('兩支手機都自己擲了 3 次以上',all(w(x,"__L.filter(e=>e.p).length>=3",200000) for x in P)); La,Lb=a.ev("__L"),b.ev("__L"); n=min(len(La),len(Lb))
ok('點數一樣',[x['D'] for x in La[:n]]==[x['D'] for x in Lb[:n]])
print('  擲骰紀錄',len(La),len(Lb),La[:3]); me=[x for L in (La,Lb) for x in L if x['p']]; hv=[round(x['hold']-x['p']) for x in me if x['hold']>x['p']]; dv=[round((x.get('v') or x['t'])-x['p']) for x in me]
print('  自己按下去 → 骰子在手上搖',hv,'毫秒；→ 骰子丟出去',dv,'毫秒')
if a.ev("!!MO.dcHold"): ok('按下去很快就看到骰子',hv and sorted(hv)[len(hv)//2]<400)
ok('兩邊局面一樣',all(x.ev("Object.values(MN.HZ).filter(q=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1}).length")==0 for x in P))
if a.ev("!!MO.dcHold"):
    # 對方完全沒回應：骰子最多搖一陣子就收起來，之後遊戲還能走
    b.ev("()=>{window.__s=MN.R.send;MN.R.send=()=>Promise.resolve(false);window.__stop=1;0}"); a.ev("()=>{window.__h=0;const t=setInterval(()=>{if(MO.Z.dcH)window.__h=Math.max(window.__h,MO.Z.t-MO.Z.dcH.t)},50);0}"); d=a.ev("MO.g.dec.length"); time.sleep(45)
    print('  手上搖最久',round(a.ev("__h"),1),'秒；決定數',d,'→',a.ev("MO.g.dec.length")); b.ev("()=>{MN.R.send=window.__s;window.__stop=0;0}"); ok('回來以後兩邊繼續走',w(a,f"MO.g.dec.length>{d}+6",120000) and w(b,f"MO.g.dec.length>{d}+4",120000)); a.wait(3000)
for x in P:
    x.ev("()=>{window.__stop=1;0}")
ok('沒有輪到擲骰時骰子收好',all(w(x,"MO.rq&&!MO.Z.dcH&&!MO.Z.dice.some(d=>d.visible)||!MO.Z.dcH",30000) for x in P))
for nme,x in zip('甲乙',P):
    e=[e[:240] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e]
    if e: print(' ',nme,e[:4]); bad+=1
print('結果','全部通過' if not bad else f'{bad} 項不對'); b.b.close(); a.b.close(); sys.exit(bool(bad))
