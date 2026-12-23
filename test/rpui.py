"""回放介面和遊玩時並排比較。rpui.py [遊戲,…] [寬x高] [字級] → /tmp/s_c.jpg（左遊玩、右回放）；並檢查重疊、超出、按鈕大小和對齊"""
import sys; from h import App; from PIL import Image
KS=(sys.argv[1] if len(sys.argv)>1 else 'te,mj,b2').split(','); W,H=map(int,(sys.argv[2] if len(sys.argv)>2 else '356x732').split('x')); FS=sys.argv[3] if len(sys.argv)>3 else ''
CHK="""()=>{const e=PT.el,O=[],r=x=>x.getBoundingClientRect(),V=x=>{const q=r(x),c=getComputedStyle(x);return q.width>1&&q.height>1&&c.visibility!=='hidden'&&+c.opacity>.2};const L=[...e.querySelectorAll('.ptH .ic,.ptH .grow,.rpB button,.rpB input,.rpN,.rpE,.ptMe .avI,.ptM .pcs>*,.ptM .mjH,.teH')].filter(V);for(const x of L){const q=r(x);if(q.left<-1||q.right>innerWidth+1||q.top<-1||q.bottom>innerHeight+1)O.push('超出 '+x.className+' '+[q.left,q.top,q.right,q.bottom].map(Math.round))}for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(a.contains(b)||b.contains(a))continue;const p=r(a),q=r(b),w=Math.min(p.right,q.right)-Math.max(p.left,q.left),h=Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top);if(w>2&&h>2)O.push('重疊 '+(a.className||a.dataset.x)+'×'+(b.className||b.dataset.x)+' '+Math.round(w)+'×'+Math.round(h))}const B=[...e.querySelectorAll('.rpB button')].filter(V).map(x=>{const q=r(x);return [x.dataset.x,Math.round(q.width),Math.round(q.height),Math.round(q.top),Math.round(q.left)].join(' ')});return {O,B,pt:r(e).top,m:[...e.querySelectorAll('.ptH,.ptF,.ptM,.rpB')].map(x=>x.className+' '+Math.round(r(x).top)+'~'+Math.round(r(x).bottom))}}"""
F=[]; a=App(W,H,scale=2); a.ev("(()=>{S.voice=false;S.sound=false;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ptSp='fast'})()")
if FS: a.ev("f=>{document.documentElement.style.fontSize=f}",FS)
def go(k,p):
    a.ev("k=>{const T=TB[k];PT.open(k,{o:T.opts?PT.optDef(k):undefined,resume:null})}",k); a.wait(5200); f=f'/tmp/s_rp_{k}_a.png'; a.pg.screenshot(path=f); F.append(f)
    a.ev("async()=>{CLK.afk&&CLK.afk(true)}"); a.wait(p); a.ev("()=>{window.__c=REC.cur?JSON.parse(JSON.stringify(REC.cur)):null;PT.close()}"); a.wait(500)
    print(k,'格數',a.ev("()=>__c&&__c.F.length")); a.ev("()=>{RP.open(__c,Math.min(5,__c.F.length-1))}"); a.wait(3500); r=a.ev(CHK); print('  ',r['m'],r['pt']); print('  ',r['B']); [print('   ⚠',x) for x in r['O']]
    f=f'/tmp/s_rp_{k}_b.png'; a.pg.screenshot(path=f); F.append(f); a.ev("()=>PT.close()"); a.wait(400)
for k in KS: go(k,5000)
print([e[:200] for e in a.err if 'GL Driver' not in e][:5]); a.close()
w=300 if W<H else 600; h=int(w*H/W); cl=8 if W<H else 2; c=Image.new('RGB',(w*min(cl,len(F)),h*((len(F)+cl-1)//cl)))
for i,f in enumerate(F): c.paste(Image.open(f).convert('RGB').resize((w,h)),(i%cl*w,i//cl*h))
c.save('/tmp/s_c.jpg',quality=88)
