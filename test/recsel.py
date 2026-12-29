"""對局紀錄多選刪除、隨機地圖、對手自動隨機、線上房間分享到大廳。recsel.py"""
from h import App; from PIL import Image
OK=[]; F=[]
def ck(n,v,x=''): OK.append(bool(v)); print('✓' if v else '✗',n,x)
a=App(356,732,scale=2); S=lambda n: (a.wait(500),a.pg.screenshot(path=f'/tmp/s_rs{n}.png'),F.append(f'/tmp/s_rs{n}.png'))
a.ev("""async()=>{S.voice=false;const D=864e5,n=new Date();n.setHours(7,39,0,0);const t0=+n;DB.ptr=[];const add=async(k,i,t,d,fav)=>{const id='p'+k+i;DB.ptr.push({id,k,t,n:19+i,net:0,lv:2,w:d>0?0:1,d,nm:['我','小滿','薇姐','鐵牛'],fav});await IDB.put('kv','ptr:'+id,'{}')};
 for(let i=0;i<4;i++)await add('te',i,t0-i*6e4,i%2?-250*i:600);for(let i=4;i<9;i++)await add('te',i,t0-D-i*6e4,i%2?-1150:19550,i===5);for(let i=9;i<11;i++)await add('te',i,t0-3*D-i*6e4,-300);await add('b2',20,t0-D,300);put('ptr',DB.ptr);
 await IDB.put('kv','mo:recs',[{id:'m1',map:'tw',at:t0-D,pl:0,lap:15,as:300000,g0:'{}'},{id:'m2',map:'jp',at:t0-D-1e5,pl:2,lap:15,as:100000,g0:'{}'}]);0}""")
a.ev("()=>{REC.sheet();0}"); a.wait(700); a.pg.click('[data-f=te]'); a.wait(500); S('a'); ck('平常沒有刪除列',a.ev("sheets[sheets.length-1].foot.hidden"))
a.pg.click('[data-pk]'); a.wait(300); a.pg.click('.rcH button >> nth=1'); a.wait(300); S('b'); r=a.ev("[document.querySelectorAll('.rcL .pk.on').length,sheets[sheets.length-1].foot.innerText.replace(/\\n/g,' ')]"); ck('選昨天：四局（跳過一局收藏）',r[0]==4,r)
a.pg.click('.rcL .pk >> nth=0'); a.wait(200); ck('單獨加選一局',a.ev("document.querySelectorAll('.rcL .pk.on').length")==5)
a.pg.click('[data-b=all]'); a.wait(200); ck('全選（不含收藏）',a.ev("document.querySelectorAll('.rcL .pk.on').length")==10); a.pg.click('[data-b=all]'); a.wait(200); ck('取消全選',a.ev("document.querySelectorAll('.rcL .pk.on').length")==0)
a.pg.click('.rcH button >> nth=1'); a.wait(200); a.pg.click('[data-b=del]'); a.wait(500); S('c'); a.pg.click('.dlg [data-a="1"]'); a.wait(600); S('d')
r=a.ev("async()=>[DB.ptr.filter(x=>x.k==='te').length,DB.ptr.some(x=>x.id==='pte5'),DB.ptr.some(x=>x.k==='b2'),!!(await IDB.get('kv','ptr:pte4')),!!(await IDB.get('kv','ptr:pte5')),sheets[sheets.length-1].foot.hidden]"); ck('刪掉四局、收藏和別的遊戲都還在',r==[7,True,True,False,True,True],r)
a.pg.click('[data-pk]'); a.wait(200); a.ev("()=>{sheets[sheets.length-1].back();0}"); a.wait(200); ck('返回鍵先離開選取',a.ev("!document.querySelector('.rcL .pk')&&!!document.querySelector('.rcB')"))
a.ev("()=>{sheets.slice().forEach(s=>s.close());REC.sheet('mo');0}"); a.wait(800); a.pg.click('[data-pk]'); a.wait(200); a.pg.click('[data-b=all]'); a.wait(200); a.pg.click('[data-b=del]'); a.wait(400); a.pg.click('.dlg [data-a="1"]'); a.wait(500); ck('環遊地王紀錄也能整批刪',a.ev("async()=>(await IDB.get('kv','mo:recs')).length")==0)
# 開新局：隨機地圖＋對手
a.ev("()=>{sheets.slice().forEach(s=>s.close());S.moO={};MO.setup();0}"); a.wait(900); a.pg.click('[data-map=rnd]'); a.wait(300); S('e'); ck('隨機地圖選得到',a.ev("[document.querySelector('[data-map=rnd]').className,document.querySelector('.moQk [data-q=map]').innerText]"))
R=a.ev("""()=>{const o={...MO.setO},M=[],C=[];for(let i=0;i<40;i++){const x=MO.mapRnd(o);M.push(x.map)}for(let i=0;i<12;i++){MO.crewRoll();C.push(MO.crew().join())}let rep=0;M.forEach((m,i)=>{if(i&&m===M[i-1])rep++});return [new Set(M).size,rep,new Set(C).size,C.slice(0,3),MO.mapRnd({map:'tw',sh:'star',sh0:'rnd'}).sh]}"""); ck('地圖抽得到各張、不連續重複；對手每次都不同；再來一局形狀還是隨機',R[0]>=9 and R[1]==0 and R[2]==12 and R[4]=='rnd',R)
# 線上房間
a.ev("""()=>{sheets.slice().forEach(s=>s.close());S.nick='因因';S.moO={map:'vc',mr:1,bz:38,sh:'rnd',lap:15,np:4,cs:['wu','jie','niu','man'],veh:'cloud'};MN.lobby({...S.moO});Object.assign(MN,{on:true,host:true,up:true,code:'1MN2BY',R:{send(){return Promise.resolve(true)},close(){}}});MN.S=[{u:myUid(),n:'因因',c:'wu',v:'cloud'}];MN.lob();0}"""); a.wait(700); S('f')
ck('一個人不能開始',a.ev("document.querySelector('[data-go]').disabled")); a.ev("()=>{MN.start();0}"); ck('直接呼叫也擋下來',a.ev("!MN.st"))
ck('還沒分享時大廳看不到',a.ev("LB.room()")==None); a.ev("()=>{MN.pub=1;0}"); r=a.ev("[LB.room(),LB.okRm(LB.room()),LB.gn('mo')]"); ck('大廳的房間卡',r[1]=={'c':'1MN2BY','k':'mo','n':1,'m':4,'s':0,'st':0},r)
a.ev("()=>{MN.S.push({u:'zz',n:'小美',c:'wu',v:'cloud'});MN.lob();0}"); a.wait(400); S('g'); ck('兩個人就能開始',not a.ev("document.querySelector('[data-go]').disabled"))
r=a.ev("()=>{const m=MO.mount;let g=null;MO.mount=x=>{g=x};MN.start();MO.mount=m;const d=g.P.map(p=>p.id);return [d,g.nn,g.o.map,g.hs]}"); ck('真人可以選一樣的角色，電腦不重複',r[0][0]=='wu' and r[0][1]=='wu' and len(set(r[0][1:]))==3,r)
a.ev("()=>{MN.st=0;MN.leave();MN.joinCode=c=>{window.__jc=c};LB.enter({c:'1ABCDE',k:'mo'});0}"); a.wait(300); ck('大廳按加入會進環遊地王房間',a.ev("__jc")=='1ABCDE')
a.ev("()=>{sheets.slice().forEach(s=>s.close());const s=sheet({title:'x'});s.body.innerHTML=LB.card({c:'1MN2BY',k:'mo',n:2,m:4,s:0});0}"); S('h')
print([e[:260] for e in a.err if 'GL Driver' not in e][:4]); a.close(); print(sum(OK),'/',len(OK))
c=Image.new('RGB',(356*4,732*2))
for i,f in enumerate(F[:8]): c.paste(Image.open(f).convert('RGB').resize((356,732)),(i%4*356,i//4*732))
c.save('/tmp/s_rs.jpg',quality=88)
