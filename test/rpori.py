"""回放中切換直式／橫式：每個牌桌都打一小局、開回放、從「⋯」選單按切換，直橫各拍一張並檢查按鈕有沒有超出畫面"""
import sys
from h import App; from PIL import Image
ks=(sys.argv[1] if len(sys.argv)>1 else 'b2,mj,te,ht,xm,lb,bj').split(','); F=[]
for k in ks:
    a=App(356,732,scale=1.5); a.ev("S.voice=false;S.sound=false;S.ptSp='fast';0")
    a.ev("S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));0"); a.ev("k=>{const T=TB[k];PT.open(k,{o:T.opts?PT.optDef(k):undefined,resume:null})}",k); a.wait(5000); a.ev("()=>{CLK.afk(true)}"); a.wait(6000)
    a.ev("()=>{window.__c=REC.cur?JSON.parse(JSON.stringify(REC.cur)):null;PT.close()}"); a.wait(500); r=a.ev("[__c.k,__c.F.length]"); a.ev("()=>{RP.open(__c)}"); a.wait(2500)
    out=[]
    for w,h in ((732,356),(356,732)):
        b0=a.ev("ORI.of(PT.k)"); a.ev("()=>document.querySelector('.ptMoreB').click()"); a.wait(400); n=a.ev("()=>{const b=document.querySelector('.ptMore [data-x=ori]');if(!b)return 0;b.click();return 1}"); a.wait(300); b1=a.ev("[ORI.of(PT.k),ORI.m,!!PT.rp]")
        a.pg.set_viewport_size({'width':w,'height':h}); a.wait(1600)
        o=a.ev("""()=>{const W=innerWidth,H=innerHeight,bad=[];PT.el.querySelectorAll('button,.rpB,.ptM').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||e.closest('[hidden]')||getComputedStyle(e).visibility==='hidden')return;if(r.left<-1||r.top<-1||r.right>W+1||r.bottom>H+1)bad.push((e.dataset.x||e.className)+JSON.stringify([r.left,r.top,r.right,r.bottom].map(Math.round)))});return [PT.el.classList.contains('land'),bad.slice(0,4)]}""")
        out.append((n,b0,b1,o)); f=f'/tmp/rpo_{k}{w}.png'; a.pg.screenshot(path=f); F.append(f)
    print(k,r,out,[e[:140] for e in a.err if 'GL Driver' not in e][:2],flush=True); a.close()
ims=[Image.open(f).convert('RGB') for f in F]; H=330; ims=[m.resize((int(m.width*H/m.height),H)) for m in ims]
W=max(sum(m.width for m in ims[i:i+4]) for i in range(0,len(ims),4)); c=Image.new('RGB',(W,H*((len(ims)+3)//4)))
for i in range(0,len(ims),4):
    x=0
    for m in ims[i:i+4]: c.paste(m,(x,i//4*H)); x+=m.width
c.save('/tmp/s_rpo.jpg',quality=85)
