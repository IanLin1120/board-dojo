"""自摸搓牌的立體畫面：每 0.45 秒拍一張。rub30.py [寬x高] mj|xm 牌號 座位"""
import sys; from h import App; from PIL import Image
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x')); k=sys.argv[2] if len(sys.argv)>2 else 'mj'; c=int(sys.argv[3]) if len(sys.argv)>3 else 6; p=int(sys.argv[4]) if len(sys.argv)>4 else 0
a=App(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;S.nxSec='0';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));if(innerWidth>innerHeight)S.oriAll=1;0")
a.ev("""async k=>{PT.open(k,{lv:2});await sleep(900);for(let i=0;i<4;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了|開始玩)/.test(x.textContent.trim()));b&&b.click();await sleep(150)}for(let i=0;i<50&&!(T3.R&&T3.R.f30);i++)await sleep(100);await sleep(1500);return 0}""",k)
# 慢動作：把時間放慢，才拍得到每一段
a.ev("([c,p,x])=>{const p0=performance.now.bind(performance),t0=p0();window.__sl=.18;let v=p0(),l=p0();performance.now=()=>{const n=p0();v+=(n-l)*window.__sl;l=n;return v};const r0=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>r0(()=>f(performance.now()));window.__d=0;RUB.go(c,p,x).then(()=>window.__d=1);return 0}",[c,p,k=='xm']); F=[]
for i in range(60):
    a.wait(900); f=f'/tmp/v28/rub_{i}.png'
    if a.ev("__d"): break
    if not a.ev("!!document.querySelector('.rub.r3')"): continue
    a.pg.screenshot(path=f); F.append(f)
a.ev("window.__sl=1;0"); a.wait(1500); a.pg.screenshot(path='/tmp/v28/rub_end.png'); F=F[::max(1,len(F)//9)][:9]+['/tmp/v28/rub_end.png']
print(len(F),'結束',a.ev("[__d,!!document.querySelector('.rub'),T3.R.c.parentElement===T3.R.h,T3.R.film]"),[e[:300] for e in a.err if 'GL Driver' not in e][:4]); a.close()
n=5 if W<H else 3; w=356 if W<H else 600; h=int(w*H/W); s=Image.new('RGB',(w*n,h*((len(F)+n-1)//n)))
for j,f in enumerate(F): s.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(j%n*w,j//n*h))
s.save('/tmp/v28/rub.jpg',quality=88)
