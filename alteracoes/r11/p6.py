import re
s=open('sem-aud.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
# 1. sair do desafio: aviso na tela; só conta como feito quem terminou
r('[I,k]=(0,aa.useState)(""),b=je[r.ex],L=$y[r.ex]','[I,k]=(0,aa.useState)(""),[ask,setAsk]=(0,aa.useState)(!1),[warm,setWarm]=(0,aa.useState)(!1),[warmed,setWarmed]=(0,aa.useState)(!1),b=je[r.ex],L=$y[r.ex],fresh=r.mode==="daily"&&!warmed&&!a.drills.some(q=>q.ex===r.ex),endWarm=()=>{setWarm(!1),setWarmed(!0),p("start")}')
r('d==="play"&&r.mode==="daily"&&!confirm("Sair agora? A tentativa do desafio de hoje j\\xE1 foi usada e n\\xE3o entra no ranking.")||o()','d==="play"&&r.mode==="daily"&&!warm?setAsk(!0):o()')
r('j.current=()=>g?x(!1):ee()','j.current=()=>g?x(!1):ask?setAsk(!1):ee()')
r('r.mode==="daily"&&t(_=>{_.train.dailyStarted=N})','r.mode==="daily"&&!warm&&t(_=>{_.train.dailyStarted=N})')
r('},[d,v,r.mode,t,N]);function ne(){x(!1),','},[d,v,r.mode,t,N,warm]);(0,aa.useEffect)(()=>{if(!warm||d!=="play")return;let q=window.setTimeout(endWarm,2e4);return()=>window.clearTimeout(q)},[warm,d]);function ne(){x(!1),')
r('children:(0,B.jsx)(L,{level:r.level,variant:r.variant,seed:r.seed,onDone:Y},`${h}-${r.seed}-${r.level}-${r.variant}`)})','children:warm?(0,B.jsx)(L,{level:1,variant:r.variant,seed:7,onDone:endWarm},"warm"):(0,B.jsx)(L,{level:r.level,variant:r.variant,seed:r.seed,onDone:Y},`${h}-${r.seed}-${r.level}-${r.variant}`)})')
r('Ce=r.mode==="train"?','Ce=warm?"Treino de 20 s \\xB7 n\\xE3o vale nota":r.mode==="train"?')
r('(0,B.jsxs)("button",{className:"btn btn-white ex-go",onClick:ne,children:[(0,B.jsx)(xa,{size:17})," Come\\xE7ar"]})',
 'fresh?(0,B.jsxs)(B.Fragment,{children:[(0,B.jsx)("button",{className:"btn btn-white ex-go",onClick:()=>{setWarm(!0),ne()},children:"Treinar 20 segundos antes"}),(0,B.jsx)("button",{className:"ex-skipwarm",onClick:ne,children:"Ir direto para o desafio"})]}):(0,B.jsxs)("button",{className:"btn btn-white ex-go",onClick:ne,children:[(0,B.jsx)(xa,{size:17}),warmed?" Come\\xE7ar o desafio":" Come\\xE7ar"]})')
r('(0,B.jsx)("small",{className:"ex-eyebrow",children:"DESAFIO DO DIA"}),(0,B.jsx)("h2",{children:b.name}),(0,B.jsx)("p",{children:r.mode==="train"?','(0,B.jsx)("small",{className:"ex-eyebrow",children:warmed?"AGORA VALE":"DESAFIO DO DIA"}),(0,B.jsx)("h2",{children:b.name}),(0,B.jsx)("p",{children:fresh?b.tagline+" Treine um pouco antes: s\\xF3 a primeira tentativa do desafio vale para o ranking.":r.mode==="train"?')
r('d==="count"&&(0,B.jsx)("div",{className:"ex-layer"','warm&&d==="play"&&(0,B.jsx)("button",{className:"ex-endwarm",onClick:endWarm,children:"J\\xE1 entendi, ir para o desafio"}),ask&&d==="play"&&(0,B.jsx)("div",{className:"ex-layer",children:(0,B.jsxs)("div",{className:"ex-panel",role:"alertdialog","aria-label":"Sair do desafio?",children:[(0,B.jsx)("h2",{children:"Sair do desafio?"}),(0,B.jsx)("p",{children:"Voc\\xEA perde a tentativa de hoje no ranking. O tempo continua correndo."}),(0,B.jsx)("button",{className:"btn btn-white ex-go",onClick:()=>setAsk(!1),children:"Continuar jogando"}),(0,B.jsx)("button",{className:"ex-skipwarm",onClick:o,children:"Sair e perder a tentativa"})]})}),d==="count"&&(0,B.jsx)("div",{className:"ex-layer"')
r('s1=!!r||used,','s1=!!r||used&&e.drills.some(x=>x.date===d&&x.ex===Wt(d).ex),')
r(':used?"Tentativa de hoje usada":`1 min',':used?s1?"Feito como treino":"Voc\\xEA saiu antes do fim":`1 min')
r('btn:s1?"Ranking":"Come\\xE7ar",onClick:s1?','btn:s1?"Ranking":used?"Jogar de novo":"Come\\xE7ar",onClick:s1?')
# 3. trilha abre no topo e a volta devolve o ponto da lista
r('function SmSkills({state:e,update:a}){let data=smData(),[lesson,setLesson]=(0,F.useState)(null),[detail,setDetail]=(0,F.useState)(null),','function SmSkills({state:e,update:a}){let data=smData(),[lesson,setLesson]=(0,F.useState)(null),[detail,setDetail]=(0,F.useState)(null),scr=(0,F.useLayoutEffect)(()=>{if(!detail)return;let y=window.scrollY;window.scrollTo(0,0);return()=>{requestAnimationFrame(()=>window.scrollTo(0,y))}},[detail]),')
r('if(n==="ranking")return(0,w.jsxs)(w.Fragment,{children:[','if(n==="ranking")return(0,w.jsxs)(w.Fragment,{children:[(0,u.jsx)(SmScrollTop,{k:"ranking"}),')
r('if(o)return(0,w.jsxs)(w.Fragment,{children:[(0,w.jsx)(Wy','if(o)return(0,w.jsxs)(w.Fragment,{children:[(0,u.jsx)(SmScrollTop,{k:o}),(0,w.jsx)(Wy')
# 4. tutorial
i=s.index('["Hoje",["Siga as 3 etapas');j=s.index(']]];function G2(',i)
T=[("Hoje",["Siga os 3 passos: Desafio, Foco e Hábitos. O próximo fica laranja.","A nota do dia vai de 0 a 100: até 60 pelo desafio, 25 por 25 minutos de foco e 15 pelos hábitos.","No desafio, só a primeira tentativa entra no ranking. Na primeira vez, você pode treinar antes.","Em Ver todos os treinos, jogue qualquer exercício quando quiser."]),
("Foco",["Na Home, toque em Começar no passo 2. Na aba Foco, escolha os minutos e segure o botão.","Em Sons, escolha uma onda ou um som ambiente.","Em Respirar, escolha um exercício e toque em Começar."]),
("Rotina",["Hábitos: crie com nome, emoji e dias da semana, e marque aqui ou na Home.","Tarefas, metas, mapa, finanças, treino físico, dieta e diário também ficam aqui."]),
("Skills",["Escolha uma trilha de 21 dias. Uma lição nova abre por dia."]),
("Perfil",["Veja sua constância, a nota média e as conquistas.","Em Backup, salve uma cópia dos seus dados."])]
import json
s=s[:i]+json.dumps([[a,b] for a,b in T])[1:-3]+s[j:]
r('["O que \\xE9 o ritual de hoje?","Tr\\xEAs etapas: 1 minuto de exerc\\xEDcio, uma sess\\xE3o de foco e os h\\xE1bitos do dia. A aba Hoje mostra o que falta e a sequ\\xEAncia de dias com o ritual completo."]','["O que s\\xE3o os 3 passos de hoje?","O desafio de 1 minuto, 25 minutos de foco e os h\\xE1bitos do dia. A aba Hoje mostra o que falta."]')
s=s.replace('"Ativar e Modo Foco liberados."','"Treinos e Foco liberados."').replace('"Ativar e Modo Foco bloqueados."','"Treinos e Foco bloqueados."')
r('(0,u.jsx)(Zm,{name:f,size:18}),(0,u.jsx)("strong",{children:f})','(0,u.jsx)(Zm,{name:f,size:18}),(0,u.jsx)("strong",{children:f==="Ativar"?"Hoje":f})')
# 5. foco em um toque a partir da Home
r('btn:s2?null:fm?"Continuar":"Come\\xE7ar",onClick:()=>window.smGo?.("Foco")','btn:s2?null:fm?"Continuar":"Come\\xE7ar",onClick:()=>window.smFocusNow()')
# 7. respirar: exercícios simples primeiro
a=s.index('(0,y.jsx)("div",{className:"section-heading",children:(0,y.jsx)("h2",{children:"Treino HRV"})}),')
b=s.index('(0,y.jsx)("div",{className:"section-heading",children:(0,y.jsx)("h2",{children:"Exerc\\xEDcios"})}),',a)
c=s.index('(0,y.jsx)("div",{className:"focus-options",children:(0,y.jsx)(nr,{on:r.cue',b)
hrv=s[a:b].replace('children:"Treino HRV"','children:"Avan\\xE7ado: treino HRV"').replace('"SEU RITMO DE RESSON\\xC2NCIA"','"20 MIN NO SEU RITMO"');s=s[:a]+s[b:c]+hrv+s[c:]
s=s.replace('"Escolha um treino abaixo"','"Escolha um exerc\\xEDcio abaixo"')
# 6. botão voltar + 5
r('<script>"use strict";(()=>{var vb=Object.create','<script>\n'+open('nav.js').read()+'</script>\n<script>"use strict";(()=>{var vb=Object.create')
# 9. alvos de toque
r('</style>\n<div class="pv-strip">',open('aud.css').read()+'\n</style>\n<div class="pv-strip">')
open('index.html','w').write(s)
