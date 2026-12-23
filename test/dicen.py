"""夜晚骰子的點數發光：白天、晚上各拍一張，兩組角色"""
from vt import *; from PIL import Image; from hud import MK
a=VA(356,732,scale=3); a.ev("S.voice=false;S.sound=false;0"); F=[]
a.ev("IDB.del('kv','mo:save');MO.start({map:'tw',lap:20,dice:2,np:4,lv:2,catch:1});0"); a.wait(5500); a.on(); a.step(3000,50)
for dn,turn,D in ((.2,0,[3,5]),(.75,0,[3,5]),(.75,1,[6,1]),(.75,2,[2,4]),(.75,3,[4,1])):
    a.ev("([dn,t])=>{MO.tok++;MO.turn=async()=>{};const Z=MO.Z;const n=MO.nightTick;if(!window.__nt){window.__nt=1;const sk=MO.sky;MO.sky=d=>{if(window.__dn!=null)MO.Z.dn=window.__dn;return sk(d)}}window.__dn=dn;Z.dn=dn;MO.g.turn=t;MO.focus(t,true);MO.draw()}",[dn,turn]); a.step(2600,50)
    a.ev("D=>{MO.dice(D)}",D); a.step(1500,33); a.ev("__T.pic()"); a.shot('dn%d'%len(F)); F.append('/tmp/s_dn%d.png'%len(F)); print(dn,a.ev("[MO.N.k,MO.Z.dice.map(d=>[d.visible,d.material[0].emissiveIntensity])]")); a.step(3000,50)
print([e[:260] for e in a.err if 'GL Driver' not in e][:4]); a.close()
c=Image.new('RGB',(5*360,480))
for i,f in enumerate(F): I=Image.open(f).convert('RGB'); c.paste(I.crop((390,720,390+540,720+720)).resize((360,480)),(i*360,0))
c.save('/tmp/s_c.jpg',quality=88)
