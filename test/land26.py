"""環遊地王橫式版面：各種手機尺寸 × 各種狀態。land26.py [尺寸清單] [狀態] ；檢查重疊、出界、字被切掉、同一排高度"""
import sys; from h import App
from hud import MK
AU="""()=>{const e=MO.el,vis=x=>{const r=x.getBoundingClientRect(),c=getComputedStyle(x);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&+c.opacity>.2},V=[...e.querySelectorAll('.moC,.moT,.moH>button,.moZ .ic,.moB,.moBn,.moSay,.moDkL .moDk')].filter(vis),R=[],n=x=>x.className.toString().split(' ').slice(0,2).join('.')+(x.dataset.m?'['+x.dataset.m+']':'');for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++){const a=V[i],b=V[j];if(a.contains(b)||b.contains(a))continue;const r=a.getBoundingClientRect(),t=b.getBoundingClientRect(),x=Math.min(r.right,t.right)-Math.max(r.left,t.left),y=Math.min(r.bottom,t.bottom)-Math.max(r.top,t.top);if(x>1&&y>1)R.push(n(a)+' × '+n(b)+` ${x.toFixed(0)}×${y.toFixed(0)}`)}
const T=[...e.querySelectorAll('.moN b,.moN em,.moN>small,.moK i,.moT b,.moT small,.moT,.moB button,.moB .na,.moSl,.moHint,.moMs,.moPa,.moDk,.moW')].filter(vis).filter(x=>x.scrollWidth>x.clientWidth+1||x.scrollHeight>x.clientHeight+3).map(x=>n(x)+':'+x.textContent.trim().slice(0,12)+` ${x.clientWidth}/${x.scrollWidth} ${x.clientHeight}/${x.scrollHeight}`);
/* 子元素跑出自己的框 */const K=[...e.querySelectorAll('.moC,.moB,.moNs>*,.moPar button,.moDc button,.moSl,.moT,.moMs,.moPa')].filter(vis).flatMap(p=>{const r=p.getBoundingClientRect();return[...p.querySelectorAll('b,i,em,small,span,img,svg')].filter(vis).filter(c=>{const q=c.getBoundingClientRect();return q.left<r.left-1.5||q.right>r.right+1.5||q.top<r.top-1.5||q.bottom>r.bottom+1.5}).map(c=>n(p)+' ⊅ '+c.tagName+':'+c.textContent.trim().slice(0,8))}).slice(0,6);
const O=V.filter(x=>{const r=x.getBoundingClientRect();return r.left<-1||r.top<-1||r.right>innerWidth+1||r.bottom>innerHeight+1}).map(n);
const H=[['.moIt3>*'],['.moPar button','.moDc'],['.moNs>*'],['.moGR>*'],['.moH>button','.moZ .ic'],['.moC']].map(L=>[L[0],...new Set(L.flatMap(s=>[...e.querySelectorAll(s)]).filter(vis).map(x=>+x.getBoundingClientRect().height.toFixed(1)))]).filter(a=>a.length>2);return{疊:R,切:T,跑出:K,出界:O,高度不一:H}}"""
ST={'w':"MO.rq=null;MO.draw()",
't':"(()=>{const g=MO.g;g.turn=0;MO.focus(0);MO.rq={p:g.P[0],aim:7,st:'idle',res(){}};MO.draw()})()",
'z':"(()=>{MO.rq.aim=0;MO.draw()})()",
'1':"(()=>{MO.rq.nd=1;MO.rq.aim=3;MO.draw()})()",
'k':"(()=>{MO.rq.nd=2;MO.rq.aim=-1;MO.g.P[0].dk=2;MO.draw()})()",
'g':"(()=>{MO.g.P[0].dk=0;MO.rq.aim=8;MO.draw();MO.roll()})()",
'b':"(()=>{MO.rq={p:MO.g.P[0],aim:7,st:'idle',res(){}};MO.sp=()=>1;MO.draw();MO.banner('🏠 未來美術館（一棟）是柴柴的地・連 2 塊 ×1.7<br>過路費 <b>$5,810</b>',9000);MO.bubble(0,'齁唷，我好笨喔！');MO.bubble(1,'哈哈，謝謝你的過路費啦');MO.bubble(3,'今天手氣不錯，等一下就換我買地了');MO.float(0,'-$5,810','dn')})()",
'c':"(()=>{document.querySelectorAll('.moSay,.moBn').forEach(x=>x.remove());MO.rq=null;MO.draw();MO.show('fa',{n:'你的城市舉辦慶典，自選一塊地過路費兩倍三回合',g:1});1})()",
'm':"(()=>{document.querySelectorAll('.moCard').forEach(x=>x.remove());MO.menu(true)})()",
'a':"(()=>{MO.menu(false);MO.rq={p:MO.g.P[0],aim:7,st:'idle',res(){}};MO.draw();MO.view='a'})()"}
if __name__=='__main__':
  LS=sys.argv[4] if len(sys.argv)>4 else ''; Z=eval(sys.argv[1]) if len(sys.argv)>1 else [(732,356)]; S=sys.argv[2] if len(sys.argv)>2 else 'wtz1kgbcma'; INS=sys.argv[3] if len(sys.argv)>3 else ''
  for w,h in Z:
    a=App(w,h,scale=2 if w<1000 else 1); a.ev(MK,['tw',.2,'']); a.wait(6000)
    if INS: a.ev(f"document.documentElement.style.setProperty('--sal','{INS}px');window.dispatchEvent(new Event('resize'))")
    if LS: a.ev("x=>{const s=document.createElement('style');s.textContent=`#mo7,#mo7 *{letter-spacing:${x}em!important}`;document.head.append(s)}",LS); a.ev("(()=>{const g=MO.g;g.nn=['阿里山神木爺爺','Alexander','小美麗人生','孫悟空大聖'];g.P[0].cash=12345600;g.P[2].cash=9876540;g.P[0].items=['builder','rob','free'];g.pot=1234500;g.P.forEach(p=>p.laps=18)})()")
    a.ev("MO.msNew();MO.g.P[3].fx.freeze=1;MO.g.P[1].hd=1;MO.draw();1"); print(w,h,'1u=',a.ev("(()=>{const d=document.createElement('i');d.style.cssText='position:absolute;width:var(--u)';MO.el.append(d);const w=d.offsetWidth;d.remove();return w})()"),'地圖',a.ev("MO.area().map(Math.round)"))
    for s in S:
        a.ev(ST[s]+';1'); a.wait(2600 if s in 'a' else 700 if s=='b' else 1300)
        r=a.ev(AU); a.pg.screenshot(path=f'/tmp/l26_{w}_{s}.png'); print(' ',s,{k:v[:5] for k,v in r.items() if v} or 'OK')
    print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
