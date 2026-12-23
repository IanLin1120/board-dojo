"""對話、聊天、輪到你、天神字幕"""
import sys; from h import App; from PIL import Image
land=len(sys.argv)>1; W,H=(732,356) if land else (356,732)
a=App(W,H,scale=1.6); a.ev("S.sound=false;S.voice=false;IDB.del('kv','mo:save');0"+(";S.ori={mo:'l'};ORI.set(1);0" if land else "")); a.ev("MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1});0"); a.wait(5500)
a.ev("()=>{MO.g.ms||MO.msNew();MO.draw()}"); a.wait(400); a.ev("MT.mine()"); a.wait(500); a.shot('tk1'); a.wait(1500)
print('按鈕',a.ev("(()=>{const b=document.querySelector('.mtC').getBoundingClientRect(),m=document.querySelector('.moMs').getBoundingClientRect();return [b.left,b.top,b.width,b.height,m.left,m.top,m.width,m.height].map(Math.round)})()"))
a.tap('.mtC'); a.wait(600); a.shot('tk2'); print('溢出',a.ev("[...document.querySelectorAll('.mtQ button')].filter(b=>b.scrollWidth>b.clientWidth).map(b=>b.textContent)"))
a.ev("()=>{document.querySelector('#mnT').value='幹你娘';document.querySelector('[data-snd]').click()}"); a.wait(300); print('髒話擋下',a.ev("[sheets.length,MT.log.length]")); a.ev("document.querySelector('.mtQ button').click()"); a.wait(500); a.shot('tk3'); print('送出',a.ev("[sheets.filter(s=>s!==MO.me).length,MT.log.map(x=>x.x),[...document.querySelectorAll('.moSay')].map(x=>x.textContent)]")); a.wait(2200); print('回話',a.ev("[...document.querySelectorAll('.moSay')].map(x=>x.textContent)"))
a.ev("MT.god('jesus')"); a.wait(1300); a.shot('tk4'); a.wait(4500); a.ev("MT.god('yama')"); a.wait(1300); a.shot('tk5')
r=a.ev("""()=>{const O={};for(const c of CAST){let n=0,rep=0,last='';for(const k of ['ask','ans','rich','pay']){const s=[];for(let i=0;i<12;i++){const x=MT.pick(c.id,k);if(!x)return c.id+' 沒有 '+k;if(x[1]===last)rep++;last=x[1];s.push(x[1])}}O[c.id]=rep}return O}"""); print('連續重複',r)
print([e[:260] for e in a.err if 'GL Driver' not in e][:5]); a.close()
w,h=(300,617) if not land else (560,272); c=Image.new('RGB',(w*(5 if not land else 2),h*(1 if not land else 3)))
for i in range(5): c.paste(Image.open(f'/tmp/s_tk{i+1}.png').convert('RGB').resize((w,h)),((i%(5 if not land else 2))*w,(i//(5 if not land else 2))*h))
c.save('/tmp/s_c.jpg',quality=88)
