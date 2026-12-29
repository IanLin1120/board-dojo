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
FAST="""()=>{const no=async()=>{};MO.w=ms=>{const t=MO.tok;return new Promise((r,j)=>setTimeout(()=>MO.tok===t?r():j(MO.STOP),Math.min(6,ms*.01)))};for(const k of ['anim','banner','say','build','hop','jump','dice','fly','fx','fxA','boom','shake','launch','hit','show','float','coins','flash','rumble','vib','tileFx','doomFx','rideFx','relay','focus','home','mark','giftDraw','geoFx','draw','bar','save','hl','bubble','evBoard','gdPre','visit','disasterFx','dv','dvPad','catchUp'])if(MO[k])MO[k]=/^(banner|say|build|fx|fxA|boom|shake|float|coins|flash|rumble|vib|tileFx|relay|focus|home|mark|giftDraw|geoFx|draw|bar|save|hl|bubble)$/.test(k)?()=>{}:no;MO.descend=async()=>({nm:'神',ic:'',go:async()=>{}});const Z=MO.Z;MO.Z=null;const mt=MO.mount;MO.mount=async g=>{const p=mt(g);MO.Z=null;return p};0}"""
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
while time.time()-t0<60:
    a.wait(700); A=a.ev(FP); B=b.ev(FP)
    if A is None or B is None or A[0]>110: break
print('房主',A,'\n朋友',B,'秒',round(time.time()-t0)); ok('走了夠多步',A[0]>30,A[0]); ok('沒有不同步',A[4]==0 and B[4]==0 and B[3]==0,[A,B]); ok('公平亂數有在用',sum(A[2])>8,A[2])
same=a.ev("()=>{const Z=MN.HZ,me=myUid();return Object.values(Z).filter(q=>Object.keys(q).length>1).length}"); ok('指紋有互相比對',same>5,same)
D=a.ev("MO.g.dec"); E=b.ev("MO.g.dec"); n=min(len(D),len(E)); ok('決定清單一樣',D[:n]==E[:n]); ok('兩邊都沒有錯誤',not [x for x in a.err+b.err if 'GL Driver' not in x and 'willRead' not in x and 'KHR' not in x and 'dead.invalid' not in x],[x[:200] for x in (a.err+b.err) if 'GL Driver' not in x and 'willRead' not in x and 'KHR' not in x and 'dead.invalid' not in x][:4])
# ---- 假訊息
b.ev("()=>{window.__c=[];const c=console.info;console.info=(...x)=>{__c.push(x.join(' '));c(...x)};0}"); a.ev("()=>{window.__c=[];const c=console.info;console.info=(...x)=>{__c.push(x.join(' '));c(...x)};SEC.log=m=>{__c.push('擋下 '+m)};0}"); b.ev("()=>{SEC.log=m=>{__c.push('擋下 '+m)};0}")
C0=a.ev("JSON.stringify([MN.S.map(s=>s&&s.own),MO.g.P.map(p=>p.cash).length])")
b.ev("()=>{MN.send({t:'mo',i:0,own:myUid()});MN.send({t:'mg',g0:MO.g.g0,dec:[],S:MN.S});MN.send({t:'ml',S:MN.S,sz:3,o:MN.o,rv:MOD.RV});0}"); a.wait(800); ok('冒充房主被擋',a.ev("__c.filter(x=>/冒充房主/.test(x)).length")>=3,a.ev("__c")); ok('座位沒被搶',a.ev("JSON.stringify([MN.S.map(s=>s&&s.own),MO.g.P.map(p=>p.cash).length])")==C0)
# 朋友用別人的代碼說話
b.ev("()=>{MN.R.send({t:'mc',u:MN.hu,x:'我是房主'});0}"); a.wait(500); ok('冒充別人的代碼被擋',a.ev("__c.some(x=>/冒充/.test(x))") and not a.ev("MN.chat.some(m=>m.x==='我是房主')"))
# 聊天塞網頁標籤
b.ev("()=>{MN.send({t:'mc',x:'<img src=x onerror=window.__pw=1>'});0}"); ok('聊天標籤被洗掉',w(a,"MN.chat.some(m=>/＜img/.test(m.x))",5000) and not a.ev("!!window.__pw"))
b.ev("()=>{MN.send({t:'ma',a:'javascript:alert(1)',d:3});0}"); a.wait(400); ok('假語音被擋',not a.ev("MN.chat.some(m=>m.a)"))
# 沒有簽章的（舊程式或外掛直接連中繼站）
b.ev("()=>{const k=MN.R;(async()=>{const o={t:'mo',i:1,own:'x',u:MN.hu,f:'zzz'};})();0}")
# 替別人做決定：還沒輪到就先塞
r=a.ev("()=>{const n=MO.g.dec.length+3;MN.msg({t:'md',n,v:{aim:12,acc:1,nd:2},u:MN.S[1].u,k1:'x'});const L=MN.Q[n];const y=L&&L.some(x=>MN.may(0,x.u));delete MN.Q[n];return [!!L,y]}"); ok('朋友不能替房主擲骰',r==[True,False],r)
ok('不合規則的骰子和道具會被改掉',a.ev("()=>{const g=MO.g,p=g.P[1],v={aim:99,acc:7,nd:9};MOD.okAsk(g,p,v);const u={use:'remote',T:{n:99}};MOD.okAsk(g,p,u);return v.aim===0&&v.acc===1&&v.nd===g.o.dice&&u.use===undefined}"))
ok('連續完美會被調低',a.ev("()=>{const g=MO.g,p={...g.P[1],hot:0};let r;for(let i=0;i<7;i++){r={aim:7,acc:.995,nd:2};MOD.okAsk(g,p,r)}return r.acc===.5}"))
ok('不公平的開局會被擋',a.ev("()=>{const g=JSON.parse(MO.g.g0),y=MN.okG(g);g.P[0].cash+=5000;const n=MN.okG(g);g.P[0].cash-=5000;g.T.find(x=>x.t==='prop').own=0;return y&&!n&&!MN.okG(g)}"))
# 朋友偷改自己的錢 → 指紋不同 → 重新對齊
b.ev("()=>{MO.g.P[1].cash+=99999;0}"); ok('改自己的錢會被發現',w(b,"MN.rs>0",40000) or w(a,"Object.keys(MN.bad).length>0",3000)); ok('重新對齊後錢變回來',w(b,"MO.g&&MO.g.P[1].cash<900000&&!MN.ff&&MO.g.dec.length>10",60000)); 
for k in range(12):
    a.wait(1500); print('  ',k,a.ev("[MO.g.dec.length,!!MO.g.over,MN.bad]"),b.ev("[MO.g.dec.length,MN.ff&&MN.ff.length,!!MO.g.over,MN.W&&MN.W.i,sheets.length,MN.rs]"))
Z="(()=>{const L=Object.entries(MN.HZ).slice(-12);return L.map(([n,q])=>[n,new Set(Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1])).size,Object.keys(q).length])})()"
print(a.ev(Z)); print(b.ev(Z))
a.wait(9000); A=a.ev(FP); B=b.ev(FP); print('房主',A,'\n朋友',B); ok('對齊後繼續一樣',abs(A[0]-B[0])<4 and b.ev("MN.rs")<=1,[A,B])
print(sum(R),'/',len(R)); b.b.close(); a.close()
