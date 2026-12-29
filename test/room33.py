"""環遊地王線上房：好友用各種方法進房，都不可以看到「已滿」。房號（環遊地王頁、大廳）、連結、打完一局再邀請、對局中途離開再回來。room33.py"""
from net import *
import re,sys
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=15000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(); b=mk(a.p); c=mk(a.p)
for x,n in ((a,'因因'),(b,'小美'),(c,'阿財')): x.ev("n=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.moO={map:'tw',bz:28,sh:'',lap:40,np:4,sr:1,cs:['wu','jie','niu','man'],veh:'cloud'};saveS();window.__t=[];const t0=toast;window.toast=(m,...r)=>{__t.push(String(m));return t0(m,...r)}}",n)
O="{map:'tw',bz:28,lap:40,dice:2,veh:'car',np:4}"
def host(): a.ev("()=>{sheets.slice().forEach(s=>s.close());MN.lobby(%s);0}"%O); a.wait(300); a.pg.click('.shWrap.on [data-mk]'); w(a,"MN.on&&MN.up",25000); a.wait(400); return a.ev("MN.code")
def seats(): return a.ev("MN.S.map(s=>s&&s.n)")
def out(x): x.ev("()=>{if(MO.el)MO.close();if(MN.on)MN.leave();if(NET.R)NET.leave();sheets.slice().forEach(s=>s.close());__t.length=0;0}"); x.wait(700)
code=host(); a.pg.screenshot(path='/tmp/v33/room0.png'); ok('剛開房只有房主',a.ev("MN.S.filter(Boolean).length")==1,seats())
# 1 環遊地王頁輸入房號
b.ev("()=>{MN.lobby(%s);0}"%O); b.wait(300); b.pg.fill('#mnC',code); b.pg.click('.shWrap.on [data-jn]'); ok('輸入房號進得來',w(a,"MN.S.filter(Boolean).length===2"),[seats(),b.ev("__t")])
# 2 大廳的「房號」
c.ev("code=>{INV.go(code);0}",code); ok('大廳輸入房號進得來',w(a,"MN.S.filter(Boolean).length===3"),[seats(),c.ev("__t"),c.ev("sheets.map(s=>(s.el.querySelector('.shTitle')||{}).textContent)")]); a.wait(400); a.pg.screenshot(path='/tmp/v33/room1.png')
out(c); w(a,"MN.S.filter(Boolean).length===2",5000); c.ev("code=>{INV.go(INV.url(code,'mo'));0}",code); ok('點連結進得來',w(a,"MN.S.filter(Boolean).length===3"),[seats(),c.ev("__t")]); out(c); w(a,"MN.S.filter(Boolean).length===2",5000)
# 3 開始：缺的由電腦補
a.ev("()=>{MN.start();0}"); ok('兩位真人開始，缺的電腦補',w(a,"MO.g&&MO.el&&MO.Z",30000) and a.ev("MO.g.P.length")==4,a.ev("MO.g&&MO.g.hs")); w(b,"MO.g&&MO.el",30000)
# 4 已經開始，第三個朋友才來：接手一個電腦，三台手機要一模一樣
FAST=re.search(r'FAST="""(.*?)"""',open('pausenet.py').read(),re.S).group(1)
for x in (a,b): x.ev(FAST); x.ev("()=>{setInterval(()=>{if(window.__stop)return;MO.afk=1;if(MO.rq&&!MPZ.hold()){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},120);0}")
ok('有在走',w(a,"MO.g.dec.length>8",40000)); c.ev(FAST); a.ev("()=>{window.__stop=1;MO.afk=0;0}"); w(a,"!!MO.rq&&MO.rq.p.i===0",40000); a.wait(500)
c.ev("code=>{INV.go(INV.url(code,'mo'));0}",code); ok('開局後才來：先看到等待畫面',w(c,"!!MN.wt",8000),c.ev("__t")); c.wait(400); c.pg.screenshot(path='/tmp/v33/room3.png'); print('  房主看到',a.ev("__t.slice(-1)")); ok('輪到房主之前不會換人',a.ev("MO.g.hs.filter(Boolean).length")==2)
a.ev("()=>{window.__stop=0;0}"); c.ev("()=>{setInterval(()=>{MO.afk=1;if(MO.rq&&!MPZ.hold()){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},120);0}")
ok('進到對局',w(c,"MO.g&&MO.el&&MN.st&&!MN.ff",40000),c.ev("__t")); ok('三台都知道他接手電腦',w(a,"MO.g.hs.filter(Boolean).length===3") and w(b,"MO.g.hs.filter(Boolean).length===3") and w(c,"MO.g.hs.filter(Boolean).length===3"),[x.ev("MO.g.hs") for x in (a,b,c)])
print('  名字',[x.ev("MO.g.P.map((p,i)=>MO.cn(i))") for x in (a,b,c)],'我是',c.ev("MO.mine()")); ok('不再由電腦代打',w(a,"MN.S.every(s=>!s||!s.own)",60000),a.ev("MN.S")); 
BAD="Object.values(MN.HZ).filter(q=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1}).length"
n=a.ev("MO.g.dec.length"); ok('三個人一起往下走',w(a,f"MO.g.dec.length>{n+45}",90000),a.ev("MO.g.dec.length")); a.wait(1500); ok('三台沒有不同步',[x.ev(BAD) for x in (a,b,c)]==[0,0,0] and b.ev("MN.rs")==0 and c.ev("MN.rs")==0,[[x.ev(BAD),x.ev("MN.rs")] for x in (a,b,c)]); print('  對過幾次',a.ev("Object.values(MN.HZ).filter(q=>Object.keys(q).length>2).length"))
ok('他真的有自己做決定',c.ev("MO.g.log.length")>0 and a.ev("(()=>{const i=MO.g.dec.findIndex(d=>d&&d.jn);return i>=0&&MO.g.dec.length-i})()")>20)
c.pg.screenshot(path='/tmp/v33/room4.png')
LOG="()=>{if(window.__lg)return 0;window.__lg=[];const pt=MN.put;MN.put=(i,v)=>{__lg.push(['put',i,JSON.stringify(v),Date.now()%1e6]);return pt.call(MN,i,v)};const mg=MN.msg;MN.msg=o=>{if(o&&/^(md|mb|mo|mx|mg|mq)$/.test(o.t))__lg.push([o.t,o.n==null?o.i:o.n,JSON.stringify(o.v===undefined?o.own:o.v),String(o.u).slice(0,3),Date.now()%1e6]);return mg.call(MN,o)};return 0}"
# 之後用接近真實的回合速度（測試快轉時，回來的人永遠追不上）
for x in (a,b,c): x.ev("()=>{const t0=MO.turn;MO.turn=async p=>{if(!MN.ff&&!MO.rp)await new Promise(r=>setTimeout(r,2500));return t0(p)};0}")
for x in (a,b,c): x.ev(LOG)
# 5 小美按離開：位子馬上由電腦接手，另一位朋友可以坐進來（電腦先滿）
b.ev("()=>{MO.close();MN.leave();0}"); ok('離開馬上由電腦接手',w(a,"MN.S[1].own&&MN.S[1].lf",4000),a.ev("MN.S[1]")); b.wait(700); b.ev("code=>{INV.go(INV.url(code,'mo'));0}",code); ok('離開的人點連結能回到原位',w(b,"MO.g&&MO.el&&MN.st&&!MN.ff&&MO.mine()===1",60000),b.ev("[__t.slice(-3),MO.mine()]")); ok('他回來就換他玩',w(a,"!MN.S[1].own&&!MN.S[1].lf",60000),a.ev("MN.S[1]"))
n=a.ev("MO.g.dec.length"); ok('還能一起往下走',w(a,f"MO.g.dec.length>{n+10}",90000)); a.wait(1000); ok('沒有不同步',[x.ev(BAD) for x in (a,b,c)]==[0,0,0],[x.ev(BAD) for x in (a,b,c)])
if '-d' in sys.argv or bad:
    D=[x.ev("MO.g.dec.map(v=>JSON.stringify(v))") for x in (a,b,c)]; m=min(map(len,D)); f=[i for i in range(m) if len({d[i] for d in D})>1]; print('  決定不同的地方',f[:6],[[d[i] for d in D] for i in f[:3]],'不同步的時間點',a.ev("Object.entries(MN.HZ).filter(([n,q])=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1})"),[x.ev("[MN.rs,MO.g.dec.length,myUid().slice(0,3)]") for x in (a,b,c)])
    L=[int(k) for k in a.ev("Object.entries(MN.HZ).filter(([n,q])=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1}).map(x=>x[0])")]
    for nme,x in zip('abc',(a,b,c)): print('  ',nme,[q for q in x.ev("__lg") if q[0]!='md' and q[0]!='put' or L and L[0]-6<=q[1]<=L[0]+3][:40])
# 6 回放也要在同一步換人
a.ev("()=>{window.__fa=FAIR.sum(MO.g);0}"); rec=a.ev("()=>{window.__rec={g0:MO.g.g0,dec:MO.g.dec.slice(),pz:MO.g.pzL};window.__n=MO.g.dec.length;return 1}"); 
for x in (b,c,a): x.ev("()=>{MO.close();MN.leave();0}")
a.wait(800); a.ev("()=>{const f=MN.fp;window.__rr={};MO.replay(__rec);0}"); ok('回放有換人',w(a,"MO.g&&MO.rp&&MO.g.hs.filter(Boolean).length===3",60000) or a.ev("MO.g.hs.filter(Boolean).length")==3); ok('回放走到最後都對得上',w(a,"!MO.rp||MO.g.dec.length>=__n-1",90000),[a.ev("MO.g.dec.length"),a.ev("__n")])
a.ev("()=>{MO.rp=null;MO.close();0}")
for n,x in (('a',a),('b',b),('c',c)): print(n,[e[:200] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e][:4])
print('問題',bad)
