"""討論區：長按留言回覆、通知欄、我留過言的文章也通知。小明發文、阿華留言、小美長按阿華的留言回覆他。
同時把阿華的設定餵給手機端核心（NtfCore），確認關掉 App 也會跳"""
import sys,time,json,threading,subprocess,socket
from net import *
import importlib.util
bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x,flush=True); bad+=not c
src=open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/ntf20.py',encoding='utf-8').read(); exec(src[src.index('class T:'):src.index("a=mk(")])
INI='window.__cfg=null;setInterval(()=>{if(window.NB&&!NB.ntf){NB.ntf=c=>{window.__cfg=c};NB.ntfAsk=()=>true;NB.ntfOk=()=>true;NB.ntfApp=()=>{};NB.ntfShow=(...x)=>{(window.__ns=window.__ns||[]).push(x)};NB.ntfGo=()=>""}},1);'
W=int(sys.argv[1]) if len(sys.argv)>1 else 356; H=int(sys.argv[2]) if len(sys.argv)>2 else 732
a=mk(w=W,h=H,scale=1); b=mk(a.p,init=INI,w=W,h=H,scale=2); d=mk(a.p,w=W,h=H,scale=2)
def until(x,js,ms=12000):
    t=time.time()
    while time.time()-t<ms/1000:
        if x.ev(js): return True
        x.wait(200)
    return False
for x,n,c in ((a,'小明','man'),(b,'阿華','gin'),(d,'小美','mi')): x.ev("([n,c])=>{S.nick=n;S.lbOk=2;S.sound=false;S.voice=false;S.t3d=false;S.cast=[c,'jiao','yue','man'];S.ntf={ask:1};saveS();LB.open2('fo')}",[n,c]); x.wait(300)
for x in (a,b,d): ok('連上大廳',until(x,"()=>LB.sv>0"))
a.ev("async()=>{await FO.open();FO.write({g:'go',k:'ask',ti:'這塊怎麼活'})}"); a.wait(900); a.ev("()=>sheets[sheets.length-1].foot.querySelector('.btn').click()"); ok('小明發文',until(b,"()=>Object.keys(FO.P).length===1"))
def say(x,t): x.ev("t=>{const i=sheets[sheets.length-1].body.querySelector('.lbI input');i.value=t;i.closest('form').requestSubmit()}",t); x.wait(500)
b.ev("()=>FO.view(Object.keys(FO.P)[0])"); b.wait(700); say(b,'先扳再立，角上有兩眼'); b.ev("LB.sent=[]"); ok('小明收到「有人回答」',until(a,"()=>NT.L().length===1&&NT.L()[0].k==='re'"),a.ev("NT.L()"))
for i in range(5): say(b,'補充一下第%d點：這裡要小心對方的撲，不能急著吃'%(i+1)); b.ev("LB.sent=[]")
b.ev("()=>{sheets.slice().forEach(s=>s.close())}"); b.wait(500)
d.ev("()=>FO.view(Object.keys(FO.P)[0])"); until(d,"()=>document.querySelectorAll('.foCm').length===6"); d.wait(500)
# 長按第一則
r=d.ev("()=>{const e=document.querySelector('.foCm p');e.scrollIntoView({block:'center'});const b=e.getBoundingClientRect();return [b.left+20,b.top+10]}"); d.wait(300); r=d.ev("()=>{const b=document.querySelector('.foCm p').getBoundingClientRect();return [b.left+20,b.top+10]}")
d.pg.mouse.move(*r); d.pg.mouse.down(); d.wait(250); ok('還沒按夠久不會觸發',d.ev("document.querySelector('.foTo').hidden")); d.wait(400); d.pg.mouse.up(); d.wait(300); ok('長按後出現「回覆 @阿華」',d.ev("!document.querySelector('.foTo').hidden&&document.querySelector('.foTo').textContent.includes('@阿華')")); ok('游標在輸入框',d.ev("document.activeElement===document.querySelector('.foV+.lbF .lbI input')")); d.shot('cm1')
say(d,'角上那手我試過，會被點死耶'); ok('留言有標註在回覆誰',d.ev("[...document.querySelectorAll('.foQt')].map(e=>e.textContent)")==['@阿華先扳再立，角上有兩眼'],d.ev("[...document.querySelectorAll('.foQt')].map(e=>e.textContent)")); ok('送出後回覆列收起來',d.ev("document.querySelector('.foTo').hidden")); d.wait(400); d.shot('cm2')
ok('阿華沒開文章也收到',until(b,"()=>NT.L().some(e=>e.k==='at')"),b.ev("NT.L()")); ok('跳出提示',b.ev("(document.querySelector('.lbP')||{}).textContent||''").startswith('↩️ 小美回覆了你'),b.ev("(document.querySelector('.lbP')||{}).textContent")); b.shot('cm3')
ok('小明也收到（是他的文章）',until(a,"()=>NT.L().filter(e=>e.k==='re').length===7"),a.ev("[NT.L().length,Object.values(FO.R)[0]&&Object.keys(Object.values(FO.R)[0]).length,LB.live(),FO.on,LB.rate]"))
d.ev("()=>document.querySelector('[data-ry]').click()"); d.wait(200); ok('「回覆」按鈕也可以',not d.ev("document.querySelector('.foTo').hidden")); d.ev("()=>document.querySelector('.foTo [data-a=nt]').click()"); ok('可以取消回覆',d.ev("document.querySelector('.foTo').hidden")); say(d,'大家覺得呢？'); ok('一般留言：阿華收到「也在…留言」',until(b,"()=>NT.L().some(e=>e.k==='jo')"),b.ev("NT.L()"))
# 通知欄
b.ev("()=>{document.querySelectorAll('.lbP').forEach(e=>e.remove());LB.open2('room')}"); b.wait(900); ok('鈴鐺有數字',b.ev("document.querySelector('.ntBl em').textContent")=='2',b.ev("document.querySelector('.ntBl em').textContent")); b.shot('cm4'); b.tap('.ntBl'); b.wait(700); ok('列出兩則',b.ev("[...document.querySelectorAll('.ntI')].map(e=>e.textContent)")and b.ev("document.querySelectorAll('.ntI.un').length")==2); b.shot('cm5')
fit=b.ev("()=>{const B=sheets[sheets.length-1].body;return [B.scrollWidth<=B.clientWidth+1,[...B.querySelectorAll('.ntX>span,.ntA b,.btn')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)]}"); ok('字放得下',fit==[True,[]],fit)
b.ev("()=>document.querySelectorAll('.ntI')[1].click()"); b.wait(1500); v=b.ev("()=>{const e=document.querySelector('.foCm.hit');if(!e)return null;const r=e.getBoundingClientRect();return [e.textContent,r.top>0&&r.bottom<innerHeight]}"); ok('點通知跳到那一句',v and '會被點死耶' in v[0] and v[1],v); b.shot('cm6')
b.ev("()=>document.querySelector('.foCm.hit .foQt').click()"); b.wait(900); v=b.ev("()=>{const e=document.querySelector('.foCm.hit');return e&&e.textContent}"); ok('點引用跳回原留言',v and '先扳再立' in v,v); b.ev("()=>{sheets[sheets.length-1].close()}"); b.wait(400); ok('看過就不亮了',b.ev("document.querySelectorAll('.ntI.un').length")==0 and b.ev("NT.n()")==0)
# 手機端
b.ev("async()=>{sheets.slice().forEach(s=>s.close());S.ntf={ask:1};await NTF.turn(true)}"); b.wait(1000); cfg=b.ev("()=>window.__cfg"); c=json.loads(cfg); ok('設定帶到手機端',c['on']==1 and len(c['J'])==1 and list(c['T'].values())==['這塊怎麼活'],cfg[:300]); b.ev("()=>LB.down()"); b.wait(500)
port=tcp(); c['br']=['127.0.0.1:%d'%port]; json.dump(c,open('/tmp/jt/cfg.json','w')); P=subprocess.Popen(['java','-cp','/tmp/jt/run','com.ian.boarddojo.T','/tmp/jt/cfg.json',str(port),'4','14000'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); O=[]; threading.Thread(target=lambda:[O.append(l.strip()) or print('   >',l.strip(),flush=True) for l in P.stdout],daemon=True).start(); a.wait(3500)
ok('以前看過的不再通知',not any(l.startswith('通知|') for l in O),O); d.ev("LB.sent=[]"); d.ev("()=>document.querySelector('[data-ry]').click()"); say(d,'我再擺一次給你看'); d.wait(1200); ok('關掉 App：有人回覆我',any('|at|' in l and '回覆了你在「這塊怎麼活」的留言：我再擺一次給你看' in l for l in O),O)
a.ev("LB.sent=[]"); a.ev("()=>FO.view(Object.keys(FO.P)[0])"); a.wait(700); say(a,'原來如此，謝謝'); a.wait(1200); ok('關掉 App：留過言的文章有新留言',any('|jo|' in l and '也在「這塊怎麼活」留言：原來如此' in l for l in O),O); x=[l.split('|')[3] for l in O if '|at|' in l]; ok('點通知帶得到那一句',x and '/' in x[0],x)
b.ev("([u,x])=>{LB.on=false;onNtfGo('at',u,x)}",[d.ev("LB.me"),x[0]]); ok('從通知點進來直接到那句',until(b,"()=>{const e=document.querySelector('.foCm.hit');return e&&e.textContent.includes('我再擺一次')}",15000)); P.wait(30)
for x,n in ((a,'a'),(b,'b'),(d,'d')): print(n,[e[:260] for e in x.err if 'GL Driver' not in e][:5])
from PIL import Image
c=Image.new('RGB',(6*W*2,H*2)) 
for i in range(6): c.paste(Image.open(f'/tmp/s_cm{i+1}.png').convert('RGB'),(i*W*2,0))
c.resize((6*W,H)).save('/tmp/s_c.jpg',quality=92); print('問題',bad); d.close(); b.close(); a.close()
