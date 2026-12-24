"""特殊地圖：map24.py 地圖 [時間 0.2 白天/0.75 晚上] → /tmp/mp_<地圖>_{f,a,p}.png（跟著走、全局、直式）"""
import sys; from h import App; from hud import MK
for m in sys.argv[1].split(','):
    for dn in [float(x) for x in (sys.argv[2] if len(sys.argv)>2 else '.2').split(',')]:
        a=App(844,390,scale=2); a.ev(MK,[m,dn,'']); a.wait(6500); t=f'{m}{"n" if dn>.5 else ""}'
        a.ev("document.querySelectorAll('.moSay,.moBn').forEach(x=>x.remove());0"); a.pg.screenshot(path=f'/tmp/mp_{t}_f.png')
        a.ev("MO.view='a';0"); a.wait(3200); a.pg.screenshot(path=f'/tmp/mp_{t}_a.png')
        print(m,dn,a.ev("(()=>{const Z=MO.Z;return [MO.g.T.map(x=>x.n||'-').join(' ').slice(0,200),Z.gms,Z.r.info.render.calls,Z.r.info.render.triangles]})()"),[e for e in a.err if 'GL Driver' not in e][:4]); a.close()
