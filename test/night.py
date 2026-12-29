"""環遊地王畫質：同一個鏡頭在正午、夜晚各拍一張（裝置倍率 3.3，跟使用者手機一樣）。night.py 前綴 [地圖] [w h] [隱藏介面 0/1]"""
import sys,time; from h import App; from hud import MK
from PIL import Image
pre=sys.argv[1]; mp=sys.argv[2] if len(sys.argv)>2 else 'tw'; w,h=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (356,732); hide=len(sys.argv)>5 and sys.argv[5]=='1'
a=App(w,h,scale=3.3); a.ev(MK,[mp,.2,'']); a.wait(6000)
if hide: a.ev("(()=>{const s=document.createElement('style');s.textContent='#mo7>*:not(.moV){display:none!important}';document.head.append(s)})()")
for n,dn in (('day',.25),('night',.75)):
    a.ev("dn=>{MO.DN=dn;MO.Z.skyT=9}",dn); a.wait(5000); a.pg.screenshot(path=f'/tmp/{pre}_{n}.png'); print(n,a.ev("[MO.Z.r.getPixelRatio(),MO.Z.r.domElement.width,MO.Z.r.domElement.height,JSON.stringify(MO.Z.pc||{}),MO.Z.r.info.render.calls,MO.Z.r.info.render.triangles]"))
print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
