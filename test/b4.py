import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from h import *
R=[]
def ok(n,v): R.append(bool(v)); print(('✓ ' if v else '✗ ')+n)
a=App(eng=True,files=False); X="()=>{sheets.slice().forEach(x=>x.close())}"
def w(j,t=15000):
    try: a.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
ok('沒下載時自動用免下載引擎',a.ev("[NE.pick('go'),NE.pick('xq'),NE.pick('chess')].join()")==',fairy,fairy')
a.ev("()=>engSheet('go')"); a.wait(400); a.pg.locator('[data-l=kata10]').click(); ok('顯示下載進度',w("!!document.querySelector('[data-x=kata10]')")); ok('下載完成可用',w("NE.have('kata10')")); ok('自動改用 KataGo',a.ev("NE.pick('go')")=='kata10')
a.pg.locator('[data-l=kata6]').click(); a.wait(200); a.pg.locator('[data-x=kata6]').click(); a.wait(400); ok('可以取消下載',not a.ev("Object.keys(NE.dl).length"))
a.pg.locator('[data-s=self]').click(); ok('可以改選內建',a.ev("NE.pick('go')===null")); a.pg.locator('[data-s=kata10]').click(); ok('可以指定引擎',a.ev("S.eng.go")=='kata10'); a.ev(X)
a.ev("()=>{setGame('go');AN.demo()}"); ok('分析用到選的引擎',w("AN.cur()&&AN.cur().an[0]&&AN.cur().an[0].eng==='kata10'",20000)); ok('畫面顯示引擎名稱',w("/KataGo/.test(document.querySelector('.egB').textContent)"))
for k in list(a.pr): a.ek(k)
a.ev("NE.exit('kata10',1)"); r=a.ev("async()=>{const x=await analyze(St.make('go',{n:9}),{ms:400});return x.list.length>0}"); ok('引擎意外結束後會重新啟動',r)
a.ev("()=>engSheet('go')"); a.wait(400); a.pg.locator('[data-d=kata10]').click(); a.wait(300); a.tap('.dlg [data-a="1"]'); a.wait(400); ok('刪除後退回內建',a.ev("NE.pick('go')===null")); a.ev(X)
a.ev("()=>lookSheet()"); a.wait(400); a.pg.locator('[data-i="2"]').click(); a.tap('.sheet [data-a=ok]'); a.wait(400); ok('名稱與圖示套用',a.ev("window.__look.join()+S.look.join()")=='0,20,2'); a.ev("showTab('Home')"); ok('首頁名稱同步',a.pg.locator('.hmH h1').inner_text()=='棋樂無窮')
ok('每種棋都有每日五題',w("['go','xq','chess','mj'].every(g=>DLY.get(g).length===5)",420000))
ids=a.ev("DLY.all('xq').map(p=>[p.id,p.sol&&p.sol[0],p.lv])"); print('   象棋每日',ids)
a.ev("()=>DLY.open('go')"); a.wait(400); a.tap('.sheet [data-id]'); a.wait(500); a.ev("async()=>{while(PZ.cur.st==='play'&&PZ.cur.s.i<9)await PZ.play(PZ.cur.p.sol[PZ.cur.s.i]||PZ.cur.p.reg.find(m=>St.legal(PZ.cur.s,m)))}"); ok('每日題答對會記錄',a.ev("DLY.done('go')")==1); a.ev("()=>PZ.next()"); a.wait(300); ok('下一題接到當日第二題',a.ev("PZ.cur.p.id").endswith('go2'))
# 每種棋每個等級抽題，用正解走一遍
for g in ('go','xq','chess'):
    r=a.ev('''async g=>{setGame(g);const bad=[];for(const lv of [1,2,3,4]){const L=PZD[g].filter(p=>p.lv===lv&&/^.?n|^k/.test(p.id));for(let j=0;j<5;j++){const p=L[(j*37+11)%L.length];PZ.open(p);let n=0;while(PZ.cur.st==='play'&&n++<12){const i=PZ.cur.s.i,same=p.sol.slice(0,i).join()===PZ.cur.s.mv.join();let m=same&&p.sol[i];if(!m&&p.type==='life'){const B=St.pos(PZ.cur.s),q=await Eng.call('go','solve',{n:B.n,buf:B.buf.slice(),target:B.parse(p.tgt),region:p.reg.map(B.parse),first:p.first});m=B.name(q.move)}if(!m)m=(await analyze(PZ.cur.s,{ms:500,multi:1})).list[0].mv;if(!St.legal(PZ.cur.s,m)){bad.push(p.id+' 不合法 '+m);break}await PZ.play(m)}if(PZ.cur.st!=='done'||!DB.pz[p.id]||!DB.pz[p.id].ok)bad.push(p.id+' lv'+lv+' '+p.type+' '+PZ.cur.st+' '+((PZ.cur.msg||{}).t||''))}}return bad}''',g); ok(g+' 抽 20 題照正解走都判對 '+str(r),not r)
a.ev("()=>{PZ.cur=null;showTab('Pz')}"); a.wait(300); n0=a.pg.locator('.pzC').count(); a.tap('[data-more]'); a.wait(300); ok('顯示更多',a.pg.locator('.pzC').count()>n0)
a.ev("()=>guide(4)"); a.wait(500); p=a.ev("(PZD.go.find(x=>x.lv===1&&x.type==='life'&&x.reg.length<7)||{}).sol[0]"); ok('說明書親手解題存在',a.pg.locator('.gdL canvas').count()==1); a.ev(X)
print(a.err); a.close()
b=App(); b.ev("()=>{delete NB.engInfo}"); ok('舊版 APK 上不會出錯',b.ev("NE.pick('go')===null&&!NE.ok")); b.ev("()=>engSheet('xq')"); b.wait(300); ok('提示要更新 APK','v1.1.0' in b.pg.locator('.sheet').last.inner_text()); print(b.err); b.close(); print(sum(R),'/',len(R))
