"""v3.41 名字登記和管理者玩家清單：nm41.py [寬x高]。三支手機：甲、乙、管理者（同一個模擬中繼站）"""
import sys,time,json
from net import *
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x')); bad=0; KEY=open('/home/claude/key/admin_key.txt').read().strip()
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def until(x,js,ms=15000):
    t=time.time()
    while time.time()-t<ms/1000:
        if x.ev(js): return True
        x.wait(200)
    return False
I="S.sound=false;S.voice=false;S.t3d=false;S.lbOk=3;"
a=mk(w=W,h=H); b=mk(a.p,w=W,h=H); c=mk(a.p,w=W,h=H)
# 規則
ok('可以用符號和表情、最多十個字',a.ev("NM.fix('小 明★_A-1!😀Ｂ２３４５６')")=='小明★_A-1!😀B',a.ev("NM.fix('小 明★_A-1!😀Ｂ２３４５６')")); ok('危險和看不見的字會拿掉',a.ev("NM.fix('<b>&\"\\'`小\\u200b\\u202e\\u2800\\u05be明👍🏽')")=='b小明👍',a.ev("NM.fix('<b>&\"\\'`小\\u200b\\u202e\\u2800\\u05be明👍🏽')")); ok('只有符號不行、夾符號也擋得住',a.ev("NM.bad('★★☆')&&NM.bad('管★理★員')&&NM.bad('幹*你*娘')&&!NM.bad('小明★')&&!NM.bad('꧁阿寶꧂')")); ok('顯示別人的名字也有符號',a.ev("SAFE.nm('꧁阿寶꧂😺','x')")=='꧁阿寶꧂😺'); ok('大小寫、全形算同一個',a.ev("NM.key('Ｉａｎ')===NM.key('ian')&&NM.key('IAN')===NM.key('ian')"))
ok('保留字不能用',a.ev("NM.bad('官方管理員')&&NM.bad('客服小明')&&!NM.bad('小明123')"))
# 自動取名
a.ev("()=>{"+I+"S.nick='';delete S.nk;LB.up();0}"); ok('自動取名＋流水號',until(a,"()=>NM.ok()&&/^[\\u4e00-\\u9fff]{4,5}001$/.test(S.nick)"),a.ev("S.nick")); n1=a.ev("S.nick"); base=n1[:-3]
b.ev("n=>{"+I+"S.nick=n+'001';S.nka=1;LB.up();0}",base); ok('同一個隨機名字，流水號往後排',until(b,f"()=>NM.ok()&&S.nick==='{base}002'"),b.ev("S.nick"))
ok('兩個人都看得到對方的名字',until(a,f"()=>Object.values(LB.P).some(p=>p.n==='{base}002')") and until(b,f"()=>Object.values(LB.P).some(p=>p.n==='{n1}')"),[a.ev("Object.values(LB.P).map(p=>p.n)"),b.ev("Object.values(LB.P).map(p=>p.n)")])
# 先搶先贏
ok('甲改名小明',a.ev("()=>NM.set('小明')")==True and a.ev("S.nick")=='小明'); ok('乙不能用小明',b.ev("()=>NM.set('小明')")==False and b.ev("S.nick")==base+'002'); ok('有說明原因','已經有人用了' in (b.ev("document.querySelector('#toast')?.textContent") or ''))
ok('改名後舊名字放出來',b.ev("n=>NM.set(n)",n1)==True and b.ev("S.nick")==n1,b.ev("S.nick"))
ok('空白會去掉再比對',b.ev("()=>NM.set('小 明')")==False); ok('符號不同算不同名字',b.ev("()=>NM.set('小明★')")==True and b.ev("S.nick")=='小明★' and b.ev("NM.ok()")); ok('對方看得到符號',until(a,"()=>Object.values(LB.P).some(p=>p.n==='小明★')"),a.ev("Object.values(LB.P).map(p=>p.n)"))
r=a.ev("()=>{window.__r=null;NM.set('大俠').then(x=>__r=x);0}"); r=b.ev("()=>{window.__r=null;NM.set('大俠').then(x=>__r=x);0}"); until(a,"()=>__r!==null"); until(b,"()=>__r!==null"); a.wait(1800); b.wait(300)
ra,rb=a.ev("[__r,S.nick,NM.ok()]"),b.ev("[__r,S.nick,NM.ok()]"); ok('同時搶同一個名字只有一個成功',(ra[1]=='大俠')!=(rb[1]=='大俠') and ra[2] and rb[2],[ra,rb])
a.ev("()=>NM.set('阿甲')"); b.ev("()=>NM.set('阿乙')"); ok('各自改名',a.ev("S.nick")=='阿甲' and b.ev("S.nick")=='阿乙')
# 舊版撞名：已經用了那個名字又上線
d=mk(a.p,w=W,h=H); d.ev("()=>{"+I+"S.nick='阿甲';LB.up();0}"); ok('後來的人撞名會換成隨機名字',until(d,"()=>NM.ok()&&S.nick!=='阿甲'"),d.ev("S.nick")); ok('有通知他',until(d,"()=>/已經有人先用了/.test(document.body.innerText)",4000)); ok('甲不受影響',a.ev("S.nick")=='阿甲')
ok('沒登記的撞名顯示代碼',a.ev("()=>NM.uq('阿甲','ZZZZZZZZZZZZ',0)")=='棋友ZZZZZZ')
# 中繼站弄丟
k=a.ev("NM.my()"); d.ev("k=>{LB.put('bdojo/nr1/'+k,'',1);0}",k); a.wait(300); a.ev("NM.pt=0;0"); d.ev("k=>{LB.put('bdojo/nr1/'+k,'',1);0}",k); a.wait(3000); ok('登記單被清掉會補回去',('bdojo/nr1/'+k).encode() in RET)
# 重新安裝：同一支手機接回名字
r=b.ev("""async()=>{GUARD.dv='0123456789abcdef';await NM.claim('阿乙');const u0=LB.me;LB.down();await sleep(500);await IDB.del('kv','lb');LB.D=null;LB.ldg=null;LB.me='';S.nk=null;await LB.load();const x=await NM.claim('阿乙');return [x,u0!==LB.me,S.nick,NM.ok()]}"""); ok('重裝後接回原本的名字',r==[1,True,'阿乙',True],r); b.ev("LB.up();0")
# 管理者
c.ev("()=>{"+I+"0}"); c.ev("async k=>{await IDB.put('kv','admk',await GUARD.key(k));0}",KEY); c.ev("()=>{LB.up();0}"); ok('管理者上線',until(c,"()=>LB.live()&&!!GUARD.A&&NM.ok()"))
ub,ua=b.ev("LB.me"),a.ev("LB.me"); ok('清單有甲乙',until(c,f"()=>NM.PL&&NM.PL['{ua}']&&NM.PL['{ub}']&&NM.PL['{ua}'].n==='阿甲'&&NM.PL['{ub}'].n==='阿乙'"),c.ev("NM.PL&&Object.values(NM.PL).map(p=>p.n)"))
for x in (a,b): x.ev("()=>{NM.it=0;NM.is='';NM.info();0}")
ok('解得開玩家資料',until(c,f"()=>NM.PL['{ua}'].ap===APP_VER"),c.ev(f"NM.PL['{ua}']")); ok('中繼站上看不到內容',not any(b'APP_VER' in v or a.ev("APP_VER").encode() in v for kk,v in RET.items() if kk.startswith(b'bdojo/pi1/')))
ok('名字認證',until(a,"()=>JSON.parse(S.nk.r).g",12000)); 
f=d.ev("""async n=>{const at=NM.T0+1,tp=NM.TP+NM.key(n),r=await LB.pk(tp,{t:'nr',n,at,ts:Date.now(),i:0});LB.put(tp,r,1);return 1}""",'阿甲'); a.wait(3500); ok('認證過的名字，假造登記時間也搶不走',a.ev("S.nick")=='阿甲' and a.ev("NM.ok()"),a.ev("S.nick"))
c.ev("()=>{GUARD.admin();0}"); c.wait(900); 
if c.ev("!document.querySelector('.plW')"): c.tap('[data-t=pl]'); c.wait(500)
ok('後台有玩家清單',c.ev("document.querySelectorAll('.plL .adR').length")>=4,c.ev("document.querySelector('.plW')?.innerText.slice(0,200)")); c.pg.screenshot(path='/tmp/v37/nm_l.png')
ok('在線燈',c.ev(f"!!document.querySelector('[data-pu=\"{ua}\"] .plA u.on')")); c.pg.fill('.plQ input','阿甲'); c.wait(500); ok('搜尋',c.ev("document.querySelectorAll('.plL .adR').length")==1); c.wait(1000); ok('搜尋框不會被清掉',c.ev("document.querySelector('.plQ input').value")=='阿甲')
c.pg.fill('.plQ input',ub[:6]); c.wait(400); ok('用代碼搜尋',c.ev(f"!!document.querySelector('[data-pu=\"{ub}\"]')")); c.pg.fill('.plQ input',''); c.wait(300)
a.ev("LB.down();0"); ok('離線後燈會熄',until(c,f"()=>!document.querySelector('[data-pu=\"{ua}\"] .plA u.on')",9000)); c.ev(f"document.querySelector('[data-pu=\"{ub}\"]').click()"); c.wait(700); ok('玩家資料頁',c.ev("document.querySelectorAll('.plG>div').length")==9); c.pg.screenshot(path='/tmp/v37/nm_o.png')
o=c.ev("()=>[...document.querySelectorAll('.plB .btn')].filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.textContent)"); ok('按鈕文字沒有超出',o==[],o)
c.tap('.plB [data-a=rn]'); c.wait(500); c.ev("()=>{[...document.querySelectorAll('.dlg button')].pop().click();0}"); ok('要求改名：乙換成隨機名字',until(b,"()=>S.nick!=='阿乙'&&NM.ok()"),b.ev("S.nick")); ok('清單記得以前的名字',until(c,f"()=>NM.PL['{ub}'].nh.includes('阿乙')"),c.ev(f"NM.PL['{ub}'].nh"))
c.tap('.plB [data-a=bn]'); c.wait(500); c.tap('[data-d="7"]'); ok('從清單停權',until(b,"()=>!!GUARD.me()")); ok('清單顯示停權',until(c,f"()=>GUARD.ban('{ub}')")); c.wait(500); c.tap('.plB [data-a=fr]'); c.wait(500); c.ev("()=>{[...document.querySelectorAll('.dlg button')].pop().click();0}"); ok('解除停權',until(c,f"()=>!GUARD.ban('{ub}')"))
# 欄位
d.ev("()=>{PF.edit();0}"); d.wait(900); d.pg.fill('#pfN','測 試★<名>'); d.wait(200); ok('不能用的字會自動去掉',d.ev("document.querySelector('#pfN').value")=='測試★名'); d.tap('.nmF [data-nmd]'); d.wait(200); v=d.ev("document.querySelector('#pfN').value"); ok('骰子換名字',len(v)>=7,v); d.pg.screenshot(path='/tmp/v37/nm_p.png'); d.ev("()=>{sheets[sheets.length-1].foot.querySelector('button').click();0}"); ok('儲存後就是新名字',until(d,f"()=>S.nick==='{v}'&&NM.ok()"),d.ev("S.nick"))
e=mk(a.p,w=W,h=H); e.ev("()=>{S.sound=false;S.voice=false;S.t3d=false;S.nick='阿甲';LB.open2();0}"); e.wait(900); e.pg.screenshot(path='/tmp/v37/nm_n.png'); e.ev("()=>{sheets[sheets.length-1].foot.querySelector('button').click();0}"); e.wait(6000); ok('第一次進大廳：撞名會擋下來',not e.ev("S.lbOk") and e.ev("sheets.length")>0,e.ev("[S.lbOk,S.nick]")); e.pg.fill('#lbN','阿戊'); e.ev("()=>{sheets[sheets.length-1].foot.querySelector('button').click();0}"); ok('換一個就能進去',until(e,"()=>S.lbOk===3&&NM.ok()&&S.nick==='阿戊'"),e.ev("[S.lbOk,S.nick]"))
for x,n in ((a,'a'),(b,'b'),(c,'c'),(d,'d'),(e,'e')):
    E=[str(y)[:200] for y in x.err if 'net::' not in str(y) and 'WebSocket' not in str(y)]; 
    if E: ok(n+' 沒有錯誤',False,E[:3])
print('問題',bad)
