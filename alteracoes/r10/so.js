/* Onda viva: comprimento, altura e velocidade deslizam de um ritmo para o outro. */
window.SMArt.wave=(()=>{const mq=matchMedia('(prefers-reduced-motion:reduce)');return el=>{
  const cv=document.createElement('canvas'),x=cv.getContext('2d');cv.setAttribute('aria-hidden','true');el.prepend(cv);
  let W=0,H=0,rgb='255,255,255',raf=0,last=0,ph=0,first=true;const v={per:60,amp:.8,on:0,iso:0,spd:3},g={...v};
  const fit=()=>{const d=Math.min(devicePixelRatio||1,2.5);W=el.clientWidth;H=el.clientHeight;cv.width=W*d;cv.height=H*d;x.setTransform(d,0,0,d,0,0);rgb=(getComputedStyle(el).color.match(/[\d.]+/g)||[255,255,255]).slice(0,3).join();go()};
  const draw=n=>{x.clearRect(0,0,W,H);const mid=H/2,k=Math.PI*2/v.per,swell=mq.matches?1:.9+.1*Math.sin(n/1000*1.9),A=(H*.4)*v.amp*(.05+.95*v.on)*swell;x.lineJoin='round';
    // afina até zero nas pontas: a onda nunca parece cortada
    const y=(px,j)=>{const e=Math.sin(Math.PI*px/W)**.8,pk=1-v.iso*(.5-.5*Math.cos(px*k/3-ph/3));return mid+Math.sin(px*k-ph-j*.17)*A*(1-j*.085)*e*pk};
    const line=(j,w,a)=>{x.beginPath();for(let px=0;px<=W;px+=2)px?x.lineTo(px,y(px,j)):x.moveTo(px,y(px,j));x.lineWidth=w;x.strokeStyle=`rgba(${rgb},${a})`;x.stroke()};
    for(let j=9;j>0;j--)line(j,.9,(.05+.2*(1-j/10))*(.35+.65*v.on));
    if(v.on>.02){line(0,16,.028*v.on);line(0,9,.05*v.on);line(0,4.5,.1*v.on)}
    line(0,1.5,.4+.6*v.on)};
  const f=n=>{raf=0;const dt=Math.min(50,n-last);last=n;let mv=false;for(const p in v){const d=g[p]-v[p];if(mq.matches||Math.abs(d)<1e-3*Math.max(1,Math.abs(g[p])))v[p]=g[p];else{mv=true;v[p]+=d*(1-Math.exp(-dt/(p==='per'||p==='spd'?380:260)))}}
    if(!mq.matches)ph+=dt/1000*v.spd*(.08+.92*v.on);draw(n);if(mv||v.on>.01&&!mq.matches)raf=requestAnimationFrame(f)};
  const go=()=>{if(!raf){last=performance.now();raf=requestAnimationFrame(f)}},ro=new ResizeObserver(fit);ro.observe(el);
  return{set(o){Object.assign(g,o);if(first){first=false;Object.assign(v,o,{on:0})}go()},off(){ro.disconnect();cancelAnimationFrame(raf);cv.remove()}}}})();
