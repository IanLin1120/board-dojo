"""語音包自動換版：先用 v8，伺服器換成 v9 之後重開，App 自己換過去、播得出聲音、舊的清掉；沒網路時用上次的。需要 voices/ 裡有 v8、v9、f2、f3"""
import os,json; from h import App
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','voices'); CUR={'v':'v8','f':'f2'}; OFF=[0]; HIT=[]
def srv(r):
    p=r.request.url.split('/voices/')[1].split('?')[0]; HIT.append(p)
    if OFF[0]: return r.abort()
    if p=='cur.json': return r.fulfill(body=json.dumps(CUR),content_type='application/json',headers={'access-control-allow-origin':'*'})
    f=os.path.join(V,p); return r.fulfill(body=open(f,'rb').read(),headers={'access-control-allow-origin':'*'}) if os.path.exists(f) else r.fulfill(status=404)
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✅' if v else '❌',n,x,flush=True)
a=App(356,732,scale=1); a.c.route('https://ianlin1120.github.io/board-dojo/voices/**',srv)
def boot(): a.pg.reload(); a.pg.wait_for_function('window.__ready===true'); a.wait(300); a.ev("()=>{S.onboard=true;S.voice=true;S.vsrc='pack';saveS();sheets.slice().forEach(x=>x.close())}")
def load():
    a.ev("()=>{window.__p=0;Vo.prep().then(()=>{window.__p=1})}")
    for _ in range(80):
        a.wait(250)
        if a.ev("window.__p===1&&Vo.st!=='load'&&!Vo.fl"): break
    return a.ev("(async()=>{const id=Cast.at(1),x=Vo.clip(id,'m9')||Vo.clip(id,'c1');if(!x)return[VPK,Vo.FPK,Vo.st,0];const b=await Sfx.c().decodeAudioData(x[0].slice(x[1],x[1]+x[2]));const K=await new Promise(r=>{const q=indexedDB.open(IDB.name||'bd');q.onerror=()=>r([]);q.onsuccess=()=>r([])});return[VPK,Vo.FPK,Vo.st,+b.duration.toFixed(2),Object.keys(Vo.bin).length]})()")
boot(); r=load(); ok('一開始用 v8',r[0]=='v8' and r[3]>0,r)
CUR.update(v='v9',f='f3'); boot(); r=load(); ok('重開後自動換 v9',r[0]=='v9' and r[1]=='f3' and r[3]>0,r); a.wait(800)
ok('舊的語音清掉了',a.ev("(async()=>{const r=[];for(const k of ['voice:v8','voice:f2',...CAST.map(c=>'voice:v8:'+c.id)])if(await IDB.get('kv',k).catch(()=>null))r.push(k);return r})()")==[]); ok('新的有存起來',a.ev("(async()=>!!(await IDB.get('kv','voice:v9'))&&!!(await IDB.get('kv','voice:v9:'+Cast.at(1))))()"))
OFF[0]=1; HIT.clear(); boot(); r=load(); ok('沒網路也能用上次的',r[0]=='v9' and r[3]>0,r)
print([e for e in a.err if 'GL Driver' not in e and 'WebSocket' not in e and 'ERR_FAILED' not in e][:3]); print('通過',sum(R),'/',len(R)); a.close()
