"""線上每種牌桌都沒有 AI 提示。python3 test/b17.py"""
import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from h import App
bad=0
for w,h in ((892,412),(412,892)):
    a=App(w,h,scale=1); a.ev("()=>{S.voice=false;S.mjRec=true;S.ptTip=true;S.t3d=false;S.ptSp='fast';NET.send=()=>{};NET.R={code:'1ABCDE',send(){},close(){}};NET.up=true;NET.host=true;S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]))}")
    for k in a.ev("Object.keys(PGS)"):
        a.ev("k=>{PT.el&&(PT.net=null,PT.close());const o=TB[k].opts?PT.optDef(k):{};TN.open(k,o,2);TN.st=true;NET.up=true;NET.R={code:'1ABCDE',send(){},close(){}};PT.open(k,{net:{host:true,o,lv:2,sc:CH.net0(k,o)}})}",k)
        r=[];
        for _ in range(16):
            a.wait(300); r+=a.ev("()=>{const e=PT.el;if(!e)return['沒開桌'];return [...e.querySelectorAll('[data-x=hint],[data-x=tip],[data-x=recs],.rcm,.hnt')].map(x=>x.className+x.textContent).concat(/💡/.test(e.innerText)?['燈泡']:[])}")
        r=sorted(set(r)); print('✗' if r else '✓',w,k,r,a.ev("[!!PT.v,PT.H&&PT.H.g&&!!PT.H.g.bk]")); bad+=len(r)
    a.ev("()=>PT.v&&PT.draw()"); e=[x for x in a.err if 'GL' not in x]; print(e[:3]); bad+=len(e); a.close()
print('失敗',bad); os._exit(0)
