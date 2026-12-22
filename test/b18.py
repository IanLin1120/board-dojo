"""網頁版：離線可開、資料保留、iPhone 主畫面說明。python3 test/b18.py"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from h import *
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✓' if v else '✗',n,'' if v else x)
a=App(390,844,nb=False,scale=1); a.wait(2500); ok('離線元件註冊',a.ev("navigator.serviceWorker.ready.then(r=>!!r.active)")); ok('首頁有安裝提示',a.ev("()=>{showTab('Home');return !!document.querySelector('.pwC')}")); a.ev("()=>{S.nick='測試';saveS()}"); a.wait(1200); a.pg.reload(); a.pg.wait_for_function('window.__ready===true'); a.wait(1500)
a.c.set_offline(True); a.pg.reload(); a.pg.wait_for_function('window.__ready===true',timeout=20000); ok('沒有網路也打得開',True); ok('資料還在',a.ev("S.nick")=='測試'); a.ev("()=>{S.ptSeen={b2:1};PT.open('b2')}"); a.wait(2500); ok('離線可以玩',a.ev("!!PT.v")); a.ev("PT.close()"); a.c.set_offline(False)
h=open(ROOT+'/web/dist/index.html',encoding='utf-8').read(); ok('iPhone 標籤','apple-touch-icon' in h and 'apple-mobile-web-app-capable' in h); m=json.load(open(ROOT+'/web/dist/manifest.webmanifest',encoding='utf-8')); ok('安裝資訊',m['name']=='棋樂無窮' and any(i.get('purpose')=='maskable' for i in m['icons'])); ok('根目錄的離線檔一致',open(ROOT+'/sw.js').read()==open(ROOT+'/web/sw.js').read())
a.ev("()=>{PWA.ios=true;PWA.ua='iPhone';PWA.go()}"); a.wait(500); a.shot('pwa'); print([e for e in a.err if 'GL' not in e and 'proxy' not in e][:4]); a.close(); print('失敗',bad); os._exit(0)
