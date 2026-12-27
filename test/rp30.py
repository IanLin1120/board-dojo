"""玩一段再看回放：暗棋（還沒出現、吃掉的棋）、象棋麻將、麻將、大老二。rp30.py [寬x高] [遊戲]"""
import sys; from h import App; from vt import sheet;
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '412x892').split('x')); KS=(sys.argv[2] if len(sys.argv)>2 else 'dk,xm,mj,b2').split(','); a=App(W,H,scale=2); F=[]
a.ev("S.voice=false;S.sound=false;S.nxSec='0';S.rub=false;S.ptSp='fast';S.cast=['man','wu','ala','gin'];S.ptSeen=Object.fromEntries(Object.keys(PGS).map(k=>[k,1]));if(innerWidth>innerHeight)S.oriAll=1;0")
op="""async k=>{const T=TB[k];PT.open(k,{o:T.opts?PT.optDef(k):undefined,resume:null});for(let i=0;i<60&&!PT.v;i++)await sleep(100);await sleep(1500);CLK.afk&&CLK.afk(true);return 0}"""
def cap(n): f=f'/tmp/v28/r_{n}_{W}.png'; a.pg.screenshot(path=f); F.append(f)
for k in KS:
    a.ev(op,k); a.wait(16000); cap(k+'_p')
    if k=='dk': a.ev("()=>{CLK.afk(false)}"); a.wait(1500); a.ev("()=>{const b=[...document.querySelectorAll('.pty button')].find(b=>/還沒出現/.test(b.textContent));b&&b.click()}"); a.wait(900); cap('dk_left'); a.ev("sheets.length>1&&sheets[sheets.length-1].close();0"); a.wait(400)
    a.ev("()=>{window.__c=REC.cur?JSON.parse(JSON.stringify(REC.cur)):null;PT.close()}"); a.wait(500); print(k,'格數',a.ev("__c&&__c.F.length")); a.ev("()=>{RP.open(__c,Math.min(26,__c.F.length-1))}"); a.wait(3500); cap(k+'_r')
    a.ev("()=>{const b=document.querySelector('.rpB [data-x=rphand],.rpB [data-x=rph]');b&&b.click();return b&&b.dataset.x}"); a.wait(700); print(a.ev("[...document.querySelectorAll('.rpB button')].map(b=>b.dataset.x+':'+b.textContent.trim())")); cap(k+'_h'); a.ev("()=>PT.close()"); a.wait(400)
print([e[:200] for e in a.err if 'GL Driver' not in e][:6]); sheet(F,f'/tmp/v28/rp_{W}.jpg',5 if H>W else 3,356 if H>W else 600); a.close()
