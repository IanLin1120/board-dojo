"""六位新角色開專屬座駕：跟在背後、從正面看、移動到一半各拍一張，順便觸發每個技能，看有沒有錯誤。ride24.py → /tmp/s_ride.jpg"""
import sys; from h import App; from hud import MK; from PIL import Image
F=[]; W,H=732,356; bad=[]
for ids,m in ((['fu','hong','bi','fei'],'dg'),(['hai','tang','fu','hong'],'ck')):
    a=App(W,H,scale=1.5); a.ev("S.voice=false;S.sound=false;0"); a.ev(MK.replace("MO.ids()","%s"%ids).replace("lap:20","lap:20,vs:1"),[m,.2,'']); a.wait(5500)
    print(m,a.ev("MO.g.P.map(p=>p.id+':'+(MO.Z.V[p.i]&&MO.Z.V[p.i].userData.mo)).join(' ')"))
    a.ev("document.querySelectorAll('.moSay,.moBn').forEach(x=>x.remove());MO.el.classList.add('q');document.querySelectorAll('.moPs,.moB,.moZ,.moH,.moT,.moMs').forEach(e=>e.style.opacity=0);0")
    for i,c in enumerate(ids if m=='dg' else ids[:2]):
        a.ev("i=>{MO.g.turn=i;MO.view='f';MO.focus(i);MO.draw()}",i); a.wait(1500); a.shot(f'rd_{c}_0'); F.append(f'/tmp/s_rd_{c}_0.png')
        a.ev("i=>{MO.sp=()=>1;MO.move(MO.g.P[i],3)}",i); a.wait(1050); a.shot(f'rd_{c}_1'); F.append(f'/tmp/s_rd_{c}_1.png'); a.wait(2600)
    e=a.ev("""async()=>{const g=MO.g,R=[],r0=MO.rnd;MO.sp=()=>.02;const P=k=>g.P.find(p=>p.id===k),x=g.T.find(t=>t.t==='prop'),run=async(n,f)=>{for(const v of [.01,.99]){MO.rnd=()=>v;try{const c=g.P.map(p=>p.cash);const z=await f();R.push(n+' '+v+' '+JSON.stringify(z===undefined?'':typeof z==='object'?'':z)+' '+g.P.map((p,i)=>p.cash-c[i]).join('/'))}catch(e){R.push('ERR '+n+' '+e.message)}}MO.rnd=r0};
      const O=g.P[3]; if(P('fu'))await run('fu 收租',()=>MO.skToll(g.P[1],x,3000,P('fu'))); if(P('bi'))await run('bi 付租',()=>MO.skToll(P('bi'),x,3000,g.P[0])); if(P('fei')){g.P[1].items=['home'];P('fei').items=[];await run('fei 付租',()=>MO.skToll(P('fei'),x,3000,g.P[1]));R.push('fei 道具 '+P('fei').items+' / '+g.P[1].items)}
      if(P('hong')){x.own=P('hong').i;x.lv=1;await run('hong 升級',()=>MO.up(P('hong'),x));R.push('lv '+x.lv)} if(P('hai')){const s=g.T.findIndex(t=>t.t==='fa'||t.t==='ch');P('hai').pos=s;delete P('hai').hiL;MO.show=async()=>{};await run('hai 寶箱',()=>MO.land(P('hai')))} if(P('tang')){for(const v of [.01,.7,.99]){delete P('tang').tgL;P('tang').items=[];MO.rnd=()=>v;const c=P('tang').cash;await MO.skRoll(P('tang'),[1,2]);R.push('tang '+v+' '+(P('tang').cash-c)+' '+P('tang').items)}MO.rnd=r0} return R}"""); print('\n'.join('  '+q for q in e)); bad+=[q for q in e if 'ERR' in q]+[q for q in a.err if 'GL Driver' not in q and 'accounts' not in q][:3]; a.close()
print('錯誤',bad[:6]); s=Image.new('RGB',(W*3,H*4))
for i,f in enumerate(F): s.paste(Image.open(f).convert('RGB').resize((W,H)),((i%3)*W,(i//3)*H))
s.save('/tmp/s_ride.jpg',quality=86)
