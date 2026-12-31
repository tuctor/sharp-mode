s=open('sem-som.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('</style>\n<div class="pv-strip">',open('so.css').read()+'</style>\n<div class="pv-strip">')
i=s.index('<script>"use strict";(()=>{var vb=Object.create');s=s[:i]+'<script>\n'+open('so.js').read()+'</script>\n'+s[i:]
r('function SmSound({S:r','''/* x: 0 = 6 Hz ... 1 = 40 Hz, contínuo para o quadro de ajuste */
function smWaveAt(x){let P=[116,70,45,28],V=[1.7,2.9,4.6,7.2],t=Math.min(3,Math.max(0,x*4-.5)),i=Math.min(2,Math.floor(t)),f=t-i,m=(a,b)=>a*Math.pow(b/a,f);return{per:m(P[i],P[i+1]),spd:m(V[i],V[i+1])}}
function SmWave({x,vol,on,iso,...p}){let ref=(0,F.useRef)(null),w=(0,F.useRef)(null);(0,F.useEffect)(()=>{let k=w.current=window.SMArt.wave(ref.current);return()=>k.off()},[]);(0,F.useEffect)(()=>{w.current?.set({...smWaveAt(x),amp:.35+.65*vol,on:on?1:0,iso:iso?1:0})},[x,vol,on,iso]);return smJ("div",{ref,"aria-hidden":"true",...p},void 0)}
function SmSound({S:r''')
a=s.index('smJ("div",{className:`r7-wavebox ${live?"":"is-paused"}`');b=s.index('smJ("div",{className:"r7-options",role:"group"',a)
s=s[:a]+'smJ(SmWave,{className:"r7-wavebox",x:(SM_ZONES.indexOf(wk)+.5)/4,vol:r.master??.8,on:live,iso:mode==="iso"}),'+s[b:]
r('smJ("h2",{className:"r7-sound-title"},w.t),smJ("p",{className:"r7-sound-desc"},w.d)','smJ("h2",{className:"r7-sound-title"},smJ("span",{key:wk},w.t)),smJ("p",{className:"r7-sound-desc"},smJ("span",{key:wk},w.d))')
a=s.index('smJ("div",{className:"r7-wave r7-tune-wave"');b=s.index('smJ("p",{className:"r7-tune-now"',a)
s=s[:a]+'smJ(SmWave,{className:"r7-wave r7-tune-wave",x:pos.x,vol:1-pos.y,on:c&&!!(r.on.binaural||r.on.iso),iso:!!r.on.iso&&!r.on.binaural}),'+s[b:]
# lições: chave de verdade, para a entrada repetir a cada etapa
r('smJs("div",{className:`m-step ${dir.current<0?"back":""}`}','smJs("div",{key:k,className:`m-step ${dir.current<0?"back":""}`}')
open('index.html','w').write(s)
