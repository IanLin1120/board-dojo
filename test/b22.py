"""v1.10：籌碼桌（面板不跳、大數字、新房間、獎懲、上頭）、提示在最上面、圍棋殘局整盤、AI 對打、自摸搓牌。python3 test/b22.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import App; from b5 import BOT
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✓' if v else '✗',n,'' if v else x,flush=True)
for w,h in ((892,412),(412,892),(820,1180),(1280,800)):
    a=App(w,h,scale=1); a.ev("()=>{S.voice=false;S.sound=false;S.t3d=false;S.ptSp='fast';S.ptSeen=Object.fromEntries(Object.keys(PGS).map(x=>[x,1]));S.ptO={te:{lim:0,bb:100}};S.bank={te100:[3804100,1645000,153500,37800]}}"); a.ev(BOT)
    for k in ('te','bj','xm','mj','b2','lb'):
        a.ev("k=>PT.open(k,{lv:2})",k); a.wait(400); a.ev("()=>{const b=$('[data-go]');if(b)b.click();window.PH=new Set();window.OV=0;window.pz=setInterval(()=>{if(!PT.el||!PT.v||!PT.v.phase&&!PT.v.n)return;PH.add($('.ptM',PT.el).offsetHeight);$$('.ptM .btn,.ptD span',PT.el).forEach(b=>{if(b.scrollWidth>b.clientWidth+1)OV=b.textContent})},50);window.bz=setInterval(()=>{try{if(PT.el&&!PT.done)BOT()}catch(e){}},260)}"); a.wait(9000)
        r=a.ev("()=>{clearInterval(pz);clearInterval(bz);const L=[...PH];PT.close();return [Math.max(...L)-Math.min(...L),OV,L]}"); ok(f'{w} {k} 面板不會上下跳',r[0]<=2,r); ok(f'{w} {k} 文字沒有超出按鈕',not r[1],r[1]); a.wait(200)
    a.close()
a=App(892,412,scale=1); a.ev("()=>{S.ptSeen=Object.fromEntries(Object.keys(PGS).map(x=>[x,1]));S.ptO={te:{lim:0,bb:100}};S.bank={te100:[99,5,6,7]};PT.open('te')}"); a.wait(500); a.ev("$('[data-go]').click()"); a.wait(2500)
a.ev("()=>{toast('測試')}"); a.wait(400); r=a.ev("$('#toast').getBoundingClientRect().bottom"); ok('牌桌提示在最上面',r<60,r); a.wait(2000); ok('兩秒內消失',a.ev("!$('#toast').classList.contains('on')"))
a.tap('[data-x=fresh]'); a.wait(400); a.ev("$$('.dlg .btn').find(b=>/重新開始/.test(b.textContent)).click()"); a.wait(900); ok('新房間每人 40,000',a.ev("S.bank.te100.join()")=='40000,40000,40000,40000' and a.ev("PT.H.g.bk.join()")=='40000,40000,40000,40000',a.ev("S.bank.te100.join()"))
a.ev("()=>{PT.H.g.tl=[0,1,0,0];window.SH=0;const c=FX.chip;FX.chip=(p,t,n)=>{if(/拼了/.test(t))SH++;return c(p,t,n)};PEV.tilt({p:1},PT.v,async()=>{})}"); a.wait(300); ok('上頭有演出',a.ev("SH")==1); a.ev("PT.close()"); a.wait(300)
a.ev("()=>{S.game='go';showTab('Pz')}"); a.wait(400); a.ev("PZ.open(PZ.all('go').find(p=>p.cat==='征子'))"); a.wait(500); r=a.ev("()=>{const c=$('#pzBody canvas:not(.th)');return PZ.V?0:1}")
ok('九路殘局畫整個棋盤',a.ev("()=>{const s=BoardView;return (()=>{const p=PZ.all('go').find(p=>p.cat==='征子'),c=document.createElement('canvas');document.body.append(c);const V=s(c,{size:300});V.set(St.draw(St.make('go',p.init)),{view:PZ.view(p,'go')});const q=V.XY(80),n=V.hit(q[0],q[1]);c.remove();return n>=0&&Math.abs(V.XY(80)[0]-V.XY(0)[0])<300})()}"))
a.ev("()=>{window.ZM=0;PT.open('mj')}"); a.wait(2500); a.ev("()=>{PT.tok++;const z=async()=>{};window.RR=PEV.mo({p:0},{...PT.v,act:true,drawn:PT.v.hand[0],self:[{a:'hu'}]},z)}"); a.wait(900); ok('摸到自摸牌會搓牌',a.ev("!!$('.rub')")); a.wait(2600); ok('搓完消失',a.ev("!$('.rub')"))
ok('沒有錯誤',not [e for e in a.err if 'WebGL' not in e],a.err[:3]); a.close(); print('失敗',bad)
