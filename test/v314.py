"""v3.14 介面：單雙按鈕、三連警示、玩家狀態、開新局隨機、目錄、選擇視窗不會誤關。v314.py [寬x高] [字級]"""
import sys; from h import App; from hud import MK,AU; from PIL import Image
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '356x732').split('x')); FS=sys.argv[2] if len(sys.argv)>2 else ''; F=[]
a=App(W,H,scale=2); a.ev("S.voice=false;S.sound=false;IDB.del('kv','mo:save');0")
if FS: a.ev("f=>{document.documentElement.style.fontSize=f}",FS)
OV="""s=>[...document.querySelectorAll(s)].filter(x=>x.getBoundingClientRect().width&&(x.scrollWidth>x.clientWidth+1||x.scrollHeight>x.clientHeight+2)).map(x=>x.className+':'+x.textContent.trim().slice(0,14)+' '+x.scrollWidth+'>'+x.clientWidth)"""
def sh(n): f=f'/tmp/s_v_{n}.png'; a.pg.screenshot(path=f); F.append(f)
a.ev("BK.open()"); a.wait(700); a.ev("()=>{BK.i=1;BK.rest()}"); a.wait(400); print('目錄',a.ev("()=>{const L=[...document.querySelectorAll('.bkToc button')].filter(b=>b.getBoundingClientRect().width);return [new Set(L.map(b=>{const r=b.getBoundingClientRect();return Math.round(r.width)+'x'+Math.round(r.height)})).size,L.filter(b=>{const t=b.querySelector('b');return t.scrollWidth>t.clientWidth+1}).map(b=>b.textContent)]}")); sh('toc'); a.ev("()=>{while(sheets.length)sheets[sheets.length-1].close()}"); a.wait(500)
a.ev("MO.setup()"); a.wait(900); c1=a.ev("MO.crew().join()"); a.ev("()=>MO.qkGo(sheets[sheets.length-1].body,'who')"); a.wait(900); sh('set'); a.ev("()=>document.querySelector('[data-rl=ai]').click()"); c2=a.ev("MO.crew().join()"); a.ev("()=>document.querySelector('[data-ch=wu]').click()"); v1=a.ev("MO.setO.veh"); a.ev("()=>document.querySelector('[data-ch=yue]').click()"); v2=a.ev("MO.setO.veh"); a.ev("()=>document.querySelector('[data-rl=all]').click()"); print('陣容',c1,'→',c2,'→',a.ev("MO.crew().join()+' '+MO.setO.veh"),'悟空座駕',v1,'換人後',v2); a.ev("()=>{while(sheets.length)sheets[sheets.length-1].close()}"); a.wait(500); a.ev("()=>MO.setup()"); a.wait(600); print('再開一次',a.ev("MO.crew().join()")); a.ev("()=>{while(sheets.length)sheets[sheets.length-1].close()}")
a.ev(MK,['tw',.18,'']); a.wait(5500)
for k in (0,1,2):
    a.ev("k=>{const g=MO.g;g.turn=0;g.P[0].dk=k;MO.focus(0);MO.rq={p:g.P[0],aim:k===1?-2:0,st:'idle',res(){}};MO.draw()}",k); a.wait(1600 if not k else 500); sh('dk%d'%k); r=a.ev(AU); print('擲骰',k,{x:v[:6] for x,v in r.items() if v},a.ev(OV,'.moPar button,.moDk,.moHint,.moB'))
a.ev("()=>{const p=MO.g.P[3];p.fx.poor=3;p.fx.freeze=1;MO.info(p)}"); a.wait(700); sh('st'); print('狀態',a.ev(OV,'.iS li,.iS b,.iS small')); a.ev("()=>{sheets[sheets.length-1].close();MO.info(MO.g.P[0])}"); a.wait(600); sh('st0'); a.ev("()=>sheets[sheets.length-1].close()"); a.wait(400)
a.ev("()=>{window.__r='還沒';MO.g.dec=null;MO.choose('🏗️ 要升級嗎？','測試',[['y','升級','pri'],['n','先不要']]).then(x=>window.__r=x)}"); a.wait(500); a.ev("()=>{const w=sheets[sheets.length-1].el;w.querySelector('.shBg').click();window.__back()}"); a.wait(300); print('點旁邊、按返回後',a.ev("__r"),'視窗還在',a.ev("!!document.querySelector('.shWrap.on')")); sh('up'); a.ev("()=>document.querySelector('[data-c=y]').click()"); a.wait(200); print('按升級',a.ev("__r"))
print([e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close()
w=250 if W<H else 560; h=int(w*H/W); cl=8 if W<H else 3; c=Image.new('RGB',(w*min(cl,len(F)),h*((len(F)+cl-1)//cl)))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((w,h)),(i%cl*w,i//cl*h))
c.save('/tmp/s_c.jpg',quality=90)
