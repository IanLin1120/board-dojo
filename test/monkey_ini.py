K=6
INI="""(()=>{const K=%d,S=setTimeout.bind(window),I=setInterval.bind(window),D=Date.now.bind(Date),P=performance.now.bind(performance),d0=D(),p0=P();window.setTimeout=(f,d,...a)=>S(f,(d||0)/K,...a);window.setInterval=(f,d,...a)=>I(f,(d||0)/K,...a);Date.now=()=>d0+(D()-d0)*K;performance.now=()=>p0+(P()-p0)*K;window.__S=S;window.__I=I;
window.__unh=[];addEventListener('unhandledrejection',e=>__unh.push(String(e.reason&&e.reason.stack||e.reason).slice(0,300)));})();"""%K
