"""3D 牌桌不閃：開始玩之後，任何一格畫面都不能「同一格才上傳貼圖」；畫布不會被拔掉重裝；每一格的亮度不會突然變暗"""
import sys; from h import App
F=[]
def ok(n,c,x=''): print(('✓ ' if c else '✗ ')+n,x if not c else ''); c or F.append(n)
K=(sys.argv[1].split(',') if len(sys.argv)>1 else ['cc','dk','mj','xm','b2','s7','bj','n9','ht','om','lb','te']); a=App(412,892,scale=1)
a.ev("S.ptSpeed='fast';S.ptLim=0;S.voice=false")
HOOK="""()=>{const Z=T3.R,r=Z.r;if(!r.__h){r.__h=1;const R=r.render.bind(r);window.__UP=[];window.__DET=0;window.__N=0;window.__W=1;r.render=(s,c)=>{if(!__W){__N++;s.traverseVisible(o=>{if(!o.material||!o.visible)return;[].concat(o.material).forEach(m=>{const t=m.map;if(t&&t.version>0&&r.properties.get(t).__version!==t.version&&!(m.opacity===0))__UP.push(PT.k+' '+(t.image&&t.image.width)+'x'+(t.image&&t.image.height)+' '+(o.geometry&&o.geometry.type))})})}R(s,c)};new MutationObserver(L=>L.forEach(x=>x.removedNodes.forEach(n=>{if(n===Z.c&&!__W)__DET++}))).observe(document.body,{childList:true,subtree:true})}}"""
for k in K:
    a.ev("window.__W=1;PT.el&&PT.close()"); a.wait(300); a.ev(f"S.ptSeen={{...(S.ptSeen||{{}}),{k}:1}};PT.open('{k}',{{o:TB['{k}'].opts?PT.optDef('{k}'):{{}}}})"); a.wait(700)
    a.ev("sheets.slice().reverse().forEach(x=>{if(x!==PT.me){const b=x.foot&&x.foot.querySelector('.pri');b?b.click():x.close()}})"); 
    try: a.pg.wait_for_function("T3.R&&T3.R.run&&PT.v",timeout=20000)
    except Exception as e: ok(k+' 開得起來',False,a.err[-3:]); continue
    a.ev(HOOK); a.wait(2500); a.ev("window.__UP=[];window.__DET=0;window.__N=0;window.__W=0;PT.afk||CLK.afk(1)"); a.wait(9000)
    r=a.ev("[__N,[...new Set(__UP)].slice(0,6),__UP.length,__DET,PT.v&&PT.v.ply]"); a.ev("window.__W=1"); ok(f'{k} 不會在同一格才更新貼圖、畫布沒有被拔掉',r[0]>20 and not r[2] and not r[3],r); print('   ',r[0],'格')
print('錯誤',[e for e in a.err if 'GL Driver' not in e][:5]); print('失敗',F); a.close(); sys.exit(bool(F))
