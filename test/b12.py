"""手牌排版、觸碰抬牌、出牌倒數、AI 代打（單機與線上）：python3 b12.py"""
from net import *; from PIL import Image
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✓' if v else '✗',n,x,flush=True)
def w(x,j,t=15000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
INI="()=>{for(const k in PGS)(S.ptSeen=S.ptSeen||{})[k]=1;S.voice=false;S.sound=false;S.ptSp='fast';S.ptLim=0}"
a=mk(w=800,h=360); a.ev(INI)
LB="n=>{PT.open('lb',{o:{decks:2},lv:2});PT.tok+=9;window.HN(n)}"
a.ev("()=>{window.HN=n=>{const v=PT.v;v.hand=Array.from({length:n},(_,i)=>i*4%104+(i*4/104|0)).sort((x,y)=>lr(x)-lr(y));v.n=[n,20,17,22];v.turn=0;v.phase='play';v.rk=-1;v.last=null;v.ask=false;PT.in=null;PT.sent=null;PT.draw()}}")
VIS="""()=>{const b=document.querySelector('.ptM>.pcs[data-r]'),C=[...b.children],bad=[],m=document.querySelector('.ptM').getBoundingClientRect();C.forEach((c,i)=>{const r=c.querySelector('b').getBoundingClientRect();for(const [fx,fy] of [[.12,.2],[.5,.2],[.85,.3],[.5,.75]]){const x=r.left+r.width*fx,y=r.top+r.height*fy,t=document.elementFromPoint(x,y);if(!t||t.closest('.pc')!==c){bad.push(i);break}}});const q=b.getBoundingClientRect();return [bad.length,C.length,Math.round(m.height),C.every(c=>{const r=c.getBoundingClientRect();return r.left>=q.left-1&&r.right<=q.right+1}),new Set(C.map(c=>c.style.top)).size]}"""
ims=[]
for W,H in ((800,360),(880,400),(412,892),(360,740)):
    a.pg.set_viewport_size({'width':W,'height':H}); a.ev("()=>{PT.el&&PT.close()}"); a.ev(LB,5); a.wait(500); o=[]
    for n in (1,5,13,17,24,26,33,40,52): a.ev("n=>HN(n)",n); a.wait(60); r=a.ev(VIS); o.append(r); 
    ok(f'{W}x{H} 每張牌的點數與花色都沒被擋住',all(r[0]==0 and r[3] for r in o),[(r[1],r[0],r[4],r[2]) for r in o])
    if W in(800,412): a.ev("n=>HN(n)",24); a.wait(2500); a.ev("()=>{T3.R&&T3.R.r.render(T3.R.s,T3.R.cam)}"); a.shot('h%d'%W)
# 觸碰
a.pg.set_viewport_size({'width':800,'height':360}); a.ev("()=>{PT.close()}"); a.ev(LB,24); a.wait(600)
P=a.ev("[...document.querySelectorAll('.ptM>.pcs .pc')].map(c=>{const r=c.getBoundingClientRect();return [r.left+7,r.top+12,r.height]})"); M=a.pg.mouse
M.move(P[3][0],P[3][1]); M.down(); a.wait(900); r=a.ev("[...document.querySelectorAll('.ptM>.pcs .pc')].map((c,i)=>c.classList.contains('pk')?[i,c.getBoundingClientRect().top]:0).filter(Boolean)"); ok('碰到先抬起一半',len(r)==1 and r[0][0]==3 and P[3][1]-12-r[0][1]>P[3][2]*.45,(r,P[3])); a.shot('hp')
M.move(P[7][0],P[7][1]); a.wait(60); ok('滑過去換下一張',a.ev("[...document.querySelectorAll('.ptM>.pcs .pc')].findIndex(c=>c.classList.contains('pk'))")==7); ok('還沒放開不算選',a.ev("PT.sel.length===0")); M.up(); a.wait(60); ok('放開才選到',a.ev("PT.sel.length===1&&PT.sel[0]===PT.v.hand[7]&&!document.querySelector('.pk')"))
M.move(P[7][0],P[7][1]); M.down(); M.move(P[7][0],60,steps=4); M.up(); a.wait(60); ok('滑出去放開＝取消',a.ev("PT.sel.length===1")); a.pg.touchscreen.tap(P[2][0],P[2][1]); a.wait(120); ok('一般點一下也能選，不會觸發兩次',a.ev("PT.sel.length===2&&PT.sel.includes(PT.v.hand[2])")); a.pg.touchscreen.tap(P[2][0],P[2][1]-8); a.wait(120); ok('再點一下取消選取',a.ev("PT.sel.length===1"))
# 倒數
a.ev("()=>{PT.close();S.ptLim=10;S.t3d=false;PT.open('b2',{lv:2})}"); ok('輪到我時顯示倒數',w(a,"PT.in&&document.querySelector('.ptCd.on')",60000)); a.ev("()=>{PT.in.t0=Date.now()-5200}"); ok('最後五秒變紅',w(a,"document.querySelector('.ptCd.hot')",3000)); n=a.ev("PT.H.g.log.length"); a.ev("()=>{PT.rule()}"); a.wait(1500); t=a.ev("CLK.lim()-(Date.now()-PT.in.t0)/1000"); ok('單機看說明時暫停',t>3.2,t); a.ev("()=>{sheets[sheets.length-1].close()}"); a.ev("()=>{window.G0=PT.H.g;window.N0=PT.H.g.log.length;PT.in.t0=Date.now()-11000}"); ok('時間到自動出牌',w(a,"PT.H.g!==G0||PT.H.g.log.length>N0",5000))
a.ev("()=>{S.ptLim=0}"); w(a,"PT.in||PT.done",60000); a.wait(700); ok('不限時間就沒有倒數',a.ev("!document.querySelector('.ptCd.on')"))
if 'net' not in sys.argv:
  # 單機代打：每一種都從頭打到尾
  for k,o in (('b2',{}),('s7',{}),('bj',{}),('om',{'jk':2}),('lb',{'decks':2}),('xm',{}),('mj',{}),('dk',{'rule':'an','rook':0}),('n9',{'z':0}),('ht',{'sp':2}),('cc',{'n':2,'long':0})):
      a.ev("([k,o])=>{PT.el&&PT.close();PT.open(k,{o,lv:2});CLK.afk(true)}",[k,o]); ok(k+' AI 代打整局',w(a,"PT.done",240000),a.ev("PT.done&&PT.done.t"))
a.ev("()=>{PT.close();PT.open('b2',{lv:2});CLK.afk(true)}"); a.wait(1500); ok('代打時自己的按鈕不能按',a.ev("[...document.querySelectorAll('.ptK .btn')].every(b=>b.disabled)&&!!document.querySelector('.afB')")); a.ev("()=>{document.querySelector('.afB .btn').click()}"); ok('我回來了就接手',a.ev("!PT.afk&&!document.querySelector('.afB')") and w(a,"PT.in&&PT.in.L.includes(0)||PT.done",60000)); z=a.ev("PT.H.g.hands[0].length"); a.wait(1800); ok('接手後 AI 不再動我的牌',a.ev("PT.H.g.hands[0].length")==z)
# 線上
a.ev("()=>{PT.close();S.ptLim=15}"); b=mk(a.p,w=800,h=360); b.ev(INI+""); b.ev("()=>{S.nick='小美';S.t3d=false}"); a.ev("()=>{NET.lobby('b2',{})}"); a.wait(300); a.tap('[data-a=host]'); w(a,"NET.R&&NET.up",30000); b.ev("c=>LB.enter({c,k:'b2'})",a.ev("NET.R.code")); w(a,"TN.count()===2"); a.ev("()=>{TN.go()}"); ok('線上開局',w(b,"PT.v&&TN.lm===15"))
b.ev("()=>{CLK.afk(true)}"); ok('房主知道朋友掛機',w(a,"TN.seats[1].af===1&&Cast.name(1).startsWith('🤖')")); a.ev("()=>{CLK.afk(true)}"); ok('兩人都掛機也能打完',w(b,"PT.done",200000)); ok('房主掛機會自動開下一局',w(a,"!PT.done&&PT.afk",20000)); b.ev("()=>{CLK.afk(false)}"); ok('朋友回來接手',w(a,"!TN.seats[1].af&&!Cast.name(1).startsWith('🤖')")); ok('輪到朋友時看得到倒數',w(b,"document.querySelector('.ptCd.on')",60000))
for x in (a,b): print([e for e in x.err if 'GL' not in e and 'GPU' not in e and 'ERR_' not in e][:4])
ok('沒有程式錯誤',not any(e.startswith('PE') for x in (a,b) for e in x.err)); print(sum(R),'/',len(R)); b.close(); a.close()
