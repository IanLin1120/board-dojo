import sys,base64
from h import App
a=App(412,892,scale=1)
r=a.ev("""()=>{const t0=performance.now();MO.g=MOD.make({map:'%s',lap:15,dice:2,np:4,lv:2,catch:1},['man','jun','yo','gin'],Math.random);const A=MO.atlas();return [A.cv.toDataURL('image/jpeg',.9),A.cv2.toDataURL('image/jpeg',.9),performance.now()-t0,A.cv.width,A.cv.height]}"""%sys.argv[1])
open('/tmp/at1.jpg','wb').write(base64.b64decode(r[0].split(',')[1])); open('/tmp/at2.jpg','wb').write(base64.b64decode(r[1].split(',')[1])); print(r[2:]); print([e for e in a.err if 'GL Driver' not in e][:5]); a.close()
