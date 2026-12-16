"""v1.8.1：離線 Gemini 不會重複下載、不閃爍；設定按鈕等寬置中。python3 test/b19.py"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✓' if v else '✗',n,'' if v else x)
# 重現影片：要求下載馬上回「完成」，但狀態一直是「下載中」
FAKE="""(ST,askOK)=>{window.__s=ST;window.__dn=0;window.__to=0;const t0=toast;Object.assign(NB,{nanoStatus(){setTimeout(()=>NANO.on({t:'st',s:__s,n:''}),30)},nanoDown(){__dn++;setTimeout(()=>NANO.on({t:'dl',ok:1}),40)},nanoAsk(id){window.__ak=(window.__ak||0)+1;setTimeout(()=>NANO.on(askOK?{t:'re',id,x:'好'}:{t:'re',id,e:'[8] not ready'}),60)}});const T=$('#toast');window.__tl=[];new MutationObserver(()=>__tl.push(T.textContent)).observe(T,{childList:true,characterData:true,subtree:true});window.__rb=0;showTab('Set');const b=$('#nanoC').parentNode;new MutationObserver(L=>L.forEach(m=>{if([...m.addedNodes].some(n=>n.id==='nanoC'))__rb++})).observe(b,{childList:true});NANO.s=-2;NANO.chk()}"""
a=App(412,892); a.ev("()=>{localStorage.removeItem('bd.nanoOK')}"); a.ev("([s,k])=>("+FAKE+")(s,k)",[2,False]); a.wait(6000)
r=a.ev("[__dn,__tl.length,__rb,NANO.s,$('#nanoC').offsetHeight]"); ok('只要求下載一次',r[0]==1,r); ok('沒有一直跳提示',r[1]<=1,r); ok('卡片沒有一直重畫',r[2]<=3,r); h=r[4]
a.ev("$('#nanoC').scrollIntoView({block:'center'})"); a.wait(300); a.shot('nan1'); H=[]
for _ in range(12): a.wait(1000); H.append(a.ev("$('#nanoC').offsetHeight"))
ok('高度固定',len(set(H))==1,H); ok('狀態沒變也不會再下載',a.ev("__dn")==1); a.ev("NANO.fn=Date.now()-4*60000;NANO.ui()"); a.wait(200); a.shot('nan2'); a.ev("()=>{window.__s=3;NANO.chk()}"); a.wait(400); ok('狀態好了就變可以使用',a.ev("NANO.s")==3 and a.ev("$('#nanoC').innerText.includes('可以使用')")); ok('只提示一次',len([x for x in a.ev("__tl") if '可以使用' in x])==1,a.ev("__tl")); a.close()
a=App(412,892); a.ev("([s,k])=>("+FAKE+")(s,k)",[2,True]); a.wait(1500); ok('狀態沒更新但問得到答案，也算可以用',a.ev("NANO.s")==3 and a.ev("__dn")<=1); a.ev("NANO.chk()"); a.wait(300); ok('之後不會被打回下載中',a.ev("NANO.s")==3); a.close()
# 真的在下載
a=App(412,892); a.ev("()=>{Object.assign(NB,{nanoStatus(){},nanoDown(){},nanoAsk(){}});showTab('Set');NANO.on({t:'st',s:1});NANO.get();NANO.on({t:'dl',d:0,n:2e9})}"); h0=a.ev("$('#nanoC').offsetHeight"); H=[]
for i in range(8): a.ev("i=>NANO.on({t:'hb',rx:1e9+i*(i<4?2e7:1e8)})",i); a.ev("i=>{if(i>4)NANO.b.t=Date.now()-40000}",i); a.wait(300); H.append(a.ev("$('#nanoC').offsetHeight"))
ok('下載中高度不變',set(H)=={h0},(h0,H)); a.close()
CHK="""()=>{const L=[];$$('.seg').filter(g=>g.offsetWidth).forEach(g=>{const B=$$('button',g).map(b=>{const r=document.createRange();r.selectNodeContents(b);const t=r.getBoundingClientRect(),q=b.getBoundingClientRect(),c=getComputedStyle(b);return {w:q.width,y:q.top,d:t.left+t.width/2-q.left-q.width/2,p:Math.min(t.left-q.left,q.right-t.right),b:['Top','Right','Bottom','Left'].every(k=>parseFloat(c['border'+k+'Width'])>0),x:b.textContent}}),n=JSON.stringify(g.dataset)+B.map(x=>x.x).join('|');const R={};B.forEach(x=>(R[Math.round(x.y)]=R[Math.round(x.y)]||[]).push(x.w));if(Object.values(R).some(a=>Math.max(...a)-Math.min(...a)>1.5))L.push('不等寬 '+n);B.forEach(x=>{if(Math.abs(x.d)>1.5)L.push('沒置中 '+x.x+' '+n);if(x.p<3)L.push('太擠 '+x.x+' '+x.p.toFixed(1)+' '+n);if(!x.b)L.push('少框線 '+x.x+' '+n)})});return [L,$$('.seg').filter(g=>g.offsetWidth).length]}"""
X="()=>{sheets.slice().forEach(x=>x.close());if(PT.el)PT.close();"
ST=[('設定',"showTab('Set')")]+[(f'{g} 新局',f"setGame('{g}');showTab('Play');"+("PL.setup()" if g!='mj' else '')) for g in ('go','xq','chess','mj')]+[('殘局',"setGame('go');showTab('Pz')"),('教學',"showTab('Learn')")]+[(f'{k} 玩法',f"S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));S.ptO={{gm:{{gr:'cus',t3:1,t4:1,ol:2,bl:0,fb:0,op:'free',sz:15}}}};PT.open('{k}')") for k in ('gm','te','dk','cc','om','lb','n9','ht')]+[('線上 '+k,f"NET.lobby('{k}')") for k in ('go','gm','te')]+[('秒數',"PT.open('b2');CLK.pick()")]
for w,sc in ((360,100),(412,100),(360,125)):
    a=App(w,800); a.ev(f"()=>{{S.scale={sc};applyTheme()}}"); n=0
    for nm,j in ST:
        a.ev(X+j+"}"); a.wait(650); L,k=a.ev(CHK); n+=k; ok(f'{w}/{sc} {nm}（{k}）',not L,L[:4])
        if sc==100 and w==412: a.shot('z'+nm.split()[0]+('n' if '線上' in nm else ''))
    print('檢查選項列',n); ok('沒有錯誤',not [x for x in a.err if 'GL' not in x],a.err[:2])
    if w==412:
        a.ev(X+"showTab('Set');$('[data-seg=ptLim]').scrollIntoView({block:'center'})}"); a.wait(500); a.shot('y1'); a.ev("$('[data-seg=scale]').scrollIntoView({block:'center'})"); a.wait(200); a.shot('y2'); a.ev("()=>{S.theme='dark';applyTheme();showTab('Set');$('[data-seg=ptLim]').scrollIntoView({block:'center'})}"); a.wait(400); a.shot('y3')
    a.close()
print('失敗',bad)
