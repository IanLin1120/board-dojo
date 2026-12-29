"""背景通知：網頁端真的產生的封包 → 手機端的核心程式（NtfCore，在電腦上跑）收不收得到、解不解得開。先編譯 /tmp/jt/run"""
import sys,time,json,socket,threading,subprocess
from net import *
bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x,flush=True); bad+=not c
class T:
    def __init__(s,c): s.c=c
    fz=0
    def send(s,b): s.fz or s.c.sendall(bytes(b))
TC=[]  # 手機端的連線；fz=1 假裝斷掉但沒人知道
def tcp(port=0):
    S=socket.socket(); S.bind(('127.0.0.1',port)); S.listen(5)
    def one(c):
        f=c.makefile('rb'); me={'ws':T(c),'t':set()}; SUB.append(me); TC.append(me['ws'])
        try:
            while True:
                h=f.read(1)
                if not h: break
                n=s=0
                while True:
                    b=f.read(1)[0]; n|=(b&127)<<s; s+=7
                    if not b&128: break
                p=f.read(n); t=h[0]>>4
                if me['ws'].fz: continue
                if t==3:
                    l=p[0]<<8|p[1]; tp=bytes(p[2:2+l])
                    for o in list(SUB):
                        if hit(o['t'],tp): o['ws'].send(bytes([0x30])+enc(len(p))+p)
                elif t==1: c.sendall(bytes([0x20,2,0,0]))
                elif t==12: c.sendall(bytes([0xd0,0])); print('   心跳',flush=True)
                elif t==8:
                    j=2; N=set()
                    while j<len(p): z=p[j]<<8|p[j+1]; N.add(bytes(p[j+2:j+2+z])); j+=3+z
                    me['t']|=N; print('   訂閱',len(N),[x.decode()[:16] for x in N]); c.sendall(bytes([0x90])+enc(2+len(N))+p[:2]+bytes(len(N)))
                    for tp,body in list(RET.items()):
                        if hit(N,tp): c.sendall(bytes([0x31])+enc(len(body))+body)
        except Exception as e: print('tcp',e)
        if me in SUB: SUB.remove(me)
    def loop():
        while True:
            c,_=S.accept(); threading.Thread(target=one,args=(c,),daemon=True).start()
    threading.Thread(target=loop,daemon=True).start(); return S.getsockname()[1]
a=mk(init='window.__cfg=null;setInterval(()=>{if(window.NB&&!NB.ntf){NB.ntf=c=>{window.__cfg=c};NB.ntfAsk=()=>true;NB.ntfOk=()=>true;NB.ntfShow=(...x)=>{(window.__ns=window.__ns||[]).push(x)};NB.ntfGo=()=>""}},1);'); b=mk(a.p)
for x,n in ((a,'小明'),(b,'阿華')): x.ev("n=>{S.nick=n;S.lbOk=3;S.sound=false;S.voice=false;S.t3d=false;saveS();LB.open2('fr')}",n)
def until(x,js,ms=12000):
    t=time.time()
    while time.time()-t<ms/1000:
        if x.ev(js): return True
        x.wait(200)
    return False
until(a,"()=>Object.keys(LB.P).length===1"); ua,ub=a.ev("LB.me"),b.ev("LB.me"); a.ev("u=>LB.add(u)",ub); until(b,f"()=>LB.D.F['{ua}']"); b.tap('button[data-ok]'); ok('好友',until(a,f"()=>LB.D.F['{ub}'].st==='ok'"))
a.ev("async()=>{await FO.open();FO.write({g:'go',k:'ask',ti:'這塊怎麼活'})}"); a.wait(900); a.ev("()=>sheets[sheets.length-1].foot.querySelector('.btn').click()"); a.wait(900); a.ev("async()=>{IS_APP;S.ntf={};await NTF.turn(true)}"); a.wait(900); cfg=a.ev("()=>window.__cfg"); ok('手機端收到設定',bool(cfg) and json.loads(cfg)['on']==1 and len(json.loads(cfg)['T'])==1,str(cfg)[:300]); print('   設定大小',len(cfg or ''))
a.ev("()=>{sheets.slice().forEach(s=>s.close());LB.down()}"); a.wait(700); b.ev("()=>FO.open()"); ok('對方看到我離線',until(b,f"()=>!LB.at('{ua}')",20000))
b.ev("u=>LB.send(u,'今晚九點來一局？')",ua); b.wait(600); ok('離線訊息寄放在中繼站',any(b'bdojo/m/'+ua.encode() in t for t in RET))
c=json.loads(cfg); port=tcp(); c['br']=['127.0.0.1:%d'%port]; json.dump(c,open('/tmp/jt/cfg.json','w'))
P=subprocess.Popen(['java','-cp','/tmp/jt/run','com.ian.boarddojo.T','/tmp/jt/cfg.json',str(port),'4','26000'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); O=[]; threading.Thread(target=lambda:[O.append(l.strip()) or print('   >',l.strip(),flush=True) for l in P.stdout],daemon=True).start(); b.wait(3500)
ok('一連上就收到寄放的訊息',any(f'通知|dm|{ub}||阿華|今晚九點來一局？'==l for l in O))
b.ev("u=>{LB.sent=[];LB.queue(u,{t:'dm',x:'',rm:{c:'3ABCDE',k:'mo',n:1,m:4,s:0,st:0}})}",ua); b.wait(1500); ok('邀請',any('|inv|' in l and '環遊地王' in l for l in O))
b.ev("u=>{LB.sent=[];LB.queue(u,{t:'dm',x:'你這個白癡'})}",ua); b.wait(1500); ok('髒話隱藏',any('已隱藏' in l for l in O))
b.ev("async()=>{const p=Object.values(FO.P)[0];await FO.reply(p,'先點這裡',null)}"); b.wait(1500); ok('文章有人回答',any('|re|' in l and '這塊怎麼活' in l for l in O))
n=len([l for l in O if '|on|' in l]); b.ev("()=>LB.down()"); b.wait(1200); b.ev("()=>LB.up()"); b.wait(4000); ok('好友上線',len([l for l in O if '|on|' in l])==n+1,O)
d=mk(a.p); d.ev("()=>{S.nick='小美';S.lbOk=3;saveS();LB.open2('fr')}"); until(d,"()=>LB.sv>0"); d.ev("u=>LB.add(u)",ua); d.wait(1500); ok('陌生人加好友',any('|fr|' in l and '小美' in l for l in O)); d.close()
b.wait(1500); m=[l for l in O if l.startswith('通知|dm')]; ok('同一則不重複通知',len(m)==len(set(m))==2,m); P.wait(40); ok('有心跳、沒斷線',O.count('連線 true')==1,O)
a.ev("()=>LB.up()"); ok('回到 App 收到全部訊息',until(a,f"()=>(LB.D.M['{ub}']||[]).length===3",15000),a.ev(f"()=>LB.D.M['{ub}']")); a.wait(1500); ok('寄放的已經清掉',not any(b'bdojo/m/'+ua.encode() in t for t in RET),[t for t in RET if b'/m/' in t])
for x,n in ((a,'a'),(b,'b')): print(n,[e[:260] for e in x.err if 'GL Driver' not in e][:8])
print('問題',bad); b.close(); a.close()
