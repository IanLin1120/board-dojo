"""高光時刻：把 /tmp/recs 的紀錄灌進去，檢查每一種都找得到、短片做得出來。hl20.py [遊戲,…] [film]"""
import sys,json,glob,time,base64
from h import *
KS=(sys.argv[1] if len(sys.argv)>1 else '').split(','); film='film' in sys.argv; bad=0
a=App(356,732,scale=2); a.ev("(()=>{S.voice=false;S.sound=false;S.t3d=true;S.lbOk=1})()")
for f in sorted(glob.glob('/tmp/recs/*.json')):
    c=json.load(open(f)); k=c['k']
    if KS!=[''] and k not in KS: continue
    c['id']='pt_'+k; a.ev("async c=>{c.nm=[0,1,2,3].map(i=>c.nm[i]||CAST[i].n);await IDB.put('kv','ptr:'+c.id,await REC.pack(c));DB.ptr=[{id:c.id,k:c.k,t:c.t,n:c.F.length,net:0,lv:c.lv,w:c.r.w,d:c.r.d?c.r.d[0]:0,nm:c.nm},...REC.list()]}",c)
    r=a.ev("async id=>{const x=REC.all().find(y=>y.id===id),H=await HL.of(x);return H.L.map(h=>[H.nm[h.p],HL.wh(h,H),h.t,h.s,+h.v.toFixed(1),h.c&&h.c.t])}",c['id']); print('==',k,len(r)); [print('   ',*x) for x in r]; bad+=not r
if KS==[''] or 'bd' in KS:
    a.ev("""()=>{const s=St.make('chess');'e2e4 e7e5 f1c4 b8c6 d1h5 g8f6 h5f7'.split(' ').forEach(m=>St.play(s,m));const s2=St.make('xq');'h2e2 h9g7 h0g2 i9h9 i0h0 b9c7 h0h6 c6c5 h6g6 c7d5'.split(' ').forEach(m=>St.play(s2,m));DB.recs=[{id:'c1',g:'chess',t:Date.now(),s,r:{w:0,r:'將死'},me:0,lv:2,net:''},{id:'x1',g:'xq',t:Date.now(),s:s2,r:{w:0,r:'對方認輸'},me:0,lv:3,net:''}]}""")
    for id in ('c1','x1'):
        t=time.time(); r=a.ev("async id=>{const x=REC.all().find(y=>y.id===id),H=await HL.of(x);return H.L.map(h=>[H.nm[h.p],HL.wh(h,H),h.t,h.s,+h.v.toFixed(1)])}",id); print('==',id,round(time.time()-t,1),'秒'); [print('   ',*x) for x in r]; bad+=not r
print([e[:260] for e in a.err if 'GL Driver' not in e][:6])
if film:
    ids=[('pt_'+k) for k in KS if k!='bd']+(['c1','x1'] if 'bd' in KS else [])
    for id in ids:
        t=time.time(); r=a.ev("""async id=>{const x=REC.all().find(y=>y.id===id),H=await HL.of(x),p=(H.w&&H.w[0]!=null?H.w[0]:H.L[0].p);await HL.open(x);await sleep(300);const b=await FILM.game(x,H,p);if(!b)return null;window.__b=b;const u=await OUT.b64(b);return [b.type,b.size,u]}""",id)
        if not r: print(id,'沒做成',a.err[-3:]); bad+=1; continue
        ext='webm' if 'webm' in r[0] else 'mp4'; open(f'/tmp/film_{id}.{ext}','wb').write(base64.b64decode(r[2])); print('短片',id,r[0],round(r[1]/1e6,2),'MB',round(time.time()-t),'秒',flush=True); a.pg.screenshot(path=f'/tmp/s_film_{id}.png'); a.ev("()=>sheets[sheets.length-1].close()"); a.wait(300); a.pg.screenshot(path=f'/tmp/s_hl_{id}.png'); a.ev("()=>sheets.slice().forEach(s=>s.close())"); a.wait(300)
print([e[:260] for e in a.err if 'GL Driver' not in e][:6]); print('問題',bad); a.close()
