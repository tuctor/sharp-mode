s=open('sem-motion.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('</style>\n<div class="pv-strip">',open('mo.css').read()+'</style>\n<div class="pv-strip">')
i=s.index('<script>"use strict";(()=>{var vb=Object.create');s=s[:i]+'<script>\n'+open('mo.js').read()+'</script>\n'+s[i:]
r('return{update,menu}})();','return{update,menu,axe,trace,spark,along,ping,LINES,EDGE}})();')
r('function SmWeek({state:e,update:a,onPlay:play}){','''function SmArt({kind,children,...p}){let ref=(0,F.useRef)(null);(0,F.useEffect)(()=>window.SMArt[kind](ref.current),[]);return smJ("div",{ref,...p},void 0)}
function SmLessonArt({m,fim}){let ref=(0,F.useRef)(null),art=(0,F.useRef)(null);(0,F.useEffect)(()=>{let x=art.current=window.SMArt.lesson(ref.current);return()=>x.off()},[]);(0,F.useEffect)(()=>{art.current?.set(m,fim)},[m,fim]);return smJ("div",{ref,className:"m-art","aria-hidden":"true"},void 0)}
function SmWords({t,className,gap=34}){let w=String(t).split(" ");return smJ("p",{className,style:{"--g":`${Math.min(gap,1100/w.length)}ms`}},w.flatMap((x,i)=>[smJ("span",{className:"m-w",style:{"--n":i}},x,"w"+i)," "]))}
function SmWeek({state:e,update:a,onPlay:play}){let[hit,setHit]=(0,F.useState)(null);return SmWeekIn({e,a,play,hit,setHit})}
function SmWeekIn({e,a,play,hit,setHit}){''')
r('row=(k,name,dots,lab,on,pressed)=>smJs("button",{type:"button",className:"sm-week-row"','row=(k,name,dots,lab,on,pressed)=>smJs("button",{type:"button",className:`sm-week-row ${hit===k&&pressed?"hit":""}`')
r('...dots.map((c,i)=>smJ("span",{className:c,','...dots.map((c,i)=>smJ("span",{className:hit===k&&pressed&&i===6?c+" hit":c,')
r('ok||Me(12),a(q=>','ok||Me(12),setHit(ok?null:h.id),a(q=>')
r('smJ("div",{className:"r7-rose",style:{opacity:.4+.6*p/100}},void 0)','smJ(SmArt,{kind:"rose",className:"r7-rose",style:{opacity:.4+.6*p/100}})')
r('smJ("div",{className:"r7-rank-big",role:"img"','smJ(SmArt,{kind:"axe",className:"r7-rank-big",role:"img"')
i=s.index('"brightness(2) drop-shadow(0 0 10px rgba(255,255,255,.8))"][ri]}},void 0)');j=i+len('"brightness(2) drop-shadow(0 0 10px rgba(255,255,255,.8))"][ri]}}');s=s[:j]+s[j+len(',void 0'):]
r('"data-i":i,"data-z"','"data-i":i,"data-z"');r('style:v==null?void 0:{"--o":op(v)}','style:{"--w":Math.max(0,Math.floor(i/7)-(Math.floor(data.length/7)-26)),...v==null?{}:{"--o":op(v)}}')
# lições: palavras entram uma a uma, telas deslizam na direção do toque
r('smJ("p",{className:"sm-big"},L.c)','smJ(SmWords,{className:"sm-big",t:L.c,gap:70})');r('smJ("p",{className:"sm-big"},L.r)','smJ(SmWords,{className:"sm-big",t:L.r,gap:70})')
r('smJ("p",{className:"sm-quote"},`“${L.q.text}”`)','smJ(SmWords,{className:"sm-quote",t:`“${L.q.text}”`,gap:70})')
r('body=smJ("p",{className:"sm-text"},L.i)','body=smJ(SmWords,{className:"sm-text",t:L.i})');r('smJ("p",{className:"sm-text"},L.f.text)','smJ(SmWords,{className:"sm-text",t:L.f.text})')
r('smJ("p",{className:"muted"},rev?"Revis\\xF5es n\\xE3o somam XP.":`+${xp} XP`)','rev?smJ("p",{className:"muted"},"Revis\\xF5es n\\xE3o somam XP."):smJs("p",{className:"m-xp"},["+",smJ(SmCount,{n:xp,from:0})," XP"])')
r('className:"sm-full sm-lesson",role','className:`sm-full sm-lesson ${k==="fim"?"is-fim":""}`,role')
r('smJ("small",{className:"sm-step-name"},steps[i][1]),body])','smJs("div",{className:`m-step ${dir.current<0?"back":""}`},[smJ("small",{className:"sm-step-name"},steps[i][1]),body],k),smJ(SmLessonArt,{m:i/(steps.length-1),fim:k==="fim"},"art")])')
r('let steps=SM_FLOW.filter(([k])=>k!=="prova"||L.f),[i,setI]=(0,F.useState)(0),','let steps=SM_FLOW.filter(([k])=>k!=="prova"||L.f),[i,setI]=(0,F.useState)(0),dir=(0,F.useRef)(1),')
r('onClick:()=>setI(i-1)},"Voltar")','onClick:()=>{dir.current=-1,setI(i-1)}},"Voltar")');r('let n=i+1;steps[n][0]==="fim"&&finish()','let n=i+1;dir.current=1,steps[n][0]==="fim"&&finish()')
# anel do foco acende ao abrir a aba
r("sync(true);wake()}else{inl?.ro","sync(true);if(!mq.matches){inl.v.ring=0;inl.g.ring=1}wake()}else{inl?.ro")
open('index.html','w').write(s)
