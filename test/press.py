"""按下去會不會跑位：每個畫面看得到的按鈕，拿 :active 的 transform 蓋上去，中心移動超過 3px 就是會跳走。press.py [寬x高]"""
import sys,re
src=open(__file__.replace('press.py','ui20.py'),encoding='utf-8').read().split("if __name__=='__main__':")[0]; exec(compile(src.replace('__file__',repr(__file__.replace('press.py','ui20.py'))),'ui20','exec'))
PR=r"""()=>{if(!window.__AC){window.__AC=[];const w=R=>{for(const r of R){if(r.selectorText&&/:active/.test(r.selectorText)&&(r.style.transform||r.style.translate||r.style.left||r.style.position||r.style.margin))for(const s of r.selectorText.split(','))if(/:active/.test(s))__AC.push([s.replace(/:active/g,'').trim(),r.style.transform,s.trim()]);if(r.cssRules&&!r.selectorText)w(r.cssRules)}};for(const s of document.styleSheets)try{w(s.cssRules)}catch(e){}}
const O=[];for(const [q,t,raw] of __AC){let L;try{L=document.querySelectorAll(q)}catch(e){continue}for(const e of L){const r=e.getBoundingClientRect();if(!r.width||!r.height||r.right<0||r.left>innerWidth||r.bottom<0||r.top>innerHeight)continue;const o=e.style.transform,tr=e.style.transition;e.style.transition='none';const a=e.getBoundingClientRect();e.style.setProperty('transform',t,'important');const b=e.getBoundingClientRect();e.style.transform=o;e.style.transition=tr;const dx=(b.left+b.right-a.left-a.right)/2,dy=(b.top+b.bottom-a.top-a.bottom)/2;if(Math.abs(dx)>3||Math.abs(dy)>6)O.push(raw+' '+(e.innerText||e.getAttribute('aria-label')||'').trim().slice(0,10)+' '+Math.round(dx)+','+Math.round(dy))}}return [...new Set(O)]}"""
SZ=[tuple(map(int,x.split('x'))) for x in (sys.argv[1] if len(sys.argv)>1 else '356x732').split(',')]; P=None; T={}
for W,H in SZ:
    a=App(W,H,scale=1,p=P); P=a.p; a.ev("S.sound=false;S.voice=false;S.lbOk=2;S.nick='王小明';S.t3d=false;0"); a.ev("async()=>{"+REC+"}"); a.ev("async()=>{"+ST+"}"); a.wait(500)
    for x in a.ev(PR): T.setdefault(x,'home')
    for t in N+L:
        m=t[3] if len(t)>3 else 0
        try: a.ev("async()=>{"+("" if m==2 else X)+t[1]+"}")
        except Exception as e: continue
        a.wait(min(t[2],500))
        try:
            for x in a.ev(PR): T.setdefault(x,f'{W} {t[0]}')
        except Exception as e: pass
    a.b.close()
for k,v in T.items(): print(v,k)
print('會跑位',len(T))
