"""牌桌掉線：電腦高手馬上接手、不用每一手等很久、離開的人留下的位子也用最強；棋類：對方掉線可以換電腦下完。tn34.py"""
import sys,time
from net import *
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(); b=mk(a.p)
for x,n in ((a,'甲'),(b,'乙')): x.ev("n=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ptSp='fast';saveS();window.__t=[];const t0=toast;window.toast=(m,...r)=>{__t.push(String(m));return t0(m,...r)};0}",n)
DEAD="()=>{const R=NET.R;window.__s=R.send;R.send=()=>Promise.resolve(false);window.__m=NET.msg;NET.msg=()=>{};0}"; ALIVE="()=>{NET.R.send=window.__s;NET.msg=window.__m;0}"
for k in (sys.argv[1:] or ['b2','mj','sv']):
    if k in ('go','xq','chess','ot'): continue
    if not a.ev("k=>!!PGS[k]",k): continue
    for x in (a,b): x.ev("()=>{sheets.slice().forEach(s=>s.close());__t.length=0;0}")
    a.wait(500); a.ev("k=>{NET.lobby(k,{pub:0});0}",k); a.wait(400); a.pg.click('.shWrap.on [data-a=host] >> nth=-1'); w(a,"NET.R&&NET.up&&document.querySelector('.tnS')",30000); code=a.ev("NET.R.code")
    b.ev("([c,k])=>{LB.enter({c,k});0}",[code,k]); w(a,"TN.count()===2"); a.ev("()=>{TN.lv=1;TN.go();0}"); ok(k+' 開局',w(a,"PT.el&&PT.v",30000) and w(b,"PT.el&&PT.v",30000))
    # 甲用 AI 代打，記錄電腦替乙出牌用的強度和等多久
    a.ev("()=>{PT.afk=1;window.__lv=[];const T=TB[PT.k],ai=T.ai;T.ai=(g,p,lv,R)=>{__lv.push([p,lv,Math.round((PT.in?Date.now()-PT.in.t0:0)/100)/10]);return ai(g,p,lv,R)};window.__un=()=>{T.ai=ai};0}"); a.wait(800); b.ev(DEAD); ok(k+' 掉線後由電腦代打',w(a,"__lv.filter(x=>x[0]===1).length>=3",120000),a.ev("__lv.filter(x=>x[0]===1).slice(0,4)")); L=a.ev("__lv.filter(x=>x[0]===1&&x[2]>0)"); ok(k+' 一律用最強',all(x[1]==3 for x in a.ev("__lv.filter(x=>x[0]===1)"))); ok(k+' 之後每一手不用等很久',len(L)<2 or all(x[2]<7 for x in L[1:]),[x[2] for x in L][:8]); ok(k+' 只提醒一次',len([t for t in a.ev("__t") if '掉線了' in t])<=2,a.ev("__t"))
    b.ev(ALIVE); ok(k+' 回來就換他自己出',w(a,"TN.live(1)",15000)); a.ev("()=>{__lv.length=0;0}"); b.ev("()=>{TN.quit();PT.net=null;PT.close();0}"); ok(k+' 離開的位子用最強',w(a,"__lv.some(x=>x[0]===1&&x[1]===3)",90000) and all(x[1]==3 for x in a.ev("__lv.filter(x=>x[0]===1)")),a.ev("__lv.slice(0,6)")); a.ev("()=>{__un();if(TN.on)TN.quit();if(PT.el){PT.net=null;PT.close()}0}"); a.wait(900)
# 棋類
for g in ('xq',):
    for x in (a,b): x.ev("()=>{sheets.slice().forEach(s=>s.close());__t.length=0;0}")
    a.ev("g=>{NET.lobby(g,{pub:0});0}",g); a.wait(400); a.pg.click('.shWrap.on [data-a=host] >> nth=-1'); w(a,"NET.R&&NET.up",30000); code=a.ev("NET.R.code"); b.ev("([c,g])=>{LB.enter({c,k:g});0}",[code,g]); ok(g+' 開局',w(a,"NET.q") and w(b,"NET.q")); a.wait(1500)
    ok(g+' 連線中沒有這個按鈕',not a.ev("!!document.querySelector('[data-p=nbot]')")); b.ev(DEAD); ok(g+' 掉線後出現「換電腦高手」',w(a,"!!document.querySelector('[data-p=nbot]')",50000)); a.wait(300); a.pg.screenshot(path='/tmp/v34/xq.png'); m=a.ev("PL.cur().me"); a.pg.click('[data-p=nbot]'); a.wait(500); a.pg.screenshot(path='/tmp/v34/xq2.png'); a.pg.click('.shWrap.on .btn.pri >> nth=-1'); ok(g+' 換成電腦、最強',w(a,"!PL.cur().net&&PL.cur().lv===LV.length&&PL.cur().me==="+str(m),8000),a.ev("[!!PL.cur().net,PL.cur().lv,PL.cur().me]"))
    if m==0: a.ev("()=>{const q=PL.cur();const L=St.pos(q.s);PL.play?PL.play(aiFirst()):0}") if False else None
    n=a.ev("PL.cur().s.mv.length")
    if a.ev("St.turn(PL.cur().s)!==PL.cur().me"): ok(g+' 電腦會自己下',w(a,f"PL.cur().s.mv.length>{n}",40000))
    else: print('  輪到我下，電腦等我'); a.ev("async()=>{const q=PL.cur();const m=await aiMove(q.s,1);PL.st;St.play(q.s,m);PL.after(true);0}"); ok(g+' 我下完電腦會接著下',w(a,f"PL.cur().s.mv.length>={n+2}",60000),a.ev("[PL.cur().s.mv,PL.cur().busy]"))
for n,x in (('a',a),('b',b)): print(' ',n,[e[:220] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e][:4])
print('問題',bad)
