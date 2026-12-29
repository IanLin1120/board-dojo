"""大小王和鬼牌丟到桌面後要看得到圖案（每一格牌面貼圖都要畫得到）；jk44.py 會存 /tmp/jk44.png"""
from h import App
from PIL import Image
a=App(390,844,scale=2); bad=0
def ok(n,c,x=''):
    global bad; bad+=not c; print('✅' if c else '❌',n,x if not c else '')
a.ev("()=>{S.cast=['mer','jun','fei'].map((k,i)=>CAST.some(c=>c.id===k)?k:['stu','bao','jie'][i]);S.voice=false;1}"); a.ev("async()=>{await PT.open('dz',{o:{},lv:2});return 1}"); a.wait(7000); a.ev("()=>{PT.tok+=9;1}"); L=[]
for n,c in (('小王',[52]),('大王',[53]),('火箭',[52,53]),('四帶二',[0,1,2,3,52,53])):
    a.ev("c=>{const v=PT.v;Object.assign(v,{phase:'play',lord:0,last:c,by:0,turn:1,lt:DZ.type(c),bot:[28,30,35],base:3});v.hand=[51,48,44,35,30,28];v.n=[6,12,0,16];PT.sel=[];PT.said={};PT.msg='';PT.set(v);1}",c); a.wait(2600)
    r=a.ev("""()=>{const A=T3.AT.pk,Z=T3.R,I=Z.items.filter(i=>i.t==='pk'&&i.k>=0&&i.k!==53),c=A.t.image,w=c.width/A.C,h=c.height/A.R,g=c.getContext('2d',{willReadFrequently:true});return{N:A.C*A.R,k:I.map(i=>i.k),ink:I.map(i=>{if(i.k>=A.C*A.R)return 0;const d=g.getImageData(i.k%A.C*w,(i.k/A.C|0)*h,w,h).data;let n=0;for(let j=0;j<d.length;j+=16)if(d[j]+d[j+1]+d[j+2]<520&&d[j+3]>200)n++;return n})}}""")
    ok(f'{n}：桌面 {len(r["k"])} 張都有圖案',len(r['k'])>=len(c) and all(x>200 for x in r['ink']),r); a.pg.screenshot(path='/tmp/jk.png'); L.append(Image.open('/tmp/jk.png').convert('RGB').resize((390,844)))
a.ev("PT.close();PT.open('om',{lv:2});PT.tok+=9;1"); a.wait(5000); r=a.ev("()=>{const A=T3.AT.pk;return[A.C*A.R,T3.PT('pk')[4]]}"); ok('貼圖格數放得下全部牌面',r[0]>=r[1]>=56,r)
W=Image.new('RGB',(398*len(L),844),'#777'); [W.paste(x,(i*398,0)) for i,x in enumerate(L)]; W.save('/tmp/jk44.png')
e=[x for x in a.err if 'GL' not in x and 'Canvas2D' not in x]; ok('沒有錯誤',not e,e[:3]); print('總共',bad,'個問題'); a.close()
