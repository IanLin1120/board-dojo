"""道具按鈕：每一個道具名字都要完整、三顆字級一樣、圖示不重疊；數字和頭像中間有空。item27.py"""
from h import App; from hud import MK; from port26 import ST; from PIL import Image
bad=0
CK="""()=>{const B=document.querySelector('#mo7 .moB'),L=[...B.querySelectorAll('.moIt3 button.moSl')],rg=document.createRange(),R=[];const fs=new Set(),ic=new Set();L.forEach(b=>{const t=b.querySelector('b'),i=b.querySelector('i'),r=b.getBoundingClientRect();rg.selectNodeContents(t);const q=rg.getBoundingClientRect(),m=i.getBoundingClientRect();fs.add(getComputedStyle(t).fontSize);ic.add(Math.round(m.width));if(q.left<r.left+2||q.right>r.right-2)R.push('超出 '+t.textContent+' '+Math.round(q.right-r.right));if(m.right>q.left+1)R.push('圖示壓到字 '+t.textContent);if(m.left<r.left)R.push('圖示超出 '+t.textContent)});if(fs.size>1)R.push('字級不同 '+[...fs]);if(ic.size>1)R.push('圖示大小不同');B.querySelectorAll('.moNs .has').forEach(b=>{const t=b.querySelector('b'),i=b.querySelector('i').getBoundingClientRect(),r=b.getBoundingClientRect();rg.selectNodeContents(t);const q=rg.getBoundingClientRect();if(i.left-q.right<1.2)R.push('數字貼到頭像 '+t.textContent+' '+(i.left-q.right).toFixed(1));if(i.right>r.right-2||q.left<r.left+2)R.push('數字格超出 '+t.textContent)});return [R,[...fs].join()]}"""
for w,h,ls in ((360,781,''),(360,781,'.05'),(412,892,''),(330,700,'.05'),(781,360,''),(781,360,'.05'),(892,412,'')):
    a=App(w,h,scale=2); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if w>h else "")); a.ev(MK,['ck',.2,'']); a.wait(5000)
    if ls: a.ev("x=>{const s=document.createElement('style');s.textContent=`#mo7,#mo7 *{letter-spacing:${x}em!important}`;document.head.append(s)}",ls)
    ids=a.ev("[...MOD.IT,...MOD.IT2].map(x=>[x.id,x.n]).sort((a,b)=>b[1].length-a[1].length).map(x=>x[0])"); tr=[ids[i:i+3] for i in range(0,len(ids),3)]+[['free',ids[0],'rob']]; f=set()
    for t in (tr if (w,h)==(360,781) else tr[:2]+tr[-1:]):
        t=(t+['free','rob'])[:3]; a.ev("t=>{MO.g.P[0].items=t;MO.msNew&&MO.msNew()}",t); a.ev(ST['t']+';1'); a.wait(120); r=a.ev(CK); f.add(r[1])
        if r[0]: bad+=1; print('❌',w,h,ls,t,r[0][:4])
    a.ev("t=>{MO.g.P[0].items=t}",['free',ids[3],'rob']); a.ev(ST['t']+';1'); a.wait(700); a.pg.screenshot(path=f'/tmp/v27/it_{w}{"L" if ls else ""}.png'); print(w,h,'字距',ls or 0,'字級',sorted(f),flush=True); a.close()
print('問題',bad)
