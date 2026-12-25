"""象棋棋子的正體字：從 Noto Serif CJK TC Bold（SIL OFL 授權）取出字形外框，存成 web/parts/b_xqart.js。這樣每支手機看到的都是同一種正體字。用法：xqart.py [字型檔]"""
import sys, json, os
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F = sys.argv[1] if len(sys.argv) > 1 else '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
f = next(x for x in TTCollection(F).fonts if 'TC' in x['name'].getDebugName(1)); cm = f.getBestCmap(); gs = f.getGlyphSet(); O = {}
for ch in '帥仕相俥傌炮兵將士象車馬包卒楚河漢界':
    p = SVGPathPen(gs, ntos=lambda v: str(int(round(v)))); gs[cm[ord(ch)]].draw(TransformPen(p, (.1, 0, 0, -.1, -50, 38)))   # 字框 100，中心在 0,0
    O[ch] = p.getCommands()
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'parts', 'b_xqart.js')
open(P, 'w', encoding='utf-8').write('/* 象棋字形（Noto Serif CJK TC，SIL OFL 1.1），由 tools/xqart.py 產生 */\nconst XQG = ' + json.dumps(O, ensure_ascii=False, separators=(',', ':')) + ';\n'); print(sum(map(len, O.values())))
