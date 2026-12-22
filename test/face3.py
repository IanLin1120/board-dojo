"""臉部貼圖一覽：face3.py [角色] → 眼睛＋嘴＋腮紅疊在膚色上"""
import sys; from h import App
a=App(1300,900,scale=1); ids=sys.argv[1].split(',')
a.ev("""async ids=>{document.body.innerHTML='';document.body.style.cssText='background:#fff;overflow:auto;display:block';for(const id of ids){const k=CAST.find(c=>c.id===id),F=T3.hface(k),row=document.createElement('div');row.style.cssText='display:flex;gap:2px;margin:2px';for(const m of ['n','joy','sad','mad','wow','zz','laugh','smug','cry','rage','regret','half','wink','glare','puppy']){const mm=F.M[m]?m:{half:'side',wink:'grin',glare:'pout',puppy:'a'}[m],a=F.A.n(),d=document.createElement('div');d.style.cssText='width:84px;height:71px;border-radius:12px;background:'+k.sk;d.innerHTML='';const im=await T3.img(`<svg viewBox="18 28 64 54">${a}${F.E[m]()}${F.M[mm]()}</svg>`,252,213);if(im){im.style.cssText='width:84px;height:71px';d.append(im)}row.append(d)}document.body.append(row)}}""",ids)
a.wait(400); a.shot('c'); print(a.err[:4]); a.close()
