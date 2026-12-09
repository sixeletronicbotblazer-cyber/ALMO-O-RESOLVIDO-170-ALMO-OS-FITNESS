
// Configure três links próprios e distintos. O upgrade entrega o mesmo Completo.
const CHECKOUT_BASICO = '';
const CHECKOUT_COMPLETO = '';
const CHECKOUT_UPGRADE = '';
// Pode ser definido antes deste script em uma integração de hospedagem.
const CONFIG = Object.freeze({
 CHECKOUT_BASICO, CHECKOUT_COMPLETO, CHECKOUT_UPGRADE,
 ...(window.ALMOCO_CONFIG || {})
});
const PRICES = Object.freeze({basico:19.90,completo:29.90,upgrade:24.90});
const upgradeDialog = document.getElementById('upgrade-dialog');
const unavailableDialog = document.getElementById('checkout-dialog');
const basicButton = document.querySelector('[data-plan="basico"]');
const SESSION_KEY = 'almoco-resolvido.upgrade-declined.v1';
let declinedInMemory = false;
let upgradeOutcome = '';
let navigating = false;

function track(event, fields={}) {
 const payload={event,product:'almoco_resolvido_170',...fields};
 window.dataLayer=window.dataLayer||[];
 if(Array.isArray(window.dataLayer)) window.dataLayer.push(payload);
 window.dispatchEvent(new CustomEvent('almoco:analytics',{detail:payload}));
}
function hasDeclined(){
 try{return declinedInMemory||sessionStorage.getItem(SESSION_KEY)==='1'}catch{return declinedInMemory}
}
function rememberDecline(){
 declinedInMemory=true;
 try{sessionStorage.setItem(SESSION_KEY,'1')}catch{}
}
function checkoutFor(plan){
 return {basico:CONFIG.CHECKOUT_BASICO,completo:CONFIG.CHECKOUT_COMPLETO,upgrade:CONFIG.CHECKOUT_UPGRADE}[plan];
}
function goCheckout(plan){
 if(navigating)return;
 const raw=checkoutFor(plan);
 let url;
 try{
  if(!raw)throw new Error('unconfigured');
  url=new URL(raw);
  if(url.protocol!=='https:')throw new Error('invalid_protocol');
 }catch{
  track('checkout_unavailable',{plan,value:PRICES[plan],currency:'BRL'});
  unavailableDialog.querySelector('p').textContent='O checkout desta opção ainda não foi conectado. Nenhum pagamento será solicitado nesta apresentação.';
  unavailableDialog.showModal();return;
 }
 const navigation=new CustomEvent('almoco:checkout',{cancelable:true,detail:{plan,url:url.href,value:PRICES[plan],currency:'BRL'}});
 // Permite à hospedagem interceptar a navegação. Não confirma uma compra.
 if(!window.dispatchEvent(navigation))return;
 navigating=true;
 track('begin_checkout',{plan,value:PRICES[plan],currency:'BRL'});
 location.assign(url.href);
}
function openUpgrade(){
 if(upgradeDialog.open)return;
 upgradeOutcome='';
 upgradeDialog.showModal();
 track('open_upgrade',{plan:'upgrade',value:PRICES.upgrade,currency:'BRL'});
}
document.querySelector('[data-plan="completo"]').addEventListener('click',()=>{
 track('click_complete',{plan:'completo',value:PRICES.completo,currency:'BRL'});
 goCheckout('completo');
});
basicButton.addEventListener('click',()=>{
 track('click_basic',{plan:'basico',value:PRICES.basico,currency:'BRL'});
 if(hasDeclined()){goCheckout('basico');return;}
 openUpgrade();
});
document.getElementById('upgrade-accept').addEventListener('click',()=>{
 upgradeOutcome='accepted';
 track('accept_upgrade',{plan:'upgrade',value:PRICES.upgrade,currency:'BRL'});
 upgradeDialog.close('accepted');goCheckout('upgrade');
});
document.getElementById('upgrade-decline').addEventListener('click',()=>{
 upgradeOutcome='declined';rememberDecline();
 track('decline_upgrade',{plan:'basico',value:PRICES.basico,currency:'BRL'});
 upgradeDialog.close('declined');goCheckout('basico');
});
document.getElementById('upgrade-close').addEventListener('click',()=>upgradeDialog.close('dismissed'));
upgradeDialog.addEventListener('close',()=>{
 if(!upgradeOutcome){track('close_upgrade',{plan:'upgrade'});basicButton.focus({preventScroll:true});}
});
// Escape usa o cancelamento nativo do dialog e nunca inicia checkout.
window.addEventListener('pageshow',()=>{navigating=false;});
if('IntersectionObserver' in window){
 const observer=new IntersectionObserver(entries=>{
  if(entries.some(entry=>entry.isIntersecting)){
   track('view_plans');observer.disconnect();
  }
 },{threshold:0.15});
 observer.observe(document.getElementById('oferta'));
}
// Purchase só deve ser enviado na confirmação real do provedor de pagamento.
