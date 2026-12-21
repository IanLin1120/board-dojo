from h import App
a=App(412,892,scale=1); a.ev("S.voice=false")
a.ev("PT.open('te',{lv:2})"); a.wait(2500)
print(a.ev("[...document.querySelectorAll('.sheet button')].map(b=>b.textContent.trim()).slice(-6)"))
a.close()
