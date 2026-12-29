"""畫面幀率：每種螢幕更新率、每種選項，畫的間隔對不對、均不均勻；畫面上的設定能不能用。fps36.py"""
import sys, json; from h import App; bad = 0
def ok(n, c, x=''):
    global bad; bad += not c; print('✅' if c else '❌', n, x)
a = App(412, 892, scale=1.5, init="(()=>{window.__dr=0;const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const f=P[k];P[k]=function(...x){if(__dr)return f.apply(this,x)}}})()")
def shot(n): a.ev('()=>{window.__dr=1;0}'); a.wait(1500); a.pg.screenshot(path=n); a.ev('()=>{window.__dr=0;0}')
a.ev("()=>{S.voice=false;S.sound=false;S.onboard=true;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));sheets.slice().forEach(s=>s.close());0}")
# 假的螢幕：每一格的時間有一點抖動，偶爾漏掉一格；gate 只看時間
SIM = """([H,w,cpu])=>{const o=FPS.v;FPS.v=w;const Z={r:{shadowMap:{},getPixelRatio:()=>2,setPixelRatio(){}},qk:'__t',pc:null},R=mkRand(7);let t=1000,L=[],l=0;for(let i=0;i<H*20;i++){t+=1000/H*(R()<.004?2:1);const n=t+(R()-.5)*.6;if(T3.gate(Z,n,true)){Z.pc.cpu=cpu;if(i>H*2)L.push(n-l);l=n}}FPS.v=o;const m=L.reduce((a,b)=>a+b)/L.length,sd=Math.sqrt(L.reduce((a,b)=>a+(b-m)**2,0)/L.length);return [+(1000/m).toFixed(1),+sd.toFixed(2),Z.pc.dv,L.filter(x=>x>m*1.8).length]}"""
for H, w, e in ((120, 0, 120), (120, 120, 120), (120, 60, 60), (120, 40, 40), (120, 30, 30), (90, 90, 90), (90, 45, 45), (90, 30, 30), (60, 60, 60), (60, 30, 30), (60, 120, 60), (144, 72, 72), (144, 60, 72), (120, 90, 120)):
    r = a.ev(SIM, [H, w, 2]); ok(f'{H}Hz 螢幕選 {w or "自動"}：{r[0]} 格', abs(r[0] - e) < 1.6, f'誤差 {r[1]} 毫秒')
ok('自己選的不會被改掉', a.ev("""()=>{FPS.v=120;const Z={r:{shadowMap:{},getPixelRatio:()=>2,setPixelRatio(){}},qk:'__t'};let t=0;for(let i=0;i<4000;i++){t+=i%3?8.3:25;if(T3.gate(Z,t,true))Z.pc.cpu=20}const v=Z.pc.dv;FPS.v=0;S.gdv&&delete S.gdv.__t;return v}""") == 1)
ok('自動時跑不動會固定成一半', a.ev("""()=>{FPS.v=0;const Z={r:{shadowMap:{},getPixelRatio:()=>2,setPixelRatio(){}},qk:'__t'};let t=0;for(let i=0;i<4000;i++){t+=i%3?8.3:25;if(T3.gate(Z,t,true))Z.pc.cpu=20}const v=Z.pc.dv;S.gdv&&delete S.gdv.__t;S.gq&&delete S.gq.__t;return v}""") == 2)
LS = """()=>[[60,90,120],[60,120],[60],[120],[1,10,30,60,90,120],[60,90,120,144],[60,120,144,165],[60,90,120,144,165,185]].map(m=>{FPS.md=m;FPS.top=FPS.hz=0;const r=FPS.list().join('/');FPS.md=null;return r}).join('  ')"""
r = a.ev(LS); ok('手機支援的更新率變成按鈕', r == '30/60/90/120  30/60/120  30/60  30/60/120  30/60/90/120  30/60/90/120/144  30/60/120/144/165  30/60/144/165/185' or r == '30/60/90/120  30/60/120  30/60  30/60/120  30/60/90/120  30/60/90/120/144  30/60/120/144/165  30/60/120/165/185', r)
r = a.ev("()=>[60,90,120,144,165,240].map(h=>{FPS.md=[];FPS.top=h;FPS.hz=0;const r=FPS.list().join('/');FPS.md=null;FPS.top=0;return r}).join('  ')"); ok('網頁用量到的最高值算', '144/' not in r.split('  ')[0] and all(x.split('/')[-1] == h for x, h in zip(r.split('  '), ('60', '90', '120', '144', '165', '240'))), r)
# 環遊地王
a.ev('()=>{FPS.ct=FPS.c=FPS.n=0;FPS.hz=0;0}')
a.ev("()=>{FPS.md=[60,90,120,144];MO.start({map:'tw',lap:40,dice:2,np:4,lv:3,catch:1,bz:28,sh:''})}"); a.pg.wait_for_function("MO.Z&&MO.Z.on", timeout=90000); a.wait(6000)
a.ev("MO.camSet();0"); a.wait(1500); shot('/tmp/v36/fps_mo.png'); ok('環遊地王：視角與畫質裡有幀率', a.ev("$$('.moHd [data-fps]').map(b=>b.textContent.trim()).join()") == '自動,30,60,90,120,144,')
w = a.ev("$$('.moHd .seg button[data-fps]').map(b=>Math.round(b.getBoundingClientRect().width))"); ok('寫出這台手機的最高', '144' in a.ev("$('.moHd .fpsH').textContent"), a.ev("$('.moHd .fpsH').textContent")); ok('按鈕一樣寬', max(w) - min(w) <= 1, w)
a.pg.click('.moHd [data-fps="30"]'); a.wait(2600); ok('選 30 馬上變', a.ev("FPS.v") == 30 and a.ev("FPS.n") <= 31, [a.ev("FPS.n"), a.ev("$('[data-fpsn] small').textContent")])
a.pg.click('.moHd [data-fps="show"]'); a.wait(400); ok('顯示幀率', a.ev("!!$('.mo .fpsT')||!!MO.el.querySelector('.fpsT')")); a.ev("()=>{sheets.slice(-1)[0].close();0}"); a.wait(1200); shot('/tmp/v36/fps_mo2.png')
a.pg.set_viewport_size({'width': 892, 'height': 412}); a.wait(1800); a.ev("MO.camSet();0"); a.wait(1200); shot('/tmp/v36/fps_moL.png'); a.ev("()=>{sheets.slice(-1)[0].close();MO.close();0}"); a.wait(500); a.pg.set_viewport_size({'width': 412, 'height': 892}); a.wait(500)
ok('離開後標示收掉', a.ev("()=>{FPS.badge();return !document.querySelector('.fpsT')}"))
# 牌桌
a.ev("()=>{sheets.slice().forEach(s=>s.close());PT.open('te',{lv:2});0}"); a.wait(2500); a.ev("()=>{for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button,.shWrap button')].find(x=>/^(開始|知道了|開始玩)/.test(x.textContent.trim()));b&&b.click()}0}"); a.wait(3500); a.pg.click('.pty [data-x=more]'); a.wait(500); shot('/tmp/v36/fps_pt1.png'); a.pg.click('.pty [data-x=fps]'); a.wait(1500); shot('/tmp/v36/fps_pt2.png')
a.pg.click('.moHd [data-fps="60"]'); a.wait(300); ok('牌桌也能選', a.ev("FPS.v") == 60); a.ev("()=>{sheets.slice(-1)[0].close();0}"); a.wait(900); ok('牌桌有顯示幀率', a.ev("!!PT.el.querySelector('.fpsT')")); shot('/tmp/v36/fps_pt3.png')
a.pg.set_viewport_size({'width': 892, 'height': 412}); a.wait(1500); a.pg.click('.pty [data-x=more]'); a.wait(500); shot('/tmp/v36/fps_ptL.png'); ok('橫的選單沒有超出畫面', a.ev("()=>{const L=[...document.querySelectorAll('.ptMore button')].map(b=>b.getBoundingClientRect().bottom),m=document.querySelector('.ptMore');return Math.max(...L)<=innerHeight||m.scrollHeight>m.clientHeight&&m.getBoundingClientRect().bottom<=innerHeight}")); a.pg.set_viewport_size({'width': 412, 'height': 892}); a.wait(300); a.ev("PT.close();0")
# 換到不支援的手機、系統壓低更新率、只存在這台手機
ok('只存在這台手機，不進備份', a.ev("()=>{FPS.set(144);return S.fps===undefined&&JSON.parse(localStorage.getItem('bd.fps')).v===144}")); ok('別台手機沒有 144 就用最接近的', a.ev("()=>{const m=FPS.md;FPS.md=[60,120];FPS.hz=0;const r=FPS.cur(FPS.list());FPS.md=m;return r}") == 120)
ok('系統把螢幕壓低時會說明', '60 Hz' in a.ev("()=>{const n=FPS.nat;FPS.nat=()=>60;FPS.hz=60;FPS.hn=9;FPS.lt=performance.now();const r=FPS.low();FPS.nat=n;return r}")); ok('沒壓低時不說', a.ev("()=>{const n=FPS.nat;FPS.nat=()=>144;FPS.hz=144;FPS.hn=9;FPS.lt=performance.now();const r=FPS.low();FPS.nat=n;return r}") == '')
# 設定頁
a.ev("showTab('Set');0"); a.wait(1200); a.ev("()=>{$('#setBody .fpsB').scrollIntoView({block:'center'});0}"); a.wait(900); shot('/tmp/v36/fps_set.png'); a.pg.click('#setBody [data-fps="0"]'); a.wait(300); ok('設定頁也能選', a.ev("FPS.v") == 0 and a.ev("S['undefined']===undefined"))
print([e for e in a.errs if 'proxy' not in e][:4] if hasattr(a, 'errs') else ''); print('問題', bad)
