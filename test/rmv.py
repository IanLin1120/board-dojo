"""線上房間的「私人／公開」：每一種遊戲開房前能選、開好後能改；私人的房號不會出現在送到大廳的任何訊息裡"""
import sys; from net import mk
from PIL import Image
FAKE="""()=>{window.__s=[];window.Room=(code,h)=>{const R={code,up:true,send(o){__s.push(['room',JSON.stringify(o)]);return Promise.resolve(true)},close(){}};setTimeout(()=>h.up(true),30);return R};S.lbOk=3;S.nick='阿房';
LB.up=async()=>{LB.on=true;LB.sv=1;LB.me='ME';LB.D=LB.D||{F:{},B:{},M:{},un:{},out:[],k:[]}};LB.live=()=>true;LB.tx=async(t,o)=>{__s.push([t,JSON.stringify(o)]);return '{}'}}"""
bad=0; I=[]
def ok(n,c,x=''):
    global bad; bad+=not c; print('✓' if c else '✗',n,'' if c else x)
for w,h in ((356,732),(320,640),(732,356)):
    a=mk(w=w,h=h,scale=2 if w<700 else 1); a.ev(FAKE); a.ev("LB.up()"); a.wait(200)
    fit="""()=>{const b=sheets[sheets.length-1].body,R=[...b.querySelectorAll('[data-rmv] button,.rmB .btn,[data-lbs],[data-fri]')];const rm=[...b.querySelectorAll('.rmB .btn')].map(x=>x.getBoundingClientRect());return [R.filter(x=>x.scrollWidth>x.clientWidth+1||x.scrollHeight>x.clientHeight+1).map(x=>x.textContent),rm.every(r=>Math.abs(r.width-rm[0].width)<1&&Math.abs(r.height-rm[0].height)<1),b.scrollWidth<=b.clientWidth+1]}"""
    L=a.ev("[...['go','xq','chess','sg','ot','ck'],...Object.keys(PGS)]") if w==356 else ['go','b2']
    for k in L:
        a.ev("k=>{NET.lobby(k)}",k); a.wait(120); q=a.ev("[...document.querySelectorAll('[data-rmv] .on')].map(x=>x.textContent)")
        a.ev("()=>{const b=[...document.querySelectorAll('[data-a=host]')].pop();b.click()}"); a.pg.wait_for_function('NET.R&&document.querySelector(".rmB")',timeout=9000); a.wait(120); code=a.ev("NET.R&&NET.R.code"); p=a.ev("[!!NET.pub,LB.room()]"); leak=a.ev("c=>__s.filter(x=>x[0]!=='room'&&x[1].includes(c)).length",code)
        good=q==['🔒 私人'] and p==[False,None] and not leak and code
        if k in('go','b2'):
            f1=a.ev(fit); a.shot(f'rv_{k}') ; I.append(f'/tmp/s_rv_{k}.png') if w==356 else 0
            a.ev("()=>document.querySelectorAll('[data-rmv] [data-v=\"1\"]')[0].click()"); a.wait(300); p2=a.ev("[!!NET.pub,(LB.room()||{}).c]"); f2=a.ev(fit)
            if w==356: a.shot(f'rv2_{k}'); I.append(f'/tmp/s_rv2_{k}.png')
            a.ev("()=>document.querySelectorAll('[data-rmv] [data-v=\"0\"]')[0].click()"); a.wait(300); p3=a.ev("[!!NET.pub,LB.room(),JSON.parse(__s.filter(x=>x[0]!=='room').pop()[1]).rm]")
            good=good and p2==[True,code] and p3==[False,None,None] and not f1[0] and f1[1] and f1[2] and not f2[0] and f2[1] and f2[2]
            if not good: print(p2,p3,f1,f2)
        ok(f'{w} {k} 預設私人、可切換',good,[q,p,leak,code]); a.ev("()=>{sheets.slice().forEach(s=>s.close());NET.leave();TN.off()}"); a.wait(260)
    # 大廳進來預設公開；牌桌照選的
    a.ev("NET.lobby('b2',{pub:1})"); a.wait(150); ok('從大廳按開房間預設公開',a.ev("document.querySelector('[data-rmv] .on').textContent")=='🌐 公開'); a.ev("()=>{sheets.slice().forEach(s=>s.close())}"); a.wait(300)
    # 環遊地王：單機設定頁 → 線上對戰
    a.ev("MN.lobby({map:'tw',lap:20,dice:2,veh:'car',bz:28})"); a.wait(300); ok('環遊地王預設私人',a.ev("document.querySelector('[data-rmv] .on').textContent")=='🔒 私人'); f=a.ev(fit)
    if w==356: a.shot('rvm0'); I.append('/tmp/s_rvm0.png')
    a.ev("()=>document.querySelector('[data-mk]').click()"); a.pg.wait_for_function('MN.R&&document.querySelector(".moRc")',timeout=9000); a.wait(200); c=a.ev("MN.code"); ok('環遊地王私人房不外流',a.ev("[MN.pub|0,LB.room()]")==[0,None] and not a.ev("c=>__s.filter(x=>x[0]!=='room'&&x[1].includes(c)).length",c)); f1=a.ev(fit)
    if w==356: a.shot('rvm1'); I.append('/tmp/s_rvm1.png')
    a.ev("()=>document.querySelector('[data-rmv] [data-v=\"1\"]').click()"); a.wait(400); ok('改公開',a.ev("[MN.pub,(LB.room()||{}).c,JSON.parse(__s.filter(x=>x[0]==='room'&&x[1].includes('\"ml\"')).pop()[1]).pb]")==[1,c,1]); f2=a.ev(fit)
    if w==356: a.shot('rvm2'); I.append('/tmp/s_rvm2.png')
    a.ev("()=>document.querySelector('[data-rmv] [data-v=\"0\"]').click()"); a.wait(400); ok('改回私人',a.ev("[MN.pub,LB.room()]")==[0,None]); ok('字都放得下',not f[0] and not f1[0] and not f2[0] and f1[2] and f2[2],[f,f1,f2])
    a.ev("()=>{sheets.slice().forEach(s=>s.close());MN.leave()}"); a.wait(400)
    # 從大廳選環遊地王公開 → 取消 → 自己開：不可以還是公開
    a.ev("MN.pw=1;MO.setup(1)"); a.wait(500); ok('帶過來的選擇看得到',a.ev("document.querySelector('[data-rmv] .on').textContent")=='🌐 公開')
    if w==356: a.shot('rvm3'); I.append('/tmp/s_rvm3.png')
    a.ev("()=>{sheets.slice().forEach(s=>s.close())}"); a.wait(300); a.ev("MN.lobby({map:'tw',lap:20,dice:2,veh:'car',bz:28})"); a.wait(300); ok('取消後重開不會變公開',a.ev("document.querySelector('[data-rmv] .on').textContent")=='🔒 私人')
    print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
c=Image.new('RGB',(len(I)*360,740))
for i,f in enumerate(I): c.paste(Image.open(f).convert('RGB').resize((356,732)),(i*360,0))
c.save('/tmp/s_c.jpg',quality=88); print('問題',bad)
