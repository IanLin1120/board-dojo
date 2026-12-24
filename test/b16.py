"""德州撲克線上：籌碼、破產、重新入座、換房主（離開／斷線）、投票請出、旁觀。python3 test/b16.py"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from net import *
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✓' if v else '✗',n,'' if v else x,flush=True)
def w(x,j,ms=15000):
    for _ in range(ms//150):
        try:
            if x.ev(j): return True
        except Exception: pass
        x.wait(150)
    return False
a=mk(); b=mk(p=a.p); c=mk(p=a.p); d=mk(p=a.p); N=dict(zip('abcd',(a,b,c,d)))
for x,n in zip((a,b,c,d),('阿明','小美','老王','婷婷')): x.ev("n=>{S.nick=n;S.ptSp='fast';S.voice=false;S.ptLim=0;S.t3d=false;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ptO={te:{lim:1,bb:20}};S.lbOk=2;saveS();window.__AU=()=>{clearInterval(window.__au);window.__au=setInterval(()=>{const v=PT.v;if(PT.k==='te'&&v&&v.act&&!PT.sent&&!PT.done)PT.do({m:'C'})},150)};__AU()}",n)
a.ev("NET.lobby('te')"); a.wait(300); a.tap('[data-a=host]'); ok('開房間',w(a,"NET.R&&NET.up",30000)); code=a.ev("NET.R.code")
for x in (b,c): x.ev("c=>NET.lobby('te',{join:c})",code)
ok('三個人入座',w(a,"TN.count()===3")); a.tap('[data-a=go]'); ok('都進桌',all(w(x,"PT.el&&PT.k==='te'&&PT.v") for x in (a,b,c))); ok('起始籌碼一樣',all(x.ev("PT.net.sc.every(z=>z===8000)") for x in (a,b,c)),[x.ev("PT.net.sc") for x in (a,b,c)])
ok('線上沒有 AI 提示',all(x.ev("!PT.el.querySelector('[data-x=hint],[data-x=tip],[data-x=recs]')") for x in (a,b,c))); ok('看不到別人的底牌',b.ev("PT.v.hands.every(h=>!h)||!!PT.v.show"))
ok('一局打完',all(w(x,"PT.done",40000) for x in (a,b,c))); a.wait(500)
A=a.ev("PT.net.sc"); ok('籌碼總數大致不變（差額是獎懲）',sum(A)==32000,A)
def same(): 
    R={}
    for k,x in N.items():
        if x.ev("!!(TN.on&&PT.net)"): s=x.ev("[TN.seats.map(s=>s&&!s.gone&&s.u),TN.me,PT.net.sc]"); u=s[0]; m=s[1]; R[k]={(u[i] or 'ai%d'%0):s[2][(i-m)%4] for i in range(4) if u[i]}
    v=list(R.values()); return all(x==v[0] for x in v),R
ok('每個人看到的籌碼一致',same()[0],same())
d.ev("c=>NET.lobby('te',{join:c})",code); ok('中途加入',w(a,"TN.count()===4")); a.ev("PT.start()"); ok('新來的人拿起始籌碼',w(d,"PT.v&&!PT.done") and d.ev("PT.net.sc[0]")==8000,d.ev("PT.net&&PT.net.sc")); ok('四個人都打完',all(w(x,"PT.done",40000) for x in (a,b,c,d))); a.wait(600); ok('四個人籌碼一致',same()[0],same())
# 破產
w(b,'PT.done&&!PT.hold',8000)
ub=b.ev("myUid()"); a.ev("u=>{const p=TN.find(u);PT.net.sc[p]=0}",ub); b.ev("()=>{PT.net.sc[0]=0;PT.eH='';PT.draw()}"); b.wait(300); ok('破產的人看到說明',b.ev("!!document.querySelector('.chX')&&!!document.querySelector('[data-x=rebuy]')")); b.shot('bust'); a.ev("PT.start()"); ok('開下一局就離開房間',w(b,"!NET.R&&!PT.el")); ok('位子換成電腦',a.ev("TN.count()")==3); ok('跳出重新進入',w(b,"[...document.querySelectorAll('button')].some(x=>x.textContent.trim()==='🔄 重新進入')"))
b.ev("()=>[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='🔄 重新進入').click()"); ok('重新進房',w(a,"TN.count()===4",20000)); w(a,"PT.done",40000); a.wait(500); a.ev("PT.start()"); ok('重新進來拿起始籌碼',w(b,"PT.v&&PT.net&&PT.net.sc[0]===8000",20000),b.ev("PT.net&&PT.net.sc"))
# 房主離開
for x in (a,b,c,d): w(x,"PT.done",40000)
a.wait(600); R=same(); ok('換房主前一致',R[0],R); before=R[1].get('b'); [x.ev('clearInterval(window.__au)') for x in (a,b,c,d)]; a.ev("PT.start()"); a.wait(1500); ua=a.ev("myUid()"); a.ev("PT.close()"); ok('有人接手當房主',any(w(x,"TN.host&&PT.H",9000) for x in (b,c,d))); H=[k for k in 'bcd' if N[k].ev("TN.host")]; ok('只有一位房主',len(H)==1,H); h=N[H[0]]; rest=[N[k] for k in 'bcd' if k!=H[0]]
ok('其他人跟上新房主',all(w(x,"PT.v&&TN.on&&!TN.host&&NET.hu===%r"%h.ev("myUid()"),15000) for x in rest)); h.wait(800); s=h.ev("TN.seats.map((s,i)=>[s.u,PT.net.sc[i]])"); ok('籌碼帶過去、沒打完的退回',all(before.get(u)==v for u,v in s if u and u!=ua),(before,s)); [x.ev('__AU()') for x in (a,b,c,d)]; ok('接著打得完',all(w(x,"PT.done",40000) for x in (b,c,d))); h.wait(500); ok('換房主後一致',same()[0],same()); h.shot('newh')
a.wait(500); a.ev("c=>NET.lobby('te',{join:c})",code); ok('舊房主可以再進來',w(h,"TN.count()===4",20000)); h.ev("PT.start()"); ok('舊房主拿起始籌碼',w(a,"PT.v&&PT.net&&PT.net.sc[0]===8000",20000),a.ev("PT.net&&PT.net.sc"))
for x in (a,b,c,d): w(x,"PT.done",40000)
# 投票請出
x0=rest[0]; ux=x0.ev("myUid()"); v=a; v.ev("u=>VK.start(TN.find(u))",ux); ok('大家看到投票',all(w(x,"!!VK.c&&!!document.querySelector('.vkB')",5000) for x in (h,rest[1],x0))); ok('當事人不能投',x0.ev("!document.querySelector('.vkB [data-y]')")); h.shot('vote'); ok('一票不夠',h.ev("!!VK.c")); rest[1].ev("()=>document.querySelector('.vkB [data-y=\"1\"]').click()"); ok('過半就離開',w(x0,"!NET.R&&!PT.el",8000) and w(h,"TN.count()===3")); x0.wait(500); x0.ev("c=>NET.lobby('te',{join:c})",code); x0.wait(3000); ok('被請出的人進不來',h.ev("TN.count()")==3 and x0.ev("!NET.R"),h.ev("TN.count()")); x0.ev("sheets.slice().forEach(s=>s.close())")
# 投票請出房主
left=[x for x in (a,b,c,d) if x is not x0]; o=[x for x in left if x is not h]; uh=h.ev("myUid()"); o[0].ev("()=>{VK.at=0}"); o[0].ev("u=>VK.start(TN.find(u))",uh); w(o[1],"!!VK.c"); o[1].ev("()=>document.querySelector('.vkB [data-y=\"1\"]').click()"); ok('房主也能被請出，換人接手',w(h,"!NET.R&&!PT.el",8000) and any(w(x,"TN.host&&PT.H",12000) for x in o)); print([x.ev('[!!NET.R,!!PT.el,TN.on,TN.host,!!PT.H,TN.ep,TN.nh,!!VK.c,document.querySelector("#toast").textContent]') for x in (h,*o)]); o[0].wait(800); ok('剩下兩人一位房主',sum(x.ev("TN.host") for x in o)==1)
# 房主斷線（沒有說再見）
nh=[x for x in o if x.ev("TN.host")][0]; q=[x for x in o if x is not nh][0]; w(q,"PT.v&&!TN.host&&TN.on"); sc=q.ev("PT.net.sc[0]"); w(q,"PT.done",40000); sc=q.ev("PT.net.sc[0]"); nh.ev("()=>{NET.R.close()}"); ok('房主斷線太久由別人接手',w(q,"TN.host&&PT.H",60000)); ok('籌碼保留',q.ev("PT.net.sc[0]")>=sc-400)
for k,x in N.items(): e=[e for e in x.err if 'GL' not in e and 'proxy' not in e]; print(k,e[:4])
print('失敗',bad); os._exit(0)
