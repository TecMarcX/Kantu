"""Propuestas multisensoriales para leer y segmentar en primero."""
from series import *
folder=root/'peru'/'series'
bank=[]
info=[
('Las cinco vocales','a e i o u','Las vocales se pueden decir solas. Abre la boca y compara la forma de tus labios al pronunciar cada una.','u','Usa','uvas','uva','uvas','🍇','oso','🐻','isla','🏝️','uña','elefante','u','o','i','En una ronda, di las cinco vocales en orden y luego al revés.'),
('La letra m con las vocales','ma me mi mo mu','Junta los labios cuando digas m. Suelta el sonido hacia una vocal sin hacer una pausa larga.','ma','Mara','mapas','mano','mapa','🗺️','melón','🍈','mono','🐒','madre','mochila','ma','me','mo','Pronuncia muy despacio mamá. Dibuja dos casillas y escribe una sílaba en cada una.'),
('El sonido de la p','pa pe pi po pu','Al decir p, los labios se cierran un momento y luego dejan salir el aire. Prueba la diferencia entre pa y ma.','pa','Paco','papas','pala','pato','🦆','perro','🐕','pino','🌲','pan','pelota','pa','pe','pi','Encuentra palabras que empiecen como pan. Da una palmada cada vez que identifiques una.'),
('La s al principio y al final','sa se si so su','La s suena como el aire que sale entre los dientes. Puede estar al inicio, en medio o al final de una palabra.','so','Sonia','soles','sopa','sol','☀️','sandía','🍉','silla','🪑','sombra','seis','so','sa','si','Di casa y casas. Explica qué nuevo sonido escuchas al final y qué cambia en la cantidad.'),
('La l y las palabras con luz','la le li lo lu','Al decir l, la punta de la lengua toca arriba, detrás de los dientes. Une la l con diferentes vocales.','lu','Luz','lupas','luna','lupa','🔍','león','🦁','libro','📚','lugar','lado','lu','le','li','Escribe dos nombres que empiecen como luna y tapa sus letras finales. ¿Qué parte queda?'),
('Palabras que empiezan por t','ta te ti to tu','Para decir t, apoya un momento la lengua detrás de los dientes de arriba. Al soltarla, añade una vocal.','ta','Tania','tazas','tapa','taza','☕','tigre','🐅','tomate','🍅','tambo','tuna','ta','ti','to','Dibuja algo que sirva para tapar una botella. Escribe la primera sílaba de su nombre.'),
('El sonido de la n','na ne ni no nu','Di n suavemente. Nota cómo sale aire por la nariz mientras la lengua toca la parte alta de la boca.','na','Nadia','naranjas','nave','naranja','🍊','nido','🪺','nube','☁️','nadar','nota','na','ni','nu','Haz una lista de palabras que comiencen como nube. Busca las que también tienen la vocal e.'),
('D de dado y de dedo','da de di do du','La d cambia de compañía cuando la unes con otra vocal. Compara las sílabas da y de en dado y dedo.','da','Dalia','dados','dama','dado','🎲','delfín','🐬','diente','🦷','danza','dos','da','de','di','Señala y nombra los dos sonidos de da. Luego cambia solo la vocal para leer de.'),
('La f y el paso del aire','fa fe fi fo fu','Di f dejando salir suavemente el aire entre los dientes de arriba y el labio de abajo. Añade una vocal.','fo','Fabi','fotos','foco','foto','📷','fuego','🔥','fideos','🍜','foca','fila','fo','fu','fi','Dibuja una foca y un foco. Di qué parte se repite y qué vocal cambia al final.'),
('La b en palabras conocidas','ba be bi bo bu','La b se escribe con un palo alto y una curva abajo hacia la derecha. En español suena como la v. Para escribir, observa el modelo.','bo','Boris','botas','boca','bota','🥾','barco','⛵','bicicleta','🚲','bonito','burro','bo','ba','bi','Copia barco y boca con sus dibujos. Busca qué letra inicial es igual y qué vocal sigue.'),
('La r suave entre vocales','ra re ri ro ru','Cuando hay una sola r entre dos vocales, como en pera, la lengua da un toque breve. Compara pera y perra.','pe','Pepe','peras','pero','pera','🍐','cara','🙂','loro','🦜','perú','coro','pe','ca','lo','Dibuja una pera y escribe la palabra. Encierra la r entre sus dos vocales.'),
('La ch se lee junta','cha che chi cho chu','Las letras c y h juntas forman el sonido que se escucha al inicio de chico. No las separes al leer una sílaba.','cho','Luz','choclos','choza','choclo','🌽','chincheta','📌','chocolate','🍫','chompa','chicha','cho','chi','cho','Busca ch en cancha. Separa la palabra con palmadas sin partir esa pareja de letras.'),
('La ñ tiene su propio sonido','ña ñe ñi ño ñu','La rayita curva sobre la n se llama virgulilla. Con ella se forma la ñ, cuyo sonido escuchas en año y niño.','ni','Nina','niños','niña','niño','🧒','piña','🍍','baño','🛁','nido','muñeca','ni','pi','ba','Separa piña con dos palmadas. Escribe la segunda parte sin olvidar la virgulilla.'),
('La c fuerte y el grupo qu','ca que qui co cu','Usa c antes de a, o y u para el sonido de casa. Antes de e e i usamos qu para este sonido y la u no se oye.','que','Keli','quesos','quena','queso','🧀','cama','🛏️','coco','🥥','quesito','quince','que','ca','co','Lee con calma casa, queso, quince, copa y cuna. Colorea la pareja qu.'),
('La g con a, o y u','ga go gu','La g de gato mantiene su sonido delante de a, o, u. Escucha cómo se repite al decir gato y goma.','ga','Gabi','gatos','gallo','gato','🐈','gorra','🧢','gusano','🪱','gana','goma','ga','go','gu','Escoge una palabra de cada casilla y léela en voz alta. Ordena las tres según la vocal que acompaña a la g.'),
('Empiezan con j','ja je ji jo ju','La j se combina con las cinco vocales. En el Perú su sonido puede ser más suave o más fuerte según la persona que habla.','ja','Jairo','jabones','jarra','jabón','🧼','jirafa','🦒','jugo','🧃','jardín','jefe','ja','ji','ju','Dibuja una jarra de jugo. Compara la forma de empezar las dos palabras.')]
for seq,row in enumerate(info,1):
 title,family,idea,part,name,plural,other,a,ia,b,ib,c,ic,pos,neg,x,y,z,task=row
 if seq==12:name='María'
 if pos=='perú':pos='Perú'
 id=f'k1lf{seq:02d}'
 visual=[(a,ia,x),(b,ib,y),(c,ic,z)]
 assert all(w.lower().startswith(part) for w,icon,part in visual),row
 assert other.startswith(part) and pos.lower().startswith(part) and not neg.startswith(part)
 problem=f'Lee «{name} mira {plural}». ¿Qué letras ves al inicio de {plural}?' if len(part)>1 else 'Alarga el primer sonido de «uva». ¿Con qué vocal empieza?'
 steps=[f'Busca la palabra «{plural}» en la oración y léela despacio.',f'Cubre con el dedo lo que sigue a «{part}». Destapa el resto y vuelve a leer la palabra entera.']
 if seq==1:steps=['Di la palabra uva despacio, sin añadir sonidos al comienzo.','Alarga el comienzo y escucha la u. Después une las dos partes, u y va.']
 ans=f'El comienzo que buscamos es «{part}», como en {other}.'
 q=test(id,f'¿Qué palabra empieza por «{part}»?',[pos,neg,b],f'Lee «{pos}» desde la izquierda. Sus primeras letras coinciden con el comienzo de «{other}».')
 q2=fill(f'Escribe lo que falta al inicio para formar la palabra «{a}». ___{a[len(part):]}',part,f'Al unir «{part}» y «{a[len(part):]}» se forma «{a}».','Mira el comienzo de la palabra completa.')
 q3=test(id+'c',f'¿Con qué letras empieza «{b}»?' if len(y)>1 else f'¿Qué vocal inicia la palabra «{b}»?',[y,x,next(w for w in family.split() if w not in (x,y))],f'El inicio escrito es «{y}». Lee de nuevo la palabra «{b}» y señala esa parte.')
 if seq in [11,13]:
  if seq==11:
   q=test(id,'¿En qué palabra aparece una sola r entre dos vocales?',['loro','rana','perro'],'En loro la r queda entre dos letras o. En rana abre la palabra y perro tiene rr.')
   q2=fill('Completa pe_a para nombrar la fruta verde. Escribe la letra que falta.','r','La palabra pera tiene una sola r entre e y a.')
   q3=test(id+'3','¿Qué palabra nombra una parte de la cabeza con una r suave?',['cara','casa','carro'],'Cara tiene r entre dos letras a. Carro tiene rr y casa se escribe con s.')
   problem='¿Cómo sabes si «pera» lleva r o rr?';steps=['Pronuncia pera marcando cada parte, pe y ra. Oye el toque breve de la lengua.','Compara con perra. En la fruta se escucha el toque suave entre las vocales e y a.'];ans='Pera se escribe con una sola r.'
  else:
   q=test(id,'¿Cuál de estos nombres lleva ñ?',['piña','pino','pala'],'Se escucha y escribe ñ en la última parte de piña.')
   q2=fill('Escribe la letra que falta para formar «niña». Ni_a.','ñ','La n y la ñ son letras distintas. Niña lleva ñ después de i.')
   q3=test(id+'3','Señala la palabra que contiene la letra ñ.',['baño','bola','banco'],'En baño, la letra entre la a y la o tiene una virgulilla.')
   problem='¿Qué letra está entre la i y la a en piña?';steps=['Divide la palabra en dos partes, pi y ña.','Fíjate en el comienzo de la segunda parte. La virgulilla diferencia la ñ de la n.'];ans='En piña se escribe ñ después de la i.'
 q3['type']='choice'
 sections=[dict(title='Lee en voz alta',text='  ·  '.join(family.split())+'. Prueba primero despacio. Vuelve a decir los sonidos sin mirar la pantalla.'),dict(title='Palabras ilustradas',text='Lee y señala '+a+', '+b+' y '+c+'. Elige una y úsala en una oración que tenga sentido.')]
 d=unit(id,1,8,'Letras y sonidos',title,idea,problem,steps,ans,q,task,[q2,q3],sections)
 d['iconos']=[ia,ib,ic]
 d['diagram']=dict(title='Palabras para reconocer',items=[dict(label=w,detail=f'Observa las letras de «{w}».' if seq in [11,13] else 'Empieza por «'+part+'».') for w,icon,part in visual])
 d['flash']=family
 bank.append(d)
save('series/c01letras.json',bank)
