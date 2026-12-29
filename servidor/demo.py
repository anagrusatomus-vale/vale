"""Genera la versión de prueba (/demo/) a partir de index.html.
Uso: python3 servidor/demo.py CARPETA_DESTINO
Comparte dominio con la app publicada, así que separa todo lo que se guarda en el móvil,
no registra service worker ni avisos y solo entra en salas creadas en la prueba (código «demo…»)."""
import pathlib, shutil, sys
R = pathlib.Path(__file__).resolve().parent.parent
D = pathlib.Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True)

def cambia(t, a, b, n=1):
    assert t.count(a) == n, (t.count(a), a)
    return t.replace(a, b)

s = (R / 'app/index.html').read_text()
s = cambia(s, "localStorage.getItem('vale.'+k)", "localStorage.getItem('valedemo.'+k)")
s = cambia(s, "localStorage.setItem('vale.'+k", "localStorage.setItem('valedemo.'+k")
s = cambia(s, "<title>Vale!</title>", '<title>Vale! Prueba</title>\n<meta name="robots" content="noindex">')
s = cambia(s, 'apple-mobile-web-app-title" content="Vale!"', 'apple-mobile-web-app-title" content="Vale! Prueba"')
s = cambia(s, "if(!APP&&'serviceWorker' in navigator)", "if(false)")
s = cambia(s, "const pushOK='serviceWorker' in navigator&&'PushManager' in window&&'Notification' in window;", "const pushOK=false;")
s = cambia(s, "function pushState(){", "function pushState(){return 'no';")
s = cambia(s, "Este navegador no admite avisos.", "La versión de prueba no envía avisos.", 2)
s = cambia(s, "function roomCode(){const a='abcdefghjkmnpqrstuvwxyz23456789';let s='';", "const ESDEMO=c=>/^demo[a-z0-9]{10}$/.test(c),NODEMO='Ese código no es de la versión de prueba. Crea aquí una sala nueva.';\nfunction roomCode(){const a='abcdefghjkmnpqrstuvwxyz23456789';let s='demo';")
s = cambia(s, "const qs=(q.get('sala')||'').trim();if(qs){", "const qs=(q.get('sala')||'').trim();if(ESDEMO(qs)){")
s = cambia(s, "const code=$('#salaIn').value.trim().toLowerCase();if(!code)return;", "const code=$('#salaIn').value.trim().toLowerCase();if(!code)return;if(!ESDEMO(code)){renderGate(NODEMO);return}")
s = cambia(s, "  sala=ls.get('sala',null);\n", "  sala=ls.get('sala',null);if(sala&&!ESDEMO(sala)){ls.set('sala',null);sala=null}\n")
s = cambia(s, '<h1><span class="logo">Vale!</span></h1>', '<h1><span class="logo">Vale!</span></h1><span style="flex:none;padding:6px 12px;border-radius:999px;background:var(--pop);color:#1a1a1a;font-size:13px;font-weight:700">Prueba</span>')
(D / 'index.html').write_text(s)

t = (R / 'app/i18n.js').read_text()
t = cambia(t, "'vale.lang'", "'valedemo.lang'", 2)
t = cambia(t, 'const DICT={', 'const DICT={"Prueba": ["Test", "Test"], "La versión de prueba no envía avisos.": ["The test version doesn\'t send notifications.", "La version de test n’envoie pas de notifications."], "Ese código no es de la versión de prueba. Crea aquí una sala nueva.": ["That code isn\'t from the test version. Create a new room here.", "Ce code ne vient pas de la version de test. Crée une nouvelle salle ici."], ')
(D / 'i18n.js').write_text(t)

m = (R / 'app/manifest.json').read_text()
(D / 'manifest.json').write_text(m.replace('"Vale!"', '"Vale! Prueba"'))
shutil.copy(R / 'app/fig.svg', D / 'fig.svg')
shutil.copy(R / 'privacidad.html', D / 'privacidad.html')
for d in ('fonts', 'lib'):
    shutil.copytree(R / 'app' / d, D / d, dirs_exist_ok=True)
