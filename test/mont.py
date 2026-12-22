import sys
from PIL import Image
p,ks=sys.argv[1],sys.argv[2].split(',')
L=[Image.open(f'/tmp/s_{p}_{k}.png').convert('RGB') for k in ks]
w,h=L[0].size; c=int(sys.argv[3]) if len(sys.argv)>3 else len(L); r=(len(L)+c-1)//c
m=Image.new('RGB',(w*c,h*r)); [m.paste(x,((i%c)*w,(i//c)*h)) for i,x in enumerate(L)]
f=float(sys.argv[4]) if len(sys.argv)>4 else .5; m.resize((int(w*c*f),int(h*r*f))).save('/tmp/f.png')
