s=open('base.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
css='''/* ===== Rodada 10: pontos de constância + laranja só para "feito" e ação principal ===== */
.app,.smf-toast{--ember:#FF6A2B}
.app.theme-preto{--done:#FF6A2B;--done-fg:#1A0A02}
.theme-claro{--ember:#E8551A}
.app.theme-preto .ex-daily .btn-white{background:var(--ember)!important;color:#1A0A02!important;border:0!important;box-shadow:none!important;font-weight:600}
.app.theme-preto .ex-daily .btn-white svg{color:#1A0A02!important}
.smf-seg i,.smf-toast li i{background:var(--ember)}
.smf-toast li.up i{box-shadow:0 0 10px rgba(255,106,43,.8)}
.app .check-circle.checked{background:var(--ember)!important;border-color:var(--ember)!important;color:#1A0A02!important}
.app .habits-page .progress span{background:var(--ember)!important}
.app .sfx-page-hold:before{background:var(--ember)}
.app .sfx-page-hold span{mix-blend-mode:normal;color:var(--fg)}
.sm-week{margin:28px 0 8px}
.sm-week h2,.sm-year h2{margin:0;font-size:18px;line-height:24px;font-weight:600;letter-spacing:-.01em}
.sm-week-head,.sm-week-row{display:grid;grid-template-columns:minmax(0,1fr) repeat(7,20px);align-items:center;column-gap:3px}
.sm-week-head{margin:0 0 4px}
.sm-week-head span{text-align:center;font-size:12px;color:var(--muted)}
.sm-week-head span.now{color:var(--fg);font-weight:600}
.sm-week-row{width:100%;min-height:52px;padding:0;border:0;border-top:1px solid var(--border);background:none;color:var(--fg);text-align:left;font-size:15px;-webkit-tap-highlight-color:transparent}
.sm-week-row:disabled{opacity:1;cursor:default}
.sm-week-row>b{font-weight:500;padding-right:10px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sm-week-row:not(:disabled):active>b{opacity:.6}
.sm-dot{justify-self:center;width:12px;height:12px;box-sizing:border-box;border-radius:50%;background:#2c2c2e;transition:background .25s,transform .35s cubic-bezier(.3,1.7,.5,1)}
.theme-claro .sm-dot{background:#dcdce0}
.sm-dot.done{background:var(--ember)}
.sm-dot.half{background:linear-gradient(90deg,var(--ember) 50%,#2c2c2e 50%)}
.sm-dot.next{background:none;border:1px solid var(--border-strong,#3a3a3c)}
.sm-dot.off{width:4px;height:4px}
.sm-dot.now{outline:1px solid var(--muted);outline-offset:3px}
.sm-dot.now.done{outline-color:var(--ember);transform:scale(1.12)}
.sm-year{margin:24px 0 16px}
.sm-year-top{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin-bottom:14px}
.sm-year-top span{font-size:13px;color:var(--muted)}
.sm-year-scroll{overflow-x:auto;scrollbar-width:none;margin:0 -20px;padding:0 20px;overscroll-behavior-x:contain}
.sm-year-scroll::-webkit-scrollbar{display:none}
.sm-year-in{width:max-content}
.sm-year-m{position:relative;height:18px}
.sm-year-m span{position:absolute;font-size:12px;line-height:14px;color:var(--muted)}
.sm-year-g{display:grid;grid-auto-flow:column;grid-template-rows:repeat(7,14px);grid-auto-columns:14px}
.sm-year-g i{display:grid;place-items:center}
.sm-year-g i:before{content:"";width:9px;height:9px;border-radius:50%;background:var(--ember);opacity:var(--o,1)}
.sm-year-g i[data-z]:before{background:var(--border-strong,#3a3a3c);opacity:.55}
.sm-year-g i.sel:before{outline:1px solid var(--fg);outline-offset:2px;opacity:1}
.sm-year-foot{display:flex;align-items:center;justify-content:space-between;margin-top:12px;font-size:13px;color:var(--muted);min-height:20px}
.sm-year-foot b{color:var(--fg);font-weight:500}
.sm-year-key{display:flex;align-items:center;gap:5px}
.sm-year-key i{width:9px;height:9px;border-radius:50%;background:var(--ember);opacity:var(--o)}
.sm-year-nums{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:18px;border-top:1px solid var(--border);border-bottom:1px solid var(--border)}
.sm-year-nums div{padding:14px 0 14px 14px;border-left:1px solid var(--border)}
.sm-year-nums div:first-child{border:0;padding-left:0}
.sm-year-nums strong{display:block;font-size:22px;line-height:28px;font-weight:300;letter-spacing:-.02em;font-variant-numeric:tabular-nums;white-space:nowrap}
.sm-year-nums small{font-size:12px;line-height:16px;color:var(--muted)}
@media(prefers-reduced-motion:reduce){.sm-dot{transition:none}}
'''
r('</style>\n<div class="pv-strip">',css+'</style>\n<div class="pv-strip">')
js=r'''function SmWeek({state:e,update:a,onPlay:play}){let now=V(),D=Array.from({length:7},(_,i)=>V(Ue(new Date,i-6))),L=D.map(d=>"DSTQQSS"[qo(d).getDay()]),cls=(d,done,half,due=!0)=>`sm-dot ${!due?"off":done?"done":half?"half":d>=now?"next":""} ${d===now&&due?"now":""}`,row=(k,name,dots,lab,on,pressed)=>smJs("button",{type:"button",className:"sm-week-row",onClick:on,disabled:!on,"aria-pressed":pressed,"aria-label":lab},[smJ("b",{},name),...dots.map((c,i)=>smJ("span",{className:c,"aria-hidden":"true"},void 0,i))],k),ch=d=>!!Ls(e,d),fm=d=>e.focus.log[d]?.focusMin??0,n=f=>D.filter(f).length,used=e.train.dailyStarted===now;return smJs("section",{className:"sm-week","aria-label":"\xDAltimos 7 dias"},[smJs("div",{className:"sm-week-head"},[smJ("h2",{},"\xDAltimos 7 dias"),...L.map((x,i)=>smJ("span",{className:D[i]===now?"now":"","aria-hidden":"true"},x,i))]),row("c","Desafio",D.map(d=>cls(d,ch(d))),`Desafio do dia: feito em ${n(ch)} de 7 dias. ${ch(now)?"Feito hoje":"Fazer agora"}`,ch(now)||used?void 0:play),row("f","Foco 25 min",D.map(d=>cls(d,fm(d)>=25,fm(d)>0)),`Foco: feito em ${n(d=>fm(d)>=25)} de 7 dias. Abrir foco`,()=>window.smGo?.("Foco")),...e.habits.filter(h=>!h.archived).map(h=>{let due=Jt(h,now),ok=h.checks.includes(now);return row(h.id,h.name,D.map(d=>cls(d,h.checks.includes(d),!1,Jt(h,d)||h.checks.includes(d))),`${h.name}: feito em ${D.filter(d=>h.checks.includes(d)).length} dos \xFAltimos 7 dias. ${due?ok?"Desmarcar hoje":"Marcar hoje":"Hoje n\xE3o est\xE1 programado"}`,due?()=>{ok||Me(12),a(q=>{let x=q.habits.find(z=>z.id===h.id);x&&pd(x,now)})}:void 0,due?ok:void 0)})])}
function SmYear({state:e}){let ref=(0,F.useRef)(null),[sel,setSel]=(0,F.useState)(null),now=V(),data=(0,F.useMemo)(()=>{let mon=Ue(new Date,-(new Date().getDay()+6)%7),st=Ue(mon,-52*7),out=[];for(let i=0;;i++){let d=V(Ue(st,i));if(d>now)break;out.push([d,smScore(e,d)?.score??null])}return out},[e,now]),op=v=>v<40?.3:v<60?.5:v<80?.75:1,last=data.slice(-30),act=last.filter(x=>x[1]!=null).length,min=last.reduce((t,[d])=>t+(e.focus.log[d]?.focusMin??0),0),fmtD=d=>Be(d,{day:"numeric",month:"short"}),mon=[];data.forEach(([d],i)=>{if(i%7===0){let m=d.slice(0,7),p=mon[mon.length-1];if(!p||p[0]!==m){let w=i/7;if(p&&w-p[1]<3)mon.pop();mon.push([m,w,Be(d,{month:"short"}).replace(".","")])}}});(0,F.useEffect)(()=>{let x=ref.current;x&&(x.scrollLeft=x.scrollWidth)},[]);let cur=sel??data[data.length-1];return smJs("section",{className:"sm-year","aria-label":"Const\xE2ncia"},[smJs("div",{className:"sm-year-top"},[smJ("h2",{},"Const\xE2ncia"),smJ("span",{},"\xDAltimos 12 meses")]),smJ("div",{className:"sm-year-scroll",ref,tabIndex:0,role:"img","aria-label":`Mapa dos \xFAltimos 12 meses. ${act} dias ativos nos \xFAltimos 30.`,onClick:ev=>{let i=ev.target.closest?.("i")?.dataset.i;i!=null&&setSel(data[+i])}},smJs("div",{className:"sm-year-in"},[smJ("div",{className:"sm-year-m"},mon.map(([k,w,t])=>smJ("span",{style:{left:w*14}},t,k))),smJ("div",{className:"sm-year-g"},data.map(([d,v],i)=>smJ("i",{"data-i":i,"data-z":v==null?"":void 0,className:sel&&sel[0]===d?"sel":void 0,style:v==null?void 0:{"--o":op(v)}},void 0,d)))])),smJs("div",{className:"sm-year-foot"},[smJs("span",{role:"status"},[`${cur[0]===now?"Hoje":fmtD(cur[0])} \xB7 `,smJ("b",{},cur[1]==null?"sem registro":`nota ${cur[1]}`)]),smJs("span",{className:"sm-year-key","aria-hidden":"true"},["menos",...[.3,.5,.75,1].map(o=>smJ("i",{style:{"--o":o}},void 0,o)),"mais"])]),smJs("div",{className:"sm-year-nums"},[smJs("div",{},[smJ("strong",{},min>=60?`${Math.floor(min/60)}h${min%60?String(min%60).padStart(2,"0"):""}`:`${min} min`),smJ("small",{},"de foco em 30 dias")]),smJs("div",{},[smJ("strong",{},`${act}/30`),smJ("small",{},"dias ativos")]),smJs("div",{},[smJ("strong",{},`${Cs(e)} ${Cs(e)===1?"dia":"dias"}`),smJ("small",{},"melhor sequ\xEAncia")])])])}
'''
r('function SmFeats({state:e,update:a}){',js+'function SmFeats({state:e,update:a,go}){window.smGo=go;')
r('smJ(SmFeats,{state:o,update:se})','smJ(SmFeats,{state:o,update:se,go:ee})')
# Home: semana em pontos no lugar dos três cartões de números (que vão para o Perfil)
a=s.index('(0,w.jsxs)("div",{className:"ex-stats sm-tiles"');b=s.index('(0,w.jsx)("div",{className:"section-heading",children:(0,w.jsx)("h2",{children:"Treinos de 1 minuto"',a)
s=s[:a]+'(0,u.jsx)(SmWeek,{state:e,update:a,onPlay:()=>i(pr(e))}),'+s[b:]
r('(0,u.jsx)(SmProfileCard,{state:e}),','(0,u.jsx)(SmYear,{state:e}),(0,u.jsx)(SmProfileCard,{state:e}),')
# histórico de exemplo mais longo, com uma falha no 7º dia para não mudar a sequência atual
r(',e.train.levels={schulte:3,encontre50:3',''';{let q=Oe(77);for(let n=8;n<=330;n++){let p=n<45?.86:n<110?.7:n<200?.5:n<270?.3:.12;if(q()>p)continue;e.habits.forEach(h=>{q()<p&&h.checks.push(a(n))});q()<.8&&(e.focus.log[a(n)]={focusMin:q()<.75?25:q()<.5?50:15,focusSessions:1,hrvMin:0,hrvSessions:0,breathMin:0});q()<.75&&e.drills.push(o("reacao",n,"padrao",1,Math.round(330+q()*60),1,{bestMs:300}))}}e.train.levels={schulte:3,encontre50:3''')
r('Op="sharkmode-preview-v6"','Op="sharkmode-preview-r10"')
r('and white line-strand illustrations such as a rosette and a braided wave.','white line-strand illustrations such as a rosette, and orange kept for what is done and the main action: week dots per habit and a year map of dots.')
r('<title>Sharp Mode · Rodada 7</title>' if '<title>Sharp Mode · Rodada 7</title>' in s else '<title>Sharp Mode</title>','<title>Sharp Mode · Rodada 10</title>')
open('index.html','w').write(s)
