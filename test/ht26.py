"""心臟病：直橫式都拍一張「四隻手一起拍下去」，檢查拍牌圈在桌子裡、不壓到名牌、喊數牌不擋臉；手套、牌背、判定範圍"""
import sys; from h import App; from PIL import Image
F=[]; bad=0
def ok(n,c,x=''):
    global bad; bad+=not c; print('OK ' if c else 'BAD',n,x)
for W,H in ((356,732),(732,356),(412,915),(915,412),(820,1180)):
    L='l' if W>H else 'p'; a=App(W,H,scale=2 if W<900 else 1.5)
    a.ev("l=>{S.voice=false;S.sound=false;S.cast=['wu','niu','jie','man'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ori={...(S.ori||{}),ht:l};PT.open('ht',{lv:1})}",L); a.wait(800)
    for i in range(3): a.ev("()=>{const b=[...document.querySelectorAll('.sheet [data-go],.shFoot .btn.pri')].pop();b&&b.click()}"); a.wait(400)
    a.pg.wait_for_function("PT.v&&PT.v.pile>=3&&PT.hs",timeout=30000); a.ev("()=>{PT.tok++;const r=Element.prototype.remove;Element.prototype.remove=function(){if(this.classList.contains('htH'))return;return r.call(this)}}"); a.wait(700)
    r=a.ev("""()=>{const R=e=>e.getBoundingClientRect(),q=R(document.querySelector('.htT')),n=R(document.querySelector('.htN')),L=[...document.querySelectorAll('.t3L')].map(R),X=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>2&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2,B=R(document.querySelector('.ptB'));return {ring:[q.left,q.top,q.width,q.height].map(Math.round),n:[n.left,n.top,n.width,n.height].map(Math.round),ov:L.filter(l=>X(l,n)).length,rn:X(q,n),inn:q.left>=0&&q.right<=innerWidth&&n.bottom<=B.bottom,hR:[...document.querySelectorAll('.htR *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').length}}"""); ok(f'{W}x{H} 喊數牌不壓名牌、不壓圈',not r['ov'] and not r['rn'] and r['inn'] and not r['hR'],r); a.shot(f'ht0{W}'); F.append(f'/tmp/s_ht0{W}.png')
    n4=a.ev("()=>{[1,2,3,0].forEach((p,i)=>PT.hand(p,0,420+i*90));return document.querySelectorAll('.htH .glv').length}"); a.wait(420); a.shot(f'ht1{W}'); F.append(f'/tmp/s_ht1{W}.png'); ok('四隻手都是手套',n4==4,n4)
    # 判定範圍
    z=a.ev("""()=>{const b=document.querySelector('.htT').getBoundingClientRect(),cx=b.left+b.width/2,cy=b.top+b.height/2,T=(x,y)=>{let o=null;const s=PT.htSend,h=PT.hand;PT.htSend=q=>{o=q.bad};PT.hand=()=>{};PT.hs={t0:performance.now(),k:9};PT.down({target:document.querySelector('.ptB'),clientX:x,clientY:y,preventDefault(){}});PT.htSend=s;PT.hand=h;return o};return [T(cx,cy),T(cx+b.width*.46,cy),T(cx,cy-b.height*.46),T(cx+b.width*.62,cy),T(cx+b.width*.44,cy+b.height*.44)]}"""); ok('圈內算拍到、圈外算拍錯',z==[0,0,0,1,1],z)
    print([e[:200] for e in a.err if 'GL Driver' not in e][:3]); a.close()
print('問題',bad); I=[Image.open(f).convert('RGB') for f in F]; c=Image.new('RGB',(2000,1500)); x=0
for i in (0,1,4,5): m=I[i]; m=m.resize((int(m.width*800/m.height),800)); c.paste(m,(x,0)); x+=m.width+6
x=0
for i in (2,3): m=I[i]; m=m.resize((1000,int(m.height*1000/m.width))); c.paste(m,(x,806)); x+=1000
c.save('/tmp/s_c.jpg',quality=90)
