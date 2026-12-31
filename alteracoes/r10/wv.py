s=open('sem-ondas.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# som: cada onda com o seu tom de base; a diferença entre os ouvidos (hz) não muda
for k,h,c in(('gamma',40,466),('beta',15,370),('alpha',10,294),('theta',6,220)): r(k+':{hz:%d,'%h,k+':{hz:%d,c:%d,'%(h,c))
r('this.binauralRight.frequency.setTargetAtTime(bp+o,t,.5)','this.binauralLeft.frequency.setTargetAtTime(Eo[a.wave].c,t,.12),this.binauralRight.frequency.setTargetAtTime(Eo[a.wave].c+o,t,.12),this.isoOsc.frequency.setTargetAtTime(Eo[a.wave].c*1.3,t,.12)')
r('l.frequency.value=bp,n.frequency.value=bp+Eo[a].hz','l.frequency.value=Eo[a].c,n.frequency.value=Eo[a].c+Eo[a].hz,this.binauralLeft=l')
r('o.frequency.value=t2,l.gain.value=0','o.frequency.value=Eo[a].c*1.3,this.isoOsc=o,l.gain.value=0')
# nomes: primeiro para que serve, depois o termo técnico
i=s.index('var SM_WAVES={');j=s.index('};',i)+2
s=s[:i]+'var SM_WAVES={gamma:{t:"Foco intenso",d:"40 Hz \\xB7 Gamma \\xB7 ritmo r\\xE1pido",p:28,c:"r7-w-g"},beta:{t:"Estudo e trabalho",d:"15 Hz \\xB7 Beta \\xB7 ritmo atento",p:45,c:"r7-w-b"},alpha:{t:"Leitura e ideias",d:"10 Hz \\xB7 Alpha \\xB7 calma alerta",p:70,c:"r7-w-a"},theta:{t:"Relaxar",d:"6 Hz \\xB7 Theta \\xB7 ritmo lento",p:116,c:"r7-w-t"}};\n'+s[j:]
# desenho: de uma ondulação larga (theta) a uma vibração fina (gamma)
i=s.index('function smWaveAt(x){');j=s.index('function SmWave({',i)
s=s[:i]+'''function smWaveAt(x){let P=[240,96,36,13],V=[1.1,2.7,5.8,10],S=[.4,.26,.13,.05],A=[1.05,.9,.74,.56],t=Math.min(3,Math.max(0,x*4-.5)),i=Math.min(2,Math.floor(t)),f=t-i,m=(a,b)=>a*Math.pow(b/a,f);return{per:m(P[i],P[i+1]),spd:m(V[i],V[i+1]),spread:m(S[i],S[i+1]),h:m(A[i],A[i+1])}}
function smMini(k){let p={theta:44,alpha:19,beta:9,gamma:4}[k],a={theta:8,alpha:7,beta:6,gamma:5}[k],d="";for(let x=0;x<=52;x+=.5)d+=(x?"L":"M")+x+" "+(10-a*Math.max(0,Math.sin(Math.PI*x/52))**.7*Math.sin(x/p*2*Math.PI)).toFixed(1);return smJ("svg",{className:"so-mini",width:52,height:20,viewBox:"0 0 52 20",fill:"none","aria-hidden":"true"},smJ("path",{d,stroke:"currentColor",strokeWidth:k==="gamma"?1:1.3,strokeLinejoin:"round"},void 0))}
'''+s[j:]
r('const v={per:60,amp:.8,on:0,iso:0,spd:3}','const v={per:60,amp:.8,on:0,iso:0,spd:3,spread:.17,h:1}')
r('A=(H*.4)*v.amp*','A=(H*.4)*v.amp*v.h*');r('-ph-j*.17)','-ph-j*v.spread)')
r('for(let px=0;px<=W;px+=2)','for(let px=0,st=v.per<30?1:2;px<=W;px+=st)')
r('smJ("span",{className:"r7-row-sub"},v.d)]),wk===k&&c','smJ("span",{className:"r7-row-sub"},v.d)]),smMini(k),wk===k&&c')
r('</style>\n<div class="pv-strip">','.so-mini{flex:none;margin:0 14px 0 auto;color:var(--muted)}.r7-option[aria-pressed=true] .so-mini{color:var(--fg)}\n</style>\n<div class="pv-strip">')
open('index.html','w').write(s)
