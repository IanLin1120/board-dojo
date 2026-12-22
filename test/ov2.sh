q timeout 120 python3 shotm.py o1 $1 4 p "MO.view='a';MO.Z.dn=.75" 5000; q timeout 100 python3 shotm.py o2 $1 4 p "MO.view='a';MO.Z.dn=.25" 5000; python3 -c "
from PIL import Image
L=[Image.open(f'/tmp/s_o{n}.png').convert('RGB') for n in (1,2)]
m=Image.new('RGB',(1648,1784)); [m.paste(x,(i*824,0)) for i,x in enumerate(L)]; m.resize((1100,1190)).save('/tmp/f.png')"
