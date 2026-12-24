"""邀請卡、QR Code、掃描、連結直達：python3 b11.py"""
from net import *; import subprocess, base64
R=[]
def ok(n,v): R.append(bool(v)); print('✅' if v else '❌',n,'' if v else repr(v),flush=True)
def w(x,j,t=12000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
NBX='''window.__sf=[];NB.link=()=>{const x=window.__lk||"";window.__lk="";return x};NB.shareTo=(t,p)=>{__sf.push(["to",t,p]);return "app"};NB.shareFiles=(j,t,p)=>{__sf.push(["f",JSON.parse(j),t,p]);return "app"};NB.shareImg=()=>true;'''
a=mk(init=NBX); 
P="[['https://ianlin1120.github.io/board-dojo/?room=1K7QMX&g=b2','1K7QMX'],['boarddojo://room/1K7QMX?g=b2','1K7QMX'],['1k7qmx','1K7QMX'],['?room=2ABCDE&openExternalBrowser=1','2ABCDE'],['https://evil.com/x',null],['hello',null],['?room=<script>',null]]"
ok('連結與房號解析',a.ev(P+".every(([t,r])=>(INV.parse(t)||{}).room==r)"))
a.ev("S.nick='阿明';S.lbOk=2;S.cast=['bao','man','gin','mi']"); a.ev("NET.lobby('b2',{})"); a.wait(300); a.tap('[data-a=host]'); ok('等待畫面有 QR Code',w(a,"document.querySelector('#ntQ canvas')")); code=a.ev("NET.R.code"); a.wait(500); a.shot('i1')
D="""async c=>{const x=c.getContext('2d').getImageData(0,0,c.width,c.height);return (jsQR(x.data,c.width,c.height)||{}).data}"""
ok('小 QR 掃得到',code in (a.ev("("+D+")(document.querySelector('#ntQ canvas'))") or ''))
a.tap('[data-a=card]'); ok('邀請卡畫好',w(a,"document.querySelector('.ivC img')",60000)); a.wait(500); a.shot('i2'); png=a.ev("document.querySelector('.ivC img').src").split(',')[1]; open('/tmp/card.png','wb').write(base64.b64decode(png))
from PIL import Image
im=Image.open('/tmp/card.png').convert('RGB')
for k,n in ((1,'原圖'),(.5,'縮一半'),(.3,'LINE 縮圖')):
    z=im.resize((int(1080*k),int(1620*k))); z.save('/tmp/z.jpg',quality=70); d=base64.b64encode(open('/tmp/z.jpg','rb').read()).decode(); ok(f'邀請卡 QR 掃得到（{n}）',code in (a.ev("async s=>{const i=await INV.img('data:image/jpeg;base64,'+s);return SCAN.read(i,i.width,i.height,0,0,i.width,i.height)}",d) or ''))
a.tap('.ivL'); x=a.ev("__sf[0]&&[__sf[0][0],__sf[0][3],__sf[0][1][0].b64.length]"); ok('圖片直接傳給 LINE',x and x[1]=='jp.naver.line.android' and x[2]>1e4); a.tap('[data-i=link]'); x=a.ev("__sf[1]"); ok('連結傳給 LINE',x and code in x[1] and 'room='+code in x[1]); a.tap('[data-i=copy]'); ok('複製連結',('room='+code) in a.ev("window.__cp"))
# 各種主題卡
ims=[]
for g,c in (('go',"INV.room('1K7QMX','go')"),('xq',"INV.room('2ABCDE','xq')"),('om',"INV.room('1QQQQQ','om')"),('fr',"INV.friend()")):
    a.ev("()=>{sheets.filter(s=>document.querySelector('.ivC')&&s.el&&s.el.querySelector('.ivC')).forEach(s=>s.close())}"); a.wait(400); a.ev("()=>{"+c+"}"); w(a,"document.querySelector('.ivC img')",60000); open(f'/tmp/card_{g}.png','wb').write(base64.b64decode(a.ev("document.querySelector('.ivC img').src").split(',')[1])); ims.append(Image.open(f'/tmp/card_{g}.png').convert('RGB'))
# 假相機：QR 放在畫面中間，小小一個
def cam(size,name):
    f=Image.new('RGB',(1280,720),(120,110,100)); q=im.crop((190,735,890,1435)).resize((size,size)); f.paste(q,(640-size//2,360-size//2)); f.save(name+'.png'); subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',name+'.png','-t','2','-r','10','-pix_fmt','yuvj420p',name+'.mjpeg'])
cam(420,'/tmp/cam')
b=mk(a.p,init=NBX,args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture=/tmp/cam.mjpeg']); b.c.grant_permissions(['camera']); b.ev("S.nick='小美';S.lbOk=2;S.voice=false;window.__h=SCAN.hit;SCAN.hit=()=>false")
b.ev("NET.lobby('go',{})"); b.wait(300); b.shot('i5'); b.tap('[data-a=scan]'); ok('相機開起來',w(b,"SCAN.st&&document.querySelector('.scV video').videoWidth>0")); ok('預設 1 倍',w(b,"SCAN.z===1&&document.querySelector('.scZ>b').textContent==='1.0×'")); b.wait(600); b.shot('i3')
b.tap('[data-z="2"]'); ok('按鈕調倍率',b.ev("SCAN.z===2")); b.ev("()=>{const r=document.querySelector('.scZ input');r.value=100;r.dispatchEvent(new Event('input'))}"); ok('拉桿調到最大',b.ev("Math.abs(SCAN.z-SCAN.hi)<.01")); b.ev("SCAN.zoom(99)"); ok('不會超過上限',b.ev("SCAN.z===SCAN.hi"))
b.pg.locator('.scV').click(position={'x':80,'y':200}); ok('點畫面對焦有提示框',b.ev("document.querySelector('.scR').classList.contains('on')")); b.ev("SCAN.zoom(1);SCAN.hit=window.__h")
ok('掃到就自動進房',w(b,"NET.R&&!SCAN.sh",20000) and b.ev("NET.R.code")==code); ok('房主看到朋友坐下',w(a,"TN.count()===2")); ok('相機已關閉',b.ev("SCAN.st===null"))
ok('主鏡頭選擇',b.ev("(()=>{const f=L=>SCAN.pick(L.map(l=>({label:l,deviceId:l}))).label;return f(['camera2 2, facing back','camera2 1, facing front','camera2 0, facing back'])==='camera2 0, facing back'&&f(['Back Ultra Wide Camera','Back Camera','Front Camera'])==='Back Camera'})()"))
# 相簿圖片
b.ev("TN.quit()"); b.wait(400); b.ev("()=>{sheets.slice().forEach(s=>s.close());SCAN.open()}"); b.wait(300); b.ev("SCAN.stop()"); z=base64.b64encode(open('/tmp/card.png','rb').read()).decode(); b.ev("async s=>SCAN.file(await(await fetch('data:image/png;base64,'+s)).blob())",z); ok('從相簿圖片進房',w(b,"NET.R&&NET.up")); b.ev("()=>{TN.on?TN.quit():NET.leave();sheets.slice().forEach(s=>s.close())}")
# App 被連結叫起來
b.wait(500); b.ev("c=>onLink('?room='+c+'&g=b2')",code); ok('點連結直接進房',w(a,"TN.count()===2") and w(b,"TN.on")); b.ev("TN.quit()")
# 網頁版
v=mk(a.p,nb=False); v.ev("1"); v.pg.goto(v.pg.url+'?room='+code+'&g=b2'); ok('電腦網頁點連結直接進房',w(v,"NET.R&&NET.R.code==='"+code+"'")); v.ev("NET.leave()")
v.pg.add_init_script("Object.defineProperty(navigator,'userAgent',{get:()=>'Mozilla Android 15'})"); v.pg.goto(v.pg.url.split('?')[0]+'?room='+code+'&g=b2'); ok('手機網頁先問要不要用 App',w(v,"document.querySelector('.ivW a')?.href.startsWith('intent://room/"+code+"')")); v.wait(400); v.shot('i4')
for x in (a,b,v): print([e for e in x.err if 'GL' not in e and 'GPU' not in e and 'ERR_' not in e][:4])
R.append(not any(e.startswith('PE') for x in (a,b,v) for e in x.err)); print(sum(R),'/',len(R))
q=Image.new('RGB',(540*5,810),'white')
for i,m in enumerate([im]+ims): q.paste(m.resize((530,795)),(i*540,0))
q.save('/tmp/cards.png'); S=[Image.open(f'/tmp/s_i{i}.png') for i in (1,2,5,3,4)]; q=Image.new('RGB',(420*5,910),'white')
for i,m in enumerate(S): q.paste(m.resize((412,892)),(i*420,0))
q.save('/tmp/scr.png'); [x.close() for x in (v,b,a)]
