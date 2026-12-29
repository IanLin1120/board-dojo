"""製作環遊地王的立體圖示 → web/ico3.json（webp，160px）。ico3.py [只做哪幾個] ；加 look 會排成總表 /tmp/ico3.png"""
import sys,os,json,base64,io; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,R+'/test'); from h import App; from PIL import Image,ImageDraw
Z=160; P=R+'/web/ico3.json'; D=json.load(open(P)) if os.path.exists(P) else {}
a=App(356,732,scale=1); a.ev("(async()=>{await T3.init();return 1})()"); a.pg.add_script_tag(path=R+'/tools/ico3.js')
K=[x for x in sys.argv[1:] if x!='look'] or a.ev("ICOT.keys"); O={}
for i in range(0,len(K),6): O.update(a.ev("k=>ICOT.shoot(k,640)",K[i:i+6]))
for k,u in O.items():
    m=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA').convert('RGBa').resize((Z,Z),Image.LANCZOS).convert('RGBA'); b=io.BytesIO(); m.save(b,'WEBP',quality=84,method=6,alpha_quality=88); D[k]=base64.b64encode(b.getvalue()).decode()
al=a.ev("ICOT.keys"); D={k:D[k] for k in al if k in D}; json.dump(D,open(P,'w'),separators=(',',':')); print(len(D),'個',round(os.path.getsize(P)/1024),'KB',[e[:200] for e in a.err if 'GL Driver' not in e][:4]); a.close()
L=list(D) if len(sys.argv)<2 or 'look' in sys.argv else K; n=10; S=Image.new('RGB',(n*170,((len(L)+n-1)//n)*190),'#f3e7cf'); d=ImageDraw.Draw(S)
for i,k in enumerate(L): m=Image.open(io.BytesIO(base64.b64decode(D[k]))); S.paste(m,((i%n)*170+5,(i//n)*190+4),m); d.text(((i%n)*170+8,(i//n)*190+170),k,fill='#000')
S.save('/tmp/ico3.png')
