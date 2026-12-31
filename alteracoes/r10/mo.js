/* Desenhos vivos: roseta da Home, machado das patentes e a roseta que vira losango ao longo da lição. */
window.SMArt=(()=>{const mq=matchMedia('(prefers-reduced-motion:reduce)'),clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),io=t=>t<.5?4*t*t*t:1-(-2*t+2)**3/2,seg=(t,a,b)=>clamp((t-a)/(b-a)),TAU=Math.PI*2;
function canvas(el){el.classList.add('live');const cv=document.createElement('canvas'),x=cv.getContext('2d');cv.setAttribute('aria-hidden','true');el.prepend(cv);return{cv,x,S:0,W:0,H:0,fit(units){const d=Math.min(devicePixelRatio||1,2.5),w=el.clientWidth,h=el.clientHeight,s=Math.min(w,h);cv.width=w*d;cv.height=h*d;this.k=d*s/units;x.setTransform(this.k,0,0,this.k,w*d/2,h*d/2);this.W=w*d/this.k;this.H=h*d/this.k;this.s=s},clear(){x.clearRect(-this.W/2,-this.H/2,this.W,this.H)},rgb(){return(getComputedStyle(el).color.match(/[\d.]+/g)||[255,255,255]).slice(0,3).join()}}}
/* um laço por desenho; para sozinho quando não há nada mudando */
function loop(step){let raf=0,last=0;const f=n=>{raf=0;const dt=Math.min(50,n-last);last=n;if(step(n,dt))raf=requestAnimationFrame(f)};return{go(){if(!raf){last=performance.now();raf=requestAnimationFrame(f)}},stop(){cancelAnimationFrame(raf);raf=0}}}
function watch(el,c,units,go){const ro=new ResizeObserver(()=>{c.fit(units);go()});ro.observe(el);return ro}

function rose(el){const c=canvas(el),{x}=c,T0=performance.now()+120;let pulse=-9,rgb='255,255,255';
  const L=[...Array(96)].map((_,i)=>{const k=i%12,p=Math.floor(i/12);return{p,k,a:p*Math.PI/4+(k-5.5)*1.5*Math.PI/180,rx:85.3+6.2*Math.sin(k*.95),ry:40.9+k*1.42,o:.15+.05*(5.5-Math.abs(k-5.5))}});
  const l=loop(n=>{const t=mq.matches?9:(n-T0)/1000,pt=(n-pulse)/1000;c.clear();
    for(const q of L){const e0=clamp(seg(t,0,1.7)*2-q.p/8*.7-q.k/12*.3);if(e0<=0)continue;const e=1-(1-e0)**3,w=pt<1.6?Math.exp(-(((pt*1.15-q.k/12*.55)*5-1)**2)):0;
      x.save();x.rotate(q.a);x.beginPath();x.ellipse(56.9+w*7,0,q.rx+w*5,q.ry,0,Math.PI,Math.PI+TAU*e);x.lineWidth=.8+(1-e)*.7+w*.4;x.strokeStyle=`rgba(${rgb},${clamp(q.o+(1-e)*.45+w*.5)})`;x.stroke();x.restore()}
    return t<1.9||pt<1.7});
  const ro=watch(el,c,310,()=>{rgb=c.rgb();l.go()});
  // tocar na nota manda uma onda pelas linhas
  const tap=()=>{if(!mq.matches){pulse=performance.now();l.go()}},z=el.closest('.r7-hero')?.querySelector('.r7-hero-center');z?.addEventListener('pointerdown',tap);
  return()=>{ro.disconnect();l.stop();z?.removeEventListener('pointerdown',tap);c.cv.remove()}}

function axe(el){const F=window.SMFeats,c=canvas(el),{x}=c,A=F.axe(),T0=performance.now()+250;
  const l=loop(n=>{const t=mq.matches?9:(n-T0)/1000;c.clear();x.lineCap=x.lineJoin='round';A.forEach((p,i)=>{if(p.pts===A.blade)return;const s=Math.min(.7,i*.028);x.strokeStyle=`rgba(255,255,255,${p.o})`;x.lineWidth=p.w;F.trace(x,p.pts,io(seg(t,s,s+1)))});
    const b=seg(t,1.35,2);x.strokeStyle='#fff';x.lineWidth=3;F.trace(x,A.blade,b);if(b>0&&b<1)F.spark(x,F.along(A.blade,b),1);return t<2.2});
  const ro=watch(el,c,362,()=>l.go());return()=>{ro.disconnect();l.stop();c.cv.remove()}}

/* m: 0 = roseta, 1 = losango. end: a borda é afiada com a faísca */
function lesson(el){const F=window.SMFeats,c=canvas(el),{x}=c,P=[];let m=0,g=0,a=0,end=0,hit=false,rgb='255,255,255';
  let drawn=0;const l=loop((n,dt)=>{if(c.s<96){c.clear();return false}
    // parada, gira tão devagar que 20 quadros por segundo bastam: poupa bateria
    if(!end&&Math.abs(g-m)<.002&&a>.99&&n-drawn<50)return true;drawn=n;c.clear();if(mq.matches){m=g;a=1}else{m+=(g-m)*(1-Math.exp(-dt/520));a+=(1-a)*(1-Math.exp(-dt/500))}
    const t=end?(mq.matches?9:(n-end)/1000):0;x.save();if(!mq.matches)x.rotate(n/120000*TAU*(1-m));
    for(const q of F.LINES){const k=io(clamp(m*1.25-q.pet*.02-q.k*.008));x.beginPath();q.p.forEach((p,j)=>{const px=p[0]+(p[2]-p[0])*k,py=p[1]+(p[3]-p[1])*k;j?x.lineTo(px,py):x.moveTo(px,py)});x.strokeStyle=`rgba(${rgb},${a*(q.o*(1-k)*.8+k*(.03+.006*q.k))})`;x.lineWidth=.9;x.stroke()}x.restore();
    if(end){const b=seg(t,.45,1.15);x.strokeStyle=`rgb(${rgb})`;x.lineWidth=2.2;F.trace(x,F.EDGE,b);if(b>0&&b<1){const p=F.along(F.EDGE,b);F.spark(x,p,1);for(let i=0;i<3;i++)P.push({x:p[0],y:p[1],vx:(Math.random()-.35)*150,vy:-20-Math.random()*120,l:.35+Math.random()*.4,a:0})}
      if(b>=1&&!hit){hit=true;F.ping(.7)}
      if(b>=1){x.fillStyle=`rgb(${rgb})`;const s=30*(1-(1-seg(t,1.15,1.5))**3);x.beginPath();x.moveTo(0,-s);x.lineTo(s,0);x.lineTo(0,s);x.lineTo(-s,0);x.fill()}
      x.lineCap='round';for(const s of P){s.a+=dt/1000;const k=1-s.a/s.l;if(k<=0)continue;s.vy+=420*dt/1000;s.x+=s.vx*dt/1000;s.y+=s.vy*dt/1000;x.strokeStyle=`rgba(255,106,43,${k})`;x.lineWidth=1.3*k+.3;x.beginPath();x.moveTo(s.x,s.y);x.lineTo(s.x-s.vx*.03,s.y-s.vy*.03);x.stroke()}}
    return!mq.matches&&(!end||t<2.6)});
  const ro=watch(el,c,372,()=>{rgb=c.rgb();l.go()});
  return{set(v,fim){g=v;if(fim&&!end){end=performance.now()}l.go()},off(){ro.disconnect();l.stop();c.cv.remove()}}}
return{rose,axe,lesson}})();
