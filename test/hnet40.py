"""個人的家（連線）：兩支手機。大廳看得到、參觀、互相看到走路坐下說話、按讚留言、主人改佈置馬上更新、只給好友要加密、主人離線也能參觀、請人離開、惡意資料。hnet40.py"""
import sys,time,json
from net import *
import net
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=20000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
a=mk(); b=mk(a.p)
for x,n,c in ((a,'甲','wu'),(b,'乙','ala')): x.ev("([n,c])=>{S.nick=n;S.cast=[c,'gin','man','yo'];S.lbOk=3;S.hmT=1;S.voice=false;S.sound=false;saveS();const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced'])P[k]=()=>{};0}",[n,c])
a.ev("async()=>{await HOM.load();HOM.D.h=HR.clean(HPS.club);HOM.D.nm='甲的俱樂部';HOM.save(1);LB.up();0}"); b.ev("()=>{LB.up();0}")
ok('都上線',w(a,"LB.live()&&LB.sv",30000) and w(b,"LB.live()&&LB.sv",30000)); ua=a.ev("LB.me"); ub=b.ev("LB.me"); tp=('bdojo/hm1/'+ua).encode()
for i in range(60):
    if tp in net.RET: break
    a.wait(300)
ok('佈置有寄放在中繼站',tp in net.RET,len(net.RET.get(tp,b'')))
ok('大廳名單有「家」的旗標',w(b,"LB.P['%s']&&LB.P['%s'].hm===1"%(ua,ua),30000)); b.ev("()=>{LB.open2('home');0}"); ok('家分頁列出來',w(b,"!!document.querySelector('.lbB [data-v=\"%s\"]')"%ua,8000)); b.pg.screenshot(path='/tmp/v37/hn_tab.png'); ok('分頁沒有超出',b.ev("[...document.querySelectorAll('.lbG button')].every(e=>e.scrollWidth<=e.clientWidth+1)&&document.querySelectorAll('.lbG button').length===5"))
b.pg.click('.lbB [data-v="%s"]'%ua); ok('進到甲的家',w(b,"HOM.el&&HR.Z&&HR.Z.P.me&&HR.Z.P.me.d",25000)); ok('家具一樣多',b.ev("HR.Z.h.I.length")==a.ev("HOM.D.h.I.length"),b.ev("HR.Z.h.I.length")); ok('標題是他取的名字',b.ev("$('.hm8 .ptH b').textContent")=='甲的俱樂部'); ok('主人不在房間裡，分身在家',w(b,"HR.Z.P['%s']&&HR.Z.P['%s'].bot===1"%(ua,ua),8000)); ok('主人收到通知',w(a,"/來你家參觀/.test(document.body.innerText)",15000))
a.ev("()=>{HOM.mine();0}"); ok('主人回家看到乙',w(a,"HR.Z&&HR.Z.P['%s']&&HR.Z.P['%s'].d"%(ub,ub),25000)); ok('乙看到真的主人',w(b,"HR.Z.P['%s']&&!HR.Z.P['%s'].bot&&HR.Z.P['%s'].id==='wu'"%(ua,ua,ua),20000)); a.wait(4000)
b.ev("()=>{HR.go('me',8,7);HOM.move();0}"); ok('乙走路，甲看得到',w(a,"Math.hypot(HR.Z.P['%s'].x-8,HR.Z.P['%s'].z-7)<.5"%(ub,ub),15000),a.ev("[HR.Z.P['%s'].x,HR.Z.P['%s'].z]"%(ub,ub)))
b.ev("()=>{const i=HR.Z.h.I.findIndex(x=>x.k==='wing');HR.go('me',0,0,[i,0]);HOM.move();0}"); ok('乙坐下，甲看得到',w(a,"HR.Z.P['%s'].s&&HR.Z.h.I[HR.Z.P['%s'].s[0]].k==='wing'"%(ub,ub),20000)); ok('座位有人就不能再坐',a.ev("HR.taken(HR.Z.P['%s'].s[0],0,'me')"%ub))
b.ev("()=>{HOM.say({t:'sy',x:'好漂亮的家'});0}"); ok('說話',w(a,"/好漂亮的家/.test($('.hmT').textContent)",8000)); b.ev("()=>{HOM.say({t:'sy',x:'幹你娘'});0}"); a.wait(1500); ok('髒話不會顯示',not a.ev("/幹你娘/.test($('.hmT').textContent)")); a.ev("()=>{HOM.say({t:'em',k:'joy'});0}"); ok('表情',w(b,"!!document.querySelector('.hmN[data-u=\"%s\"] .hmSy.k')"%ua,8000))
for x in (a,b): x.ev("()=>{S.voice=true;window.VL=[];Vo.push=(...q)=>{VL.push(q.slice(0,3))};HOM.pkT=0;HOM.hrT={};0}")
b.ev("u=>{HOM.poke(u);0}",ua); ok('乙點甲，甲的手機也看到他開口',w(a,"VL.length===1&&VL[0][0]===HR.Z.P.me.id&&VT.H[VL[0][0]].includes(VL[0][2])&&$('.hmT').textContent.includes(VL[0][2])",8000),a.ev("VL")); ok('兩邊是同一句、同一個角色的聲音',a.ev("JSON.stringify(VL[0])")==b.ev("JSON.stringify(VL[0])"),[a.ev("VL"),b.ev("VL")])
b.wait(900); b.ev("()=>{HOM.poke('me');0}"); ok('點自己，別人也聽得到',w(a,"VL.length===2&&VL[1][0]===HR.Z.P['%s'].id"%ub,8000),a.ev("VL")); b.wait(800); b.ev("()=>{HOM.say({t:'vo',k:'zzz'});HOM.say({t:'vo',k:'hi0',w:'XXXXXXXXXXXX'});HOM.say({t:'vo',k:'hi0'});HOM.say({t:'vo',k:'hi1'});0}"); a.wait(1500); ok('亂給的、太快的不理',a.ev("VL.length")<=3,a.ev("VL"))
b.ev("()=>{HOM.talk();0}"); b.wait(600); ok('說話面板是他自己的台詞',b.ev("document.querySelectorAll('.hmSay button').length")==8); o=b.ev("[...document.querySelectorAll('.hmSay button')].filter(x=>x.scrollWidth>x.clientWidth+1||x.scrollHeight>x.clientHeight+1).length"); ok('台詞沒有超出按鈕',o==0,o); a.ev("VL.length=0;0"); b.wait(700); b.pg.click('.hmSay [data-v=nice0]'); ok('按台詞，甲聽得到',w(a,"VL.some(x=>x[1]==='h:nice0')",8000),a.ev("VL")); b.ev("()=>{HOM.say({t:'sy',x:'晚點再來'});0}"); ok('自己打的字也會用角色的音高唸',w(a,"VL.some(x=>x[1]==='x'&&x[2]==='晚點再來')",8000),a.ev("VL"))
b.pg.click('.hmN[data-u="%s"]>span'%ua); b.wait(900); ok('點名牌看檔案',b.ev("!!document.querySelector('.pfH')")); b.ev("()=>{sheets[sheets.length-1].close();0}"); b.wait(500)
b.pg.click('.hmK [data-h=like]'); ok('按讚',w(a,"HOM.lks()===1",10000)); b.wait(400); b.pg.click('.hmK [data-h=like]'); b.wait(500); ok('一天只能一次',a.ev("HOM.lks()")==1); b.ev("()=>{HOM.send(HOM.u,{x:'下次再來玩'});0}"); ok('留言',w(a,"HOM.D.G.some(g=>g.x==='下次再來玩')&&HOM.D.nw===1",10000)); a.wait(600); ok('留言有紅點',a.ev("!!document.querySelector('.hmK [data-h=book] em')"))
n=b.ev("HR.Z.h.I.length"); a.ev("()=>{HOM.editOn();HOM.edit('new',{dataset:{k:'bear'}});HOM.editOff();0}"); ok('主人改佈置，乙馬上看到',w(b,"HR.Z.h.I.length===%d&&HR.Z.h.I.some(i=>i.k==='bear')"%(n+1),20000),b.ev("HR.Z.h.I.length")); ok('留言也看得到',w(b,"HOM.V.G.some(g=>g.x==='下次再來玩')",5000))
a.ev("()=>{HOM.inv={k:'b2',at:Date.now()};NET.R=NET.R||{code:'2ABCDE'};HOM.beat();NET.R=null;0}"); ok('揪人玩的邀請',w(b,"/揪你玩大老二/.test(document.body.innerText)",10000))
a.ev("()=>{(HOM.ko=HOM.ko||{})['%s']=1;HOM.say({t:'ko',w:'%s'});HR.leave('%s');0}"%(ub,ub,ub)); ok('請他離開',w(b,"!HOM.el",10000)); a.ev("()=>{HOM.ko={};0}")
# 只給好友
a.ev("()=>{HOM.D.op=2;HOM.pub();0}"); a.wait(2500); raw=net.RET.get(tp,b'').decode('utf8','ignore'); ok('只給好友：內容看不出來','俱樂部' not in raw and 'wing' not in raw and '"op":2' in raw.replace('\\',''),len(raw)); b.ev("()=>{HOM.visit('%s');0}"%ua); ok('不是好友進不去',w(b,"/只開放給好友/.test(document.body.innerText)&&!HOM.el",15000),b.ev("[!!HOM.el,document.body.innerText.slice(-200)]"))
ka=a.ev("LB.D.k[3]"); kb=b.ev("LB.D.k[3]"); a.ev("([u,k])=>{LB.D.F[u]={n:'乙',c:'ala',k,st:'ok',at:1};LB.save();0}",[ub,kb]); b.ev("([u,k])=>{LB.D.F[u]={n:'甲',c:'wu',k,st:'ok',at:1};LB.save();0}",[ua,ka]); ok('加了好友會自動重包',w(a,"(HOM.D.pa||0)>%d"%a.ev("Date.now()"),20000)); a.wait(1500); b.ev("()=>{HOM.visit('%s');0}"%ua); ok('好友進得去',w(b,"HOM.el&&HR.Z&&HR.Z.h.I.length===%d"%(n+1),25000)); ok('加密的房間也看得到彼此',w(a,"HR.Z.P['%s']&&HR.Z.P['%s'].d"%(ub,ub),20000))
b.ev("()=>{HOM.say({t:'sy',x:'悄悄話'});0}"); ok('加密的對話',w(a,"/悄悄話/.test($('.hmT').textContent)",8000)); ok('中繼站上看不到對話',not any('悄悄話' in str(s) for s in net.SEEN))
b.ev("()=>{HOM.close();0}"); ok('離開後就不見了',w(a,"!HR.Z.P['%s']"%ub,8000)); a.ev("()=>{HOM.close();LB.down();0}"); a.wait(1500); b.ev("()=>{HOM.visit('%s');0}"%ua); ok('主人離線也能參觀',w(b,"HOM.el&&HR.Z&&HR.Z.P['%s']&&HR.Z.P['%s'].bot===1"%(ua,ua),25000),b.ev("[!!HOM.el,!!HR.Z,HR.Z&&Object.values(HR.Z.P).map(p=>[p.u,p.bot,!!p.d]),document.body.innerText.slice(-160)]")); b.wait(1500); b.pg.screenshot(path='/tmp/v37/hn_visit.png')
# 惡意資料
r=b.ev("()=>{const E=[];for(const d of [null,{},{I:'x'},{I:[[],[1],['__proto__',1,1,0,0],['constructor',1,1,0,0],['sofa3','a',NaN,9,-5],['sofa3',1e9,1e9,0,0],['win',4.5,1.7,0,99]],w:'<b>',f:'__proto__',m:'zz'},{I:Array(5000).fill(['bear',4,4,0,0])}]){try{const h=HR.clean(d);E.push([h.w,h.f,h.m,h.I.length])}catch(e){E.push('例外 '+e.message)}}return E}"); ok('亂給的資料不會出事',all(isinstance(x,list) for x in r) and r[3][0]=='navy' and r[4][3]==1,r)
for n,x in (('a',a),('b',b)): print(' ',n,[e[:220] for e in map(str,x.err) if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e and 'proxy' not in e and 'net::' not in e][:4])
print('問題',bad)
