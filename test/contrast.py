"""每個畫面的按鈕文字和底色對比：太接近就看不清楚（亮色、深色主題都檢查）"""
import sys; from h import App
import re; src=open('a6.py',encoding='utf-8').read(); ns={'sys':type('x',(),{'argv':['a']})}; i=src.index('BG='); j=src.index('if ONLY'); exec(src[i:j],ns); ST=ns['ST']
ST=[('首頁',"sheets.slice().forEach(x=>x.close());showTab('Home')",700),('設定',"showTab('Set')",700),('教學',"setGame('xq');showTab('Learn')",900),('殘局',"showTab('Pz')",900),('實戰',"showTab('Play')",900),('環遊地王設定',"MO.setup()",900),('角色',"sheets.slice().forEach(x=>x.close());Cast.pick()",900)]+ST
J=r"""(()=>{const P=s=>{const m=s.match(/rgba?\([^)]+\)|color\(srgb[^)]+\)/g)||[];return m.map(x=>{const n=x.match(/[\d.]+/g).map(Number);if(x.startsWith('color'))return[n[0]*255,n[1]*255,n[2]*255,n[3]??1];return[n[0],n[1],n[2],n[3]??1]})},L=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]},o=[];
document.querySelectorAll('button,.btn,.ptG,.t3L,small,b,.lbl,h2,h3').forEach(e=>{const t=[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim().replace(/\p{Extended_Pictographic}|\uFE0F/gu,'').trim();if(!t)return;const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(!r.width||r.bottom<0||r.top>innerHeight||r.right<0||r.left>innerWidth||c.visibility==='hidden'||e.disabled||e.closest(':disabled'))return;let op=1;for(let p=e;p;p=p.parentElement)op*=+getComputedStyle(p).opacity;if(op<.6)return;const top=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(!top||!(e.contains(top)||top.contains(e)))return;const fg=P(c.color)[0];if(!fg||c.webkitTextFillColor!==c.color)return;let bg=null,st=[];for(let p=e;p;p=p.parentElement){const s=getComputedStyle(p);let q=P(s.backgroundImage);if(s.backgroundImage.includes('url('))return;if(q.length){q=q.filter(x=>x[3]>.6);if(q.length){bg=q[0].map((_,i)=>q.reduce((a,x)=>a+x[i],0)/q.length);break}}const b=P(s.backgroundColor)[0];if(b&&b[3]>.85){bg=b;break}if(b&&b[3]>0)st.push(b)}if(!bg)return;for(const b of st.reverse())bg=bg.map((v,i)=>i<3?v*(1-b[3])+b[i]*b[3]:1);const f=fg.map((v,i)=>i<3?v*fg[3]+bg[i]*(1-fg[3]):1),a=L(f),b=L(bg),k=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(k<2.4)o.push(k.toFixed(1)+' '+(e.className||e.tagName)+' <'+(e.parentElement.className||'')+'> '+t.slice(0,12)+' '+c.color)});return [...new Set(o)]})()"""
for th in (sys.argv[1].split(',') if len(sys.argv)>1 else ['light','dark']):
    a=App(412,892,scale=1); a.ev("t=>{S.voice=false;S.nxSec='0';S.theme=t;typeof applyTheme==='function'&&applyTheme()}",th); seen={}
    print(th,a.ev("document.documentElement.dataset.theme||document.documentElement.className||getComputedStyle(document.body).backgroundColor"))
    for n,j,t in ST:
        try: a.ev(j+";0"); a.wait(t); n=='派對 te' and [a.wait(500) for _ in range(30) if not a.ev("!!document.querySelector('.teS button')")]; L=a.ev(J)
        except Exception as e: L=['!! '+str(e)[:100]]
        for x in L: seen.setdefault(x,[]).append(n)
        if th=='dark': a.shot('dk_'+n.replace(' ','_'))
    for k,v in seen.items(): print(' ',k,'@',v[:3])
    print(' 錯誤',[x for x in a.err if 'GL Driver' not in x][:3],flush=True); a.close()
