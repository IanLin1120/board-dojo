import sys; sys.path.insert(0,'/home/claude/board-dojo/test')
from h import *
a=App(eng=True,files=False)
a.shot('home'); a.ev("setGame('go')"); a.ev("showTab('Ana')"); a.wait(300); a.tap('#pgAna [data-sw-game]'); a.wait(500); a.shot('pick'); a.ev("sheets.slice().forEach(x=>x.close())")
a.ev("engSheet('go')"); a.wait(500); a.shot('eng'); a.ev("sheets.slice().forEach(x=>x.close())"); a.ev("lookSheet()"); a.wait(500); a.shot('look'); a.ev("sheets.slice().forEach(x=>x.close())")
a.ev("NET.lobby('go')"); a.wait(500); a.shot('net'); a.ev("sheets.slice().forEach(x=>x.close())"); a.ev("DLY.open('go')"); a.wait(6000); a.shot('daily'); a.ev("sheets.slice().forEach(x=>x.close())")
a.ev("setGame('xq');showTab('Pz')"); a.wait(700); a.shot('pz'); a.ev("guide(0)"); a.wait(900); a.shot('guide'); print(a.err); a.close()
