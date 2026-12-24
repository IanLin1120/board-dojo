"""線上測試共用：在測試程式內模擬中繼站"""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from h import *
SUB=[]; SEEN=[]; RET={}
def hit(T,t):
    """訂閱的主題合不合（支援 + 和 #）"""
    if t in T: return True
    a=t.split(b'/')
    for f in T:
        if b'+' not in f and b'#' not in f: continue
        q=f.split(b'/')
        for i,x in enumerate(q):
            if x==b'#': return True
            if i>=len(a) or x!=b'+' and x!=a[i]: break
        else:
            if len(q)==len(a): return True
    return False
def enc(n):
    L=[]
    while True:
        x=n&127; n>>=7; L.append(x|128 if n else x)
        if not n: return bytes(L)
def relay(ws):
    me={'ws':ws,'t':set()}; SUB.append(me)
    def on(m):
        d=bytes(m) if not isinstance(m,str) else m.encode(); i=0
        while i<len(d):
            t=d[i]>>4; keep=d[i]&1; i+=1; n=s=0
            while True:
                b=d[i]; i+=1; n|=(b&127)<<s; s+=7
                if not b&128: break
            p=d[i:i+n]; i+=n
            if t==1: ws.send(bytes([0x20,2,0,0]))
            elif t==8:
                j=2; c=0
                N=set()
                while j<len(p): z=p[j]<<8|p[j+1]; N.add(bytes(p[j+2:j+2+z])); j+=3+z; c+=1
                me['t']|=N; ws.send(bytes([0x90])+enc(2+c)+bytes([p[0],p[1]]+[0]*c))
                for tp,body in list(RET.items()):
                    if hit(N,tp): ws.send(bytes([0x31])+enc(len(body))+body)
            elif t==10:
                j=2
                while j<len(p): z=p[j]<<8|p[j+1]; me['t'].discard(bytes(p[j+2:j+2+z])); j+=2+z
                ws.send(bytes([0xb0,2,p[0],p[1]]))
            elif t==12: ws.send(bytes([0xd0,0]))
            elif t==3:
                l=p[0]<<8|p[1]; SEEN.append(p[2+l:]); tp=bytes(p[2:2+l]); L=list(enc(n))
                if keep:
                    if n>2+l: RET[tp]=bytes(p)
                    else: RET.pop(tp,None)
                for o in list(SUB):
                    if hit(o['t'],tp):
                        try: o['ws'].send(bytes([0x30]+L)+p)
                        except Exception: SUB.remove(o)
    ws.on_message(on); ws.on_close(lambda *a: SUB.remove(me) if me in SUB else None)
I='try{localStorage.setItem("bd.brokers",JSON.stringify(["wss://dead.invalid/mqtt","wss://relay.invalid/mqtt"]))}catch(e){}'
def mk(p=None,init='',**k):
    x=App(init=I+init,p=p,**k); x.c.route_web_socket('wss://dead.invalid/mqtt',lambda ws: None); x.c.route_web_socket('wss://relay.invalid/mqtt',relay); x.pg.reload(); x.pg.wait_for_function('window.__ready===true'); x.ev("S.onboard=true;sheets.slice().forEach(x=>x.close())"); x.wait(350); return x
