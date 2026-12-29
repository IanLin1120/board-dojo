"""環遊地王直式版面：多種手機尺寸 × 字體比較寬、字很多的情況。port26.py [尺寸] [狀態] [字距em]"""
import sys; from h import App
from hud import MK
from land26 import AU
LONG="(()=>{const g=MO.g;g.nn=['阿里山神木爺爺','Alexander','小美麗人生','孫悟空大聖'];g.P[0].cash=12345600;g.P[2].cash=98765400;g.P[0].items=['builder','rob','free'];const L=Object.keys(MOD.ITEMS||{});g.pot=1234500;g.P.forEach(p=>p.laps=18);MO.draw()})()"
ST={'w':"MO.rq=null;MO.draw()",
't':"(()=>{const g=MO.g;g.turn=0;MO.focus(0);MO.rq={p:g.P[0],aim:0,st:'idle',nd:2,res(){}};MO.draw()})()",
'7':"(()=>{MO.rq.aim=8;MO.draw()})()",
'1':"(()=>{MO.rq.nd=1;MO.rq.aim=3;MO.draw()})()",
'k':"(()=>{MO.rq.nd=2;MO.rq.aim=-1;MO.g.P[0].dk=1;MO.draw()})()",
'h':"(()=>{MO.g.P[0].dk=2;MO.draw()})()",
'o':"(()=>{MO.g.P[0].dk=0;MO.psOp=1;MO.pkUp()})()",
'b':"(()=>{MO.psOp=0;MO.draw();MO.banner('🏠 未來美術館（一棟）是柴柴的地・連 2 塊 ×1.7<br>過路費 <b>$5,810</b>',9000);MO.bubble(1,'哈哈，謝謝你的過路費啦')})()",
'a':"(()=>{document.querySelectorAll('.moSay,.moBn').forEach(x=>x.remove());MO.view='a'})()"}
if __name__=='__main__':
  Z=eval(sys.argv[1]) if len(sys.argv)>1 else [(356,732)]; S=sys.argv[2] if len(sys.argv)>2 else 'wt71khoba'; LS=sys.argv[3] if len(sys.argv)>3 else ''
  for w,h in Z:
    a=App(w,h,scale=2); a.ev(MK,['tw',.2,'']); a.wait(6000)
    if LS: a.ev("x=>{const s=document.createElement('style');s.textContent=`#mo7,#mo7 *{letter-spacing:${x}em!important}`;document.head.append(s)}",LS); a.ev(LONG)
    a.ev("MO.msNew();MO.draw();1"); print(w,h,'字距',LS)
    for s in S:
        a.ev(ST[s]+';1'); a.wait(2600 if s=='a' else 700 if s=='b' else 1200)
        r=a.ev(AU); a.pg.screenshot(path=f'/tmp/p26_{w}{"L" if LS else ""}_{s}.png'); print(' ',s,{k:v[:6] for k,v in r.items() if v} or 'OK',flush=True)
    print([e for e in a.err if 'GL Driver' not in e][:3]); a.close()
