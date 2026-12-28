# Genera en/index.html y fr/index.html a partir de index.html (español).
# Al cambiar un texto en index.html, cambiarlo también aquí y ejecutar: python3 conoce/idiomas.py
# Si un texto ya no aparece en index.html, el programa avisa y no escribe nada.
import pathlib,sys
D=pathlib.Path(__file__).parent
N='\u00a0'
T=[
('<html lang="es">','<html lang="en">','<html lang="fr">'),
('<title>Vale! Tiempo libre para los dos</title>', '<title>Vale! Free time for both of you</title>', '<title>Vale! Du temps libre pour chacun</title>'),
('Cuando una persona se toma un rato, la otra gana los puntos para el suyo. Gratis y sin registro. También para familias y pisos compartidos.', 'When one of you takes some time off, the other earns the points for theirs. Free, no sign-up. Also for families and shared flats.', 'Quand l’un prend du temps pour soi, l’autre gagne les points pour en prendre à son tour. Gratuit et sans inscription. Aussi pour les familles et les colocs.'),
('content="Vale! Tiempo libre para los dos"', 'content="Vale! Free time for both of you"', 'content="Vale! Du temps libre pour chacun"'),
('content="Gratis y sin registro. Para parejas, familias y pisos compartidos."', 'content="Free, no sign-up. For couples, families and shared flats."', 'content="Gratuit et sans inscription. Pour les couples, les familles et les colocs."'),
('vale/conoce/img/compartir.jpg','vale/conoce/en/img/compartir.jpg','vale/conoce/fr/img/compartir.jpg'),
('href="../fonts/','href="../../fonts/','href="../../fonts/'),
('src="cookies.js"','src="../cookies.js"','src="../cookies.js"'),
('href="../privacidad.html">Privacidad<','href="../../privacidad.html#en">Privacy<','href="../../privacidad.html#fr">Confidentialité<'),
('aria-label="Vale!, inicio"','aria-label="Vale!, home"','aria-label="Vale!, accueil"'),
('aria-label="Perfiles"','aria-label="Profiles"','aria-label="Profils"'),
('<a href="#familia">Familia<','<a href="#familia">Family<','<a href="#familia">Famille<'),
('<a href="#pareja">Pareja<','<a href="#pareja">Couple<','<a href="#pareja">Couple<'),
('<a href="#piso">Piso<','<a href="#piso">Flat<','<a href="#piso">Coloc<'),
('suave" href="#familia">Familia<','suave" href="#familia">Family<','suave" href="#familia">Famille<'),
('suave" href="#pareja">Pareja<','suave" href="#pareja">Couple<','suave" href="#pareja">Couple<'),
('suave" href="#piso">Piso<','suave" href="#piso">Flat<','suave" href="#piso">Coloc<'),
('aria-label="Modo claro"','aria-label="Light mode"','aria-label="Mode clair"'),
('aria-label="Idioma"','aria-label="Language"','aria-label="Langue"'),
('<option value="./" selected>ES</option><option value="en/">EN</option><option value="fr/">FR</option>','<option value="../">ES</option><option value="./" selected>EN</option><option value="../fr/">FR</option>','<option value="../">ES</option><option value="../en/">EN</option><option value="./" selected>FR</option>'),
('<span>Español</span><a href="en/" hreflang="en" lang="en">English</a><a href="fr/" hreflang="fr" lang="fr">Français</a>','<a href="../" hreflang="es" lang="es">Español</a><span>English</span><a href="../fr/" hreflang="fr" lang="fr">Français</a>','<a href="../" hreflang="es" lang="es">Español</a><a href="../en/" hreflang="en" lang="en">English</a><span>Français</span>'),
# Portada
('<h1>Tu rato libre cuenta. Y el suyo también.</h1>', '<h1>Your free time counts. So does theirs.</h1>', '<h1>Votre temps libre compte. Le sien aussi.</h1>'),
('Tú te vas al gimnasio y tu pareja gana los puntos para su próximo plan. Así los dos tenéis vuestro rato.', 'You go to the gym and your partner earns the points for their next plan. That way you both get your time.', 'Vous allez à la salle de sport, votre moitié gagne les points pour sa prochaine sortie. Ainsi, chacun a son moment.'),
('</svg>Gratis, sin registro y muy sencilla<', '</svg>Free, simple and no sign-up<', '</svg>Gratuit, simple et sans inscription<'),
('>Ver cómo funciona<','>See how it works<','>Voir comment ça marche<'),
('Tres móviles con Vale!: el medidor de una pareja, el ranking de una familia y el de un piso compartido', 'Three phones running Vale!: a couple’s balance gauge, a family ranking and a shared flat’s ranking', 'Trois téléphones avec Vale! : la jauge d’un couple, le classement d’une famille et celui d’une colocation'),
('</svg>Ana, al gimnasio <b', '</svg>Ana, at the gym <b', '</svg>Ana, au sport <b'),
('</svg>Puntos para Daniel <b', '</svg>Points for Daniel <b', '</svg>Points pour Daniel <b'),
('translate(-50%,-50%)">¡Vale!</div>','translate(-50%,-50%)">OK!</div>','translate(-50%,-50%)">OK !</div>'),
# Familia
('</svg>También para familias<', '</svg>Also for families<', '</svg>Aussi pour les familles<'),
('Que poner la mesa también tenga premio','Make setting the table worth it','Mettre la table, ça se récompense'),
('Los hijos ganan puntos ayudando en casa y los gastan en lo que más les apetece. Los adultos validáis y decidís cuántos puntos vale cada cosa.', 'Children earn points by helping at home and spend them on what they enjoy most. The adults approve and decide how many points each thing is worth.', 'Les enfants gagnent des points en aidant à la maison et les dépensent comme ils veulent. Les adultes valident et décident combien de points vaut chaque chose.'),
('<b>Mia pide su vale</b><span>Ha hecho los deberes. Son 3 puntos.</span>','<b>Mia requests her voucher</b><span>She’s done her homework. That’s 3 points.</span>','<b>Mia demande son bon</b><span>Elle a fait ses devoirs. Cela fait 3 points.</span>'),
('<b>Un adulto responde «¡Vale!»</b><span>O le dice qué falta, y lo termina.</span>','<b>An adult says “OK!”</b><span>Or tells her what’s missing, so she can finish.</span>','<b>Un adulte répond « OK ! »</b><span>Ou lui dit ce qu’il manque, et elle termine.</span>'),
('<b>Los puntos se gastan</b><span>En elegir la cena o en una tarde con amigos.</span>','<b>Time to spend the points</b><span>On choosing dinner or an afternoon with friends.</span>','<b>Les points se dépensent</b><span>Pour choisir le dîner ou passer un après-midi entre amis.</span>'),
('Pantalla para ganar puntos: lista de tareas de casa con «Hacer los deberes» elegida','Screen for earning points: a list of household tasks with “Do homework” selected','Écran pour gagner des points : une liste de tâches avec « Faire les devoirs » sélectionné'),
('Bolsa de vales: un adulto puede responder «¡Vale!» o «Falta algo»','Voucher bag: an adult can answer “OK!” or “Something’s missing”','Sac de bons : un adulte peut répondre « OK ! » ou « Il manque quelque chose »'),
('Pantalla para gastar puntos con «Elegir la cena» seleccionada','Screen for spending points with “Choose dinner” selected','Écran pour dépenser des points avec « Choisir le dîner » sélectionné'),
('Cada día, un reto sorpresa','A surprise challenge every day','Chaque jour, un défi surprise'),
('Una tarea al azar que ese día vale el doble. Tocad el regalo para ver uno.','A random task that’s worth double that day. Tap the gift to see one.','Une tâche au hasard qui compte double ce jour-là. Touchez le cadeau pour en voir un.'),
('Ranking semanal y rachas entre hermanos','Weekly ranking and streaks for siblings','Classement de la semaine et séries entre frères et sœurs'),
('Modo para menores, con PIN de adulto','Children’s mode, with an adult PIN','Mode pour les mineurs, avec PIN adulte'),
('Toca para destaparlo','Tap to reveal it','Touchez pour découvrir'),
("[['Sacar al perro','perro',2],['Hacer los deberes','libro',3],['Ordenar el cuarto','limpiar',2],['Ayudar en la cocina','cocina',3]]","[['Walk the dog','perro',2],['Do homework','libro',3],['Tidy the bedroom','limpiar',2],['Help in the kitchen','cocina',3]]","[['Sortir le chien','perro',2],['Faire les devoirs','libro',3],['Ranger la chambre','limpiar',2],['Aider en cuisine','cocina',3]]"),
('Hoy vale ${p*2} puntos en vez de ${p}','Worth ${p*2} points today instead of ${p}','Aujourd’hui, ${p*2} points au lieu de ${p}'),
# Pareja
('</svg>Para parejas<','</svg>For couples<','</svg>Pour les couples<'),
('Vale! no reparte tareas, reparte tiempo libre', 'Vale! doesn’t share out chores, it shares free time', 'Vale! ne partage pas les tâches, mais le temps libre'),
('Así de sencillo: tres toques y listo', 'It’s this simple: three taps and done', 'Aussi simple que ça : trois touches et voilà'),
('Vale! cuida que los dos tengáis un rato para vosotros, sobre todo si hay niños en casa.', 'Vale! makes sure you both get time for yourselves, especially with children at home.', 'Vale! veille à ce que chacun ait du temps pour soi, surtout avec des enfants à la maison.'),
('Una ruleta al día que suma o resta puntos', 'A daily wheel that adds or takes away points', 'Une roue par jour qui ajoute ou retire des points'),
('Más rato, más puntos', 'More time, more points', 'Plus de temps, plus de points'),
('Puntuación personalizable', 'Customisable points', 'Points personnalisables'),
('aria-label="Medidor de equilibrio"','aria-label="Balance gauge"','aria-label="Jauge d’équilibre"'),
("'Estáis en equilibrio'","'You’re in balance'","'Vous êtes à l’équilibre'"),
("'A Daniel le toca un rato'", "'It’s Daniel’s turn for some time off'", "'Au tour de Daniel de souffler'"),
('<b>Pides tu rato</b><span>Eliges el plan y pides el vale. Nada más.</span>','<b>You ask for time off</b><span>Pick a plan and request the voucher. That’s all.</span>','<b>Vous demandez votre moment</b><span>Vous choisissez l’activité et demandez le bon. C’est tout.</span>'),
('<b>Tu pareja responde con un toque</b><span>«¡Vale!», «¡Vale! Y luego yo» o «Mejor otro día».</span>','<b>Your partner answers with one tap</b><span>“OK!”, “OK! Then my turn” or “Better another day”.</span>','<b>Votre moitié répond d’un geste</b><span>« OK ! », « OK ! Et après, moi » ou « Plutôt un autre jour ».</span>'),
('<b>Usas el vale y cambia el turno</b><span>Los puntos que gastas son para tu pareja, y el medidor dice a quién le toca.</span>','<b>You use the voucher and the turn passes</b><span>The points you spend go to your partner, and the gauge shows whose turn it is.</span>','<b>Vous utilisez le bon et le tour passe</b><span>Les points dépensés vont à votre moitié, et la jauge dit à qui c’est le tour.</span>'),
("'Falta el «¡Vale!» de Daniel'","'Waiting for Daniel’s “OK!”'","'En attente du « OK ! » de Daniel'"),
("'Falta el «¡Vale!» de Ana'","'Waiting for Ana’s “OK!”'","'En attente du « OK ! » d’Ana'"),
("'Móvil de Ana'","'Ana’s phone'","'Téléphone d’Ana'"),
("'Móvil de Daniel'","'Daniel’s phone'","'Téléphone de Daniel'"),
("'Gimnasio'","'Gym'","'Salle de sport'"),
("'Correr'","'Running'","'Course à pied'"),
("'5 puntos para Daniel'","'5 points for Daniel'","'5 points pour Daniel'"),
("'5 puntos para Ana'","'5 points for Ana'","'5 points pour Ana'"),
("'Tu rato: ¿qué te apetece?'","'Your time off: what do you fancy?'","'Ton moment : de quoi as-tu envie ?'"),
("'Te toca un rato: ¿qué te apetece?'","'It’s your turn: what do you fancy?'","'C’est ton tour : de quoi as-tu envie ?'"),
("'Ana quiere ir al gimnasio. Esos puntos serán para ti.'","'Ana wants to go to the gym. Those points will be yours.'","'Ana veut aller à la salle. Ces points seront pour toi.'"),
("'Daniel quiere salir a correr. Esos puntos serán para ti.'","'Daniel wants to go running. Those points will be yours.'","'Daniel veut aller courir. Ces points seront pour toi.'"),
("'Daniel ha dicho «¡Vale!». Ya puedes usarlo.'","'Daniel said “OK!”. You can use it now.'","'Daniel a dit « OK ! ». Tu peux l’utiliser.'"),
("'Ana ha dicho «¡Vale!». Ya puedes usarlo.'","'Ana said “OK!”. You can use it now.'","'Ana a dit « OK ! ». Tu peux l’utiliser.'"),
("'¡Vale canjeado! A disfrutarlo.'","'Voucher redeemed! Enjoy it.'","'Bon utilisé ! Profites-en bien.'"),
("'¡Vale canjeado! Ya habéis salido los dos.'","'Voucher redeemed! You’ve both been out.'","'Bon utilisé ! Vous êtes sortis tous les deux.'"),
("'Ahora le toca a Daniel'","'Now it’s Daniel’s turn'","'Au tour de Daniel'"),
("'Empezar otra vez'","'Start again'","'Recommencer'"),
("'Pedir el vale','¡Vale!','Usar'","'Request voucher','OK!','Use'","'Demander le bon','OK !','Utiliser'"),
# Piso
('</svg>También para pisos compartidos<', '</svg>Also for shared flats<', '</svg>Aussi pour les colocs<'),
('Que se note quién limpia el baño','Credit for whoever cleans the bathroom','Que l’on sache qui nettoie la salle de bain'),
('Cada persona apunta lo que hace y las demás lo validan. Las cuentas quedan claras, sin notas en la nevera.','Everyone logs what they do and the others approve it. It’s all clear, with no notes on the fridge.','Chacun note ce qu’il fait et les autres valident. Tout est clair, sans mots sur le frigo.'),
('<b>Nora apunta lo que ha hecho</b><span>Limpiar el baño, 4 puntos.</span>','<b>Nora logs what she’s done</b><span>Clean the bathroom, 4 points.</span>','<b>Nora note ce qu’elle a fait</b><span>Nettoyer la salle de bain, 4 points.</span>'),
('<b>El resto del piso lo valida</b><span>Si alguien no contesta en 48 horas, cuenta como un sí.</span>','<b>Her flatmates approve it</b><span>If someone doesn’t answer within 48 hours, it counts as a yes.</span>','<b>Les autres colocs valident</b><span>Sans réponse sous 48 heures, cela compte comme un oui.</span>'),
('<b>Y se ve a quién le toca</b><span>La portada enseña qué ha hecho cada persona y quién tiene que ponerse al día.</span>','<b>And you see whose turn it is</b><span>The home screen shows what each person has done and who needs to catch up.</span>','<b>Et on voit à qui le tour</b><span>L’accueil montre ce que chacun a fait et qui doit se rattraper.</span>'),
('Tareas del piso con «Limpiar el baño» elegida','Flat tasks with “Clean the bathroom” selected','Tâches de la coloc avec « Nettoyer la salle de bain » sélectionné'),
('Sam pide 3 puntos por limpiar la cocina. Si no se contesta, se valida solo','Sam asks for 3 points for cleaning the kitchen. With no answer, it’s approved automatically','Sam demande 3 points pour avoir nettoyé la cuisine. Sans réponse, la validation est automatique'),
('Portada del piso: Nora va primera con 9 puntos y a Sam le toca ponerse al día','The flat’s home screen: Nora leads with 9 points and Sam needs to catch up','Accueil de la coloc : Nora mène avec 9 points et Sam doit se rattraper'),
('Aquí nadie manda, validáis todos','Nobody’s the boss, everyone approves','Pas de chef, tout le monde valide'),
('Nora ha limpiado el baño. Dadle el visto bueno por Hugo y por Sam.','Nora has cleaned the bathroom. Approve it for Hugo and for Sam.','Nora a nettoyé la salle de bain. Validez pour Hugo et pour Sam.'),
('Ranking semanal para ver quién va primero','Weekly ranking to see who’s in the lead','Classement de la semaine pour voir qui mène'),
('El lunes se empieza de cero','Everyone starts from zero on Monday','Le lundi, on repart de zéro'),
('Hugo<em>¡Vale!</em>','Hugo<em>OK!</em>','Hugo<em>OK !</em>'),('Sam<em>¡Vale!</em>','Sam<em>OK!</em>','Sam<em>OK !</em>'),
('margin:0">Faltan dos síes</p>','margin:0">Two approvals to go</p>','margin:0">Encore deux validations</p>'),
("['Faltan dos síes','Falta un sí','¡Vale! Nora suma 4 puntos']","['Two approvals to go','One approval to go','OK! Nora gets 4 points']","['Encore deux validations','Encore une validation','OK ! Nora gagne 4 points']"),
# Empezar y descargar
('Lo tienes listo en un momento', 'Up and running in no time', 'Prêt en un instant'),
('<h3>Elige perfil</h3><p>Una persona adulta crea la sala: pareja, familia o piso.</p>', '<h3>Choose a profile</h3><p>An adult creates the room: couple, family or shared flat.</p>', '<h3>Choisissez un profil</h3><p>Un adulte crée la salle : couple, famille ou coloc.</p>'),
('<h3>Comparte el enlace</h3><p>Quien lo abre elige su nombre y ya está dentro.</p>', '<h3>Share the link</h3><p>Whoever opens it picks their name and they’re in.</p>', '<h3>Partagez le lien</h3><p>On l’ouvre, on choisit son nom et c’est parti.</p>'),
('<h3>Pide el primer vale</h3><p>Las tareas y los planes ya vienen puestos. Cámbialos a tu gusto.</p>', '<h3>Request your first voucher</h3><p>Tasks and plans are already set up. Change them to suit you.</p>', '<h3>Demandez le premier bon</h3><p>Les tâches et les activités sont déjà là. Adaptez-les à vos envies.</p>'),
('>Gratis<','>Free<','>Gratuit<'),('>Sin registro<','>No sign-up<','>Sans inscription<'),('>Sin anuncios<','>No ads<','>Sans publicité<'),
('>En español, inglés y francés<','>In English, Spanish and French<','>En français, espagnol et anglais<'),
('¿A quién le toca hoy un rato libre?', 'Whose turn is it for some time off?', 'À qui le tour de souffler aujourd’hui ?'),
('Una app sencilla, gratis y sin registro. Muy pronto en tu móvil.', 'A simple app, free and with no sign-up. Coming soon to your phone.', 'Une app simple, gratuite et sans inscription. Bientôt sur votre téléphone.'),
('<small>Próximamente</small>Google Play','<small>Coming soon</small>Google Play','<small>Bientôt disponible</small>Google Play'),
('<small>Próximamente</small>App Store','<small>Coming soon</small>App Store','<small>Bientôt disponible</small>App Store'),
('aria-label="Vale!, volver arriba"','aria-label="Vale!, back to top"','aria-label="Vale!, retour en haut"'),
('Los puntos solo sirven dentro de la app y no tienen valor económico.','Points only work inside the app and have no monetary value.','Les points ne servent que dans l’application et n’ont aucune valeur monétaire.'),
]
es=(D/'index.html').read_text()
mal=[t[0] for t in T if es.count(t[0])!=1]
if mal:sys.exit('No aparecen una sola vez en index.html:\n'+'\n'.join(mal))
for k,l in((1,'en'),(2,'fr')):
    p=es
    for t in T:
        x=t[k]
        if l=='fr' and t[0][0]!='<' or l=='fr' and 'hreflang' not in x and '<html' not in x:
            for a,b in((' !',N+'!'),(' ?',N+'?'),(' :',N+':'),('« ','«'+N),(' »',N+'»')):x=x.replace(a,b)
        p=p.replace(t[0],x)
    p=p.replace('<!DOCTYPE html>','<!DOCTYPE html>\n<!-- Generado por ../idiomas.py: no editar a mano -->',1)
    (D/l).mkdir(exist_ok=True);(D/l/'index.html').write_text(p)
print('en y fr generados')
