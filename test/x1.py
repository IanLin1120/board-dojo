"""語音包 x1：神靈、預設訊息、飆哥都找得到、解得開、真的有播；預設訊息 7 秒一句。x1.py"""
import os, mimetypes
from h import App; from hud import MK
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def rt(r):
    u=r.request.url.split('?')[0].split('/board-dojo/')[-1]; f=os.path.join(R,u)
    if u.startswith('voices/') and os.path.exists(f): r.fulfill(status=200,body=open(f,'rb').read(),content_type='application/octet-stream',headers={'access-control-allow-origin':'*'})
    else: r.abort()
a=App(356,732,scale=2); a.c.unroute('https://ianlin1120.github.io/**'); a.c.route('https://ianlin1120.github.io/**',rt)
a.ev("S.voice=true;S.sound=true;0"); a.ev(MK,['tw',.18,'']); a.wait(5000); print('自動準備',a.ev('[S.voice,Vo.xl,Vo.xix&&1]')); a.ev('S.voice=true;Vo.xl=0;Vo.prepX();0'); a.wait(1500)
for i in range(30):
    if a.ev("!!(Vo.xb&&Vo.xb.god&&Vo.xb.qc&&Vo.xb.drv)"): break
    a.wait(500)
print('載入',a.ev("Object.fromEntries(Object.entries(Vo.xb).map(([k,v])=>[k,v.byteLength]))"))
print('缺的',a.ev("""()=>{const m=[];for(const [id] of [...MO.GODS,...MO.DEVS])MT.D.god[id].forEach((x,j)=>['a','b'].forEach(s=>{if(!Vo.clip('god','t:x_'+id+'_say'+j+s))m.push(id+j+s)}));CAST.forEach(c=>MT.QC.forEach((x,j)=>{if(!Vo.clip(c.id,'t:x_'+c.id+'_qc'+j))m.push(c.id+j)}));for(const k in MT.D.drv)['a','b'].forEach(s=>{if(!Vo.clip('drv','t:x_drv_'+k+s))m.push(k+s)});return [m.length,m.slice(0,20),CAST.length,Object.keys(MT.D.drv)]}"""))
print('解碼',a.ev("""async()=>{const C=new OfflineAudioContext(1,48000,48000),o={};for(const [id,k] of [['god','t:x_yama_say0a'],['god','t:x_buddha_say3b'],['god','t:x_reaper_say2a'],['man','t:x_man_qc0'],['wu','t:x_wu_qc9'],['drv','t:x_drv_h1a'],['drv','t:x_drv_d0b']]){const [b,s,n]=Vo.clip(id,k),B=await C.decodeAudioData(b.slice(s,s+n));let r=0;const d=B.getChannelData(0);for(const v of d)r=Math.max(r,Math.abs(v));o[k]=[+B.duration.toFixed(2),+r.toFixed(2)]}return o}"""))
a.ev("()=>{window.__pl=[];const c0=Vo.clip;Vo.clip=function(i,k){const r=c0.apply(this,arguments);if(k.startsWith('t:x_'))__pl.push(k+(r?'':'✗'));return r};0}")
a.ev("MT.god('yama');0"); a.wait(4000); a.ev("MT.god('jesus');0"); a.wait(4000)
a.ev("MT.open();0"); a.wait(700); a.shot('x1a'); a.pg.click('.mtQ [data-q="付錢付錢！"]'); a.wait(900); a.shot('x1b'); a.ev("MT.open();0"); a.wait(600); a.shot('x1c'); a.pg.click('.mtQ [data-q="好險好險"]'); a.wait(300); a.shot('x1d'); a.wait(7000); print('冷卻完',a.ev("MT.left()"))
print('播放過',a.ev("__pl")); print([e[:240] for e in a.err if 'GL Driver' not in e][:4]); a.close()
from PIL import Image; c=Image.new('RGB',(356*4,732))
for i,x in enumerate('abcd'): c.paste(Image.open(f'/tmp/s_x1{x}.png').convert('RGB').resize((356,732)),(i*356,0))
c.save('/tmp/s_x1.jpg',quality=88)
