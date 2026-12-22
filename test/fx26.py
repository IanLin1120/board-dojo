"""天罰（劈房子、醫藥費、公益）、祝福、逆轉天命的畫面"""
from h import App
from hud import MK
a=App(356,732,scale=2); a.ev("S.voice=false;S.cast=['wu','ala','man','gin'];0"); a.ev(MK,['tw',.18,'']); a.wait(3500)
a.ev("(()=>{const g=MO.g;g.P.forEach(p=>{p.cell=null;p.skip=0;p.items=[]});g.P[0].cash=900000;g.P.forEach((p,i)=>{p.veh=['cloud','carpet','car','pumpkin'][i]});MO.vset();g.T.filter(x=>x.own===0)[0].lv=5;window.__q=[];MO.rnd=()=>__q.length?__q.shift():.5;MO.sp=()=>1;MO.draw()})()")
def go(js,q,ts,nm):
    a.ev("([j,q])=>{__q=q;eval(j)}",[js,q]); t=0
    for i,x in enumerate(ts): a.wait(x-t); t=x; a.shot(f'{nm}{i}')
    a.wait(3500)
a.ev("(()=>{const g=MO.g;g.T.filter(x=>x.own===2)[0].lv=5;g.T.filter(x=>x.own===2)[0].angel=0;MO.vset()})()")
go("MO.g.wrL=null;MO.wrath()",[0,.9,.1],[1150,1450,2600],'w'); print(a.ev("MO.g.log.slice(-1).map(x=>x.t)"))
go("MO.g.wrL=null;MO.wrath()",[0,.9,.6,.5],[900,1900],'x'); print(a.ev("MO.g.log.slice(-1).map(x=>x.t)"))
go("MO.g.P[1].tn=9;MO.g.P[1].blT=null;MO.luck(MO.g.P[1])",[0,.9,.5,.9],[800],'y'); print(a.ev("MO.g.log.slice(-1).map(x=>x.t)"))
print([e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
