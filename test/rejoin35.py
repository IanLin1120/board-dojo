"""環遊地王線上：好友一直離開再回來，會不會卡住不動（全部的人都在等）。rejoin35.py [次數]；DIST=舊版資料夾 可比較"""
import sys,re,time,logging
logging.disable(50)
from net import *
N=int((sys.argv+['8'])[1]) if len(sys.argv)>1 else 8; bad=0
def w(x,j,t=15000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(); b=mk(a.p); c=mk(a.p); P=(a,b,c)
for x,n in ((a,'甲'),(b,'乙'),(c,'丙')): x.ev("n=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.moO={map:'tw',bz:28,sh:'',lap:60,np:4,sr:1,cs:['wu','jie','niu','man'],veh:'cloud'};saveS();window.__t=[];const t0=toast;window.toast=(m,...r)=>{__t.push(String(m));return t0(m,...r)}}",n)
a.ev("()=>{MN.lobby({map:'tw',bz:28,lap:60,dice:2,veh:'car',np:4});0}"); a.wait(300); a.pg.click('.shWrap.on [data-mk]'); w(a,"MN.on&&MN.up",25000); code=a.ev("MN.code")
for i,x in ((1,b),(2,c)): x.ev("c=>{MN.joinCode(c);0}",code); w(a,f"MN.S.filter(Boolean).length==={i+1}")
FAST=re.search(r'FAST="""(.*?)"""',open('pausenet.py').read(),re.S).group(1)
for x in P: x.ev(FAST); x.ev("()=>{setInterval(()=>{MO.afk=1;if(MO.rq&&!MPZ.hold()){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}},120);0}"); x.ev("()=>{const t0=MO.turn;MO.turn=async p=>{if(!MN.ff&&!MO.rp)await new Promise(r=>setTimeout(r,1200));return t0(p)};const b0=MO.pay;MOD.START=9e9;0}")
for q in P: q.ev("()=>{window.__st={};const ds=g=>{let s=g.rs+'|'+g.turn;g.P.forEach(p=>{s+=`|${p.cash},${p.pos},${p.out?1:0},${p.items.join('.')},${p.skip||0},bt${p.bt||0},id${p.id},L${p.laps},fx${JSON.stringify(p.fx)}`});g.T.forEach(x=>{if(x.own!=null)s+=`|T${x.i}:${x.own},${x.lv||0}`});s+='|gf'+JSON.stringify(g.gf||0)+'|mk'+JSON.stringify(g.marks||0)+'|tk'+g.tk+'|ev'+g.evt+'|hs'+JSON.stringify(g.hs);return s};const d0=MO.dec;MO.dec=function(...a){const g=MO.g;if(g&&g.net)__st[g.dec.length]=[ds(g),MN.ff?1:0,g.dec.length&&JSON.stringify(g.dec[g.dec.length-1]).slice(0,40),(new Error).stack.split('\\n').slice(2,8).map(z=>(z.match(/at (?:async )?([^ ]+)/)||[])[1]).join('<')];return d0.apply(this,a)};0}")
CMP='''def cmpst():
    S=[q.ev("__st") for q in P]
    for j in (1,2):
        K=sorted(set(S[0])&set(S[j]),key=int); f=[k for k in K if S[0][k][0]!=S[j][k][0]]
        if f:
            k=f[0]; A=S[0][k][0].split('|'); B=S[j][k][0].split('|'); print('   最早不同：第',k,'步（前一步',S[0][k][2],'）誰：','甲乙丙'[j],'快轉中' if S[j][k][1] else '即時',[(x,y) for x,y in zip(A,B) if x!=y][:6],'\\n     ',S[0][k][3],'\\n     ',S[j][k][3])
'''
exec(CMP)
a.ev("()=>{MN.start();0}"); print('開局',all(w(x,"MO.g&&MO.el&&MO.g.net",30000) for x in P))
ST="()=>JSON.stringify({dec:MO.g&&MO.g.dec.length,over:MO.g&&MO.g.over,W:MN.W&&{i:MN.W.i,p:MN.W.p.i,old:Math.round((Date.now()-MN.W.t0)/1000),tm:!!MN.W.tm},who:MO.who&&MO.who.i,turn:MO.g&&MO.g.turn,ff:MN.ff&&MN.ff.length,Q:Object.keys(MN.Q),own:MN.S.map(s=>s&&[s.own||'',s.lf||0,s.kk||0]),me:myUid(),mine:MO.mine(),hu:MN.hu,host:MN.host,rq:!!MO.rq,lp:MN.lp,wz:MN.wz,ev:!!MO.evOn,mv:MN.mv&&Object.keys(MN.mv),bt:MO.g&&MO.g.P.map(p=>p.bt||0),out:MO.g&&MO.g.P.map(p=>p.out?1:0),sh:sheets.length,hold:MPZ.hold(),on:MN.R&&MN.R.on(),st:MN.st,last:MO.g&&JSON.stringify(MO.g.dec.slice(-4)),t:__t.slice(-3)})"
seen=0
BAD="Object.values(MN.HZ).filter(q=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1}).length"
HZB="Object.entries(MN.HZ).filter(([n,q])=>{const v=Object.entries(q).filter(([k])=>k!=='r'&&k[0]!=='w').map(x=>x[1]);return v.length>1&&new Set(v).size>1})"
for q in P: q.ev("()=>{window.__lg=[];const pt=MN.put;MN.put=(i,v)=>{__lg.push(['put',i,JSON.stringify(v),Date.now()%1e6]);return pt.call(MN,i,v)};const mg=MN.msg;MN.msg=o=>{if(o&&/^(md|mb|mo|mx|mg|mq)$/.test(o.t))__lg.push([o.t,o.n==null?o.i:o.n,JSON.stringify(o.v===undefined?o.own:o.v),String(o.u).slice(0,3),Date.now()%1e6]);return mg.call(MN,o)};0}")
for r in range(N):
    if a.ev("!!MO.g.over"): print('這一局結束了'); break
    x,i=(b,1) if r%2==0 else (c,2); x.ev("()=>{MO.close();MN.leave();0}"); w(a,f"MN.S[{i}].own&&MN.S[{i}].lf",5000); x.wait(500+r*170%900); d0=a.ev("MO.g.dec.length"); x.ev("code=>{INV.go(INV.url(code,'mo'));0}",code)
    k=w(x,f"MO.g&&MO.el&&MN.st&&!MN.ff&&MO.mine()==={i}",70000); d=a.ev("MO.g.dec.length"); g=w(a,f"MO.g.dec.length>{d+8}||MO.g.over",30000); print('✅' if k and g else '❌','第',r+1,'次','追上' if k else '沒追上','繼續走' if g else '卡住',d0,d,a.ev("MO.g.dec.length"),'不同步',[q.ev(BAD) for q in P],flush=True)
    if any(q.ev(BAD) for q in P) and not seen: seen=0; bad+=1; D=[q.ev("MO.g.dec.map(v=>JSON.stringify(v))") for q in P]; m=min(map(len,D)); f=[i for i in range(m) if len({d[i] for d in D})>1]; print('  決定不同',f[:5]); cmpst()
    if not (k and g):
        bad+=1
        for q in P: print('   ',q.ev(ST),[e[:200] for e in q.err if 'GL' not in e and 'dead.inv' not in e and 'willRead' not in e][-3:])
        if not g: break
print('問題',bad); [q.b.close() for q in (c,b)]; a.b.close(); sys.exit(bool(bad))
