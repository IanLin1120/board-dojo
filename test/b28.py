"""暗棋暗吃的動畫（先翻開、吃不動就退回）、對話框和聲音是同一句、每位角色的聲音設定都不一樣"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,x if not c else ''); c or F.append(n)
a=App(412,892,scale=1); X=lambda: a.ev("sheets.slice().reverse().forEach(x=>x.close())")
# 馬在 b8、旁邊 a8 蓋著自己的車（吃不動）；c8 蓋著對方的兵（吃得到）
a.ev("setGame('dk');showTab('Play')"); X()
for nm,mv,good in (('翻到自己的棋','b8a8',False),('吃得到','b8c8',True)):
    a.ev("PL.start(PL.fresh('dk',{init:{fen:'?rn?P1/4/4/4/4/4/4/3K w 0 an 0 B - 1'},lv:1,me:2}))"); a.wait(400)
    a.ev(f"PL.user('{mv}')"); r=a.ev("(()=>{const A=PL.tb.V.anim;return[A&&A.dk,A&&A.ok,A&&A.q,A&&A.k,A&&A.ms,PL.cur().s.mv.length]})()"); ok(nm+'：有翻開的動畫',r[0]==1 and bool(r[1])==good,r)
    if len(sys.argv)>1:
        for i in range(14): a.pg.screenshot(path=f'/tmp/dk_{int(good)}_{i:02d}.png',clip={'x':60,'y':205,'width':290,'height':130}); a.wait(40)
    a.wait(1600); ok(nm+'：動畫會結束',a.ev("!PL.tb.V.anim")); t=a.ev("St.text(PL.cur().s,0)"); ok(nm+'：棋譜寫出翻到什麼',('自己的棋' in t) if not good else ('吃掉' in t),t); b=a.ev("Array.from(St.pos(PL.cur().s).b.slice(0,4))"); ok(nm+'：盤面正確',(b[1]!=0 and b[0] not in (0,99)) if not good else (b[1]==0 and b[2] not in (0,99)),b)
ok('推薦不會洩漏暗棋',a.ev("(()=>{const G=Dark();G.setFen('?rn?P1/4/4/4/4/4/4/3K w 0 an 0 B - 1');return G.legal().filter(m=>m.x===2).every(m=>/暗棋/.test(G.san(m))&&!/「/.test(G.san(m)))})()"))
# 對話框＝真的講出來的那一句
r=a.ev("""(async()=>{S.voice=true;const L=[],B=[];const n0=Vo.fb,b0=Cast.bubble;Vo.fb=(o,tk)=>{L.push(o.txt);const tm=setTimeout(()=>{if(Vo.cur===tk)Vo.next()},300);tk.stop=()=>clearTimeout(tm)};Vo.bad=true;Cast.bubble=(i,s)=>{B.push(s)};PT.el=PT.el||document.createElement('div');const E=['lie','regret','gun','laugh','mad','idle','call','rob'];for(let i=0;i<60;i++){Cast.talk(i%4,E[i%8],null,i%3===1?0:undefined);await sleep(i%5*70)}await sleep(1500);Vo.fb=n0;Cast.bubble=b0;PT.el=null;return[L.length,B.length,L.every((x,i)=>x===B[i])]})()"""); ok('對話框的字和聲音是同一句',r[0]>15 and r[0]==r[1] and r[2],r)
r=a.ev("[CAST.filter(c=>!Vo.TW[c.id]).map(c=>c.id),new Set(Object.values(Vo.TW).map(x=>x.join())).size]"); ok('每位角色都有自己的設定',not r[0] and r[1]==20,r)
if a.ev("!!Vo.TW"): ok('預設用角色錄音',a.ev("S.vsrc")=='rec')
E2=[e for e in a.err if 'GL Driver' not in e]; print('錯誤',E2[:4]); print('失敗',F); a.close(); sys.exit(bool(F or E2))
