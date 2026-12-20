"""牌桌線上對戰：三個瀏覽器（房主＋兩位朋友）＋一位電腦，全部遊戲各玩完整局；再測漏訊息、重開 App、離開與中途加入"""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from net import *; from b5 import BOT,FAST
a=mk(init=FAST,w=360,h=780,scale=1); b=mk(a.p,init=FAST,w=360,h=780,scale=1); c=mk(a.p,init=FAST,w=360,h=780,scale=1); P=[a,b,c]; R=[]
def ok(n,v,x=''): R.append(bool(v)); print(('✓ ' if v else '✗ ')+n,x,flush=True)
def w(x,j,t=30000):
    try: x.pg.wait_for_function(j,timeout=t); return True
    except Exception: return False
def prep(x,n,cs): x.ev("([n,c])=>{S.sound=false;S.voice=false;S.t3d=false;S.ptSp='fast';S.nick=n;S.cast=c;for(const k in PGS)(S.ptSeen=S.ptSeen||{})[k]=1}",[n,cs]); x.ev(BOT); x.ev("setInterval(()=>{if(window.AUTO&&PT.el&&PT.net)try{BOT()}catch(e){console.error(e)}},60)")
prep(a,'阿明',['man','gin','yue','jiao']); prep(b,'小華',['man','gin','yue','jiao']); prep(c,'美美',['mi','gin','yue','jiao'])
def join(x,code): x.ev("NET.lobby('go')"); x.wait(250); x.pg.locator('#ntI').fill(code); x.tap('[data-a=join]')
def host(g,d=1,gg0=''):
    a.ev("g=>NET.lobby(g)",g); a.wait(250)
    if g=='cc': a.pg.locator('.sheet .seg[data-op=n] button[data-v="3"]').click()
    if gg0=='om2': a.pg.locator('.sheet .seg[data-op=jk] button[data-v="2"]').click()
    if g=='lb': a.pg.locator(f'.sheet .seg[data-op=decks] button[data-v="{d}"]').click()
    two=g=='dk'
    if two: a.pg.locator('.sheet .seg[data-op=rule] button[data-v=an]').click()
    a.tap('[data-a=host]'); assert w(a,'!!NET.R&&NET.up'); return a.ev('NET.R.code')
G=sys.argv[1].split(',') if len(sys.argv)>1 else ['b2','dk','s7','bj','om2','lb','lb2','xm','mj','n9','ht','cc','te']
ALL=P
for gi,gg in enumerate(G):
    g=gg[:2]; code=host(g,2 if gg=='lb2' else 1,gg); join(b,code); P=ALL
    if g=='dk':
        s=w(a,'TN.count()===2'); join(c,code); ok('暗棋坐滿後第三人會被問要不要旁觀',w(c,"!NET.R&&document.querySelector('.dlg')")); c.ev("()=>{document.querySelector('.dlg [data-a=\"0\"]').click()}"); c.wait(400); P=[a,b]
    else: join(c,code); s=w(a,'TN.count()===3')
    if gi==0 and g!='dk': ok('三人坐下',s and w(b,'TN.on&&TN.seats.filter(s=>s&&s.u).length===3')); a.wait(200); a.shot('lob')
    a.tap('[data-a=go]'); ok(gg+' 三邊都開桌',all(w(x,f"PT.el&&PT.k==='{g}'&&PT.v") for x in P)); 
    if gi==0 and g!='dk': ok('同角色自動錯開',a.ev("new Set(Cast.ov.id).size")==4 and b.ev("Cast.ov.n[0]")=='小華',b.ev("JSON.stringify(Cast.ov)")); ok('加入的人拿不到別人的牌',b.ev("!PT.H&&!(PT.v.hands||[]).slice(1).some(h=>h&&h.length)"))
    for x in P: x.ev('window.AUTO=1')
    f=all(w(x,'!!PT.done',170000) for x in P); D=[x.ev('PT.done&&PT.done.d') for x in P]; p=[x.ev('TN.me') for x in P]; same=f and all(D[i] is None or D[i]==[D[0][(p[i]+k)%4] for k in range(4)] for i in range(len(P))); ok(gg+' 打完而且三邊結果一致',same,(D,p) if f else [x.ev('JSON.stringify({v:PT.v,sent:PT.sent,q:TN.pq.length,in:PT.in&&PT.in.L})').__str__()[:300] for x in P])
    if gi==0: a.ev('()=>{PT.hold=0;PT.draw()}'); a.tap('.ptE [data-x=again]'); ok('房主再開一局，大家一起重來',all(w(x,'!PT.done&&PT.v') for x in P))
    if gg==G[-1]: break
    for x in P: x.ev('window.AUTO=0')
    a.ev('PT.close()'); two=gg[:2] in ('dk','gm'); ok(gg+(' 房主關桌，朋友也回到外面' if two else ' 房主離開，換人接手'),all(w(x,'!PT.el') for x in P[1:]) if two else w(P[1],'TN.host||TN.on&&NET.hu&&PT.v') and sum(x.ev('TN.host') for x in P[1:])==1); [x.ev('()=>{PT.el&&PT.close()}') for x in sorted(P[1:],key=lambda x:x.ev('TN.host'))]; [x.wait(400) for x in P]
P=ALL
# 漏訊息、重開、離開、補位
for x in P: x.ev('window.AUTO=0')
a.ev('PT.close()'); a.wait(1500); [x.ev('()=>{PT.el&&PT.close()}') for x in sorted(P[1:],key=lambda x:x.ev('TN.host'))]; [x.wait(1200) for x in P]; code=host('b2'); join(b,code); join(c,code); w(a,'TN.count()===3'); a.tap('[data-a=go]'); [w(x,'PT.v') for x in P]
b.ev("{const m=TN.msg;let n=0;TN.msg=o=>{if(o.t==='tv'&&++n%3===0)return true;return m(o)};0}")
for x in P: x.ev('window.AUTO=1')
ok('每三則漏一則畫面仍能打完',all(w(x,'!!PT.done',170000) for x in P)); a.ev('window.AUTO=0'); a.ev('()=>{PT.hold=0;PT.draw()}'); a.tap('.ptE [data-x=again]'); w(c,'!PT.done&&PT.v'); c.ev('window.AUTO=0')
c.pg.reload(); c.pg.wait_for_function('window.__ready===true'); c.ev("S.onboard=true;sheets.slice().forEach(x=>x.close())"); u=c.ev('S.uid'); prep(c,'美美',['mi','gin','yue','jiao']); join(c,code); ok('朋友重開 App 用同一個房號回到原座位',w(c,"PT.el&&PT.net&&PT.v") and c.ev('TN.me')==2,(u,c.ev('TN.me'))); ok('手牌和房主記的一致',c.ev('PT.v.hand.length')==a.ev('PT.H.g.hands[2].length'))
b.ev('PT.close()'); ok('有人離開由電腦接手',w(a,'!TN.human(1)')); a.ev('window.AUTO=1'); c.ev('window.AUTO=1'); ok('剩兩人照樣打完',w(a,'!!PT.done',170000) and w(c,'!!PT.done',30000))
b_=c.ev('()=>{document.querySelectorAll(".fxK").forEach(x=>x.remove())}'); a.ev("()=>PT.emote(0,'flip')"); ok('情緒貼圖傳到朋友畫面',w(c,"document.querySelector('.fxK')",5000)); a.ev("void NET.send({t:'say',x:'👏 好棋！'})"); ok('快捷訊息顯示在角色旁',w(c,"document.querySelector('.spk')",5000))
for x in P: print([e for e in x.err if 'GL Driver' not in e][:4])
R.append(not any(e for x in P for e in x.err if 'GL Driver' not in e)); print(sum(R),'/',len(R)); [x.close() for x in (c,b,a)]
