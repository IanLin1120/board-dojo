"""線上棋類的獨立對局室：不動到實戰頁、聊天和語音、離開、接回來、匯出到 AI 分析。nr42.py"""
import sys
from net import *
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=12000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
W=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else None
a=mk(); b=mk(a.p)
if W: a.pg.set_viewport_size({'width':W[0],'height':W[1]}); b.pg.set_viewport_size({'width':W[0],'height':W[1]})
SIL="(()=>{const n=4000,u=new Uint8Array(44+n),v=new DataView(u.buffer),T=(i,t)=>[...t].forEach((c,k)=>u[i+k]=c.charCodeAt(0));T(0,'RIFF');v.setUint32(4,36+n,true);T(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,8000,true);v.setUint32(28,8000,true);v.setUint16(32,1,true);v.setUint16(34,8,true);T(36,'data');v.setUint32(40,n,true);u.fill(128,44);return 'data:audio/wav;base64,'+VOX.b64(u)})()"
for x,n,c in ((a,'因因','man'),(b,'小美☆','bo')): x.ev("([n,c])=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;S.cast=[c,'jie','niu','man'];saveS();0}",[n,c])
def host(g,me=0):
    for x in (a,b): x.ev("()=>{if(NR.el)NR.quit();if(NET.R)NET.leave();sheets.slice().forEach(s=>s.close());0}")
    a.wait(500); a.ev("g=>{NET.lobby(g,{pub:0});0}",g); a.wait(400); a.pg.locator(f'.shWrap.on .seg[data-k=me] button[data-v="{me}"]').click(); a.pg.click('.shWrap.on [data-a=host] >> nth=-1'); w(a,"NET.R&&NET.up",30000); c=a.ev("NET.R.code"); b.ev("([c,g])=>{NET.lobby(g,{join:c});0}",[c,g]); r=w(a,"NR.el&&NR.q") and w(b,"NR.el&&NR.q"); a.wait(600); return r
# 我自己的實戰先下到一半
a.ev("()=>{setGame('go');showTab('Play');PL.start(PL.fresh('go',{lv:1,me:2}));for(const m of ['C3','G7','E5'])St.play(PL.cur().s,m);PL.save();PL.render();0}"); a.wait(500); me0=a.ev("PL.cur().id")
ok('進到獨立的對局室',host('go')); ok('自己的實戰沒有被換掉',a.ev("PL.cur().id")==me0 and a.ev("PL.cur().s.mv.join()")=='C3,G7,E5'); ok('房間的棋是另一局',a.ev("NR.q.id")!=me0)
ok('名字和角色',b.ev("NR.q.net.peer")=='因因' and b.ev("NR.q.net.c")=='man' and a.ev("NR.q.net.c")=='bo',[a.ev("NR.q.net"),b.ev("NR.q.net")])
a.ev("NR.user('E5')"); ok('黑的棋傳到白',w(b,"NR.q.s.mv.join()==='E5'")); b.ev("NR.user('C7')"); ok('白的棋傳到黑',w(a,"NR.q.s.mv.length===2")); a.ev("NR.user('G3')"); w(b,"NR.q.s.mv.length===3")
ok('沒有 AI 提示',not a.ev("/推薦|勝率|分析/.test(NR.el.textContent)")); a.wait(300); a.shot('nr1'); b.shot('nr2')
G="""()=>{const E=NR.el,R=e=>e.getBoundingClientRect(),k=[...E.querySelectorAll('.nrB')].map(R),o=[];if(new Set(k.map(r=>Math.round(r.width)+'x'+Math.round(r.height))).size>1)o.push('按鈕不一樣大');for(const e of E.querySelectorAll('.nrB,.nrP,.ptH .ic,.ptH .grow,canvas,.nrF')){const r=R(e);if(r.height&&(r.left<-1||r.right>innerWidth+1||r.top<-1||r.bottom>innerHeight+1))o.push('超出畫面 '+e.className+[r.left,r.top,r.right,r.bottom].map(Math.round))}
const L=[...E.querySelectorAll('.nrP,canvas,.nrK,.ptH')].map(e=>[e.className||e.tagName,R(e)]);for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const x=L[i][1],y=L[j][1];if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>2&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>2)o.push('重疊 '+L[i][0]+'／'+L[j][0])}for(const e of E.querySelectorAll('.nrB span,.nrN b,.nrN small,.nrS b'))if(e.scrollWidth>e.clientWidth+2)o.push('字放不下 '+e.textContent);return o}"""
ok('版面',a.ev(G)==[] and b.ev(G)==[],[a.ev(G),b.ev(G)])
# 聊天
a.pg.click('.nrK [data-r=chat]'); a.wait(500); a.shot('nrchat'); a.pg.click('.shWrap.on [data-q] >> nth=1'); ok('快捷短語',w(b,"NCH.L.length===1&&!!document.querySelector('.nrU1')")); b.wait(300); b.shot('nrsay'); ok('對方按鈕有未讀數字',b.ev("(document.querySelector('.nrK [data-r=chat] em')||{}).textContent")=='1')
a.wait(1600); a.ev("()=>NCH.post('這一手下得真好')"); ok('打字',w(b,"NCH.L.length===2&&NCH.L[1].x==='這一手下得真好'")); a.wait(1600); ok('不雅字眼和電話送不出去',not a.ev("NCH.post('打給我 0912345678')"))
b.ev("()=>{window.__pl=[];VOX.play=async x=>{__pl.push(x);return true};0}"); a.ev("async()=>{await NCH.voice(%s,1.5);0}"%SIL); ok('語音留言傳到、自動播放',w(b,"NCH.L.some(m=>m.a)&&__pl.length===1")); b.pg.click('.nrF [data-v]'); ok('可以再聽一次',w(b,"__pl.length===2")); a.shot('nrvoice')
b.ev("()=>{NCH.mu=1;0}"); n=b.ev("NCH.L.length"); a.wait(1600); a.ev("()=>NCH.post('有聽到嗎')"); a.wait(900); ok('可以不接收對方訊息',b.ev("NCH.L.length")==n); b.ev("()=>{NCH.mu=0;0}")
# 悔棋、重新整理後接回來
a.ev("void NET.req('undo')"); w(b,"sheets.length&&/悔棋/.test(sheets[sheets.length-1].el.textContent)"); b.tap('.dlg [data-a="1"]'); ok('悔棋雙方一致',w(a,"NR.q.s.mv.length===2") and w(b,"NR.q.s.mv.length===2")); a.wait(300); a.ev("NR.user('G7')"); w(b,"NR.q.s.mv.length===3"); b.ev("NR.user('C3')"); w(a,"NR.q.s.mv.length===4"); b.wait(600)
b.pg.reload(); b.pg.wait_for_function('window.__ready===true'); b.ev("()=>{sheets.slice().forEach(x=>x.close());showTab('Home');0}"); b.wait(500); ok('重開後首頁有「線上對局」',b.ev("!!document.querySelector('[data-nrgo]')")); b.shot('nrhome'); ok('實戰頁沒有「重新連線」',b.ev("()=>{setGame('go');showTab('Play');return !/重新連線/.test(document.querySelector('#pgPlay').textContent)}")); b.ev("()=>{NET.lobby('go');0}"); b.wait(400); b.shot('nrlob'); a.ev("NR.user('G5')"); b.pg.click('[data-a=back]'); ok('按「回到房間」接回來並補上棋步',w(b,"NR.el&&NR.q.s.mv.length===5",15000))
# 雙方虛手數子、匯出
b.ev("NR.user('虛手')"); w(a,"NR.q.s.mv.length===6"); a.ev("NR.user('虛手')"); w(b,"NR.q.s.mv.length===7"); ok('房主數子',w(a,"sheets.length&&/數子/.test(sheets[sheets.length-1].el.textContent)",20000)); a.wait(300); a.pg.get_by_text('確認結果').click(); w(b,"NR.q.done||sheets.some(s=>/算的不一樣/.test(s.el.textContent))"); b.ev("()=>{const s=sheets.find(s=>/算的不一樣/.test(s.el.textContent));if(s)[...s.el.querySelectorAll('button')].find(x=>x.textContent.trim()==='同意').click()}"); ok('結果同步',w(b,"NR.q.done") and a.ev('NR.q.done.r')==b.ev('NR.q.done.r')); a.wait(700); a.shot('nrend'); b.shot('nrend2'); ok('結束後版面',a.ev(G)==[] and b.ev(G)==[],[a.ev(G),b.ev(G)]); ok('兩邊都存進紀錄',a.ev("DB.recs[0].id===NR.q.id&&DB.recs[0].net==='小美☆'") and b.ev("DB.recs[0].net==='因因'"))
a.pg.click('.nrK [data-r=again]'); w(b,"sheets.length&&/再來一盤/.test(sheets[sheets.length-1].el.textContent)"); b.tap('.dlg [data-a="1"]'); ok('再來一局交換先後',w(a,"!NR.q.s.mv.length&&NR.q.me===1") and w(b,"!NR.q.s.mv.length&&NR.q.me===0"))
b.ev("NR.user('E5')"); w(a,"NR.q.s.mv.length===1"); a.ev("NR.user('C5')"); w(b,"NR.q.s.mv.length===2"); a.pg.click('.nrK [data-r=res]'); a.wait(300); a.pg.click('.dlg [data-a="1"]'); ok('認輸同步',w(b,"NR.q.done&&NR.q.done.w===NR.q.me")); b.wait(400); b.shot('nrwin')
a.pg.click('.nrK [data-r=ana]'); a.wait(400); a.pg.click('.dlg [data-a="1"]'); ok('匯出到 AI 分析',w(a,"!NR.el&&curTab==='Ana'&&AN.cur().s.mv.join()==='E5,C5'")); a.wait(600); ok('匯出後自己的實戰還在',a.ev("()=>{showTab('Play');return PL.cur().id}")==me0); ok('對方看到離開',w(b,"/已離開|等對方/.test(NR.el.textContent)"))
b.ev("()=>{REC.sheet('go');0}"); b.wait(500); b.shot('nrrec'); b.pg.click('.shWrap.on [data-o] >> nth=0'); b.wait(500); b.shot('nrrec2'); ok('紀錄選單有匯出',b.ev("/匯出到 AI 分析/.test(document.body.textContent)"))
# 其他棋
for g,m in (('xq',['h2e2','h9g7']),('chess',['f2f3','e7e5','g2g4','d8h4']),('sg',[]),('ot',['d3']),('ck',[])):
    ok(g+' 進房間',host(g)); 
    if g=='ot': m=[a.ev("St.all?null:null") or a.ev("(()=>{const G=St.pos(NR.q.s);return G.uci(G.legal()[0])})()")]
    if g in ('ck','sg'): m=[a.ev("(()=>{const G=St.pos(NR.q.s);return G.uci(G.legal()[0])})()")]
    for i,x in enumerate(m): (a if i%2==0 else b).ev("m=>NR.user(m)",x); w(b if i%2==0 else a,f"NR.q.s.mv.length==={i+1}")
    ok(g+' 棋步一致',a.ev('NR.q.s.mv.join()')==','.join(m)==b.ev('NR.q.s.mv.join()'),a.ev('NR.q.s.mv')); a.wait(300); a.shot('nr_'+g); b.shot('nr_'+g+'b'); ok(g+' 版面',a.ev(G)==[] and b.ev(G)==[],[a.ev(G),b.ev(G)])
    if g=='chess': ok('將死雙方都結束',w(a,"NR.q.done") and w(b,"NR.q.done&&NR.q.done.w===NR.q.me"))
# 下到一半離開
host('xq'); a.ev("NR.user('h2e2')"); w(b,"NR.q.s.mv.length===1"); b.ev("NR.user('h9g7')"); w(a,"NR.q.s.mv.length===2"); a.ev("()=>{window.__back();0}"); a.wait(400); ok('返回鍵先問',a.ev("/離開這局/.test(document.body.innerText)")); a.pg.click('.dlg [data-a="1"]'); ok('離開後關房間、留下紀錄',w(a,"!NR.el&&!NR.sv&&DB.recs[0].g==='xq'&&!DB.recs[0].r")); 
# 舊版存檔
a.ev("async()=>{await IDB.put('kv','play:xq',{s:St.clone(DB.recs[0].s),me:0,id:'old1',t:Date.now(),net:{code:'1ABCDE',host:true,peer:'老王'}});await IDB.put('kv','play:net',null);0}"); a.pg.reload(); a.pg.wait_for_function('window.__ready===true'); ok('舊版的線上對局搬出實戰頁',a.ev("!PL.st.xq&&NR.sv&&NR.sv.net.peer==='老王'"))
for n,x in (('a',a),('b',b)): print(' ',n,[e[:260] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e][:6])
print('問題',bad); b.close(); a.close()
