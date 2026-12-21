from h import App
a=App(412,892,scale=2); a.ev("IDB.del('kv','mo:save');S.voice=false")
print(a.ev("""(()=>{const out={};for(const mk of Object.keys(MMAP)){const g=MOD.make({map:mk,lap:20,np:4,dice:2},MO.ids(),Math.random);MO.g=g;const L=MO.lay(g);const pads=[];g.T.forEach((x,i)=>{if(x.t==='prop')pads.push([L.P[i][0]+L.B[i][0]*1.6,L.P[i][1]+L.B[i][1]*1.6])});let bad=0;const ch=(a,b)=>Math.max(Math.abs(a[0]-b[0]),Math.abs(a[1]-b[1]));pads.forEach((p,j)=>{pads.forEach((q,k)=>{if(k>j&&ch(p,q)<1.3)bad++});L.P.forEach(t=>{if(ch(p,t)<1.5)bad++});});out[mk]=bad}MO.g=null;return out})()"""))
a.ev("MO.sp=()=>.15;MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1,veh:'car'})")
for i in range(60):
    a.wait(1000)
    if a.ev("!!MO.rq"): break
a.ev("MO.g.P[0].items=['charm','force','dbl'];MO.Z.dn=.75;MO.bar()"); a.wait(2000); a.shot('n1')
a.ev("$('[data-nd=\"1\"]').click()"); a.wait(400); a.shot('n2')
a.ev("MO.rq&&(MO.rq.left=99);MO.disaster('god',MO.g.P[1])"); a.wait(1300); a.shot('n3'); a.wait(7000)
a.ev("MO.disaster('jinx',MO.g.P[1])"); a.wait(1600); a.shot('n4'); a.wait(6000)
print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
