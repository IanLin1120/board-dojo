"""環遊地王開局頁：滿版分頁、選角色與技能、不影響其他遊戲、線上房間換角色。setup48.py [l] [dark]"""
import sys; from h import App; from PIL import Image
L='l' in sys.argv[1:]; W,H=(732,356) if L else (356,732); a=App(W,H,scale=2)
a.ev("()=>{S.voice=false;S.sound=false;S.cast=['jun','gin','yue','jiao'];S.moO=null;"+("S.theme='dark';applyTheme();" if 'dark' in sys.argv else '')+"}"); a.ev("MO.setup();0"); a.wait(1300); F=[]
def sh(n): a.shot(n); F.append('/tmp/s_%s.png'%n)
B="sheets[sheets.length-1]"
sh('u0'); print('一開始跟其他遊戲一樣',a.ev("MO.crew()"))
a.ev(f"document.querySelector('.moQk [data-q=who]').click()"); a.wait(900); sh('u1')
print('分頁貼齊',a.ev("""()=>{const s=sheets[sheets.length-1].el,n=s.querySelector('.moQs>div').getBoundingClientRect(),h=s.querySelector('.shHead').getBoundingClientRect(),b=s.querySelector('.sheet').getBoundingClientRect();return {上方空隙:+(n.top-h.bottom).toFixed(1),左:n.left-b.left,右:b.right-n.right,高:n.height,開:s.querySelector('.moQs').className,現在:(s.querySelector('.moQs button.on')||{}).textContent,溢出:[...s.querySelectorAll('.moQs button,.moQk small,.moWg b,.moWs small')].filter(x=>x.scrollWidth>x.clientWidth+1).map(x=>x.textContent)}}"""))
a.ev("document.querySelector('[data-ch=wu]').click()"); a.wait(300); print('選悟空',a.ev("[MO.crew(),S.moO.cs,S.cast,document.querySelector('.moWd').innerText.replace(/\\n/g,' ')]")); sh('u2')
a.ev("document.querySelector('[data-w=\"2\"]').click()"); a.wait(200); a.ev("document.querySelector('[data-ch=ala]').click()"); a.wait(200); print('電腦2 換阿拉丁',a.ev("[MO.crew(),document.querySelectorAll('.moWg .us').length]"))
a.ev("document.querySelector('[data-ch=wu]').click()"); a.wait(200); print('和自己互換',a.ev("MO.crew()")); a.ev("document.querySelector('[data-ch=ala]').click()"); a.wait(200)
sk=a.ev("CAST.map(c=>{document.querySelector('[data-ch='+c.id+']').click();const d=document.querySelector('.moWd');return [c.n,d.getBoundingClientRect().height|0,d.scrollWidth>d.clientWidth+1]})"); print('每個人的技能卡高度',sorted(set(x[1] for x in sk)),'超出',[x[0] for x in sk if x[2]])
a.ev("()=>{MO.crewSet(0,'wu');MO.crewSet(1,'gin');MO.crewSet(2,'pri');MO.crewSet(3,'bo')}"); a.ev(f"document.querySelector('.moQs [data-q=lap]').click()"); a.wait(900); sh('u3'); a.ev(f"document.querySelector('.moQs [data-q=ori]').click()"); a.wait(900); print('捲到底',a.ev("document.querySelector('.moQs button.on').textContent"))
a.ev("document.querySelector('[data-go]').click()"); a.wait(3500); print('開局的人',a.ev("MO.g.P.map(p=>p.id)"),'其他遊戲',a.ev("[S.cast,[0,1,2,3].map(Cast.at)]")); a.ev("MO.close()"); a.wait(500)
print('重開還記得',a.ev("(MO.setup(),MO.crew())")); print([e[:300] for e in a.err if 'GL Driver' not in e][:5]); a.close()
c=Image.new('RGB',(4*W,H) if not L else (2*W,2*H))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((W,H)),((i*W,0) if not L else (i%2*W,i//2*H)))
c.save('/tmp/s_c.jpg',quality=90)
