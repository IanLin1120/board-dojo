"""誰沒有收乾淨：記下每個幾何、貼圖、材質是哪一行建立的，玩一段時間後，列出「已經上傳到顯示卡、但場景裡找不到、也沒有釋放」的東西。leakwho.py [地圖] [虛擬分鐘]"""
from vt import *; import sys,time
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; mins=float(sys.argv[2]) if len(sys.argv)>2 else 5
a=VA(scale=.5); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';S.moSp='mid';0")
a.ev("""()=>{Error.stackTraceLimit=14;const W=window.__W={g:new Map(),t:new Map(),m:new Map()},st=()=>new Error().stack.split('\\n').slice(3).map(l=>(l.match(/at (?:async )?([^ (]+).*?:(\\d+):\\d+\\)?$/)||[]).slice(1).join('@')).filter(Boolean);
const G=THREE.BufferGeometry.prototype,sa=G.setAttribute;G.setAttribute=function(...x){if(!W.g.has(this)){W.g.set(this,st())}return sa.apply(this,x)};
const T=Object.getPrototypeOf(THREE.CanvasTexture.prototype),d=Object.getOwnPropertyDescriptor(T,'needsUpdate');Object.defineProperty(T,'needsUpdate',{configurable:true,set(v){if(!W.t.has(this))W.t.set(this,st());d.set.call(this,v)}});
const M=Object.getPrototypeOf(THREE.MeshBasicMaterial.prototype),sv=M.setValues;M.setValues=function(...x){if(!W.m.has(this))W.m.set(this,st());return sv.apply(this,x)}}""")
a.ev("([m,l])=>{MO.start({map:m,lap:l,dice:2,np:4,lv:3,catch:1,bz:28})}",[mp,20]); a.wait(6000); a.on()
a.ev("""()=>{const Z=MO.Z,r0=__T.r0;let n=0;Z.r.render=(s,c)=>{n++;if(n%10===0)r0(s||Z.s,c||Z.cam)};
window.__who=()=>{const S=new Set();Z.s.traverse(e=>{if(e.geometry)S.add(e.geometry);if(e.material)[].concat(e.material).forEach(m=>{S.add(m);for(const k in m){if(m[k]&&m[k].isTexture)S.add(m[k])}})});const up=x=>x._listeners&&x._listeners.dispose&&x._listeners.dispose.length,O={};for(const k of ['g','t','m']){const C={};let n=0;for(const [x,s] of W0[k]){if(!up(x)||S.has(x))continue;n++;const own=s.filter(q=>!/^(new |Object|Array|_|BufferGeometry|Extrude|Sphere|Cylinder|Capsule|Lathe|Torus|Plane|Box|Shape|CanvasTexture|setAttribute|Texture)/.test(q)).slice(0,5).join(' < ');C[own]=(C[own]||0)+1;if(k==='t'&&x.image)C[own+' #px']=(C[own+' #px']||0)+(x.image.width||0)*(x.image.height||0)}O[k]=[n,Object.entries(C).sort((a,b)=>b[1]-a[1]).slice(0,40)]}return O};window.W0=__W}""")
AF="()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}"; a.ev(AF); import json
base=None
for s in range(int(mins*30)):
    a.step(2000,50); a.ev(AF)
    if s==14: base={k:dict(v[1]) for k,v in a.ev("__who()").items()}
    if a.ev("!MO.g||!!MO.g.over"): break
r=a.ev("__who()"); src=open('../web/dist/index.html',encoding='utf-8').read().split('\n')
import re,bisect
marks=[(i+1,m.group(1)) for i,l in enumerate(src) for m in [re.search(r'/\* =+ ?(?:parts/)?([a-z]\w*)\.js',l)] if m]
for k,(n,L) in r.items():
    print('==',k,'沒釋放',n)
    for s,c in L[:26]:
        d=c-base[k].get(s,0) if base else c
        if '#px' in s: print('     像素 %.1f 百萬（增加 %.1f）'%(c/1e6,d/1e6),s[:150]); continue
        print('  ',c,'(+%d)'%d,s[:330])
print([e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:4]); a.close()
