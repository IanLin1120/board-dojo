import sys; sys.path.insert(0,'/home/claude/bd/test'); from h import *
a=App(); a.w(500); a.shot('s0'); a.click('[data-a=go]'); a.w(500); a.shot('s1'); a.click('[data-game=go]'); a.w(400); a.shot('s2'); a.click('[data-t=Learn]'); a.w(500); a.shot('s3')
a.click('[data-l=g3]'); a.w(700); a.shot('s4'); a.ev("document.querySelector('.shBody').scrollTop=900"); a.w(300); a.shot('s5'); a.ev("sheets[0].close()"); a.w(300)
a.click('[data-md=jo]'); a.w(300); a.shot('s6'); a.click('[data-jo=j33]'); a.w(400); a.shot('s7')
for i in range(5): a.click('[data-jb="+"]'); a.w(300)
a.shot('s8'); print(a.err, a.ev('__vib'))
sheet(['s0','s1','s2','s3'],'/tmp/o1.png'); sheet(['s4','s5','s6','s7','s8'],'/tmp/o2.png')
