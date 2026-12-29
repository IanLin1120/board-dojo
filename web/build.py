#!/usr/bin/env python3
"""組合單檔網頁：python3 web/build.py  →  web/dist/，並複製到 APK 的 assets。AI 引擎包在同一個 HTML 裡，線上更新就能升級"""
import os, shutil, json, hashlib
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, '..')
ver = os.environ.get('VER') or open(os.path.join(root, 'VERSION')).read().strip(); cfg = json.load(open(os.path.join(root, 'app.json'), encoding='utf-8'))
R = lambda *p: open(os.path.join(here, *p), encoding='utf-8').read()
eng = '\n'.join(R('eng', n + '.js') for n in ['e0_search', 'e1_chess', 'e2_xq', 'e3_go', 'e4_mj', 'e5_gen', 'e6_card', 'e7_table', 'e8_dark', 'e9_more', 'e10_gomoku', 'e11_holdem', 'e12_bonus', 'e13_boards', 'e15_dark', 'e14_gen', 'e16_cards', 'e17_boards', 'e18_tiles'])
import base64, glob
WASM = {k: base64.b64encode(open(os.path.join(here, 'wasm', f), 'rb').read()).decode() for k, f in (('othello', 'othello.wasm'), ('checkers', 'checkers.wasm'), ('gomoku', 'gomoku.wasm'), ('life', 'life.wasm'), ('ow', 'othello.bin')) if os.path.exists(os.path.join(here, 'wasm', f))}
order = ['a_core', 'b_icons', 'b_ik', 'c_engine', 'c_native', 'd_games', 'd_board', 'e_explain', 'e_new', 'f_table', 'g_play', 'g_res44', 'h_mjui', 'i_rec', 'j_ana', 'l_data_a_go', 'l_data_cl', 'l_data_joseki', 'l_data_jov', 'm_pz_data', 'm_pz_nb', 'l_data_nb', 'n_pz', 'n_tree', 'n_daily', 'l_data_gt', 'l_data_fu', 'o_jo43', 'o_learn', 'o_sec','o_net', 'o_guide', 'b_xqart', 'p_xqart', 'p_look', 'r_cast', 'r_face', 'r_3d', 'r_doll', 'r_doll2', 's_party', 's_gomoku', 's_holdem', 's_hx', 's_tnet', 's_room', 's_mono_d', 's_mono_m', 's_mono', 's_mono3', 's_mono4', 's_mono5', 's_mono6', 's_mono7', 's_mono8', 's_mono9', 's_mono10', 's_mono11', 's_mono12', 's_mono13', 's_mono14', 's_mono15', 's_mono16', 's_mono17', 's_mono18', 's_mono19', 's_mono20', 's_mono21', 's_mono22', 's_mono23', 's_mono24', 's_mono25', 's_mono26', 's_mono27', 's_mono28', 's_mono29', 's_mono30', 's_mono31', 's_mono32', 's_mono33', 's_mono34', 's_mono35', 's_mono36', 's_mono37', 's_mono38', 's_mono39', 's_mono40', 's_mono41', 's_mono42','s_mono43','s_mono44', 's_mono45', 's_mono46', 's_mono47','s_mono48','s_mono49','s_mono50','s_mono51','s_mono52','s_lm44','s_mono53','s_mono54','s_mono55','s_mono56','s_mono57','s_mono58','s_mono59','s_mono60','s_mono61', 's_mono62', 's_gnd', 's_gnd2', 's_gnd3', 's_gnd4', 's_gnd5', 's_gnd6','s_gnd7','s_gnd8', 's_lava', 's_mono63', 's_spur', 's_mono64', 's_mono65', 's_mono66', 's_mono67', 's_mono68','s_mg29','s_mono69','s_mono70','s_mono71','s_mono72','s_mono73', 's_mono74', 's_dice27', 's_pause26', 's_land26', 's_trip27', 's_z3', 's_v28', 's_mono75', 's_sit32', 's_gc33', 's_vox34', 's_dice35', 's_beat36', 't_rec', 't_hand', 's_card26', 's_ht26', 's_tb30', 's_rub30', 't_log', 's_log36', 's_fps36', 's_cd37', 's_bd38', 's_tl39', 's_lay45', 's_home40', 's_room40', 's_book37', 'u_room42', 'u_safe', 'u_lobby', 'u_lobui', 'u_prof', 'u_media', 'u_fo', 'u_home40', 'u_hl', 's_rp28', 'u_film', 'u_fc', 'u_nt', 'u_flt', 'u_guard', 'u_admin', 'u_name41', 'u_admlist41', 'u_own', 'u_inv', 'u_pwa', 'u_lic44', 'u_gd', 'h_update', 'p_set']
# 社群軟體圖示：把官方檔案放進 web/brands/<代號>.svg|png|webp 就會自動用（沒有就用文字圖示）
MIME = {'svg': 'image/svg+xml', 'png': 'image/png', 'webp': 'image/webp', 'jpg': 'image/jpeg'}
BRAND = {os.path.basename(f).split('.')[0]: 'data:%s;base64,%s' % (MIME[f.rsplit('.', 1)[1]], base64.b64encode(open(f, 'rb').read()).decode()) for f in sorted(glob.glob(os.path.join(here, 'brands', '*'))) if f.rsplit('.', 1)[-1] in MIME}
icon = open(os.path.join(root, 'tools', 'icon.svg'), encoding='utf-8').read().strip()
app = '\n'.join(R('parts', n + '.js') for n in order).replace('__VER__', ver).replace('__NAME__', cfg['name']).replace('__REPO__', cfg['repo']).replace('__OWN__', R('own.json').strip()).replace('__ADMPUB__', json.dumps(json.load(open(os.path.join(here, 'admin_pub.json'))))).replace('__NSSHA__', hashlib.sha256(open(os.path.join(here, 'nsfw.bin'), 'rb').read()).hexdigest()).replace('__NSWA__', base64.b64encode(open(os.path.join(here, 'wasm', 'nsfw.wasm'), 'rb').read()).decode()).replace('__ICO3__', R('ico3.json').strip()).replace('__TALK__', R('talk.json').strip()).replace('__GWID__', cfg.get('gwid', '')).replace('__ICON__', json.dumps(icon, ensure_ascii=False)).replace('__ENGS__', json.dumps(json.loads(R('engines.json')), ensure_ascii=False)).replace('__RAPFI__', json.dumps(open(os.path.join(root, 'web', 'rapfi.toml'), encoding='utf-8').read())).replace('__GUIDE__', R('guide.json')).replace('__TUT__', R('tut.json')).replace('__LOOK__', R('look.json')).replace('__CHESS__', R('chess.json').strip()).replace('__VTEXT__', R('voice.json').strip()).replace('__LIC__', json.dumps({k: open(os.path.join(here, p), encoding='utf-8').read().strip() for k, p in {'gpl': 'licenses/gpl-3.0.txt', 'apa': 'licenses/apache-2.0.txt', 'kg': 'licenses/katago.txt', 'luc': 'icon-LICENSE.txt', 'nsfw': 'nsfw-LICENSE.txt'}.items()}, ensure_ascii=False).replace('</', '<\\/'))
app = app.replace("'use strict';", "'use strict';\nconst BRAND = " + json.dumps(BRAND) + ';\n' + eng + '\nconst ENG_SRC = ' + json.dumps(eng + '\n' + R('eng', 'e9_worker.js') + '\nconst WASM = ' + json.dumps(WASM) + ';', ensure_ascii=False).replace('</', '<\\/') + ';', 1)
assert '</script' not in app.lower() and "const APP_VERSION = '" + ver + "'" in app
def skin(css, pre='[data-face=d3]'):
    """每個選擇器前面加上 [data-face=d3]；:root 開頭的直接接在後面；@media 往裡面處理"""
    import re
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); out = []; i = 0
    def cut(sel):
        L = []; d = 0; b = ''
        for ch in sel:
            d += ch in '([' ; d -= ch in ')]'
            if ch == ',' and not d: L.append(b); b = ''
            else: b += ch
        return [x.strip() for x in L + [b]]
    while i < len(css):
        j = css.find('{', i)
        if j < 0: break
        sel = css[i:j].strip(); d = 1; k = j + 1
        while d: d += css[k] == '{'; d -= css[k] == '}'; k += 1
        body = css[j + 1:k - 1]
        out.append(sel + '{' + skin(body, pre) + '}' if sel.startswith('@media') else ','.join(x.replace(':root', ':root' + pre, 1) if x.startswith(':root') else pre + ' ' + x for x in cut(sel)) + '{' + body + '}'); i = k
    return '\n'.join(out)
shell = R('shell.html').strip()
html = ('<!DOCTYPE html>\n<html lang="zh-Hant" data-theme="light" data-face="d3">\n<head>\n<script>' + R('ota_boot.js').replace('__VER__', ver) + '</script>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">\n'
  '<meta name="theme-color" content="#efe5d3">\n<title>' + cfg['name'] + '</title>\n<meta name="description" content="圍棋、象棋、西洋棋、五子棋、麻將和各種牌桌遊戲，有 AI 對手、教學、殘局和線上對戰。">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">\n<meta name="apple-mobile-web-app-title" content="' + cfg['name'] + '">\n<link rel="icon" href="icon-192.png">\n<link rel="apple-touch-icon" href="icon-180.png">\n<link rel="manifest" href="manifest.webmanifest">\n<style>' + R('base.css') + '</style>\n<style>@font-face{font-family:BDI;font-display:block;src:url(data:font/woff2;base64,' + R('icon.woff2.b64').strip() + ') format("woff2")}\n' + R('app.css') + '\n' + skin(R('skin3d.css')) + '\n' + skin(R('ui.css'), ':root') + '</style>\n</head>\n'
  + shell.replace('</body>', '') + '\n<script>' + R('vendor', 'qrgen.js') + '</script>\n<script>' + R('vendor', 'three.js') + '</script>\n<script>' + R('vendor', 'jsqr.js') + '</script>\n<script>' + R('vendor', 'mp4mux.js') + '</script>\n<script>' + app + '</script>\n</body>\n</html>\n')
man = json.dumps({'id': './', 'name': cfg['name'], 'short_name': cfg['name'], 'description': '圍棋、象棋、西洋棋、五子棋、麻將和各種牌桌遊戲，有 AI 對手、教學、殘局和線上對戰。', 'lang': 'zh-Hant', 'scope': './', 'categories': ['games', 'education'], 'start_url': './', 'display': 'standalone', 'share_target': {'action': './', 'method': 'GET', 'params': {'title': 'st', 'text': 'sx', 'url': 'su'}}, 'background_color': '#efe5d3', 'theme_color': '#efe5d3', 'icons': [{'src': 'icon-%d.png' % s, 'sizes': '%dx%d' % (s, s), 'type': 'image/png'} for s in (192, 512)] + [{'src': 'icon-mask.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}, ensure_ascii=False)
for d in (os.path.join(here, 'dist'), os.path.join(root, 'app', 'src', 'main', 'assets')):
    os.makedirs(d, exist_ok=True); open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html); open(os.path.join(d, 'manifest.webmanifest'), 'w', encoding='utf-8').write(man)
    for n in ('icon-180.png', 'icon-192.png', 'icon-512.png', 'icon-mask.png', 'sw.js'): shutil.copy(os.path.join(here, n), os.path.join(d, n))
print('built v%s  %d bytes' % (ver, len(html)))
chk = shutil.which('node')
if chk:
    import subprocess, tempfile
    with tempfile.NamedTemporaryFile('w', suffix='.js', encoding='utf-8') as t: t.write(app); t.flush(); r = subprocess.run([chk, '--check', t.name], capture_output=True, text=True)
    if r.returncode: raise SystemExit('語法錯誤：' + r.stderr[:600])
