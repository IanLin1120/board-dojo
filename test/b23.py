"""v2.0：將棋、黑白棋、西洋跳棋、五子棋：新局、走子、AI 應手、分析、教學、殘局、每日、AI 對打。python3 test/b23.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✓' if v else '✗',n,'' if v else x,flush=True)
for eng in (False,True):
    a=App(412,892,scale=1,eng=eng); a.ev("()=>{S.voice=false;S.sound=false;S.t3d=false}")
    for g in ('sg','ot','ck','wz') if not eng else ('sg',):
        t=g+('（外部引擎）' if eng else '')
        a.ev("g=>{S.game=g;saveS();PL.start(PL.fresh(g,{me:0}))}",g); a.wait(500); m=a.ev("()=>{const q=PL.cur();return St.legalAll?St.legalAll(q.s)[0]:null}")
        a.ev("g=>{const q=PL.cur();St.play(q.s,{sg:'c3c4',ot:'d3',ck:'c3d4',wz:'H8'}[g]);PL.render();PL.ai&&PL.ai()}",g); a.wait(9000); ok(t+' AI 會應手',a.ev("PL.cur().s.mv.length")>=2,a.ev("PL.cur().s.mv.join()"))
        r=a.ev("async g=>{const s=St.make(g,{});const r=await analyze(s,{ms:1500,multi:3});return [r.list.length,r.list[0].mv,r.list[0].s,r.list[0].d||r.depth,r.eng||r.by||'',Ex.why(s,r.list[0],r).length]}",g); ok(t+' 分析有候選和理由',r[0]>0 and r[5]>0,r); print('   ',r)
        if eng: continue
        n=a.ev("g=>LES[g].length",g)
        for i in range(n):
            a.ev("([g,i])=>{S.game=g;showTab('Learn');LN.open(LES[g][i].id)}",[g,i]); a.wait(250); a.ev("()=>{sheets.slice().forEach(x=>x.close())}")
        a.wait(300); ok(t+' 課程都能打開',not a.err,a.err[:2])
        for lv in (1,2,3,4):
            r=a.ev("""async ([g,lv])=>{const L=PZD[g].filter(p=>p.lv===lv);if(!L.length)return 'none';const p=L[L.length>>1];PZ.open(p);await sleep(200);for(let k=0;k<8&&PZ.cur&&PZ.cur.st==='play';k++){const m=k?p.sol[k*2]:(p.ok||p.sol)[0];if(!m||!St.legal(PZ.cur.s,m))break;await PZ.play(m);await sleep(80)}return PZ.cur.st+' '+(PZ.cur.msg?PZ.cur.msg.t:'')}""",[g,lv]); ok(f'{t} 等級 {lv} 照正解能過關','答對' in r,r); a.ev("PZ.back()")
    if not eng:
        for g in ('sg','ot','ck','wz'):
            a.ev("g=>{S.game=g;PL.start(Object.assign(PL.fresh(g,{me:3}),{lv:2,lv2:2,tm:1}))}",g); t=0
            while t<240 and not a.ev("!!PL.cur().done"): a.wait(1500); t+=1.5
            ok(g+' AI 對打會下完',a.ev("!!PL.cur().done"),a.ev("PL.cur().s.mv.length")); print('   ',a.ev("[PL.cur().s.mv.length,JSON.stringify(PL.cur().done)]"),int(t))
    ok('沒有錯誤',not a.err,a.err[:3]); a.close()
print('失敗',bad)
