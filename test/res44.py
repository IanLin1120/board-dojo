"""AI 認輸：視窗、收下勝利、請它下完、AI 對打；以及判斷條件的邊界"""
from h import App
a=App(390,844); bad=0
def ok(n,c,x=''):
    global bad; bad+=not c; print('✅' if c else '❌',n,x if not c else '')
D=".dlg .btn"
def start(g): a.ev("g=>{sheets.slice().forEach(x=>x.close());setGame(g);showTab('Play');S.live=false;window.__a0=window.__a0||RSG.ask;RSG.ask=async()=>'落後約 23 目，追不回來了';PL.start(PL.fresh(g,{init:g==='go'?{n:9,komi:7.5}:{},lv:1,me:0}));1}",g); a.wait(700)
for g,m in (('go','E5'),('chess','e2e4')):
    start(g); a.ev("m=>{PL.user(m);1}",m); a.pg.wait_for_selector(D,timeout=15000); a.wait(400)
    t=a.ev("document.querySelector('.dlg').innerText"); z=a.ev("[...document.querySelectorAll('.dlg .btn')].map(b=>{const r=b.getBoundingClientRect();return[Math.round(r.width),Math.round(r.height),b.scrollWidth>b.clientWidth+1].join()})")
    ok(f'{g} 會跳出認輸視窗','AI 認輸了' in t and '收下勝利' in t and '請它下完' in t,t); ok('  兩顆按鈕一樣大',len(set(z))==1 and 'true' not in z[0],z); a.pg.screenshot(path=f'/tmp/res_{g}.png')
    a.ev("document.querySelector('.dlg [data-a=\"0\"]').click();1"); a.wait(2500); r=a.ev("()=>{const q=PL.cur();return[q.s.i,!!q.done,q.nr,q.busy]}"); ok('  請它下完：AI 繼續下，不再問',r==[2,False,1,False],r)
    start(g); a.ev("m=>{PL.user(m);1}",m); a.pg.wait_for_selector(D,timeout=15000); a.wait(300); a.ev("document.querySelector('.dlg [data-a=\"1\"]').click();1"); a.wait(900); r=a.ev("()=>{const q=PL.cur();return[q.done&&q.done.w,q.done&&q.done.r,DB.recs[0].r.w]}"); ok('  收下勝利：算你贏，留下紀錄',r[0]==0 and '認輸' in r[1] and r[2]==0,r)
r=a.ev("""()=>{const s={g:'chess',i:40},G={init:{n:19},i:200},E={init:{n:19},i:60};return[RSG.cl(s,{s:-300,eng:1}),RSG.cl(s,{s:-600,eng:1}),RSG.cl(s,{s:-1000,eng:1}),RSG.cl({g:'chess',i:8},{s:-1000,eng:1}),RSG.cl(s,{s:-29998,eng:1}),RSG.cl(s,{s:-29990,eng:1}),
RSG.go(G,{w:.3,L:-1,eng:1},{M:9,D:1}),RSG.go(G,{w:.004,L:-5,eng:1},{M:4,D:5}),RSG.go(G,{w:.01,L:-15,eng:1},{M:60,D:15}),RSG.go(E,{w:.001,L:-60,eng:1},null)]}""")
ok('判斷條件',r==[0,1,1.5,0,0,1.5,0,1.5,1,0],r)
r=a.ev("""()=>{const mk=(g,fen)=>({g,init:{fen},mv:[],i:0});return[RSG.can(mk('chess','4k3/8/8/8/8/8/8/N3K3 w - - 0 1'),1),RSG.can(mk('chess','4k3/8/8/8/8/8/8/Q3K3 w - - 0 1'),1),RSG.can(mk('xq','2bak4/4a4/4b4/9/9/9/9/9/9/R3K4 w - - 0 1'),1),RSG.can(mk('xq','4k4/9/9/9/9/9/9/9/9/R3K4 w - - 0 1'),1)]}"""); ok('對方贏不了的殘局（單馬、單車對士象全）不認輸',r==[False,True,False,True],r)
e=[x for x in a.err if 'GL' not in x]; ok('沒有錯誤',not e,e[:3]); print('總共',bad,'個問題'); a.close()
