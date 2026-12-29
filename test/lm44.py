"""v3.44：每個地點都有地標、同一張地圖不重複、舊存檔的地名會換新、授權頁每一項都看得到全文或官方網頁"""
import sys; from h import App
a=App(390,844); bad=0
def ok(n,c,x=''):
    global bad; bad+=not c; print('✅' if c else '❌',n,x if not c else '')
a.ev("()=>{MO.Z=MO.Z||{spin:[]};1}"); r=a.ev("""()=>{const o={miss:[],dup:[],n:0};for(const k in MOD.CITY){const L=MOD.CITY[k].split(',').map(x=>x.replace(/^[23]/,'')),seen={};for(const n of L){const m=MO.LM5[n];o.n++;if(!m){o.miss.push(k+n);continue}let G=null;try{G=MO.lmk(m)}catch(e){o.miss.push(k+n+':'+e.message);continue}let c=0;G.traverse(x=>{if(x.isMesh)c++});if(!c)o.miss.push(k+n+':'+m);if(seen[m])o.dup.push(k+':'+seen[m]+'='+n+' '+m);seen[m]=n;for(const q of MO.LMX[n]||[]){let H=null;try{H=MO.lmk(q)}catch(e){o.miss.push('X'+n+q+e.message)}}}}return o}""")
ok(f"{r['n']} 個地點都有地標",not r['miss'],r['miss']); ok('同一張地圖不重複',not r['dup'],r['dup'])
r=a.ev("""()=>{const o={T:[{n:'台北 '+'101'},{n:'淡水'},{n:'美麗'+'華'}]};MO.fix44(o);return o.T.map(x=>x.n).join()}"""); ok('舊存檔換成新地名',r=='信義區,淡水,大直',r)
r=a.ev("""()=>LIC.L.flatMap(g=>g[2]).filter(x=>!(LIC.text(x).length>300||LIC.web[x[2]])||!/^https:/.test(x[5])||!LIC.K[x[2]]).map(x=>x[0])"""); ok('授權頁每一項都有全文或官方網頁',not r,r)
a.ev("LIC.open();1"); a.wait(400); n=a.ev("document.querySelectorAll('[data-li]').length"); a.ev("document.querySelector('[data-li]').click();1"); a.wait(400)
r=a.ev("[...document.querySelectorAll('.licF .btn')].map(x=>{const r=x.getBoundingClientRect();return[Math.round(r.width),Math.round(r.height)].join()})"); ok(f'授權頁 {n} 項、按鈕一樣大',n==18 and len(set(r))==1,[n,r])
t=a.ev("document.body.innerHTML+JSON.stringify(MMAP)+JSON.stringify(MOD.CITY)+JSON.stringify(MOD.KEEP)"); ok('畫面沒有舊名稱','大富'+'翁' not in t and '台北 '+'101' not in t)
e=[x for x in a.err if 'GL' not in x]; ok('沒有錯誤',not e,e[:3]); print('總共',bad,'個問題'); a.close()
