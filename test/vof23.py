"""讀音修正包 f2（含悠悠、薇姐、春嬌嬤整套、六位新角色的預設訊息）：每一句都對得到原本的句子、會蓋過原本的、解得開、長度正常；沒網路時照舊用原本的"""
import os, json
from h import App, ROOT
a=App(356,732,scale=1); W=[True]
def rt(r):
    u=r.request.url; i=u.find('/voices/'); p=ROOT+u[i:].split('?')[0]
    if W[0] and i>0 and os.path.exists(p): r.fulfill(status=200,body=open(p,'rb').read(),headers={'access-control-allow-origin':'*'})
    else: r.abort()
a.c.unroute('https://ianlin1120.github.io/**'); a.c.route('https://ianlin1120.github.io/**',rt)
IX=json.load(open(ROOT+'/voices/f2/index.json')); B={'v_':json.load(open(ROOT+'/voices/v8/index.json')),'t_':json.load(open(ROOT+'/voices/t1/index.json')),'x_':json.load(open(ROOT+'/voices/x1/index.json'))}
miss=[(c,k) for c,X in IX.items() for k in X if k[2:] not in B[k[:2]].get(c,{}) and k[2:] not in B[k[:2]] and k[2:] not in B['x_']['qc'] and not (c in ('fu','hong','bi','fei','hai','tang') and k.startswith('x_'+c+'_qc'))]
print('對不到原本句子的',len(miss),miss[:8])
r=a.ev("""async ids=>{S.voice=true;S.vsrc='';await Vo.prepF(ids);const C=Sfx.c(),o=[];let n=0;for(const id of ids)for(const k in Vo.fix[id]){const kk=k.startsWith('x_')?'t:x_'+k.slice(2):k.startsWith('t_')?'t:'+k.slice(2):k.slice(2),c=Vo.clip(id,kk);if(!c||c[0]!==Vo.fb1[id]){o.push(id+k+' 沒蓋過');continue}try{const b=await C.decodeAudioData(c[0].slice(c[1],c[1]+c[2]));n++;if(b.duration<.18||b.duration>9)o.push(id+k+' '+b.duration.toFixed(2)+'秒')}catch(e){o.push(id+k+' 解不開')}}return [n,Object.keys(Vo.fb1).length,o,Vo.mb()]}""",list(IX))
print('解開',r[0],'句',r[1],'個角色；問題',r[2],'；佔',r[3])
W[0]=False; print('刪掉、沒網路',a.ev("""async()=>{await Vo.drop();await Vo.prepF(['man']);return [Vo.fix,Object.keys(Vo.fb1).length,(()=>{try{return !!Vo.clip('man','laugh0')}catch(e){return 'x '+e.message}})()]}"""))
print([e[:160] for e in a.err if 'GL Driver' not in e and 'ERR_FAILED' not in e and 'willRead' not in e][:4]); a.close()
