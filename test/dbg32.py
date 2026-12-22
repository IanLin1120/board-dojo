from h import App
a=App(412,892,scale=1)
F="2bak2h1/4a2Cr/4b1c2/p1R1C1p1p/9/P1c1P3P/Nr4N2/9/9/2BAKAB1R w - - 0 1"
a.ev("setGame('xq')"); a.wait(500)
print(a.ev("(()=>{const s=St.make('xq',{fen:'%s'});return [St.legal(s,'i0h0'),St.legal(s,'i0i1'),St.moves?St.moves(s).length:null]})()"%F))
a.ev("go('Pz')" if False else "1")
a.ev("const p={id:'tq1',g:'xq',lv:2,cat:'t',name:'t',init:{fen:'%s'},type:'win',s:300,sol:['i0i1']};PZ.open(p)"%F); a.wait(2500)
a.shot('xq0')
a.ev("PZ.play('i0h0')"); a.wait(400); a.shot('xq1'); a.wait(4000); a.shot('xq2')
print(a.ev("[PZ.cur.busy,PZ.cur.st,PZ.cur.msg&&PZ.cur.msg.t]"))
print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
