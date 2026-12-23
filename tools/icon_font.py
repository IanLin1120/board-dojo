"""把介面上用的表情符號換成同一套線條圖示：取 Lucide（ISC 授權）的字型，只留下用得到的字，碼位改成表情符號的碼位。
用法：icon_font.py <lucide-static 解壓縮的資料夾> → web/icon.woff2.b64、web/icon.json（對照表）"""
import sys,json,base64,io,os
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
H=os.path.dirname(os.path.abspath(__file__)); SRC=sys.argv[1]
M={'⚠':'triangle-alert','💡':'lightbulb','🎯':'target','🎉':'party-popper','🔄':'refresh-cw','✨':'sparkles','⚡':'zap','🎲':'dices','💬':'message-circle','⚔':'swords','🌐':'globe','🤖':'bot','🤝':'handshake','🔍':'search','🔎':'search','✏':'pencil','⚖':'scale','🏠':'house','🧩':'puzzle','🧠':'brain','📷':'camera','🛍':'shopping-bag','📊':'chart-column','📈':'trending-up','📉':'trending-down','🚪':'door-open','🔗':'link','🧮':'calculator','📚':'library','🀄':'wallet-cards','👋':'hand','✋':'hand','👁':'eye','🗺':'map','📤':'upload','📥':'download','⬇':'download','⬆':'upload','📋':'clipboard-list','📱':'smartphone','🎁':'gift','🎭':'drama','💾':'save','⏱':'timer','⏰':'alarm-clock','⏳':'hourglass','↩':'undo-2','↪':'redo-2','📜':'scroll-text','📃':'file-text','❓':'circle-question-mark','🎓':'graduation-cap','👥':'users','🎮':'gamepad-2','🎤':'mic','📖':'book-open','📘':'book-open','📕':'notebook-pen','📝':'notebook-pen','🚫':'ban','🎨':'palette','🎬':'clapperboard','🎥':'video','📼':'cassette-tape','👆':'pointer','👇':'pointer','👉':'pointer','🔀':'shuffle','✉':'mail','📢':'megaphone','📣':'megaphone','🔊':'volume-2','🔇':'volume-off','🗂':'folders','📂':'folder-open','📁':'folder','🔧':'wrench','⚙':'settings','🔁':'repeat','🔳':'qr-code','🗑':'trash-2','🔢':'hash','📅':'calendar-days','↔':'move-horizontal','📐':'ruler','📏':'ruler','🧭':'compass','🏳':'flag','🏁':'flag','🚩':'flag','⏭':'skip-forward','⏮':'skip-back','⏸':'pause','▶':'+play','⏩':'fast-forward','⌨':'keyboard','🪑':'armchair','🔔':'bell','🔒':'lock','🔓':'lock-open','🔐':'key-round','🏘':'house-plus','🏆':'trophy','🏅':'medal','🎖':'medal','⭐':'+star','★':'+star','☆':'star','📡':'radar','📶':'signal','🖼':'image','🔭':'telescope','🧹':'eraser','⌫':'delete','📌':'pin','📍':'map-pin','🃏':'spade','♟':'chess-pawn','💰':'coins','🪙':'coins','💵':'banknote','🍀':'clover','🕊':'bird','🛡':'shield','🏦':'landmark','📦':'package','🖥':'monitor','🌱':'sprout','🌿':'leaf','🔥':'flame','👑':'crown','✕':'x','✖':'x','✓':'check','✅':'circle-check-big','❌':'circle-x','➕':'plus','👏':'party-popper','🙋':'hand','💪':'dumbbell','🔖':'bookmark','🛟':'life-buoy','🧾':'receipt-text','🎞':'film','↺':'rotate-ccw','🪪':'id-card','🕘':'history','💥':'badge-alert','🂠':'rectangle-vertical','🌳':'git-fork','🚨':'siren','🧱':'brick-wall','🍴':'utensils','🛣':'route','🐎':'chess-knight','🚶':'footprints','👣':'footprints','🪤':'crosshair','🌊':'waves','💸':'banknote','🚀':'rocket','➡':'arrow-right','🏯':'castle','🏰':'castle','🗼':'tower-control','✂':'scissors','🤫':'volume-off','☠':'skull','💀':'skull','🎣':'fish-symbol','🌫':'cloud-fog','🧘':'graduation-cap','👍':'thumbs-up','🙈':'eye-off','🫧':'droplets','🔦':'flashlight','👻':'ghost','🤔':'circle-question-mark','◀':'+play'}
FILL=[k for k,v in M.items() if v[0]=='+']; M={k:v.lstrip('+') for k,v in M.items()}  # 前面有 + 的畫成實心
cp=json.load(open(f'{SRC}/font/codepoints.json')); miss=[(k,v) for k,v in M.items() if v not in cp]
if miss: print('沒有這些圖示',miss)
f=TTFont(f'{SRC}/font/lucide.ttf')
for t in ('GSUB','GPOS','GDEF'):
    if t in f.reader.tables: del f[t]
cm=f.getBestCmap(); need={k:cm[cp[v]] for k,v in M.items() if v in cp}
o=subset.Options(); o.glyph_names=False; o.layout_features=[]; o.name_IDs=[1,2]; o.notdef_outline=True; o.hinting=False
s=subset.Subsetter(o); s.populate(unicodes=[cp[v] for v in M.values() if v in cp]); s.subset(f)
cm2=f.getBestCmap(); inv={}; 
for k,v in M.items():
    if v in cp: inv[ord(k)]=cm2[cp[v]]
U=f['head'].unitsPerEm; S=1.16; gs=f.getGlyphSet(); new={}
h=f['hhea']; base=(h.ascent+h.descent)/2
for g in set(inv.values()):
    p=TTGlyphPen(None); w=f['hmtx'][g][0]; b=f['glyf'][g]; b.recalcBounds(f['glyf'])
    # 放大一點、以大寫字的中線對齊
    cy=U*.36; cx=w/2; my=(h.ascent+h.descent)/2
    gs[g].draw(TransformPen(p,(S,0,0,S,U*.6-cx*S,cy-my*S))); new[g]=p.glyph()
for g,x in new.items(): f['glyf'][g]=x; f['hmtx'][g]=(int(U*1.2),0)
for g in new: x=f['glyf'][g]; x.recalcBounds(f['glyf']); f['hmtx'][g]=(int(U*1.2),getattr(x,'xMin',0))
# 實心版：只留最外圈的輪廓
from fontTools.pens.recordingPen import RecordingPen
G0={ord(k):inv[ord(k)] for k in FILL}
for k in FILL:
    g=G0[ord(k)]; r=RecordingPen(); f['glyf'][g].draw(r,f['glyf']); C=[]; cur=[]
    for op in r.value:
        cur.append(op)
        if op[0] in('closePath','endPath'): C.append(cur); cur=[]
    def sz(c): X=[pt[0] for o,a in c for pt in a if pt]; Y=[pt[1] for o,a in c for pt in a if pt]; return (max(X)-min(X))*(max(Y)-min(Y))
    p=TTGlyphPen(None)
    q=TransformPen(p,(-1,0,0,1,int(U*1.2),0)) if k=='◀' else p
    for op,ar in max(C,key=sz): getattr(q,op)(*ar)
    n='solid%04x'%ord(k); G=p.glyph(); f.setGlyphOrder(f.getGlyphOrder()+[n]); f['glyf'].glyphs[n]=G; f['glyf'].glyphOrder=f.getGlyphOrder(); G.recalcBounds(f['glyf']); f['hmtx'][n]=(int(U*1.2),G.xMin); inv[ord(k)]=n
f['maxp'].numGlyphs=len(f.getGlyphOrder())
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
t=CmapSubtable.newSubtable(12); t.platformID=3; t.platEncID=10; t.language=0; t.format=12; t.reserved=0; t.length=0; t.nGroups=0; t.cmap=inv
t4=CmapSubtable.newSubtable(4); t4.platformID=3; t4.platEncID=1; t4.language=0; t4.cmap={k:v for k,v in inv.items() if k<65536}
# 帶「表情符號樣式」記號（U+FE0F）的寫法也用同一個圖示
v=CmapSubtable.newSubtable(14); v.platformID=0; v.platEncID=5; v.language=0; v.format=14; v.length=0; v.numVarSelectorRecords=1; v.cmap={}; v.uvsDict={0xFE0F:[(k,None) for k in sorted(inv)]}
t0=CmapSubtable.newSubtable(4); t0.platformID=0; t0.platEncID=3; t0.language=0; t0.cmap=dict(t4.cmap)
f['cmap'].tables=[t0,v,t4,t]
for r in f['name'].names: r.string='BDIcon' if r.nameID in(1,4,6) else 'Regular'
f['hhea'].ascent=int(U*.9); f['hhea'].descent=int(-U*.2); f['OS/2'].sTypoAscender=int(U*.9); f['OS/2'].sTypoDescender=int(-U*.2); f['OS/2'].usWinAscent=int(U*1.1); f['OS/2'].usWinDescent=int(U*.3)
f.flavor='woff2'; b=io.BytesIO(); f.save(b); d=b.getvalue(); open(f'{H}/../web/icon.woff2.b64','w').write(base64.b64encode(d).decode()); print(len(inv),'個圖示',len(d),'bytes'); import subprocess; subprocess.run([sys.executable,f'{H}/icon_center.py'])
