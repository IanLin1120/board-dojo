"""五子棋線上對戰、旁觀、結束、回放、檢討。python3 test/b15.py"""
import sys; sys.path.insert(0,'test'); from net import *
bad=0
def ok(n,v):
    global bad; bad+=not v; print('✓' if v else '✗',n)
def w(x,j,ms=15000):
    for _ in range(ms//150):
        try:
            if x.ev(j): return True
        except Exception as e: last=e
        x.wait(150)
    return False
a=mk(); b=mk(p=a.p); d=mk(p=a.p); A=(a,b,d)
for x,n in zip(A,('阿明','小美','老王')): x.ev("n=>{S.nick=n;S.ptSp='fast';S.voice=false;S.drop='single';S.ptLim=0;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ptO={gm:{gr:'renju',op:'sw1',sz:15}};S.lbOk=2;saveS()}",n)
for x in A: x.ev("()=>{LB.up()}")
a.ev("NET.lobby('gm',{pub:1})"); a.wait(400); a.shot('n1'); a.tap('[data-a=host]'); ok('開房間',w(a,"NET.R&&NET.up&&NET.pub",30000)); ok('大廳看得到',w(b,"Object.values(LB.P).some(p=>p.rm&&p.rm.k==='gm')"))
b.ev("()=>{LB.open2?LB.open2('room'):0}"); b.wait(500); b.tap('.lbR [data-j]'); ok('加入',w(a,"TN.count()===2")); a.tap('[data-a=go]'); ok('兩邊都進桌',w(b,"PT.el&&PT.k==='gm'&&PT.v") and w(a,"PT.v"))
ok('座位和顏色一致',a.ev("PT.v.turn")!=b.ev("PT.v.turn") and {a.ev("PT.v.turn"),b.ev("PT.v.turn")}=={0,2}); ok('線上沒有悔棋',b.ev("!PT.el.querySelector('[data-x=undo]')"))
m=lambda:(a if a.ev("PT.v.turn===0") else b)
def play(i):
    x=m(); n=x.ev("PT.v.mv.length"); x.ev("i=>GMU.tap(i)",i); r=w(a,f"PT.v.mv.length==={n+1}&&!PT.sent") and w(b,f"PT.v.mv.length==={n+1}&&!PT.sent"); r or print(i,n,[y.ev('[PT.v.turn,PT.sent,PT.v.mv,PT.sel,PT.afk,PT.v.fb,PT.v.cm,TN.wa,document.querySelector("#toast").textContent]') for y in (a,b)]); return r
ok('第一手',play(112)); ok('對方可以選交換',w(m(),"PT.v.ph==='swap'")); x=m(); x.shot('n2'); x.ev("()=>PT.el.querySelector('.ptK [data-s=\"1\"]').click()"); ok('交換後顏色改變',w(a,"PT.v.ph==='play'") and w(b,"PT.v.ph==='play'") and x.ev("PT.v.col[0]===1&&PT.v.turn!==0"))
b.ev("()=>TN.act({undo:1})"); a.wait(600); ok('偷送悔棋沒有用',a.ev("PT.v.mv.length")==1)
code=a.ev("NET.R.code"); d.ev("()=>{LB.open2('room')}"); d.wait(500); ok('可以旁觀',d.ev("()=>{const e=document.querySelector('.lbR [data-w]');if(e){e.click();return 1}return 0}")==1 and w(d,"PT.el&&PT.net.spec&&PT.v&&PT.v.mv.length>=1",20000)); d.wait(500); d.shot('n3')
for i in (0,113,1,114,2,115,5): ok(f'下 {i}',play(i))
ok('旁觀同步',w(d,"PT.v.mv.length===8")); x=m(); x.ev("()=>GMU.tap(116)"); ok('連五結束',w(a,"PT.done") and w(b,"PT.done")); ok('輸贏相反',a.ev("PT.done.w===0")!=b.ev("PT.done.w===0") or (a.ev("JSON.stringify(PT.done).length")>0 and a.ev("PT.v.win")!=b.ev("PT.v.win"))); ok('旁觀看到結束',w(d,"PT.done")); a.wait(1500); a.shot('n4')
a.ev("()=>{PT.close()}"); a.wait(600); ok('有存紀錄',w(a,"REC.list().some(r=>r.k==='gm')")); a.ev("async()=>{window.Z=await REC.load(REC.list().find(r=>r.k==='gm').id);REC.sheet();RP.open(Z)}"); ok('可以回放',w(a,"PT.rp&&PT.v&&PT.v.mv.length>3",20000)); a.ev("()=>{PT.close();sheets.slice().forEach(x=>x.close());RV.open(Z)}"); ok('可以檢討',w(a,"Z.rv&&document.querySelector('.rvI,.rvT')",60000)); a.wait(300); a.shot('n5'); print(a.ev("JSON.stringify(Z.rv.L).slice(0,400)"))
for x in A: print([e for e in x.err if 'GL' not in e and 'proxy' not in e][:3])
for x in A[::-1]: x.close()
print('失敗',bad)
