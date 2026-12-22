"""每張地圖開局：沒有任何地有主人或建築；空地上只有草地和待售牌。lots.py"""
from h import App
from PIL import Image
a=App(356,732,scale=1.5); a.ev("S.voice=false;MO.turn=async()=>{await new Promise(r=>setTimeout(r,6e5))};0"); L=[]
for mp in [k for k in a.ev("Object.keys(MMAP)") if k!="world"]:
    a.ev("mp=>{MO.el&&MO.close();IDB.del('kv','mo:save');const g=MOD.make({map:mp,lap:20,np:4,veh:'car',dice:2},MO.ids(),Math.random);g.started=1;g.first=0;MO.mount(g)}",mp); a.wait(4200)
    print(mp,flush=True,*[a.ev("()=>{const g=MO.g,Z=MO.Z,P=g.T.filter(x=>x.t==='prop');return JSON.stringify({地:P.length,有主人:P.filter(x=>x.own>=0).length,有等級:P.filter(x=>x.lv>0).length,有建築模型:P.filter(x=>Z.B[x.i]&&Z.B[x.i].userData.b).length,待售牌:P.filter(x=>Z.lot&&Z.lot[x.i]).length,每塊零件:[...new Set(P.map(x=>Z.B[x.i].children.length))]})}")])
    a.pg.screenshot(path=f'/tmp/lot_{mp}.png'); L.append(Image.open(f'/tmp/lot_{mp}.png').convert('RGB'))
W,H=L[0].size; S=Image.new('RGB',(W*6,H*2)); [S.paste(m,(i%6*W,i//6*H)) for i,m in enumerate(L)]; S.resize((S.width//2,S.height//2)).save('/tmp/lots.png'); print([e for e in a.err if 'GL Driver' not in e][:4]); a.close()
