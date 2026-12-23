"""把圖示字型裡每個圖示移到字寬的正中間（以前全部貼齊左邊，只有圖示的按鈕看起來會歪一邊）。用法：icon_center.py"""
import base64,io,os
from fontTools.ttLib import TTFont
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','web','icon.woff2.b64')
f=TTFont(io.BytesIO(base64.b64decode(open(P).read()))); G=f['glyf']; U=f['head'].unitsPerEm; n=0
for g in set(f.getBestCmap().values()):
    x=G[g]; x.recalcBounds(G)
    if x.numberOfContours<=0: continue
    a,_=f['hmtx'][g]; d=round(a/2-(x.xMin+x.xMax)/2)
    if d: x.coordinates.translate((d,0)); x.recalcBounds(G); n+=1
    f['hmtx'][g]=(a,x.xMin)
f['head'].flags&=~2; f.flavor='woff2'; b=io.BytesIO(); f.save(b); d=b.getvalue()
t=TTFont(io.BytesIO(d)); c=t.getBestCmap(); bad=[]
for k,g in c.items():
    x=t['glyf'][g]; x.recalcBounds(t['glyf'])
    if x.numberOfContours>0 and abs((x.xMin+x.xMax)/2-t['hmtx'][g][0]/2)>U*.01: bad.append(chr(k))
print('移動',n,'個；存檔後仍不置中',bad[:10],len(d),'bytes')
if not bad: open(P,'w').write(base64.b64encode(d).decode())
