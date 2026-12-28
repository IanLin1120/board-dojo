"""牌桌線上房：剛開房只有房主；朋友進房；缺人開始才由電腦補；中途來的人接手電腦；離開的人留下的位子也能坐。tnroom33.py"""
from net import *
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=15000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(); b=mk(a.p); c=mk(a.p)
for x,n in ((a,'因因'),(b,'小美'),(c,'阿財')): x.ev("n=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ptSp='fast';saveS();window.__t=[];const t0=toast;window.toast=(m,...r)=>{__t.push(String(m));return t0(m,...r)};const k0=ask;window.__q=[];window.ask=async(m,...r)=>{__q.push(String(m));return false}}",n)
import sys
for k in sys.argv[1:] or ('mj','te','gm'):
    if not a.ev("k=>!!PGS[k]",k): print('沒有',k); continue
    for x in (a,b,c): x.ev("()=>{sheets.slice().forEach(s=>s.close());__t.length=0;__q.length=0;0}")
    a.wait(500); a.ev("k=>{NET.lobby(k,{pub:0});0}",k); a.wait(400); a.pg.click('.shWrap.on [data-a=host] >> nth=-1')
    if not w(a,"NET.R&&NET.up&&document.querySelector('.tnS')",30000): ok(k+' 開房',0); continue
    code=a.ev("NET.R.code"); n=a.ev("ptSeats(TN.k,TN.o).length"); a.wait(300); a.pg.screenshot(path=f'/tmp/v33/tn_{k}.png'); ok(f'{k} 剛開房只有房主',a.ev("TN.count()")==1 and a.ev("[...document.querySelectorAll('.tnS b')].map(e=>e.textContent).join()").count('空位')==n-1,a.ev("[...document.querySelectorAll('.tnS b')].map(e=>e.textContent).join()"))
    b.ev("([c,k])=>{LB.enter({c,k});0}",[code,k]); ok(f'{k} 朋友進得來',w(a,"TN.count()===2"),b.ev("[__t,__q]")); a.ev("()=>{TN.go();0}"); ok(f'{k} 開局',w(a,"PT.el&&PT.v",30000) and w(b,"PT.el&&PT.v",30000)); a.wait(1200)
    if n>2: c.ev("([c,k])=>{LB.enter({c,k});0}",[code,k]); ok(f'{k} 開局後第三位朋友接手電腦',w(a,"TN.count()===3") and w(c,"PT.el&&PT.v",30000),c.ev("[__t,__q]")); c.ev("()=>{TN.quit();PT.net=null;PT.close();0}"); ok(f'{k} 阿財離開',w(a,"TN.count()===2",25000),a.ev("TN.seats.map(s=>s&&[s.n,s.gone,s.ai])"))
    b.ev("()=>{TN.quit();PT.net=null;PT.close();0}"); ok(f'{k} 小美離開由電腦接手',w(a,"TN.count()===1",25000),a.ev("TN.seats.map(s=>s&&[s.n,s.gone,s.ai])")); c.wait(900)
    c.ev("([c,k])=>{LB.enter({c,k});0}",[code,k]); ok(f'{k} 坐進離開的人的位子',w(a,"TN.count()===2") and w(c,"PT.el&&PT.v",30000),[c.ev("[__t,__q]"),a.ev("TN.seats.map(s=>s&&[s.n,s.gone,s.ai])")])
    for x in (c,a): x.ev("()=>{if(TN.on)TN.quit();if(PT.el){PT.net=null;PT.close()}0}"); x.wait(700)
for n,x in (('a',a),('b',b),('c',c)): print(n,[e[:200] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e][:4])
print('問題',bad)
