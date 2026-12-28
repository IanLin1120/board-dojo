"""把 Lucide（ISC 授權）的線條圖示挑出用得到的，存成 web/parts/b_ik.js。用法：ik.py <lucide-static 的 icons 資料夾>"""
import sys, re, os, json
N='sofa rotate-cw door-open book-heart layout-template settings pill badge-alert message-circle-warning shield-alert shield-check undo-2 folder-open image images video film clapperboard play pause scissors share-2 download bell bell-ring server users user-round user-round-plus link link-2 plus trash-2 flag circle-help lightbulb trophy calendar-days calendar-heart sparkles send paperclip check x chevron-right chevron-down search heart gift cake message-circle message-square message-square-text messages-square house globe pencil camera eye eye-off shield ban copy qr-code scan-line refresh-cw clipboard-paste clock star crown flame zap swords target dices coins landmark party-popper rocket trending-up trending-down circle-check triangle-alert lock lock-open settings-2 external-link book-open puzzle thumbs-up reply list-filter gamepad-2 log-out ellipsis arrow-left arrow-up-down volume-2 music save smile hand-coins skull medal map-pin wifi wifi-off'.split()
D=sys.argv[1]; o={}; miss=[]
for n in N:
    p=f'{D}/{n}.svg'
    if not os.path.exists(p): miss.append(n); continue
    s=open(p,encoding='utf-8').read(); s=re.sub(r'<!--.*?-->','',s,flags=re.S); b=re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1); o[n]=re.sub(r'\s+',' ',b).strip().replace('" />','"/>').replace('/> <','/><')
print('沒有',miss,len(o)); H=os.path.dirname(os.path.abspath(__file__))
open(H+'/../web/parts/b_ik.js','w',encoding='utf-8').write("/* 線條圖示（Lucide，ISC 授權），由 tools/ik.py 產生。ik('bell') 回傳一個 SVG */\nconst IKS = "+json.dumps(o,ensure_ascii=False)+";\nconst ik = (n, c) => `<svg class=\"ik ${c || ''}\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\">${IKS[n] || ''}</svg>`;\n")
