"""環遊地王回放的進度條：真的玩一局 → 整理出來的最後結果要跟當時一樣；拖到各回合，局面要跟整理的一樣、接著演得下去。rp28.py [地圖] [圈數] [寬x高]"""
from vt import *; import sys,time,json
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; lap=int(sys.argv[2]) if len(sys.argv)>2 else 5; W,H=map(int,(sys.argv[3] if len(sys.argv)>3 else '412x892').split('x')); bad=0
def ok(n,c,x=''):
    global bad; bad+=not c; print('OK ' if c else 'BAD',n,x,flush=True)
a=VA(W,H,scale=1); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.nxSec='0';S.moSp='fast';0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else ""))
a.ev("([m,l])=>{MO.start({map:m,lap:l,dice:2,np:4,lv:3,catch:1,bz:28,sh:'star'})}",[mp,lap]); a.wait(5000); a.on(); a.ev("{const b=Date.now()-__T.t;Date.now=()=>Math.round(b+__T.t)};0")
t0=time.time(); AF="()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}"; NR="()=>{const Z=MO.Z;if(Z&&Z.r&&!Z.__s){Z.__s=Z.r.render;Z.r.render=()=>{}}}"
while time.time()-t0<330:
    a.ev(NR); a.step(3000,60); a.ev(AF)
    if a.ev("!MO.g||!!MO.g.over"): break
P="g=>JSON.stringify([g.P.map(p=>[Math.round(p.cash),p.laps,p.pos,p.out?1:0,p.items]),g.T.map(x=>[x.own,x.lv])])"
A=a.ev(f"({P})(MO.g)"); print('玩完',a.ev("[!!MO.g.over,MO.g.dec.length]"),round(time.time()-t0),'秒')
a.ev("()=>{const t=performance.now();window.__r=0;MO.afk=0;const s0=MRP.scan;MRP.scan=async(...z)=>{const q=T0.now?T0.now():0;const r=await s0(...z);return r};Promise.resolve(MO.replay(MO.lastRec)).then(()=>{window.__r=1});0}".replace("T0.now?T0.now():0","0"))
t0=time.time()
while time.time()-t0<60 and not a.ev("__r&&MO.Z&&MO.rp&&!document.querySelector('.rpC')"): a.step(300,60)
print('整理＋開場',round(time.time()-t0,1),'秒'); B=a.ev(f"({P})(MRP.end)"); ok('整理的結果和當時一樣',A==B,'' if A==B else A[:300]+'\n'+B[:300]); n=a.ev("MRP.S.length"); print('回合數',n,'大小',a.ev("MRP.S.reduce((a,s)=>a+s.j.length,0)>>10"),'KB')
a.ev("()=>{const m=MO.mount;MO.mount=async g=>{window.__m=("+P+")(g);return m(g)}}")
def st(): return a.ev(f"(()=>{{const s=MRP.S[MRP.i],g=MO.g;return [MRP.i,MO.g.turn===(s&&s.i),document.querySelector('.moR8 input').value,document.querySelector('.rpI').innerText,sheets.length,document.querySelectorAll('.rpC').length,document.querySelectorAll('.mo').length]}})()")
a.step(2500,50); print('開始播',st()); a.wait(100); a.pg.screenshot(path=f'/tmp/v28/rp_{W}_0.png')
for q in (n//3,n-3,2,n*2//3):
    a.ev("q=>{const r=document.querySelector('.moR8 input');r.value=q;r.dispatchEvent(new Event('input',{bubbles:true}));0}",q); lab=a.ev("document.querySelector('.rpI').innerText"); a.ev("()=>{const r=document.querySelector('.moR8 input');r.dispatchEvent(new Event('change',{bubbles:true}));0}"); t0=time.time(); a.step(300,50)
    while time.time()-t0<40 and a.ev("!!MRP.busy||!!document.querySelector('.rpC')||!MO.Z"): a.step(200,50)
    dt=time.time()-t0; s=st(); same=a.ev(f"({P})(JSON.parse(MRP.S[{min(max(q,0),n-1)}].j))===window.__m"); ok(f'拖到 {q+1}',abs(s[0]-q)<=1 and same and s[4]==1 and s[6]==1,f'{s} {lab!r} {dt:.1f} 秒')
    if q==n*2//3: a.wait(100); a.pg.screenshot(path=f'/tmp/v28/rp_{W}_1.png')
# 從這裡一路演到完，結果要一樣
t0=time.time(); a.ev("MO.rpS=4;0")
while time.time()-t0<200 and not a.ev("!MO.g||!!MO.g.over"): a.ev(NR); a.step(3000,60)
ok('從中間演到完，結果一樣',a.ev(f"({P})(MO.g)")==A,f'{time.time()-t0:.0f} 秒'); a.step(3000,60); print(a.ev("[...document.querySelectorAll('.moEnd .btnCol .btn')].map(b=>b.innerText)"))
print([e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e and 'parallel_shader' not in e][:6]); a.close(); print('問題',bad)
