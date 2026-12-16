"""對局紀錄：打一局 → 結算卡按鈕 → 存檔 → 回放到底 → AI 檢討"""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from b5 import *
R=[]
def ok(n,v,x=''): R.append(bool(v)); print('✓' if v else '✗',n,x,flush=True)
KS=sys.argv[1].split(',') if len(sys.argv)>1 else ['b2','s7','n9','xm','dk','cc','bj','lb','ht','om','mj']
a=App(800,360,scale=1,init=FAST); a.ev("()=>{for(const k in PGS)(S.ptSeen=S.ptSeen||{})[k]=1;S.t3d=false;S.sound=false;S.voice=false}"); a.ev(BOT)
for k in KS:
    a.ev("([k,o])=>{window.RES=0;PLAY([k,1,{o,lv:2}]).then(x=>window.RES=x||1).catch(e=>window.RES='E'+e)}",[k,OPT.get(k,{})])
    try: a.pg.wait_for_function("REC.last&&REC.list()[0]&&REC.list()[0].k==='%s'"%k,timeout=120000)
    except Exception as e: ok(k+' 存檔',False,a.ev("window.RES")); continue
    m=a.ev("(()=>{const m=REC.list()[0],c=REC.last;return [m.n,c.D.length,JSON.stringify(c).length>>10]})()"); ok(k+' 自動存檔',m[0]>2,m)
    if k in('b2','mj'):
        a.ev("()=>{PT.open('%s',{o:{},lv:2})}"%k) if not a.ev("!!PT.el") else None
    a.ev("()=>{PT.el&&PT.close();REC.last=null}"); a.wait(150)
    t=a.ev("(async()=>{const c=await REC.load(REC.list()[0].id);await RP.open(c,0);RP.play(false);for(let i=0;i<RP.n;i++)RP.seek(i);return [RP.i,RP.n,$('.rpN').textContent,!!PT.v]})()"); ok(k+' 回放每一步都畫得出來',t[0]==t[1]-1,t)
    a.ev("()=>{RP.sp=4;RP.seek(0);RP.play(true)}")
    try: a.pg.wait_for_function("!RP.go&&RP.i>=RP.n-1",timeout=60000); ok(k+' 自動播放到底',True)
    except Exception: ok(k+' 自動播放到底',False,a.ev("[RP.i,RP.n,RP.go]"))
    a.ev("()=>{PT.close()}"); t=a.ev("(async()=>{const c=REC.last,t=performance.now();await RV.open(c);const s=sheets[sheets.length-1];return [Math.round(performance.now()-t),c.rv&&c.rv.sc,c.rv&&c.rv.L.length,c.rv&&[0,1,2,3,4].map(g=>c.rv.L.filter(x=>x.g===g).length).join('/'),c.rv&&c.rv.L.filter(x=>x.g<3).slice(0,2).map(x=>[x.me,x.best,x.why,(x.w||[]).join('→')].join('｜'))]})()"); ok(k+' 檢討',k in('ht','om') or t[1] is not None and t[2]>0,t); a.ev("()=>{while(sheets.length)sheets[sheets.length-1].close()}"); a.wait(200)
E=[x for x in a.err if 'GL Driver' not in x]; print(E[:6]); ok('沒有錯誤',not E); print(sum(R),'/',len(R)); a.close()
