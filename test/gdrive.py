"""Google 登入與雲端備份：用假的 Google 雲端硬碟，兩支手機互相備份、還原、合併、逾期、取消、未登記"""
import json,re,sys,uuid,time,gzip
from h import App
FS={}; LOG=[]; MODE={'api':1,'tok':'T1'}
def drive(r):
    q=r.request; u=q.url; m=q.method; h=q.headers; H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Access-Control-Allow-Methods':'*','Access-Control-Expose-Headers':'Location'}
    if m=='OPTIONS': return r.fulfill(status=204,headers=H)
    LOG.append((m,re.sub(r'\?.*','',u)[-60:]))
    def js(o,s=200,x={}): r.fulfill(status=s,headers={**H,**x},content_type='application/json',body=json.dumps(o))
    if h.get('authorization')!='Bearer '+MODE['tok']: return js({'error':{'message':'Invalid Credentials'}},401)
    if not MODE['api']: return js({'error':{'message':'Google Drive API has not been used in project 1 before or it is disabled.','status':'PERMISSION_DENIED'}},403)
    from urllib.parse import urlparse,parse_qs,unquote; U=urlparse(u); Q=parse_qs(U.query); P=U.path
    if P.endswith('/about'): return js({'user':{'displayName':'測試玩家','emailAddress':'test@gmail.com'}})
    if P.startswith('/up/'): i=P[4:]; FS[i]['data']=q.post_data_buffer; FS[i]['size']=str(len(q.post_data_buffer)); FS[i]['modifiedTime']=time.strftime('%Y-%m-%dT%H:%M:%S.000Z',time.gmtime()); return js({'id':i})
    if P.startswith('/upload/'):
        d=json.loads(q.post_data); i=P.split('/files')[1].strip('/') or uuid.uuid4().hex[:10]; FS.setdefault(i,{'id':i,'trashed':False}); FS[i].update(d); return r.fulfill(status=200,headers={**H,'Location':'https://www.googleapis.com/up/'+i},body='')
    if P.endswith('/files') and m=='GET':
        s=Q['q'][0]; L=[f for f in FS.values() if not f['trashed'] and (("folder'" in s)==(f.get('mimeType','').endswith('folder')))]; return js({'files':[{k:v for k,v in f.items() if k!='data'} for f in L]})
    if P.endswith('/files') and m=='POST': d=json.loads(q.post_data); i='F'+uuid.uuid4().hex[:8]; FS[i]={'id':i,'trashed':False,**d}; return js({'id':i})
    i=P.split('/files/')[1]
    if i not in FS: return js({'error':{'message':'File not found'}},404)
    if 'alt' in Q: return r.fulfill(status=200,headers=H,content_type='application/gzip',body=FS[i]['data'])
    return js({'id':i,'trashed':FS[i]['trashed']})
MK='''window.__A={acct:'',err:'',tk:'T1',n:0};Object.assign(NB,{gInfo(){return JSON.stringify({acct:__A.acct,pkg:'com.ian.boarddojo',sha1:'AA:BB:CC',dev:'%s'})},gPick(){setTimeout(()=>{if(__A.cancel)return GDR.nat({id:'pick',err:'CANCEL'});__A.acct='test@gmail.com';GDR.nat({id:'pick',acct:__A.acct})},50)},gTok(id,ui,bad){__A.n++;if(bad)__A.tk='T2';setTimeout(()=>GDR.nat(__A.err?{id,err:__A.err}:{id,acct:__A.acct,token:__A.tk}),30)},gOut(){__A.acct=''}});'''
PW=[None]
def phone(n):
    a=App(356,732,init=MK%n,p=PW[0]); PW[0]=a.p; a.pg.route('https://www.googleapis.com/**',drive); return a
def ok(n,c,x=''): print(('✅' if c else '❌')+' '+n,x if not c else ''); return c
A=phone('OPPO Reno15 Pro'); A.ev("showTab('Set')"); A.wait(400); A.pg.evaluate("document.querySelector('.gdBox').scrollIntoView({block:'center'})"); A.wait(300); A.shot('gd1')
A.ev("""async()=>{DB.recs=[{id:'r1',t:1000,g:'go'},{id:'r2',t:2000,g:'xq'}];DB.pz={a:{ok:1},b:{bad:1}};DB.stat={go2:[3,1,0]};for(const k of ['recs','pz','stat'])await IDB.put('kv',k,DB[k]);await IDB.put('kv','ptr:x1',{b:new Uint8Array([1,2,250]),z:new Blob(['嗨'],{type:'text/plain'})});await IDB.put('kv','voice:big',{x:1});await IDB.put('kv','mo:recs',[{id:'m1',at:5,t:'台灣・小滿、金爺',dec:[1,2,3]}]);await IDB.put('kv','mo:save',{g:{o:{map:'jp'},P:[{cash:123}]}});await IDB.put('kv','anc:k1',{an:{1:{own:new Int8Array([5,-6])}},rev:true});await IDB.put('kv','ancIdx',[{k:'k1',t:9,rev:true}]);S.nick='阿因';S.palette='matcha';await IDB.put('kv','S',S)}""")
A.ev("__A.cancel=1;0"); A.tap('[data-gd=in]'); A.wait(500); ok('取消登入不會壞',A.ev("GDR.st.acct===''||GDR.st.acct===undefined"),A.ev("GDR.st.acct"))
A.ev("__A.cancel=0;__A.err='UNREGISTERED_ON_API_CONSOLE';0"); A.tap('[data-gd=in]'); A.wait(900); ok('沒登記時顯示教學',A.ev("!!document.querySelector('.ggK')")); A.shot('gd2'); A.ev("sheets.slice().forEach(s=>s.close());__A.err='';0"); A.wait(400)
MODE['api']=0; A.tap('[data-gd=in]'); A.wait(900); ok('沒啟用 API 時顯示教學',A.ev("/Drive API/.test(document.body.innerText)")); A.ev("sheets.slice().forEach(s=>s.close());0"); MODE['api']=1; A.wait(400)
A.tap('[data-gd=in]'); A.wait(2500); ok('登入後自動備份一次',A.ev("GDR.st.last>0&&GDR.st.acct==='test@gmail.com'"),A.ev("JSON.stringify(GDR.st)")); bk=[f for f in FS.values() if f.get('data')]; ok('雲端有一個資料夾和兩個檔案（紀錄、分析）',len(bk)==2 and len(FS)==3,FS.keys())
bk.sort(key=lambda f:'kind' in f['appProperties']); j=json.loads(gzip.decompress(bk[0]['data'])); ok('備份內容完整、不含語音',set(['S','recs','pz','stat','ptr:x1','mo:recs','mo:save'])<=set(j['kv']) and not any(k.startswith('voice') or k=='gd' for k in j['kv']),list(j['kv'])); A.pg.evaluate("document.querySelector('.gdBox').scrollIntoView({block:'center'})"); A.wait(300); A.shot('gd3'); print('檔名',bk[0]['name'],bk[0]['size'])
MODE['tok']='T2'; A.ev("GDR.act('up')"); A.wait(1500); ok('權杖過期會自動換新、更新同一個檔案',len([f for f in FS.values() if f.get('data')])==2 and A.ev("GDR.st.err===''"),A.ev("GDR.st.err"))
A.ev("async()=>{DB.recs.push({id:'r3',t:3000});await IDB.put('kv','recs',DB.recs);GDR.st.last=1;GDR.st.fail=0}"); ok('有新資料會標記',A.ev("GDR.st.dirty===1")); A.ev("GDR.auto()"); A.wait(1500); j=json.loads(gzip.decompress([f for f in FS.values() if f.get('data') and 'kind' not in f['appProperties']][0]['data'])); ok('自動備份有傳新資料',len(j['kv']['recs'])==3,len(j['kv']['recs']))
B=phone('新手機'); B.ev("__A.tk='T2';GDR.noLoad=1;welcome();0"); B.wait(500); B.shot('gd4'); B.tap('.shBody [data-gd=in]'); B.wait(2500); ok('新手機登入會列出舊備份',B.ev("document.querySelectorAll('.shBody [data-i]').length")==1); B.shot('gd5')
B.pg.locator('.shBody [data-i]').last.click(); B.wait(2500); r=B.ev("""async()=>{const p=await new Promise(r=>{const q=indexedDB.open('boarddojo');q.onsuccess=()=>{const t=q.result.transaction('kv').objectStore('kv'),o={};let n=6;for(const k of ['recs','ptr:x1','S','mo:recs','mo:save','anc:k1']){const g=t.get(k);g.onsuccess=()=>{o[k]=g.result;if(!--n)r(o)}}}});return [p.recs.length,[...p['ptr:x1'].b],await p['ptr:x1'].z.text(),p.S.nick,p.S.palette,p['mo:recs'][0].dec.length,p['mo:save'].g.o.map,[...p['anc:k1'].an[1].own]]}"""); ok('新手機完整還原（含環遊地王進行中的局、回放、AI 分析）',r==[3,[1,2,250],'嗨','阿因','matcha',3,'jp',[5,-6]],r)
C=phone('平板'); C.ev("async()=>{__A.tk='T2';__A.acct='test@gmail.com';GDR.noLoad=1;DB.recs=[{id:'c1',t:5000},{id:'r1',t:1000}];DB.pz={b:{ok:1},c:{ok:1}};DB.stat={go2:[1,4,0]};for(const k of ['recs','pz','stat'])await IDB.put('kv',k,DB[k]);S.nick='平板';await IDB.put('kv','S',S);}"); C.ev("showTab('Set')"); C.tap('[data-gd=in]'); C.wait(2500); C.pg.locator('.shBody [data-i]').last.click(); C.wait(700); C.shot('gd6'); C.tap('[data-v=mix]'); C.wait(2500)
r=C.ev("""async()=>new Promise(r=>{const q=indexedDB.open('boarddojo');q.onsuccess=()=>{const t=q.result.transaction('kv').objectStore('kv'),o={};let n=4;for(const k of ['recs','pz','stat','S']){const g=t.get(k);g.onsuccess=()=>{o[k]=g.result;if(!--n)r([o.recs.map(x=>x.id),o.pz,o.stat,o.S.nick])}}}})"""); ok('合併：紀錄聯集、過關與勝場取多的',r==[['c1','r3','r2','r1'],{'a':{'ok':1},'b':{'bad':1,'ok':1},'c':{'ok':1}},{'go2':[3,4,0]},'平板'],r)
A.ev("showTab('Set');GDR.me();0"); A.wait(900); A.shot('gd7'); 
for n,x in (('C',C),('B',B),('A',A)): print(n,[e[:220] for e in x.err if 'GL Driver' not in e and '401' not in e][:4]); x.close()
