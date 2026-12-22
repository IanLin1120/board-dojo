"""v2.1：五子棋 AI 對打（開局方式、不亂投降、每步震動）、分析紀錄、畫面方向、卡片間距、離線 Gemini 卡片"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,x if not c else ''); c or F.append(n)
a=App(412,892,eng=False,scale=1); X=lambda: a.ev("sheets.slice().reverse().forEach(x=>x.close())")
for op,pat in (('sw1','交換|不交換'),('sw2','選|再擺'),('pro',''),('free','')):
    a.ev("setGame('wz');showTab('Play')"); X(); a.ev(f"window.__vib=0;PL.start(Object.assign(PL.fresh('wz',{{init:{{rule:'free',n:15}},lv:3,me:3}}),{{lv2:4,tm:1,rs:1}},'{op}'==='free'?{{}}:{{op:{{k:'{op}',nm:'{op}'}}}}))")
    a.wait(16000); r=a.ev("(()=>{const q=PL.cur();return{i:q.s.i,mv:q.s.mv,v:__vib,d:q.done,n:q.op&&q.op.n,t:q.op&&q.op.t,done:q.op&&q.op.done}})()"); print(op,r['i'],r['n'],r['t'],r['d'],'震動',r['v'])
    ok(f'{op}：有在下、每手都震動',r['i']>=6 and r['v']>=r['i']); ok(f'{op}：沒有認輸',not r['d'] or '認輸' not in r['d']['r'],r['d'])
    if op!='free': ok(f'{op}：開局完成',r['done']==1)
    if op=='pro': ok('天元：第一手中央、第三手離中央 3 格以上',r['mv'][0]=='H8' and max(abs('ABCDEFGHJKLMNOP'.index(r['mv'][2][0])-7),abs(int(r['mv'][2][1:])-8))>=3,r['mv'])
ok('每種指定開局都能照走',a.ev("""(()=>{const bad=[];for(const g in OPN.L)if(g!=='wz')for(const x of OPN.L[g])for(const n of [19]){const i=g==='go'?{n:19,komi:7.5}:{},r=OPN.go(g,{op:x[0],n},i);if(!r.s||x[2][0]!=='*'&&r.s.mv.filter(m=>m!=='pass').length!==(g==='ot'?x[2].length/2:x[2].split(' ').length))bad.push(g+x[1]+(r.s?r.s.mv:''))}return bad.join()})()""")=='',a.ev("''"))
for g in ['go','xq','chess','sg','ot','ck']:
    a.ev(f"setGame('{g}');showTab('Play')"); X(); a.ev(f"window.__vib=0;PL.start(Object.assign(PL.fresh('{g}',{{init:'{g}'==='go'?{{n:9,komi:7.5}}:{{}},lv:2,me:3}}),{{lv2:2,tm:1,rs:1}}))"); a.wait(6500); r=a.ev("[PL.cur().s.i,__vib]"); ok(f'{g} AI 對打每步震動',r[0]>1 and r[1]>=r[0]-1,r); a.ev("PL.cur().stop=1;PL.tok++")
ok('誤投降：評估再差也不投降五子棋',a.ev("PL.lost({s:{g:'wz',i:30,init:{}}},0,0,1)")==False)
# 分析紀錄
a.ev("setGame('chess');showTab('Ana')"); X(); a.ev("AN.act('demo')"); a.wait(300); a.ev("AN.review()"); a.pg.wait_for_function("AN.cur().rev===true",timeout=60000); a.wait(1500)
n=a.ev("Object.keys(AN.cur().an).length"); ok('檢討完成',n>13,n); a.pg.reload(); a.pg.wait_for_function('window.__ready===true'); a.ev("S.onboard=true"); X()
a.ev("window.__calls=0;const f0=Eng.call;Eng.call=(...x)=>{__calls++;return f0(...x)};setGame('chess');AN.act('demo')"); a.wait(1500); r=a.ev("({n:Object.keys(AN.cur().an).length,rev:AN.cur().rev,c:__calls,j:AN.cur().J.filter(Boolean).length,t:document.querySelector('#anC').innerText})")
ok('重開 App 打開同一份棋譜：直接帶入，沒有重新計算',r['n']==n and r['rev'] and r['c']==0 and r['j']>10,{k:r[k] for k in 'nrevcj' if k in r}); ok('有「重新分析」按鈕','重新分析' in r['t']); a.shot('cache')
a.ev("AN.review()"); a.wait(500); ok('再按檢討不重算',a.ev("__calls")==0)
a.ev("AN.go(3)"); a.wait(300); a.ev("AN.play(St.pos(AN.cur().s).legal().map(m=>rulesOf('chess').uci(m))[0])"); a.wait(1500); a.ev("document.querySelector('[data-g=main]').click()"); a.wait(400); ok('試下變化後回原譜，分析還在',a.ev("Object.keys(AN.cur().an).length")==n)
# 間距
a.ev("RP0=REC.load;REC.load=async()=>({k:'mj',r:{w:0},F:[],nm:[]});RP.menu('x')"); a.wait(600); g=a.ev("(()=>{const [p,q]=[...document.querySelectorAll('.sheet .optCard')].map(e=>e.getBoundingClientRect());return q.top-p.bottom})()"); ok('圖三：兩張卡片有間距',g>=8,g); a.shot('rpmenu'); X()
# 方向
a.ev("ORI.sheet()"); a.wait(400); ok('方向設定列出全部遊戲',a.ev("document.querySelectorAll('[data-ori]').length")>=20); a.shot('ori'); X()
a.ev("NB.orient=m=>{window.__ori=m};ORI.put('b_go','l');setGame('go');showTab('Play')"); a.wait(200); X(); ok('圍棋指定橫式',a.ev("__ori")==1); a.ev("showTab('Home')"); ok('回首頁恢復',a.ev("__ori")==0); a.ev("ORI.put('mj','p');PT.open('mj')"); a.wait(400); ok('麻將指定直式',a.ev("__ori")==2); a.ev("PT.close()"); ok('離開牌桌恢復',a.ev("__ori")==0)
print('錯誤',[e for e in a.err if 'GL Driver' not in e]); print('失敗',F); a.close(); sys.exit(bool(F))
