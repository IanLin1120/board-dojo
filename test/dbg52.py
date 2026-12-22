from h import App
a=App(412,892,scale=1)
r=a.ev("Object.keys(MMAP).filter(k=>!MMAP[k].hide).map(k=>k+': '+MOD.board(k).filter(x=>x.t==='prop').map(x=>x.n+'='+(MO.LM5[x.n]||'')).join(' '))")
print('\n'.join(r)); print(a.ev("Object.keys(MO.LMP).map(k=>k+':'+MO.LMP[k].join(','))"))
a.close()
