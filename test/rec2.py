"""對局紀錄：分類、篩選、收藏、刪除、返回鍵、開啟棋類分析與 AI 檢討"""
from h import App
a=App(356,732); bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x); bad+=not c
a.ev("""async()=>{S.sound=false;S.voice=false;const mk=(g,m)=>{const s=St.make(g);m.forEach(x=>St.play(s,x));return s};DB.recs=[{id:'a',g:'go',t:Date.now(),t0:Date.now(),s:mk('go',['D4','Q16','Q3']),r:{w:0},me:0,lv:2,net:''},{id:'b',g:'xq',t:Date.now()-9e7,t0:0,s:mk('xq',['h2e2','h9g7']),r:{w:1},me:0,lv:3,net:'阿明'}];
 const c={id:'p1',k:'b2',t:Date.now(),n:3,o:{},ids:['man','jie','dj','cai'],nm:['我','甲','乙','丙'],F:[],D:[],r:{w:0,d:[30,-10,-10,-10]}};DB.ptr=[{id:'p1',k:'b2',t:Date.now(),n:3,net:0,lv:2,w:0,d:30,nm:c.nm},{id:'p2',k:'b2',t:Date.now()-1e8,n:9,net:0,lv:2,w:1,d:-20,nm:c.nm}];await IDB.put('kv','ptr:p1',await REC.pack(c));await IDB.put('kv','mo:recs',[{id:'m1',at:Date.now(),map:'tw',t:'🇹🇼 台灣・甲、乙',w:'20 圈跑完',pl:0,as:5000,lap:20,g0:JSON.stringify({rv:1}),dec:[1]}]);showTab('Home')}""")
a.tap('[data-hs=rec]'); a.wait(700); ok('打開只有分類，沒有對局',a.ev("document.querySelectorAll('.rcT').length")==4 and a.ev("document.querySelectorAll('.rcL').length")==0)
ok('環遊地王在分類裡',a.ev("!!document.querySelector('.rcT[data-f=mo]')"))
a.tap('.rcT[data-f=b2]'); a.wait(400); ok('點了才列出',a.ev("document.querySelectorAll('.rcL button').length")==2 and a.ev("$('.shTitle').textContent")=='大老二')
a.tap('[data-q=w]'); a.wait(200); ok('只看贏的',a.ev("document.querySelectorAll('.rcL button').length")==1)
a.tap('.rcL button'); a.wait(500); a.tap('.shFoot [data-a=fav]'); a.wait(300); ok('收藏',a.ev("DB.ptr[0].fav")==True and '已收藏' in a.ev("sheets[sheets.length-1].foot.textContent"))
a.ev("window.__back()"); a.wait(400); ok('返回鍵先關選單',a.ev("sheets.length")==1); a.ev("window.__back()"); a.wait(300); ok('再按回到分類',a.ev("document.querySelectorAll('.rcT').length")==4)
a.tap('.rcT[data-f=mo]'); a.wait(300); a.tap('.rcL button'); a.wait(400); ok('舊規則的環遊地王不能回放，有說明',a.ev("document.querySelector('.optCard[data-a=mo]').disabled") and '更新過' in a.ev("document.querySelector('.optCard[data-a=mo]').textContent"))
a.ev("window.__back()"); a.wait(300); a.ev("window.__back()"); a.wait(300); a.tap('.rcT[data-f=go]'); a.wait(300); a.tap('.rcL button'); a.wait(400); a.tap('.optCard[data-a=an]'); a.wait(1500); ok('棋類打開分析',a.ev("curTab")=='Ana' and a.ev("S.game")=='go' and a.ev("sheets.length")==0)
a.ev("()=>{showTab('Home');REC.sheet('b2')}"); a.wait(500); a.tap('.rcL button'); a.wait(400); a.tap('.shFoot [data-a=del]'); a.wait(400); a.tap('.dlg [data-a="1"]'); a.wait(500); ok('刪除',a.ev("DB.ptr.length")==1 and a.ev("document.querySelectorAll('.rcL button').length")==1)
print([e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close(); print('問題',bad)
