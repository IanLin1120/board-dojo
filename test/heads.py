"""每個遊戲的上方按鈕：使用者手機尺寸，直式 356×732、橫式 732×356。heads.py 輸出前綴 [遊戲清單] [方向 p/l]"""
import sys; from h import App
from PIL import Image
pre=sys.argv[1]; K=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else ['b2','n9','lb','te','ht','s7','bj','mj','xm','om','dk','cc','gm']; D=sys.argv[3] if len(sys.argv)>3 else 'pl'; FULL=len(sys.argv)>4
for d in D:
    w,h=(356,732) if d=='p' else (732,356); a=App(w,h,scale=2); a.ev("S.voice=false;S.nxSec='0';S.ori=S.ori||{};S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]))"); L=[]
    for k in K:
        if d=='l' and k in ('dk','cc','gm'): continue
        try:
            a.ev("([k,d])=>{sheets.slice().forEach(x=>x.close());PT.el&&PT.close();S.ori[k]=d;PT.open(k,{lv:2})}",[k,d]); a.wait(1300); a.ev("(()=>{for(let i=0;i<3;i++){const b=[...document.querySelectorAll('.sheet button')].find(x=>/^(開始|知道了|確定)$/.test(x.textContent.trim()));b&&b.click()}})()"); a.wait(2600)
            f=f'/tmp/{pre}_{d}_{k}.png'; a.pg.screenshot(path=f); L.append(Image.open(f).convert('RGB'))
        except Exception as e: print(k,str(e)[:150])
    if L:
        c=7 if d=='p' else 3; W,H=L[0].size; r=-(-len(L)//c); S=Image.new('RGB',(W*c,H*r)); [S.paste(m,(i%c*W,i//c*H)) for i,m in enumerate(L)]; S.resize((S.width*2//3,S.height*2//3)).save(f'/tmp/{pre}_{d}.png')
    print(d,[e for e in a.err if 'GL Driver' not in e][:3]); a.close()
