from h import App
a=App(412,892,scale=1)
r=a.ev("""()=>Object.keys(MMAP).filter(k=>!MMAP[k].hide).map(k=>{const P=MOD.board(k),N=P.length,cd=(a,b)=>{const d=Math.abs(a-b);return Math.min(d,N-d)};const gap=f=>{const A=P.filter(f).map(x=>x.i);return A.length<2?99:Math.min(...A.map(i=>Math.min(...A.filter(j=>j!==i).map(j=>cd(i,j)))))};return [k,N,P.map(x=>({prop:'.',ch:'機',fa:'命',shop:'店',go:'起',jx:'獄',hx:'醫',air:'飛',hsr:'鐵',rail:'車',ins:'保',tax:'稅',pol:'警',lot:'彩',park:'園'}[x.t]||x.t)).join(''),gap(x=>x.t==='ch'||x.t==='fa'),gap(x=>x.t==='shop'),P.every((x,i)=>x.i===i&&(x.t!=='prop'||x.price>0&&x.own===-1&&x.lv===0&&x.n)),new Set(P.filter(x=>x.t==='prop').map(x=>x.n)).size===P.filter(x=>x.t==='prop').length]})""")
for x in r: print(x)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
