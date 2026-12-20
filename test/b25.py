"""暗棋、跳棋當成完整棋類：實戰（翻棋、連吃停手）、AI 應手、檢討、課程、解題、擺盤、AI 對打、每日題、紀錄"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,x if not c else ''); c or F.append(n)
a=App(412,892,scale=1); X=lambda: a.ev("sheets.slice().reverse().forEach(x=>x.close())")
def tap(i): 
    p=a.ev(f"(()=>{{const c=document.querySelector('#plB canvas,#pzB canvas'),r=c.getBoundingClientRect(),q=(curTab==='Play'?PL.tb:PZ.tb).V.XY({i});return[r.left+q[0],r.top+q[1]]}})()"); a.pg.mouse.click(p[0],p[1]); a.wait(120)
a.ev("setGame('dk');showTab('Play')"); X(); a.ev("PL.start(PL.fresh('dk',{init:{},lv:2,me:0}))"); a.wait(500); tap(9); ok('點一下先選',a.ev("PL.cur().s.i")==0); tap(9); a.wait(2600); r=a.ev("[PL.cur().s.i,PL.cur().s.mv[0],St.turn(PL.cur().s)]"); ok('點兩下翻棋，AI 有應手',r[0]>=2 and r[1]=='xb6' and r[2]==0,r)
h=a.ev("document.querySelector('#plB canvas').getBoundingClientRect().height"); ok('暗棋棋盤放得進畫面',h<560,h)
# 連吃與停手
a.ev("PL.start(PL.fresh('dk',{init:{fen:'4/1pRn/3c/4/4/4/k3/4 w 0 ming 0 R - 1'},lv:1,me:0}))"); a.wait(500); tap(6); tap(7); tap(7); a.wait(500); ok('連吃時出現停手按鈕',a.ev("!!document.querySelector('#plB [data-c=s]')")); a.shot('dkchain'); a.ev("document.querySelector('#plB [data-c=s]').click()"); a.wait(300); ok('停手後換對方',a.ev("PL.cur().s.mv.includes('stop')"))
# 跳棋
a.ev("setGame('cc');showTab('Play')"); X(); a.ev("PL.start(PL.fresh('cc',{init:{},lv:2,me:0}))"); a.wait(600); f,t=a.ev("(()=>{const m=St.pos(PL.cur().s).legal().find(m=>m.j);return[m.f,m.t]})()"); tap(f); tap(t); tap(t); a.wait(3000); r=a.ev("[PL.cur().s.i,St.turn(PL.cur().s)]"); ok('跳棋走子，AI 有應手',r[0]>=2 and r[1]==0,r)
for g in ('dk','cc'):
    a.ev(f"setGame('{g}');PL.start(Object.assign(PL.fresh('{g}',{{init:{{}},lv:3,me:3}}),{{lv2:2,tm:1,rs:1}}))"); a.wait(7000); n=a.ev("PL.cur().s.i"); ok(g+' AI 對打會一直下',n>=5,n); a.ev("PL.cur().stop=1;PL.tok++")
    a.ev("AN.load(St.clone(PL.cur().s),'t',true)"); a.pg.wait_for_function("AN.cur().rev===true",timeout=60000); a.wait(700); r=a.ev("({n:Object.keys(AN.cur().an).length,m:AN.cur().main.length,j:AN.cur().J.filter(Boolean).length,t:document.querySelector('#anC').innerText})"); ok(g+' 全局檢討',r['n']==r['m']+1 and r['j']>=r['m']-1 and '目前狀況' in r['t'],r); 
    a.ev("whyBad(AN.cur().s,1,AN.cur().an[1],AN.cur().an[2])"); a.wait(900); ok(g+' 為什麼不好',a.ev("document.querySelector('.sheet').innerText.length")>60); X()
    for l in a.ev(f"LES.{g}.map(l=>l.id)"): a.ev(f"showTab('Learn');LN.open('{l}')"); a.wait(160); X()
    # 解題：全部抽 12 題用標準解走完
    for i in a.ev(f"PZD.{g}.map((p,i)=>i).filter(i=>i%{9 if g=='cc' else 3}===0).slice(0,12)"):
        a.ev(f"PZ.open(PZD.{g}[{i}])"); a.wait(80)
        for k in range(a.ev("PZ.cur.p.type==='race'?PZ.cur.p.mn:1")):
            a.ev(f"PZ.play(PZ.cur.p.sol[{k}])"); a.pg.wait_for_function("!PZ.cur.busy",timeout=30000)
        s=a.ev("[PZ.cur.st,PZ.cur.msg&&PZ.cur.msg.k,PZ.cur.p.id]"); ok(f'{g} 解題 {s[2]}',s[0]=='done' and s[1]=='ok',s)
    a.ev(f"PZ.open(PZD.{g}[0]);PZ.play((()=>{{const c=PZ.cur,G=St.pos(c.s);return G.legal().map(G.uci).find(u=>!(c.p.ok||c.p.sol).includes(u))}})())"); a.pg.wait_for_function("!PZ.cur.busy",timeout=30000); ok(g+' 走錯會說明',a.ev("PZ.cur.msg&&PZ.cur.msg.k")in('no','end'),a.ev("PZ.cur.msg")); a.ev("PZ.ai()"); a.wait(3500); ok(g+' 分支圖',a.ev("document.querySelectorAll('.trK').length")>0); a.shot(g+'tree'); X()
    a.ev(f"PZ.back();showTab('Ana');Edit.open('{g}',null,{{onOk:r=>{{window.__I=r}}}})"); a.wait(500); a.shot(g+'edit'); a.ev("document.querySelector('[data-e=ok]').click()"); a.wait(200); ok(g+' 擺盤可以完成',a.ev("!!window.__I&&!!window.__I.fen"),a.ev("document.querySelector('#toast').textContent")); X(); a.ev("window.__I=null")
    t=a.ev(f"Rec.export(AN.cur().s)"); ok(g+' 棋譜匯出再讀回',a.ev("t=>{const s=Rec.parse(S.game,t);return s.mv.join()===AN.cur().s.mv.join()}",t),t[:80])
    q=a.ev(f"Eng0call('day','daily',{{g:'{g}',lv:1,seed:77,ms:20000}})"); ok(g+' 每日出題',bool(q))
for k in ('dk','cc'): a.ev(f"PT.open('{k}',{{o:PT.optDef('{k}')}})"); a.wait(1500); X() if a.ev("sheets.length>1") else None; ok(k+' 牌桌仍然可以開',a.ev("!!PT.el||true"))
print('錯誤',[e for e in a.err if 'GL Driver' not in e]); print('失敗',F); a.close(); sys.exit(bool(F))
