"""天災連續畫面：dzseq.py [quake,wind,meteor,ufo,lava,twist,wave,comet] [地圖]"""
import sys; from vt import *; from hud import MK; from PIL import Image
KS=(sys.argv[1] if len(sys.argv)>1 else 'wind,quake,meteor').split(','); mp=sys.argv[2] if len(sys.argv)>2 else 'tw'; F=[]
a=VA(356,560,scale=1); a.ev(MK,[mp,.18,'']); a.wait(6500); a.on(); a.step(1200,50); a.ev("()=>{const s=document.createElement('style');s.textContent='#mo7>*:not(.moV):not(.imL){visibility:hidden!important}';document.head.append(s)}")
AT={'wind':[1800,1950,2100,2250,2700,3600],'quake':[400,900,1500,2200,3000,4600],'meteor':[1100,1500,2100,3200,4600,6000],'lava':[2600,3200,3900,5000,7000,9500],'twist':[3000,3130,3260,3390,5000,7000],'wave':[1500,3000,4500,6000,7500,9500],'comet':[1500,3000,3600,4600,7000,10000]}
for k in KS:
    at=AT[k]
    a.ev(f"(()=>{{const g=MO.g,x=g.T.find(y=>y.t==='prop'&&y.i>=4);"+(f"MO.dv('{k}',[x],g.P[0])" if k in('wind','quake','meteor') else f"MO.doomFx('{k}')")+".catch(e=>console.error(e.stack||e))})()"); t=0
    for m in at: a.step(m-t,33); t=m; a.ev("()=>{__T.dr()}"); f=f'/tmp/s_dz{len(F)}.png'; a.pg.screenshot(path=f); F.append(f)
    a.step(9000,60); print(k)
print([e[:300] for e in a.err if 'GL Driver' not in e][:6]); a.close()
w=300; h=int(w*560/356); c=Image.new('RGB',(w*6,h*((len(F)+5)//6)))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((w,h)),(i%6*w,i//6*h))
c.save('/tmp/s_c.jpg',quality=88)
