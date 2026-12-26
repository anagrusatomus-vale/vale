# Genera en/index.html y fr/index.html a partir de index.html (español).
# Al cambiar un texto en index.html, cambiarlo también aquí y ejecutar: python3 conoce/idiomas.py
# Si un texto ya no aparece en index.html, el programa avisa y no escribe nada.
import pathlib,sys
D=pathlib.Path(__file__).parent
N='\u00a0'
T=[
('<html lang="es">','<html lang="en">','<html lang="fr">'),
('<title>Vale! Puntos en familia, en pareja o en el piso</title>','<title>Vale! Points for families, couples and flatmates</title>','<title>Vale! Des points en famille, en couple ou en coloc</title>'),
('Ganad puntos echando una mano y gastadlos en lo que os gusta. Una app para familias, parejas y pisos compartidos.','Earn points for lending a hand and spend them on things you enjoy. An app for families, couples and shared flats.','Gagnez des points en donnant un coup de main et dépensez-les pour vous faire plaisir. Une app pour les familles, les couples et les colocs.'),
('content="Vale! Ganad puntos echando una mano"','content="Vale! Lend a hand, earn points"','content="Vale! Un coup de main, des points gagnés"'),
('content="Una app para familias, parejas y pisos compartidos."','content="An app for families, couples and shared flats."','content="Une app pour les familles, les couples et les colocs."'),
('vale/conoce/img/compartir.jpg','vale/conoce/en/img/compartir.jpg','vale/conoce/fr/img/compartir.jpg'),
('href="../fonts/','href="../../fonts/','href="../../fonts/'),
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
('href="#descargar">Descargar<','href="#descargar">Download<','href="#descargar">Télécharger<'),
('aria-label="Idioma"','aria-label="Language"','aria-label="Langue"'),
('<option value="./" selected>ES</option><option value="en/">EN</option><option value="fr/">FR</option>','<option value="../">ES</option><option value="./" selected>EN</option><option value="../fr/">FR</option>','<option value="../">ES</option><option value="../en/">EN</option><option value="./" selected>FR</option>'),
('<span>Español</span><a href="en/" hreflang="en" lang="en">English</a><a href="fr/" hreflang="fr" lang="fr">Français</a>','<a href="../" hreflang="es" lang="es">Español</a><span>English</span><a href="../fr/" hreflang="fr" lang="fr">Français</a>','<a href="../" hreflang="es" lang="es">Español</a><a href="../en/" hreflang="en" lang="en">English</a><span>Français</span>'),
# Portada
('<h1>Ganad puntos echando una mano</h1>','<h1>Lend a hand, earn points</h1>','<h1>Un coup de main, des points gagnés</h1>'),
('Vale! convierte el día a día de casa en un juego: sumáis puntos y los gastáis en lo que os gusta. En familia, en pareja o en el piso.','Vale! turns everyday life at home into a game: you collect points and spend them on things you enjoy. With your family, your partner or your flatmates.','Vale! transforme le quotidien à la maison en jeu : vous cumulez des points et vous les dépensez pour vous faire plaisir. En famille, en couple ou en coloc.'),
('>Descargar la app<','>Download the app<','>Télécharger l’app<'),
('>Ver cómo funciona<','>See how it works<','>Voir comment ça marche<'),
('Tres móviles con Vale!: el ranking de una familia, el medidor de una pareja y el ranking de un piso compartido','Three phones running Vale!: a family ranking, a couple’s balance gauge and a shared flat’s ranking','Trois téléphones avec Vale! : le classement d’une famille, la jauge d’un couple et le classement d’une colocation'),
('</svg>Hacer la cena <b','</svg>Cook dinner <b','</svg>Préparer le dîner <b'),
('</svg>Noche de cine <b','</svg>Movie night <b','</svg>Soirée ciné <b'),
('translate(-50%,-50%)">¡Vale!</div>','translate(-50%,-50%)">OK!</div>','translate(-50%,-50%)">OK !</div>'),
# Familia
('</svg>Para familias<','</svg>For families<','</svg>Pour les familles<'),
('Que poner la mesa también tenga premio','Make setting the table worth it','Mettre la table, ça se récompense'),
('Los hijos ganan puntos ayudando en casa y los gastan en lo que más les apetece. Los adultos validáis y ponéis los precios.','Children earn points by helping at home and spend them on what they enjoy most. The adults approve and set the prices.','Les enfants gagnent des points en aidant à la maison et les dépensent comme ils veulent. Les adultes valident et fixent les prix.'),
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
("[['Sacar la basura','basura',2],['Sacar al perro','perro',2],['Hacer los deberes','libro',3],['Ordenar el cuarto','limpiar',2],['Ayudar en la cocina','cocina',3]]","[['Take out the trash','basura',2],['Walk the dog','perro',2],['Do homework','libro',3],['Tidy the bedroom','limpiar',2],['Help in the kitchen','cocina',3]]","[['Sortir les poubelles','basura',2],['Sortir le chien','perro',2],['Faire les devoirs','libro',3],['Ranger la chambre','limpiar',2],['Aider en cuisine','cocina',3]]"),
('Hoy vale ${p*2} puntos en vez de ${p}','Worth ${p*2} points today instead of ${p}','Aujourd’hui, ${p*2} points au lieu de ${p}'),
# Pareja
('</svg>Para parejas<','</svg>For couples<','</svg>Pour les couples<'),
('Tú al gimnasio, los puntos para Luis','You hit the gym, Luis gets the points','Vous au sport, les points pour Luis'),
('Sin ranking y sin lista de tareas. Cuando una persona se toma un rato para sí, la otra gana esos puntos. Así el tiempo libre se reparte. ¿Hoy no te apetece sacar la basura? 2 puntos para Luis.','No ranking and no chore list. When one of you takes time for yourself, the other gets those points. That way, free time is shared. Don’t feel like taking out the trash today? 2 points for Luis.','Ni classement ni liste de tâches. Quand l’un prend du temps pour soi, l’autre gagne ces points. Le temps libre se partage. Pas envie de sortir les poubelles ce soir ? 2 points pour Luis.'),
('<b>Ana elige su plan</b><span>Gimnasio, 5 puntos.</span>','<b>Ana picks her plan</b><span>Gym, 5 points.</span>','<b>Ana choisit son activité</b><span>Salle de sport, 5 points.</span>'),
('<b>Luis dice «¡Vale!» o negocia</b><span>Si acepta, los 5 puntos pasan a ser suyos.</span>','<b>Luis says “OK!” or negotiates</b><span>If he agrees, the 5 points are his.</span>','<b>Luis dit « OK ! » ou négocie</b><span>S’il accepte, les 5 points sont à lui.</span>'),
('<b>El medidor os dice cómo vais</b><span>Cerca del cero, estáis en equilibrio.</span>','<b>The gauge shows where you stand</b><span>Close to zero, you’re in balance.</span>','<b>La jauge fait le point</b><span>Près de zéro, vous êtes à l’équilibre.</span>'),
('Pantalla con planes y su coste: gimnasio, 5 puntos, está elegido','Screen with plans and their cost: gym, 5 points, is selected','Écran avec des activités et leur coût : salle de sport, 5 points, est sélectionnée'),
('Bolsa de vales de Luis: Ana quiere gastar 5 puntos en gimnasio, y esos puntos son para él','Luis’s voucher bag: Ana wants to spend 5 points on the gym, and those points go to him','Sac de bons de Luis : Ana veut dépenser 5 points pour la salle de sport, et ces points sont pour lui'),
('Medidor de equilibrio: Ana tiene 2 puntos a favor','Balance gauge: Ana is 2 points up','Jauge d’équilibre : Ana a 2 points d’avance'),
('Probad el medidor','Try the gauge','Essayez la jauge'),
('Es la vista de Ana. Cada plan mueve la balanza hacia el otro lado.','This is Ana’s view. Each plan tips the balance the other way.','C’est la vue d’Ana. Chaque activité fait pencher la balance de l’autre côté.'),
('Una ruleta al día que también mueve la balanza','A daily wheel that also tips the balance','Une roue par jour qui fait aussi bouger la balance'),
('Vuestros planes, con los puntos que acordéis','Your own plans, with the points you agree on','Vos activités, avec les points que vous décidez'),
('aria-label="Medidor de equilibrio"','aria-label="Balance gauge"','aria-label="Jauge d’équilibre"'),
('>Ana va al gimnasio<','>Ana goes to the gym<','>Ana va à la salle de sport<'),
('>Luis sale en bici<','>Luis goes cycling<','>Luis part à vélo<'),
("'Estáis en equilibrio'","'You’re in balance'","'Vous êtes à l’équilibre'"),
("'Ahora le toca un plan a Luis'","'Now it’s Luis’s turn for a plan'","'Au tour de Luis de se faire plaisir'"),
("'Ahora le toca un plan a Ana'","'Now it’s Ana’s turn for a plan'","'Au tour d’Ana de se faire plaisir'"),
('>Ana no saca la basura<','>Ana skips taking out the trash<','>Ana ne sort pas les poubelles<'),
('Sacar la basura, 2 puntos. Los deberes, 3. Vosotros decidís','Taking out the trash, 2 points. Homework, 3. You decide','Sortir les poubelles, 2 points. Les devoirs, 3. À vous de décider'),
# Piso
('</svg>Para pisos compartidos<','</svg>For shared flats<','</svg>Pour les colocs<'),
('Que se note quién limpia el baño','Credit for whoever cleans the bathroom','Que l’on sache qui nettoie la salle de bain'),
('Cada persona apunta lo que hace y las demás lo validan. Las cuentas quedan claras, sin notas en la nevera.','Everyone logs what they do and the others approve it. It’s all clear, with no notes on the fridge.','Chacun note ce qu’il fait et les autres valident. Tout est clair, sans mots sur le frigo.'),
('<b>Nora apunta lo que ha hecho</b><span>Limpiar el baño, 4 puntos.</span>','<b>Nora logs what she’s done</b><span>Clean the bathroom, 4 points.</span>','<b>Nora note ce qu’elle a fait</b><span>Nettoyer la salle de bain, 4 points.</span>'),
('<b>El resto del piso lo valida</b><span>Si alguien no contesta en 48 horas, cuenta como un sí.</span>','<b>Her flatmates approve it</b><span>If someone doesn’t answer within 48 hours, it counts as a yes.</span>','<b>Les autres colocs valident</b><span>Sans réponse sous 48 heures, cela compte comme un oui.</span>'),
('<b>Y lo gasta en casa</b><span>En elegir la peli, tener el salón una noche o saltarse un turno.</span>','<b>And she spends it at home</b><span>On choosing the film, having the living room for a night or skipping a turn.</span>','<b>Et elle en profite à la maison</b><span>Choisir le film, avoir le salon une soirée ou sauter un tour.</span>'),
('Tareas del piso con «Limpiar el baño» elegida','Flat tasks with “Clean the bathroom” selected','Tâches de la coloc avec « Nettoyer la salle de bain » sélectionné'),
('Sam pide 3 puntos por limpiar la cocina. Si no se contesta, se valida solo','Sam asks for 3 points for cleaning the kitchen. With no answer, it’s approved automatically','Sam demande 3 points pour avoir nettoyé la cuisine. Sans réponse, la validation est automatique'),
('Formas de gastar puntos en el piso, con «Elegir la peli» seleccionada','Ways to spend points in the flat, with “Choose the film” selected','Façons de dépenser ses points en coloc, avec « Choisir le film » sélectionné'),
('Aquí nadie manda, validáis todos','Nobody’s the boss, everyone approves','Pas de chef, tout le monde valide'),
('Nora ha limpiado el baño. Dadle el visto bueno por Hugo y por Sam.','Nora has cleaned the bathroom. Approve it for Hugo and for Sam.','Nora a nettoyé la salle de bain. Validez pour Hugo et pour Sam.'),
('Ranking semanal para ver quién va primero','Weekly ranking to see who’s in the lead','Classement de la semaine pour voir qui mène'),
('Una tirada de ruleta al día por persona','One spin of the wheel per person per day','Un tour de roue par jour et par personne'),
('Hugo<em>¡Vale!</em>','Hugo<em>OK!</em>','Hugo<em>OK !</em>'),('Sam<em>¡Vale!</em>','Sam<em>OK!</em>','Sam<em>OK !</em>'),
('margin:0">Faltan dos síes</p>','margin:0">Two approvals to go</p>','margin:0">Encore deux validations</p>'),
("['Faltan dos síes','Falta un sí','¡Vale! Nora suma 4 puntos']","['Two approvals to go','One approval to go','OK! Nora gets 4 points']","['Encore deux validations','Encore une validation','OK ! Nora gagne 4 points']"),
# Empezar y descargar
('Lo tenéis listo en un momento','Up and running in no time','Prêt en un instant'),
('<h3>Elegid perfil</h3><p>Una persona adulta crea la sala: familia, pareja o piso.</p>','<h3>Choose a profile</h3><p>An adult creates the room: family, couple or shared flat.</p>','<h3>Choisissez un profil</h3><p>Un adulte crée la salle : famille, couple ou coloc.</p>'),
('<h3>Compartid el enlace</h3><p>Quien lo abre elige su nombre y ya está dentro.</p>','<h3>Share the link</h3><p>Whoever opens it picks their name and they’re in.</p>','<h3>Partagez le lien</h3><p>On l’ouvre, on choisit son nom et c’est parti.</p>'),
('<h3>Pedid el primer vale</h3><p>Las tareas y los planes ya vienen puestos. Cambiadlos a vuestro gusto.</p>','<h3>Request your first voucher</h3><p>Tasks and plans are already set up. Change them to suit you.</p>','<h3>Demandez le premier bon</h3><p>Les tâches et les activités sont déjà là. Adaptez-les à vos envies.</p>'),
('>Sin crear cuentas<','>No accounts needed<','>Sans créer de compte<'),('>Sin anuncios<','>No ads<','>Sans publicité<'),
('>En español, inglés y francés<','>In English, Spanish and French<','>En français, espagnol et anglais<'),
('¿Quién pone hoy la mesa?','Who’s setting the table tonight?','Qui met la table ce soir ?'),
('Descargad Vale! y que cada mano que echáis cuente.','Download Vale! and make every helping hand count.','Téléchargez Vale! et faites compter chaque coup de main.'),
('href="vale-android.apk"','href="../vale-android.apk"','href="../vale-android.apk"'),
('<small>Para Android, versión de prueba</small>Descargar ahora','<small>For Android, test version</small>Download now','<small>Pour Android, version de test</small>Télécharger'),
('<small>Próximamente</small>Google Play','<small>Coming soon</small>Google Play','<small>Bientôt disponible</small>Google Play'),
('<small>Próximamente</small>App Store','<small>Coming soon</small>App Store','<small>Bientôt disponible</small>App Store'),
('Para instalar la versión de prueba, abrid el archivo descargado y permitid la instalación cuando Android lo pida. Hace falta Android 8 o posterior. Guardad el código de vuestra sala: lo necesitaréis al pasar a la versión de Google Play.','To install the test version, open the downloaded file and allow the installation when Android asks. You need Android 8 or later. Keep your room code: you’ll need it when you switch to the Google Play version.','Pour installer la version de test, ouvrez le fichier téléchargé et autorisez l’installation quand Android le demande. Il faut Android 8 ou une version plus récente. Gardez le code de votre salle : il vous le faudra pour passer à la version Google Play.'),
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
