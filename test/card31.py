"""玩家小卡的立體展示台、道具說明、放大看。card31.py [寬x高] [角色:座駕,…]"""
import sys; from h import App; from hud import MK; from vt import sheet
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x')); V=[x.split(':') for x in (sys.argv[2] if len(sys.argv)>2 else 'hai:ship,wu:cloud,ala:carpet,gin:rick').split(',')]; F=[]; bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,x if x!='' else '',flush=True); bad+=not c
a=App(W,H,scale=2); a.ev("S.voice=false;S.sound=false;S.ovTip=1;0"); a.ev(MK.replace("MO.ids()",str([v[0] for v in V])).replace("lap:20","lap:20,vs:1"),['sea',float(sys.argv[3]) if len(sys.argv)>3 else .18,'']); a.wait(5000)
def shot(n): f=f'/tmp/v31/c_{n}_{W}.png'; a.pg.screenshot(path=f); F.append(f)
for i,(c,v) in enumerate(V):
    a.ev("([i,v])=>{MO.g.P[i].veh=v;MO.info(MO.g.P[i])}",[i,v])
    for _ in range(40):
        a.wait(250)
        if a.ev("!!document.querySelector('.s3V.ok')"): break
    ok(f'{c} 坐 {v}',a.ev("!!document.querySelector('.s3V.ok')")); a.wait(700); shot(c)
    if i==0:
        r=a.ev("(()=>{const q=document.querySelector('.s3C').getBoundingClientRect();return [q.left,q.top,q.width,q.height]})()"); a0=a.ev("MO.C3.ang"); a.pg.mouse.move(r[0]+r[2]*.3,r[1]+r[3]*.5); a.pg.mouse.down()
        for k in range(10): a.pg.mouse.move(r[0]+r[2]*.3+k*14,r[1]+r[3]*.5); a.wait(30)
        a.pg.mouse.up(); a.wait(500); ok('拖動會轉',abs(a.ev("MO.C3.ang")-a0)>.6,round(a.ev("MO.C3.ang")-a0,2)); shot(c+'_turn')
        a.tap('.s3B'); a.wait(1500); shot('big'); ok('放大看',a.ev("!!document.querySelector('.c3F .s3C')")); a.ev("window.__back()"); a.wait(700); ok('返回鍵先關放大',a.ev("!document.querySelector('.c3F')&&!!document.querySelector('.s3V .s3C')"))
        a.ev("document.querySelector('[data-itk]').scrollIntoView({block:'center'});0"); a.wait(300); a.tap('[data-itk]'); a.wait(900); shot('item'); ok('道具說明',a.ev("!!document.querySelector('.itC')")); a.ev("window.__back()"); a.wait(500)
    a.ev("sheets[sheets.length-1].close();0"); a.wait(900)
a.ev("MO.info(MO.g.P[3])"); a.wait(1500); ok('同一個人第二次打開也有 3D',a.ev("!!document.querySelector('.s3V.ok')")); a.ev("sheets[sheets.length-1].close();0"); a.wait(800); a.ev("MO.info(MO.g.P[3])"); a.wait(1500); ok('第三次',a.ev("!!document.querySelector('.s3V.ok')&&MO.C3.d.lg.visible")); a.ev("sheets[sheets.length-1].close();0"); a.wait(900)
a.wait(1500); ok('關掉後棋盤恢復正常畫',a.ev("!MO.Z.r.__c3"))
R=a.ev("""()=>{const p=MO.g.P[1],O=[];for(const I of MOD.IT.concat(MOD.IT2)){p.items=[I.id];MO.itInfo(I.id,p);const s=sheets[sheets.length-1],b=s.body;if(!MO.ITG[I.tg])O.push('沒有用法 '+I.id);if(!b.querySelector('.itP img'))O.push('沒有圖 '+I.id);b.querySelectorAll('.itF b,.itT>b,.itT>p,.itU li').forEach(e=>{if(e.scrollWidth>e.clientWidth+1)O.push('超出 '+I.id+' '+e.textContent)});s.close()}return O}"""); ok('每一張道具都有說明和圖',not R,R[:6])
a.ev("MO.close();0"); a.wait(500); ok('離開後收掉小畫面',a.ev("!MO.C3")); print([e[:300] for e in a.err if 'GL Driver' not in e][:5],'問題',bad); sheet(F,f'/tmp/v31/c_{W}.jpg',4 if H>W else 2,440 if H>W else 890); a.close()
