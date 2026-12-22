"""語音：手機裡存的是舊位置表（沒有孫悟空、阿拉丁）時，會自動補抓；原本角色不受影響；沒網路時也不會壞掉"""
import os, json
from h import App, ROOT
a=App(356,732,scale=1); C=[]
def rt(r):
    u=r.request.url; i=u.find('/voices/'); p=ROOT+u[i:].split('?')[0]; C.append(u[i:])
    if W[0] and os.path.exists(p): r.fulfill(status=200,body=open(p,'rb').read(),headers={'access-control-allow-origin':'*'})
    else: r.abort()
W=[True]; a.c.unroute('https://ianlin1120.github.io/**'); a.c.route('https://ianlin1120.github.io/**',rt)
old={k:v for k,v in json.load(open(ROOT+'/voices/v8/index.json')).items() if k not in('wu','ala')}
r=a.ev("""async old=>{S.voice=true;S.vsrc='';S.cast=['man','wu','ala','jun'];await IDB.put('kv','voice:v8',old);Vo.ix=null;Vo.bin={};Vo.st='none';await Vo.prep();return [Vo.st,Object.keys(Vo.bin),Object.keys(Vo.ix).length,Object.keys(await IDB.get('kv','voice:v8')).length]}""",old); print('舊位置表→補抓',r,C); C.clear()
print('播放',a.ev("""async()=>{const o=[];const C=Sfx.c();for(const id of ['wu','ala'])for(const e of ['start0','hu0','laugh0','m0','t9','c0','bj']){const x=Vo.ix[id][e];try{const b=await C.decodeAudioData(Vo.bin[id].slice(x[0],x[0]+x[1]));o.push(id+e+':'+b.duration.toFixed(2))}catch(q){o.push(id+e+'✗')}}return o}"""))
W[0]=False; r=a.ev("""async old=>{await IDB.put('kv','voice:v8',old);for(const c of ['wu','ala'])await IDB.del('kv','voice:v8:'+c);Vo.ix=null;Vo.bin={};Vo.st='none';await Vo.prep();return [Vo.st,Object.keys(Vo.bin)]}""",old); print('沒網路',r)
print([e[:160] for e in a.err if 'GL Driver' not in e and 'ERR_FAILED' not in e][:4]); a.close()
