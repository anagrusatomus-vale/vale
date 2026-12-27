/* Vale! · vibraciones
   Tres caminos, por orden:
   - app:  ValeApp.toque(tipo), si la app nativa lo ofrece (elige ella la fuerza).
   - web:  navigator.vibrate, en Android.
   - ios:  Safari no tiene navigator.vibrate y desde iOS 26.5 solo vibra cuando el dedo acciona de verdad un
           <input type="checkbox" switch>. Por eso cada botón lleva encima una etiqueta transparente con un interruptor
           oculto: el toque pasa al botón y, de paso, acciona el interruptor. Es un toque por pulsación, de fuerza fija;
           no se puede vibrar durante el giro de la ruleta. Misma técnica que ios-haptics (MIT).
   Tipos: paso (casilla de la ruleta), fin (se para), toque, firme, si, no, fiesta (ganas puntos), canje. */
(()=>{
const MS={paso:14,fin:35,toque:12,firme:22,si:[18,60,30],no:[25,70,25],fiesta:[30,40,60],canje:40};
const app=window.ValeApp,ios=/iP(hone|od)/.test(navigator.userAgent);
const modo=app&&typeof app.toque==='function'?'app':ios?('switch' in HTMLInputElement.prototype?'ios':''):navigator.vibrate&&matchMedia('(pointer:coarse)').matches?'web':'';
let on=!!modo;try{if(localStorage.getItem('vale.vib')==='"no"')on=false}catch(e){}
function da(t){if(!on)return;try{if(modo==='app')app.toque(t);else if(modo==='web')navigator.vibrate(MS[t]||MS.toque)}catch(e){}}

// iPhone: una etiqueta por botón. El interruptor va dentro y no con for=, porque muchos botones se repintan al pulsarlos.
function pon(b){
  if(b.querySelector(':scope>.vibt'))return;
  const l=document.createElement('label'),s=document.createElement('input');
  l.className='vibt';l.setAttribute('aria-hidden','true');s.type='checkbox';s.setAttribute('switch','');s.tabIndex=-1;
  s.addEventListener('click',e=>e.stopPropagation()); // si no, el botón recibiría dos pulsaciones
  l.append(s);b.append(l);
}
const mira=r=>{if(r.nodeType!==1)return;const b=r.closest('button');if(b)pon(b);r.querySelectorAll('button').forEach(pon)};
const mo=modo==='ios'&&new MutationObserver(ms=>{for(const m of ms){mira(m.target)}});
function capas(){
  if(!mo)return;
  document.documentElement.classList.toggle('vibios',on);
  if(on){mira(document.body);mo.observe(document.body,{childList:true,subtree:true})}
  else{mo.disconnect();document.querySelectorAll('.vibt').forEach(l=>l.remove())}
}
if(mo){
  const st=document.createElement('style');
  st.textContent=':where(.vibios button){position:relative}.vibt{all:unset;position:absolute!important;inset:0;z-index:1;touch-action:manipulation;-webkit-tap-highlight-color:transparent}.vibt>input{position:absolute;width:1px;height:1px;margin:0;visibility:hidden}';
  document.head.append(st);capas();
}

// Pulsaciones: en click y no al apoyar el dedo, para que no vibre al desplazar la pantalla.
const TIPO={spin:'firme',send:'firme',sorAbre:'firme',ok:'si',accOffer:'si',okYo:'si',no:'no',rejOffer:'no',mot:'no'};
if(modo&&modo!=='ios')document.addEventListener('click',e=>{const b=e.isTrusted&&e.target.closest&&e.target.closest('button');if(b)da(TIPO[b.dataset.a]||'toque')},true);

// Giro: un toque cada vez que una casilla pasa bajo la flecha, siguiendo la curva cubic-bezier(.17,.8,.2,1) de .wheel svg.
// Al principio las casillas pasan demasiado deprisa para distinguirlas: se deja un hueco mínimo entre toques.
const HUECO=45;
const eje=(a,b,s)=>3*(1-s)*(1-s)*s*a+3*(1-s)*s*s*b+s*s*s;
function avance(x){let a=0,b=1;for(let i=0;i<20;i++){const m=(a+b)/2;eje(.17,.2,m)<x?a=m:b=m}return eje(.8,1,(a+b)/2)}
function gira(de,a,seg,ms){
  if(!on||modo==='ios'||!modo)return;
  const t0=performance.now();let n=Math.floor(de/seg),u=-HUECO;
  (function f(){
    const t=performance.now()-t0;if(t>=ms){da('fin');return}
    const k=Math.floor((de+(a-de)*avance(t/ms))/seg);
    if(k>n&&t-u>=HUECO){n=k;u=t;da('paso')}
    requestAnimationFrame(f)})();
}
window.vib={modo,da,gira,get on(){return on},cambia(){on=!on;try{localStorage.setItem('vale.vib',on?'"si"':'"no"')}catch(e){}capas();da('toque')}};
})();
