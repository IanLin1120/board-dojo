q timeout 120 python3 shotm.py n1 ${1:-tw} 4 p "MO.Z.dn=.75;${2:-0}" 2500; q timeout 100 python3 shotm.py n2 ${1:-tw} 4 p "MO.Z.dn=.25;${2:-0}" 2500; python3 -c "
from PIL import Image
L=[Image.open(f'/tmp/s_n{n}.png').convert('RGB') for n in (1,2)]
m=Image.new('RGB',(1648,1784)); [m.paste(x,(i*824,0)) for i,x in enumerate(L)]; m.resize((1100,1190)).save('/tmp/f.png')"
