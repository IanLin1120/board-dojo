"""圍棋圖譜（v3.43）：每一張圖都打得開、著手合法、編號和說明對得上，背圖譜走得完，返回鍵和按鈕正常。用法：jo43.py [寬 高]"""
import sys; A=[int(x) for x in sys.argv[1:3]]; sys.argv=sys.argv[:1]
from h import App
from ovf42 import OV
W,H=(A+[412,892])[:2] if len(A)==2 else (412,892); a=App(W,H,scale=1); F=[]; N=0
def ok(t,c,x=''):
    global N; N+=1
    if not c: F.append(t); print('❌',t,str(x)[:260],flush=True)
a.ev("()=>{S.sound=false;S.voice=false;S.lbOk=3;S.nick='x';S.joOk={};setGame('go');showTab('Learn');LN.mode='jo';LN.render();0}"); a.wait(700)
import os
if os.environ.get('WIDE'): a.ev("s=>{const e=document.createElement('style');e.textContent='body *{letter-spacing:.15em!important}';document.head.append(e)}")   # 模擬手機上比較寬的字型
R=a.ev(r"""()=>{const o=[],X='ABCDEFGHJKLMNOPQRST',id=new Set();for(const j of JOSEKI.concat(FUSEKI)){if(id.has(j.id))o.push(j.id+' 代號重複');id.add(j.id);if(j.k!=='fu'&&!JKS.some(k=>k[0]===j.k))o.push(j.id+' 分類不對');for(const d of j.D){const g=JGO.of(d),s=St.make('go',{n:19,b:g.b,w:g.w,stm:d.T==='B'?1:2}),t=j.id+'／'+d.t;g.Q.forEach((x,i)=>{if(St.turn(s)+1!==x.c)o.push(t+' 第'+(i+1)+'手顏色不對');if(!St.legal(s,x.m))o.push(t+' 第'+(i+1)+'手 '+x.m+' 不能下');St.play(s,x.m)});for(const k in d.c)if(+k>g.Q.length)o.push(t+' 說明 '+k+' 超過手數');if(!d.b||!d.w)o.push(t+' 沒寫得失');if(g.v)g.Q.forEach((x,i)=>{const p=X.indexOf(x.m[0]),q=19-+x.m.slice(1);if(!x.off&&(p<g.v[0]||p>g.v[2]||q<g.v[1]||q>g.v[3]))o.push(t+' 第'+(i+1)+'手看不到');});const v=JGO.ov(j,d);if(!v)o.push(t+' 沒有形勢');else if(v.o&&v.o.length!==361)o.push(t+' 地盤長度不對')}}return [o,JOSEKI.length,FUSEKI.length,JOSEKI.concat(FUSEKI).reduce((a,j)=>a+j.D.length,0)]}"""); print('定石',R[1],'開局',R[2],'圖',R[3]); ok('資料正確',not R[0],R[0][:12])
for c in ('corner','side','moyo','ten'):
    a.ev(f"()=>{{$('[data-jc={c}]').click();0}}"); a.wait(350); n=a.ev("()=>[$$('.jdK').length,$$('.jdK').every(b=>Math.abs(b.offsetWidth-$$('.jdK')[0].offsetWidth)<1),$$('[data-th]').filter(c=>c.dataset.ok==='1').length]"); ok(f'{c} 有卡片、一樣寬、縮圖有畫',n[0]>4 and n[1] and n[2]>1,n); r=a.ev(OV); ok(f'{c} 文字沒超出',not r,r)
# 每一張圖都打開一次：三種模式、每一手都走過
E=a.ev("""async()=>{const o=[];for(const j of JOSEKI.concat(FUSEKI)){LN.mode=j.k==='fu'?'fu':'jo';for(const d of j.D){JO.open(j.id,d.i);if(!$('#joB canvas').width)o.push(j.id+d.i+' 棋盤沒畫');JO.mode('end');JO.mode('step',0);let n=0;while(JO.step(1))n++;if(n!==JO.n())o.push(j.id+d.i+' 走不完 '+n);if(!$('.jdS [data-jb="+"]').disabled)o.push(j.id+' 最後一手還能按');JO.mode('pic');const w=$('#lnBody').scrollWidth-$('#lnBody').clientWidth;if(w>1)o.push(j.id+d.i+' 橫向超出 '+w);await new Promise(r=>setTimeout(r,12))}}return o}"""); ok('每張圖都走得完',not E,E[:10])
bad=[]
for i in a.ev("()=>JOSEKI.concat(FUSEKI).map(j=>j.id)"):
    a.ev(f"()=>{{LN.mode=JO.find('{i}').k==='fu'?'fu':'jo';JO.open('{i}');0}}"); a.wait(60); r=a.ev(OV)
    if r: bad.append((i,r[:2]))
ok('內頁文字沒超出',not bad,bad[:6])
# 點說明跳到那一手、點棋盤往前走、變化圖切換、返回鍵
a.ev("()=>{LN.mode='jo';JO.cat='corner';JO.open('33dbl');0}"); a.wait(300); a.ev("()=>{$$('[data-jn]')[1].click();0}"); a.wait(200); ok('點說明就走到那一手',a.ev("()=>JO.cur.md==='step'&&JO.cur.i===+$$('[data-jn]')[1].dataset.jn&&$$('[data-jn]')[1].classList.contains('on')"))
i=a.ev("JO.cur.i"); bx=a.ev("()=>{const r=$('#joB canvas').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}"); a.pg.mouse.click(*bx); a.wait(250); ok('點棋盤走下一手',a.ev("JO.cur.i")==i+1,(i,a.ev("JO.cur.i")))
a.ev("()=>{$$('[data-jd]')[1].click();0}"); a.wait(300); ok('換變化圖',a.ev("()=>JO.cur.k===1&&JO.cur.md==='pic'&&$$('[data-jd]')[1].classList.contains('on')"))
a.ev("()=>{JO.mode('step',0);$('[data-jb=play]').click();0}"); a.wait(3100); n=a.ev("JO.cur.i"); ok('自動播放會往前',n>=3,n); a.ev("()=>{$('[data-jb=play]').click();0}"); m=a.ev("JO.cur.i"); a.wait(1500); ok('再按就停',a.ev("JO.cur.i")==m)
ok('返回鍵回列表',a.ev("()=>{const r=__back();return r&&!JO.cur&&!!$('.jdG')&&curTab==='Learn'}"))
# 背圖譜：先錯兩次會提示，照走會完成；脫先的圖要按「脫先」
a.ev("()=>{JO.open('t_app');JO.quiz();0}"); a.wait(700)
r=a.ev("""async()=>{const w=t=>new Promise(r=>setTimeout(r,t)),B=sheets[sheets.length-1].body,q=JGO.of(JO.d()).Q;let txt='';const cv=$('.tb canvas',B);return [!!cv,$('[data-t]',B).style.display!=='none',$('.jdQ b',B).textContent]}"""); ok('背圖譜打得開',r[0] and r[1],r)
a.ev("()=>{sheets.slice().forEach(s=>s.close());0}"); a.wait(400)
# 真的用手指走完一次「小飛掛・小飛應」，全對會打勾
def geo(): return a.ev("""()=>{const c=$('.tb canvas',sheets[sheets.length-1].body),r=c.getBoundingClientRect(),v=JGO.of(JO.d()).v,L=x=>x-2<=3?0:x-2,H=x=>x+2>=15?18:x+2,z=[L(v[0]),L(v[1]),H(v[2]),H(v[3])],p=.62+(S.coord?.55:0)*.75,k=r.width/(z[2]-z[0]+p*2);return [r.left,r.top,k,p,z]}""")
def tap(m):
    x0,y0,k,p,z=geo(); X=x0+(p+'ABCDEFGHJKLMNOPQRST'.index(m[0])-z[0])*k; Y=y0+(p+19-int(m[1:])-z[1])*k
    for _ in (1,2): a.pg.mouse.click(X,Y); a.wait(160)
a.ev("()=>{S.joOk={};JO.open('kkei',0);JO.quiz();0}"); a.wait(700); tap('K10'); ok('走錯會說',a.ev("()=>/不是這裡/.test($('.rs',sheets[sheets.length-1].body).textContent)")); a.ev("()=>{sheets.slice().forEach(s=>s.close());0}"); a.wait(400); a.ev("()=>{JO.quiz();0}"); a.wait(700)
for m in a.ev("()=>JGO.of(JO.d()).Q.map(x=>x.m)"): tap(m); a.wait(120)
ok('全部走對會打勾',a.ev("()=>!!S.joOk.kkei&&/記住了/.test($('.rs',sheets[sheets.length-1].body).textContent)"),a.ev("()=>$('.jdQ',sheets[sheets.length-1].body).textContent")); a.ev("()=>{sheets.slice().forEach(s=>s.close());0}"); a.wait(400)
# 和 AI 下：從這個局面開始
a.ev("()=>{JO.open('kkei');$('[data-jb=vs]').click();0}"); a.wait(1500); ok('和 AI 下：帶著定石的局面',a.ev("()=>curTab==='Play'&&St.pos(PL.st.go.s).c.filter(x=>x===1||x===2).length===9"),a.ev("curTab"))
# 開局、術語
a.ev("()=>{showTab('Learn');JO.cur=null;LN.mode='fu';LN.render();0}"); a.wait(500); r=a.ev(OV); ok('開局頁文字沒超出',not r,r); a.ev("()=>{LN.mode='tm';LN.render();0}"); a.wait(500); r=a.ev(OV); ok('術語頁文字沒超出',not r,r)
r=a.ev("""()=>{const o=[];GOTERM.forEach(g=>g[1].forEach(t=>{try{const r=TM.dr(t),v=r[1].view,b=r[0].b;for(let i=0;i<361;i++)if(b[i]){const x=i%19,y=i/19|0;if(x<v[0]||x>v[2]||y<v[1]||y>v[3])o.push(t[0]+' 有子看不到')}}catch(e){o.push(t[0]+' '+e.message)}}));return [o,GOTERM.reduce((a,g)=>a+g[1].length,0)]}"""); print('術語',r[1]); ok('術語圖都畫得出來',not r[0],r[0]); a.ev("()=>{$('[data-tm]').click();0}"); a.wait(500); a.ev("()=>{$('[data-a=\"+\"]',sheets[0].foot).click();0}"); a.wait(200); ok('術語可以看下一個',a.ev("$('.tmB>b').textContent")=='立'); ok('沒有錯誤',not a.err,a.err[:3]); a.close(); print(f'{N-len(F)} / {N}','問題',len(F))
