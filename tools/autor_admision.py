"""Fichas originales de escritura acompañada, Comunicación de primer grado."""
import json
from pathlib import Path
from random import Random

base=Path(__file__).resolve().parents[1]/'content'
lessons=json.loads((base/'colegio/lessons.json').read_text())
model=next(t for t in lessons if t['id']=='c0107')
common=[s for s in model['sources'] if 'MINEDU' in s['name']]
common.append(dict(name='MINEDU · Escritura en 1.º de primaria (PDF, pág. 175, 124 MB)',url='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page=175'))
refs={s['name'].split(' · ')[-1]:s for t in lessons for s in t['sources'] if 'rae.es/' in s['url']}
may='Mayúsculas'
punto='El punto'
signos='Signos de interrogación y exclamación'
gram='Glosario de términos gramaticales'
conc='Concordancia'
data=[]
def tarea(q,options,hint,explanation):
    return q,options,hint,explanation
def tema(title,intro,section1,section2,problem,steps,answer,research,prompt,diagram,items,extra=None):
    j=len(data)+1
    def choice(i):
        q,opts,hint,explanation=items[i]
        options=opts.split('|')
        correct=options.pop(0)
        pos=((j*2+j//3)+i)%3
        Random(f'{j}.{i}').shuffle(options)
        options.insert(pos,correct)
        assert len(set(options))==3 and options[pos]==correct
        d=dict(q=q,options=options,correct=pos,explanation=explanation)
        if i:
            d.update(type='choice',hint=hint)
        return d
    def write(i):
        q,words,hint,explanation=items[i]
        return dict(type='word',q=q,answers=words.split('|'),hint=hint,explanation=explanation,strict=words in ('Ica','Pilar'))
    metadata=dict(id=f'k1ce{j:02}',subject='Comunicación',grade=1,competency=model['competency'],unit=unit)
    data.append(dict(**metadata,title=title,intro=intro,sections=[dict(title=a,text=b) for a,b in [section1,section2]],
        problem=problem,steps=steps,answer=answer,research=research,
        prompt='Acompaña a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Usa palabras sencillas. Haz una pregunta por vez, espera mi intento y dame una pista antes de mostrar una versión posible.',
        quiz=choice(0),extras=[write(1) if '|' not in items[1][1] else choice(1),choice(2)],
        diagram=dict(title=diagram[0],items=[dict(label=a,detail=b) for a,b in diagram[1:]]),
        sources=common+([refs[extra]] if extra else [])))

unit='Palabras en el papel'
tema('Escribo para alguien',
'Antes de escribir, piensa quién leerá tus palabras y qué quieres lograr. Una misma idea puede servir para pedir algo o para agradecer.',
('¿Quién va a leer?','Imagina a la persona. Si buscas un libro en la escuela, puedes dirigir tu pedido a quien atiende la biblioteca.'),
('¿Qué necesito decir?','Para pedir, puedes usar «por favor». Para agradecer una ayuda recibida, puedes empezar con «gracias».'),
'Tu maestra te prestó un cuento sobre el cóndor. Ya lo leíste. ¿Qué puedes escribir para agradecerle el préstamo?',
['Piensa quién te ayudó. Fue tu maestra.','Recuerda qué hizo por ti. Te prestó un cuento.','Usa la palabra «gracias» y menciona el cuento.'],
'Gracias, maestra, por prestarme el cuento del cóndor.',
'Dibuja dos tarjetas para un personaje inventado. En una pídele algo y en la otra agradécele su ayuda. Lee ambas a alguien de confianza.',
'Inventa un favor entre dos personajes de una escuela peruana. Ayúdame a escribir dos frases distintas, una para pedir ayuda y otra para agradecer. Pregunta quién recibirá cada frase.',
('Una tarjeta de gracias',('Para quién','Mi maestra'),('Motivo','Me prestó un cuento.'),('Palabra clave','Gracias')),
[tarea('Quieres pedir una regla prestada. ¿Qué escribirías?','¿Me prestas tu regla, por favor?|Gracias por la regla.|Mi regla es larga.','','La pregunta expresa lo que necesitas. «Gracias» sirve para agradecer y «Mi regla es larga» describe una regla.'),
 tarea('Completa con una palabra de agradecimiento. «Muchas ___ por ayudarme».','gracias','Piensa en lo que dices cuando recibes un favor.','«Muchas gracias por ayudarme» dice por qué agradeces.'),
 tarea('Haces un cartel para que las personas que visitan el huerto cierren la puerta. ¿A quién va dirigido?','A quienes visitan el huerto|A las semillas|Solo a quienes viven lejos del huerto','Busca a quienes pueden cerrar la puerta al salir.','El cartel se dirige a las personas que entran o salen del huerto. Ellas pueden seguir el pedido.')])
tema('Un espacio entre palabras',
'Un espacio pequeño ayuda a ver dónde termina una palabra y empieza la siguiente. También dejamos espacio alrededor de palabras cortas como «a» o «y».',
('Una tarjeta por palabra','Escribe «pan» en una tarjeta, «y» en otra y «queso» en una tercera. Júntalas en fila, dejando un hueco entre ellas.'),
('Del juego al cuaderno','Copia «pan y queso» en tu hoja. Al señalar cada palabra, debes encontrar las mismas tres tarjetas.'),
'Para el menú del aula, Leo escribió «sopadequinua». ¿Cómo puede mostrar las tres palabras?',
['Busca el plato. La primera palabra es «sopa».','Busca el ingrediente. La última palabra es «quinua».','Coloca «de» en el medio. Deja un espacio a cada lado de «de».'],
'En el menú se lee «sopa de quinua». Hay tres palabras y dos espacios.',
'Elige un plato que conozcas, por ejemplo arroz con leche. Dibuja el plato y escribe debajo su nombre. Marca con un punto de color cada espacio.',
'Juega a escribir un menú peruano de tres palabras con tarjetas. Mezcla las tarjetas y pídeme ordenarlas y copiar los espacios. Conserva palabras cortas como «de» o «con».',
('El nombre de un plato',('Primera palabra','sopa'),('En medio','de'),('Ingrediente','quinua')),
[tarea('¿Cómo separarías «jugo demango» en tres palabras?','jugo de mango|jugo demango|jugode mango','','«Jugo», «de» y «mango» son tres palabras. «De» necesita espacio antes y después.'),
 tarea('Escribe solo la palabra del medio en «pan con palta».','con','Señala la palabra que está entre «pan» y «palta».','De izquierda a derecha lees «pan», «con» y «palta». La segunda palabra es «con».'),
 tarea('¿Qué letrero separa bien el nombre de dos frutas y la palabra «y»?','pera y tuna|peray tuna|pera ytuna','La palabra «y» necesita su propio espacio.','La «y» une las frutas, pero se escribe separada de «pera» y de «tuna».')])
tema('Los nombres propios empiezan con mayúscula',
'Usamos nombres propios para distinguir a una persona, un lugar o un animal con nombre. Su primera letra se escribe con mayúscula.',
('Un nombre para mi mascota','«Gata» nombra a un animal. Si mi gata se llama Luna, escribo su nombre con L mayúscula, también en medio de una oración.'),
('Lugares del Perú','Piura y Tacna son nombres de lugares. Cuando escribo «Viajo a Tacna», la T sigue siendo mayúscula.'),
'En un álbum dice «Mi primo diego vive en puno.» ¿Qué dos nombres debemos revisar?',
['Busca el nombre de la persona. Cambia la d de «diego» por D.','Busca el nombre del lugar. Escribe «Puno» con P.','Lee el pie de foto y comprueba que los dos nombres están completos.'],
'Mi primo Diego vive en Puno.',
'Inventa el nombre de un cuy y dibújalo en una ciudad peruana. Escribe una oración que incluya ambos nombres. Rodea sus primeras letras.',
'Propón nombres ficticios de mascotas y nombres de lugares del Perú. Pídeme detectar una minúscula en medio de una oración y volver a escribir el nombre. Evita pedir datos personales.',
('Dos nombres especiales',('Persona','Diego'),('Lugar','Puno'),('En el álbum','Diego vive en Puno.')),
[tarea('Mi perrita se llama Nube. ¿Cómo escribo su nombre en una etiqueta?','Nube|nube|nuBe','','Es el nombre propio de la perrita. La N es mayúscula y las demás letras van en minúscula.'),
 tarea('¿Qué palabra de «Viajamos a Ica» es el nombre del lugar?','Ica','Busca la palabra que indica el destino.','Ica es el nombre de un lugar del Perú. Al copiarlo, empieza con I mayúscula.'),
 tarea('¿Qué oración escribe bien el nombre de una persona?','La capitana es Rosa.|La capitana es rosa.|La capitana es roSa.','Busca el nombre después de «es».','Rosa es el nombre de la capitana. Solo su primera letra necesita mayúscula.')],may)
tema('Cierro una idea y empiezo otra',
'Cuando cuentas algo por escrito, un punto ayuda a mostrar que una idea terminó. La oración que sigue empieza con mayúscula.',
('Una idea completa','«La lluvia paró» ya cuenta algo. Puedo cerrarlo con un punto. El punto va pegado a la última palabra.'),
('La siguiente idea','Después del punto dejo un espacio si sigo en la misma línea. Empiezo con mayúscula y cuento qué pasó después.'),
'Vas a contar dos cosas. Has escrito «El sol sale los niños juegan». ¿Cómo muestras dónde termina la primera idea?',
['Lee la primera parte. «El sol sale» ya tiene sentido.','Pon un punto después de «sale» y empieza la nueva oración con «Los».','Cierra la segunda idea con otro punto. Lee haciendo una pausa entre las dos.'],
'El sol sale. Los niños juegan.',
'Dibuja dos momentos del día. Escribe una oración debajo de cada dibujo. Con ayuda, señala el inicio y el final de cada oración.',
'Presenta dos hechos breves sobre un día de lluvia, sin separarlos. Pide encontrar dónde acaba el primero. Ayúdame a copiar las dos oraciones usando punto y mayúscula.',
('Dos momentos del día',('Primero','El sol sale.'),('Pausa','Punto y espacio'),('Después','Los niños juegan.')),
[tarea('¿Qué texto separa bien dos ideas?','Lola pinta. Juan lee.|Lola pinta Juan lee.|Lola pinta. juan lee.','','El punto cierra lo que hace Lola. La oración siguiente comienza con la J mayúscula de Juan.'),
 tarea('Lee «El ave canta. El pez nada». ¿Qué palabra está justo antes del primer punto?','canta','Lee desde el inicio y detente en el primer punto.','La primera idea termina en «canta». El punto queda pegado a esa palabra.'),
 tarea('Ya escribiste una oración sobre una rana y pusiste el punto. Ahora quieres contar que el pato nada. ¿Cómo empiezas la nueva oración?','El pato nada.|el pato nada.|el Pato nada.','Mira la primera letra de la nueva oración.','Después de un punto usamos mayúscula al empezar. La palabra «pato» es aquí el nombre común del animal y se escribe en minúscula dentro de la oración.')],punto)
tema('Escribo una pregunta o una sorpresa',
'Los signos ayudan a leer con la voz adecuada. Usa «¿» y «?» para preguntar. Usa «¡» y «!» para expresar sorpresa o alegría.',
('Quiero una respuesta','En «¿Dónde está el arco?» el signo «¿» abre la pregunta. El signo «?» la cierra.'),
('Muestro emoción','En «¡Qué gol!» los signos muestran entusiasmo. Después del signo final no hace falta añadir un punto.'),
'En una historieta, Rosa pregunta si empieza el partido. Luego celebra un gol. ¿Qué escribe en cada globo?',
['En el primer globo escribe «Ya empieza el partido» como pregunta.','Abre la pregunta con «¿» y ciérrala con «?». Lee esperando una respuesta.','Para celebrar, escribe «Gol» entre los signos de exclamación.'],
'Rosa pregunta «¿Ya empieza el partido?» y luego grita «¡Gol!».',
'Dibuja una historieta de dos cuadros. En el primero pregunta por una pelota. En el segundo muestra alegría al encontrarla. Lee en voz alta.',
'Dibuja con palabras una escena de juego. Invítame a escribir una pregunta y una exclamación. Revisa que los dos signos sean del mismo tipo y que cada frase se entienda.',
('En la cancha',('Pregunto','¿Ya empieza el partido?'),('Celebro','¡Gol!'),('Reviso','Un signo al inicio y otro al final')),
[tarea('¿Qué globo tiene los dos signos de una pregunta?','¿Vienes al parque?|Vienes al parque?|¡Vienes al parque?','','La pregunta empieza con «¿» y termina con «?». Al leerla esperamos una respuesta.'),
 tarea('¿Qué pareja de signos de exclamación sirve para mostrar sorpresa?','¡ !|¿ ?|¿ !','Piensa en cómo escribirías «¡Qué lindo!».','Los signos de exclamación abren y cierran una expresión de emoción.'),
 tarea('¿Cómo escribes una celebración con signos de exclamación?','¡Ganamos!|¿Ganamos?|¡Ganamos!.','Busca dos signos de exclamación sin otro punto al final.','El signo «!» ya cierra la exclamación. Después de él no se agrega un punto.')],signos)
unit='Palabras que trabajan juntas'
tema('Nombro personas, animales y cosas',
'En un dibujo puedes señalar lo que ves. Al escribir, usas palabras para nombrarlo. Estas palabras se llaman sustantivos.',
('Una palabra para nombrar','«Niña» nombra a una persona, «llama» a un animal y «manta» a una cosa. Puedes escribirlas en etiquetas junto al dibujo.'),
('Un nombre que ayuda','Si escribes «animal», el lector puede imaginar muchos. Si escribes «llama», se imagina mejor al animal que ves.'),
'En una foto del Cusco se ve a una niña con una llama y una manta. ¿Qué tres etiquetas puedes escribir para señalar lo que ves?',
['Señala a la persona y escribe «niña».','Busca el animal de cuello largo. Escribe «llama».','Mira lo que lleva la niña y escribe «manta».'],
'Las tres etiquetas son «niña», «llama» y «manta». Cada una nombra algo de la foto.',
'Dibuja una escena en una plaza. Escribe una etiqueta para una persona, una para un animal y otra para una cosa.',
'Describe una escena breve en una plaza del Perú. Ayúdame a escribir etiquetas para lo que imagino. Revisa si nombran a la persona, al animal o al objeto correcto.',
('Etiquetas de una foto',('Persona','niña'),('Animal','llama'),('Cosa','manta')),
[tarea('En «El cuy come», ¿qué palabra nombra al animal?','cuy|come|El','','«Cuy» es el nombre del animal. «Come» dice lo que hace.'),
 tarea('Copia la palabra que nombra una cosa en «Miro la mesa».','mesa','Señala en tu mente el objeto que miras.','«Mesa» nombra el objeto. «Miro» cuenta lo que hago.'),
 tarea('¿Qué palabra nombra a una persona que trabaja con el pan?','Panadera|Pan|Horno','Busca quién podría preparar el pan.','Panadera nombra a la persona. El pan es el alimento y el horno sirve para cocerlo.')],gram)
tema('Escribo lo que hace cada personaje',
'Hay palabras que cuentan acciones. «Salta», «riega» y «lee» son verbos que muestran lo que alguien hace.',
('Busca al personaje','En «Julia camina», Julia es la persona de quien hablamos. Para buscar la acción, pregunta qué hace Julia.'),
('Cambia la acción','Prueba «Julia corre». Sigue siendo Julia, pero ahora imaginas un movimiento distinto.'),
'Ves a un niño que echa agua a las plantas con una regadera. Completa «El niño ___ las plantas» con una acción que cuente lo que ves.',
['Busca a quien hace algo. Es el niño.','Observa qué hace con el agua. La usa para regar las plantas.','Escribe «riega» y lee la oración completa.'],
'El niño riega las plantas. «Riega» cuenta su acción.',
'Dibuja al mismo personaje haciendo dos cosas distintas. Escribe una oración debajo de cada dibujo y rodea la palabra que cambiaste.',
'Describe a un personaje de una comunidad peruana haciendo una acción cotidiana. Da una frase con un espacio para el verbo y ayúdame a comprobar que coincide con la escena.',
('Una acción en el huerto',('¿Quién?','El niño'),('¿Qué hace?','riega'),('¿Qué riega?','las plantas')),
[tarea('¿Qué palabra cuenta una acción en «El zorro corre»?','corre|zorro|El','','«Corre» responde a la pregunta «¿Qué hace el zorro?».'),
 tarea('Escribe solo la acción de «María canta una canción».','canta','Pregunta qué hace María.','María es quien realiza la acción. «Canta» cuenta lo que hace.'),
 tarea('Ves a Eva con un lápiz haciendo un dibujo. ¿Qué oración cuenta esa acción?','Eva dibuja.|Eva duerme.|Eva nada.','Piensa para qué usa el lápiz en esta escena.','«Dibuja» cuenta la acción que Eva realiza con el lápiz.')],gram)
tema('Elijo «el» o «la» para acompañar un nombre',
'En «el zapato» y «la media» las palabras cortas que van delante del nombre son artículos. Nos ayudan a formar grupos de palabras.',
('Dos compañeros','Decimos «el sombrero» y «la falda». Aprende cada nombre con la palabra que lo acompaña.'),
('Escucha el grupo completo','La última letra a veces engaña. Por ejemplo, escribimos «la mano» aunque «mano» termine en o.'),
'Para una caja de disfraces tienes las tarjetas «el», «la», «falda» y «sombrero». ¿Qué parejas puedes escribir?',
['Empieza por «sombrero». Prueba cómo suena «el sombrero».','Ahora elige la tarjeta que acompaña a «falda». Se dice «la falda».','Copia los dos grupos dejando espacio entre las palabras.'],
'Escribo «el sombrero» y «la falda». El artículo acompaña al nombre.',
'Elige dos objetos de tu casa. Dibuja uno junto a «el» y otro junto a «la». Escribe sus nombres y léelos con una persona adulta.',
'Propón nombres cotidianos que se usan con «el» o «la». Incluye «la mano». Ayúdame a elegir el artículo y a leer la pareja completa, sin decidir solo por la última letra.',
('Dos prendas de vestir',('Con «el»','el sombrero'),('Con «la»','la falda'),('En la caja','el sombrero y la falda')),
[tarea('¿Qué pareja se usa para nombrar una mesa?','la mesa|el mesa|los mesa','','«Mesa» va con «la» cuando hablamos de una sola mesa.'),
 tarea('Completa con «el» o «la». «Me lavo ___ mano».','la','Di juntas las palabras que nombran esa parte de tu cuerpo.','Escribimos «la mano». La última letra por sí sola no decide el artículo.'),
 tarea('¿Qué grupo está bien escrito?','el cuaderno|la cuaderno|las cuaderno','Imagina cómo pedirías un solo cuaderno.','Con «cuaderno» usamos «el» para hablar de uno y «los» para varios.')],conc)
tema('De uno a varios',
'Para escribir sobre una cosa usamos el singular. Si hablamos de varias, usamos el plural. A veces cambian varias palabras juntas.',
('Más de una fruta','Compara «la pera» y «las peras». Cuando hay varias, agregamos una s a «la» y a «pera».'),
('Reviso las demás palabras','En «las peras verdes», «verdes» también se refiere a varias peras. Lee las tres palabras juntas.'),
'La tarjeta dice «la papa amarilla». Ahora hay tres papas del mismo color. ¿Cómo escribes la tarjeta para varias?',
['Cambia «la» por «las».','Escribe «papas» porque hay varias.','Acompaña «papas» con «amarillas». Comprueba las tres palabras.'],
'La nueva tarjeta dice «las papas amarillas». Las tres palabras están en plural.',
'Dibuja una fruta y luego tres iguales. Escribe debajo de cada dibujo un grupo de palabras con su color. Rodea las letras que se agregaron.',
'Muestra un producto peruano primero solo y después en grupo. Pídeme cambiar un grupo de palabras del singular al plural. Empieza con nombres que terminan en vocal.',
('La papa de la feria',('Una','la papa amarilla'),('Varias','las papas amarillas'),('Reviso','las, papas, amarillas')),
[tarea('¿Qué tarjeta corresponde a varios patos?','los patos|el pato|los pato','','«Los» y «patos» indican que vemos más de un pato.'),
 tarea('Escribe en plural la palabra «tuna».','tunas','Añade una s al final.','Una tuna pasa a ser varias tunas. «Tuna» termina en vocal y aquí agregamos «s».'),
 tarea('¿Qué grupo de palabras sirve para dos flores de color rojo?','las flores rojas|la flores roja|las flor rojas','Mira si las tres palabras hablan de varias flores.','«Las», «flores» y «rojas» van juntas en plural. Para una diríamos «la flor roja».')],conc)
tema('Ordeno palabras para contar una idea',
'Las palabras pueden cambiar de lugar. Para que la idea se entienda, decide quién hace algo y qué hace.',
('Armo una oración','Pon «Luz» primero y añade «pinta». Termina con «un sol». Ahora puedes leer «Luz pinta un sol».'),
('¿Quién hace la acción?','«El gato mira al perro» y «El perro mira al gato» cuentan cosas distintas. Fíjate en quién mira.'),
'Las tarjetas dicen «una cometa», «arma» y «Raúl». Quieres empezar por el nombre del niño. ¿Qué oración puedes escribir?',
['Busca el nombre y pon «Raúl» al inicio.','Añade «arma» para decir qué hace.','Termina con «una cometa». Lee y coloca el punto.'],
'Raúl arma una cometa.',
'Escribe una oración en tres tiras de papel. Mezcla las tiras y vuelve a ordenarlas. Lee el resultado y dibuja qué ocurre.',
'Presenta tres tarjetas mezcladas con el nombre de un personaje, su acción y el objeto. Pide empezar por el personaje y ordenar las tiras. Acepta otras formas si cumplen la consigna y tienen sentido.',
('Armo una oración',('Personaje','Raúl'),('Acción','arma'),('Objeto','una cometa')),
[tarea('Ordena «lee», «Mila» y «un cuento». Empieza por el nombre de la niña.','Mila lee un cuento.|Un cuento lee Mila.|Lee Mila un cuento.','','La consigna pide empezar por «Mila». Luego se cuenta lo que hace y qué lee.'),
 tarea('Usa «mapa», «dibuja» y «Teo». Completa solo el hueco de «Teo ___ un mapa».','dibuja','Escribe la acción entre el nombre de Teo y lo que hace en el papel.','«Teo dibuja un mapa» cuenta quién realiza la acción y qué dibuja.'),
 tarea('El gato va delante. El perro camina detrás de él. ¿Qué oración cuenta quién sigue a quién?','El perro sigue al gato.|El gato sigue al perro.|El perro duerme.','Busca al animal que va detrás.','El perro es quien sigue al gato. Cambiar sus lugares haría que el gato siguiera al perro.')],gram)
tema('Junto dos ideas con «y»',
'La palabra «y» permite juntar dos cosas o dos acciones. Nos ayuda a escribir sin repetir tantas palabras.',
('Junto dos nombres','Para contar qué llevo, puedo escribir «Llevo pan y queso». La «y» une los dos alimentos.'),
('Un personaje, dos acciones','Lee «Lía canta. Lía baila». Como la misma niña hace ambas cosas, puedo escribir «Lía canta y baila».'),
'En tu diario escribiste «Rosa siembra. Rosa riega». ¿Cómo lo contarías sin repetir el nombre?',
['Comprueba quién hace ambas cosas. Es Rosa.','Escribe «Rosa siembra» y deja un espacio.','Agrega «y riega». Revisa que se mantengan las dos acciones.'],
'Rosa siembra y riega.',
'Dibuja dos cosas que llevarías a un paseo. Escribe una oración que las nombre usando «y». Lee la oración mientras señalas los dibujos.',
'Propón dos acciones sencillas del mismo personaje en una chacra. Ayúdame a unirlas con «y» sin repetir su nombre. Pregunta si la frase nueva conserva las dos acciones.',
('Dos tareas en el huerto',('Primera acción','Rosa siembra.'),('Segunda acción','Rosa riega.'),('Las uno','Rosa siembra y riega.')),
[tarea('¿Qué oración une «Veo un puma» y «Veo un cóndor» sin repetir «veo»?','Veo un puma y un cóndor.|Veo un puma.|Veo un cóndor y veo un puma.','','La opción correcta conserva los dos animales y utiliza «veo» una sola vez.'),
 tarea('Une los dos colores con una sola letra. «Mi bandera es roja ___ blanca».','y','La misma letra une «pan» con «queso».','La palabra «y» une los dos colores. Se deja un espacio a cada lado.'),
 tarea('¿Qué oración cuenta dos acciones de Paco sin repetir su nombre?','Paco salta y corre.|Paco salta.|Paco y Julia corren.','Busca dos palabras que digan qué hace Paco.','«Salta» y «corre» son las dos acciones de Paco. La «y» permite unirlas.')],gram)
unit='Mis primeros textos'
tema('Describo con adjetivos',
'Una descripción cuenta cómo es algo. Palabras como «azul» o «pequeña» nos ayudan a imaginarlo. Son adjetivos.',
('Empiezo por el nombre','Si perdiste un objeto, di primero qué buscas. «Busco mi gorra» da una pista clara.'),
('Elijo detalles','Puedes decir el color, el tamaño o el dibujo que lleva. Elige solo lo que has observado.'),
'Hay tres mochilas en el aula. Dos son azules y una es roja. Solo una de las azules lleva un sol amarillo. Esa es la tuya. ¿Cómo la describes?',
['Nombra el objeto que buscas. Es una mochila.','Añade el color azul. Todavía hay dos que podrían ser la tuya.','Menciona el sol amarillo para distinguirla de la otra mochila azul.'],
'Busco mi mochila azul. Tiene un sol amarillo.',
'Imagina dos cometas con distinto dibujo. Pinta las dos y escribe una descripción de una de ellas. Pide a alguien que la señale al leer tus pistas.',
'Inventa tres objetos similares con diferencias de color y dibujo. Pídeme describir uno sin señalarlo. Comprueba si una persona podría reconocerlo solo por mis palabras.',
('Encuentro mi mochila',('Objeto','mochila'),('Color','azul'),('Dibujo','un sol amarillo')),
[tarea('Hay dos gorras verdes. Solo una tiene una flor. ¿Qué descripción permite encontrar esa gorra?','La gorra verde con una flor.|Una gorra verde.|Una de las dos gorras.','','El color coincide en las dos gorras. El dibujo de la flor permite reconocer la que buscas.'),
 tarea('Copia la palabra que describe el tamaño en «El cuy es pequeño y blanco».','pequeño','«Blanco» dice el color. Busca el tamaño.','«Pequeño» indica el tamaño del cuy. «Blanco» aporta una pista diferente.'),
 tarea('Quieres contar cómo es tu pelota. ¿Qué oración aporta dos detalles?','Es redonda y amarilla.|Jugamos el martes.|Tengo una pelota.','Busca forma y color.','«Redonda» dice la forma. «Amarilla» dice el color. Las dos pistas ayudan a imaginar la pelota.')])
tema('Escribo una invitación',
'Una invitación anima a alguien a participar. Para poder llegar, quien la recibe necesita saber qué habrá, cuándo será y dónde se hará.',
('¿A quién invito?','Piensa si escribes para tu familia, para un compañero o para todo el salón. Empieza con una frase amable.'),
('Doy las pistas para llegar','Nombra la actividad. Escribe el día, la hora y el lugar. Revisa los datos con una persona adulta.'),
'El aula hará una función de títeres el jueves a las 10 de la mañana en el patio de la escuela. ¿Cómo invitas a las familias?',
['Saluda a las familias y cuenta que habrá una función de títeres.','Escribe el día y la hora. Será el jueves a las 10 de la mañana.','Indica que la función será en el patio de la escuela.'],
'Queridas familias, las invitamos a nuestra función de títeres. Será el jueves a las 10 de la mañana en el patio de la escuela. ¡Las esperamos!',
'Inventa una fiesta para personajes de cuento. Diseña una invitación en papel con dibujo, actividad, día, hora y lugar inventado.',
'Organiza una actividad escolar de fantasía. Da sus datos y ayúdame a redactar una invitación breve. Revisa quién recibe la invitación y qué dato falta. Usa solo personajes y lugares inventados.',
('Una función en la escuela',('¿Qué habrá?','Títeres'),('¿Cuándo?','Jueves a las 10 de la mañana'),('¿Dónde?','Patio de la escuela')),
[tarea('«Ven a la feria de libros. Será el lunes a las 9 de la mañana». ¿Qué falta para saber adónde ir?','El lugar|El día|La actividad','','Ya sabemos que la feria de libros será el lunes. Falta decir en qué lugar se realizará.'),
 tarea('Lee «Te invito a jugar en la plaza el sábado». Copia solo el nombre del día.','sábado','Busca cuándo será el juego.','La palabra «sábado» indica el día del juego. «Plaza» indica el lugar.'),
 tarea('Invitas al salón a una ronda. ¿Qué frase sirve para cerrar la invitación?','¡Los esperamos!|Perdí mi lonchera.|Ayer llovió.','Elige una frase que muestre ganas de recibir al grupo.','«¡Los esperamos!» expresa que deseas que vengan las personas invitadas.')])
tema('Una carta para contar una novedad',
'En una carta puedes saludar a alguien, contarle algo que pasó y despedirte con tu nombre. Imagina qué le gustaría saber.',
('El saludo y la noticia','Puedes empezar con «¡Hola, abuela!». Después cuenta una novedad y un detalle. Por ejemplo, di qué aprendiste y con quién.'),
('La despedida y la firma','Puedes cerrar con «Un abrazo». Escribe tu nombre al final para que la otra persona sepa quién envía la carta.'),
'Inés quiere contarle a su abuelo que aprendió a sembrar maíz con su clase. ¿Cómo podría escribirle una carta corta?',
['Empieza con un saludo para el abuelo.','Cuenta qué aprendió Inés y menciona que lo hizo con su clase.','Añade una despedida cariñosa y firma con el nombre de Inés.'],
'¡Hola, abuelo!\nAprendí a sembrar maíz con mi clase.\nUn abrazo,\nInés',
'Inventa una carta de un colibrí a una flor. Incluye el saludo, una novedad, una despedida y la firma del colibrí.',
'Propón una carta breve entre dos personajes imaginarios del Perú. Ayúdame a saludar, contar una novedad y cerrar la carta con una firma ficticia. No pidas direcciones ni nombres reales.',
('La carta de Inés',('Saludo','¡Hola, abuelo!'),('Novedad','Aprendí a sembrar maíz.'),('Firma','Inés')),
[tarea('¿Qué parte de una carta permite saber quién la escribió?','La firma|El color del papel|El tamaño del sobre','','Al final de la carta suele aparecer el nombre de quien la escribió. Ese nombre es la firma.'),
 tarea('La carta termina con «Con cariño, Pilar». ¿Quién firma? Escribe solo el nombre.','Pilar','Busca el nombre después de la despedida.','Pilar escribió su nombre al final. Es quien firma la carta.'),
 tarea('¿Qué oración cuenta una novedad después del saludo?','Hoy nació un pollito.|¡Hola, prima!|Hasta pronto.','Busca algo que ocurrió.','El nacimiento del pollito es un hecho que puedes contar. Las otras expresiones sirven para saludar o despedirse.')])
tema('Reviso mi texto con ayuda',
'Después de escribir, lee tu texto con alguien. Pregúntense si habla del mismo tema y si ayuda a quien lo va a leer.',
('Busco lo que sobra','Si escribo sobre un paseo al río, una frase sobre mi cama puede distraer. Señalo la frase y decido si conviene quitarla.'),
('Busco lo que falta','Si quiero que alguien cuide una planta, puedo decir qué hacer. Vuelvo a leer mi texto y compruebo si el pedido se entiende.'),
'Un cartel para cuidar el aula dice «Guarda los colores. Mi perro duerme. Cuida los libros». ¿Qué frase retirarías? ¿Cómo quedaría el cartel?',
['Recuerda el propósito del cartel. Busca acciones para cuidar el aula.','Guardar los colores y cuidar los libros ayudan. La frase sobre el perro trata otro tema.','Retira «Mi perro duerme». Lee las otras dos indicaciones y revisa los puntos.'],
'Guarda los colores. Cuida los libros.',
'Escribe dos cuidados para una planta y añade una frase de otro tema. Lean juntos el texto en casa. Pide a otra persona que señale la frase que sobra y explica por qué.',
'Crea un cartel breve para cuidar un espacio de una escuela del Perú. Mezcla dos indicaciones útiles y una frase que se aleje del tema. Ayúdame a revisar qué sobra y a redactar el cartel mejorado.',
('Revisión de un cartel',('Primer cuidado','Guarda los colores.'),('Retiro','Mi perro duerme.'),('Segundo cuidado','Cuida los libros.')),
[tarea('Escribes cómo cuidar el agua. ¿Qué frase se aleja del tema?','Mi pelota es azul.|Cierra el caño.|Avisa si ves una fuga.','','El color de la pelota no ayuda a cuidar el agua. Cerrar el caño y avisar de una fuga sí ayudan.'),
 tarea('En «Riega la la planta», ¿qué palabra aparece dos veces seguidas? Escríbela una sola vez.','la','Lee cada palabra despacio y toca con el dedo las dos iguales.','«La» se repite sin necesidad. Al quitar una copia queda «Riega la planta».'),
 tarea('Un cartel dice «Guarda en la caja». Quieres que sepan que deben guardar los dados. ¿Cómo lo mejoras?','Guarda los dados en la caja.|Guarda en la caja.|La caja es de cartón.','Busca una frase que diga qué guardar y dónde.','Al añadir «los dados», el pedido ya indica qué guardar y en qué lugar.')])
emojis=[
 ['👩‍🏫','📚','💌'],['🍲','✍️','🌾'],['👦','🏔️','🖼️'],['🌞','⏸️','⚽'],['❓','⚽','❗'],
 ['👧','🦙','🧣'],['👦','💧','🌱'],['👒','👗','📦'],['🥔','🧺','🔎'],
 ['👦','🛠️','🪁'],['🌱','💧','🌿'],['🎒','🔵','🌞'],['🎭','🕙','🏫'],['👋','🌽','✍️'],['🖍️','🐶','📚']]
# Las tres imágenes de cada ficha corresponden a las etiquetas de su lámina.
assert len(data)==len(emojis)
for t,icons in zip(data,emojis):
    t['iconos']=icons
    assert len(t['extras'])==2 and len(t['diagram']['items'])==len(t['steps'])==len(t['iconos'])==3
    assert all(item['hint'] for item in t['extras'])
assert len({q['q'] for t in data for q in [t['quiz']]+t['extras']})==3*len(data)
out=base/'peru/series/c01esc.json'
out.with_suffix('.part').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
out.with_suffix('.part').replace(out)
for t in data:print(t['id'],t['title'],t['iconos'],t['quiz']['options'][t['quiz']['correct']])
