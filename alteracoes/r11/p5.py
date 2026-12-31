s=open('../r10/index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r('Op="sharkmode-preview-r10"','Op="sharkmode-preview-r11"')
# dados: abre como usuário novo; o histórico de exemplo vira opção
r('function $2(){let e=_m();e.profile.name="Campe\\xE3o",e.profile.proPreview=!0;','function smFull(){try{return localStorage.getItem(Op+"-full")==="1"}catch{return!1}}window.smMode=f=>{try{localStorage.setItem(Op+"-full",f?"1":"0"),localStorage.removeItem(Op)}catch{}location.reload()};function $2(){let e=_m();e.profile.proPreview=!0;if(!smFull())return e;e.profile.name="Campe\\xE3o";')
r('<span>dados de exemplo · ranking simulado</span>','<span></span><button type="button" onclick="window.smMode(0)">Usuário novo</button><button type="button" onclick="window.smMode(1)">Com histórico</button>')
r('<button type="button" onclick="window.sharkReset&&window.sharkReset()">Reiniciar</button>','')
# nota: sem nenhum hábito criado, os 15 pontos ficam em aberto
r('hp=k.habitsDue?k.habitsDone/k.habitsDue:1;return{score:','hp=k.habitsDue?k.habitsDone/k.habitsDue:smNoHabit(e)?0:1;return{score:')
r('function smScore(e,d){','function smNoHabit(e){return!e.habits.some(h=>!h.archived)}\nfunction smScore(e,d){')
r('`Nenhum h\\xE1bito marcado para ${d===V()?"hoje":"ontem"} \\xB7 nota cheia`','smNoHabit(e)?"Escolha um h\\xE1bito para somar at\\xE9 15 pontos.":`Nenhum h\\xE1bito marcado para ${d===V()?"hoje":"ontem"} \\xB7 nota cheia`')
r('ranked:!!x.ranks?.[d],','ranked:!!x.ranks?.[d],noh:smNoHabit(e),');r('s.fp>=1&&s.hd>=s.hdue;','s.fp>=1&&s.hd>=s.hdue&&!s.noh;')
# nomes
r('`Sharp Score m\\xE9dio ${avg} de 100`','`Nota m\\xE9dia ${avg} de 100`');r('"Sem Sharp Score ainda"','"Sem nota ainda"');r('"SHARP SCORE M\\xC9DIO"','"NOTA M\\xC9DIA"')
r('"Como o Sharp Score \\xE9 calculado"','"Como a nota do dia \\xE9 calculada"');r('Card do Sharp Score','Card da nota do dia')
h=s.index('</head>') if '</head>' in s else s.index('<style');s=s[:h]+s[h:].replace('SHARP SCORE','NOTA DO DIA').replace('Sharp Score','Nota do dia')
r('children:G})]},G))}),S==="habit"','children:G})]},G))}),S==="habit"',0) if 0 else None
r('(0,u.jsx)("span",{children:G}),(0,u.jsx)(wx,{className:"nav-fin"})','(0,u.jsx)("span",{children:G==="Ativar"?"Hoje":G}),(0,u.jsx)(wx,{className:"nav-fin"})')
r('"Voltar para Ativar"','"Voltar para Hoje"')
assert s.count('Encontre 1 a X')>0;s=s.replace('Encontre 1 a X','N\\xFAmeros em ordem')
# Home
a=s.index('(0,w.jsx)("header",{className:"page-head",children:(0,w.jsxs)("div",{children:[(0,w.jsx)("h1",{children:"Ativar"})')
b=s.index('(0,w.jsx)("div",{className:"section-heading",children:(0,w.jsx)("h2",{children:"Treinos de 1 minuto"})})')
s=s[:a]+'(0,u.jsx)(SmToday,{state:e,update:a,onPlay:()=>i(pr(e)),onRanking:()=>s("ranking"),onNewHabit:nh}),(0,u.jsx)(SmMore,{n:Rm.length+1,children:[(0,w.jsx)("div",{className:"section-heading",children:(0,w.jsx)("h2",{children:"Treinos de 1 minuto"})}),'+s[b+len('(0,w.jsx)("div",{className:"section-heading",children:(0,w.jsx)("h2",{children:"Treinos de 1 minuto"})}),'):]
r('(0,w.jsx)("p",{className:"r7-suggest",children:"Sugerido hoje"}),','')
r('"ex-list r7-collapsible"','"ex-list"')
r('(0,u.jsx)(SmListMore,{n:Rm.length-3,more:`Ver todos os treinos (${Rm.length+1})`,less:"Mostrar menos"}),','')
r('nem prometem efeito no dia a dia."}),d]})}','nem prometem efeito no dia a dia."})]}),d]})}')
r('function vp({state:e,update:a,plan:t}){','function vp({state:e,update:a,plan:t,onNewHabit:nh}){')
r('(0,u.jsx)(vp,{state:o,update:se,plan:te})','(0,u.jsx)(vp,{state:o,update:se,plan:te,onNewHabit:()=>oe("habit")})')
r('function SmListMore({n,more,less}){',open('today.js').read()+'\nfunction SmListMore({n,more,less}){')
r('</style>\n<div class="pv-strip">',open('today.css').read()+'\n</style>\n<div class="pv-strip">')
open('index.html','w').write(s)
