import sys; from h import App; from hud import MK
from PIL import Image
S=eval(sys.argv[1]) if len(sys.argv)>1 else [(732,356)]
for w,h in S:
    a=App(w,h,scale=2); a.ev(MK,['vc',.2,'']); a.wait(3500); a.ev("(()=>{const g=MO.g;g.turn=0;MO.focus(0);MO.rq={p:g.P[0],aim:7,st:'idle',res(){}};MO.draw()})()"); a.wait(1200)
    print(w,h,a.ev("""()=>{const B=document.querySelector('.moB'),f=e=>{const r=e.getBoundingClientRect();return [e.tagName+'.'+e.className,Math.round(r.top),Math.round(r.height),e.scrollHeight,e.scrollWidth>e.clientWidth+1?'寬溢'+e.clientWidth+'/'+e.scrollWidth:''].join(' ')};const D=[f(B)];(function w(e,k){[...e.children].forEach(c=>{D.push(' '.repeat(k)+f(c));if(k<3)w(c,k+1)})})(B,1);return D.join('\\n')}""")); a.pg.screenshot(path=f'/tmp/pan_{w}.png'); a.close()
