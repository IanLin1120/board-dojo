"""假裝在 iPhone 外殼裡：檢查設定頁文字、更新流程、震動、存檔、方向都有叫到外殼。ios.py"""
import json; from h import App
S=open('ios/App/nb.js',encoding='utf-8').read().replace('__LINK__','').replace('__VER__','3.25.0').replace('__DEV__','c'*16).replace('__PAD__','false')
INI="window.__m=[];window.webkit={messageHandlers:{nb:{postMessage(x){__m.push(x)}}}};"+S
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✓' if v else '✗',n,x if not v or x else '',flush=True)
a=App(402,874,nb=False,init=INI,scale=1.5)
a.ev("()=>{S.onboard=true;S.haptic=true;S.hapLv=2;S.autoUpd=false;sheets.slice().forEach(s=>s.close());0}"); a.wait(500)
ok('認得是 iPhone App',a.ev("[IS_APP,IOSA,PWA.web,document.documentElement.classList.contains('iosApp')]")==[True,True,False,True])
a.ev("()=>{__m.length=0;buzz(20);0}"); a.wait(80); a.ev("()=>{NB.vibrate2(120,200);0}"); v=a.ev("__m.filter(x=>x.f==='vib').map(x=>x.a)"); ok('震動有送出毫秒和強度',len(v)==2 and v[1]==[120,200] and v[0][1]>0,v)
a.ev("()=>{showTab('Set');0}"); a.wait(900); T=a.ev("document.querySelector('#pgSet').innerText"); ok('設定頁沒有 APK 字樣','APK' not in T.replace('分享這個 App','').replace('傳最新版 APK 下載網址',''),[l for l in T.split('\n') if 'APK' in l]); ok('寫 iPhone App','iPhone App v3.25.0' in T,[l for l in T.split('\n') if 'iPhone' in l]); a.pg.screenshot(path='/tmp/s_i1.png',full_page=False)
a.ev("()=>{const b=document.querySelector('[data-a=updChk]');b&&b.scrollIntoView({block:'center'});0}"); a.wait(300); a.pg.screenshot(path='/tmp/s_i2.png')
a.ev("()=>{Upd.getJson=async()=>({app:'9.9.9',apkName:'9.9.9',notes:'v9.9.9；・測試一；・測試二'});Upd.check(true);0}"); a.wait(700); T=a.ev("Upd.dlg.el.innerText"); ok('更新視窗：不用接電腦','不用接電腦' in T and '安裝' not in T,T[:120]); a.pg.screenshot(path='/tmp/s_i3.png')
a.ev("()=>{__m.length=0;[...Upd.dlg.el.querySelectorAll('button')].find(b=>/更新/.test(b.textContent)).click();0}"); a.wait(300); ok('按更新會叫外殼下載',a.ev("__m.filter(x=>x.f==='webUpd').map(x=>x.a[0])")==['9.9.9']); a.ev("Upd.onIos('')"); ok('下載好就重新載入',a.ev("__m.some(x=>x.f==='reload')")); a.ev("Upd.onIos('網路連線失敗')"); a.wait(300); ok('失敗會說原因','網路連線失敗' in a.ev("Upd.dlg.el.innerText")); a.ev("()=>{Upd.dlg.close();0}")
a.ev("async()=>{__m.length=0;await saveFile('測試.json',new Blob(['{\"a\":1}'.repeat(200000)]));0}"); m=a.ev("__m.map(x=>x.f)"); ok('存檔分段送出',m[0]=='saveBegin' and m[-1]=='saveEnd' and m.count('saveChunk')>=2,m)
a.ev("()=>{__m.length=0;ORI.set(1);ORI.set(0);openUrl('https://a.b/');copyText('x');0}"); a.wait(200); ok('方向、連結、複製',[x for x in a.ev("__m.map(x=>x.f)") if x!='vib'][:4]==['orient','orient','open','copy'],a.ev("__m.map(x=>x.f)"))
a.ev("()=>{lookSheet();0}"); a.wait(600); a.ev("()=>{document.querySelector('.shWrap.on [data-i=\"3\"]').click();__m.length=0;document.querySelector('.shWrap.on [data-a=ok]').click();0}"); a.wait(300); ok('換桌面圖示',a.ev("__m.filter(x=>x.f==='look').map(x=>x.a[0])")==[3])
a.ev("()=>{engSheet('go');0}"); a.wait(600); ok('外部引擎寫明不能用','iPhone 不能使用外部引擎' in a.ev("sheets[sheets.length-1].el.innerText")); a.ev("()=>{sheets.slice().forEach(s=>s.close());0}")
e=[x[:200] for x in a.err if 'GL Driver' not in x]; ok('沒有錯誤',not e,e[:3]); print(sum(R),'/',len(R)); a.close()
from PIL import Image
o=Image.new('RGB',(1206,874)); [o.paste(Image.open(f'/tmp/s_i{i}.png').convert('RGB').resize((402,874)),((i-1)*402,0)) for i in (1,2,3)]; o.save('/tmp/s_i.jpg',quality=85)
