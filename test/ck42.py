"""線上棋鐘：照正式比賽計時、讀秒、超時判負、斷線接回來、舊版不計時、牌桌每回合 1 分鐘。ck42.py [寬 高]"""
import sys
from net import *
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=12000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(); b=mk(a.p)
if len(sys.argv)>2:
    for x in (a,b): x.pg.set_viewport_size({'width':int(sys.argv[1]),'height':int(sys.argv[2])})
for x,n,c in ((a,'因因','man'),(b,'小美','bo')): x.ev("([n,c])=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.cast=[c,'jie','niu','man'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));saveS();0}",[n,c])
def host(g,tc=None,old=False):
    for x in (a,b): x.ev("()=>{if(NR.el)NR.quit();if(NET.R)NET.leave();sheets.slice().forEach(s=>s.close());0}")
    a.wait(500); a.ev("g=>{NET.lobby(g,{pub:0});0}",g); a.wait(400); a.pg.locator('.shWrap.on .seg[data-k=me] button[data-v="0"]').click()
    if tc: a.pg.click(f'.shWrap.on [data-tc={tc}]')
    if g=='go' and tc is None: a.wait(200); a.shot('ck_set')
    d=a.ev("[...document.querySelectorAll('.shWrap.on [data-tc]')].map(b=>[b.dataset.tc,b.classList.contains('on'),b.scrollWidth>b.clientWidth+1])")
    a.pg.click('.shWrap.on [data-a=host] >> nth=-1'); w(a,"NET.R&&NET.up",30000); c=a.ev("NET.R.code")
    if old: b.ev("()=>{const s=NET.send;NET.send=o=>NET.R&&NET.R.send({u:myUid(),...o});window.__s=s;0}")
    b.ev("([c,g])=>{NET.lobby(g,{join:c});0}",[c,g]); r=w(a,"NR.el&&NR.q") and w(b,"NR.el&&NR.q"); a.wait(500); return r,d
r,d=host('go'); ok('圍棋九路預設 5 分＋讀秒',r and a.ev("NR.q.tc.k")=='g5'==b.ev("NR.q.tc&&NR.q.tc.k"),d); ok('時間選項一樣大、文字放得下',len(d)==6 and not any(x[2] for x in d))
ok('兩邊時間一樣',a.ev("NR.q.ck.L.map(x=>x.m)")==[300000,300000]==b.ev("NR.q.ck.L.map(x=>x.m)")); a.wait(1500); ok('輪到黑，黑的時間在走',a.ev("CK.now(NR.q,0).left<299500&&CK.now(NR.q,1).left===300000") and b.ev("CK.now(NR.q,0).left<299500"))
a.ev("()=>{NR.q.ck.t0-=60000;0}"); a.ev("NR.user('E5')"); w(b,"NR.q.s.mv.length===1"); r=[a.ev("NR.q.ck.L[0].m"),b.ev("NR.q.ck.L[0].m")]; ok('用掉的時間兩邊一樣',r[0]==r[1] and 236000<r[0]<240000,r)
b.ev("()=>{NR.q.ck.t0-=299000;0}"); a.ev("()=>{NR.q.ck.t0-=299000;0}"); b.wait(2500); ok('時間用完開始讀秒',b.ev("CK.now(NR.q,1).by===1&&CK.now(NR.q,1).e===2"),b.ev("CK.now(NR.q,1)")); ok('名牌顯示讀秒',w(b,"/讀秒 3 次/.test(document.querySelector('.nrP.me .nrC').textContent)"),b.ev("document.querySelector('.nrP.me .nrC').textContent")); b.shot('ck_by'); a.shot('ck_by2')
b.ev("NR.user('C7')"); w(a,"NR.q.s.mv.length===2"); ok('讀秒內下完，次數不扣',a.ev("NR.q.ck.L[1].e")==2 and a.ev("NR.q.ck.L[1].m")==0,a.ev("NR.q.ck.L[1]"))
a.ev("NR.user('G3')"); w(b,"NR.q.s.mv.length===3"); b.ev("()=>{NR.q.ck.t0-=35000;0}"); b.wait(400); ok('超過 30 秒扣一次',b.ev("CK.now(NR.q,1).e")==1,b.ev("CK.now(NR.q,1)")); b.ev("NR.user('C3')"); w(a,"NR.q.s.mv.length===4"); ok('扣掉的次數對方也知道',a.ev("NR.q.ck.L[1].e")==1,a.ev("NR.q.ck.L[1]"))
# 接回來
a.ev("NR.user('G7')"); w(b,"NR.q.s.mv.length===5"); b.wait(500); b.pg.reload(); b.pg.wait_for_function('window.__ready===true'); b.ev("()=>{sheets.slice().forEach(x=>x.close());NR.resume();0}"); ok('重開後時間接著算',w(b,"NR.q&&NR.q.ck&&NR.q.ck.L[1].e===1"),b.ev("NR.q&&NR.q.ck")); b.wait(1500)
b.ev("()=>{NR.q.ck.t0-=70000;0}"); ok('讀秒次數用完判負',w(b,"NR.q.done&&NR.q.done.w===0") and w(a,"NR.q.done&&NR.q.done.w===0"),[b.ev("NR.q.done"),a.ev("NR.q.done")]); a.wait(500); a.shot('ck_end')
# 西洋棋加秒
r,d=host('chess'); ok('西洋棋預設 15 分＋10 秒',a.ev("NR.q.tc.k")=='c15'); a.ev("NR.user('e2e4')"); w(b,"NR.q.s.mv.length===1"); ok('下一手加 10 秒',a.ev("NR.q.ck.L[0].m")>905000 and b.ev("NR.q.ck.L[0].m")>905000,a.ev("NR.q.ck.L[0].m"))
b.ev("NR.user('e7e5')"); w(a,"NR.q.s.mv.length===2"); a.ev("NR.user('g1f3')"); w(b,"NR.q.s.mv.length===3")
b.ev("()=>{window.__m=NR.tick;clearInterval(NR.iv);const s=NET.send;NET.send=o=>o.t==='pg'?s(o):true;0}"); a.ev("()=>{NR.q.ck.t0-=930000;0}"); ok('對方超時卻不出聲：這邊會判',w(a,"NR.q.done&&NR.q.done.w===0&&/超時/.test(NR.q.done.r)",15000),a.ev("NR.q.done"))
ok('對方會被問要不要接受',w(b,"/接受這個結果/.test(document.body.innerText)")); b.pg.reload(); b.pg.wait_for_function('window.__ready===true')
# 其他預設
for g,k in (('xq','x15'),('sg','s10'),('ot','o30'),('ck','k15')):
    r,d=host(g); ok(g+' 預設 '+k,a.ev("NR.q.tc.k")==k and not any(x[2] for x in d)); a.ev("()=>{NR.more(true);0}"); a.pg.click('.ptMore [data-r=tc]'); a.wait(300); print('   ',a.ev("document.querySelector('.dlg,.shWrap.on:last-child').innerText").replace('\n','｜')[:160])
r,d=host('xq','m1'); a.ev("()=>{NR.q.ck.t0-=30000;0}"); a.wait(400); ok('每手 1 分鐘',a.ev("Math.ceil(CK.now(NR.q,0).left/1000)<=30&&CK.now(NR.q,0).left>20000")); a.shot('ck_m1'); a.ev("()=>{NR.q.ck.t0-=31000;0}"); ok('一分鐘沒下判負',w(a,"NR.q.done&&NR.q.done.w===1") and w(b,"NR.q.done&&NR.q.done.w===1"))
r,d=host('chess','off'); ok('不計時',a.ev("!NR.q.tc&&!document.querySelector('.nrC')") and b.ev("!NR.q.tc"))
r,d=host('chess','c15',old=True); ok('對方是舊版就不計時',r and a.ev("!NR.q.tc") and b.ev("!NR.q.tc"))
# 牌桌
for x in (a,b): x.ev("()=>{if(NR.el)NR.quit();if(NET.R)NET.leave();sheets.slice().forEach(s=>s.close());0}")
b.pg.reload(); b.pg.wait_for_function('window.__ready===true'); a.wait(500); a.ev("()=>{NET.lobby('b2',{pub:0});0}"); a.wait(400); a.pg.click('.shWrap.on [data-a=host] >> nth=-1'); w(a,"NET.R&&NET.up",30000); c=a.ev("NET.R.code"); b.ev("c=>{NET.lobby('b2',{join:c});0}",c); w(a,"TN.count()===2"); a.ev("()=>{TN.go();0}"); w(b,"PT.el&&PT.v",30000)
ok('線上牌桌每回合 1 分鐘',a.ev("CLK.lim()")==60 and b.ev("CLK.lim()")==60,[a.ev("CLK.lim()"),b.ev("CLK.lim()")])
SIL="(()=>{const n=4000,u=new Uint8Array(44+n),v=new DataView(u.buffer),T=(i,t)=>[...t].forEach((c,k)=>u[i+k]=c.charCodeAt(0));T(0,'RIFF');v.setUint32(4,36+n,true);T(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,8000,true);v.setUint32(28,8000,true);v.setUint16(32,1,true);v.setUint16(34,8,true);T(36,'data');v.setUint32(40,n,true);u.fill(128,44);return 'data:audio/wav;base64,'+VOX.b64(u)})()"
b.ev("()=>{window.__pl=0;VOX.play=async()=>{__pl++;return true};0}"); a.pg.click('.ptH [data-x=chat]'); a.wait(400); a.shot('ck_tc'); a.pg.click('.shWrap.on [data-q] >> nth=0'); ok('牌桌快捷短語',w(b,"NCH.L.length===1")); a.wait(1600); a.ev("async()=>{await NCH.voice(%s,1.5);0}"%SIL); ok('牌桌語音留言',w(b,"NCH.L.some(m=>m.a)&&__pl===1")); b.wait(300); b.shot('ck_tn')
i=a.ev("()=>{const L=PT.in&&PT.in.L;return L&&L[0]}"); a.ev("()=>{if(PT.in)PT.in.t0-=61000;0}"); a.wait(1500); ok('時間到電腦代出',a.ev("/代打|幫你出/.test(document.body.innerText)"),i)
for n,x in (('a',a),('b',b)): print(' ',n,[e[:260] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e][:6])
print('問題',bad); b.close(); a.close()
