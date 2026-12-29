"""對局紀錄一次清空：全部／單一遊戲、留下收藏、勝率重新計算、個人檔案的勝率也歸零。clr24.py [l]"""
import sys; from h import App
L='l' in sys.argv; a=App(732 if L else 356,356 if L else 732,scale=2); bad=0
def ok(n,c,x=''):
    global bad; print(('✅ ' if c else '❌ ')+n,x if not c else ''); bad+=not c
a.ev("""async()=>{const t=Date.now();DB.ptr=[...Array(9)].map((_,i)=>({id:'p'+i,k:i%2?'te':'mj',t:t-i*4e6,n:40,w:i%3?1:0,d:i%3?-300:500,nm:['你','甲','乙','丙'],fav:i===4}));put('ptr',DB.ptr);DB.recs=[];REC.MO=[...Array(4)].map((_,i)=>({id:'m'+i,map:'tw',at:t-i*5e6,pl:i%2,lap:15,as:300000,g0:'{}'}));await IDB.put('kv','mo:recs',REC.MO);REC.sheet()}"""); a.wait(900)
num=lambda: a.ev("()=>({all:REC.all().length,r:(document.querySelector('.rcR b')||{}).textContent||'',st:PF.stat(),txt:sheets.length?sheets[sheets.length-1].el.innerText.slice(0,60):''})")
r=num(); ok('一開始 13 局，有勝率',r['all']==13 and r['r'] not in('','0%'),r)
b=a.ev("()=>{const e=document.querySelector('[data-clr]'),q=e.getBoundingClientRect();return [e.textContent,q.width,e.scrollWidth<=e.clientWidth+1]}"); ok('首頁有「清空全部紀錄」',b[0]=='清空全部紀錄' and b[2],b); a.ev("document.querySelector('[data-clr]').scrollIntoView({block:'end'})"); a.wait(200); a.pg.screenshot(path='/tmp/clr1.png')
# 單一遊戲
a.ev("document.querySelector('[data-f=mo]').click()"); a.wait(400); b=a.ev("document.querySelector('[data-clr]').textContent"); ok('單一遊戲的按鈕',b=='清空環遊地王的紀錄',b); a.ev("document.querySelector('[data-clr]').click()"); a.wait(400); a.pg.screenshot(path='/tmp/clr2.png'); a.ev("document.querySelector('.dlg [data-a=\"1\"]').click()"); a.wait(500); r=num(); ok('只清掉環遊地王，回到全部遊戲',r['all']==9 and a.ev("REC.MO.length")==0,r)
# 留下收藏
a.ev("document.querySelector('[data-clr]').click()"); a.wait(500); a.pg.screenshot(path='/tmp/clr3.png'); a.ev("document.querySelector('.optCard[data-a=k]').click()"); a.wait(400); a.ev("document.querySelector('.dlg [data-a=\"0\"]').click()"); a.wait(400); ok('按取消不會刪',num()['all']==9)
a.ev("document.querySelector('.optCard[data-a=k]').click()"); a.wait(400); a.ev("document.querySelector('.dlg [data-a=\"1\"]').click()"); a.wait(600); r=num(); ok('收藏的留下來',r['all']==1 and r['st']['g']==1,r)
a.ev("document.querySelector('[data-clr]').click()"); a.wait(400); a.ev("document.querySelector('.dlg [data-a=\"1\"]').click()"); a.wait(600); r=num(); ok('全部清空，勝率歸零',r['all']==0 and r['st']=={'g':0,'w':0},r)
ok('重開 App 還是空的',a.ev("async()=>(await IDB.get('kv','mo:recs')).length+(await IDB.get('kv','ptr:p1')?1:0)")==0)
a.ev("()=>{DB.ptr=[{id:'z',k:'te',t:Date.now(),n:9,w:0,d:9,nm:['你','甲']}];sheets.slice().forEach(s=>s.close());REC.sheet()}"); a.wait(600); r=num(); ok('之後贏一局就是 100%',r['r']=='100%',r)
print('問題',bad,[e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close()
