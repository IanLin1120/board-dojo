"""四種新棋真的用手指點：選棋、走棋、翻棋、提示、悔棋、佈陣交換、不能走時的說明；3D 和平面版都測。bd38.py"""
import sys; sys.path.insert(0,'test' if __import__('os').path.isdir('test') else '.'); from h import App
bad=0
def ok(n,v,x=''):
    global bad; bad+=not v; print('✅' if v else '❌',n,x if not v or x else '',flush=True)
for flat in (0,1):
    a=App(412,892,scale=1); a.ev("f=>{S.voice=false;S.sound=false;S.ptSp='fast';S.nxSec=0;S.cast=['man','wu','ala','gin'];S.ptLim=0;S.t3d=!f;S.ptLv=1;saveS();0}",flat); T='平面' if flat else '3D'
    def xy(i): return a.ev("""i=>{if(!T3.on()){const c=document.querySelector('.bdF canvas'),b=c.getBoundingClientRect(),v=PT.v,W=b.width,H=b.height,o=BD.geo(PT.k,{o:v.o,b2:v.b2?1:0},{ax:2.45,az:Math.max(2,H*4.9/W/2),land:false}),u=Math.min(W/o.W,H/o.H);return [b.left+W/2+o.P[i][0]*u,b.top+H/2+o.P[i][1]*u]}const Z=T3.R,b=Z.c.getBoundingClientRect(),p=Z.bd.o.P[i],v=new THREE.Vector3(p[0],.18,p[1]).project(Z.cam);return [b.left+(v.x+1)/2*b.width,b.top+(1-v.y)/2*b.height]}""",i)
    def tap(i): p=xy(i); a.pg.mouse.click(*p); a.wait(160)
    def mine(t=60):
        try: a.pg.wait_for_function("PT.done||PT.v&&PT.v.turn===0&&PT.in&&PT.in.L.includes(0)&&!PT.sent",timeout=t*1000); a.wait(250); return not a.ev("!!PT.done")
        except Exception: return False
    for k,o in (('jg',{'m':'std'}),('jg',{'m':'flip'}),('wm',{}),('pg',{'m':'race','s':'full'}),('pg',{'m':'solo','s':'plus'}),('jq',{'m':'an'}),('jq',{'m':'flip'}),('jq',{'m':'ming'})):
        n=f'{T} {k} {o.get("m","")}'; a.ev("async([k,o])=>{sheets.slice().forEach(x=>x.close());await sleep(300);PT.open(k,{o,lv:1});return 0}",[k,o]); 
        if not mine(): ok(n+' 開局',False); continue
        if o.get('m') in ('an','ming') and k=='jq':
            L=a.ev("PT.jqL.slice()"); 
            pr=a.ev("()=>{const L=PT.jqL,H=JQ.HOME[0];for(const i of H)for(const j of H){const x=L[i]%12,y=L[j]%12;if(x!==y&&JQ.legal(x,j)&&JQ.legal(y,i))return [i,j]}}"); tap(pr[0]); ok(n+' 佈陣選取',a.ev("PT.sel[0]")==pr[0],a.ev("PT.sel")); tap(pr[1]); M=a.ev("PT.jqL.slice()"); ok(n+' 佈陣交換',M[pr[0]]==L[pr[1]] and M[pr[1]]==L[pr[0]])
            fl=a.ev("PT.jqL.findIndex((x,i)=>i>29&&x%12===0)"); tap(fl); tap(32); ok(n+' 軍旗不能亂放','軍旗只能放在大本營' in a.ev("document.body.innerText")); a.ev("()=>{PT.sel=[];PT.draw();0}")
            for x in ('alt','mir'): a.pg.click(f'.ptK [data-x={x}]'); a.wait(150)
            ok(n+' 換一組後合法',a.ev("()=>{const L={};JQ.HOME[0].forEach(i=>L[i]=PT.jqL[i]%12);return JQ.okSet(L,0)}")); K=a.ev("PT.jqL.slice()"); a.pg.click('.ptK [data-x=ok]'); a.wait(400); ok(n+' 排好了照我排的',a.ev("PT.H.g.b.slice(30)")==K[30:])
            if not mine(): ok(n+' 開戰',False); continue
        m=a.ev("PT.v.moves.find(m=>m.i==null&&!m.x)||PT.v.moves[0]"); b0=a.ev("JSON.stringify(PT.H.g)")
        if m.get('i') is not None: tap(m['i']); a.wait(300)
        else: tap(m['f']); ok(n+' 選到棋子',a.ev("PT.sel[0]")==m['f'],a.ev("[PT.sel[0],PT.msg]")); tap(m['t'])
        a.wait(200); ok(n+' 走出去',a.ev("JSON.stringify(PT.H.g)")!=b0,m)
        if not mine(): ok(n+' 輪回來',a.ev("!!PT.done")); continue
        a.pg.click('.ptK [data-x=undo]'); a.wait(500); 
        def core(s): import json; g=json.loads(s); return [g.get('b'),g.get('B'),g['turn'],g['quiet'] if 'quiet' in g else 0]
        ok(n+' 悔棋回到原本',core(a.ev("JSON.stringify(PT.H.g)"))==core(b0)); mine(); a.pg.click('.ptK [data-x=hint]')
        try: a.pg.wait_for_function("(PT.hint||[]).length>0",timeout=15000); h=True
        except Exception: h=False
        ok(n+' 提示',h,a.ev("PT.msg")); H=a.ev("PT.hint")
        if h:
            for i in H: tap(i)
            a.wait(300); ok(n+' 照提示走',a.ev("PT.v.turn!==0||PT.H.sn.length>0||!!PT.done"))
        # 不能走的說明
        if mine() and k=='jg' and o['m']=='std':
            i=a.ev("PT.v.b.findIndex((x,i)=>x>=0&&x>>3===PT.v.col[0]&&(x&7)!==0&&JG.NB[i].some(n=>JG.WT[n[0]]&&PT.v.b[n[0]]<0))")
            if i>=0: j=a.ev("i=>JG.NB[i].find(n=>JG.WT[n[0]]&&PT.v.b[n[0]]<0)[0]",i); a.ev("()=>{PT.sel=[];PT.draw();0}"); a.ev("i=>{PT.sel=[i];PT.draw();0}",i); tap(j); ok(n+' 不能下水有說明','下水' in a.ev("document.body.innerText") or '跳不過去' in a.ev("document.body.innerText"))
    E=[e for e in a.err if 'proxy' not in e and 'net::' not in e and 'GL Driver' not in e and 'willRead' not in e]; ok(T+' 沒有錯誤',not E,E[:3]); a.close()
print('問題',bad)
