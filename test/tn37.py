"""新牌桌連線（鬥地主、撿紅點、橋牌、十三支）：兩支手機開房 → 開局 → 兩邊看到的一致 → 打完 → 都有紀錄。tn37.py [遊戲…]；順便看第一次等人時會跳教學"""
import sys,time,json
from net import *
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(); b=mk(a.p)
for x,n in ((a,'甲'),(b,'乙')): x.ev("n=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.tb7=Object.fromEntries(Object.keys(TUT.D).map(k=>[k,1]));S.ptSp='fast';saveS();/* 測試機沒有顯示卡：不真的畫 3D，才跑得快 */const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced'])P[k]=function(){};0}",n)
OP={'dz':{},'hd':{},'br':{},'ts':{}}   # 棋類：jg jq wm pg
for k in (sys.argv[1:] or list(OP)):
    for x in (a,b): x.ev("()=>{sheets.slice().forEach(s=>s.close());0}")
    a.wait(500); a.ev("k=>{NET.lobby(k,{pub:0});0}",k); a.wait(400); a.pg.click('.shWrap.on [data-a=host] >> nth=-1'); w(a,"NET.R&&NET.up&&document.querySelector('.tnS')",30000); code=a.ev("NET.R.code")
    if k=='dz': b.ev("()=>{S.tb7={};0}")
    b.ev("([c,k])=>{LB.enter({c,k});0}",[code,k]); ok(k+' 兩人到齊',w(a,"TN.count()===2"))
    if k=='dz': ok('  等人時第一次會跳教學',w(b,"BK.tu==='dz'",6000)); a.wait(300)
    print('  座位',a.ev("document.querySelectorAll('.tnS>*').length"),a.ev("TN.seats.map(s=>s&&(s.n||'電腦'))"))
    a.ev("()=>{TN.lv=1;TN.go();0}"); ok(k+' 開局',w(a,"PT.el&&PT.v",30000) and w(b,"PT.el&&PT.v",30000)); 
    if k=='dz': ok('  開局後教學自動收起',w(b,"!BK.el",25000))
    print('  我的座位',a.ev("TN.me"),b.ev("TN.me"),'在場',a.ev("PT.v.L"),b.ev("PT.v.L"))
    # 雙方都看不到對方的牌
    ha=a.ev("PT.v.hand")
    if ha: vb=json.dumps(b.ev("PT.v")); ok(k+' 看不到別人的牌',json.dumps(ha)[1:-1] not in vb,'')
    if k=='jq': ok(k+' 看不到對方的棋子',b.ev("PT.v.b.slice(0,30).every(x=>x<0||x>95)") and a.ev("PT.v.b.slice(0,30).every(x=>x<0||x>95)"))
    a.wait(2500); a.pg.screenshot(path=f'/tmp/v37/tn_{k}_a.png'); b.pg.screenshot(path=f'/tmp/v37/tn_{k}_b.png')
    for x in (a,b): x.ev("()=>{PT.sp=()=>.08;for(const k in PT.MS)PT.MS[k]=80;CLK.afk(true);0}")
    t=time.time(); fin=w(a,"!!PT.done",420000) and w(b,"!!PT.done",30000); ok(k+' 打完',fin,f'{time.time()-t:.0f} 秒')
    if not fin: print(a.ev("[PT.v&&PT.v.phase,PT.v&&PT.v.turn,!!PT.in,PT.afk]"),b.ev("[PT.v&&PT.v.phase,PT.v&&PT.v.turn,PT.sent,PT.afk]")); continue
    da=a.ev("PT.done.d"); db=b.ev("PT.done.d"); s=(b.ev("TN.me")-a.ev("TN.me"))%4; ok(k+' 分數兩邊一致',all(da[i]==db[(i-s)%4] for i in range(4)),f'{da} {db}')
    a.wait(1500); a.pg.screenshot(path=f'/tmp/v37/tn_{k}_e.png'); ok(k+' 都有紀錄',a.ev("k=>REC.list().some(r=>r.k===k&&r.net)",k) and b.ev("k=>REC.list().some(r=>r.k===k&&r.net)",k),a.ev("REC.list().length"))
    b.ev("()=>{TN.quit();PT.net=null;PT.close();0}"); a.ev("()=>{TN.quit();PT.net=null;PT.close();0}"); a.wait(800)
for n,x in (('a',a),('b',b)): print(' ',n,[e[:220] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e and 'proxy' not in e][:4])
print('問題',bad)
