"""背景通知的可靠度：連線悄悄斷掉（手機睡著時常見）鬧鐘檢查一次就會重連補通知；斷線期間上線的好友也會補；測試通知真的繞一圈"""
import sys,time,json,threading,subprocess,socket
from net import *
bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x,flush=True); bad+=not c
src=open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/ntf20.py',encoding='utf-8').read(); exec(src[src.index('class T:'):src.index("a=mk(")])
INI='window.__cfg=null;setInterval(()=>{if(window.NB&&!NB.ntf){NB.ntf=c=>{window.__cfg=c};NB.ntfAsk=()=>true;NB.ntfOk=()=>true;NB.ntfApp=NB.ntfSys=()=>{};NB.ntfBat=()=>{window.__bat=1};window.__st={run:true,up:true,ago:12,free:false,off:["好友上線"],maker:"OPPO"};NB.ntfSt=()=>JSON.stringify(__st);NB.ntfTest=(t,r)=>{window.__tt=[t,r]};NB.ntfShow=(...x)=>{(window.__ns=window.__ns||[]).push(x)};NB.ntfGo=()=>""}},1);'
a=mk(init=INI,w=356,h=732,scale=2); b=mk(a.p); d=mk(a.p)
def until(x,js,ms=12000):
    t=time.time()
    while time.time()-t<ms/1000:
        if x.ev(js): return True
        x.wait(200)
    return False
for x,n in ((a,'小明'),(b,'阿華'),(d,'小美')): x.ev("n=>{S.nick=n;S.lbOk=3;S.sound=false;S.voice=false;S.t3d=false;S.ntf={ask:1};saveS();LB.open2('fr')}",n); until(x,"()=>LB.sv>0")
ua,ub,ud=[x.ev("LB.me") for x in (a,b,d)]
for x,u in ((b,ub),(d,ud)): a.ev("u=>LB.add(u)",u); until(x,f"()=>LB.D.F['{ua}']"); x.tap('button[data-ok]'); until(a,f"()=>(LB.D.F['{u}']||{{}}).st==='ok'")
a.ev("()=>sheets.slice().forEach(s=>s.close())"); a.wait(400); a.ev("NTF.sheet()"); a.wait(500); a.tap('[data-k=bg]'); a.wait(1600); ok('打開時直接要背景權限',a.ev("window.__bat")==1); a.shot('nf1'); ok('狀態和缺的權限列出來',a.ev("document.querySelector('.nfS').textContent").startswith('正在接收') and a.ev("[...document.querySelectorAll('.nfW')].length")==2,a.ev("document.querySelector('.nfT').textContent"))
a.tap('[data-a=tst]'); a.wait(1200); a.shot('nf2'); ok('測試倒數',a.ev("document.querySelector('.nfS small').textContent").startswith('把螢幕關掉')); tt=a.ev("window.__tt"); cfg=json.loads(a.ev("window.__cfg")); ok('設定送出',cfg['on']==1 and len(cfg['F'])==2)
a.ev("()=>{sheets.slice().forEach(s=>s.close());LB.down()}"); d.ev("()=>LB.down()"); a.wait(900)
port=tcp(); cfg['br']=['127.0.0.1:%d'%port,'127.0.0.1:%d'%tcp()]; json.dump(cfg,open('/tmp/jt/cfg.json','w')); P=subprocess.Popen(['java','-cp','/tmp/jt/run','com.ian.boarddojo.T','/tmp/jt/cfg.json',str(port),'240','70000'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,bufsize=1); O=[]; threading.Thread(target=lambda:[O.append(l.strip()) or print('   >',l.strip(),flush=True) for l in P.stdout],daemon=True).start()
def cmd(x): P.stdin.write(x+'\n'); P.stdin.flush()
b.wait(3000); ok('連上、已在線上的好友不亂通知',O.count('連線 true')==2 and not any('|on|' in l for l in O),O)
cmd('pub '+tt[0]+'\t'+tt[1]); b.wait(1500); ok('測試通知繞一圈回來',any('測試成功' in l for l in O),O)
t0=time.time(); b.ev("u=>LB.send(u,'在嗎')",ua); 
while time.time()-t0<8 and not any('在嗎' in l for l in O): b.wait(50)
print('   即時訊息',round(time.time()-t0,2),'秒'); ok('正常連線時馬上到',any('在嗎' in l for l in O) and time.time()-t0<1.5)
TC[-1].fz=1; b.ev("u=>{LB.sent=[];LB.send(u,'只剩一台也收得到')}",ua); b.wait(1500); ok('一台中繼站壞掉，另一台照樣馬上收到',sum('只剩一台' in l for l in O)==1,O)
for t in TC: t.fz=1
b.wait(300); b.ev("u=>{LB.sent=[];LB.send(u,'斷線時傳的')}",ua); d.ev("()=>{sheets.slice().forEach(s=>s.close());LB.down();LB.open2('fr')}"); until(d,"()=>LB.sv>0&&LB.live()"); d.wait(2500); print('   中繼站留的狀態',[json.loads(json.loads(v[2+(v[0]<<8|v[1]):])['b']) for k,v in RET.items() if k==b'bdojo/b/'+ud.encode()],round(time.time()*1000)); ok('連線悄悄斷了，這時收不到（重現延遲的原因）',not any('斷線時傳的' in l for l in O))
t0=time.time(); cmd('beat')
while time.time()-t0<25 and not (any('斷線時傳的' in l for l in O) and any('|on|' in l for l in O)): b.wait(100)
print('   鬧鐘檢查後',round(time.time()-t0,1),'秒補到'); ok('鬧鐘檢查一次就重連、補上漏掉的訊息',any('斷線時傳的' in l for l in O),O); ok('斷線期間上線的好友也補通知',sum('|on|' in l and '小美' in l for l in O)==1,O); ok('一直在線上的好友沒有亂跳',not any('|on|' in l and '阿華' in l for l in O),O)
b.wait(2000); m=[l for l in O if '|dm|' in l]; ok('沒有重複通知',len(m)==len(set(m))==4,m); NC=len([l for l in O if l.startswith('連線')]); cmd('beat'); b.wait(1500); ok('連線正常時檢查很快、不會重連',O[-1].startswith('檢查完') and len([l for l in O if l.startswith('連線')])==NC and int(O[-1].split()[1])<900,O[-2:]); P.kill()
for x,n in ((a,'a'),(b,'b'),(d,'d')): print(n,[e[:260] for e in x.err if 'GL Driver' not in e][:5])
from PIL import Image
c=Image.new('RGB',(1424,1464)); [c.paste(Image.open(f'/tmp/s_nf{i+1}.png').convert('RGB'),(i*712,0)) for i in (0,1)]; c.save('/tmp/s_c.jpg',quality=90); print('問題',bad); d.close(); b.close(); a.close()
