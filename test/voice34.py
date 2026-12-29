"""環遊地王語音留言：iPhone 錄的（名稱帶空白、MP4）安卓收得到、播得出來；安卓錄的 iPhone 收得到；檔案太大或對方播不了 WebM 會轉 WAV；舊版也收得到。voice34.py"""
from net import *
from h import serve
import base64
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
def w(x,j,t=15000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
B=lambda f: base64.b64encode(open('/tmp/v34/'+f,'rb').read()).decode()
# 假的麥克風和錄音機：照各家瀏覽器的名稱吐出真的檔案
FAKE="""([ty,b,wm])=>{const u=Uint8Array.from(atob(b),c=>c.charCodeAt(0));navigator.mediaDevices.getUserMedia=async()=>({getTracks:()=>[{stop(){}}]});window.MediaRecorder=class{constructor(s,o){this.mimeType=ty}start(){}stop(){setTimeout(()=>{this.ondataavailable({data:new Blob([u],{type:ty})});this.onstop()},20)}static isTypeSupported(t){return wm?/webm/.test(t):/mp4/.test(t)}};if(!wm)VOX._w=0;window.__pl=[];const p0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){const p=p0.call(this);p.then(()=>__pl.push(['ok',this.duration]),e=>__pl.push([e.name]));return p};0}"""
O="{map:'tw',bz:28,lap:10,dice:2,veh:'car',np:4}"; ARG=('--autoplay-policy=no-user-gesture-required',)
a=mk(args=ARG); b=mk(a.p,args=ARG)
for x,n in ((a,'安卓'),(b,'蘋果')): x.ev("n=>{S.nick=n;S.lbOk=3;S.voice=false;S.sound=false;saveS()}",n)
a.ev(FAKE,['audio/webm;codecs=opus',B('a.webm'),1]); b.ev(FAKE,['audio/mp4; codecs=mp4a.40.2',B('ios.mp4'),0])
a.ev("()=>{MN.lobby(%s);0}"%O); a.wait(300); a.pg.click('.shWrap.on [data-mk]'); w(a,"MN.on&&MN.up",25000); code=a.ev("MN.code")
b.ev("c=>{MN.joinCode(c);0}",code); ok('進房',w(a,"MN.S.filter(Boolean).length===2")); w(b,"MN.S.filter(Boolean).length===2")
def rec(x,ms=900):
    x.ev("()=>{MN.chatOpen();0}"); x.wait(350); b0=x.pg.locator('.shWrap.on [data-rec]').last.bounding_box(); x.pg.mouse.move(b0['x']+60,b0['y']+15); x.pg.mouse.down(); x.wait(ms); x.pg.mouse.up(); x.wait(500)
rec(b); ok('iPhone 錄的：自己看得到',b.ev("MN.chat.filter(m=>m.me&&m.a).length")==1,b.ev("MN.chat.map(m=>[m.a&&m.a.slice(0,50),m.no])")); ok('iPhone 錄的：安卓看得到',w(a,"MN.chat.some(m=>m.a&&!m.me)"),a.ev("MN.chat.length")); print('  安卓收到的格式',a.ev("(MN.chat.find(m=>m.a)||{a:''}).a.slice(0,40)")); ok('安卓播得出來',w(a,"__pl.some(x=>x[0]==='ok')",6000),a.ev("__pl"))
a.ev("()=>{MN.chatOpen();0}"); a.wait(400); a.pg.screenshot(path='/tmp/v34/chatA.png'); a.ev("()=>{__pl.length=0;document.querySelector('.shWrap.on [data-pl]').click();0}"); ok('按 ▶ 播得出來',w(a,"__pl.some(x=>x[0]==='ok')",6000),a.ev("__pl")); a.ev("()=>{sheets[sheets.length-1].close();0}"); a.wait(300)
rec(a); ok('安卓錄的：iPhone 看得到',w(b,"MN.chat.some(m=>m.a&&!m.me)")); f=b.ev("(MN.chat.find(m=>m.a&&!m.me)||{a:''}).a"); ok('iPhone 播不了 WebM 時改傳 WAV',f.startswith('data:audio/wav'),[f[:30],len(f)]); ok('播得出來（八秒）',w(b,"__pl.some(x=>x[0]==='ok'&&x[1]>7)",6000),b.ev("__pl"))
# 太大的 MP4（有些 iPhone 不理會低位元率）
import subprocess; subprocess.run("ffmpeg -v error -y -f lavfi -i 'anoisesrc=d=8:a=.4' -ac 1 -ar 48000 -c:a aac -b:a 192k /tmp/v34/big.mp4",shell=True)
b.ev(FAKE.replace('if(!wm)VOX._w=0;',''),['audio/mp4',B('big.mp4'),0]); n=a.ev("MN.chat.length"); rec(b); ok('太大的也傳得到',w(a,f"MN.chat.length>{n}"),a.ev("MN.chat.map(m=>m.a&&[m.a.slice(0,22),m.a.length])"))
# 名稱空白、奇怪的
b.ev(FAKE.replace('if(!wm)VOX._w=0;',''),['',B('ios.mp4'),0]); n=a.ev("MN.chat.length"); rec(b); ok('瀏覽器沒給名稱也傳得到',w(a,f"MN.chat.length>{n}"))
# 壞東西要擋下
n=a.ev("MN.chat.length"); b.ev("()=>{const R=MN.R;for(const x of ['data:text/html;base64,PHNjcmlwdD4=','data:audio/mp4\"><img src=x>;base64,AAAA','javascript:alert(1)','data:audio/webm;base64,PHNjcmlwdD5hbGVydCgxKTwvc2NyaXB0Pg=='])R.send({u:myUid(),t:'ma',a:x,d:1});0}"); a.wait(1500); ok('不是聲音的擋下來',a.ev("MN.chat.length")==n)
# 舊版 iPhone 網頁（還沒重新整理）傳帶空白的名稱 → 新版安卓也收得到
b.ev("a=>{MN.R.send({u:myUid(),t:'ma',a,d:3});0}",'data:audio/mp4; codecs=mp4a.40.2;base64,'+B('ios.mp4')); ok('舊的 iPhone 網頁傳的也收得到',w(a,f"MN.chat.length>{n}"))
# 新的 iPhone 網頁 → 舊版安卓 v3.33
p=serve('/tmp/v34/old333'); c=mk(a.p,url=f'http://127.0.0.1:{p}/index.html',args=ARG); c.ev("()=>{S.nick='舊安卓';S.voice=false;S.sound=false;saveS()}"); c.ev("c=>{MN.joinCode(c);0}",code); ok('v3.33 進房',w(a,"MN.S.filter(Boolean).length===3")); b.ev(FAKE,['audio/mp4; codecs=mp4a.40.2',B('ios.mp4'),0]); rec(b); ok('更新網頁後，舊版安卓也收得到',w(c,"MN.chat.some(m=>m.a)"),c.ev("MN.chat.length")); b.ev("a=>{MN.R.send({u:myUid(),t:'ma',a,d:3});0}",'data:audio/mp4; codecs=mp4a.40.2;base64,'+B('ios.mp4')); c.wait(1500); print('  對照：沒整理過的名稱，v3.33 收到幾則',c.ev("MN.chat.filter(m=>m.a).length"),'（1 = 被丟掉）')
# 第一次詢問麥克風：手指先放開
b.ev("()=>{const g=navigator.mediaDevices.getUserMedia;navigator.mediaDevices.getUserMedia=async()=>{await new Promise(r=>setTimeout(r,900));return g()};window.__t=[];const t0=toast;window.toast=(m,...r)=>{__t.push(m);return t0(m,...r)};0}"); n=b.ev("MN.chat.length"); rec(b,200); b.wait(1200); ok('按允許時手指已放開：不會自己一直錄',b.ev("!MN.mr&&!MN.rq") and b.ev("MN.chat.length")==n,b.ev("__t"))
for n,x in (('a',a),('b',b),('c',c)): print(n,[e[:200] for e in x.err if 'GL Driver' not in e and 'dead.invalid' not in e and 'willRead' not in e][:4])
print('問題',bad)
