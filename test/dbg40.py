from h import App
a=App(412,892,scale=1); a.ev("S.voice=false")
a.ev("PT.open('te',{lv:2})"); a.wait(2500)
a.ev("const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click()"); a.wait(1500); a.ev("const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click()"); a.wait(2500); a.ev("sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close())"); a.wait(500)
a.ev("document.querySelector('.ptH [data-x=more]').click()"); a.wait(500); a.shot('pm1')
a.ev("document.querySelector('.ptMore [data-x=snd]').click()"); a.wait(400); print(a.ev("[S.voice, document.querySelector('.ptMore').hidden, document.querySelector('.ptMore [data-x=snd]').textContent]"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
