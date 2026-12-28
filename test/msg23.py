"""v3.23：收回、修改、色情圖打馬賽克、毒品字眼、檢舉→管理者→停權→解除、名單補發。小明、阿華是好友，老師是管理者。截圖 /tmp/s_m23_*.png"""
import sys,time,json
from net import *
import net
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '356x732').split('x')); bad=0; KEY=open('/home/claude/key/admin_key.txt').read().strip()
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x,flush=True); bad+=not c
NSF="window.__ns=1;const f0=window.fetch;window.fetch=(u,...a)=>String(u).includes('nsfw.bin')?f0('http://127.0.0.1:'+location.port+'/__nsfw.bin',...a):f0(u,...a);"
import shutil,os; shutil.copy('web/nsfw.bin','web/dist/__nsfw.bin')
D1="setInterval(()=>{if(window.NB&&!NB.dev)NB.dev=()=>'%s'},1);"
a=mk(init=NSF+D1%('a'*16),w=W,h=H,scale=2); b=mk(a.p,init=NSF+D1%('b'*16),w=W,h=H,scale=2); c=mk(a.p,init=NSF,w=W,h=H,scale=2)
def shot(x,n): x.wait(350); x.pg.screenshot(path=f'/tmp/s_m23_{n}.png')
def until(x,js,ms=12000):
    t=time.time()
    while time.time()-t<ms/1000:
        if x.ev(js): return True
        x.wait(150)
    return False
c.ev("()=>{LB.open2('room')}"); c.wait(500); shot(c,'terms'); ok('第一次要先同意規範',c.ev("sheets[sheets.length-1].body.textContent.includes('檢舉')")); c.ev("sheets.slice().forEach(s=>s.close())")
for x,n in ((a,'小明'),(b,'阿華'),(c,'老師')): x.ev("n=>{S.nick=n;S.lbOk=3;S.sound=false;S.voice=false;S.t3d=false;S.dmTip=1;saveS()}",n); x.ev("()=>LB.open2('fr')")
ok('三人上線',all(until(x,"()=>LB.sv>0") for x in (a,b,c))); ua,ub=a.ev("LB.me"),b.ev("LB.me")
a.ev("u=>LB.add(u)",ub); until(b,f"()=>LB.D.F['{ua}']"); b.tap('button[data-ok]'); ok('成為好友',until(a,f"()=>LB.D.F['{ub}'].st==='ok'"))
a.ev("u=>LB.dm(u)",ub); b.ev("u=>LB.dm(u)",ua); a.wait(400)
MA=f"LB.D.M['{ub}']"; MB=f"LB.D.M['{ua}']"
def send(x,t): x.ev("LB.sent=[]"); x.ev("t=>{const i=LB.dsh.body.querySelector('.lbI input');i.value=t;i.closest('form').requestSubmit()}",t); x.wait(250)
send(a,'明天三點下棋嗎'); ok('收到',until(b,f"()=>({MB}||[]).length===1&&{MB}[0].x==='明天三點下棋嗎'"))
# 長按 → 選單 → 修改
def press(x,i):
    r=x.ev("i=>{const e=[...LB.dsh.body.querySelectorAll('.lbM[data-id]')].at(i).querySelector('div');e.scrollIntoView({block:'center'});const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+14]}",i); x.pg.mouse.move(*r); x.pg.mouse.down(); x.wait(620); x.pg.mouse.up(); x.wait(450)
press(a,-1); shot(a,'menu'); ok('長按出現選單',a.ev("[...document.querySelectorAll('[data-k] b')].map(e=>e.textContent).join()")=='複製,修改,收回,刪除',a.ev("[...document.querySelectorAll('[data-k] b')].map(e=>e.textContent)"))
a.tap('[data-k=ed]'); a.wait(450); shot(a,'edit'); ok('輸入框帶入原文',a.ev("LB.dsh.body.querySelector('.lbI input').value")=='明天三點下棋嗎'); send(a,'明天四點下棋嗎'); ok('對方看到新內容',until(b,f"()=>{MB}[0].x==='明天四點下棋嗎'&&!!{MB}[0].ed")); ok('沒有多出一則',b.ev(f"{MB}.length")==1); ok('有標示已修改',b.ev("LB.dsh.body.textContent.includes('已修改')")); ok('修改列收起來',a.ev("LB.dsh.body.querySelector('.dmE').hidden"))
send(a,'這句傳錯人了'); until(b,f"()=>{MB}.length===2"); press(a,-1); a.tap('[data-k=rc]'); ok('收回：對方看不到',until(b,f"()=>{MB}[1].rc===1&&!{MB}[1].x")); ok('收回：雙方都有提示',until(b,"()=>LB.dsh.body.textContent.includes('小明收回了一則訊息')") and a.ev("LB.dsh.body.textContent.includes('你收回了一則訊息')")); shot(b,'rc')
# 照片收回
IMG="""async ([u,h])=>{const c=document.createElement('canvas');c.width=900;c.height=700;const g=c.getContext('2d');for(let i=0;i<400;i++){g.fillStyle=`hsl(${(i*7+h)%360} 60% 60%)`;g.fillRect(i*37%900,i*53%700,90,70)}const b=await new Promise(r=>c.toBlob(r,'image/jpeg',.9));await DMM.sendImg(u,b);return 1}"""
a.ev(IMG,[ub,0]); mid=a.ev(f"{MA}.slice(-1)[0].md.id"); ok('一般照片過得了檢查',True); ok('檢查引擎有載入',a.ev("GUARD.NS.st")==2,a.ev("GUARD.NS.st")); ok('對方下載好照片',until(b,f"()=>DMM.ix&&DMM.ix['{mid}']",30000)); ok('對方照片沒有打馬賽克',until(b,f"()=>{MB}.slice(-1)[0].ck===1&&!{MB}.slice(-1)[0].bl",30000))
a.ev("([u,i])=>LB.recall(u,i)",[ub,a.ev(f"{MA}.slice(-1)[0].id")]); ok('照片收回：對方檔案也刪掉',until(b,f"()=>!DMM.ix['{mid}']&&{MB}.slice(-1)[0].rc===1") and b.ev("async id=>!(await DMM.blob(id))",mid)); ok('自己這邊也刪掉',a.ev("async id=>!(await DMM.blob(id))",mid))
# 對方離線時收回／修改
b.ev("()=>{LB.dsh.close();LB.down()}"); b.wait(900); send(a,'離線時傳錯的'); a.wait(700); a.ev("([u,i])=>LB.recall(u,i)",[ub,a.ev(f"{MA}.slice(-1)[0].id")]); send(a,'離線時打錯字'); a.wait(600); a.ev("LB.sent=[]"); a.ev("([u,i])=>LB.edit(u,i,'離線時改好了')",[ub,a.ev(f"{MA}.slice(-1)[0].id")]); a.wait(600)
b.ev("()=>LB.up()"); ok('上線後看到改好的',until(b,f"()=>{MB}.some(m=>m.x==='離線時改好了')",15000),b.ev(f"{MB}.slice(-3)")); b.wait(1500); ok('收回的那句沒有出現過',not b.ev(f"JSON.stringify({MB}).includes('傳錯的')"))
ok('順序顛倒也對',b.ev("""async([u,k])=>{const D=LB.D;LB.oper(u,{r:'zz1',d:1,at:Date.now()});return !!D.op[u+'zz1']}""",[ua,0])); b.ev("u=>{delete LB.D.op[u+'zz1']}",ua)
a.ev(f"()=>{{{MA}.slice(-1)[0].at-=9e7}}"); a.ev("()=>LB.dr()"); press(a,-1); ok('超過 24 小時不能收回',a.ev("!document.querySelector('[data-k=rc]')&&document.body.textContent.includes('超過 24 小時')")); a.ev("()=>{sheets[sheets.length-1].close()}"); a.wait(300)
# 毒品字眼
n0=a.ev(f"{MA}.length"); send(a,'有賣冰毒 一包2000'); ok('傳的人被擋下來',a.ev(f"{MA}.length")==n0); a.ev("()=>{SAFE.ill=()=>false;GUARD.img=async()=>true}"); send(a,'有賣冰毒 一包2000 面交'); b.ev("u=>LB.dm(u)",ua); ok('對方改過程式硬傳：我這邊隱藏',until(b,f"()=>{MB}.slice(-1)[0].hd===2")); b.wait(300); shot(b,'hid'); ok('畫面看不到原文',not b.ev("LB.dsh.body.textContent.includes('冰毒')"))
a.ev("([u,i])=>LB.recall(u,i)",[ub,a.ev(f"{MA}.slice(-1)[0].id")]); ok('對方想收回滅證：還能檢舉',until(b,f"()=>{MB}.slice(-1)[0].rc===1&&!!{MB}.slice(-1)[0].ev")); send(a,'要嗎 冰毒一包2000 現在有貨'); until(b,f"()=>{MB}.slice(-1)[0].hd===2")
# 疑似色情圖（用假的分數）
b.ev("()=>{GUARD.NS.run=async()=>.93}"); a.ev(IMG,[ub,120]); ok('收到疑似色情圖：打馬賽克',until(b,f"()=>{MB}.slice(-1)[0].bl===1",20000)); b.wait(400); shot(b,'blur'); ok('沒有把圖放進畫面',b.ev("()=>{const L=LB.dsh.body.querySelectorAll('.lbM');return !L[L.length-1].querySelector('img')}")); ok('傳出前也會擋',b.ev("async u=>{const c=document.createElement('canvas');c.width=c.height=300;const bl=await new Promise(r=>c.toBlob(r));try{await DMM.sendImg(u,bl);return ''}catch(e){return e.message}}",ua).startswith('這張看起來是色情'))
# 管理者
ok('錯的金鑰進不去',c.ev("async()=>{try{await GUARD.key('BDADM1.'+'A'.repeat(43)+'.'+'B'.repeat(43));return 0}catch(e){return e.message}}")=='金鑰不對'); c.ev("async k=>{await IDB.put('kv','admk',await GUARD.key(k));LB.down();await sleep(500);LB.up()}",KEY); ok('管理者上線',until(c,"()=>LB.live()&&!!GUARD.A")); c.wait(500)
b.ev("([u,i])=>GUARD.report(u,i)",[ua,b.ev(f"{MB}.slice(-2)[0].id")]); b.wait(600); b.tap('[data-r=drug]'); b.wait(200); b.ev("()=>{const t=document.querySelector('.gdN');t.value='他一直問我要不要買';t.dispatchEvent(new Event('input',{bubbles:true}))}"); shot(b,'rep'); b.ev("()=>sheets[sheets.length-1].foot.firstChild.click()"); ok('管理者收到檢舉',until(c,"()=>GUARD.R.length===1",15000)); R=c.ev("GUARD.R[0]"); print('   ',json.dumps({k:v for k,v in R.items() if k!='L'},ensure_ascii=False)[:300]); T=[m for m in R['L'] if not m['m']]
ok('簽名核對：對方每一句都驗證成功',all(m['ok'] for m in T if m['x'] or m.get('md')) and len(T)>3,[(m['x'],m['ok'],m.get('md',{}) and 1) for m in T]); ok('隱藏的原文有在裡面',any('冰毒' in m['x'] for m in T)); ok('對方收回的證據也在',any(m['rc'] and '面交' in m['x'] for m in T)); ok('中繼站上看不到內容',not any('冰毒'.encode() in s for s in net.SEEN)); ok('檢舉人知道已送達',until(b,"()=>LB.D.rq[0].ok===1")); ok('頻道上的檢舉已清掉',not any(k.startswith(b'bdojo/adm/rep/') for k in net.RET))
b.wait(300); b.ev("()=>{const s=sheets[sheets.length-1];s&&s.close&&s.close(false)}"); b.wait(300)
c.ev("()=>GUARD.admin()"); c.wait(600); shot(c,'adm'); c.tap('.adR[data-id]'); c.wait(600); shot(c,'one'); c.tap('[data-z="1"]'); c.wait(500); shot(c,'days'); c.tap('[data-d="7"]')
ok('被停權的人看到通知',until(a,"()=>!!GUARD.me()&&!!GUARD.ws&&!GUARD.ws.closed",15000)); shot(a,'wall'); ok('大廳關掉、不再上線',until(a,"()=>!LB.sh&&!LB.dsh&&LB.sv===0")); a.ev("()=>{sheets.slice().forEach(s=>s.close());LB.open2('room')}"); a.wait(700); ok('進不了大廳',a.ev("!LB.sh&&!!GUARD.ws&&!GUARD.ws.closed")); a.ev("()=>{sheets.slice().forEach(s=>s.close());NET.lobby('go')}"); a.wait(400); ok('不能開房間',a.ev("!NET.sh||NET.sh.closed||!document.querySelector('[data-a=host]')")); ok('單機可以玩',a.ev("()=>{sheets.slice().forEach(s=>s.close());PT.open('b2',{o:{}});return !!PT.el}")); a.ev("PT.close()")
ok('檢舉的人收到結果',until(b,"()=>NT.L().some(e=>e.k==='ra'&&e.x.includes('已經停權'))",12000)); n1=b.ev(f"{MB}.length"); ok('其他人收不到他的訊息',b.ev("u=>LB.no(u)",ua))
a.ev("async()=>{await IDB.del('kv','lb')}"); a.pg.reload(); a.pg.wait_for_function('window.__ready===true'); a.wait(300); a.ev("()=>{S.onboard=true;S.lbOk=3;sheets.slice().forEach(x=>x.close());LB.open2('room')}"); a.wait(1500); ok('清掉帳號換新代碼，同一支手機還是擋住',a.ev("LB.me")!=ua and a.ev("!LB.sh&&!!GUARD.me()"),[a.ev("LB.me"),a.ev("GUARD.dv"),a.ev("GUARD.B")])
# 中繼站弄丟名單 → 別人補回去
net.RET.pop(b'bdojo/adm/ban',None); d=mk(a.p,init=NSF,w=W,h=H); d.ev("()=>{S.nick='路人';S.lbOk=3;LB.open2('room')}"); until(d,"()=>LB.sv>0"); b.ev("()=>{sheets.slice().forEach(s=>s.close());LB.down()}"); b.wait(600); b.ev("()=>LB.up()"); ok('名單不見了，其他人的手機會補回去',until(d,"()=>GUARD.B.L.length===1",16000)); ok('假的名單不會被接受',d.ev("async()=>{const r=JSON.parse(GUARD.raw);r.b=r.b.replace(/\"u\":\"./,'\"u\":\"A');r.b=r.b.replace(/\"v\":\\d+/,'\"v\":9999999999999');return await GUARD.take(JSON.stringify(r))}")==0)
c.ev("()=>{sheets.slice().forEach(s=>s.close())}"); c.wait(300); c.ev("()=>GUARD.admin()"); c.wait(500); c.tap('[data-t=ban]'); c.wait(300); shot(c,'ban'); c.tap('[data-fr]'); c.wait(400); c.tap('.dlg [data-a="1"]'); c.wait(900); a.ev("()=>{sheets.slice().forEach(s=>s.close());LB.open2('room')}"); ok('解除後可以再進大廳',until(a,"()=>!!LB.sh&&LB.sv>0",15000),a.ev("[!!LB.sh,LB.sv,LB.on,LB.live()]"))
for x,n in ((a,'a'),(b,'b'),(c,'c'),(d,'d')): print(n,[e[:260] for e in x.err if 'GL Driver' not in e and 'KHR_' not in e][:4])
print('失敗',bad); os.remove('web/dist/__nsfw.bin')
