"""派對遊戲直式：任何文字泡泡、標籤都不能有一半跑出畫面外；連續看 40 秒"""
import sys; from h import App
W=eval(sys.argv[1]) if len(sys.argv)>1 else [(360,780),(412,892)]; K=sys.argv[2].split(',') if len(sys.argv)>2 else ['b2','n9','lb','te','ht','s7','mj','xm','om','bj']
J="""(()=>{const o=[];document.querySelectorAll('.pty *').forEach(e=>{if(!e.textContent.trim()||e.tagName==='svg')return;const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(!r.width||r.width>innerWidth*.9||c.visibility==='hidden'||+c.opacity<.3)return;let p=e.closest('.ptH,.sheet');if(p)return;if(r.left<-1||r.right>innerWidth+1)o.push(e.className+'|'+e.textContent.trim().slice(0,12)+'|'+Math.round(r.left)+'~'+Math.round(r.right))});return o})()"""
for w,h in W:
    a=App(w,h,scale=1); a.ev("S.voice=false;S.nxSec='0'")
    for k in K:
        a.ev("k=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));PT.open(k,{lv:2});setTimeout(()=>{for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了)$/.test(x.textContent.trim()));b&&b.click()}sheets.filter(x=>x!==PT.me).slice().forEach(x=>x.close())},900)}",k); a.wait(3000); a.ev("CLK.afk&&CLK.afk(true)"); S={}
        for i in range(30):
            a.wait(400)
            for x in a.ev(J): S.setdefault('|'.join(x.split('|')[:2]),x)
        print(w,k,list(S.values())[:6],flush=True)
    a.close()
