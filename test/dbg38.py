import sys
from h import App
W,H=(412,892) if sys.argv[1]=='p' else (892,412)
a=App(W,H,scale=1)
a.ev("setGame('xq');showTab&&showTab('Play')" if False else "setGame('xq')"); a.wait(300)
a.ev("document.querySelector('#tabbar [data-t=\"Play\"],#tabbar button:nth-child(3)').click()"); a.wait(1500)
a.ev("sheets.slice().forEach(x=>x.close())"); a.wait(400)
a.shot('play_'+sys.argv[1])
print(a.ev("[!!document.querySelector('#pgPlay .oriB svg'), getComputedStyle(document.querySelector('#pgPlay .oriB')).display]"))
a.ev("document.querySelector('#pgPlay .oriB').click()"); a.wait(500); print(a.ev("[S.ori, ORI.m]"))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
