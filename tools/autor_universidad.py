"""Material original para el bloque de comunicación oral, primer grado de primaria."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
base=next(x for x in json.loads((root/'content/colegio/lessons.json').read_text()) if x['id']=='c0108')
src=[s for s in base['sources'] if 'MINEDU' in s['name']]
src.append(dict(name='MINEDU · Comunicación oral de 1.º (PDF, pág. 153, 124 MB)',url='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page=153'))
items=[]
def choice(line,idx,extra=False):
    q,a,b,d,exp,*hint=line.split('|')
    options=[b,d];options.insert(idx,a)
    r=dict(q=q,options=options,correct=idx,explanation=exp)
    assert len(set(options))==3
    if extra:r.update(type='choice',hint=hint[0])
    return r
def block(unit,txt):
    for raw in txt.strip().split('\n\n'):
        i=len(items)+1
        title,intro,s1,s2,problem,steps,answer,research,prompt,quiz,word,choice2,diag=raw.splitlines()
        secs=[dict(zip(['title','text'],s.split('|'),strict=True)) for s in [s1,s2]]
        q,a,h,e=word.split('|')
        extra1=dict(type='word',q=q,answers=a.split('/'),hint=h,explanation=e)
        head,*parts=diag.split('|')
        assert len(parts)==3 and len(steps.split('|'))==3
        diag=dict(title=head,items=[dict(zip(['label','detail'],p.split('~'),strict=True)) for p in parts])
        items.append(dict(id=f'k1co{i:02}',grade=1,subject='Comunicación',competency=base['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Haz una pregunta por vez y espera su respuesta.',quiz=choice(quiz,[1,2,0,1,0,2,0,2,1,2,1,0,1,2][i-1]),extras=[extra1,choice(choice2,[2,1,2,0,2,1,1,0,2,1,0,1,0,0][i-1],True)],diagram=diag,sources=src))
block('Conversamos en confianza',"""
Me presento al grupo
Al llegar a un grupo nuevo, saluda y di cómo te gusta que te llamen. Cuenta algo que te guste hacer para que te conozcan.
Un saludo para empezar|Puedes decir «Buenos días» o usar un saludo de tu familia en tu lengua. Tu nombre y una actividad que disfrutas ayudan a empezar una conversación.
Una puerta al juego|Después de presentarte, haz una invitación que tenga que ver con tu gusto. Deja que la otra persona elija si quiere jugar o contar algo.
Rita llega al salón de una escuela en Puno. Le gusta armar figuras de papel. ¿Cómo podría presentarse e invitar a jugar?
Empieza con un saludo breve para el grupo.|Di el nombre de Rita y qué le gusta hacer con papel.|Invita al grupo a armar una figura sencilla.
«Buenos días. Soy Rita. Me gusta hacer figuras de papel. ¿Armamos un bote?».
Con alguien de tu familia, usa dos muñecos. Presenta a cada uno con un nombre inventado y algo que le guste. Haz que se inviten a jugar.
Inventa un títere peruano que llega a una clase nueva. Ayuda a presentarlo con un saludo, un gusto y una invitación. Usa nombres inventados.
¿Qué frase presenta a una niña y cuenta un gusto suyo?|Soy Ana y me gusta correr.|La pista es larga.|El recreo terminó.|La niña comparte su nombre y el gusto por correr.
Completa «Soy Leo y me ___ bailar» con «gusta» o «llega».|gusta|Leo disfruta bailar.|«Me gusta» sirve para contar una preferencia.
Sol dijo «Me gustan los cuentos». ¿Cómo puede invitar a otro niño a compartir ese gusto?|¿Leemos uno juntos?|La mesa es azul.|Ayer comí zapallo.|La invitación propone disfrutar de un cuento juntos.|Busca algo que puedan hacer entre dos.
Una nueva amiga|Saludo~Buenos días.|Nombre~Me llamo Rita.|Invitación~¿Hacemos un bote?

Una pregunta para aclarar
A veces oyes todas las palabras y todavía te falta una pista. Una buena pregunta ayuda a descubrir qué necesitas saber.
El dato que falta|Si oyes «Trae la caja» y ves dos cajas, ya sabes qué buscar. Falta saber cuál. Puedes decir «¿La caja grande o la pequeña?».
Confirma lo que entendiste|Cuando te respondan, dilo a tu manera. Si escuchas «La pequeña, por favor», puedes contestar «Entonces traigo la pequeña». Así se comprueba el mensaje.
En el aula, Teo dice «Pon la pelota junto al banco». Hay un banco cerca de la puerta y otro junto a la ventana. ¿Cómo averiguas dónde dejarla?
Repite lo que sabes. Teo pide mover la pelota.|Señala con palabras qué te confunde. Hay dos bancos.|Pregunta por la ubicación y espera la respuesta antes de moverla.
«Teo, ¿junto al banco de la puerta o al de la ventana?».
Coloca dos libros distintos sobre una mesa. Pide a otra persona que diga «Dame el libro». Haz una pregunta para descubrir cuál quiere y comprueba si acertaste.
Simula una consigna de aula en la que haya dos objetos del mismo tipo. Pide al niño aclarar la diferencia con una pregunta concreta y luego confirmar el pedido.
Hay dos mochilas y oyes «Trae mi mochila». ¿Qué pregunta aclara cuál llevar?|¿La roja o la verde?|¿A qué hora salimos?|¿Te gusta caminar?|El color permite distinguir las mochilas si una es roja y la otra verde.
Elige «dónde» o «cuándo». Para saber el lugar pregunto «¿___ lo dejo?».|dónde/donde|Buscas un sitio.|«Dónde» pregunta por el lugar. «Cuándo» pregunta por el momento.
Te piden la taza azul y la blanca está al lado. ¿Cómo confirmas el pedido?|Entonces llevo la azul.|¿Qué día es?|Llevaré la blanca.|Confirmar la taza azul conserva el color que se pidió.|Repite el dato que acabas de oír.
¿A qué banco voy?|Dato~Llevo la pelota.|Duda~Hay dos bancos.|Pregunta~¿Puerta o ventana?

Pedimos y respondemos en la feria
En un juego de feria puedes ser quien compra o quien ofrece las frutas. Cada persona habla con un propósito diferente.
Un pedido completo|Piensa en qué necesitas y cuánto quieres. «Dos tunas, por favor» ayuda a saber la fruta y la cantidad. Puedes acompañar el pedido mostrando dos dedos.
Una respuesta que ayuda|Quien atiende puede repetir lo que va a entregar. Si una fruta se acabó, puede decirlo y ofrecer otra. Quien compra decide si acepta la propuesta.
En la feria de juego, Luz pide dos mangos. A Nico solo le queda uno. ¿Cómo puede responder Nico sin cambiar el pedido por su cuenta?
Recuerda el pedido de dos mangos.|Explica que solo queda uno en la canasta.|Pregunta si Luz prefiere llevar uno o elegir otra fruta.
Nico puede decir «Me queda un mango. ¿Quieres uno o prefieres otra fruta?».
Usa dibujos de frutas para armar un puesto. Jueguen a comprar y vender. Cambien de papel y repitan la escena con un pedido distinto.
Representa un puesto de frutas de Piura con mangos y limones. Alterna los papeles de cliente y vendedor. Crea una situación en que falte una fruta y pide una respuesta amable.
¿Qué pedido dice la fruta y la cantidad?|Tres limones, por favor.|Limones, por favor.|Tres, por favor.|«Tres» dice cuántos y «limones» dice qué fruta se pide.
«Quiero cinco peras». ¿Qué palabra dice cuántas? Elige «cinco» o «peras».|cinco|Busca el número.|Cinco indica la cantidad de peras.
Piden papayas y se acabaron. ¿Qué respuesta permite elegir?|Solo hay piñas. ¿Te gustaría una?|Aquí tienes papayas.|Te daré piñas sin preguntar.|La pregunta permite decidir si se quiere otra fruta.|Ofrece una alternativa y pregunta.
Un puesto de frutas|Pedido~Dos mangos, por favor.|Respuesta~Me queda uno.|Opción~¿Te sirve un mango?

Opino y doy una razón
Dos personas pueden elegir juegos distintos. Contar el motivo de tu elección ayuda al grupo a conocer tu idea.
Mi elección|Si te preguntan por el juego que prefieres, puedes nombrarlo y contar qué disfrutas al jugar. La palabra «porque» ayuda a unir tu elección y tu razón.
Un acuerdo posible|Escucha el motivo de la otra persona. Si desean juegos distintos, propón una manera de compartir el tiempo. Pregunta si la propuesta les sirve.
Mía prefiere saltar soga porque le gusta contar saltos. Jano quiere jugar a las escondidas. ¿Qué podría decir Mía para explicar su gusto y proponer un acuerdo?
Nombra el juego que prefiere Mía.|Añade la razón después de «porque».|Propón un turno para cada juego y consulta a Jano.
«Prefiero la soga porque me gusta contar saltos. ¿Jugamos un rato a la soga y luego a las escondidas?».
Pide a dos familiares que elijan entre un cuento y una adivinanza. Repite las razones que oíste y sugiere cómo podrían disfrutar de ambas cosas.
Propón a dos personajes infantiles elegir juegos para el recreo. Invita a expresar una opinión con una razón y plantear un acuerdo sin decidir por ellos.
¿Qué frase explica un motivo?|Elijo dibujar porque disfruto mezclar colores.|Elijo dibujar.|Hay colores en la caja.|Mezclar colores es la razón que se da para elegir el dibujo.
Elige «porque» o «mañana». «Prefiero cantar ___ me alegra».|porque|Vas a decir el motivo.|«Porque» une el gusto con la razón.
Ana quiere pintar y Leo, bailar. ¿Qué propuesta incluye a los dos?|¿Pintamos primero y bailamos después?|Solo vale mi juego.|Hoy nadie elige.|La propuesta reserva un momento para cada actividad.|Busca un plan con ambos juegos.
Un acuerdo para jugar|Elijo~Me gusta la soga.|Explico~Disfruto contar saltos.|Propongo~Luego nos escondemos.
""")
block('Mi voz y mis gestos',"""
¿Pregunto o doy una noticia?
Prueba decir «Llegó el bus» y después «¿Llegó el bus?». Las palabras se parecen. La música de tu voz ayuda a saber para qué hablas.
Escucha la intención|Cuando das una noticia, cuentas algo que ya sabes. Cuando haces una pregunta, esperas que alguien te responda. Escucha cómo cambia la voz en tu familia al hacer una pregunta.
Una sorpresa|Puedes decir «¡Llegó el bus!» con alegría. El rostro y la voz pueden acompañar la emoción. Practica a tu manera y pregunta qué entendieron quienes te escucharon.
Rosa está en el salón y todavía no sabe si empezó la feria. Su hermano acaba de verla abierta. ¿Cómo diría cada uno «Empezó la feria»?
Rosa necesita averiguar algo. Dilo como una pregunta.|El hermano ya vio la feria. Dilo como una noticia.|Repite la noticia con alegría, como si esperaran ese día desde hace mucho.
Rosa pregunta «¿Empezó la feria?». Su hermano responde «Sí, ¡empezó la feria!».
Pide a una persona que diga «Ya está la sopa» unas veces como noticia y otras como pregunta. Adivina su intención y luego intercambien los papeles.
Prepara un juego para que la familia diga una misma frase como pregunta, noticia y sorpresa. Respeta la variedad de pronunciación del hogar. Pide describir lo que se oyó.
Si quieres saber si llegó la profesora, ¿qué dirías?|¿Ya llegó la profesora?|Ya llegó la profesora.|¡Qué alegría verla!|La pregunta permite pedir un dato que aún desconoces.
Elige «pregunta» o «noticia». «¿Hay recreo hoy?» es una ___.|pregunta|Se espera una respuesta.|Alguien quiere saber si habrá recreo.
¿En qué situación contarías una noticia?|Acabas de ver que llegó el pan.|Quieres averiguar si hay pan.|Ignoras cuándo abre la tienda.|Si viste llegar el pan, puedes comunicar ese hecho.|Piensa en algo que ya sabes.
Una feria, tres voces|Pregunto~¿Empezó la feria?|Confirmo~Sí, ya empezó.|Celebro~¡Qué alegría!

Mi voz llega hasta ti
Hablar junto a un compañero y contar algo al fondo del salón piden ajustes distintos. Prueba cuánto se oye tu voz sin forzarla.
Distancia y volumen|Usa una voz suave si la otra persona está cerca. Para que te oiga el grupo, habla con claridad y prueba un poco más de volumen. Si hace mucho ruido, busca un lugar tranquilo.
Pausas para entender|Al terminar una idea, toma aire y haz una pausa breve. Comprueba qué mensaje llegó. Si faltó una parte, repítela con calma o acompáñala con un gesto.
En un ensayo, Joel dice muy rápido «Traigan papel y colores». Desde el fondo solo oyen «papel». ¿Qué puede hacer Joel?
Pide un momento de calma al grupo.|Di «Traigan papel» y haz una pausa corta antes de añadir «y colores».|Pregunta qué dos cosas escucharon y vuelve a decir lo que faltó.
Joel puede hablar un poco más fuerte sin gritar, separar las dos ideas y comprobar si se oyeron papel y colores.
Prueba un mensaje a dos distancias en una habitación tranquila. Pregunta qué palabras se entendieron mejor y ajusta la voz o los gestos.
Da a la familia un mensaje de dos partes para repetir en voz alta. Sugiere probar cerca y lejos sin gritar. Pide que la persona presente diga qué alcanzó a escuchar.
Hablas muy rápido y se juntan las ideas. ¿Qué puedes probar?|Hacer una pausa breve.|Unir aún más las palabras.|Hablar mientras todos hacen ruido.|Una pausa deja tiempo para reconocer cada parte del mensaje.
Completa con «pausa» o «carrera». Entre dos ideas hago una ___.|pausa|Detienes un momento la voz.|La pausa separa las ideas y permite tomar aire.
¿Qué pregunta comprueba si se entendió «Trae lana y papel»?|¿Qué dos cosas vas a traer?|¿Quién ganó la carrera?|¿Cuál es tu color favorito?|Repetir los dos materiales muestra qué partes se entendieron.|Pregunta por los materiales.
Un encargo claro|Primer dato~Traigan papel.|Respiro~Hago una pausa.|Segundo dato~Y colores.

Mis manos también hablan
Un gesto puede mostrar tamaño, dirección o movimiento. Combina una señal con palabras para que tu idea se entienda mejor.
Mostrar lo que dices|Al contar cómo vuela un cóndor, puedes abrir los brazos para mostrar sus alas extendidas. También puedes mover dos dedos o una figura de papel. Elige un gesto que te resulte cómodo.
Comprobar la señal|Una misma señal puede entenderse de varias formas. Si alguien duda, añade palabras o muestra de nuevo el movimiento. Pregunta qué imaginó al verte.
Lili cuenta «El pez era pequeño y saltó fuera del agua». ¿Qué dos movimientos podrían acompañar su relato?
Busca primero la palabra que habla del tamaño. Es «pequeño».|Acerca los dedos para mostrar un espacio pequeño.|Mueve una mano hacia arriba y luego hacia abajo para representar el salto.
Lili puede acercar los dedos al decir «pequeño» y dibujar un salto en el aire al decir «saltó».
Representa con movimientos una ola, un ave y una hoja que cae. Pide a tu familia que adivine cada acción y añade una palabra si hace falta.
Cuenta una escena corta de la costa peruana. Invita a acompañar dos palabras con movimientos cómodos o con un dibujo móvil. Pregunta qué idea transmite cada gesto.
¿Qué gesto acompaña «El ave abrió sus alas»?|Separar los brazos hacia los lados.|Señalar el zapato.|Tapar un cuaderno.|Los brazos abiertos pueden representar las alas extendidas.
Elige «arriba» o «abajo». Para mostrar que un globo sube, muevo la mano hacia ___.|arriba|El globo se eleva.|La dirección de la mano acompaña el ascenso.
Tu gesto tuvo dos interpretaciones. ¿Qué ayuda a aclararlo?|Decir qué representa.|Cambiar de tema.|Guardar el objeto sin explicar.|Las palabras permiten comprobar el sentido de una señal.|Cuenta qué imaginaste al hacerlo.
Un pez que salta|Tamaño~Un pez pequeño.|Movimiento~Sube en el aire.|Final~Vuelve al agua.
""")
block('Escucho y descubro',"""
Adivinanzas con pistas
Una adivinanza esconde una respuesta. Al escucharla, guarda cada pista y prueba qué cosa podría cumplirlas todas.
Junta las pistas|Una pista puede hablar de la forma, el color o el lugar donde está algo. Otra puede decir para qué sirve. Piensa en varias respuestas y vuelve a escuchar.
Explica tu acierto|Cuando tengas una respuesta, di qué palabras te ayudaron. Si algo no encaja, cambia tu idea. Para inventar otra adivinanza, cuenta cómo es un objeto sin nombrarlo.
Escucha «Tengo dientes y no muerdo. Paso por tu pelo y lo dejo ordenado». ¿Es un peine, una cuchara o una pelota?
Recuerda la pista de los dientes. Busca un objeto con puntas en fila.|La segunda pista habla del pelo. Piensa en lo que usas para ordenarlo.|Prueba tu respuesta con las dos pistas. El peine tiene dientes y pasa por el pelo.
Es el peine. Sus puntas se llaman dientes y ayudan a desenredar el pelo.
Elige un objeto de la cocina sin tocarlo. Di dos pistas a tu familia sin revelar el nombre. Pregunta qué pista ayudó más.
Crea una adivinanza oral original y breve sobre una fruta del Perú. Da una pista de su aspecto y otra de su interior. Ofrece tres alternativas y espera la explicación del niño.
«Tengo dos ruedas y pedales. Voy por la ciclovía». ¿Qué soy?|Una bicicleta|Un triciclo|Un bote|Una bicicleta tiene dos ruedas y se mueve al pedalear. El triciclo tiene tres.
«Abro mis alas y vuelo». ¿Es un «ave» o una «mesa»?|ave|Busca quién tiene alas.|Un ave tiene alas y muchas aves pueden volar.
¿Qué pista ayuda a distinguir un plátano de una pelota amarilla?|Tiene cáscara que puedes pelar.|Es amarillo.|Cabe en una mano.|La cáscara que se pela permite reconocer la fruta.|El color puede ser igual en ambos.
Pistas del peine|Cómo es~Tiene dientes.|Dónde pasa~Por el pelo.|Para qué~Lo desenreda.

Sigo dos indicaciones
Para seguir un mensaje con dos acciones, busca primero qué harás y luego en qué orden. Puedes decirlo en voz baja antes de empezar.
Escucha las acciones|Cuando alguien dice «Toma la hoja y dóblala», aparecen dos acciones. «Toma» te indica cómo empezar. «Dóblala» dice qué hacer después con esa misma hoja.
Revisa el orden|Las palabras «primero», «luego» y «al final» ayudan a organizar lo que vas a hacer. Si te falta una parte, pide que te repitan ese paso antes de empezar.
En una clase de dibujo oyes «Primero dibuja un sol. Luego pon una nube debajo del sol». ¿Qué haces y dónde irá la nube?
Nombra los dos dibujos del mensaje. Son un sol y una nube.|Dibuja el sol primero para saber dónde queda la parte de abajo.|Coloca la nube debajo del sol. Repite el pedido y revisa tu dibujo.
Primero dibujo un sol y después una nube más abajo que el sol.
Pide a una persona que dé dos pasos para ordenar una mesa con útiles. Cumple la consigna y luego dicta tú dos indicaciones para que esa persona las siga.
Propón una consigna oral con dos acciones seguras de dibujo, una palabra de orden y una ubicación. Pide repetirla antes de dibujar. Permite comprobar cada paso.
«Primero abre la caja. Luego guarda la cinta». ¿Qué haces al inicio?|Abro la caja.|Guardo la cinta.|Cierro la caja.|La palabra «primero» acompaña la acción de abrir.
«Primero pinta. Luego recorta». ¿Qué haces al final? Elige «pintar» o «recortar».|recortar|Escucha la parte que empieza con «luego».|Recortar ocurre después de pintar.
«Dibuja una casa y un árbol a su lado». ¿Dónde va el árbol?|Junto a la casa|Dentro de la casa|En el techo|«A su lado» significa junto a la casa.|Recuerda la frase que indica el lugar.
Dos pasos para dibujar|Primero~Dibujo el sol.|Después~Dibujo una nube.|Reviso~La nube va debajo.

El recado que viaja
Un recado lleva una idea de una persona a otra. Escucha para quién es, qué debe saber y cuándo o dónde ocurrirá.
Guarda los datos|Imagina que guardas el mensaje en tres bolsillos. En uno va la persona, en otro lo que ocurre y en el último el momento o lugar. Repite el recado antes de transmitirlo.
Cuenta con tus palabras|Puedes usar palabras propias si conservas los datos. Si olvidas algo, pregunta en vez de inventarlo. Al entregar el recado, comprueba que la otra persona recibió la idea.
La profesora dice «Avisa a Beto que hoy ensayamos la danza en el patio después del recreo». ¿Qué le dirás?
Identifica a quien recibe el mensaje. Es Beto.|Guarda la actividad y el lugar. El ensayo de danza será en el patio.|Recuerda el momento exacto. Es hoy después del recreo.
«Beto, la profesora dice que hoy, después del recreo, ensayamos la danza en el patio».
Jueguen a pasar un recado inventado entre tres personas o muñecos. Al final comparen qué datos llegaron iguales y cuáles cambiaron.
Inventa un recado escolar con un destinatario ficticio, actividad, lugar y momento. Pide transmitirlo con palabras propias y revisa si se conservó cada dato.
«Dile a Susi que hoy jugamos en el patio». ¿Para quién es el recado?|Susi|Todo el barrio|La directora|«Dile a Susi» señala a quién debe llegar el mensaje.
«Mañana nos reunimos en el aula». Completa con «hoy» o «mañana». Nos reunimos ___.|mañana|Busca el momento mencionado.|El mensaje sitúa la reunión el día siguiente.
Olvidas dónde es el ensayo. ¿Qué puedes hacer?|Preguntar por el lugar.|Inventar otra cancha.|Cambiar la hora.|Pedir el lugar conserva el sentido del recado.|Recupera el dato que falta.
Aviso de danza|Para quién~Para Beto.|Dónde~En el patio.|Cuándo~Tras el recreo.
""")
block('Historias y presentaciones',"""
Cuento algo que me pasó
Un paseo, un juego o una pequeña sorpresa pueden convertirse en un relato. Ayuda a quien escucha a imaginar qué ocurrió desde el comienzo hasta el final.
Pon la escena|Empieza diciendo quién estaba y dónde ocurrió. Una frase como «Ayer fui con mi tía al parque de Tacna» permite imaginar el lugar y las personas.
Une los momentos|Usa «después» para contar un cambio y «al final» para cerrar la historia. Añade cómo te sentiste para compartir algo más que las acciones.
Imagina que fuiste con tu tía a una playa de Paracas. Viste un pelícano, abrió las alas y voló sobre el mar. ¿Cómo contarías la sorpresa a tus amigos?
Presenta a las personas y el lugar. «Fui con mi tía a una playa de Paracas».|Cuenta lo que llamó tu atención. «Vimos un pelícano. Después abrió sus alas».|Cierra diciendo qué hizo el ave y qué sentiste al verla volar.
«Fui con mi tía a una playa de Paracas. Vimos un pelícano. Después abrió sus grandes alas. Al final voló sobre el mar. ¡Me quedé con la boca abierta!».
Haz tres dibujos sobre un día divertido. Cuéntalo en el orden de los dibujos y pide a alguien que señale el momento que más le gustó.
Presenta tres momentos desordenados de un paseo imaginario por un parque peruano. Pide contarlos oralmente y sugerir una emoción para el cierre.
¿Qué frase presenta a los personajes y el lugar?|Eva y Luis llegaron al río.|Al final volvieron.|Después apareció una nube.|La primera escena dice quiénes llegaron y adónde fueron.
Para cerrar un relato elige «inicio» o «final». «Al ___, volvimos a casa».|final|Ya termina la historia.|«Al final» anuncia el cierre.
¿Cuál es un buen orden para contar cómo hiciste un dibujo?|Tomé papel, dibujé y mostré mi dibujo.|Mostré el dibujo antes de hacerlo.|Guardé mi dibujo antes de empezar.|El papel permite dibujar y el dibujo terminado se puede mostrar.|Piensa qué necesitas tener antes de mostrar el resultado.
Un día en Paracas|Comienzo~Fuimos a la playa.|Sorpresa~El ave abrió las alas.|Final~Voló sobre el mar.

Explico una acción que escuché
En un cuento, una acción puede explicar otra. Si escuchas dos hechos seguidos, piensa qué relación tienen y qué pistas dejó quien narra.
Una causa y su efecto|La causa ayuda a explicar lo que ocurrió. El efecto es lo que pasó como resultado. Si cayó lluvia sobre la tierra seca, el suelo se mojó.
La pista que me ayuda|Vuelve a escuchar lo que sucedió antes. Prueba una explicación usando «porque» y comprueba si las palabras del relato la apoyan.
Escucha «En Iquitos, Mara dejó su dibujo de papel en el patio. Empezó a llover y lo llevó bajo techo». ¿Por qué pudo recogerlo?
Recuerda dónde estaba el papel. Estaba al aire libre.|Busca qué cambió. Comenzó la lluvia y el dibujo podía mojarse.|Piensa qué consigue Mara al llevarlo bajo techo. El agua deja de caer sobre el papel.
Es probable que Mara quisiera cuidar su dibujo porque empezó a llover. La lluvia y el techo son las pistas.
Cuenta un pequeño hecho de casa, como cerrar una ventana al sentir frío. Pide a tu familia que descubra el motivo y diga qué pista usó.
Crea una historia de tres frases con una causa fácil de descubrir en la vida escolar. Pregunta qué ocurrió, por qué pudo pasar y qué palabra apoya esa idea.
«La lámpara se apagó. Ada abrió la cortina y entró luz». ¿Qué buscaba probablemente Ada?|Ver mejor|Escuchar música|Guardar sus zapatos|La lámpara apagada y la luz de la ventana apoyan la idea de ver mejor.
Completa con «sol» o «lluvia». «Abrí el paraguas cuando empezó la ___».|lluvia|Piensa en gotas que caen.|El paraguas protege de las gotas de lluvia.
«Tito oyó el timbre del recreo y salió al patio». ¿Qué señal escuchó?|El timbre|Una canción|Un silbido|El relato menciona de forma directa el timbre del recreo.|Busca el sonido nombrado.
El dibujo de Mara|Lugar~Patio sin techo.|Cambio~Llegó la lluvia.|Acción~Papel bajo techo.

Muestro y explico un objeto
Una exposición corta puede empezar con algo que tienes cerca. Elige un objeto y prepara tres ideas para que tus compañeros lo conozcan.
Presenta y describe|Di el nombre del objeto y muestra una característica que los demás puedan observar. Puedes usar un dibujo si el objeto no está contigo.
Cuenta para qué sirve|Explica su uso con un ejemplo. Al terminar, pregunta si alguien quiere saber algo más. Si desconoces una respuesta, puedes decir que la averiguarás.
Vale quiere mostrar un chullo tejido. Tiene orejeras y sirve para abrigarse. ¿Cómo puede presentar esas ideas al salón?
Nombra el objeto al mostrarlo o señalar su dibujo.|Señala las dos partes que bajan hacia las orejas. Son las orejeras.|Explica cuándo se usa y deja espacio para una pregunta.
«Este es un chullo. Tiene dos orejeras. Cuando hace frío, me abriga la cabeza y las orejas. ¿Qué quieren saber?».
Elige un objeto conocido de casa y ensaya una presentación con tres dibujos. Pide a una persona que nombre la característica que recuerda.
Ayuda a preparar una exposición de tres frases sobre un objeto cotidiano peruano. Pide nombre, detalle visible y uso. Propón una pregunta del público sin pedir fotografías.
¿Qué frase explica para qué sirve un sombrero?|Me protege del sol.|Tiene una cinta roja.|Está sobre la silla.|Proteger del sol es un uso. La cinta describe su aspecto y la silla indica su ubicación.
Elige «orejeras» o «ruedas». El chullo cubre las orejas con sus ___.|orejeras|La palabra recuerda a «orejas».|Las orejeras son las partes del gorro que cubren las orejas.
Alguien pregunta quién tejió el chullo y no lo sabes. ¿Qué puedes responder?|Todavía no lo sé. Puedo averiguarlo.|Inventaré un nombre.|Lo tejió cualquier persona.|Reconocer lo que se desconoce evita dar un dato inventado.|Puedes buscar la respuesta después.
Mi chullo|Nombre~Chullo tejido.|Detalle~Dos orejeras.|Uso~Me protege del frío.

¿Para qué me lo cuentan?
Una persona puede hablar para invitar, avisar o enseñar a hacer algo. Escucha el mensaje completo y piensa qué quiere que sepas o hagas.
Tema y propósito|El tema es aquello de lo que se habla. El propósito es lo que se busca al decirlo. Dos mensajes sobre una carrera pueden tener fines distintos.
Palabras que orientan|«Ven con nosotros» suele invitar. «La hora cambió» avisa de una novedad. «Primero corta y luego pega» enseña pasos. Usa las pistas de todo el mensaje.
Escucha dos mensajes. «¡Ven a la carrera del colegio!». «La carrera del colegio ahora empieza a las diez». ¿Hablan de lo mismo? ¿Qué busca cada uno?
Localiza las palabras que se repiten. Los dos hablan de la carrera del colegio.|En el primero, «ven» anima a participar.|En el segundo, «ahora» y «a las diez» comunican un cambio de horario.
Los dos mensajes tratan de la carrera del colegio. El primero invita a ir y el segundo avisa la nueva hora.
Con alguien de casa, inventa dos mensajes sobre un juego. Uno debe invitar a jugar y el otro explicar un paso. Pide que reconozcan cuál es cuál.
Crea dos mensajes breves sobre una actividad escolar en Perú. Mantén el mismo tema y cambia la intención entre invitar, avisar o enseñar. Pide señalar la pista de cada uno.
«¡Ven a jugar en el recreo!». ¿Qué quiere quien habla?|Invitar a jugar|Cambiar el horario|Explicar las reglas|La palabra «ven» anima a la otra persona a participar.
Completa con «aviso» o «cuento». «Mañana cambia la hora de entrada» es un ___.|aviso|Se comunica una novedad.|El mensaje informa un cambio de hora.
¿Qué mensaje explica cómo hacer algo?|Primero dobla la hoja y luego abre las puntas.|La hoja es blanca.|¿Tienes papel?|La frase enseña dos acciones que se hacen en orden.|Escucha si aparecen pasos.
La carrera|Tema~Una carrera escolar.|Invitación~¡Ven a la carrera!|Aviso~Ahora abre a las diez.
""")
icons=[
['👋','👧','⛵'],['⚽','🤔','🪟'],['🥭','🧺','🤲'],['🪢','🔢','🙈'],
['❓','✅','🎉'],['📄','🌬️','🖍️'],['🐟','⬆️','💧'],['🦷','💇','🪮'],
['☀️','☁️','⬇️'],['👦','🏫','⏳'],['🏖️','🪽','🌊'],['🏡','🌧️','📄'],
['🧶','👂','❄️'],['🏃','👋','🕙']]
assert len(items)==14
for row,im in zip(items,icons):
    row['iconos']=im
    assert len(im)==3 and all(im)
    assert row['grade']==1 and row['subject']=='Comunicación' and row['competency']=='Se comunica oralmente en su lengua materna'
    assert len(row['diagram']['items'])==len(row['steps'])==3
    assert len(row['sections'])==len(row['extras'])==2
    assert all(a in row['extras'][0]['q'].lower() for a in row['extras'][0]['answers'][:1])
assert len(set(v['title'] for v in items))==len(items)==len(set(v['id'] for v in items))
p=root/'content/peru/series/c01oral.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print('Listas',len(items),'fichas de oralidad con',len(items)*3,'ejercicios y',len(items)*3,'pictogramas.')
