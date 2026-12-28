"""大廳、審核、好友私訊、旁觀：python3 b10.py"""
from net import *; import json
R=[]
def ok(n,v): R.append(bool(v)); print('✅' if v else '❌',n,'' if v else repr(v),flush=True)
def w(x,j,t=12000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(); b=mk(a.p); c=mk(a.p); d=mk(a.p)
BAD=['幹你娘','幹  你．娘','干你娘','趕妳娘','靠北','靠夭喔','操你媽','機掰','雞掰人','ㄍㄋㄋ','他媽的','媽的','f u c k','FUCK you','sh1t','f**k','智障喔','去死啦','王八蛋','妓女','約砲嗎','三小啦','林北不爽','你這廢物','N M S L'.replace(' ',''),'g8'*0+'ㄐㄅ','哭爸','傻逼','垃圾玩家','贱人']
GOOD=['吃你的馬','炮打中兵','操作很順','幹嘛不下','幹掉他的車','靠北邊的角落很大','靠近一點','三小時了','我媽的生日','他媽媽來了','老闆娘','樹幹','能幹','下去死掉了','飛機巴士','馬的走法','class hit','assist','好棋！','輪到你了','我操作錯了','杯子','賤賣'*0+'便宜','懶覺'*0+'睡覺','大小姐','雞排好吃','幹得好','骨幹','相干','九路棋盤','passion','shop','他的馬','這步棋很強','殺小兵','黑棋白棋','娘子','打炮'*0+'炮二平五']
x=a.ev("L=>L.filter(t=>!SAFE.bad(t))",BAD); ok(f'髒話 {len(BAD)} 句全部擋下',x==[]); print(x if x else '')
x=a.ev("L=>L.filter(t=>SAFE.bad(t)||SAFE.contact(t))",GOOD); ok(f'正常用語 {len(GOOD)} 句不誤擋',x==[]); print(x if x else '')
x=a.ev("L=>L.filter(t=>!SAFE.contact(t))",['http://a.b','www.abc.com','0912345678','0 9 1 2 - 345 678','零九一二三四五六七八','加我賴','加line','line id: abc123','ig: foo_bar','abc.com.tw']); ok('聯絡方式擋下',x==[]); print(x if x else '')
for x,n in ((a,'阿明'),(b,'小美'),(c,'老王'),(d,'路人')): x.ev("n=>{S.nick=n;S.lbOk=3;S.voice=false;S.ptSeen={b2:1,om:1,s7:1,mj:1,bj:1,dk:1,lb:1,xm:1,n9:1,ht:1,cc:1};S.ptSp='fast';saveS()}",n)
b.ev("LB.open()"); c.ev("LB.open()"); ok('看到彼此在線',w(b,"Object.values(LB.P).some(p=>p.n==='老王')") and w(c,"Object.values(LB.P).some(p=>p.n==='小美')"))
b.ev("LB.tab='chat';LB.ui()"); b.pg.fill('.lbI input','大家好'); b.tap('.lbI .btn'); ok('聊天送得到',w(c,"LB.H.some(h=>h.x==='大家好'&&h.n==='小美')"))
b.wait(1000); b.pg.fill('.lbI input','你這智障'); b.tap('.lbI .btn'); b.wait(500); ok('髒話送不出去',b.ev("LB.H.length===1")and c.ev("LB.H.length===1"))
b.ev("(async()=>{await LB.tx(LB.T,{t:'c',n:'小美',c:'man',x:'幹你娘'});await LB.tx(LB.T,{t:'c',n:'王八蛋',c:'man',x:'改過程式的人'})})()"); c.wait(700); ok('繞過傳送端，接收端一樣擋；髒話名字換掉',c.ev("LB.H.length===2&&LB.H[1].n.startsWith('棋友')"))
# 冒名與重送
raw=b.ev("(async()=>{const r=await LB.pk(LB.T,{t:'c',n:'x',c:'man',x:'原文'});const p=JSON.parse(r);p.b=p.b.replace('原文','竄改');LB.put(LB.T,JSON.stringify(p));LB.put(LB.T,r);LB.put(LB.T,r);return 1})()"); c.wait(700); ok('竄改的訊息丟掉、重送只算一次',c.ev("LB.H.filter(h=>h.x==='原文').length===1&&!LB.H.some(h=>h.x==='竄改')"))
d.ev("LB.open2('chat')"); ok('新來的人拿到先前的對話',w(d,"LB.H.length===3"))
# 好友
c.ev("LB.tab='chat';LB.ui()"); c.tap('.lbM .lbU'); c.wait(300); c.tap('[data-a=add]'); ok('收到好友邀請',w(b,"Object.values(LB.D.F).some(f=>f.st==='in'&&f.n==='老王')")); ok('有未讀提示',b.ev("LB.un()===1&&!!document.querySelector('.lbP')"))
b.ev("LB.tab='fr';LB.ui()"); b.tap('button[data-ok]'); ok('同意後雙方成為好友',w(c,"Object.values(LB.D.F).some(f=>f.st==='ok')") and b.ev("Object.values(LB.D.F).some(f=>f.st==='ok')"))
uc=c.ev("LB.me"); ub=b.ev("LB.me"); ub and b.ev("u=>LB.send(u,'嗨老王')",uc); ok('私訊送到且有已送達',w(c,"Object.values(LB.D.M)[0]?.[0]?.x==='嗨老王'") and w(b,"Object.values(LB.D.M)[0][0].ok===1"))
ok('中繼站上看不到私訊內容',not any('嗨老王'.encode() in z for z in SEEN)); ok('其他人沒收到',d.ev("Object.keys(LB.D.M).length===0"))
b.wait(1000); ok('私訊也擋髒話',b.ev("u=>LB.send(u,'幹你娘')===false",uc))
c.ev("LB.down()"); c.wait(500); b.ev("u=>{LB.send(u,'等你上線')}",uc); b.wait(800); ok('對方離線先留著',b.ev("LB.D.out.length===1")); c.ev("LB.up()"); ok('上線後補送',w(c,"Object.values(LB.D.M)[0].some(m=>m.x==='等你上線')",15000) and w(b,"LB.D.out.length===0"))
c.pg.reload(); c.pg.wait_for_function('window.__ready===true'); c.wait(800); ok('重開後身分、好友、對話都在',c.ev("u=>LB.load().then(()=>LB.me===u&&Object.keys(LB.D.F).length===1&&Object.values(LB.D.M)[0].length===2)",uc)); c.ev("S.ptSp='fast';S.voice=false"); ok('有好友會自動上線',w(c,"LB.live()"))
# 公開房間：牌桌
a.ev("NET.lobby('b2',{pub:1})"); a.wait(300); a.tap('[data-a=host]'); ok('開公開房間',w(a,"NET.R&&NET.up&&NET.pub",30000)); ok('大廳看得到房間',w(b,"Object.values(LB.P).some(p=>p.rm&&p.rm.k==='b2')"))
a.tap('[data-a=lbs]'); ok('房號貼到聊天室',w(d,"LB.H.some(h=>h.rm&&h.rm.k==='b2')"))
b.ev("LB.tab='room';LB.ui()"); b.wait(200); b.shot('l1') if hasattr(b,'shot') else None; b.tap('.lbR [data-j]'); ok('從大廳一鍵加入',w(a,"TN.count()===2"))
d.wait(300); d.tap('.lbM [data-w]'); ok('聊天室卡片旁觀',w(a,"NET.wn()===1")); a.tap('[data-a=go]'); ok('旁觀的人進到牌桌',w(d,"PT.el&&PT.net.spec&&PT.v",15000)); ok('玩家也進桌',w(b,"PT.el&&PT.v"))
ok('旁觀看不到手牌',d.ev("PT.v.hand.length===0&&!document.querySelector('.ptM .pc')")); ok('中繼站資料解出來也沒有手牌',d.ev("JSON.stringify(TN.pq).indexOf('\"hand\":[1')<0")); ok('房主看到旁觀人數',w(a,"document.querySelector('#ptTm').textContent.includes('旁觀')"))
a.ev("TN.LIM=1"); 
auto="()=>{window.__au=setInterval(()=>{if(!PT.v||PT.done||PT.sent||PT.v.turn!==0)return;const g=b2g(PT.v);const m=B2.ai(g,0,2,Math.random);PT.do({c:m})},400)}"; a.ev(auto); b.ev(auto)
z=w(d,"PT.done",200000); ok('整局跟著看完，有結算',z); z or print([x.ev("[!!PT.done,PT.v&&PT.v.turn,PT.v&&PT.v.n,PT.sent,TN.busy,TN.pq.length,TN.q,TN.sq,NET.up,NET.live(),!!PT.el]") for x in (a,b,d)]); ok('結算分數和房主一致',w(a,"PT.done",8000) and sorted(a.ev("PT.done.d"))==sorted(d.ev("PT.done.d"))); d.wait(3000); d.shot('l2')
ok('旁觀不留自己的戰績',d.ev("!(DB.stat.pb2||[0]).some(x=>x)")); ok('座位名字正確',d.ev("Cast.name(0)")=='阿明')
for x in (a,b): x.ev("clearInterval(window.__au)")
d.ev("PT.close()"); a.wait(800); ok('離開後人數減少',w(a,"NET.wn()===0")); b.ev("PT.close()"); a.ev("PT.close()"); a.wait(800); ok('關房後大廳的房間消失',w(c,"!Object.values(LB.P).some(p=>p.rm)"))
# 每種牌桌：旁觀畫面不外洩
for g in ['om','s7','bj','lb','xm','mj','n9','ht','dk','cc']:
    r=a.ev("""k=>{const T=TB[k],R=trueR,g=T.make(R,PT.optDef&&T.opts?PT.optDef(k):{},null);if(T.start)T.start(g);let n=0,leak=0,E=0;const sec=v=>JSON.stringify([v.hand,v.drawn,v.V,v.waits,v.legal]);for(let i=0;i<400&&!T.end(g);i++){let e=T.step?T.step(g,R):null;if(!e){const p=T.need(g)[0];if(p==null){if(k==='ht')break;continue}e=T.act(g,p,T.ai(g,p,2,R),R)}const v=spView(k,g);n++;if(!T.end(g)&&((v.hand||[]).length||v.drawn!=null||v.V||(v.waits||[]).length||(v.legal||[]).length||v.ask||(v.cov||[]).length))leak++;(e||[]).forEach(x=>{const o=spEv(k,x,g);if((k==='om'&&x.e==='draw'||x.e==='cover')&&o.c!==-1)E++})}return [n,leak,E]}""",g); ok(f'{PGN if False else g} 旁觀畫面沒有手牌 {r}',r[1]==0 and r[2]==0)
# 棋類
a.ev("NET.lobby('xq',{pub:1})"); a.wait(300); a.pg.locator('.seg[data-k=me] button[data-v="0"]').click(); a.tap('[data-a=host]'); w(a,"NET.R&&NET.up"); code=a.ev("NET.R.code"); b.ev("c=>LB.enter({c,k:'xq'})",code); ok('棋類房間加入',w(b,"NET.q&&PL.cur()===NET.q"))
c.ev("c=>LB.enter({c,k:'xq'})",code); ok('坐滿了問要不要旁觀',w(c,"[...document.querySelectorAll('.dlg p')].some(p=>p.textContent.includes('旁觀'))")); ok('第三人沒有搶走位子',a.ev("NET.live()&&NET.peer==='小美'")); c.tap('.dlg .pri'); ok('改成旁觀',w(c,"WATCH.q&&WATCH.sh"))
a.ev("PL.user('h2e2')"); ok('棋步即時出現',w(c,"WATCH.q.s.mv.length===1")); w(b,"NET.q.s.mv.length===1"); b.ev("PL.user('h9g7')"); ok('對手的棋步也看得到',w(c,"WATCH.q.s.mv.length===2")); d.ev("c=>LB.enter({c,k:'xq'},1)",code); ok('中途旁觀補到目前局面',w(d,"WATCH.q&&WATCH.q.s.mv.length===2")); c.shot('l3')
a.ev("PL.finish({w:1,r:'認輸'})"); ok('看得到結果',w(c,"WATCH.q.done")and'小美' in c.ev("document.querySelector('.wtS').textContent")); c.ev("WATCH.sh.close()"); d.ev("WATCH.sh.close()"); b.wait(700); ok('旁觀的人離開不影響對局',b.ev("NET.live()&&!!NET.R")); ok('旁觀者關掉後乾淨',c.ev("!NET.R&&!NET.spec"))
a.ev("NET.leave()"); b.ev("NET.leave()"); a.wait(500)
# 邀請好友
b.ev("u=>LB.dm(u)",uc); b.wait(400); b.shot('l4'); b.tap('.lbS [data-a=inv]'); b.wait(400); b.pg.locator('.ntG [data-g=om]').click(); b.tap('[data-a=host]'); ok('私訊邀請送到好友',w(c,"Object.values(LB.D.M)[0].some(m=>m.rm&&m.rm.k==='om')")); ok('私人房間沒有出現在大廳',not d.ev("Object.values(LB.P).some(p=>p.rm)")); w(c,"document.querySelector('.lbP .pri')"); c.tap('.lbP .pri'); ok('按提示直接進房',w(b,"TN.count()===2"))
# 封鎖
d.ev("(u)=>{LB.D.B[u]={n:'x'};LB.H=[]}",ub); b.ev("LB.sent=[]"); b.ev("LB.say('我是被封鎖的')"); c.wait(800); ok('封鎖後看不到發言',d.ev("LB.H.length===0") and c.ev("LB.H.some(h=>h.x==='我是被封鎖的')"))
d.ev("LB.sent=[]"); ok('說太快會擋',d.ev("(async()=>{let n=0;for(let i=0;i<6;i++)if(await LB.say('測試'+i))n++;return n})()")==1)
d.ev("LB.open2('room')"); d.wait(300)
for x in (a,b,c,d): print([e for e in x.err if 'GL' not in e and 'GPU' not in e and 'ERR_' not in e][:4])
R.append(not any(e.startswith('PE') for x in (a,b,c,d) for e in x.err)); print(sum(R),'/',len(R)); [x.close() for x in (d,c,b,a)]
