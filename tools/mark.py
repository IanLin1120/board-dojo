"""隱形浮水印和開發者聲明（在自己電腦上跑；要用到管理者金鑰檔，金鑰絕對不能放進儲存庫）
  python3 tools/mark.py img  <金鑰檔>              把看不見的記號加進每一張角色大頭貼（web/parts/r_face.js），已經有的會跳過
  python3 tools/mark.py chk  <金鑰檔> [圖片...]    檢查記號；不給圖片就檢查整包
  python3 tools/mark.py own  <金鑰檔> <憑證SHA256>  產生簽過名的開發者聲明 web/own.json
記號的圖樣由管理者的私鑰算出來：程式是公開的，但沒有私鑰就不知道圖樣長怎樣，也看不出哪裡被加了東西。
角色大頭貼重做（tools/face/bake.py）之後要再跑一次 img 和 own。App 裡的檢查寫在 web/parts/u_own.js，算法要一致。"""
import sys,os,re,io,json,base64,hashlib
import numpy as np, cv2
from PIL import Image
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature
from cryptography.hazmat.primitives.ciphers import Cipher,algorithms,modes
from cryptography.hazmat.primitives import hashes
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W=os.path.join(ROOT,'web'); G=40
PUB=json.load(open(os.path.join(W,'admin_pub.json')))
u64=lambda s: base64.urlsafe_b64decode(s+'='*(-len(s)%4))
def key(p):
    m=re.search(r'BDADM1\.([\w-]{40,50})\.([\w-]{40,50})',re.sub(r'\s','',open(p,encoding='utf8').read())); a,b=[ec.derive_private_key(int.from_bytes(u64(x),'big'),ec.SECP256R1()) for x in m.groups()]
    peer=ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256R1(),base64.b64decode(PUB[0])); assert a.public_key().public_numbers()==peer.public_numbers(),'金鑰和公鑰對不上'
    return a,b.exchange(ec.ECDH(),peer)
def pat(k,n):
    iv=hashlib.sha256(('bdmark1|'+n).encode()).digest()[:12]+bytes(4); e=Cipher(algorithms.AES(k),modes.CTR(iv)).encryptor(); b=np.frombuffer(e.update(bytes(G*G//8)),np.uint8); return (np.unpackbits(b,bitorder='little').reshape(G,G).astype(np.float32)*2-1)
def cells(im):
    a=np.asarray(im.convert('RGBA').resize((G*6,G*6),Image.BILINEAR) if im.size!=(G*6,G*6) else im.convert('RGBA')).astype(np.float32); y=a[...,0]*.299+a[...,1]*.587+a[...,2]*.114; al=a[...,3]/255
    f=lambda x: x.reshape(G,6,G,6).sum((1,3)); w=f(al); return f(y*al)/np.maximum(w,1e-3), w/36
def score(im,p):
    """跟隔壁八格比：同一塊顏色本來應該差不多，多出來的一點點亮暗就是記號。周圍越花的格子算得越輕"""
    m,w=cells(im); v=w>.6; Z=np.pad(np.where(v,m,np.nan),1,constant_values=np.nan); N=np.stack([Z[1+y:1+y+G,1+x:1+x+G] for y in (-1,0,1) for x in (-1,0,1) if x or y]); c=np.isfinite(N).sum(0); N0=np.nan_to_num(N); q=N0.sum(0)/np.maximum(c,1); sd=np.sqrt(np.maximum((N0**2).sum(0)/np.maximum(c,1)-q*q,0)); r=np.where(v&(c>2),np.clip(np.where(v,m,0)-q,-2,2)/(sd+1),0); s=float(np.sqrt((r*r).sum())); return float((r*p).sum()/s) if s>0 else 0.
def add(im,p,A):
    """平滑的臉只加一個色階（看不出來），頭髮、衣服這種本來就有花紋的地方加多一點"""
    a=np.asarray(im.convert('RGBA')).astype(np.float32); h,w=a.shape[:2]; y=a[...,:3].mean(2); g=lambda x: cv2.GaussianBlur(x,(0,0),2.2); sd=np.sqrt(np.maximum(g(y*y)-g(y)**2,0)); q=cv2.GaussianBlur(cv2.resize(p,(w,h),interpolation=cv2.INTER_NEAREST),(0,0),1.5)*np.clip(A+.16*sd,A,3); d=np.random.default_rng(7).random((h,w),np.float32)-.5; o=a[...,:3]+((q+d*(np.abs(q)>.1)*.8)*(a[...,3]/255))[...,None]; a[...,:3]=np.clip(o,0,255); return Image.fromarray(np.round(a).astype(np.uint8),'RGBA')
FP=os.path.join(W,'parts','r_face.js'); MK=os.path.join(ROOT,'tools','marked.json') # 加過記號的圖：名字→內容指紋，重跑時跳過
sha=lambda b: hashlib.sha256(b.encode()).hexdigest()[:16]
def faces():
    s=open(FP,encoding='utf8').read(); return s,re.findall(r'"([a-z0-9_]+)":"data:image/webp;base64,([^"]+)"',s)
if __name__=='__main__':
    c=sys.argv[1]; a,k=key(sys.argv[2])
    if c=='img':
        s,L=faces(); A=float(os.environ.get('A','0.9')); z0=[]; z1=[]; n=0; t0=t1=0; done=json.load(open(MK)) if os.path.exists(MK) else {}
        for name,b in L:
            raw=base64.b64decode(b); im=Image.open(io.BytesIO(raw)); im.load(); p=pat(k,name); z=score(im,p); z0.append(z); t0+=len(raw)
            if done.get(name)==sha(b): z1.append(z); t1+=len(raw); continue
            f=io.BytesIO(); add(im,p,A).save(f,'WEBP',quality=int(os.environ.get('Q','86')),method=6,exact=False); o=f.getvalue(); z1.append(score(Image.open(io.BytesIO(o)),p)); t1+=len(o); nb=base64.b64encode(o).decode(); s=s.replace('"%s":"data:image/webp;base64,%s"'%(name,b),'"%s":"data:image/webp;base64,%s"'%(name,nb)); done[name]=sha(nb); n+=1
        print('張數',len(L),'加上',n,'加之前 平均%.2f 最大%.2f'%(np.mean(z0),max(z0)),'加之後 平均%.1f 最小%.1f'%(np.mean(z1),min(z1)),'大小',t0,'→',t1); 
        if '--dry' not in sys.argv: open(FP,'w',encoding='utf8').write(s); json.dump(done,open(MK,'w'),separators=(',',':'))
    elif c=='chk':
        _,L=faces(); P={n:pat(k,n) for n,_ in L}
        if len(sys.argv)>3:
            for f in sys.argv[3:]: im=Image.open(f); z=sorted(((score(im,p),n) for n,p in P.items()),reverse=True)[:2]; print(os.path.basename(f),'有你的記號' if z[0][0]>5.5 else '沒有',z)
        else: Z=[score(Image.open(io.BytesIO(base64.b64decode(b))),P[n]) for n,b in L]; print(sum(z>2 for z in Z),'/',len(Z),'整包把握 %.0f 個標準差'%(sum(Z)/len(Z)**.5))
    elif c=='own':
        _,L=faces(); d={'v':1,'app':'棋樂無窮（BoardDojo）','id':'com.ian.boarddojo','dev':'IanLin1120','repo':'https://github.com/IanLin1120/board-dojo','since':'2026-12-15','cert':sys.argv[3].lower().replace(':',''),'faces':hashlib.sha256('|'.join(n+':'+hashlib.sha256(base64.b64decode(b)).hexdigest() for n,b in sorted(L)).encode()).hexdigest(),'say':'棋樂無窮由 GitHub 帳號 IanLin1120 的主人開發，2026 年 12 月 15 日首次發布。裡面的角色、美術、語音、介面和教學內容是開發者的作品；內附的開源引擎和字型依各自的授權。沒有經過開發者同意，請不要改名後重新散布，或宣稱是自己的作品。'}
        t=json.dumps(d,ensure_ascii=False,separators=(',',':')); r,q=decode_dss_signature(a.sign(('bdown1\n'+t).encode(),ec.ECDSA(hashes.SHA256()))); json.dump({'t':t,'s':base64.b64encode(r.to_bytes(32,'big')+q.to_bytes(32,'big')).decode()},open(os.path.join(W,'own.json'),'w',encoding='utf8'),ensure_ascii=False); print('own.json',len(t))
