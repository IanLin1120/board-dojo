"""語音包：下載、快取、報牌排隊、壞掉時退回手機語音；分支樹各棋種抽樣"""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from h import *; from b5 import BOT
a=App(393,852,scale=1); R=[]
def ok(n,v,x=''): R.append(bool(v)); print(('✓ ' if v else '✗ ')+n,x,flush=True)
V=ROOT+'/voices/'; hits=[]
def rt(r): hits.append(r.request.url); r.fulfill(path=V+r.request.url.split('/voices/')[-1],headers={'access-control-allow-origin':'*'})
a.c.route('https://ianlin1120.github.io/board-dojo/voices/**',rt)
a.ev("()=>{for(const k in PGS)(S.ptSeen=S.ptSeen||{})[k]=1;S.t3d=false;S.sound=true}"); a.ev(BOT); a.ev("()=>{S.vsrc='rec';window.LOG=[];const p=Vo.push;Vo.push=(i,k,t)=>{LOG.push([i,k,t]);return p(i,k,t)};PT.open('b2',{lv:2})}"); a.pg.wait_for_function("Vo.st==='ok'",timeout=20000); ok('進牌桌自動下載語音包',True,a.ev('Vo.label()'))
ok('只下載同桌四位',sum(u.endswith('.bin') for u in hits)==4,len(hits)); a.ev("Vo.prep(true)"); a.pg.wait_for_function("Vo.st==='ok'&&Object.keys(Vo.bin).length===20",timeout=30000)
ok('每一段位置都在檔案範圍內',a.ev("CAST.every(c=>Object.values(Vo.ix[c.id]).every(x=>x[0]+x[1]<=Vo.bin[c.id].byteLength))")); ok('每個角色每句都有錄音',a.ev("CAST.every(c=>VT.L[c.id]&&Object.entries(VT.L[c.id]).every(([e,A])=>A.every((t,j)=>Vo.ix[c.id][e+j]))&&Object.keys(VT.C).every(k=>Vo.ix[c.id][k]))"))
ok('二十位都能解碼播放',a.ev("(async()=>{const C=Sfx.c();let n=0;for(const c of CAST){const x=Vo.ix[c.id].hu0,b=await C.decodeAudioData(Vo.bin[c.id].slice(x[0],x[0]+x[1]));if(b.duration>.15)n++}return n})()")==20)
for k in ['b2','s7','bj','om','lb','xm','mj','dk']:
    a.ev("k=>{LOG.length=0;S.ptSp='fast';PT.open(k,{o:{decks:1,rule:'an'},lv:2})}",k); a.ev("async()=>{for(let i=0;i<260;i++){BOT();await new Promise(r=>setTimeout(r,60))}}"); L=a.ev('LOG'); c=[x for x in L if x[1][0] in 'mcpnbx' and any(ch.isdigit() for ch in x[1])or x[1] in('hit','stay','dbl','draw')]; ok(k+' 有報牌',len(c)>3,[x[2] for x in c[:5]])
a.ev('PT.close()'); a.pg.reload(); a.pg.wait_for_function('window.__ready===true'); hits.clear(); a.ev("Vo.prep()"); a.pg.wait_for_function("Vo.st==='ok'"); ok('重開 App 直接用快取，不再下載',not hits)
a.ev("()=>{S.voice=true;Vo.stop();Vo.bin.man=new ArrayBuffer(9e6);Vo.say('man','hu')}"); a.wait(600); ok('檔案壞掉會退回手機語音',a.ev("Vo.bad===true"))
n=a.ev("""async()=>{const o=[];for(const g of ['go','xq','chess']){setGame(g);const A=PZ.all(g),T=[...new Set(A.map(p=>p.type))];for(const t of T){const L=A.filter(p=>p.type===t&&(p.sol||[]).length);for(const p of [L[0],L[L.length>>1],L[L.length-1]].filter(Boolean)){PZ.g=g;PZ.cur={p,g,s:St.make(g,p.init),st:'play',msg:null};const t0=performance.now();TREE.puzzle(PZ.cur);const R=TREE.cur;let e='';for(let i=0;i<Math.min(4,p.sol.length)&&!e;i++){let w=0;while((R.cur.ld||!R.cur.kids)&&w++<400)await sleep(50);if(!R.cur.kids){e='沒算完';break}if(R.cur.kids.end)break;const m=R.cur.sub.find(k=>k.mv===p.sol[i]);if(!m){e='主線不在樹上 '+p.sol[i];break}if(i===0&&(t==='life'||t==='lad'||t==='mate')&&m.x.ok!==true)e='第一手沒標成立';await R.go(m,true);if(!document.querySelector('#trW .why li'))e='沒有說明'}R.sh.close();if(e)o.push([g,t,p.id,e,performance.now()-t0|0]);else o.push(1)}}}return o}""")
bad=[x for x in n if x!=1]; ok(f'分支樹抽 {len(n)} 題',not bad,bad); print([e for e in a.err if 'GL Driver' not in e][:5]); print(sum(R),'/',len(R),flush=True); os._exit(0 if all(R) else 1)
