"""v3.25 畫面：12 步內一人一排、俯瞰視角（起點、標記不蓋卡片）。ov25.py [地圖] [形狀] [格數]"""
import sys; from h import App; from hud import MK; from PIL import Image
mp=sys.argv[1] if len(sys.argv)>1 else 'gx'; sh=sys.argv[2] if len(sys.argv)>2 else 'cross'; bz=sys.argv[3] if len(sys.argv)>3 else '28'; F=[]
for W,H in [(360,780),(780,360)]:
    a=App(W,H,scale=2); a.ev("S.voice=false;S.sound=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if W>H else ""))
    a.ev(MK.replace("MO.ids()","['hai','lulu','bao','niu']").replace("dice:2}","dice:2,bz:%s,sh:'%s'}"%(bz,sh)).replace("await new Promise(r=>setTimeout(r,6e5))","if(p.i)await new Promise(r=>setTimeout(r,6e5));else await MO.ask(p)").replace("async()=>{if(p.i)","async p=>{if(p.i)").replace("g.turn=1","g.turn=0"),[mp,.18,'']); a.wait(4500)
    a.ev("()=>{const g=MO.g;g.T.filter(x=>x.t==='prop').forEach((x,i)=>{x.own=i%4;x.lv=i%3});g.P[0].pos=0;g.P[0].items=[];MO.draw();MO.bar()}"); a.wait(900); a.shot('v0'); F.append(Image.open('/tmp/s_v0.png').convert('RGB'))
    a.ev("()=>{MO.view='a';MO.draw()}"); a.wait(2200); a.shot('v1'); F.append(Image.open('/tmp/s_v1.png').convert('RGB'))
    print(W,H,a.ev("""()=>{const e=MO.el,R=s=>{const x=$(s,e);if(!x)return 0;const r=x.getBoundingClientRect();return [r.left|0,r.top|0,r.right|0,r.bottom|0]};const A=MO.area(),Z=MO.Z,v=new THREE.Vector3();let o=0,n=0,m=[9e9,-9e9,9e9,-9e9];MO.allPts().forEach(p=>{v.set(...p).project(Z.cam);const x=(v.x+1)/2*Z.w,y=(1-v.y)/2*Z.h;m=[Math.min(m[0],x),Math.max(m[1],x),Math.min(m[2],y),Math.max(m[3],y)];n++;if(x<A[0]-1||x>A[1]+1||y<A[2]-1||y>A[3]+1)o++});const mk=[...e.querySelectorAll('.mk')].map(q=>{const r=q.getBoundingClientRect();return [r.left|0,r.top|0,r.right|0,r.bottom|0].join()});return JSON.stringify({area:A.map(Math.round),board:m.map(Math.round),outside:o,n,mk,ps:R('.moPs'),z:R('.moZ'),b:R('.moB')})}"""))
    print([x[:200] for x in a.err if 'GL Driver' not in x][:3]); a.close()
w=F[0].width*2+20; s=Image.new('RGB',(w+F[2].width+10,max(F[0].height,F[2].height*2+10)),'#777'); s.paste(F[0],(0,0)); s.paste(F[1],(F[0].width+10,0)); s.paste(F[2],(w,0)); s.paste(F[3],(w,F[2].height+10)); s=s.resize((s.width//2,s.height//2)); s.save('/tmp/s_ov.png')
