from h import App
a=App(360,780,scale=1); a.ev("S.voice=false")
a.ev("PT.open('te',{lv:2})"); a.wait(2500)
a.ev("sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close())"); a.wait(500)
a.shot('pth')
r=a.ev("[...document.querySelectorAll('.ptH .ic')].map(b=>{const r=b.getBoundingClientRect();return [b.dataset.x,Math.round(r.left),Math.round(r.right)]})"); print(r, a.ev("innerWidth"))
a.ev("document.querySelector('.ptH [data-x=ori]').click()"); a.wait(800); print(a.ev("[S.ori,ORI.m,PT.el.classList.contains('land')]"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
