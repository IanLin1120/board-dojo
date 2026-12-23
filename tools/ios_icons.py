"""把 look.json 的七個圖示畫成 iPhone 用的 1024×1024（沒有透明、沒有圓角）"""
import json, os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..'); L=json.load(open(os.path.join(R,'web','look.json'),encoding='utf-8'))['icons']
from PIL import Image; import io
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1024,'height':1024})
    for i,x in enumerate(L):
        g.set_content('<style>*{margin:0}svg{display:block;width:1024px;height:1024px}</style>'+x[1]); g.wait_for_timeout(500); n='AppIcon' if i==0 else f'Icon{i}'
        d=os.path.join(R,'ios','App','Assets.xcassets',n+'.appiconset'); os.makedirs(d,exist_ok=True); im=Image.open(io.BytesIO(g.screenshot())).convert('RGB'); im.save(os.path.join(d,'icon.png'))
        json.dump({'images':[{'filename':'icon.png','idiom':'universal','platform':'ios','size':'1024x1024'}],'info':{'author':'xcode','version':1}},open(os.path.join(d,'Contents.json'),'w'))
    b.close()
