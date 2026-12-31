/* Foco em um toque a partir da Home. O som precisa ser liberado dentro do toque. */
window.smFocusNow=()=>{const f=window.SMFocus,b=f.bridge;window.smGo?.('Foco');if(!b)return;const p=b.phase();if(p!=='focus')return;b.ensure();
  setTimeout(()=>b.running()?f.open():document.querySelector('.focus-page .sfx-page-hold,.focus-controls')&&f.begin(),80)};
/* Botão voltar do celular: fecha o que está aberto, depois volta de tela, depois vai para Hoje. Só sai do app a partir de Hoje. */
(()=>{const seen=e=>e&&e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden';
  const arm=()=>{try{if(!history.state?.sm)history.pushState({sm:1},'')}catch{}};
  const step=()=>{
    const dlg=[...document.querySelectorAll('.sfx.open,.sfx-stage.open,[aria-modal=true]:not(.sfx):not(.sfx-stage)')].filter(seen).pop();
    if(dlg){if(dlg.matches('.td-welcome'))return false;(document.activeElement&&dlg.contains(document.activeElement)?document.activeElement:dlg).dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true,cancelable:true}));return true}
    const back=[...document.querySelectorAll('.app-main .sub-head button:first-child,.app-main .routine-back button,.app-main button[aria-label^="Voltar"]')].find(seen);if(back){back.click();return true}
    const tab=document.querySelector('.bottom-nav button.active'),first=document.querySelector('.bottom-nav button');if(tab&&first&&tab!==first){first.click();return true}
    return false};
  addEventListener('click',arm,true);
  addEventListener('popstate',()=>{if(history.state?.sm)return;if(step())arm();else history.back()})})();
