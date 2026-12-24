"""v3.21 平衡規則：每個新橫幅和動作真的跑一次，金額對、地有過戶、字放得下、不擋按鈕"""
import sys; from vt import VA; from hud import MK
from PIL import Image
bad=0; I=[]
def ok(n,c,x=''):
    global bad; bad+=not c; print('✅' if c else '❌',n,'' if c else x,flush=True)
for w,h in ((356,732),(732,356)):
    a=VA(w,h,scale=1); a.ev("S.voice=false;S.sound=false;S.gnd=false;0"+(";S.ori={mo:'l'};ORI.set(1);0" if w>h else "")); a.ev(MK,['tw',.18,'']); a.wait(3500); a.on(); a.step(600)
    a.ev("()=>{let sd=5;MO.rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;const g=MO.g;g.o.catch=1;g.P.forEach((p,i)=>{p.cash=[400000,9000,120000,90000][i];p.loan=0;p.laps=6});g.T.filter(x=>x.t==='prop').forEach((x,i)=>{x.own=i%5===1?1:i%5<4?[0,0,2,3][i%5]:-1;x.lv=x.own===0?[3,5,2][i%3]:x.own===1?0:x.own>=0?1:0});MO.doomFx=async()=>MO.w(300);MO.draw()}")
    W="MO.g.P.map(p=>MOD.worth(MO.g,p))"
    def run(js,t=9000,shot=None,at=900):
        a.ev("js=>{window.__dn=0;Promise.resolve(eval(js)).then(()=>{__dn=1}).catch(e=>{__dn='x '+(e.stack||e)});0}",js); k=0
        while a.ev("__dn===0") and k<t:
            a.step(100,50); k+=100
            if shot and k==at:
                a.ev("()=>{__T.dr()}"); f=f'/tmp/s_bl{len(I)}.png'; a.pg.screenshot(path=f); I.append(f)
                r=a.ev("()=>{const b=[...document.querySelectorAll('.moBn')].pop();if(!b)return 'no';const r=b.getBoundingClientRect(),c=[...document.querySelectorAll('.moC')].filter(x=>{const q=x.getBoundingClientRect();return Math.min(r.right,q.right)-Math.max(r.left,q.left)>3&&Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top)>3}).length;return [r.left>=0&&r.right<=innerWidth+1&&r.bottom<=innerHeight,b.scrollWidth<=b.clientWidth+1,c]}"); ok(f'{w} {shot} 橫幅放得下',r!='no' and r[0] and r[1] and r[2]==0,r)
        return a.ev("__dn")
    b=a.ev(W); T=b.index(max(b)); P=b.index(min(b)); r=run("MO.relief(MOD.gapQ(MO.g))",9000,'濟貧'); c=a.ev(W); v=round(b[T]/3/100)*100; ok(f'{w} 濟貧：拿到第一名資產三分之一',r==1 and c[P]-b[P]==v and 0<b[T]-c[T]<=v/2+100,[r,b,c,v])
    a.ev("MO.g.P[1].cash=5000"); q=a.ev("()=>{const g=MO.g,q=MOD.gapQ(g),x=g.T.filter(y=>y.own===q.T.i).sort((y,z)=>MOD.value(z)-MOD.value(y))[0];return [x.i,MOD.value(x),q.T.cash,q.T.i,q.P.i]}"); r=run("MO.yield(MOD.gapQ(MO.g))",9000,'讓地'); ok(f'{w} 讓地：最貴的地過戶、補兩成五',r==1 and a.ev("i=>MO.g.T[i].own",q[0])==q[4] and a.ev("i=>MO.g.P[i].cash",q[3])-q[2]==round(q[1]*.25/100)*100,[r,q])
    a.ev("MO.g.P[1].cash=5000;MO.g.T.forEach(x=>{if(x.own===1){x.own=-1;x.lv=0}});const L=MO.g.T.filter(x=>x.t==='prop'&&x.own<0).slice(0,3);L.forEach(x=>{x.own=1;x.lv=1});0"); q=a.ev("()=>{const q=MOD.gapQ(MO.g);return q&&[q.T.i,q.P.i,q.T.cash,q.P.cash]}"); r=run("MO.doom()",20000,'末日送房',1500); z=a.ev("()=>MO.g.P.map(p=>[p.cash,MO.g.T.filter(x=>x.own===p.i&&x.lv>0).length])"); ok(f'{w} 末日：最後一名留兩棟、少 15%；第一名留一棟、少 85%',r==1 and q and z[q[1]][1]==2 and z[q[0]][1]==1 and abs(z[q[0]][0]-q[2]*.15)<60 and abs(z[q[1]][0]-q[3]*.85)<60,[r,q,z])
    a.ev("()=>{const g=MO.g;g.P[0].cash=600000;g.T.filter(x=>x.own===0).forEach(x=>{x.lv=5});MO.draw()}"); u=a.ev(W); r=run("MO.jinx()",30000); ok(f'{w} 惡魔：領先的人好房子變空地、落後的人沒事',r==1 and a.ev("MO.g.log.some(l=>/變成空地/.test(l.t))||MO.g.log.some(l=>/纏上|監獄|醫院|詛咒/.test(l.t))") and a.ev("MO.g.log.some(l=>/放過了/.test(l.t))"),[r,a.ev("MO.g.log.slice(-6).map(l=>l.t)")])
    q=a.ev("()=>{const q=MOD.gapQ(MO.g);return q&&[q.T.i,q.P.i,q.T.cash,q.P.cash]}"); a.ev("MO.g.P.forEach(p=>{p.items=[]})"); r=run("MO.god()",40000); z=a.ev("()=>MO.g.P.map(p=>[p.cash,p.items.length])"); ok(f'{w} 天神：最後一名大獎＋兩張道具，第一名只有一點',r==1 and q and z[q[1]][0]-q[3]>=20000 and z[q[1]][1]==2 and z[q[0]][0]-q[2]==2000 and z[q[0]][1]==0,[r,q,z])
    ok(f'{w} 加蓋級數',a.ev("[0,1,2,3,4,5,6,7,8,12].map(l=>MOD.upCap({laps:l}))")==[0,1,1,2,2,2,3,3,4,4]); ok(f'{w} 強制收購六五折',a.ev("()=>{const x=MO.g.T.find(x=>x.t==='prop');return Math.abs(MOD.forceC(x)/MOD.value(x)-.65)<.02}"))
    print([e[:200] for e in a.err if 'GL Driver' not in e and 'willRead' not in e and 'KHR' not in e][:4]); a.close()
c=Image.new('RGB',(3*356+10,732+356)); [c.paste(Image.open(I[i]).convert('RGB'),(i*359,0)) for i in range(3)]; [c.paste(Image.open(I[3+i]).convert('RGB').resize((356,173)),(i*359,740)) for i in range(3)]; c.save('/tmp/s_c.jpg',quality=92); print('問題',bad)
