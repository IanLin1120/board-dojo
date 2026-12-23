"""虛擬時鐘：動畫一格一格推進，只畫要看的那幾格（沒有顯示卡也能檢查特效的每個階段）。
用法：a=VA(356,732); a.ev(MK,...); a.wait(3000); a.on(); a.go('MO.geoFx("quake")',[400,900,1500],'q')"""
from h import App
INI="""(()=>{const T={on:0,t:0,r:[],s:[],id:1e6},P=performance.now.bind(performance),R=window.requestAnimationFrame.bind(window),S=window.setTimeout.bind(window),C=window.clearTimeout.bind(window);window.__T=T;
performance.now=()=>T.on?T.t:P();window.requestAnimationFrame=f=>{if(!T.on)return R(n=>T.on?T.r.push(f):f(n));T.r.push(f);return ++T.id};window.setTimeout=(f,d,...a)=>{if(!T.on)return S(f,d,...a);const id=++T.id;T.s.push({id,at:T.t+(d||0),f:()=>f(...a)});return id};window.clearTimeout=i=>{T.s=T.s.filter(e=>e.id!==i);C(i)};
const mt=()=>new Promise(r=>S(r,0));T.start=()=>{T.t=P();T.on=1;const Z=MO.Z,r0=T.r0=Z.r.render.bind(Z.r);T.dr=()=>r0(Z.s,Z.cam);Z.r.render=()=>{}};T.step=async(ms,n)=>{for(let k=0;k<n;k++){T.t+=ms;const d=T.s.filter(e=>e.at<=T.t).sort((a,b)=>a.at-b.at);T.s=T.s.filter(e=>e.at>T.t);for(const e of d){try{e.f()}catch(x){console.error('vt '+x+(x.stack||''))}await mt()}const q=T.r;T.r=[];for(const f of q){try{f(T.t)}catch(x){console.error('vt '+x+(x.stack||''))}}await mt()}};T.pic=()=>{T.dr();return 1}})();"""
class VA(App):
    def __init__(s,w=356,h=732,scale=2,**k): super().__init__(w,h,scale=scale,init=INI,**k)
    def on(s): s.wait(300); s.ev("__T.start();0"); s.wait(300)
    def step(s,ms,fr=33): s.pg.evaluate("([a,b])=>__T.step(a,b)",[fr,max(1,round(ms/fr))])
    def pic(s,n):
        """只截 3D 畫面＋介面"""
        d=s.ev("(()=>{__T.pic();return MO.Z.cv.toDataURL('image/jpeg',.92)})()"); import base64; open(f'/tmp/s_{n}.jpg','wb').write(base64.b64decode(d.split(',')[1])); return f'/tmp/s_{n}.jpg'
    def go(s,js,at,n,fr=33):
        s.ev(js+';0'); t=0; F=[]
        for i,x in enumerate(at): s.step(x-t,fr); t=x; F.append(s.pic(f'{n}{i}'))
        return F
def sheet(F,out,cols=4,w=460):
    from PIL import Image
    I=[Image.open(f).convert('RGB') for f in F]; h=int(I[0].height*w/I[0].width); r=(len(I)+cols-1)//cols; c=Image.new('RGB',(cols*w,r*h))
    for i,m in enumerate(I): c.paste(m.resize((w,h)),((i%cols)*w,(i//cols)*h))
    c.save(out)
