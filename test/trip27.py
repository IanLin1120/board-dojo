"""搭乘音效：離線算出每一種聲音，看音量、有沒有破音、頻譜圖（/tmp/v27/snd.png），存成 wav；再在牌局裡真的搭一次，看聲音有沒有開始和停下來。trip27.py"""
import sys,json,wave; import numpy as np; from vt import VA; from hud import MK; from PIL import Image,ImageDraw
bad=0
def ok(n,c,x=''):
    global bad; bad+=not c; print('✅' if c else '❌',n,'' if c else x,flush=True)
a=VA(412,892,scale=1); a.ev("S.voice=false;S.sound=true;0"); R=[]
for k,T in (('rail',5.5),('hsr',5.5),('air',5),('ufo',7)):
    r=a.ev("""async([k,T])=>{const K=22050,C=new OfflineAudioContext(1,K*(T+1.6),K),o={C,at:0,len:T},s=MO.tsnd(k,o);if(k==='ufo'){o.at=1;s.beam(1);o.at=3;s.fly(1);o.at=4.6;s.fly(0);o.at=5;s.beam(0);o.at=6.4;s.leave();o.at=T}else o.at=T;s.stop();const b=(await C.startRendering()).getChannelData(0);let p=0;for(const v of b)p=Math.max(p,Math.abs(v));return [p,Array.from(b,v=>Math.round(v*30000))]}""",[k,T])
    x=np.array(r[1])/30000; n=len(x)//11025; rms=[float(np.sqrt((x[i*11025:(i+1)*11025]**2).mean())) for i in range(n)]; ok(f'{k} 有聲音而且不破音',.08<r[0]<.95 and max(rms)>.02,(r[0],rms)); print('   最大',round(r[0],2),'每半秒',[round(v,3) for v in rms])
    w=wave.open(f'/tmp/v27/{k}.wav','wb'); w.setparams((1,2,22050,0,'NONE','')); w.writeframes((x*30000).astype('<i2').tobytes()); w.close()
    N=1024; S=np.array([np.abs(np.fft.rfft(x[i:i+N]*np.hanning(N))) for i in range(0,len(x)-N,256)]).T; S=20*np.log10(S+1e-4); S=np.clip((S+50)/80,0,1); idx=np.unique(np.geomspace(3,512,180).astype(int)); im=Image.fromarray((S[idx][::-1]*255).astype('uint8')).resize((900,190)); ImageDraw.Draw(im).text((4,4),k,fill=255); R.append(im)
s=Image.new('L',(900,4*194)); [s.paste(m,(0,i*194)) for i,m in enumerate(R)]; s.save('/tmp/v27/snd.png')
a.ev(MK,['tw',.25,'']); a.wait(4500); a.ev("()=>{window.__L=[];const f=MO.tsnd;MO.tsnd=(k,o)=>{const s=f(k,o),e=[k,performance.now(),0];__L.push(e);const st=s.stop;s.stop=c=>{if(!e[2])e[2]=performance.now();st(c)};return s}}"); a.on(); a.step(400)
def go(js,mx=30000):
    a.ev("js=>{window.__L.length=0;window.__d=0;Promise.resolve(eval(js)).then(()=>__d=1).catch(e=>__d='x '+(e.stack||e));0}",js); t=0
    while a.ev("__d")==0 and t<mx: a.step(400,40); t+=400
    return a.ev("[__d,__L.map(e=>[e[0],Math.round(e[2]-e[1])]),MO.tsL.size]")
for k,js in (('rail',"MO.rideFx(MO.g.P[0],1,8,'rail')"),('hsr',"MO.rideFx(MO.g.P[0],1,14,'hsr')"),('air',"MO.rideFx(MO.g.P[0],1,18,'air')"),('ufo',"MO.disaster('ufo',MO.g.P[0])")):
    r=go(js); ok(f'牌局裡 {k}：移動時有聲音、結束就停',r[0]==1 and len(r[1])>=1 and all(x[0]==k and x[1]>1200 for x in r[1]) and r[2]==0,r); print('   ',r)
a.ev("MO.rideFx(MO.g.P[1],4,16,'rail');0"); a.step(3200,40); n=a.ev("MO.tsL.size"); a.ev("MO.close()"); a.step(300,40); ok('坐到一半離開：聲音馬上停',n==1 and a.ev("MO.tsL.size")==0,[n,a.ev("MO.tsL.size")])
print([e[:300] for e in a.err if 'GL Driver' not in e and 'willRead' not in e][:4]); a.close(); print('問題',bad)
