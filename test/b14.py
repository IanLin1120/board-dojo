"""牌桌上的文字不能擋到中間出牌的地方，也不能超出畫面。python3 test/b14.py [遊戲…]"""
import sys; sys.path.insert(0,'test'); from h import App
K=sys.argv[1:] or ['ht','b2','s7','bj','n9','om','lb','xm','mj','dk','cc','te']; bad=0; SZ=((892,412),(412,892),(1180,820),(820,1180),(1920,1080))
J='''()=>{const L=[],W=innerWidth,H=innerHeight,f=$('.ptF',PT.el).getBoundingClientRect(),land=PT.el.classList.contains('land'),z=PT.k==='ht'?$('.htT').getBoundingClientRect():{left:W*.35,right:W*.65,top:f.top+f.height*(land?.42:.4),bottom:f.top+f.height*(land?.72:.62)},hit=(a,b,m=0)=>a.left<b.right-m&&b.left<a.right-m&&a.top<b.bottom-m&&b.top<a.bottom-m,long=Object.values(VT.L).flatMap(x=>Object.values(x).flat()).map(String).sort((a,b)=>b.length-a.length)[0];
for(const i of PT.st()){$$('.spk,.fxC',FX.host()).forEach(e=>e.remove());Cast.bubble(i,long);FX.chip(i,'抓！他在吹牛，全部收走',5000);const B=$$('.spk,.fxC',FX.host());if(B.length!==1||!B[0].textContent.includes('抓！')||!B[0].textContent.includes(long.slice(0,5)))L.push([i,'沒出現']);B.forEach(e=>{const r=e.getBoundingClientRect(),n=e.className+i+` ${r.left|0},${r.top|0} ${r.width|0}x${r.height|0}`;if(hit(r,z,2))L.push(['擋中間',n]);if(r.left<0||r.right>W||r.top<0||r.bottom>H)L.push(['超出',n]);if(e.scrollWidth>e.clientWidth+1)L.push(['截斷',n]);if(r.height>H*.25)L.push(['太高',n])});}
const g=$('.ptG',PT.el);if(g&&getComputedStyle(g).position==='absolute'){const r=g.getBoundingClientRect();if(hit(r,z,2))L.push(['ptG 擋中間',g.innerText,[r.left|0,r.top|0,r.width|0,r.height|0],[z.left|0,z.top|0,z.right|0,z.bottom|0]]);if(r.left<0||r.right>W||r.bottom>H||g.scrollWidth>g.clientWidth+1)L.push(['ptG 超出',g.innerText])}return L}'''
for w,h in SZ:
    for k in K:
        a=App(w,h,scale=1); a.ev(f"()=>{{S.ptLim=0;S.ptSp='fast';S.ptSeen=Object.fromEntries(Object.keys(PGS).map(x=>[x,1]));PT.open('{k}')}}"); a.wait(600)
        if a.ev("!PT.H&&sheets.length>1"): a.tap('.sheet .btn.pri')
        a.wait(5500 if k!='mj' else 7000)
        if k=='ht': a.ev("()=>{PT.msg='<span class=\"htL\">'+[2,0,3,1].map(i=>`<span>${nmP(i)}<i>0.${i}3 秒</i></span>`).join('')+'</span>小滿 最慢，收走 13 張';PT.draw()}"); a.wait(200)
        r=a.ev(J); bad+=len(r); print('✗' if r else '✓',w,k,r if r else '',[x for x in a.err if 'WebGL' not in x][:2]); a.shot(f't{w}_{k}'); a.close()
print('問題',bad)
