"""棋類、牌桌、大廳的線上安全：正常下棋要順，假訊息要擋"""
import time
from net import *
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(w=360,h=640); b=mk(a.p,w=360,h=640)
LOG="()=>{window.__c=[];SEC.log=m=>{__c.push(m)};0}"
for x,n in ((a,'房主'),(b,'小美')): x.ev("n=>{S.nick=n;S.lbOk=2;S.voice=false;S.sound=false;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));saveS();0}",n); x.ev(LOG)
for g in ('ot','xq','chess','go','ck','sg'):
    a.ev("g=>{NET.opt={g,me:0,init:g==='go'?{n:9,komi:7.5}:{}};NET.leave();TN.off();NET.opt={g,me:0,init:g==='go'?{n:9,komi:7.5}:{}};findBroker().then(bi=>{NET.link(newCode(bi),true)});0}",g)
    if not w(a,"NET.R&&NET.up",20000): ok(g+' 開房',0); continue
    b.ev("c=>{NET.link(c,false);0}",a.ev("NET.R.code")); s=w(a,"NET.q&&NET.q.s") and w(b,"NET.q&&NET.q.s")
    n=0
    for k in range(10):
        x,y=(a,b) if a.ev("St.turn(NET.q.s)===NET.q.me") else (b,a)
        m=x.ev("async()=>{const q=NET.q,mv=await aiMove(q.s,1);if(mv==null)return null;St.play(q.s,mv);PL.netMove(q,mv);PL.netAfter(q);return [mv,q.s.mv.length]}")
        if not m: break
        if not w(y,f"NET.q.s.mv.length==={m[1]}",6000): break
        n+=1
    ok(f'{g} 正常對下',s and n>=(6 if g!='sg' else 4),[n,a.ev("NET.q&&NET.q.s.mv.slice(-3)"),b.ev("__c.slice(-3)"),a.ev("__c.slice(-3)")])
    if g=='xq':
        L=b.ev("NET.q.s.mv.length")
        a.ev("()=>{NET.send({t:'end',id:NET.q.id,w:NET.q.me,r:'我贏了'});0}"); a.wait(700); ok('亂說自己贏被擋',not b.ev("!!NET.q.done"))
        a.ev("async()=>{const s=St.clone(NET.q.s);for(let i=0;i<2;i++)St.play(s,await aiMove(s,1));NET.send({t:'st',id:NET.q.id,g:'xq',s:{g:'xq',init:s.init,mv:s.mv,i:s.mv.length},host:NET.q.me,rv:0,n:'x',p:'y'});0}"); a.wait(900); ok('替我下棋被擋',b.ev("NET.q.s.mv.length")==L,[L,b.ev("NET.q.s.mv.length"),b.ev("__c.slice(-3)")])
        a.ev("()=>{const s=NET.q.s;NET.send({t:'st',id:NET.q.id,g:'xq',s:{g:'xq',init:s.init,mv:s.mv.slice(0,2),i:2},host:NET.q.me,rv:5,n:'x',p:'y'});0}"); a.wait(900); ok('偷偷悔棋會先問我',b.ev("NET.q.s.mv.length")==L and b.ev("[...document.querySelectorAll('button')].some(x=>x.textContent==='不同意')"),b.ev("NET.q.s.mv.length")); b.ev("()=>{const x=[...document.querySelectorAll('button')].filter(x=>x.textContent==='不同意').pop();x&&x.click();0}"); a.wait(400)
        b.ev("()=>{NET.send({t:'end',id:NET.q.id,w:1-NET.q.me,r:'認輸'});0}"); ok('自己認輸有效',w(a,"!!NET.q.done",5000))
    for x in (a,b): x.ev("()=>{NET.leave();sheets.slice().forEach(s=>s.close());0}")
    a.wait(500)
# 大廳
for x in (a,b): x.ev("()=>{LB.up();0}")
ok('大廳互相看到',w(a,"Object.keys(LB.P).length>0",30000) and w(b,"Object.keys(LB.P).length>0",30000)); t0=time.time(); ok('入場計算算完',w(a,"LB.D.w!=null",60000) and w(b,"LB.D.w!=null",60000),round(time.time()-t0,1)); ok('對方認得入場計算',w(a,"Object.values(LB.P).some(p=>p.pf)",40000))
# 用假身分灌大廳
r=a.ev("async()=>{const X=crypto.subtle,enc=new TextEncoder(),t0=performance.now();let n=0;for(let i=0;i<150;i++){const k=await X.generateKey({name:'ECDSA',namedCurve:'P-256'},true,['sign','verify']),p=b64.e(await X.exportKey('raw',k.publicKey)),b=JSON.stringify({t:'p',v:3,n:'灌水'+i,c:'wu',iv:300000,rm:null,id:'x'+i,at:Date.now()}),s=b64.e(await X.sign({name:'ECDSA',hash:'SHA-256'},k.privateKey,enc.encode(LB.T+'\\n'+b)));await LB.rx(enc.encode(JSON.stringify({b,s,k:[p,p]})),LB.T);n++}return [n,Object.keys(LB.P).length,LB.heads(),Math.round(performance.now()-t0)]}"); ok('灌水的人佔不滿一台',r[2]<=42 and r[1]<=62,r)
r=a.ev("async()=>{const enc=new TextEncoder();LB.fl0=0;const t=performance.now();let n=0;for(let i=0;i<3000;i++){await LB.rx(enc.encode(JSON.stringify({b:'{}',s:'zz'+i,k:['a','b']})),LB.T).catch(()=>{});n++}return [n,Math.round(performance.now()-t),!!LB.pz]}"); ok('洗版時手機不會卡，會自動暫停接收',r[1]<4000 and r[2],r)
print([x[:160] for x in a.err+b.err if 'GL Driver' not in x and 'willRead' not in x and 'KHR' not in x and 'invalid' not in x][:5]); print(sum(R),'/',len(R)); b.b.close(); a.close()
