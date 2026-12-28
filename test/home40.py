"""個人的家（單機）：第一次挑佈置、走路、坐下、裝潢的每個按鈕、拖曳、放不下會退回、復原、拍照、權限、存檔後還在。home40.py [寬x高]"""
import sys; sys.path.insert(0,'test' if __import__('os').path.isdir('test') else '.'); from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x'))
a=App(W,H,scale=1,init="(()=>{const P=WebGL2RenderingContext.prototype;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced'])P[k]=()=>{}})()")
a.ev("()=>{S.voice=false;S.sound=false;S.cast=['man','wu','ala','gin'];saveS();0}")
def hit(q,t=300):
    b=a.ev("q=>{const L=[...document.querySelectorAll(q)].filter(e=>e.offsetWidth),e=L[L.length-1];if(!e||e.disabled)return null;e.scrollIntoView({block:'nearest',inline:'nearest'});const b=e.getBoundingClientRect(),x=b.left+b.width/2,y=b.top+b.height/2,h=document.elementFromPoint(x,y);return h&&(h===e||e.contains(h)||h.contains(e))?[x,y]:null}",q)
    if not b: ok('按得到 '+q,False); return
    a.pg.mouse.click(*b); a.wait(t)
def scr(x,y,z): return a.ev("([x,y,z])=>{const b=HR.Z.c.getBoundingClientRect(),p=HR.scr(x,y,z);return [p[0]+b.left,p[1]+b.top]}",[x,y,z])
def tap(p,t=300): a.pg.mouse.click(*p); a.wait(t)
def drag(p,q,n=12):
    a.pg.mouse.move(*p); a.pg.mouse.down()
    for i in range(1,n+1): a.pg.mouse.move(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); a.wait(16)
    a.wait(120); a.pg.mouse.up(); a.wait(250)
G=lambda j:a.ev("()=>{const Z=HR.Z,I=Z&&Z.h.I,E=HOM.ed,D=HOM.D;return "+j+"}")
a.ev("()=>{HOM.mine();0}"); a.wait(900); ok('第一次先挑佈置',a.ev("document.querySelectorAll('.hmPs [data-p]').length")==7); hit('.hmPs [data-p=cozy]'); hit('.shFoot .btn.pri',3500); ok('搬進去了',G("I.length")==25,G("I.length")); ok('標題有名字',G("$('.hm8 .ptH b').textContent.endsWith('的家')"))
ok('按鈕一樣大',a.ev("new Set([...document.querySelectorAll('.hmK button')].map(b=>Math.round(b.offsetWidth)+'x'+Math.round(b.offsetHeight))).size")==1)
a.pg.wait_for_function("HR.Z.P.me&&HR.Z.P.me.d&&!(HR.Z.P.me.L||[]).length",timeout=20000); p0=G("[Z.P.me.x,Z.P.me.z]"); tap(scr(1.5,0,7)); a.wait(3500); p1=G("[Z.P.me.x,Z.P.me.z]"); ok('點地板走過去',abs(p1[0]-1.5)<.4 and abs(p1[1]-7)<.4,[p0,p1])
i=G("I.findIndex(x=>x.k==='sofa3')"); tap(scr(4.5,.55,.95)); a.wait(5000); ok('點沙發坐下',G("Z.P.me.s&&Z.P.me.s[0]")==i,G("[Z.P.me.s,Z.P.me.x,Z.P.me.z,Z.P.me.y]")); tap(scr(7.8,0,7)); a.wait(4000); ok('站起來走開',G("!Z.P.me.s&&Z.P.me.y===0&&Math.hypot(Z.P.me.x-7.8,Z.P.me.z-7)<.5"),G("[Z.P.me.x,Z.P.me.z]"))
az=G("Z.az"); r=a.ev("()=>{const b=HR.Z.c.getBoundingClientRect();return [b.left+b.width*.5,b.top+b.height*.8]}"); drag(r,[r[0]+60,r[1]]); ok('拖空白處轉鏡頭',abs(G("Z.az")-az)>.1); ok('拖完不會誤走',G("!(Z.P.me.L||[]).length"))
hit('.hmK [data-h=emo]'); ok('表情列',a.ev("document.querySelectorAll('.hmEm button').length")==12); hit('.hmEm [data-k=joy]'); ok('表情出現',a.ev("!!document.querySelector('.hmSy.k')")); a.ev("()=>{HR.Z.az=.785;HR.lim();0}")
# 裝潢
hit('.hmK [data-h=edit]',900); ok('進裝潢',G("!!E")); ok('分類十種',a.ev("document.querySelectorAll('.hmTabs button').length")==10)
for g in 'seat table store light plant deco rug wall wp fl'.split(): a.ev("g=>{$(`.hmTabs [data-g=${g}]`).click();0}",g); a.wait(120); ok('分類 '+g,a.ev("document.querySelectorAll('.hmIt button').length")>5)
a.wait(2500); ok('縮圖都有',a.ev("document.querySelectorAll('.hmIt i:not(.ok)').length")==0); hit('.hmIt [data-k=marb]'); ok('換地板',G("Z.h.f")=='marb'); a.ev("()=>{$('.hmTabs [data-g=wp]').click();0}"); a.wait(150); hit('.hmIt [data-k=star]'); ok('換牆壁',G("Z.h.w")=='star')
a.ev("()=>{$('.hmTabs [data-g=plant]').click();0}"); a.wait(150); n=G("I.length"); hit('.hmIt [data-k=cact]'); ok('放一盆仙人掌',G("I.length")==n+1 and G("E.it&&E.it.k")=='cact'); q=G("[E.it.x,E.it.z]"); hit('.hmTb [data-h=rot]'); ok('旋轉',G("E.it.r")==1); hit('.hmTn [data-i="2"]'); ok('換色',G("E.it.c")==2)
P=scr(q[0],.35,q[1]); a.ev("()=>{const o=HR.pick;0}"); t=G("(()=>{for(let z=7.5;z>5;z-=.25)for(let x=8.5;x>6;x-=.25){const o={...E.it,x,z};if(HR.ok(I.filter(i=>i!==E.it),o))return [x,z]}})()"); drag(scr(*[G("E.it.x"),.35,G("E.it.z")]),scr(t[0],.35,t[1])); ok('拖到新位置',abs(G("E.it.x")-t[0])<.3 and abs(G("E.it.z")-t[1])<.3,[q,t,G("[E.it.x,E.it.z]")])
b=G("[E.it.x,E.it.z]"); s=G("(()=>{const o=I.find(i=>i.k==='book');return [o.x,o.z]})()"); drag(scr(b[0],.35,b[1]),scr(s[0],.35,s[1])); ok('放在櫃子上會退回',G("[E.it.x,E.it.z]")==b,[b,G("[E.it.x,E.it.z]")])
n=G("I.length"); hit('.hmTb [data-h=dup]'); ok('複製',G("I.length")==n+1); hit('.hmTb [data-h=del]'); ok('收起',G("I.length")==n and G("!E.it")); hit('.hm8 [data-h=more]'); ok('復原',G("I.length")==n+1)
# 牆上的東西、桌上的小東西
a.ev("()=>{$('.hmTabs [data-g=wall]').click();0}"); a.wait(150); hit('.hmIt [data-k=mirr]'); ok('掛鏡子',G("E.it&&E.it.k==='mirr'")); w=G("[E.it.s,E.it.x,E.it.y]"); pt=lambda s,x,y: scr(0,y,x) if s else scr(x,y,0)
drag(pt(*w),pt(1,1.0,1.9)); ok('拖到另一面牆',G("E.it.s")==1 or w[0]==1,[w,G("[E.it.s,E.it.x,E.it.y]")]); hit('.hmTb [data-h=ok]'); a.ev("()=>{$('.hmTabs [data-g=deco]').click();0}"); a.wait(150); hit('.hmIt [data-k=cake]'); ok('蛋糕自動放桌上',G("E.it&&HR.ok0(I,E.it)")>.3,G("E.it&&[E.it.x,E.it.z,HR.ok0(I,E.it)]")); hit('.hmTb [data-h=ok]')
tap(scr(8.4,.5,4.75)); ok('點到大熊',G("E.it&&E.it.k")=='bear',G("E.it&&E.it.k")); hit('.hmTb [data-h=ok]')
hit('.hmF [data-h=pre]',500); hit('.hmPs [data-p=jp]',700); ok('套用現成佈置',G("Z.h.w")=='shoji' and G("I.length")==22); hit('.hm8 [data-h=more]',500); ok('復原回來',G("Z.h.w")=='star'); hit('.hmF [data-h=clr]',500); a.ev("()=>{[...document.querySelectorAll('.dlg button')].pop().click();0}"); a.wait(500); ok('清空',G("I.length")==0); hit('.hm8 [data-h=more]',600); m=G("I.length"); ok('清空也能復原',m>20,m)
hit('.hmF [data-h=fin]',900); ok('完成',G("!E&&!!D.im&&D.im.length>1000"))
hit('.hm8 [data-h=cam]',900); ok('拍照',a.ev("!!document.querySelector('.hmPh')")); a.ev("()=>{sheets[sheets.length-1].close();0}"); a.wait(400)
hit('.hm8 [data-h=more]',500); a.pg.fill('.hmNm','小滿的書房'); a.ev("()=>{$('.hmNm').dispatchEvent(new Event('change',{bubbles:true}));0}"); hit('[data-q=m] [data-v=n]'); ok('夜晚',G("Z.md")=='n'); ok('改名',G("D.nm")=='小滿的書房' and a.ev("$('.hm8 .ptH b').textContent")=='小滿的書房'); a.ev("()=>{sheets[sheets.length-1].close();0}"); a.wait(600)
hit('.hm8 [data-h=back]',700); ok('離開',a.ev("!HOM.el&&!HR.Z&&!document.querySelector('.hm8')")); a.ev("()=>{HOM.D=null;HOM.ldg=null;HOM.mine();0}"); a.wait(3000); ok('重開還在',G("I.length")==m and G("Z.h.w")=='star' and G("D.nm")=='小滿的書房',G("[I.length,Z.h.w,D.nm]"))
for i in range(6): a.ev("()=>{HOM.close();0}"); a.wait(300); a.ev("()=>{HOM.mine();0}"); a.wait(1500)
ok('開關六次還正常',G("!!Z&&!!Z.P.me"))
E=[str(e)[:260] for e in a.err if 'proxy' not in str(e) and 'GL Driver' not in str(e) and 'net::' not in str(e) and 'willRead' not in str(e)]; ok('沒有錯誤',not E,E[:4]); print('問題',bad)
