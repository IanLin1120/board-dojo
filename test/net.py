"""線上測試共用：在測試程式內模擬中繼站"""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from h import *
SUB=[]; SEEN=[]
def relay(ws):
    me={'ws':ws,'t':set()}; SUB.append(me)
    def on(m):
        d=bytes(m) if not isinstance(m,str) else m.encode(); i=0
        while i<len(d):
            t=d[i]>>4; i+=1; n=s=0
            while True:
                b=d[i]; i+=1; n|=(b&127)<<s; s+=7
                if not b&128: break
            p=d[i:i+n]; i+=n
            if t==1: ws.send(bytes([0x20,2,0,0]))
            elif t==8:
                j=2; c=0
                while j<len(p): z=p[j]<<8|p[j+1]; me['t'].add(bytes(p[j+2:j+2+z])); j+=3+z; c+=1
                ws.send(bytes([0x90,2+c,p[0],p[1]]+[0]*c))
            elif t==12: ws.send(bytes([0xd0,0]))
            elif t==3:
                l=p[0]<<8|p[1]; SEEN.append(p[2+l:]); L=[]; k=n
                while True:
                    x=k&127; k>>=7; L.append(x|128 if k else x)
                    if not k: break
                for o in list(SUB):
                    if bytes(p[2:2+l]) in o['t']:
                        try: o['ws'].send(bytes([0x30]+L)+p)
                        except Exception: SUB.remove(o)
    ws.on_message(on); ws.on_close(lambda *a: SUB.remove(me) if me in SUB else None)
I='try{localStorage.setItem("bd.brokers",JSON.stringify(["wss://dead.invalid/mqtt","wss://relay.invalid/mqtt"]))}catch(e){}'
def mk(p=None,init='',**k):
    x=App(init=I+init,p=p,**k); x.c.route_web_socket('wss://dead.invalid/mqtt',lambda ws: None); x.c.route_web_socket('wss://relay.invalid/mqtt',relay); x.pg.reload(); x.pg.wait_for_function('window.__ready===true'); x.ev("S.onboard=true;sheets.slice().forEach(x=>x.close())"); x.wait(350); return x
