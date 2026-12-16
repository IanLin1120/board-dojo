import sys,json,re; sys.path.insert(0,'/home/claude/bd/test'); from h import *
html=open('/home/claude/bd/web/dist/index.html',encoding='utf8').read()
a=App(); H={'Access-Control-Allow-Origin':'*'}; R={'app':'1.0.1','apk':10000,'apkName':'1.0.0','minApk':'1.0.0','notes':'測試更新'}; body={'h':html.replace("const APP_VERSION = '1.0.0'","const APP_VERSION = '1.0.1'")}; hits=[]
def rt(r):
    u=r.request.url; hits.append(u.split('/')[-1].split('?')[0])
    if 'version.json' in u: r.fulfill(json=R,headers=H)
    elif 'apks.json' in u: r.fulfill(json=[{'v':'1.1.0','file':'棋樂無窮_v1.1.0.apk','date':'2026-12-16','size':900000,'notes':'新功能'},{'v':'1.0.0','file':'棋樂無窮_v1.0.0.apk','date':'2026-12-15','size':800000}],headers=H)
    elif 'index.html' in u: r.fulfill(body=body['h'],content_type='text/html',headers=H)
    else: r.abort()
a.c.unroute('https://ianlin1120.github.io/**'); a.c.route('https://ianlin1120.github.io/**',rt)
a.click('[data-a=go]'); a.w(400); a.until("document.querySelector('.dlgT')&&/已下載新版本/.test(document.querySelector('.dlgT').textContent)",12000); print('① 開啟自動檢查→',a.ev("document.querySelector('.dlgT').textContent+' / '+document.querySelector('.dlgB').textContent")); a.shot('u1')
a.ev("S.level.go=3;saveS();DB.my.push({id:'myx',g:'go'});IDB.put('kv','my',[])"); a.w(400); a.click('.dlgBtns .btn'); a.w(1500); a.until('window.__ready'); print('② 套用後版本',a.ev("APP_VERSION+' OTA='+window.__OTA+' 資料保留 lv='+S.level.go"))
a.ev("showTab('Set')"); a.w(300); a.ev("document.querySelector('#updCard').scrollIntoView()"); a.w(200); a.shot('u2'); print('③ 設定卡',a.ev("document.querySelector('#updCard').innerText").replace('\n',' '))
a.click('[data-a=updApk]'); a.until("document.querySelector('.relR')"); a.w(300); a.shot('u3'); a.click('.relR [data-u]'); a.w(300); print('④ 安裝網址',a.ev("decodeURIComponent(window.__apk)")); a.ev("Upd.onApk({state:'download',pct:.4})"); print(a.ev("document.querySelector('#apkTx').textContent")); a.shot('u4'); a.ev("Upd.onApk({state:'error',msg:'x'})"); a.w(300); print(a.ev("document.querySelector('.dlgT').textContent")); a.ev("sheets.slice().forEach(s=>s.close())"); a.w(300)
R.update(apkName='1.1.0',minApk='1.1.0',app='1.1.0'); a.click('[data-a=updChk]'); a.w(800); print('⑤ 強制 APK',a.ev("[...document.querySelectorAll('.dlgT,.dlgB')].slice(-2).map(e=>e.textContent).join(' / ')")); a.ev("sheets.slice().forEach(s=>s.close())"); a.w(300)
a.click('[data-a=updBack]'); a.w(300); a.click('.dlgBtns .btn'); a.w(1500); a.until('window.__ready'); print('⑥ 還原',a.ev("APP_VERSION+' OTA='+window.__OTA"))
# 壞掉的更新 → 兩次失敗自動退回
R.update(app='1.0.2',apkName='1.0.0',minApk='1.0.0'); a.ev("(async()=>{const h='<html><body>'+\"const APP_VERSION = '1.0.2'\"+'</body></html>';await Upd.store(h);lsSet('bd.ota',{ver:'1.0.2',minApk:''})})()"); a.w(400)
for i in range(3): a.pg.goto(f'http://127.0.0.1:{a.port}/index.html'); a.w(900); print('⑦ 第',i+1,'次開啟 ready=',a.ev("!!window.__ready"))
print('自動退回內建',a.ev("APP_VERSION")); a.ev("sheets.slice().forEach(s=>s.close())")
a.ev("showTab('Set')"); a.click('[data-a=updShare]'); a.w(300); a.click('[data-s=qr]'); a.w(900); a.shot('u5'); a.ev("sheets.slice().forEach(s=>s.close())"); a.w(300)
# 定石
a.ev("setGame('go');showTab('Learn')"); a.click('[data-md=jo]'); a.click('[data-jo=j33]'); a.w(200)
for m in 'C3 C4 D3 F3 F2 G2 E3 F4 E4 E5 D5 B5 D6 E6 E7 F7'.split(): a.ev(f"JO.go(JO.node().k.find(x=>x.m==='{m}'))"); a.w(40)
a.w(300); a.shot('j1'); print('飛刀',a.ev("JO.node().t")[:40]); a.ev("document.querySelector('#pgLearn .pgBody').scrollTop=380"); a.w(200); a.shot('j2'); a.click('[data-jb="0"]'); a.w(100); a.ev("JO.off('K10')"); a.until("document.querySelector('#ofR .why')",30000); a.w(200); a.shot('j3'); a.ev("sheets.slice().forEach(s=>s.close())"); a.w(300); a.click('[data-jb=quiz]'); a.w(500); a.click('.shBody [data-t]'); a.w(400); a.shot('j4'); a.ev("sheets.slice().forEach(s=>s.close())"); a.w(300); a.click('[data-jb=ai]'); a.until("JO.cur.an&&JO.cur.an!=='load'",30000); print('現場評估',a.ev("document.querySelector('#joR').innerText").replace('\n',' ')[:200])
print(a.err); sheet(['u1','u2','u3','u4','u5'],'/tmp/o1.png'); sheet(['j1','j2','j3','j4'],'/tmp/o2.png')
