"""環遊地王暫停（線上）：兩台手機一起停、一起繼續、補償在同一個時間點發、不會不同步；暫停的人斷線；回放結果一樣"""
import sys,time
MODE=(sys.argv+['12'])[1]
from net import *
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(w=360,h=640); b=mk(a.p,w=360,h=640)
for x,n,c in ((a,'房主','wu'),(b,'小美','mi')): x.ev("([n,c])=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.gnd=false;S.fx=false;S.moO={map:'tw',bz:28,sh:'',lap:30,np:3,sr:1,cs:[c,'jie','niu','man'],veh:'car'};saveS();0}",[n,c])
FAST="""()=>{const no=async()=>{};MO.w=async ms=>{const t=MO.tok;await new Promise((r,j)=>setTimeout(()=>MO.tok===t?r():j(MO.STOP),Math.min(6,ms*.01)));while(MPZ.hold())await new Promise(r=>setTimeout(r,50));if(MO.tok!==t)throw MO.STOP};for(const k of ['anim','say','build','hop','jump','dice','fly','fx','fxA','boom','shake','launch','hit','show','float','coins','flash','rumble','vib','tileFx','doomFx','rideFx','relay','focus','home','mark','giftDraw','geoFx','save','hl','bubble','evBoard','gdPre','visit','disasterFx','dv','dvPad','catchUp'])if(MO[k])MO[k]=/^(say|build|fx|fxA|boom|shake|float|coins|flash|rumble|vib|tileFx|relay|focus|home|mark|giftDraw|geoFx|save|hl|bubble)$/.test(k)?()=>{}:no;MO.descend=async()=>({nm:'神',ic:'',go:async()=>{}});const mt=MO.mount;MO.mount=async g=>{const p=mt(g);MO.Z=null;return p};MO.sp=()=>.02;MG.run=async()=>MG.enc(60+Math.random()*30,20);0}"""
a.ev("()=>{MN.lobby({...S.moO,dice:2,lv:2});MN.sz=3;0}"); a.wait(300); a.ev("()=>{document.querySelector('.shWrap.on [data-mk]').click();0}"); ok('開房',w(a,"MN.on&&MN.up",30000)); b.ev("c=>{MN.joinCode(c);0}",a.ev("MN.code")); ok('進房',w(a,"MN.S.filter(Boolean).length===2",30000)); w(b,"MN.S.filter(Boolean).length===2&&MN.hu===MN.S[0].u")
a.ev(FAST); b.ev(FAST); a.ev("()=>{window.__fp={};const f=MN.fp;MN.fp=()=>{const g=MO.g;if(g&&!MO.rp)__fp[g.dec.length]=FAIR.sum(g);else if(g)(window.__rp=window.__rp||{})[g.dec.length]=FAIR.sum(g);return f()};0}"); a.ev("()=>{MN.start();0}"); ok('兩邊開局',w(a,"MO.g&&MO.el&&MO.g.net",30000) and w(b,"MO.g&&MO.el&&MO.g.net",30000)); a.wait(600)
for x in (a,b): x.ev("()=>{window.__h=0;setInterval(()=>{if(window.__h){sheets.filter(s=>s!==MO.me&&!s.closed).forEach(s=>s.close());return}MO.afk=1;if(MO.rq&&!MPZ.hold()){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},120);0}")
bad="MN.HZ?Object.values(MN.HZ).filter(q=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1}).length:0"
L="MO.g.log.filter(x=>/補償/.test(x.t)).map(x=>x.t)"
ok('有在走',w(a,"MO.g.dec.length>12",40000))
if '1' in MODE:
  # 1. 朋友在別人的回合暫停
  b.ev("()=>{MPZ.go(60);0}"); ok('房主也停住',w(a,"MPZ.hold()&&!!document.querySelector('.hldO')",5000)); a.wait(900); k=[a.ev("MO.g.tk+'/'+MO.g.dec.length"),b.ev("MO.g.tk+'/'+MO.g.dec.length")]; a.wait(3000); ok('時間真的停了',k==[a.ev("MO.g.tk+'/'+MO.g.dec.length"),b.ev("MO.g.tk+'/'+MO.g.dec.length")],k); a.shot('pn_other'); ok('兩邊看到誰在暫停',a.ev("document.querySelector('.hldO').textContent"),a.ev("document.querySelector('.hldO').textContent"))
  b.ev("()=>{MPZ.back(MO.mine());0}"); ok('兩邊都繼續',w(a,"!MPZ.on()",5000) and w(b,"!MPZ.on()",5000)); ok('兩邊都發了補償',w(a,"MO.g.P[1].pzU",15000) and w(b,"MO.g.P[1].pzU",15000),a.ev(L)); n=a.ev("MO.g.dec.length"); ok('繼續走',w(a,f"MO.g.dec.length>{n+14}",40000)); a.wait(300)
  ok('補償內容一樣',a.ev(L)==b.ev(L) and len(a.ev(L))==2,[a.ev("JSON.stringify(MO.g.pzL)"),b.ev("JSON.stringify(MO.g.pzL)")]); ok('沒有不同步',a.ev(bad)==0 and b.ev(bad)==0 and b.ev("MN.rs")==0,[a.ev(bad),b.ev(bad)])
  ok('不能再暫停第二次',b.ev("MPZ.why()")!='',b.ev("MPZ.why()"))
  # 2. 房主輪到自己時暫停
  a.ev("()=>{window.__h=1;MO.afk=0;0}"); ok('輪到房主',w(a,"MO.rq&&MO.rq.p.i===0",40000)); a.ev("()=>{MPZ.go(30);0}"); ok('朋友也停住',w(b,"MPZ.hold()",5000)); a.wait(700); a.ev("()=>{MPZ.back(0);0}"); ok('馬上發補償',w(a,"MO.g.P[0].pzU",5000) and w(b,"MO.g.P[0].pzU",8000)); ok('還是輪到房主',w(a,"!!MO.rq&&MO.rq.p.i===0",8000)); a.ev("()=>{window.__h=0;0}"); n=a.ev("MO.g.dec.length"); ok('繼續走',w(a,f"MO.g.dec.length>{n+14}",40000)); a.wait(300); ok('沒有不同步',a.ev(bad)==0 and b.ev(bad)==0 and b.ev("MN.rs")==0,[a.ev(bad),b.ev(bad)]); ok('紀錄一樣',a.ev(L)==b.ev(L) and len(a.ev(L))==4)
else:
  # 3. 暫停的人手機睡著：時間到房主幫大家繼續
  b.ev("()=>{MPZ.go(30);window.__s=MN.send;MN.send=()=>{};window.__t=MPZ.tick;clearInterval(MPZ.ti);0}"); ok('房主停住',w(a,"MPZ.hold()",5000)); t0=time.time(); ok('時間到＋幾秒，房主先繼續',w(a,"!MPZ.on()",45000),round(time.time()-t0,1)); ok('房主有發補償',w(a,"MO.g.P[1].pzU",15000))
  b.ev("()=>{MN.send=window.__s;MPZ.ti=setInterval(MPZ.tick,200);0}"); ok('睡醒的人回來跟上',w(b,"!MPZ.on()&&MO.g.P[1].pzU&&!MN.ff",30000)); a.wait(6000); A=a.ev("[MO.g.dec.length,MO.g.P.map(p=>p.cash)]"); w(b,f"MO.g.dec.length>={A[0]}",20000); n=a.ev("MO.g.dec.length"); ok('之後還能一起走',w(a,f"MO.g.dec.length>{n+10}",60000) and w(b,f"MO.g.dec.length>{n+8}",30000))
# 4. 回放
rec=a.ev("()=>{const g=MO.g;return{g0:g.g0,dec:g.dec.slice(),pz:g.pzL}}"); print('  pz',rec['pz'],'決定',len(rec['dec']))
a.ev("()=>{MO.close();MN.leave();0}"); a.wait(500); a.ev("r=>{window.__end=0;const d=MO.rpDone;MO.rpDone=function(){window.__end=1;return d&&d.apply(this,arguments)};MO.replay(r);0}",rec); w(a,"!!MO.rp&&!!MO.Z",40000); w(a,"window.__end===1||!MO.rp",90000); C=a.ev("(()=>{const K=Object.keys(window.__rp||{}).filter(k=>__fp[k]);return[K.length,K.filter(k=>__fp[k]!==__rp[k]).length]})()"); ok('回放每一步都跟當時一樣',C[0]>10 and C[1]==0,C)
ok('沒有錯誤',not [x for x in a.err+b.err if 'GL Driver' not in x and 'willRead' not in x and 'KHR' not in x and 'dead.invalid' not in x],[x[:200] for x in (a.err+b.err) if 'GL Driver' not in x and 'willRead' not in x and 'KHR' not in x and 'dead.invalid' not in x][:4])
print('通過',sum(R),'/',len(R)); a.close()
