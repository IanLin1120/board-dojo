import sys; sys.path.insert(0,'/home/claude/bd/test'); from h import *
from a2 import tap
a=App(w=360,h=760); a.click('[data-a=go]'); a.w(300)
def closeall(): a.ev("sheets.slice().forEach(s=>s.close())"); a.w(320)
def tab(g,t): closeall(); a.ev(f"setGame('{g}');showTab('{t}')"); a.w(400)
chk="""()=>{const o=[];document.querySelectorAll('button,.btn,.tag,.setR b,h1,.sub').forEach(e=>{if(!e.offsetParent||e.closest('.hScroll,.pal'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>innerWidth+1||r.left<-1))o.push('出界 '+e.textContent.trim().slice(0,20));if(e.tagName==='BUTTON'&&e.scrollWidth>e.clientWidth+2&&!e.closest('.mjH'))o.push('擠 '+e.textContent.trim().slice(0,24))});return [...new Set(o)].slice(0,12)}"""
def fit(n): 
    r=a.pg.evaluate(chk); 
    if r: print('版面',n,r)
fit('home'); a.shot('m0')
tab('mj','Play'); a.click('#playBody [data-j=new]'); a.w(300); a.click('.shFoot [data-a=go]'); a.w(600); a.click('#playTools [data-j=rec]'); a.w(300); a.shot('m1'); fit('mj')
for hand in range(2):
    for _ in range(200):
        st=a.ev("MjUI.g.phase")
        if st=='end': break
        if a.ev("!!MjUI.ask"):
            b=a.ev("mjClaimEval(MjUI.g.view(0),MjUI.g.last.k,MjUI.ask)[0].a"); 
            if a.ev("MjUI.rec") and _<30: a.shot('m2')
            a.click('[data-j=pass]') if b=='pass' else a.ev("(()=>{const E=mjClaimEval(MjUI.g.view(0),MjUI.g.last.k,MjUI.ask)[0];const i=MjUI.ask.findIndex(q=>q.a===E.a&&q.k===E.k);document.querySelector(`[data-j=cl][data-i=\"${i}\"]`).click()})()")
        elif a.ev("MjUI.g.turn===0&&MjUI.g.phase==='act'"):
            if a.ev("!!document.querySelector('[data-j=self]')"): a.click('[data-j=self]')
            else:
                if _%2==0: a.click('.mjH .rcm'); a.click('.mjH .rcm')
                else: a.ev("(()=>{const t=document.querySelector('.mjH .mt');t.click();document.querySelector('.mjH .sel').click()})()")
        a.w(120)
    print('牌局',hand,a.ev("JSON.stringify({w:MjUI.g.res.w,self:MjUI.g.res.self,t:MjUI.g.res.tai&&MjUI.g.res.tai.list,d:MjUI.g.res.d,sum:MjUI.g.pts})")); a.w(300); a.shot('m3')
    if hand==0: a.click('[data-j=next]'); a.w(400)
a.click('#playTools [data-j=ana]'); a.w(400); a.shot('m4'); fit('mjana')
tab('mj','Ana'); a.ev("AN.mjLoad({hand:MJ.parse('2233445566777888條').slice(0,16),melds:[]})"); a.w(400); print('清一色聽:',a.ev("document.querySelector('#anaBody').innerText").replace('\n',' ')[:200]); a.shot('m5')
tab('mj','Pz'); a.w(300); fit('mjpz'); a.ev("PZ.open(PZD.mj.find(p=>p.cat==='打哪一張'))"); a.w(200); a.ev("(()=>{const b=[...document.querySelectorAll('[data-pk]')].find(b=>+b.dataset.pk!==PZ.cur.p.ans);b.click()})()"); a.w(100); a.ev("document.querySelector('.mjH .sel').click()"); a.w(300); a.shot('m6'); fit('mjpz2')
print(a.err)
# 落子模式
for mode,n in (('confirm',1),('single',1)):
    a.ev(f"S.drop='{mode}'"); tab('go','Play'); a.ev("PL.start(PL.fresh('go',{init:{n:19},lv:1,me:0}))"); closeall(); a.w(500); tap(a,'PL.tb',60,1); a.w(200)
    if mode=='confirm': print('確認列',a.ev("document.querySelector('.cfm').innerText").replace('\n','|')); a.shot('d1'); a.click('.cfm [data-c="1"]'); a.w(100)
    print(mode,a.ev("PL.cur().s.mv.join()")); a.until("PL.can()&&PL.cur().an[PL.cur().s.i]",30000)
a.w(300); fit('go19'); a.shot('d2'); print('AI19',a.ev("PL.cur().s.mv.join()"))
# 拖曳對準
a.ev("S.drop='double'"); r=a.ev("(()=>{const c=PL.tb.V.cv.getBoundingClientRect(),p=PL.tb.V.XY(100),q=PL.tb.V.XY(104);return [c.left+p[0],c.top+p[1],c.left+q[0]]})()"); a.pg.mouse.click(r[0],r[1]); a.pg.mouse.move(r[0],r[1]); a.pg.mouse.down(); a.pg.mouse.move(r[0]+15,r[1]); a.pg.mouse.move(r[2],r[1]); a.w(50); a.pg.mouse.up(); print('拖曳後',a.ev("PL.tb.T||0"),a.ev("document.querySelector('.cfm').innerText"),a.ev("PL.cur().s.mv.length"))
# 數子、認輸
a.ev("PL.start(PL.fresh('go',{init:{n:9,b:'D1 D2 D3 D4 D5 D6 D7 D8 D9 C3 C7'.split(' '),w:'E1 E2 E3 E4 E5 E6 E7 E8 E9 G5'.split(' ')},lv:2,me:2}))"); closeall(); a.ev("PL.user('虛手')"); a.w(500); a.ev("PL.user('虛手')"); a.until("document.querySelector('.dlgB')&&/數子/.test(document.querySelector('.dlgT').textContent)",30000); print(a.ev("document.querySelector('.dlgB').innerText")); a.click('.dlgBtns .btn'); a.w(500); print(a.ev("PL.cur().done&&PL.cur().done.r"),a.ev("DB.recs.length")); a.shot('d3')
# 返回鍵
a.ev("showTab('Pz')"); print('返回',a.ev("[__back(),curTab,__back()].join()"))
# 深色＋設定
a.ev("S.theme='dark';applyTheme();showTab('Set')"); a.w(300); a.shot('d4'); fit('set'); a.ev("setGame('go');showTab('Play')"); a.w(300); a.shot('d5'); v0=a.ev("__vib"); a.pg.mouse.click(180,745-60-5); a.w(60); a.pg.mouse.click(30,140); a.w(80); print('震動增加',a.ev("__vib")-v0)
for t in ('Learn','Ana','Pz'): tab('chess',t); fit('chess'+t); tab('xq',t); fit('xq'+t); tab('go',t); fit('go'+t)
print(a.err); sheet(['m0','m1','m3','m4','m5','m6'],'/tmp/o1.png',300); sheet(['d1','d2','d3','d4','d5'],'/tmp/o2.png',320)
