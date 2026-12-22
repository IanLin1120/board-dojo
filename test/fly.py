"""橫幅、對話、飄字、機會命運卡：定住不消失，檢查有沒有疊在一起、跑出畫面、對不對稱（直 356×732、橫 732×356）"""
import sys; from h import App; from hud import MK, AU
from PIL import Image
L=[]
for w,h in ((356,732),(732,356)):
    a=App(w,h,scale=2); a.ev(MK,['tw',.25,'']); a.wait(5000)
    a.ev("(()=>{const r=Element.prototype.remove;Element.prototype.remove=function(){if(/^(moF|moSay|moBn)\\b/.test(this.className))return;return r.call(this)};const s=document.createElement('style');s.textContent='.moF,.moSay,.moBn{animation:none!important;opacity:1!important}';document.head.append(s);const g=MO.g;g.turn=0;MO.focus(0);MO.rq=null;MO.draw()})()"); a.wait(2500)
    for k,js in (('說話',"MO.bubble(0,'齁唷，我好笨喔！');MO.bubble(3,'哈哈，謝謝你的過路費啦，再來喔')"),('橫幅',"document.querySelectorAll('.moSay').forEach(x=>x.style.display='');MO.banner('🏠 未來美術館（一棟）是柴柴的地・連 2 塊 ×1.7<br>過路費 <b>$5,810</b>',9e5);MO.banner('🎲 兩顆一樣的點數，再擲一次！',9e5)"),('飄字',"MO.float(0,'-$125,810','dn');MO.float(0,'+$12,000','up');MO.skFx(MO.g.P[0]);MO.float(2,'+$3,000','up')")):
        a.ev("(()=>{"+js+"})()"); a.wait(400); r=a.ev(AU); c=a.ev("(()=>{const A=MO.area(),land=MO.el.classList.contains('land'),m=land?(A[0]+A[1])/2:MO.el.clientWidth/2;return [...MO.el.querySelectorAll('.moBn')].map(e=>{const r=e.getBoundingClientRect();return Math.round((r.left+r.right)/2-m)})})()")
        print(w,h,k,{x:v[:8] for x,v in r.items() if v},'橫幅偏離中心',c)
    f=f'/tmp/fly_{w}.png'; a.pg.screenshot(path=f); L.append(Image.open(f).convert('RGB')); print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
S=Image.new('RGB',(sum(i.width for i in L),max(i.height for i in L))); x=0
for i in L: S.paste(i,(x,0)); x+=i.width
S.save('/tmp/fly.png')
