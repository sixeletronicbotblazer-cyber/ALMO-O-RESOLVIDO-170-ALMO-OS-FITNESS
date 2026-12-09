from pathlib import Path
import re,base64,shutil,json
R=Path(__file__).resolve().parent

CSS=r'''
/* Oferta dupla + upgrade. Identidade da página preservada. */
.plan>.price{border-top:0;border-bottom:1px solid var(--line);padding:18px 0 20px;margin-top:12px}.plan>.plan-list{margin-top:20px}.upgrade-dialog{padding:48px 23px 21px;width:calc(100% - 28px);max-width:470px;max-height:calc(100vh - 28px);max-height:calc(100dvh - 28px);overflow-y:auto;overscroll-behavior:contain;border:1px solid #d9b5a1;border-radius:22px;background:var(--paper);color:var(--ink);box-shadow:0 24px 80px #2d14295c;text-align:center}.upgrade-dialog::backdrop{background:rgba(37,15,22,.83);backdrop-filter:blur(5px)}.upgrade-close{position:absolute;right:10px;top:8px;display:flex;align-items:center;justify-content:center;width:44px;height:44px;min-height:44px;border:0;background:transparent;border-radius:50%;color:#67504e;font-size:29px;line-height:1}.upgrade-close:active{background:#eee3d6}.upgrade-badge{display:inline-flex;align-items:center;gap:6px;border:1px solid #d8c2ac;border-radius:99px;padding:6px 11px;color:var(--wine);font-size:10px;font-weight:600;letter-spacing:.06em;line-height:1.4}.upgrade-dialog h2{font-size:29px;line-height:1.15;margin-top:18px;color:var(--wine);letter-spacing:-.035em;text-wrap:balance}.upgrade-dialog h2 strong{color:#138b42;font-weight:600}.upgrade-dialog>.upgrade-sub{font-size:15px;line-height:1.55;margin:14px 0 17px}.upgrade-list{padding:0;margin:0 0 18px;list-style:none;text-align:left;display:grid;gap:9px}.upgrade-list li{display:flex;align-items:flex-start;gap:9px;font-size:14px;line-height:1.45;color:#54423d}.upgrade-list .icon{color:#15954a;width:17px;height:17px;margin-top:2px}.upgrade-price{border:1px solid #d8ceba;border-radius:15px;background:#f3eee0;padding:14px 12px;margin:18px 0 17px}.upgrade-price .upgrade-package{display:block;color:#70604f;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase}.upgrade-price del{display:block;margin-top:8px;color:#85746a;font-size:13px;text-decoration-color:#ac4c51}.upgrade-price .upgrade-total{display:block;font-size:48px;font-weight:600;line-height:1.1;letter-spacing:-.055em;color:#138b42;margin:7px 0 2px}.upgrade-dialog .upgrade-accept{font-size:15px;min-height:55px;padding-left:14px;padding-right:14px}.upgrade-dialog .upgrade-micro{font-size:12px;color:#766d60;margin:11px 0 2px;line-height:1.5}.upgrade-decline{display:block;width:100%;border:0;background:transparent;color:#6c5f55;font-size:13px;line-height:1.4;min-height:44px;margin-top:8px;padding:10px 6px;text-decoration:underline;text-underline-offset:3px}.upgrade-decline:active{color:#351e20}.upgrade-dialog .btn:disabled,.purchase:disabled{opacity:.65;cursor:wait}html:has(dialog[open]){overflow:hidden;scrollbar-gutter:stable}
@media(max-width:360px){.upgrade-dialog{padding:43px 18px 16px;border-radius:18px}.upgrade-dialog h2{font-size:25px}.upgrade-dialog>.upgrade-sub{font-size:14px;margin-top:12px}.upgrade-list{gap:8px}.upgrade-list li{font-size:13px}.upgrade-price .upgrade-total{font-size:43px}.upgrade-price{padding:12px;margin:15px 0}.upgrade-dialog .upgrade-accept{font-size:14px}.upgrade-decline{font-size:12px}}
@font-face{font-family:Rounded;src:url('fonts/nunito-400.ttf');font-weight:400;font-display:swap}@font-face{font-family:Rounded;src:url('fonts/nunito-500.ttf');font-weight:500;font-display:swap}@font-face{font-family:Rounded;src:url('fonts/nunito-600.ttf');font-weight:600;font-display:swap}@font-face{font-family:Rounded;src:url('fonts/nunito-700.ttf');font-weight:700;font-display:swap}@font-face{font-family:Rounded;src:url('fonts/nunito-800.ttf');font-weight:800;font-display:swap}@font-face{font-family:Rounded;src:url('fonts/nunito-900.ttf');font-weight:900;font-display:swap}
/* V5: leitura arredondada e bônus com destaque. */
.upgrade-dialog h2 strong{font-weight:900}
body{font-family:Rounded,Arial,sans-serif;font-weight:500}h1,h2,h3{font-family:Rounded,Arial,sans-serif;font-weight:800;letter-spacing:-.035em}strong,b,.badge,.btn,.purchase{font-weight:800}.btn{font-size:16px}em{font-family:Rounded,Arial,sans-serif;font-weight:800;font-style:italic}.lead,.section-head p{font-weight:500}.upgrade-dialog{padding:38px 22px 17px;border:1px solid #d5b6a2;border-radius:24px;background:linear-gradient(145deg,#fffdf5,#f8f2e5);box-shadow:0 28px 85px #190b1266}.upgrade-dialog h2{font-size:28px;font-weight:900;line-height:1.15;margin-top:15px;letter-spacing:-.04em}.upgrade-badge{background:#f1e3dc;font-weight:800;font-size:10px;border:0;padding:7px 12px}.upgrade-dialog>.upgrade-sub{font-size:14px;font-weight:600;line-height:1.45;margin:11px 0 14px}.upgrade-list{gap:8px;margin-bottom:0}.upgrade-list li{align-items:center;gap:11px;background:#fffdf8;border:1px solid #e9d9bc;box-shadow:0 2px 0 #a7824020;border-radius:12px;padding:10px 12px}.bonus-star{width:32px;height:32px;flex-shrink:0;display:grid;place-items:center;border-radius:10px;background:#faedc6;color:#a16b0b;font-size:21px;line-height:1}.upgrade-list li>span:last-child{display:grid;gap:1px}.upgrade-list small{font-size:9px;letter-spacing:.1em;font-weight:900;color:#9a4b40;line-height:1.2}.upgrade-list strong{font-size:14px;font-weight:800;color:#493932;line-height:1.25}.upgrade-price{display:flex;align-items:center;justify-content:center;gap:11px;background:transparent;border:0;border-radius:0;padding:0;margin:15px 0 12px}.upgrade-price .upgrade-total{font-size:43px;line-height:1;margin:0;font-weight:900;letter-spacing:-.055em}.upgrade-price .upgrade-now{font-size:11px;font-weight:800;line-height:1.35;color:#6d6655;text-align:left}.upgrade-dialog .upgrade-accept{font-size:16px;font-weight:900;min-height:55px;border-radius:16px;background:#23cf64;box-shadow:0 5px 0 #15944b,0 9px 22px #23cf6426}.upgrade-dialog .upgrade-accept:active{transform:translateY(2px);box-shadow:0 3px 0 #15944b}.upgrade-dialog .upgrade-micro{margin-top:14px;font-size:11px;font-weight:600}.upgrade-decline{font-size:12px;font-weight:600;margin-top:3px;min-height:44px}.upgrade-close{font-family:Rounded,Arial,sans-serif;font-weight:800}
@media(max-width:360px){.upgrade-dialog{padding:39px 16px 13px}.upgrade-dialog h2{font-size:24px}.upgrade-list li{padding:9px;gap:9px}.upgrade-list strong{font-size:13px}.upgrade-list small{font-size:9px}.upgrade-dialog>.upgrade-sub{font-size:13px}.upgrade-price .upgrade-total{font-size:39px}.upgrade-dialog .upgrade-accept{font-size:15px}.upgrade-badge{font-size:9px}}

'''

CHECK='<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4 4L19 6"/></svg>'
BONUSES=['Cardápios da Semana','Lista de Compras','Trocas na Cozinha','Marmitas Bem Organizadas']
MODAL='''
<dialog class="upgrade-dialog" id="upgrade-dialog" aria-labelledby="upgrade-title" aria-describedby="upgrade-description">
 <button class="upgrade-close" id="upgrade-close" type="button" aria-label="Fechar oferta e voltar à página" autofocus>×</button>
 <span class="upgrade-badge">UMA CONDIÇÃO ESPECIAL PARA VOCÊ</span>
 <h2 id="upgrade-title">Espere! Por <strong>mais R$ 5,00</strong>, leve o pacote completo.</h2>
 <p class="upgrade-sub" id="upgrade-description">Leve as 170 receitas e deixe os próximos almoços mais fáceis de organizar com estes 4 bônus:</p>
 <ul class="upgrade-list">'''+''.join('<li><span class="bonus-star" aria-hidden="true">★</span><span><small>BÔNUS '+str(i)+' INCLUÍDO</small><strong>'+b+'</strong></span></li>' for i,b in enumerate(BONUSES,1))+'''</ul>
 <div class="upgrade-price"><span class="upgrade-now">PACOTE COMPLETO<br>Pagamento único</span><strong class="upgrade-total">R$ 24,90</strong></div>
 <button class="btn upgrade-accept" id="upgrade-accept" type="button">Quero liberar meus 4 bônus →</button>
 <p class="upgrade-micro">Pagamento único · 7 dias de garantia</p>
 <button class="upgrade-decline" id="upgrade-decline" type="button">Não, quero só as receitas por R$ 19,90</button>
</dialog>
'''

JS=r'''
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
'''

def patch(source):
 source=source.replace('</style>',CSS+'</style>',1)
 def rearrange(match):
  block=match.group(0)
  price=re.search(r'<div class="price">.*?</div>',block,re.S).group(0)
  block=block.replace(price,'',1).replace('</header>','</header>'+price,1)
  if 'id="plano-basico"' in block:
   block=block.replace('Quero começar com o básico','Quero só as receitas')
  return block
 source=re.sub(r'<article class="plan .*?</article>',rearrange,source,flags=re.S)
 source=source.replace('<script>',MODAL+'<script>',1)
 source=re.sub(r'<script>.*?</script>','<script>'+JS+'</script>',source,count=1,flags=re.S)
 return source

local=patch((R/'base-v3.html').read_text())
(R/'index.html').write_text(local)
(R/'styles-upgrade.css').write_text(CSS)
(R/'upgrade.js').write_text(JS)
def embed(p):
 mime={'.webp':'image/webp','.ttf':'font/ttf','.woff2':'font/woff2'}[p.suffix]
 return 'data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()
standalone=local
for p in (R/'assets').glob('*.webp'):standalone=standalone.replace('assets/'+p.name,embed(p))
for p in (R/'fonts').glob('*'):
 if p.suffix in ['.ttf','.woff2']:standalone=standalone.replace('fonts/'+p.name,embed(p))
(R/'Almoco-Resolvido-170.html').write_text(standalone)
(R/'dist').mkdir(exist_ok=True)
shutil.copy2(R/'index.html',R/'dist/index.html')
for folder in ['assets','fonts']:shutil.copytree(R/folder,R/'dist'/folder,dirs_exist_ok=True)
(R/'.openai').mkdir(exist_ok=True)
(R/'.openai/hosting.json').write_text('{"static":{"directory":"dist"}}')
print(json.dumps({'bytes':len(standalone.encode()),'regular':29.90,'basic':19.90,'upgrade':24.90,'delta':5.00}))
