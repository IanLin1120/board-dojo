"""v1.7：各種螢幕大小、五子棋、出牌時間、圖示、進度條。python3 test/b13.py"""
import sys; sys.path.insert(0,'test'); from h import App
bad=0
def ok(n,v,x=''):
    global bad
    if not v: bad+=1
    print('✓' if v else '✗',n,x if not v else '')
def ovf(a): return a.ev("()=>document.documentElement.scrollWidth-innerWidth")
a=App(412,892); a.ev("showTab('Home')"); a.wait(500); a.shot('home'); a.ev("showTab('Set')"); a.wait(300); a.ev("$('[data-seg=ptLim]').scrollIntoView({block:'center'})"); a.wait(300); a.shot('lim')
z=a.ev("()=>$$('[data-seg=ptLim] button').map(b=>{const r=document.createRange();r.selectNodeContents(b);const t=r.getBoundingClientRect(),q=b.getBoundingClientRect();return [(t.left+t.width/2)-(q.left+q.width/2),t.left-q.left]})"); ok('出牌時間置中不擠',all(abs(d)<1.5 and m>14 for d,m in z),z)
a.ev("()=>{$$('[data-seg=ptLim] button')[1].click()}"); a.wait(200); ok('出牌時間是數字',a.ev("S.ptLim")==10); a.ev("()=>{S.ptLim=30;saveS();lookSheet()}"); a.wait(500); a.shot('look'); a.ev("()=>sheets.slice().forEach(x=>x.close())"); a.wait(300)
# 離線 Gemini
a.ev("()=>{Object.assign(NB,{nanoStatus(){},nanoDown(){window.__nd=(window.__nd||0)+1}});NANO.on({t:'st',s:1});NANO.get();NANO.on({t:'dl',d:0,n:2154*1048576});NANO.on({t:'hb',rx:1e9})}"); ok('Gemini 沒進度時跑動',a.ev("!!$('#nanoC .bar.ind')")); a.ev("$('#nanoC').scrollIntoView({block:'center'})"); a.ev("()=>{NANO.on({t:'hb',rx:1e9+3e8});NANO.on({t:'hb',rx:1e9+6e8})}"); a.wait(1200); ok('Gemini 用流量估算',a.ev("!$('#nanoC .bar').classList.contains('ind')") and '約 2' in a.ev("$('#nanoC small').textContent"),a.ev("$('#nanoC').innerText")); a.shot('nano')
a.ev("()=>NANO.on({t:'dl',d:1800*1048576,n:0})"); ok('Gemini 有進度就用真的',' 84%' in a.ev("$('#nanoC small').textContent")); a.ev("()=>{NANO.run=0;NANO.s=-2;NANO.on({t:'st',s:2})}"); ok('重開後接回下載',a.ev("window.__nd")==2 and a.ev("NANO.b.got")>5e8); a.ev("()=>NANO.on({t:'dl',ok:1})"); ok('完成後清掉',a.ev("!NANO.b&&!localStorage['bd.nano']")); a.close()
# 五子棋
for w,h in ((412,892),(360,640),(820,1180),(1180,820),(1440,900)):
    a=App(w,h,scale=1); a.ev("()=>{S.ptSeen={gm:1};S.drop='confirm';S.ptO={gm:{gr:'renju',t3:1,t4:1,ol:2,bl:0,fb:0,op:'free',sz:15}};PT.open('gm')}"); a.wait(700); a.tap('.sheet .btn.pri'); a.wait(1200)
    for _ in range(30):
        if a.ev("PT.v&&PT.v.turn===0"): break
        a.wait(200)
    r=a.ev("()=>{const c=$('.gmC canvas').getBoundingClientRect(),q=$$('.ptK .btn').map(b=>b.getBoundingClientRect());return [c.width,c.left,c.right,c.top,c.bottom,Math.max(...q.map(x=>x.bottom)),Math.max(...q.map(x=>x.right))]}"); ok(f'五子棋棋盤 {w}x{h}',r[0]>min(w,h)*.6 and r[1]>=0 and r[2]<=w+1 and r[4]<=h and r[5]<=h and r[6]<=w,r)
    if w==412:
        n0=a.ev("PT.v.mv.length")
        for k in range(3):
            a.ev("()=>PT.el.querySelector('[data-x=hint]').click()"); a.wait(1600); 
            if k==0: a.shot('gmh')
            a.ev("()=>PT.el.querySelector('.ptK [data-x=play]').click()")
            for _ in range(40):
                a.wait(200)
                if a.ev("PT.v.turn===0&&!PT.done||!!PT.done"): break
        n=a.ev("PT.v.mv.length"); ok('五子棋下了三回合',n==n0+6,(n0,n)); a.wait(1500); n=a.ev("PT.v.mv.length"); a.ev("()=>PT.el.querySelector('[data-x=undo]').click()"); a.wait(900); ok('悔棋退兩手',a.ev("PT.v.mv.length")==n-2 and a.ev("PT.v.turn")==0,a.ev("PT.v.mv.length"))
        a.ev("()=>{const g=PT.H.g;g.b.fill(0);g.mv=[];g.col=[1,-1,2,-1];const p=(x,y,c)=>{g.b[y*15+x]=c;g.mv.push(y*15+x)};[[7,5],[7,6],[5,7],[6,7]].forEach(([x,y],i)=>{p(x,y,1);p([1,13,1,13][i],[1,1,13,13][i],2)});g.turn=0;PT.set(TB.gm.view(g,0))}"); a.wait(300); ok('禁手有標示',a.ev("PT.v.fb.includes(7*15+7)"),a.ev("PT.v.fb")); a.ev("()=>GMU.tap(7*15+7)"); a.wait(200); ok('禁手點了不能下',a.ev("PT.v.mv.length")==8 and '禁手' in a.ev("document.body.innerText")); a.shot('gmx')
    a.shot(f'gm{w}'); ok(f'{w} 沒有錯誤',not a.err,a.err[:3]); a.close()
# 各種螢幕
for w,h in ((768,1024),(1024,768),(1280,800),(1920,1080)):
    a=App(w,h,nb=False,scale=1); a.ev("()=>{setGame('go')}"); a.wait(300); a.ev("()=>sheets.slice().forEach(x=>x.close())"); a.wait(300)
    for t in ('Home','Learn','Play','Ana','Pz','Set'): a.ev(f"showTab('{t}')"); a.wait(500); ok(f'{w}x{h} {t} 不超出',ovf(a)<=0,ovf(a)); a.shot(f'{w}_{t}')
    ok(f'{w} 沒有錯誤',not a.err,a.err[:3]); a.close()
a=App(412,892); r=a.ev('''async()=>{const c={id:'pz1',k:'gm',t:Date.now(),o:{gr:'free'},lv:2,ids:['man','gin','yue','jiao'],nm:['我','a','b','c'],F:[],D:[],r:{w:0,d:[0,0,0,0]}};const g=TB.gm.make(()=>.1,{gr:'free'},{f:0});for(let i=0;i<4;i++){c.F.push({v:TB.gm.view(g,0),m:''});TB.gm.act(g,TB.gm.need(g)[0],{i:100+i*3})}window.__c=c;REC.sheet();return sheets.length}'''); a.wait(400); a.ev("()=>{RP.open(__c)}"); a.wait(900); ok('回放時紀錄視窗藏起來',a.ev("getComputedStyle(PT.und[0].el).display")=='none',a.err[:2]); a.shot('rp'); a.ev("()=>PT.close()"); a.wait(400); ok('離開回放後回到紀錄',a.ev("sheets.length==1&&getComputedStyle(sheets[0].el).display!='none'")); a.close()
print('失敗',bad)
