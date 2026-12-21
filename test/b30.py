"""v2.4：首頁分類、暗棋移到遊樂區、五子棋開局（人和 AI）、一局結束倒數、德州 ½ 資金與代打、牌局紀錄浮窗、SGF 檔名"""
import sys, re; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,'' if c else x); c or F.append(n)
SH=len(sys.argv)>1
a=App(412,892,scale=1); X=lambda: a.ev("sheets.slice().reverse().forEach(x=>x.close())")
a.ev("showTab('Home')"); a.wait(300)
r=a.ev("[[...document.querySelectorAll('#homeBody .gm[data-game]')].map(b=>b.dataset.game),[...document.querySelectorAll('.ptGH')].map(x=>x.textContent),[...document.querySelectorAll('.ptGG')].map(g=>[...g.querySelectorAll('[data-pty]')].map(b=>b.dataset.pty))]")
ok('暗棋不在上方棋類',('dk' not in r[0]) and len(r[0])==8,r[0]); ok('遊樂區分類',len(r[1])>=3 and 'dk' in r[2][1] and r[2][0][0]=='te',r)
if SH: a.shot('home')
# 五子棋 Swap2：你當甲
a.ev("setGame('wz');showTab('Play')"); X()
a.ev("S.nxSec='0';PL.start(Object.assign(PL.fresh('wz',{init:{rule:'renju',n:15},lv:2,me:0}),{cfg:null},OPN.go('wz',{op:'sw2',me:0},{})))"); a.wait(1500)
ok('甲可以擺子',a.ev("PL.can()"),a.ev("[PL.cur().op,PL.cur().busy]"))
for m in ['H8','J9','G7']: a.ev(f"PL.user('{m}')"); a.wait(400)
a.wait(5000); r=a.ev("[PL.cur().op.done,PL.cur().me,PL.cur().s.i,PL.cur().op.n]"); ok('AI 選完邊、開局完成',r[0]==1 and r[2]>=3,r)
# 你當乙：AI 先擺三顆，然後問你
X(); a.ev("PL.start(Object.assign(PL.fresh('wz',{init:{rule:'free',n:15},lv:2,me:1}),{cfg:{init:{rule:'free',n:15},o:{op:'sw2',me:1,lv:2}}},OPN.go('wz',{op:'sw2',me:1},{})))"); a.wait(6000)
r=a.ev("[PL.cur().s.i,!!(PL.opSh&&!PL.opSh.closed),PL.cur().op.g&&PL.cur().op.g.ph]"); ok('AI 擺好三顆，問你選邊',r[0]==3 and r[1] and r[2]=='pick3',r)
if SH: a.shot('wz_pick')
a.ev("document.querySelector('[data-sw=w]').click()"); a.wait(800); r=a.ev("[PL.cur().op.done,PL.cur().me,PL.can()]"); ok('選白棋後輪到你',r[0]==1 and r[1]==1 and r[2],r)
# 結束後的選擇
a.ev("S.nxSec='5'"); a.ev("PL.finish({w:0,r:'測試'})"); a.wait(300); r=a.ev("[!!document.querySelector('[data-e=again]'),document.querySelector('.nxC')&&document.querySelector('.nxC').textContent]"); ok('結束後有三個選項和倒數',r[0] and r[1]=='5',r)
if SH: a.shot('wz_end')
a.wait(5600); r=a.ev("[PL.cur().done,PL.cur().s.i]"); ok('倒數完自動開下一局',not r[0],r)
X(); a.ev("S.nxSec='0'"); a.ev("Home.end('wz')")
ok('SGF 檔名',a.ev("SGF.name({pb:'因因',pw:'AI',t0:new Date(2026,11,21,8,50).getTime()})")=='因因 VS AI_20261221_0850')
r=a.ev("(()=>{const s=St.make('go',{n:9});St.play(s,'E5');St.play(s,'D4');return SGF.text(s,{pb:'因因',pw:'AI',t0:Date.now(),res:{w:0,r:'白認輸'}})})()"); ok('SGF 內容有棋手和結果','PB[因因]' in r and 'PW[AI]' in r and 'RE[B+R]' in r and ';B[ee]' in r,r)
# 德州：½ 資金、代打自動下一局、紀錄浮窗
a.ev("S.nxSec='5';S.ptSpeed='fast';S.ptSp='fast';S.voice=false;S.ptLim=0"); a.ev("PT.open('te',{o:{...PT.optDef('te'),lim:0}})"); a.wait(600); a.ev("sheets.slice().reverse().forEach(x=>{if(x!==PT.me){const b=x.foot&&x.foot.querySelector('.pri');b?b.click():x.close()}})")
a.pg.wait_for_function("PT.v&&PT.v.act",timeout=30000); a.wait(400)
r=a.ev("[...document.querySelectorAll('.teS button')].map(b=>b.textContent)"); ok('有 ½ 資金按鈕，在全下左邊','½ 資金' in r and r.index('½ 資金')==len(r)-2,r)
if SH: a.shot('te_btn')
a.ev("CLK.afk(1)"); a.pg.wait_for_function("REC.list().filter(x=>x.k==='te'&&x.t>=PT.t0).length>=2",timeout=120000); ok('代打會自動接下一局',True)
a.ev("HLOG.open()"); a.wait(300); n=a.ev("document.querySelectorAll('.hlR').length"); ok('紀錄浮窗列出這一桌的牌局',n>=2,n)
if SH: a.shot('hlog_list')
a.ev("document.querySelector('.hlR').click()"); a.wait(500); r=a.ev("[document.querySelectorAll('.hlHd>div').length,document.querySelector('.hlHd').textContent.slice(0,80)]"); ok('看得到每個人的手牌',r[0]==4 and '看不到' not in r[1],r)
cov=a.ev("""(()=>{const e=document.querySelector('.hlP'),r=e.getBoundingClientRect();let bad=0,n=0;for(let i=1;i<20;i++)for(let j=1;j<20;j++){const x=r.left+r.width*i/20,y=r.top+r.height*j/20;n++;const t=document.elementFromPoint(x,y);if(t&&!e.contains(t))bad++}return bad})()"""); ok('浮窗沒有被蓋住',cov==0,cov)
if SH: a.shot('hlog')
a.ev("document.querySelector('[data-h=p]').click()"); a.wait(200); ok('可以往回看',a.ev("HLOG.i")>=0)
a.ev("CLK.afk(0)")
E2=[e for e in a.err if 'GL Driver' not in e]; print('錯誤',E2[:4]); print('失敗',F); a.close(); sys.exit(bool(F or E2))
