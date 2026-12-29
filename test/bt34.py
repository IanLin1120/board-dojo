"""環遊地王線上掉線：電腦高手整回合接手（房主不會看到別人的擲骰畫面）、回來接著玩、房主掉線或離開換人當、回放一樣。bt34.py [情境]"""
import sys,re,time
MODE=(sys.argv+['1234'])[1]
from net import *
from h import serve
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
FAST=re.search(r'FAST="""(.*?)"""',open('pausenet.py').read(),re.S).group(1)
O="{map:'tw',bz:28,sh:'',lap:30,dice:2,lv:2,veh:'car',np:4}"
# 自動玩：只替「自己」按；如果跳出別人的擲骰或選項畫面就記下來
AUTO="""()=>{window.__o=[];Object.defineProperty(MO,'afk',{configurable:true,get:()=>MO.who&&MO.who.i!==MO.mine()?0:1,set(){}});setInterval(()=>{if(!MO.el||!MO.g)return;const q=MO.rq;if(q&&q.p.i!==MO.mine()&&!__o.includes(q.p.i))__o.push(q.p.i);if(window.__stop)return;if(q&&!MPZ.hold()){MO.rq=null;q.res({aim:0,acc:0})}sheets.filter(s=>s!==MO.me&&!s.closed).forEach(s=>{const t=(s.el&&s.el.textContent||'').slice(0,24);if(MO.g&&!__o.includes(t))__o.push(t);s.close()})},100);0}"""
DEAD="()=>{window.__s=MN.R.send;window.__m=MN.msg;const R=MN.R;R.send=()=>Promise.resolve(false);MN.msg=()=>{};window.__stop=1;0}"
ALIVE="()=>{MN.R.send=window.__s;MN.msg=window.__m;window.__stop=0;0}"
BAD="Object.values(MN.HZ).filter(q=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1}).length"
def room(n,urls=None):
    P=[]
    for i in range(n):
        u=(urls or {}).get(i); x=mk(P[0].p if P else None,**({'url':u} if u else {})); x.ev("n=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.gnd=false;S.fx=false;S.moO={map:'tw',bz:28,sh:'',lap:30,np:4,sr:1,cs:['wu','jie','niu','man'],veh:'cloud'};saveS();window.__t=[];const t0=toast;window.toast=(m,...r)=>{__t.push(String(m));return t0(m,...r)};0}",'甲乙丙丁'[i]); P.append(x)
    P[0].ev("()=>{MN.lobby(%s);0}"%O); P[0].wait(300); P[0].pg.click('.shWrap.on [data-mk]'); w(P[0],"MN.on&&MN.up",25000); c=P[0].ev("MN.code")
    for i in range(1,n): P[i].ev("c=>{MN.joinCode(c);0}",c); w(P[0],f"MN.S.filter(Boolean).length==={i+1}")
    for x in P: x.ev(FAST); x.ev(AUTO)
    P[0].wait(400); P[0].ev("()=>{MN.start();0}"); ok('開局',all(w(x,"MO.g&&MO.el&&MO.g.net",40000) for x in P)); ok('有在走',w(P[0],"MO.g.dec.length>14",60000)); return P,c
SLOW="()=>{const t0=MO.turn;MO.turn=async p=>{if(!MN.ff&&!MO.rp)await new Promise(r=>setTimeout(r,3000));return t0(p)};0}"
def errs(P):
    for n,x in zip('甲乙丙丁',P): 
        e=[e[:220] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e]
        if e: print(' ',n,e[:4])
def close(P):
    for x in P[1:]: x.b.close()
    P[0].b.close()
def sync(P): 
    N=[x.ev("MO.g.dec.length") for x in P]; m=min(N); return all(x.ev(BAD)==0 for x in P),[[x.ev(BAD),x.ev("MN.rs"),x.ev("MO.g.dec.length")] for x in P]
def go(x,n,t=90000): d=x.ev("MO.g.dec.length"); return w(x,f"MO.g.dec.length>{d+n}",t)
REC="()=>{window.__rec={g0:MO.g.g0,dec:MO.g.dec.slice(),pz:MO.g.pzL};return MO.g.dec.length}"
if '1' in MODE:
    print('== 好友掉線（三支手機＋一位電腦）'); P,c=room(3); a,b,d=P
    b.ev(DEAD); t0=time.time(); ok('房主知道他掉線',w(a,"MN.S[1].own===myUid()",60000),round(time.time()-t0)); ok('整回合交給電腦高手',w(a,"MO.g.P[1].bt===1",60000) and w(d,"MO.g.P[1].bt===1",30000)); k=a.ev("MO.g.dec.length"); c0=a.ev("JSON.stringify([MO.g.T.filter(x=>x.own===1).length,MO.g.P[1].tn])"); ok('大家繼續玩',go(a,40)); print('  掉線那位的地、回合數',c0,'→',a.ev("JSON.stringify([MO.g.T.filter(x=>x.own===1).length,MO.g.P[1].tn])"),'道具',a.ev("MO.g.P[1].items"))
    ok('房主沒有看到別人的擲骰或選項',a.ev("__o")==[],a.ev("__o")); ok('其他人也沒有',d.ev("__o")==[],d.ev("__o")); s=sync([a,d]); ok('兩邊沒有不同步',s[0],s[1]); a.pg.screenshot(path='/tmp/v34/bt1.png')
    [x.ev(SLOW) for x in P]; b.ev(ALIVE); ok('他回來後追上',w(b,f"!MN.ff&&MO.g.dec.length>{k+30}",90000),b.ev("[MO.g.dec.length,__t.slice(-3)]")); ok('輪到他時換回他自己玩',w(a,"!MN.S[1].own&&!MO.g.P[1].bt",120000) and w(b,"!MO.g.P[1].bt",30000),a.ev("[MN.S[1],MO.g.P[1].bt]")); ok('三個人一起往下走',go(a,12)); a.wait(1500); s=sync(P); ok('沒有不同步',s[0],s[1]); ok('到最後都沒有替別人按過',[x.ev("__o") for x in P]==[[],[],[]],[x.ev("__o") for x in P])
    n=a.ev(REC); f=a.ev("FAIR.sum(MO.g)")
    for x in P: x.ev("()=>{window.__stop=1;MO.close();MN.leave();0}")
    a.wait(600); a.ev("()=>{MO.replay(__rec);0}"); ok('回放：同一步換成電腦、同一步換回來',w(a,f"MO.g&&MO.g.dec.length>={n}-1||!MO.rp",420000) and a.ev("MO.g.log.filter(x=>/掉線了|回來了/.test(x.t)).length")>=2,a.ev("MO.g.log.filter(x=>/掉線了|回來了/.test(x.t)).map(x=>x.t)")); print("  回放走到",a.ev("[MO.g&&MO.g.dec.length,!!MO.rp]"),n); errs(P); close(P)
if '2' in MODE:
    print('== 房主掉線、又回來'); P,c=room(3); a,b,d=P
    a.ev(DEAD); t0=time.time(); ok('乙接手當房主',w(b,"MN.host",70000),round(time.time()-t0)); ok('丙認得新房主',w(d,"MN.hu===MN.S[1].u",15000),d.ev("__t.slice(-3)")); ok('原房主的位子由電腦高手玩',w(b,"MO.g.P[0].bt===1",60000) and w(d,"MO.g.P[0].bt===1",30000)); ok('遊戲繼續',go(b,30)); s=sync([b,d]); ok('沒有不同步',s[0],s[1]); ok('沒有替別人按',[b.ev("__o"),d.ev("__o")]==[[],[]])
    [x.ev(SLOW) for x in P]; a.ev(ALIVE); ok('原房主回來變成一般玩家',w(a,"!MN.host&&MN.hu===MN.S[1].u",30000),a.ev("[MN.host,__t.slice(-3)]")); ok('追上進度',w(a,"!MN.ff",40000)); ok('換回他自己玩',w(b,"!MN.S[0].own&&!MO.g.P[0].bt",120000),b.ev("[MN.S[0],MO.g.P[0].bt]")); ok('三個人一起往下走',go(a,12)); a.wait(1500); s=sync(P); ok('沒有不同步',s[0],s[1])
    # 新房主也能處理別人掉線
    d.ev(DEAD); ok('新房主也會讓電腦接手掉線的人',w(b,"MN.S[2].own===myUid()",60000) and w(b,"MO.g.P[2].bt===1",60000) and w(a,"MO.g.P[2].bt===1",30000)); ok('繼續',go(a,8)); s=sync([a,b]); ok('沒有不同步',s[0],s[1]); print('  替別人按',[x.ev("__o") for x in P]); errs(P); close(P)
if '3' in MODE:
    print('== 兩個人玩，房主直接離開'); P,c=room(2); a,b=P
    [x.ev(SLOW) for x in P]; a.ev("()=>{window.__stop=1;MO.close();MN.leave();0}"); t0=time.time(); ok('馬上換我當房主',w(b,"MN.host",15000),[round(time.time()-t0,1),b.ev("__t.slice(-2)")]); ok('他的位子由電腦高手玩，繼續',w(b,"MO.g.P[0].bt===1",60000) and go(b,12)); ok('沒有替別人按',b.ev("__o")==[],b.ev("__o"))
    a.ev("c=>{window.__stop=0;INV.go(INV.url(c,'mo'));0}",c); ok('他再點連結可以回來',w(a,"MO.g&&MO.el&&MN.st&&!MN.ff&&MO.mine()===0",60000),a.ev("__t.slice(-3)")); ok('換回他自己玩',w(b,"!MN.S[0].own&&!MO.g.P[0].bt",120000),b.ev("[MN.S[0],MO.g.P[0].bt]")); ok('一起往下走',go(b,10)); b.wait(1200); s=sync(P); ok('沒有不同步',s[0],s[1]); errs(P); close(P)
if '4' in MODE:
    print('== 房間裡有 v3.33 的手機'); p=serve('/tmp/v34/old333'); P,c=room(3,{2:f'http://127.0.0.1:{p}/index.html'}); a,b,d=P
    b.ev(DEAD); ok('房主知道他掉線',w(a,"MN.S[1].own===myUid()",60000)); ok('繼續玩（用舊的方式代打）',go(a,24)); ok('房主沒有看到別人的畫面',a.ev("__o")==[],a.ev("__o")); s=sync([a,d]); ok('沒有不同步',s[0],s[1]); errs(P); close(P)
print('問題',bad)
