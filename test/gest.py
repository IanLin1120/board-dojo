"""手勢：一指移動、兩指縮放、兩指轉、兩指左右滑、兩指上下滑、定位鍵復原"""
import math
from h import App
from hud import MK
a=App(356,732,scale=1); a.ev("S.voice=false;0"); a.ev(MK,['tw',.18,'']); a.wait(3500)
c=a.pg.context.new_cdp_session(a.pg)
def T(t,pts): c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(pts)]})
ST="({yaw:+MO.Z.yaw.toFixed(2),ry:+(MO.ry||0).toFixed(2),tl:+(MO.tl||0).toFixed(2),zm:+MO.zm.toFixed(2),man:!!MO.man,mY:MO.mY,cy:+MO.Z.cp.y.toFixed(2),on:document.querySelector('[data-m=me3]').classList.contains('on')})"
def two(f,n=12):
    T('touchStart',[f(0)[0]]); T('touchStart',f(0))
    for i in range(1,n+1): T('touchMove',f(i/n)); a.wait(30)
    T('touchEnd',[]); a.wait(900)
cx,cy=178,480
print('開始',a.ev(ST))
two(lambda k:[(cx+70*math.cos(k*1.2),cy+70*math.sin(k*1.2)),(cx-70*math.cos(k*1.2),cy-70*math.sin(k*1.2))]); print('扭轉 1.2',a.ev(ST))
two(lambda k:[(cx+50+50*k,cy),(cx-50-50*k,cy)]); print('張開',a.ev(ST))
two(lambda k:[(cx+40+80*k-40,cy),(cx-40+80*k-40,cy+4)]); print('兩指右滑',a.ev(ST))
two(lambda k:[(cx+40,cy+70*k),(cx-40,cy+70*k)]); print('兩指下滑',a.ev(ST))
T('touchStart',[(cx,cy)]); [ (T('touchMove',[(cx-6*i,cy)]),a.wait(20)) for i in range(1,14)]; T('touchEnd',[]); a.wait(700); print('一指拖',a.ev(ST))
two(lambda k:[(cx+70*math.cos(k*1.2),cy+70*math.sin(k*1.2)),(cx-70*math.cos(k*1.2),cy-70*math.sin(k*1.2))]); print('拖過之後再扭轉',a.ev(ST))
a.tap('[data-m=me3]'); a.wait(1500); print('定位',a.ev(ST))
a.ev("MO.view='a';0"); a.wait(1200); print('全局',a.ev(ST)); two(lambda k:[(cx+70*math.cos(k*1.2),cy+70*math.sin(k*1.2)),(cx-70*math.cos(k*1.2),cy-70*math.sin(k*1.2))]); print('全局扭轉',a.ev(ST))
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
