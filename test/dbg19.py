from h import App
a=App(412,892,scale=2)
a.ev("const e=[...document.querySelectorAll('.aMo2')].pop(); e&&e.scrollIntoView({block:'center'})"); a.wait(700); a.shot('art')
print([e for e in a.err if 'GL' not in e][:2]); a.close()
