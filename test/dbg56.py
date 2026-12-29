from h import App
a=App(412,892,scale=1)
a.ev("""Upd.getJson=async n=>n==='apks.json'?[{v:'3.4.0',file:'a.apk',date:'2026-12-21',size:18500000,notes:"v3.4.0\\n・撲克牌類直式：德州撲克的公共牌往上移、縮小一點；左右兩家的牌往桌心收\\n・環遊地王介面重新排版：玩家卡精簡\\n・角色語音依遊戲種類：環遊地王不講牌和棋\\n・環遊地王夜晚角色更亮"},{v:'3.3.0',file:'b.apk',date:'2026-12-21',size:18000000,notes:"v3.3.0\\n・牌桌標題列：常用的按鈕留在外面\\n・環遊地王：夜間角色會發光；格子置中\\n・世界末日：第 6～8 圈一定出現一次"}]:{};setTimeout(()=>Upd.releases(),0);0""")
a.wait(1500); a.shot('rel'); print([e for e in a.err if 'GL' not in e][:3]); a.close()
