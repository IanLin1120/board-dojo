from h import App
a=App(412,892,scale=1)
a.ev("setTimeout(()=>NET.lobby('go'),0)"); a.wait(1500)
a.ev("const b=document.querySelector('.sheet [data-g=\"mo\"]');b&&b.scrollIntoView();b&&b.click()"); a.wait(700)
a.shot('net1')
a.ev("setTimeout(()=>document.querySelector('.sheet [data-a=\"host\"]').click(),0)"); a.wait(6000)
print(a.ev("[!!MN.sh, MN.R&&MN.R.code, MN.code||null]"))
a.shot('net2')
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
