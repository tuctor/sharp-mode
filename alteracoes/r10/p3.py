s=open('sem-glow.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('</style>\n<div class="pv-strip">',open('gl.css').read()+'</style>\n<div class="pv-strip">')
r('className:"sfx-orb",ref','className:`sfx-orb ${Se.running?"lit":""}`,ref')
r('smJ("div",{className:"r7-halo"},void 0)','smJ("div",{className:"r7-halo",style:{"--hp":p/100}},void 0)')
r("ui.el.classList.remove('paused')}","ui.el.classList.remove('paused');ui.el.classList.toggle('lit',v==='run')}")
r("function close(){ui.el.classList.remove('open');","function close(){ui.el.classList.remove('open','lit');")
# as marcas do anel também acendem com o timer rodando
r("ring:1,glow:0,left:1};this.g=","ring:1,glow:0,left:1,lit:.5};this.g=")
r("['left',300]]","['left',300],['lit',600]]")
r("(lit?.55:.13)*v.ring","(lit?v.lit:.13)*v.ring")
r("orb.mark=true;set(ui.clock","orb.mark=true;orb.g.lit=run?.95:.4;set(ui.clock")
r("inl.mark=!idle;","inl.mark=!idle;inl.g.lit=b.running()?.95:.5;")
open('index.html','w').write(s)
