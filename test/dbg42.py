from h import App
a=App(412,892,scale=1)
print(a.ev("Object.keys(MMAP).filter(k=>!MMAP[k].hide).map(k=>{const T=MOD.board(k);const c={};T.forEach(x=>c[x.t]=(c[x.t]||0)+1);return k+':'+T.length+' '+['air','hsr','rail','ins','shop','ch','fa'].map(t=>t+(c[t]||0)).join(',')+' g'+Math.max(...T.filter(x=>x.t==='prop').map(x=>x.g))})"))
a.close()
