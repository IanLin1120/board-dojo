"""v3.28 通知：App 開著時手機端和網頁兩條連線互相補、斷線半開自己發現、回到畫面馬上確認、測試面板。先編譯 /tmp/jt/run"""
import sys,time,json,threading,subprocess,socket
from net import *; import os
D=os.path.dirname(os.path.abspath(__file__)); src=open(D+'/ntf20.py',encoding='utf-8').read(); exec(src[src.index('class T:'):src.index("a=mk(")])
bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else str(x)[:500],flush=True); bad+=not c
INI='window.__cfg=null;window.__fed=[];setInterval(()=>{if(window.NB&&!NB.ntf){NB.ntf=c=>{window.__cfg=c};NB.ntfAsk=()=>true;NB.ntfOk=()=>true;NB.ntfApp=NB.ntfSys=()=>{};NB.ntfBat=()=>{};window.__st={run:true,up:true,ago:3,perm:true,free:true,exact:true,quiet:"",maker:"OPPO",off:[],gn:3,gm:95};NB.ntfSt=()=>JSON.stringify(__st);NB.ntfTest=(...x)=>{window.__tt=x};NB.ntfNow=(...x)=>{window.__now=x};NB.ntfRaw=(...x)=>{__fed.push(x)};NB.ntfGo=()=>""}},1);'
a=mk(init=INI,w=356,h=732,scale=2); b=mk(a.p)
def until(x,js,ms=12000):
    t=time.time()
    while time.time()-t<ms/1000:
        if x.ev(js): return True
        x.wait(60)
    return False
for x,n in ((a,'小明'),(b,'阿華')): x.ev("n=>{S.nick=n;S.lbOk=3;S.sound=false;S.voice=false;S.t3d=false;S.ntf={ask:1,bg:1};saveS();LB.open2('fr')}",n); until(x,"()=>LB.sv>0")
ua,ub=a.ev("LB.me"),b.ev("LB.me"); a.ev("u=>LB.add(u)",ub); until(b,f"()=>LB.D.F['{ua}']"); b.tap('button[data-ok]'); until(a,f"()=>(LB.D.F['{ub}']||{{}}).st==='ok'"); a.ev("()=>{sheets.slice().forEach(s=>s.close());IS_APP;NTF.push()}"); a.wait(1500); cfg=json.loads(a.ev("window.__cfg") or '{}')
# 設定要當成手機 App 才會送
if not cfg: a.ev("()=>{NTF.nat=()=>true;NTF.push()}"); a.wait(1200); cfg=json.loads(a.ev("window.__cfg") or '{}')
a.ev("()=>{NTF.nat=()=>true}"); ok('設定',cfg.get('on')==1,cfg)
say=lambda x:b.ev("([u,x])=>{LB.sent=[];LB.send(u,x)}",[ua,x]); got="x=>(LB.D.M['%s']||[]).some(m=>m.x===x)"%ub
T0=time.time(); say('一般訊息'); ok('App 開著：網頁自己收到',until(a,f"()=>({got})('一般訊息')",5000)); print('   ',round(time.time()-T0,2),'秒')
# 網頁那條悄悄斷掉
FZ=[s for s in SUB if any(ua.encode() in t for t in s['t'])]
for s in FZ:
    s['t']=set(); s['ws'].send=lambda *k:None  # 看起來連著，其實什麼都過不來
port=tcp(); cfg['br']=['127.0.0.1:%d'%port]; json.dump(cfg,open('/tmp/jt/cfg.json','w')); P=subprocess.Popen(['java','-cp','/tmp/jt/run','com.ian.boarddojo.T','/tmp/jt/cfg.json',str(port),'240','90000'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,bufsize=1); O=[]
def rd():
    for l in P.stdout: O.append(l.rstrip('\n'))
threading.Thread(target=rd,daemon=True).start()
def cmd(x): P.stdin.write(x+'\n'); P.stdin.flush()
b.wait(2500); cmd('front 1'); b.wait(200)
def pump():
    for l in O[:]:
        if l.startswith('轉交\t'):
            _,tp,r=l.split('\t',2); O.remove(l); a.ev("([t,r])=>onNtfRaw(t,r)",[tp,r])
T0=time.time(); say('網頁斷線時傳的')
while time.time()-T0<6 and not a.ev(got,'網頁斷線時傳的'): pump(); b.wait(50)
ok('網頁那條斷了，手機端收到後交給畫面',a.ev(got,'網頁斷線時傳的')); print('   ',round(time.time()-T0,2),'秒'); ok('App 開在前面不跳系統通知',not any('通知|' in l for l in O),O)
ok('畫面上有提示',a.ev("!!document.querySelector('.lbP,.imT8')"))
# 回到畫面：發現斷了，馬上重連
n0=a.ev("LB.C.filter(c=>c.up).length"); T0=time.time(); a.ev("()=>LB.wake()"); ok('回到畫面後發現連線是假的，自己重連',until(a,"()=>LB.C.some(c=>c.up)&&(window.__w0=window.__w0||0,true)",9000)); a.wait(6500); say('重連之後'); ok('重連之後照常收到',until(a,f"()=>({got})('重連之後')",4000)); print('   ',n0,round(time.time()-T0,1),'秒內（含等待）')
pump(); ok('兩邊都收到也只算一次',a.ev("u=>LB.D.M[u].filter(m=>m.x==='重連之後').length",ub)==1)
# 背景：網頁先收到就交給手機端
cmd('front 0'); a.ev("()=>{Object.defineProperty(document,'hidden',{get:()=>true,configurable:true})}"); a.wait(100); say('在背景時'); a.wait(900); fed=a.ev("__fed"); ok('在背景收到的會交給手機端',len(fed)>0); 
for tp,r in fed: cmd('feed '+tp+'\t'+r)
b.wait(900); L=[l for l in O if l.startswith('通知|') and '在背景時' in l]; ok('只跳一次通知',len(L)==1,O[-6:]); a.ev("()=>{Object.defineProperty(document,'hidden',{get:()=>false,configurable:true})}")
# 安靜測試：只量時間
cmd('quiet 1'); tt=a.ev("async()=>[LB.ut(LB.me),await LB.pk(LB.ut(LB.me),{t:'tt'})]"); n=len(O); cmd('pub '+tt[0]+'\t'+tt[1]); b.wait(900); ok('馬上測試不會多跳一則',not any('測試成功' in l for l in O[n:]),O[n:]); P.kill()
# 測試面板
a.ev("()=>{sheets.slice().forEach(s=>s.close());document.querySelectorAll('.lbP').forEach(e=>e.remove());NTF.sheet()}"); a.wait(700); a.ev("()=>document.querySelector('[data-a=now]').click()"); a.wait(600); a.shot('n28_0'); ok('按了馬上有反應',a.ev("document.querySelector('.nfL').innerText").startswith('正在跳出'))
a.ev("()=>onNtfTest({s:'pop',ok:true,off:[],perm:true,quiet:'dnd'})"); a.wait(1100); a.ev("()=>onNtfTest({s:'net',ok:true,ms:843,run:true})"); a.wait(1200); a.shot('n28_1'); print('   ',a.ev("document.querySelector('.nfT').innerText").replace('\n',' | '))
a.ev("()=>{NTF.tR={at:Date.now(),pop:{ok:false,perm:true,off:['好友訊息']},net:{ok:false,run:false}};document.querySelector('[data-a=tst]').click()}"); a.wait(1300); a.shot('n28_2'); print('   ',a.ev("document.querySelector('.nfT').innerText").replace('\n',' | '))
from eq28 import EQ
ok('兩顆測試按鈕一樣大',not a.ev(EQ),a.ev(EQ)); print([e[:200] for x in (a,b) for e in x.err if 'GL' not in e][:4]); print('問題',bad); b.close(); a.close()
