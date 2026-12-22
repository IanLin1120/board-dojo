from h import App
import sys
W,H=(360,780) if sys.argv[1]=='p' else (892,412)
a=App(W,H,scale=1); a.ev("S.voice=false;S.nxSec='0'")
a.ev("S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));PT.open('te',{lv:2});setTimeout(()=>{for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click()}sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close())},900);0"); a.wait(4500)
print(a.ev("[...document.querySelectorAll('*')].filter(e=>e.children.length===0&&/棄牌/.test(e.textContent)).map(e=>{const r=e.getBoundingClientRect();return [e.tagName,e.className,e.parentElement.className,Math.round(r.left),Math.round(r.top),Math.round(r.width)]})"))
a.close()
