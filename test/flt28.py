"""遊戲中收回好友訊息：小提示、浮動視窗、回覆、縮小、拖動、鍵盤、合併、封鎖、關掉設定；每個遊戲直式橫式都看有沒有擋到按鈕。flt28.py [寬x高,…] [遊戲,…]"""
import sys,time; A=sys.argv[1:]
from net import *; from vt import sheet as SH
SZ=[tuple(map(int,x.split('x'))) for x in (A[0] if A else '412x892,844x390').split(',')]; only=A[1].split(',') if len(A)>1 else None; bad=0
def ok(n,c,x=''):
    global bad; bad+=not c
    if not c or not n.startswith(' '): print(('✅' if c else '❌')+' '+n,'' if c else str(x)[:400],flush=True)
OV=r"""(sel)=>{const V=e=>{const r=e.getBoundingClientRect();return e.offsetWidth&&r.width>8&&getComputedStyle(e).visibility!=='hidden'?r:null},w=document.querySelector(sel);if(!w)return ['沒有 '+sel];const q=V(w),O=[];if(!q)return ['看不到'];if(q.left<-1||q.top<-1||q.right>innerWidth+1||q.bottom>innerHeight+1)O.push('超出 '+[q.left,q.top,q.right,q.bottom].map(Math.round));document.querySelectorAll('.ptK .btn,.ptM .btn,.ptM .pcs button,.moB button,.moR').forEach(e=>{const r=V(e);if(!r||w.contains(e))return;const x=Math.min(q.right,r.right)-Math.max(q.left,r.left),y=Math.min(q.bottom,r.bottom)-Math.max(q.top,r.top);if(x>2&&y>2)O.push('擋到 '+(e.innerText||e.className).trim().slice(0,10)+' '+Math.round(x)+'×'+Math.round(y))});return O.slice(0,5)}"""
for W,H in SZ:
    F=[]; a=mk(w=W,h=H,scale=1); b=mk(a.p); c=mk(a.p)
    def until(x,js,ms=9000):
        t=time.time()
        while time.time()-t<ms/1000:
            if x.ev(js): return True
            x.wait(80)
        return False
    for x,n in ((a,'小明'),(b,'阿華'),(c,'威風凜凜大將軍')): x.ev("n=>{S.nick=n;S.lbOk=2;S.sound=false;S.voice=false;S.ntf={ask:1};S.nxSec='0';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));saveS();LB.open2('fr')}",n); until(x,"()=>LB.sv>0")
    ua,ub,uc=[x.ev("LB.me") for x in (a,b,c)]
    for x,u in ((b,ub),(c,uc)): a.ev("u=>LB.add(u)",u); until(x,f"()=>LB.D.F['{ua}']"); until(x,"()=>!!document.querySelector('[data-ok]')"); x.ev("()=>document.querySelector('[data-ok]').click()"); until(a,f"()=>(LB.D.F['{u}']||{{}}).st==='ok'")
    a.ev("()=>{sheets.slice().forEach(s=>s.close());document.querySelectorAll('.lbP').forEach(e=>e.remove());window.__v=[];const z=buzz;buzz=m=>{__v.push(m||12);z(m)};LB.send=(f=>function(){LB.sent=[];return f.apply(LB,arguments)})(LB.send)}"); a.wait(500)
    say=lambda x,t,**k:x.ev("([u,t])=>{LB.sent=[];LB.send(u,t)}",[ua,t])
    def cap(n): f=f'/tmp/v28/fl_{W}_{n}.png'; a.pg.screenshot(path=f); F.append(f)
    # 不在遊戲裡
    say(b,'在嗎'); ok('首頁也有提示',until(a,"()=>!!document.querySelector('.flT.on')")); ok('震三下',until(a,"()=>__v.filter(x=>x===230).length===3",2500),a.ev("__v")); a.ev("()=>FLT.tipX()")
    GS=[k for k in a.ev("Object.keys(PGS)") if k!='mo']+['mo']
    for k in GS:
        if only and k not in only: continue
        if k=='mo': a.ev("l=>{sheets.slice().forEach(s=>s.close());if(l)S.ori={...(S.ori||{}),mo:'l'};MO.start({map:'tw',lap:10,dice:2,np:4,lv:2,catch:1,bz:28,sh:'ring'})}",W>H); a.wait(5000); until(a,"()=>!!MO.rq",30000)
        else: a.ev("""async([k,l])=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();if(l)S.ori={...(S.ori||{}),[k]:'l'};PT.open(k,{lv:2});await sleep(700);for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click();await sleep(150)}for(let i=0;i<30&&!PT.v;i++)await sleep(100)}""",[k,W>H]); a.wait(2600)
        a.ev("()=>{S.fltP={};FLT.close();LB.D.un={}}"); say(b,f'{k} 你好，這是一句比較長的訊息，看看會不會超出去或是擋到按鈕'); s=until(a,"()=>!!document.querySelector('.flT.on')",25000); a.ev("()=>{clearTimeout(FLT.tt)}"); a.wait(1300); o=a.ev(OV,'.flT'); 
        if k in('mj','b2','mo'): cap(k+'_tip')
        a.ev("()=>document.querySelector('.flT').click()"); a.wait(1100); o2=a.ev(OV,'.flW'); g=a.ev("!!(PT.el||MO.el)&&!LB.dsh&&FLT.w&&document.querySelector('.flB').innerText.includes('你好')"); ok(f'{W}x{H} {k} 提示→浮動視窗，沒擋到按鈕、沒離開牌局',s and not o and not o2 and g,[s,o,o2,g])
        if k in('mj','b2','mo'): cap(k+'_win')
    if not only or 'mo' in only:
        # 回覆、對方收到
        a.ev("()=>{const i=document.querySelector('.flI input');i.value='等我這局打完';document.querySelector('.flI').requestSubmit()}"); ok('從浮動視窗回覆，對方收到',until(b,f"()=>(LB.D.M['{ua}']||[]).some(m=>m.x==='等我這局打完')"))
        say(b,'好喔'); ok('開著就直接出現，不再跳提示',until(a,"()=>document.querySelector('.flB').innerText.includes('好喔')") and not a.ev("!!document.querySelector('.flT')")); print('   輪到誰：',a.ev("document.querySelector('.flU').innerText")); t1=a.ev("MO.cdS&&MO.cdS.left"); a.wait(2100); t2=a.ev("MO.cdS&&MO.cdS.left"); ok('開著視窗，倒數照走',not a.ev("!!MO.rq") or t1 is None or t2<t1,[t1,t2])
        say(c,'第三個人也來了'); a.wait(900); ok('別人傳來有提示',a.ev("(document.querySelector('.flT .flX b')||{}).innerText")=='威風凜凜大將軍'); ok('視窗裡可以切換到別人',a.ev("document.querySelectorAll('.flO button').length")==1); cap('mo_two'); a.ev("()=>{FLT.tipX();document.querySelector('.flO button').click()}"); a.wait(400); ok('切過去',a.ev("document.querySelector('.flN b').innerText")=='威風凜凜大將軍')
        a.ev("()=>document.querySelector('[data-f=min]').click()"); a.wait(400); say(b,'一'); a.wait(250); say(b,'二'); a.wait(250); say(b,'三'); a.wait(900); ok('連著三則合成一則',a.ev("[(document.querySelector('.flT .flA em')||{}).innerText,document.querySelector('.flT small').innerText,document.querySelectorAll('.flT').length]")==['3','三',1],a.ev("document.querySelector('.flT')&&document.querySelector('.flT').innerText")); ok('縮小的頭像有未讀數字',a.ev("(document.querySelector('.flP em')||{}).innerText")=='3',a.ev("LB.D.un")); ok('縮小沒擋到按鈕',not a.ev(OV,'.flP'),a.ev(OV,'.flP')); cap('mo_min')
        # 拖動
        r=a.ev("(()=>{const r=document.querySelector('.flP').getBoundingClientRect();return [r.left+28,r.top+28]})()"); m=a.pg.mouse; m.move(*r); m.down(); m.move(W-60,H*.5,steps=6); m.up(); a.wait(400); x=a.ev("document.querySelector('.flP').getBoundingClientRect().right"); ok('頭像拖到右邊會靠邊',abs(x-(W-(68 if W>H else 8)))<3,x); a.ev("()=>FLT.tipX()"); a.ev("()=>document.querySelector('.flP').click()"); a.wait(500); ok('點頭像打開',a.ev("!!FLT.w")); r=a.ev("(()=>{const r=document.querySelector('.flN').getBoundingClientRect();return [r.left+10,r.top+10,document.querySelector('.flW').getBoundingClientRect().left]})()"); m.move(r[0],r[1]); m.down(); m.move(r[0]+(40 if W>H else 10),r[1]+30,steps=5); m.up(); a.wait(300); ok('視窗拖得動',a.ev("document.querySelector('.flW').getBoundingClientRect().left")>r[2]+5)
        # 鍵盤（畫面變矮）
        a.pg.set_viewport_size({'width':W,'height':int(H*.56)}); a.ev("()=>document.querySelector('.flI input').focus()"); a.wait(700); q=a.ev("(()=>{const r=document.querySelector('.flI input').getBoundingClientRect();return [r.top,r.bottom,innerHeight]})()"); ok('鍵盤跳出來，輸入框看得到',q[0]>=0 and q[1]<=q[2],q); cap('mo_kb'); a.pg.set_viewport_size({'width':W,'height':H}); a.wait(400)
        ok('返回鍵先收視窗，不離開牌局',a.ev("()=>{__back();return !FLT.w&&!!FLT.b&&!!MO.el}")); a.ev("()=>{FLT.close();S.flt=0}"); say(b,'關掉設定之後'); a.wait(1200); ok('設定關掉，遊戲中不跳',not a.ev("!!document.querySelector('.flT')")); a.ev("()=>{S.flt=1;LB.D.B[Object.keys(LB.D.F).find(u=>LB.D.F[u].n==='阿華')]={n:'x',at:1}}"); say(b,'被封鎖'); a.wait(1200); ok('封鎖的人不跳',not a.ev("!!document.querySelector('.flT')"))
    SH(F,f'/tmp/v28/flt_{W}.jpg',5 if H>W else 3,340 if H>W else 600); print([e[:200] for x in (a,b,c) for e in x.err if 'GL' not in e and 'willRead' not in e][:4]); c.close(); b.close(); a.close()
print('問題',bad)
