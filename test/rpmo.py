"""環遊地王回放中切換直式／橫式：打一小段、開回放，從「⋯」按切換，看方向有沒有改、回放還在不在跑"""
from h import App; from PIL import Image
a=App(356,732,scale=1.5); a.ev("IDB.del('kv','mo:save');S.voice=false;S.sound=false;S.moSp='fast';0"); a.ev("()=>{MO.start({map:'tw',lap:10,dice:2,np:4,lv:3,catch:1,bz:28,sh:''});0}"); a.wait(4500)
for i in range(40):
    a.ev("()=>{MO.afk=1;if(MO.rq){const q=MO.rq;MO.rq=null;q.res({aim:0,acc:0})}}"); a.wait(700)
    if a.ev("MO.g.dec.length")>=8: break
r=a.ev("()=>{const g=MO.g;window.__r={g0:g.g0,dec:g.dec.slice(),d:g.dec.slice()};return [g.dec.length,!!g.g0]}"); print('紀錄',r)
a.ev("()=>{const r=MO.lastRec&&MO.lastRec.g0?MO.lastRec:Object.assign({},__r);MO.afk=0;MO.close();MO.replay(r);0}"); a.wait(4000); F=[]
for w,h in ((732,356),(356,732)):
    a.ev("()=>{sheets.slice().forEach(x=>x===MO.me||x.close());document.querySelector('.moMoreB').click()}"); a.wait(500); n=a.ev("()=>{const b=[...document.querySelectorAll('[data-m=ori]')].find(e=>e.offsetWidth);if(!b)return 0;b.click();return 1}"); a.wait(500); print(n,a.ev("[ORI.of('mo'),ORI.m,!!MO.rp,MO.g&&MO.g.dec.length]")); a.pg.set_viewport_size({'width':w,'height':h}); a.wait(2500); f=f'/tmp/rpmo{w}.png'; a.pg.screenshot(path=f); F.append(f); print(a.ev("[MO.el.classList.contains('land'),!!MO.rp]"))
print([e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close()
c=Image.new('RGB',(1100,732)); c.paste(Image.open(F[0]).convert('RGB').resize((732,356)),(0,0)); c.paste(Image.open(F[1]).convert('RGB').resize((356,732)),(740,0)); c.save('/tmp/s_rpmo.jpg')
