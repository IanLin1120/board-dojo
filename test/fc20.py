"""回顧短片、好友紀念卡、紀念日提醒"""
import sys,json,glob,time,base64
from h import *
bad=0
def ok(n,c,x=''):
    global bad; print(('✅' if c else '❌')+' '+n,'' if c else x,flush=True); bad+=not c
a=App(356,732,scale=2); a.ev("(()=>{S.voice=false;S.sound=false;S.lbOk=1;S.nick='小明'})()")
for f in sorted(glob.glob('/tmp/recs/*.json')):
    c=json.load(open(f)); c['id']='pt_'+c['k']; c['t']=int(time.time()*1000)-3600000; a.ev("async c=>{c.nm=[0,1,2,3].map(i=>c.nm[i]||CAST[i].n);await IDB.put('kv','ptr:'+c.id,await REC.pack(c));DB.ptr=[{id:c.id,k:c.k,t:c.t,n:c.F.length,net:0,lv:c.lv,w:c.r.w,d:c.r.d?c.r.d[0]:0,nm:c.nm},...REC.list()]}",c)
a.ev("async()=>{await LB.load();const D=864e5;LB.D.F={AAAABBBBCCCC:{n:'阿華',c:'gin',st:'ok',at:Date.now()-99*D,pl:23},AAAABBBBDDDD:{n:'小美',c:'yue',st:'ok',at:new Date(new Date().setFullYear(new Date().getFullYear()-1)).getTime(),pl:180}};LB.D.M={AAAABBBBCCCC:Array.from({length:57},(_,i)=>({id:i+'',x:'a',at:1}))}}")
a.ev("()=>HL.home()"); a.wait(900); a.shot('hlhome'); ok('回顧按鈕可以按',a.ev("!$('[data-r=w]').disabled")); a.ev("()=>sheets.slice().forEach(s=>s.close())")
ok('百日',a.ev("FC.mark(LB.D.F.AAAABBBBCCCC).k")=='d100',a.ev("FC.days(LB.D.F.AAAABBBBCCCC)")); ok('一週年',a.ev("FC.mark(LB.D.F.AAAABBBBDDDD).t")=='一年好友')
a.ev("()=>FC.open('AAAABBBBCCCC')"); a.wait(4500); a.shot('fc1'); a.ev("()=>sheets.slice().forEach(s=>s.close())"); a.ev("()=>FC.open('AAAABBBBDDDD')"); a.wait(3500); a.shot('fc2')
def film(js,n):
    t=time.time(); r=a.ev("async()=>{const b=await ("+js+");if(!b)return null;return [b.type,b.size,await OUT.b64(b)]}"); ok('短片 '+n,bool(r),a.err[-3:])
    if r: open(f'/tmp/film_{n}.mp4','wb').write(base64.b64decode(r[2])); print('  ',r[0],round(r[1]/1e6,1),'MB',round(time.time()-t),'秒')
    a.ev("()=>sheets.slice().forEach(s=>s.close())"); a.wait(300)
film("FC.film('AAAABBBBDDDD',FC.now(LB.D.F.AAAABBBBDDDD),await FC.draw('AAAABBBBDDDD',FC.now(LB.D.F.AAAABBBBDDDD)))",'fc'); film("FILM.recap('w')",'recap')
print([e[:260] for e in a.err if 'GL Driver' not in e][:6]); print('問題',bad); a.close()
