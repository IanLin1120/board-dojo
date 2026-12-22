#!/usr/bin/env python3
"""產生七款水墨風 App 圖示：python3 tools/look/make.py。滿版構圖，主體在中央 2/3 安全區。需要 playwright＋Chrome、fonttools、Noto Serif CJK、Pillow"""
import os, json, re, base64, io, sys
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..'); NAME = json.load(open(os.path.join(R, 'app.json'), encoding='utf-8'))['name']
F = next(f for f in TTCollection('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc').fonts if 'TC' in f['name'].getDebugName(1)); GS = F.getGlyphSet(); CM = F.getBestCmap()
def glyph(ch, cx, cy, size, fill, extra=''):
    g = GS[CM[ord(ch)]]; p = SVGPathPen(GS, lambda v: f'{v:.0f}'); g.draw(p); b = BoundsPen(GS); g.draw(b); x0, y0, x1, y1 = b.bounds; k = size / max(x1 - x0, y1 - y0)
    return f'<g transform="translate({cx} {cy}) scale({k:.4f} {-k:.4f}) translate({-(x0 + x1) / 2} {-(y0 + y1) / 2})"><path d="{p.getCommands()}" fill="{fill}" {extra}/></g>'
DEF = '''<filter id="gr" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .2  0 0 0 0 .15  0 0 0 .5 -.18"/></filter><filter id="wash" x="-20%" y="-40%" width="140%" height="180%"><feTurbulence type="fractalNoise" baseFrequency=".011 .03" numOctaves="3" seed="{s}"/><feDisplacementMap in="SourceGraphic" scale="26"/><feGaussianBlur stdDeviation="1.1"/></filter><filter id="b4" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="4"/></filter><filter id="b12" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="11"/></filter><filter id="b30" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="26"/></filter>'''
RG = lambda i, st, cx=.34, cy=.27, r=.86: f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in st) + '</radialGradient>'
LG = lambda i, st, x=0, y=1: f'<linearGradient id="{i}" x1="0" y1="0" x2="{x}" y2="{y}">' + ''.join(f'<stop offset="{o}" stop-color="{c}" {"" if len(s) < 3 else f"stop-opacity=%s" % repr(str(s[2]))}/>' for s in st for o, c in [s[:2]]) + '</linearGradient>'
H1 = 'M-40 330c60-34 96-92 150-104 40-8 58 48 104 52 62 4 92-104 156-110 60-4 84 78 190 92V560H-40z'; H2 = 'M-40 392c70-60 120-26 196-74 70-46 112-8 170-42 70-42 130-4 230-46V560H-40z'; H3 = 'M-40 448c96-46 160-10 240-46 86-40 176-6 360-66V560H-40z'
def land(sky, hills, sun, seed=3, sx=352, sy=150, sr=36, glow='#fff'):
    """天空＋三層淡墨遠山＋山間的霧＋一輪日月"""
    d = LG('sk', sky) + ''.join(LG(f'h{i}', [(0, c, o), (.62, c, o * .42), (1, c, o * .75)]) for i, (c, o) in enumerate(hills)); b = '<rect width="512" height="512" fill="url(#sk)"/>'
    b += f'<circle cx="{sx}" cy="{sy}" r="{sr * 2.3}" fill="{glow}" opacity=".34" filter="url(#b30)"/><circle cx="{sx}" cy="{sy}" r="{sr}" fill="{sun}"/>' + ''.join(f'<path d="{p}" fill="url(#h{i})" filter="url(#wash)"/><ellipse cx="{200 + i * 90}" cy="{352 + i * 50}" rx="260" ry="20" fill="{glow}" opacity=".26" filter="url(#b12)"/>' for i, p in enumerate((H1, H2, H3)))
    return d, b, seed
def doc(L, defs, body, grain=.34): d, b, s = L; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs>{DEF.replace("{s}", str(s))}{d}{defs}</defs>{b}{body}<rect width="512" height="512" filter="url(#gr)" opacity="{grain}"/></svg>'
sh = lambda x, y, rx, ry, o=.34, c='#1c140c': f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#b12)"/>'
INK = [(0, '#a39c93'), (.26, '#4b4641'), (1, '#0c0a09')]; PRL = [(0, '#ffffff'), (.6, '#f5efe3'), (1, '#b9af9b')]; WD = [(0, '#fff7e4'), (.62, '#efd3a0'), (1, '#c4955a')]
ball = lambda x, y, r, g, rim='#fff', o=.28: sh(x + r * .12, y + r * .62, r * .95, r * .55) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{g})"/><path d="M{x - r * .74} {y + r * .42}A{r * .86} {r * .86} 0 0 0 {x + r * .74} {y + r * .42}" fill="none" stroke="{rim}" stroke-width="{r * .05:.1f}" stroke-linecap="round" opacity="{o}"/>'
def xq(x, y, r, ch='帥', c='#a92319'): return sh(x + r * .08, y + r * .5, r * 1.0, r * .68, .4) + f'<circle cx="{x}" cy="{y + r * .085}" r="{r}" fill="#93622f"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#wd)"/><circle cx="{x}" cy="{y}" r="{r * .8}" fill="none" stroke="{c}" stroke-width="{r * .05:.1f}" opacity=".92"/>' + glyph(ch, x, y, r * 1.02, c)
def tile(x, y, w, a, inner, back='#2d7f5a'): h = w * 1.34; return f'<g transform="translate({x} {y}) rotate({a})"><rect x="{-w / 2 + 8}" y="{-h / 2 + 22}" width="{w}" height="{h}" rx="{w * .15}" fill="#0c2018" opacity=".42" filter="url(#b12)"/><rect x="{-w / 2}" y="{-h / 2 + w * .1}" width="{w}" height="{h}" rx="{w * .15}" fill="{back}"/><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="{w * .15}" fill="url(#tl)"/><rect x="{-w / 2 + 3}" y="{-h / 2 + 3}" width="{w - 6}" height="{h - 6}" rx="{w * .13}" fill="none" stroke="#fff" stroke-width="3" opacity=".75"/>{inner}</g>'
TL = LG('tl', [(0, '#fffef9'), (.6, '#f8f1e0'), (1, '#dfd2b6')], .7, 1)
HEAD = 'M30 92C30 74 44 66 47 54 41 58 33 59 27 63 22 67 16 68 12 63 8 58 10 52 14 47 20 39 24 32 31 25 33 19 34 13 35 6 40 8 45 13 48 18 68 20 80 38 80 60 80 73 77 82 76 92Z'
MN = 'M48 18C68 20 80 38 80 60 80 73 77 82 76 92H66C70 74 70 44 45 24Z'
SP = 'M0-50C10-32 40-16 40 8 40 26 20 32 7 19 8 30 12 38 20 43H-20C-12 38-8 30-7 19-20 32-40 26-40 8-40-16-10-32 0-50Z'; HT = 'M0 46C-9 30-44 12-44-14-44-38-12-44 0-22 12-44 44-38 44-14 44 12 9 30 0 46Z'
IC = []
# 0 四藝同遊：晨光裡的圍棋、象棋、麻將
IC.append(('四藝同遊', doc(land([(0, '#fbe9cd'), (.55, '#f2d3ab'), (1, '#d9ad84')], [('#b98a68', .5), ('#8d6a55', .55), ('#5d4a41', .62)], '#d2553a', 5, 350, 146, 30, '#fff4dc'), RG('ink', INK) + RG('prl', PRL) + RG('wd', WD) + TL, tile(312, 222, 92, 9, glyph('中', 0, 0, 62, '#b3261c')) + xq(206, 238, 66) + ball(206, 338, 46, 'ink') + ball(306, 336, 46, 'prl', '#8d8068', .35))))
IC.append(None)
# 2 朱紅帥印：晚霞、金月
IC.append(('朱霞帥印', doc(land([(0, '#f7c9a4'), (.5, '#df7d5c'), (1, '#8f2a22')], [('#a53b2d', .55), ('#7c211b', .62), ('#4a100f', .72)], '#ffe3a3', 8, 342, 160, 36, '#ffe0b0'), RG('wd', WD), xq(244, 272, 112))))
# 3 靛夜騎士：月下白馬
IC.append(('月夜騎士', doc(land([(0, '#1f3557'), (.5, '#4c6d97'), (1, '#a9bfd2')], [('#34527a', .62), ('#233c60', .7), ('#13243f', .8)], '#f6efd9', 12, 300, 196, 92, '#cfe0f5'), LG('kn', [(0, '#ffffff'), (.5, '#f1eee6'), (1, '#b9c0cc')], .8, 1) + LG('mn', [(0, '#c9d3e2'), (1, '#8093b0')], .4, 1), sh(262, 402, 100, 20, .5, '#060d1a') + f'<g transform="translate(140 128) scale(2.62)"><path d="{HEAD}" fill="#0c1a30" opacity=".4" transform="translate(3 4)" filter="url(#b4)"/><path d="{HEAD}" fill="url(#kn)"/><path d="{MN}" fill="url(#mn)"/><path d="M50 28C62 36 68 50 68 64M56 24C70 34 75 50 75 68" fill="none" stroke="#fff" stroke-width="1.300" stroke-linecap="round" opacity=".6"/><circle cx="33" cy="35" r="2.700" fill="#1b2a44"/><path d="M14 57q3 2.500 7 .5" fill="none" stroke="#74829a" stroke-width="1.600" stroke-linecap="round"/><rect x="22" y="92" width="62" height="9" rx="4.500" fill="url(#kn)"/><path d="M26 100.500H80" stroke="#7f8ea8" stroke-width="1.200" opacity=".6"/></g>')))
# 4 翠谷牌影
IC.append(('翠谷牌影', doc(land([(0, '#e6efd9'), (.5, '#a9cbb0'), (1, '#4f8a70')], [('#6ea488', .6), ('#3f7a62', .66), ('#1d4c3d', .78)], '#f4d27a', 17, 340, 156, 32, '#fffbe0'), TL, tile(204, 272, 118, -9, glyph('發', 0, 0, 84, '#1f7a4c'), '#2d7f5a') + tile(310, 282, 118, 8, glyph('中', 0, 0, 84, '#b3261c'), '#2d7f5a'))))
# 5 紫暮花牌
card = lambda x, y, a, s, c, n: f'<g transform="translate({x} {y}) rotate({a})"><rect x="-56" y="-72" width="128" height="178" rx="17" fill="#180a24" opacity=".42" filter="url(#b12)"/><rect x="-64" y="-89" width="128" height="178" rx="17" fill="url(#tl)"/><rect x="-61" y="-86" width="122" height="172" rx="15" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>{glyph(n, -42, -64, 23, c)}<path d="{s}" fill="{c}" transform="translate(2 8) scale(1.06)"/></g>'
IC.append(('紫暮花牌', doc(land([(0, '#f3d3d6'), (.48, '#b98bb4'), (1, '#4f3570')], [('#8d649c', .58), ('#5d3f7c', .66), ('#2f1d4d', .78)], '#ffe9b5', 23, 338, 152, 32, '#ffeede'), TL, card(206, 270, -13, HT, '#b3263a', 'K') + card(306, 276, 9, SP, '#231b2e', 'A'))))
# 6 琉璃三珠：跳棋
IC.append(('琉璃三珠', doc(land([(0, '#e4eef0'), (.5, '#a5c6cd'), (1, '#55838f')], [('#7fa7b0', .58), ('#4d7c88', .64), ('#264a56', .76)], '#e8835c', 29, 344, 162, 30, '#ffffff'), RG('r1', [(0, '#ffd9cc'), (.3, '#e0644e'), (1, '#7d1a17')]) + RG('r2', [(0, '#fff6d8'), (.34, '#efbf52'), (1, '#9a6415')]) + RG('r3', [(0, '#d5f5e4'), (.32, '#3f9f7d'), (1, '#0e4738')]), ball(256, 206, 62, 'r2', o=.45) + ball(194, 308, 66, 'r1', o=.45) + ball(320, 312, 66, 'r3', o=.45))))
L = json.load(open(os.path.join(R, 'web', 'look.json'), encoding='utf-8')); old = [x for x in L['icons'] if x[0] == '水墨雙子'][0][1]; IC[1] = ('水墨雙子', old.replace('viewBox="85 85 342 342"', 'viewBox="0 0 512 512"'))
from playwright.sync_api import sync_playwright
RES = os.path.join(R, 'app', 'src', 'main', 'res'); PNG = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); g = b.new_page(viewport={'width': 1024, 'height': 1024})
    for n, s in IC: g.set_content('<style>*{margin:0}svg{width:1024px;height:1024px;display:block}</style>' + s); PNG.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    b.close()
crop = lambda m, z: m.crop((170, 170, 854, 854)).resize((z, z), Image.LANCZOS)
def b64(m, z): f = io.BytesIO(); crop(m, z).save(f, 'WEBP', quality=86, method=6); return base64.b64encode(f.getvalue()).decode()
if '--preview' in sys.argv:
    from PIL import ImageDraw
    q = Image.new('RGB', (1540, 560), 'white')
    for i, m in enumerate(PNG):
        a = Image.new('L', (640, 640)); ImageDraw.Draw(a).rounded_rectangle((0, 0, 639, 639), 145, fill=255); q.paste(crop(m, 210), (i * 220 + 5, 5), a.resize((210, 210), Image.LANCZOS)); a = Image.new('L', (640, 640)); ImageDraw.Draw(a).ellipse((0, 0, 639, 639), fill=255); q.paste(crop(m, 210), (i * 220 + 5, 225), a.resize((210, 210), Image.LANCZOS)); q.paste(crop(m, 72), (i * 220 + 70, 460))
    q.save('/tmp/ic.png'); sys.exit()
json.dump({'icons': [[n, old if i == 1 else f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 100 100"><image width="100" height="100" xlink:href="data:image/webp;base64,{b64(PNG[i], 288)}"/></svg>'] for i, (n, s) in enumerate(IC)]}, open(os.path.join(R, 'web', 'look.json'), 'w', encoding='utf-8'), ensure_ascii=False)
for i, m in enumerate(PNG):
    m.resize((432, 432), Image.LANCZOS).save(f'{RES}/drawable-xxxhdpi/ic_full{i}.png', optimize=True)
    open(f'{RES}/mipmap-anydpi-v26/ic_l{i}.xml', 'w').write(f'<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@drawable/ic_full{i}"/><foreground android:drawable="@android:color/transparent"/></adaptive-icon>')
# 預設圖示（新安裝、網頁、iPhone 主畫面）：四藝同遊
M = PNG[0]; M.resize((432, 432), Image.LANCZOS).save(f'{RES}/drawable-xxxhdpi/ic_full.png', optimize=True)
for d, z in (('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)): crop(M, z).save(f'{RES}/mipmap-{d}/ic_launcher.png')
for z in (180, 192, 512): crop(M, z).save(os.path.join(R, 'web', f'icon-{z}.png'), optimize=True)
M.resize((512, 512), Image.LANCZOS).save(os.path.join(R, 'web', 'icon-mask.png'), optimize=True); open(os.path.join(R, 'tools', 'icon.svg'), 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 100 100"><image width="100" height="100" xlink:href="data:image/webp;base64,{b64(M, 480)}"/></svg>')
open(RES + '/values/strings.xml', 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="utf-8"?>\n<resources><string name="app_name">{NAME}</string></resources>\n')
# 舊版可以選 5 個名稱，桌面捷徑對應 L{名稱}{圖示}；別名要全部留著，舊使用者的捷徑才不會消失，但名稱一律相同
al = ''.join(f'''        <activity-alias android:name="com.ian.boarddojo.L{i}{j}" android:targetActivity="com.ian.boarddojo.MainActivity" android:exported="true" android:enabled="{'true' if i == j == 0 else 'false'}" android:label="@string/app_name" android:icon="@mipmap/ic_l{j}" android:roundIcon="@mipmap/ic_l{j}">
            <intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter>
        </activity-alias>\n''' for i in range(5) for j in (range(len(IC)) if i == 0 else range(5)))
P = os.path.join(R, 'app', 'src', 'main', 'AndroidManifest.xml'); m = open(P, encoding='utf-8').read(); m = re.sub(r'        <!-- LOOK -->.*<!-- /LOOK -->\n', lambda x: '        <!-- LOOK -->\n' + al + '        <!-- /LOOK -->\n', m, flags=re.S); open(P, 'w', encoding='utf-8').write(m)
