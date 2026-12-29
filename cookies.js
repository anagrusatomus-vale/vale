// Aviso de cookies y Google Analytics de la página de presentación de Vale! (index.html, en/ y fr/; la app y la demo no lo llevan).
// Para ponerlo en marcha, escribir aquí el código de medición (G-XXXXXXXXXX). Vacío: ni aviso ni medición.
// Para ver el aviso sin código, sin guardar ni cargar nada: añadir ?cookies=ver a la dirección.
{
const ID='G-SWVVJQ3JET';
const CLAVE='conoce.cookies',RUTA='/',MESES=24;
const prueba=!ID&&new URLSearchParams(location.search).get('cookies')==='ver';
const T={
es:{t:'Usamos cookies',p:'Usamos cookies de análisis, propias y de terceros, para saber cómo se usa la web y mejorarla. Puedes aceptarlas o rechazarlas, y cambiar tu elección cuando quieras.',
 no:'Rechazar',si:'Aceptar',mas:'Más información',cerrar:'Cerrar',ya:{si:'Ahora mismo: aceptadas.',no:'Ahora mismo: rechazadas.'},
 d:['<b>Quién.</b> Yaeme Studio, con Google Ireland como proveedor. Contacto: <a href="mailto:hola@yaemestudio.com">hola@yaemestudio.com</a>.',
 '<b>Qué cookies.</b> _ga y _ga_ seguida de un código. Distinguen una visita de otra y duran 13 meses. Solo se crean si aceptas.',
 '<b>Qué se mide.</b> Las páginas que ves, desde dónde llegas, el tipo de dispositivo y la zona aproximada. Google usa la dirección IP para calcular la zona y no la guarda. Puede tratar los datos fuera de Europa. <a href="https://policies.google.com/privacy?hl=es">Privacidad de Google</a>.',
 '<b>Qué guarda tu navegador sin preguntar.</b> Si prefieres el modo claro u oscuro y tu respuesta a este aviso, durante 24 meses.',
 '<b>Tus derechos.</b> Puedes cambiar de opinión cuando quieras en «Cookies», al pie de la página. Para acceder a tus datos o borrarlos, escríbenos. También puedes reclamar ante la autoridad de protección de datos de tu país.',
 '<b>La app Vale! no usa Google Analytics.</b>']},
en:{t:'We use cookies',p:'We use our own and third-party analytics cookies to see how the site is used and improve it. You can accept or reject them, and change your choice at any time.',
 no:'Reject',si:'Accept',mas:'More information',cerrar:'Close',ya:{si:'Right now: accepted.',no:'Right now: rejected.'},
 d:['<b>Who.</b> Yaeme Studio, with Google Ireland as provider. Contact: <a href="mailto:hola@yaemestudio.com">hola@yaemestudio.com</a>.',
 '<b>Which cookies.</b> _ga, and _ga_ followed by a code. They tell one visit from another and last 13 months. They’re only created if you accept.',
 '<b>What is measured.</b> The pages you see, where you came from, your type of device and approximate area. Google uses the IP address to work out the area and doesn’t store it. It may process the data outside Europe. <a href="https://policies.google.com/privacy?hl=en">Google privacy policy</a>.',
 '<b>What your browser stores without asking.</b> Whether you prefer light or dark mode and your answer to this notice, for 24 months.',
 '<b>Your rights.</b> You can change your mind at any time under “Cookies”, at the bottom of the page. To access or delete your data, write to us. You can also complain to your country’s data protection authority.',
 '<b>The Vale! app does not use Google Analytics.</b>']},
fr:{t:'Nous utilisons des cookies',p:'Nous utilisons des cookies d’analyse, les nôtres et ceux de tiers, pour savoir comment le site est utilisé et l’améliorer. Vous pouvez les accepter ou les refuser, et changer d’avis à tout moment.',
 no:'Refuser',si:'Accepter',mas:'En savoir plus',cerrar:'Fermer',ya:{si:'En ce moment : acceptés.',no:'En ce moment : refusés.'},
 d:['<b>Qui.</b> Yaeme Studio, avec Google Ireland comme prestataire. Contact : <a href="mailto:hola@yaemestudio.com">hola@yaemestudio.com</a>.',
 '<b>Quels cookies.</b> _ga, et _ga_ suivi d’un code. Ils distinguent une visite d’une autre et durent 13 mois. Ils ne sont créés que si vous acceptez.',
 '<b>Ce qui est mesuré.</b> Les pages vues, votre provenance, le type d’appareil et la zone approximative. Google utilise l’adresse IP pour calculer la zone et ne la conserve pas. Il peut traiter les données hors d’Europe. <a href="https://policies.google.com/privacy?hl=fr">Confidentialité chez Google</a>.',
 '<b>Ce que votre navigateur garde sans demander.</b> Votre choix entre mode clair et mode sombre et votre réponse à cet avis, pendant 24 mois.',
 '<b>Vos droits.</b> Vous pouvez changer d’avis à tout moment dans « Cookies », en bas de page. Pour consulter ou supprimer vos données, écrivez-nous. Vous pouvez aussi saisir l’autorité de protection des données de votre pays.',
 '<b>L’application Vale! n’utilise pas Google Analytics.</b>']}};
Object.values(T.fr).forEach((v,i)=>{const k=Object.keys(T.fr)[i],n=s=>s.replace(/ ([!?:»])/g,'\u00a0$1').replace(/« /g,'«\u00a0');T.fr[k]=typeof v==='string'?n(v):Array.isArray(v)?v.map(n):{si:n(v.si),no:n(v.no)}});

let memo=null;
const lee=()=>{if(prueba)return memo;try{const e=JSON.parse(localStorage.getItem(CLAVE)),f=new Date();f.setMonth(f.getMonth()-MESES);return e&&e.t>+f?(e.si?'si':'no'):null}catch(e){return memo}};
const guarda=v=>{memo=v;if(!prueba)try{localStorage.setItem(CLAVE,JSON.stringify({si:v==='si',t:Date.now()}))}catch(e){}};

// Analytics se descarga solo después de aceptar. Sin señales de publicidad.
// cookie_domain 'none': las cookies se quedan en esta dirección. Con el valor normal irían a .yaemestudio.com. La landing está en la raíz, así que el navegador también las envía al pedir /app/, pero la app ni carga Analytics ni las lee
let puesto=false;
const mide=()=>{if(!ID||puesto)return;puesto=true;
 window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
 gtag('consent','default',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
 // Con 'set' y antes de 'js': el programa de Google no hace caso de estos ajustes si van en 'config' (comprobado el 29-dic-2026)
 gtag('set',{cookie_domain:'none',cookie_path:RUTA,cookie_expires:395*86400,cookie_update:false,allow_google_signals:false,allow_ad_personalization_signals:false});
 gtag('js',new Date());
 gtag('config',ID);
 const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.append(s)};
const borra=()=>document.cookie.split('; ').map(c=>c.split('=')[0]).filter(n=>/^_ga(_|$)/.test(n)).forEach(n=>{
 const h=location.hostname;for(const d of['','; domain='+h,'; domain=.yaemestudio.com'])document.cookie=n+'=; max-age=0; path='+RUTA+d});
const borraAntiguas=()=>document.cookie.split('; ').map(c=>c.split('=')[0]).filter(n=>/^_ga(_|$)/.test(n)).forEach(n=>{document.cookie=n+'=; max-age=0; path=/; domain=.yaemestudio.com'});

if(ID||prueba){
const css=document.createElement('style');css.textContent=`
#galletas{position:fixed;z-index:20;left:max(16px,env(safe-area-inset-left));bottom:calc(16px + env(safe-area-inset-bottom));width:min(440px,100vw - 32px);max-height:calc(100dvh - 32px);overflow:auto;overscroll-behavior:contain;padding:22px;font-size:16px;line-height:1.45;color:var(--ink);background:var(--fondo);border-radius:28px;box-shadow:var(--luz),0 18px 50px rgb(4 10 34 / .4)}
@media(min-width:761px){#galletas{left:auto;right:16px}}
#galletas h2{font-size:21px;line-height:1.2;margin:0 0 8px;letter-spacing:-.015em}#galletas p{margin:0;font-size:16px;max-width:none;color:inherit}
#galletas .dos-botones{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}
#galletas .dos-botones button{min-height:48px;padding:6px 12px;border:0;font:inherit;font-weight:700;text-align:center;cursor:pointer;border-radius:99px;color:#0B1533;background:#6FE0A6}
#galletas .dos-botones button:hover{background:#8BEBB9}
#galletas .enlace,[data-cookies]:not([hidden]){font:inherit;color:inherit;background:none;border:0;padding:0;min-height:44px;text-decoration:underline;text-underline-offset:.2em;cursor:pointer}
#galletas .pie{display:flex;justify-content:space-between;gap:16px;margin:8px 0 -10px}
#galletas ul{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:10px;font-size:15px}#galletas ul[hidden]{display:none}#galletas a{color:inherit}
#galletas .estado{font-weight:700;margin-top:10px}`;document.head.append(css);
let caja=null,abierta=false,desde=null;
const idioma=()=>T[document.documentElement.lang]?document.documentElement.lang:'es';
const quita=()=>{caja?.remove();caja=null;abierta=false;if(desde){desde.focus({preventScroll:true});desde=null}};
const elige=v=>{const antes=lee();guarda(v);quita();if(v==='si')mide();else{borra();if(antes==='si'&&ID){window['ga-disable-'+ID]=true;location.reload()}}};
const pinta=()=>{const t=T[idioma()],v=lee();caja?.remove();
 caja=document.createElement('section');caja.id='galletas';caja.tabIndex=-1;caja.setAttribute('aria-labelledby','galletas-t');
 caja.innerHTML=`<h2 id="galletas-t">${t.t}</h2><p>${t.p}</p>${v?`<p class="estado">${t.ya[v]}</p>`:''}<ul id="galletas-d"${abierta?'':' hidden'}>${t.d.map(x=>`<li>${x}</li>`).join('')}</ul>
<div class="dos-botones"><button type="button" data-v="no">${t.no}</button><button type="button" data-v="si">${t.si}</button></div>
<div class="pie"><button type="button" class="enlace" aria-expanded="${abierta}" aria-controls="galletas-d">${t.mas}</button>${v?`<button type="button" class="enlace" data-cierra>${t.cerrar}</button>`:''}</div>`;
 caja.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>elige(b.dataset.v));
 const m=caja.querySelector('[aria-expanded]');m.onclick=()=>{abierta=!abierta;caja.querySelector('ul').hidden=!abierta;m.setAttribute('aria-expanded',abierta)};
 const c=caja.querySelector('[data-cierra]');if(c)c.onclick=quita;
 caja.onkeydown=e=>{if(e.key==='Escape'&&lee())quita()};
 document.body.prepend(caja)};
document.querySelectorAll('[data-cookies]').forEach(b=>{b.hidden=false;b.onclick=()=>{desde=b;pinta();caja.focus({preventScroll:true})}});
document.querySelectorAll('[data-con-medida]').forEach(e=>e.hidden=false);
document.querySelectorAll('[data-sin-medida]').forEach(e=>e.hidden=true);
new MutationObserver(()=>{if(caja)pinta()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
const v=lee();
// Quita las cookies que el primer rato del 29-dic-2026 quedaron en .yaemestudio.com
if(ID)borraAntiguas();
if(v==='si')mide();else if(!v)pinta();
}
}
