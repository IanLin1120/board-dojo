"""環遊地王房間：分享到大廳、聊天室、好友；開局後每種線上遊戲的大廳視窗都要自動收起。lbmo.py"""
from net import *
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
T="sheets.map(s=>s===MO.me?'環遊地王':s===PT.me?'牌桌':s===NR.me?'對局室':(s.el.querySelector('.shTitle')||{}).textContent||'?')"
a=mk(); b=mk(a.p)
for x,n,c in ((a,'因因','wu'),(b,'小美','wu')): x.ev("([n,c])=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.moO={map:'tw',bz:28,sh:'',lap:10,np:4,sr:1,cs:[c,'jie','niu','man'],veh:'cloud'};S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ptSp='fast';saveS()}",[n,c]); x.ev("LB.open2('room')")
ok('看到彼此',w(a,"Object.keys(LB.P).length>0") and w(b,"Object.keys(LB.P).length>0"))
# 加好友
b.ev("()=>{const u=Object.keys(LB.P)[0],p=LB.P[u];LB.add(u,p.n,p.c,p.k);0}"); ok('加好友',w(a,"Object.values(LB.D.F).some(f=>f.st==='in')")); a.ev("()=>{const [u,F]=Object.entries(LB.D.F)[0];LB.join(u,F.n,F);0}"); ok('成為好友',w(b,"Object.values(LB.D.F).some(f=>f.st==='ok')"))
# 從大廳開環遊地王房間
a.ev("()=>{NET.lobby('go',{pub:1});0}"); a.wait(400); a.pg.click('[data-g=mo]'); a.wait(200); a.pg.click('.shWrap.on [data-a=host] >> nth=-1'); a.wait(600); a.pg.click('.shWrap.on [data-go] >> nth=-1'); ok('房間開好',w(a,"MN.on&&MN.up",30000)); ok('從大廳開的直接公開',w(b,"Object.values(LB.P).some(p=>p.rm&&p.rm.k==='mo')"))
ok('一位真人不能開始',a.ev("document.querySelector('.shWrap.on [data-go]').disabled"))
a.pg.click('[data-lbs]'); ok('貼到大廳聊天室',w(b,"LB.H.some(h=>h.rm&&h.rm.k==='mo')")); a.wait(1200)
a.pg.click('[data-fri]'); a.wait(500); a.pg.click('.shWrap.on [data-u] >> nth=-1'); ok('好友私訊收到房間',w(b,"Object.values(LB.D.M).some(L=>L.some(m=>m.rm&&m.rm.k==='mo'))")); ok('好友跳出邀請',w(b,"!!document.querySelector('.lbP')"))
b.shot('lbm1') ; b.pg.click('.lbP .btn'); ok('按加入就進房',w(a,"MN.S.filter(Boolean).length===2")); b.wait(600); print('  開始前 房主',a.ev(T),'朋友',b.ev(T))
b.ev("()=>{LB.open2('chat');0}"); a.wait(300)
a.ev("()=>{MN.start();0}"); ok('兩邊都開局',w(a,"MO.g&&MO.el&&MO.Z",30000) and w(b,"MO.g&&MO.el",30000)); a.wait(900); b.wait(600)
ok('環遊地王：房主的視窗都收起來',a.ev(T)==['環遊地王'],a.ev(T)); ok('環遊地王：朋友的視窗都收起來',b.ev(T)==['環遊地王'],b.ev(T)); ok('兩個人都是孫悟空',b.ev("MO.g.P.filter(p=>p.id==='wu').length")==2); ok('大廳顯示進行中',w(b,"Object.values(LB.P).some(p=>p.rm&&p.rm.k==='mo'&&p.rm.st)",40000))
b.wait(5000); b.shot('lbm2')
for x in (b,a): x.ev("()=>{MO.close();MN.leave();0}")
a.wait(1500)
# 牌桌和棋類
for k,typ in (('b2','牌桌'),('te','牌桌'),('gm','牌桌'),('go','棋')):
    for x in (a,b): x.ev("()=>{sheets.slice().forEach(s=>s.close());0}")
    a.wait(500); a.ev("()=>{LB.open2('room');0}"); b.ev("()=>{LB.open2('chat');0}"); a.wait(400); a.ev("k=>{NET.lobby(k,{pub:1});0}",k); a.wait(400); a.pg.click('.shWrap.on [data-a=host] >> nth=-1')
    if not w(a,"NET.R&&NET.up",30000): ok(k+' 開房',0,a.ev("()=>[sheets.map(s=>(s.el.querySelector('.shTitle')||{}).textContent),!!NET.R,NET.up,document.querySelector('#toast')?.textContent,MN.on,!!PT.el,!!NR.el]")); continue
    c=a.ev("NET.R.code"); a.ev("()=>{LB.pick();0}"); a.wait(300)
    b.ev("([c,k])=>{LB.enter({c,k});0}",[c,k])
    if typ=='牌桌':
        ok(k+' 朋友進房',w(a,"TN.count()===2")); b.ev("()=>{INV.friend&&0;LB.open2('fr');0}"); a.ev("()=>{TN.go();0}"); s=w(a,"PT.el&&PT.v") and w(b,"PT.el&&PT.v",30000)
    else: s=w(a,"NET.q&&NR.el") and w(b,"NET.q&&NR.el",30000)
    a.wait(900); A,B=a.ev(T),b.ev(T); want=['牌桌'] if typ=='牌桌' else ['對局室']
    ok(f'{k} 開局後只剩對局畫面',s and A==want and B==want,[A,B])
    for x in (a,b): x.ev("()=>{if(PT.el)PT.close();if(NR.el)NR.quit();NET.leave&&NET.leave();0}")
    a.wait(1200)
for n,x in (('a',a),('b',b)): print(n,[e[:220] for e in x.err if 'GL Driver' not in e][:4])
print(sum(R),'/',len(R)); b.b.close(); a.close()
