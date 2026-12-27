"""棋盤上真的坐在座駕上：跟在背後、從正面看、移動、坐牢、晚上。seat32.py [地圖] [白天.2/晚上.75] 角色:座駕,…（四位） → /tmp/v32/seat_*.jpg"""
import sys; from h import App; from hud import MK; from vt import sheet
mp=sys.argv[1] if len(sys.argv)>1 else 'sea'; dn=float(sys.argv[2]) if len(sys.argv)>2 else .2; V=[x.split(':') for x in (sys.argv[3] if len(sys.argv)>3 else 'qian:pumpkin,hai:car,jun:bike,jie:classic').split(',')]; W,H=412,732; F=[]; bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,x if x!='' else '',flush=True); bad+=not c
a=App(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;S.ovTip=1;0"); a.ev(MK.replace("MO.ids()",str([v[0] for v in V])).replace("lap:20","lap:20,vs:1").replace("g.P[2].skip=1;g.P[2].at='hosp';g.P[2].cell='hosp';","").replace("MO.mount(g)","g.P.forEach((p,i)=>p.veh=%s[i]);MO.mount(g)"%[v[1] for v in V]),[mp,dn,'']); a.wait(5500)
def shot(n): f=f'/tmp/v32/st_{n}.png'; a.pg.screenshot(path=f); F.append(f)
a.ev("document.querySelectorAll('.moSay,.moBn').forEach(x=>x.remove());MO.el.classList.add('q');document.querySelectorAll('.moPs,.moB,.moZ,.moH,.moT,.moMs').forEach(e=>e.style.opacity=0);0")
for i,(c,v) in enumerate(V):
    a.ev("i=>{MO.g.turn=i;MO.view='f';MO.focus(i);MO.draw()}",i); a.wait(1500); shot(f'{i}b')
    a.ev("MO.ry=2.5;MO.tl=-.08;0"); a.wait(1300); shot(f'{i}f')
    r=a.ev("i=>{const d=MO.Z.D[i],V=MO.Z.V[i],b=new THREE.Box3().setFromObject(V),s=new THREE.Vector3();d.G.getWorldPosition(s);return {leg:!!(d.lg&&d.lg.visible),mo:V.userData.mo,up:+(s.y-V.position.y).toFixed(3),vs:+(MO.VS[V.userData.mo]*1.05).toFixed(3)}}",i); ok(f'{c} 坐 {v}',r['leg'] and r['mo']==v and abs(r['up']-r['vs'])<.05,r)
    a.ev("MO.vReset();0"); a.wait(300)
a.ev("i=>{MO.g.turn=0;MO.focus(0);MO.sp=()=>1;MO.move(MO.g.P[0],3)}",0); a.wait(1100); shot('mv'); a.wait(3000)
a.ev("(()=>{const p=MO.g.P[1];p.cell='jail';p.at='jail';MO.draw()})()"); a.wait(2500); ok('坐牢時沒有腿',a.ev("!(MO.Z.D[1].lg&&MO.Z.D[1].lg.visible)&&!MO.Z.V[1].visible")); a.ev("(()=>{const p=MO.g.P[1];p.cell='';p.at='';MO.draw()})()"); a.wait(1200); ok('出來又坐回去',a.ev("MO.Z.D[1].lg.visible&&MO.Z.V[1].visible"))
print(a.ev("({call:MO.Z.r.info.render.calls,tri:MO.Z.r.info.render.triangles})")); print([e[:200] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:5],'問題',bad); sheet(F,f'/tmp/v32/seat_{mp}_{int(dn*100)}.jpg',5,380); a.close()
