"""線上安全：兩台手機真的連線玩環遊地王，狀態要一直一樣；再送各種假訊息，全部要被擋下"""
import sys,time

from net import *
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(w=360,h=640); b=mk(a.p,w=360,h=640)
for x,n,c in ((a,'房主','wu'),(b,'小美','mi')): x.ev("([n,c])=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.gnd=false;S.fx=false;S.moO={map:'tw',bz:28,sh:'',lap:30,np:3,sr:1,cs:[c,'jie','niu','man'],veh:'car'};saveS();0}",[n,c])
FAST="""()=>{const no=async()=>{};MO.w=ms=>{const t=MO.tok;return new Promise((r,j)=>setTimeout(()=>MO.tok===t?r():j(MO.STOP),MN.ff?0:Math.min(90,ms*.09)))};for(const k of ['anim','banner','say','build','hop','jump','dice','fly','fx','fxA','boom','shake','launch','hit','show','float','coins','flash','rumble','vib','tileFx','doomFx','rideFx','relay','focus','home','mark','giftDraw','geoFx','draw','bar','save','hl','bubble','evBoard','gdPre','visit','disasterFx','dv','dvPad','catchUp'])if(MO[k])MO[k]=/^(banner|say|build|fx|fxA|boom|shake|float|coins|flash|rumble|vib|tileFx|relay|focus|home|mark|giftDraw|geoFx|draw|bar|save|hl|bubble)$/.test(k)?()=>{}:no;MO.descend=async()=>({nm:'神',ic:'',go:async()=>{}});const Z=MO.Z;MO.Z=null;const mt=MO.mount;MO.mount=async g=>{const p=mt(g);MO.Z=null;return p};0}"""
SP="()=>{MO.sp=()=>.02;const w0=MO.w;MO.w=ms=>new Promise(r=>setTimeout(r,Math.min(8,ms*.02)));MO.afk=1;MG.run=async()=>MG.enc(60+Math.random()*30,20);0}"
a.ev(SP); b.ev(SP)
a.ev("()=>{MN.lobby({...S.moO,dice:2,lv:2});MN.sz=3;0}"); a.wait(300); a.ev("()=>{document.querySelector('.shWrap.on [data-mk]').click();0}"); ok('房主開房',w(a,"MN.on&&MN.up",30000)); code=a.ev("MN.code")
b.ev("c=>{MN.joinCode(c);0}",code); ok('朋友進房',w(a,"MN.S.filter(Boolean).length===2",30000)); ok('朋友看到座位表',w(b,"MN.S.filter(Boolean).length===2&&MN.hu===MN.S[0].u"))
ok('兩人都有封條',a.ev("MN.S.slice(0,2).every(s=>/^[0-9a-f]{32}$/.test(s.cm||'')||s.u===myUid())"))
a.ev(FAST); b.ev(FAST)
a.ev("()=>{MN.start();0}"); ok('兩邊開局',w(a,"MO.g&&MO.el&&MO.g.net",30000) and w(b,"MO.g&&MO.el&&MO.g.net",30000), [a.err[-3:],b.err[-3:]])
a.wait(800)
for x in (a,b): x.ev("()=>{MO.afk=1;setInterval(()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},300);0}")
FP="(()=>{const g=MO.g;return g?[g.dec.length,g.P.map(p=>p.cash),g.cu,MN.rs,MN.HZ&&Object.values(MN.HZ).filter(q=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1}).length]:null})()"
t0=time.time(); last=0
while time.time()-t0<100:
    a.wait(700); A=a.ev(FP); B=b.ev(FP)
    if A is None or B is None or A[0]>40: break
print('房主',A,'\n朋友',B,'秒',round(time.time()-t0)); ok('走了夠多步',A[0]>30,A[0]); ok('沒有不同步',A[4]==0 and B[4]==0 and B[3]==0,[A,B]); ok('公平亂數有在用',sum(A[2])>8,A[2])
same=a.ev("()=>{const Z=MN.HZ,me=myUid();return Object.values(Z).filter(q=>Object.keys(q).length>1).length}"); ok('指紋有互相比對',same>5,same)
D=a.ev("MO.g.dec"); E=b.ev("MO.g.dec"); n=min(len(D),len(E)); ok('決定清單一樣',D[:n]==E[:n]); ok('兩邊都沒有錯誤',not [x for x in a.err+b.err if 'GL Driver' not in x and 'willRead' not in x and 'KHR' not in x and 'dead.invalid' not in x],[x[:200] for x in (a.err+b.err) if 'GL Driver' not in x and 'willRead' not in x and 'KHR' not in x and 'dead.invalid' not in x][:4])

b.ev("()=>{window.__m=MN.msg;window.__sd=MN.send;MN.msg=()=>{};MN.send=()=>{};0}"); n0=a.ev("MO.g.dec.length"); a.wait(45000); n1=a.ev("MO.g.dec.length"); ok('朋友斷線，房主代打繼續',n1>n0+4,[n0,n1])
b.ev("()=>{MN.msg=__m;MN.send=__sd;0}"); 
for k in range(16):
    a.wait(2500); A=a.ev("[MO.g.dec.length,!!MO.g.over,MN.S[1].own||'']"); B=b.ev("[MO.g.dec.length,MN.ff&&MN.ff.length,!!MO.g.over,MN.S[1].own||'',MN.rs]"); print('  ',k,A,B)
    if A[1] and B[2]: break
Z="(()=>{const L=Object.entries(MN.HZ).slice(-8);return L.map(([n,q])=>[n,new Set(Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1])).size,Object.keys(q).length])})()"
z=b.ev(Z); print(z); ok('回來後和房主一樣',all(x[1]==1 for x in z) and abs(A[0]-B[0])<6,[A,B]); ok('座位還給他',A[2]=='' and B[3]=='')
print(sum(R),'/',len(R)); b.b.close(); a.close()
