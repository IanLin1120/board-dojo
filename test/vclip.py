"""對話語音包：從 voices/t1 讀進來，每位角色、每一句都找得到聲音而且能解碼"""
import os; from h import App
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','voices')
a=App(356,732,scale=1)
def h(r):
    p=D+r.request.url.split('/voices',1)[1].split('?')[0]
    r.fulfill(path=p) if os.path.exists(p) else r.fulfill(status=404)
a.pg.route('**/voices/**',h)
a.pg.on('console',lambda m:print('C',m.text[:200]) if '對話語音' in m.text else None); a.pg.on('requestfailed',lambda r:print('F',r.url[-60:],r.failure) if 'voices' in r.url else None)
a.ev("S.sound=true;S.voice=true;IDB.del('kv','mo:save');0"); a.ev("MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1});0"); a.wait(6000)
print('這一局載入',a.ev("Object.keys(Vo.tb)"))
M=a.ev("""async()=>{const M=[];MO.g.P=CAST.map(c=>({...MO.g.P[0],id:c.id}));await Vo.prepT();for(const c of CAST)for(const k of ['buy','up','rich','pay','take','lost','lead','lag','ow','ask','ans','mock','back','care'])for(let i=0;i<8;i++){const has=(MT.D||window.TALK||{})[c.id];const x=MT.pick(c.id,k);if(!x)continue;if(!Vo.clip(c.id,'t:'+x[0]))M.push(x.join('|'))}return [...new Set(M)]}"""); print('沒有聲音的句子',len(M),M[:6])
print('解碼',a.ev("""async()=>{const C=Sfx.c(),R={};let bad=0,n=0,mx=0;for(const id in Vo.tix){for(const k in Vo.tix[id]){const [o,l]=Vo.tix[id][k];try{const b=await C.decodeAudioData(Vo.tb[id].slice(o,o+l));n++;mx=Math.max(mx,b.duration);if(b.duration<.3)bad++}catch(e){bad++}}}return [n,bad,mx]}"""))
print([e[:260] for e in a.err if 'GL Driver' not in e][:5]); a.close()
