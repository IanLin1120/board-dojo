"""三種新末日在地圖上的簡單版＋留下的痕跡 → /tmp/s_db.jpg"""
import sys; from vt import VA,sheet; from hud import MK
mp=sys.argv[1] if len(sys.argv)>1 else 'tw'; F=[]
a=VA(356,732,scale=1.2); a.ev("S.voice=false;S.sound=false;S.gnd=false;0"); a.ev(MK,[mp,.18,'']); a.wait(3000); a.on(); a.step(400)
for k in ['cold','alien','war']:
    a.ev("k=>{window.__d=0;MO.doomFx(k).then(()=>window.__d=1).catch(e=>window.__d='x '+(e.stack||e));0}",k); t=0; S=[1600,3200,4800]
    while a.ev("window.__d===0") and t<16000:
        a.step(200,40); t+=200
        if t in S: a.ev("()=>{__T.dr&&__T.dr()}"); f=f'/tmp/s_db_{k}{t}.png'; a.pg.screenshot(path=f); F.append(f)
    print(k,t,a.ev("[window.__d,MO.g.sc.map(e=>e.k).join()]")); a.step(800); a.ev("()=>{MO.view='a';__T.dr&&__T.dr()}"); a.step(1500); f=f'/tmp/s_db_{k}z.png'; a.pg.screenshot(path=f); F.append(f)
print([x[:200] for x in a.err if 'GL Driver' not in x and 'willRead' not in x][:4]); a.close(); sheet(F,'/tmp/s_db.jpg',6,300)
