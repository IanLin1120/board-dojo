"""座駕移動特效：fx25.py 起 迄 [地圖] [日夜]；每台走幾格，拍行進中"""
import sys; from vt import VA; from hud import MK; from PIL import Image
i0,i1=int(sys.argv[1]),int(sys.argv[2]); mp=sys.argv[3] if len(sys.argv)>3 else 'us'; dn=float(sys.argv[4]) if len(sys.argv)>4 else .35
a=VA(640,360,scale=1); a.ev("S.voice=false;S.sound=false;S.moCam={d:.42,el:.42};S.ori={mo:'l'};ORI.set(1);0")
import os; PK=os.environ.get('V')
L=a.ev("(()=>{const o={};for(const k in MOD.VOWN)o[MOD.VOWN[k]]=k;return MOD.VEH.map((v,i)=>[v[0],v[3]||['man','niu','yue','pri','stu','gin'][i],v[2]])})()")[i0:i1]; L=[x for x in L if not PK or x[0] in PK.split(',')]; F=[]; bad=[]
for n in range(0,len(L),4):
    q=(L[n:n+4]+L[:4])[:4]
    a.ev(MK.replace("MO.ids()",str([x[1] for x in q])).replace("MO.mount(g)","g.P.forEach((p,i)=>{p.veh=%s[i];p.cell=null;p.skip=0;p.at=null;p.pos=[3,9,15,21][i]});MO.mount(g)"%str([x[0] for x in q])).replace("dice:2}","dice:2,bz:28,sh:'ring'}"),[mp,dn,'']); a.wait(3800); a.on(); a.step(500)
    a.ev("()=>{document.querySelectorAll('.moPs,.moH,.moZ,.moB,.moT,.moMs').forEach(e=>e.style.visibility='hidden');MO.pass=async()=>{};MO.g.marks={}}")
    for i in range(min(4,len(L)-n)):
        a.ev("i=>{MO.fp=i;MO.g.turn=i;MO.focus(i);MO.Z.fast=performance.now()+800;window.__d=0;const V=MO.Z.V[i];setTimeout(()=>MO.move(MO.g.P[i],5).then(()=>__d=1,e=>__d='錯'+e.stack),700)}",i); a.step(1750,33); a.ev("()=>{window.__T&&__T.dr&&__T.dr()}"); f=f'/tmp/s_fx{n+i}.png'; a.pg.screenshot(path=f,clip=dict(x=170,y=60,width=300,height=260)); F.append((f,q[i]))
        t=0
        while a.ev("__d")==0 and t<6000: a.step(300,60); t+=300
        if a.ev("__d")!=1: bad.append((q[i],a.ev("__d")))
    a.ev("()=>{MO.close&&MO.close()}"); a.wait(300)
print('壞',bad,[e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:4]); a.close()
W=5; s=Image.new('RGB',(W*304,((len(F)+W-1)//W)*264),'#444')
for i,(f,q) in enumerate(F): s.paste(Image.open(f).convert('RGB'),((i%W)*304,(i//W)*264))
s.save('/tmp/s_fx.jpg',quality=88); print([q[0] for f,q in F])
