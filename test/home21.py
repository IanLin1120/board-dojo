"""大廳：線上大廳、對局紀錄兩張卡在最上面，跟遊戲方塊同樣大小、字不會被切掉"""
import sys; from h import App
from PIL import Image
bad=0; I=[]
for i,(w,h,dk) in enumerate(((356,732,0),(320,640,0),(412,892,1),(732,356,0),(820,1180,0),(1280,800,0))[:int(sys.argv[1]) if len(sys.argv)>1 else 6]):
    a=App(w,h,scale=1 if w>700 else 2); a.ev("d=>{document.documentElement.dataset.theme=d?'dark':'light';IDB.put('kv','mo:recs',[{id:'q',map:'tw',at:Date.now(),pl:0,lap:9,as:80000},{id:'q2',map:'tw',at:Date.now(),pl:1,lap:9,as:80000}]);REC.mo=0;showTab('Home');Home.render()}",dk); a.wait(1500)
    r=a.ev("""()=>{const H=document.querySelector('.hbG'),B=[...H.children].map(b=>b.getBoundingClientRect()),g=document.querySelector('#homeBody .gm[data-game]').getBoundingClientRect(),hd=document.querySelector('.hmH').getBoundingClientRect();
      const cut=[...H.querySelectorAll('b,small,.gmS')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'||e.scrollHeight>e.clientHeight+2&&getComputedStyle(e).display!=='inline').map(e=>e.textContent);
      return {same:Math.abs(B[0].height-B[1].height)<1&&Math.abs(B[0].width-B[1].width)<1,top:B[0].top>=hd.bottom-1&&B[0].bottom<g.top,w:[B[0].width|0,g.width|0],h:[B[0].height|0,g.height|0],cut,s:[...H.querySelectorAll('.gmS')].map(e=>e.textContent)}}""")
    ok=r['same'] and r['top'] and not r['cut']; bad+=not ok; print('OK ' if ok else 'BAD',w,h,r); a.shot(f'hm{i}'); I.append(Image.open(f'/tmp/s_hm{i}.png').convert('RGB'))
    if i==0:
        a.tap('.hbG [data-hs=rec]'); a.wait(600); print('紀錄打開', a.ev("sheets[sheets.length-1].el?1:document.querySelector('.shHead').textContent")); a.ev("sheets.slice().forEach(s=>s.close())"); a.wait(400)
    print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
if len(I)<6: sys.exit()
c=Image.new('RGB',(2200,1500),'#888'); x=0
for k in (0,1,2): m=I[k]; m=m.resize((int(m.width*900/m.height),900)); c.paste(m,(x,0)); x+=m.width+10
m=I[3]; c.paste(m,(0,910)); m=I[4]; m=m.resize((int(m.width*900/m.height),900)); c.paste(m,(x,0)); m=I[5]; m=m.resize((930,581)); c.paste(m,(750,910)); c.save('/tmp/s_c.jpg',quality=90); print('問題',bad)
