"""地板亮度：白天、黃昏、夜晚各拍一張（隱藏介面），量近白像素比例。bright.py [地圖] [輸出前綴]"""
import sys; from h import App; from hud import MK
import numpy as np; from PIL import Image
mp=sys.argv[1] if len(sys.argv)>1 else 'vc'; pre=sys.argv[2] if len(sys.argv)>2 else 'br'
a=App(356,732,scale=2); a.ev(MK,[mp,.2,'']); a.wait(5000); a.ev("(()=>{const s=document.createElement('style');s.textContent='#mo7>*:not(.moV){display:none!important}';document.head.append(s)})()")
L=[]
for n,dn in (('正午',.25),('黃昏',.49),('夜晚',.75)):
    a.ev("dn=>{MO.DN=dn;MO.Z.skyT=9}",dn); a.wait(3500); f=f'/tmp/{pre}_{dn}.png'; a.pg.screenshot(path=f); i=Image.open(f).convert('RGB'); A=np.asarray(i).astype(int); m=A.min(2); mx=A.max(2)
    print(mp,n,'近白>=245',round(float((m>=245).mean()),4),'>=235',round(float((m>=235).mean()),4),'單色爆>=252',round(float((mx>=252).mean()),4),'平均',round(float(A.mean()),1)); L.append(i)
W,H=L[0].size; S=Image.new('RGB',(W*3,H)); [S.paste(m,(W*k,0)) for k,m in enumerate(L)]; S.save(f'/tmp/{pre}.png'); print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
