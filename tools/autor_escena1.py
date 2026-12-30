from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
school=json.loads((root/'content/colegio/lessons.json').read_text())
bases={n:next(x for x in school if x['id']==k) for n,k in [('5','c0123'),('6','c0116')]}
def sources(key):
    num=key[0]
    refs=[v for v in bases[num]['sources'] if v['name'].startswith('MINEDU')]
    pg=136 if num=='5' else 142
    refs.append(dict(name=f'MINEDU · Desempeños de 1.º (PDF, pág. {pg}, 124 MB)',url=f'https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page={pg}'))
    names={'t':'El teatro en el Perú','d':'La danza en el Perú','m':'Música en el Perú','a':'Mes de la Cultura Afroperuana','i':'música e interculturalidad'}
    for k in key[1:]:refs.append(next(v for r in school for v in r['sources'] if names[k] in v['name']))
    return refs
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
        hdr,intro,s1,s2,problem,steps,answer,research,prompt,quiz,word,choice2,diag=raw.splitlines()
        comp,title,icons=hdr.split('|')
        secs=[dict(zip(['title','text'],s.split('|'),strict=True)) for s in [s1,s2]]
        q,a,h,e=word.split('|')
        extra1=dict(type='word',q=q,answers=a.split('/'),hint=h,explanation=e)
        head,*parts=diag.split('|')
        assert len(parts)==3 and len(steps.split('|'))==3 and len(icons.split())==3
        diag=dict(title=head,items=[dict(zip(['label','detail'],p.split('~'),strict=True)) for p in parts])
        items.append(dict(id=f'g01are{i:02}',grade=1,subject='Arte y Cultura',competency=bases[comp[0]]['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Usa una propuesta original, suave y adaptable a una posición sentada. Espera la respuesta y valora su propia idea.',quiz=choice(quiz,[2,1,0,2,0,1,1,2,0,1,2,0,2,0,1][i-1]),extras=[extra1,choice(choice2,[1,2,2,0,1,2,0,1,1,0,1,2,0,2,0][i-1],True)],diagram=diag,iconos=icons.split(),sources=sources(comp)))
block('Mi cuerpo cuenta historias',"""
6d|Una semilla que despierta|🌱 🙌 🌻
Una pequeña danza puede mostrar cómo una semilla se convierte en una planta. Prueba el movimiento con las manos sobre tus rodillas.
De pequeño a grande|Junta los dedos con suavidad para representar una semilla. Luego separa las manos y abre los dedos como hojas. El tamaño del gesto ayuda a contar el cambio.
Elijo cómo crecer|Una planta imaginaria puede abrirse despacio o de golpe. Elige una velocidad cómoda. También puedes mover una sola mano o una figura de papel.
Nora quiere mostrar una flor que se abre lentamente. ¿Cómo puede hacerlo sin levantarse de su silla?
Empieza con los dedos juntos como un botón de flor.|Abre poco a poco los dedos, dejando espacio entre ellos.|Mantén la mano abierta un instante para mostrar la flor.
Una apertura lenta desde una forma pequeña hasta otra amplia puede representar el crecimiento de la flor.
Inventa una flor que se abre de dos maneras. Pregunta qué cambio observó alguien de tu familia y cuál imaginó más lento.
Propón representar una semilla que crece mediante manos o una figura. Pide escoger cómo cambia el tamaño y la velocidad.
¿Qué gesto muestra una flor que se abre?|Separar los dedos poco a poco.|Mantener las manos inmóviles.|Esconder el dibujo todo el tiempo.|La separación gradual muestra cómo crece la forma de la flor.
Elige «lento» o «rápido». Un gesto que se hace despacio es ___.|lento|Se toma su tiempo.|Lento quiere decir que avanza con poca velocidad.
¿Cómo puedes crear la danza sin ponerte de pie?|Mover las manos al estar sentado.|Tener que saltar alto.|Salir corriendo de la habitación.|Las manos pueden contar una transformación completa.|Piensa en una parte del cuerpo que puedas mover cómodamente.
De semilla a flor|Inicio~Dedos juntos.|Crece~Se abren las manos.|Final~Flor abierta.

6d|El espejo de los gestos|🪞 👋 🤝
En el juego del espejo una persona inventa un gesto y la otra intenta seguirlo como su reflejo. La atención y la calma ayudan a crear en pareja.
Un guía y un reflejo|Colóquense frente a frente con espacio suficiente. El guía mueve una mano despacio. La otra persona sigue el movimiento como si fuera un espejo, cada una desde su sitio.
Cambiar de papel|Acuerden una señal para detenerse y cambiar de guía. Pueden jugar sentados y usar movimientos pequeños. Elijan gestos que ambos puedan hacer con comodidad.
Tito mueve las manos tan rápido que Luz pierde el gesto. ¿Qué cambio les ayudaría a moverse juntos?
Hagan una pausa y elijan un movimiento sencillo.|Tito puede subir una mano lentamente mientras Luz sigue el gesto.|Cambien de guía con la señal acordada y prueben de nuevo.
Moverse lentamente y cambiar de papel permite que ambos puedan guiar y seguir la secuencia.
Juega al espejo con una persona de confianza. Elijan tres gestos pequeños y comenten qué ayudó a seguirlos.
Organiza un juego de espejo con un adulto y un niño. Sugiere dos gestos sencillos y una señal para cambiar de guía.
¿Qué hace quien representa el reflejo?|Sigue el gesto del guía.|Inventa otra actividad a escondidas.|Da la espalda al movimiento.|El reflejo intenta reproducir lo que observa en la otra persona.
Elige «guía» o «mesa». Quien propone el movimiento es el ___.|guía/guia|Es la persona que inicia el gesto.|El guía muestra la acción que seguirá el reflejo.
¿Qué facilita cambiar de papel juntos?|Una señal acordada.|Una señal secreta que nadie conoce.|Aumentar la velocidad sin avisar.|Conocer la señal permite detener el movimiento y cambiar de rol a la vez.|Pónganse de acuerdo antes de empezar.
Dos personas, un gesto|Reflejo~Sigo lo que veo.|Guía~Propongo un saludo.|Cambio~Ahora guías tú.

5d|Observo una danza en grupo|👣 👥 ⭕
Al mirar una danza puedes seguir el camino de los pies, las manos o los cuerpos. Los grupos a veces forman filas, parejas o rondas.
Veo una forma|Imagina a seis personas bailando en una plaza de Ayacucho. Primero forman dos filas y luego una ronda. Puedes representar sus posiciones con dibujos o con tus dedos.
Digo qué me llamó la atención|Elige un cambio que recuerdes y explica qué te hizo sentir. Otra persona puede notar algo diferente en la misma presentación. Escucha también su idea.
Al inicio de una danza, las personas forman una fila. Al final rodean un espacio vacío y se miran hacia el centro. ¿Qué cambió?
Describe el comienzo. Las personas estaban una detrás de otra.|Observa el final. Ahora rodean un espacio común.|Nombra las dos formas y comenta cuál llamó más tu atención.
El grupo pasó de una fila a una ronda. El cambio se ve en la posición de las personas.
Pide que alguien te cuente una danza que haya visto en el Perú. Dibuja una forma que hizo el grupo y di qué pista te ayudó.
Describe una danza imaginaria en una plaza peruana con dos formas grupales. Pide comparar las posiciones y expresar una impresión personal.
¿Qué forma hacen varias personas al rodear un centro en círculo?|Ronda|Fila recta|Una sola pareja aislada|La ronda reúne a las personas alrededor de un centro.
Elige «fila» o «caja». Una persona detrás de otra forma una ___.|fila|Piensa en la posición al esperar el turno.|En la fila se sigue una misma dirección.
¿Cuál comentario explica un gusto con una pista de la danza?|Me gustó la ronda porque todos se miraban.|La plaza tiene árboles.|Mi cuaderno está en casa.|El comentario recoge un detalle del baile y explica por qué gustó.|Busca una opinión con una razón.
El grupo se organiza|Pasos~Cambian de lugar.|Grupo~Forman una fila.|Ronda~Rodean el centro.
""")
block('Títeres y teatro',"""
6t|Un títere con una media|🧦 👀 💬
Una media limpia puede convertirse en un personaje de teatro. Tu mano le da movimiento y tu imaginación le da un nombre.
Doy vida al personaje|Con ayuda, coloca una media limpia y holgada sobre una mano. Mueve los dedos suavemente para simular la boca. También puedes usar tu mano descubierta como títere.
Una acción que se entiende|Haz que el personaje mire un dibujo inclinando un poco la mano hacia él. Puedes usar tu voz normal o dejar que el títere cuente algo solo con movimientos.
El títere de Susi se llama Coco y quiere encontrar su sombrero. ¿Cómo muestra que está buscando algo?
Presenta a Coco con un pequeño saludo de la mano.|Haz que mire despacio hacia un lado y hacia el otro.|Al encontrar el sombrero dibujado, acerca el títere a la imagen y detén el movimiento.
Los giros de Coco y su pausa frente al sombrero muestran la búsqueda y el hallazgo.
Haz un títere con la mano o una media cómoda. Inventa un nombre y representa cómo encuentra un objeto sin pegar piezas pequeñas.
Crea un personaje de títere con una mano o una media limpia. Pide representar una búsqueda mediante dos gestos y un final breve.
¿Qué hace que la media se mueva como un personaje?|Los movimientos de la mano.|El color de la pared.|El nombre escrito en una caja.|La mano dirige los giros y movimientos del títere.
Elige «títere» o «mesa». Un personaje que muevo con la mano puede ser un ___.|títere/titere|Coco es uno de estos personajes.|Un títere se mueve con ayuda de quien lo anima.
¿Cómo muestra Coco que encontró el sombrero?|Se acerca al dibujo y lo mira.|Continúa buscando sin cambiar nada.|Oculta el dibujo desde el inicio.|La pausa junto al sombrero señala el final de la búsqueda.|El público necesita ver qué encontró.
La búsqueda de Coco|Personaje~Media en la mano.|Búsqueda~Mira a ambos lados.|Hallazgo~¡Mi sombrero!

6t|Mimo con una caja invisible|📦 🤲 😮
El mimo cuenta acciones con gestos y posturas. Puedes imaginar una caja que nadie ve y mostrar cómo es con tus manos.
Una forma invisible|Imagina los bordes de una caja entre tus manos. Si están muy separadas, parece grande. Conserva esa distancia al mover la caja imaginaria de un lugar a otro.
Un peso inventado|Para que la caja parezca pesada, mueve las manos despacio y representa esfuerzo con el rostro. Hazlo sin cargar nada y mantén una postura cómoda.
Leo quiere que su caja invisible parezca grande y pesada. ¿Qué señales puede combinar?
Separa las manos a una distancia cómoda para indicar tamaño.|Imagina que sostienes los dos lados de la caja.|Mueve las manos lentamente y acompaña el gesto con una expresión de esfuerzo.
Las manos separadas sugieren una caja grande. El movimiento lento puede sugerir peso sin cargar ningún objeto real.
Representa una caja pequeña y liviana y luego una grande y pesada. Pregunta qué diferencia notaron, sin utilizar objetos reales.
Propón un mimo de dos cajas imaginarias de tamaños distintos. Pide elegir señales de tamaño y peso sin cargar objetos.
¿Qué ayuda a mostrar el ancho de una caja invisible?|La separación entre las manos.|El nombre del actor.|El color de la camiseta.|La distancia entre las manos representa los dos lados imaginarios.
Elige «mimo» o «canto». Representar una acción sin palabras y con gestos es hacer ___.|mimo|El cuerpo cuenta la acción.|El mimo permite comunicar algo mediante el movimiento.
¿Cómo simulas una carga pesada de forma segura?|Muevo despacio una caja imaginaria.|Levanto un mueble.|Busco una caja pesada de verdad.|El teatro permite sugerir el esfuerzo mediante gestos sin sostener una carga real.|La caja solo existe en tu imaginación.
Una caja invisible|Imagino~Una caja grande.|Manos~Marco sus bordes.|Expresión~Parece pesada.

6t|Un cuento en tres escenas|🐕 ⚽ 🌳
Una escena muestra una parte de una historia. Puedes inventar un pequeño teatro con un personaje, un problema y una solución.
Presento el reto|Elige quién aparece y qué quiere hacer. En una escena imaginaria, un perrito quiere jugar en el parque de su barrio. Su pelota rueda detrás de un árbol.
Muestro cómo termina|En la escena final el personaje intenta algo que resuelve el problema. Un títere o un dibujo que se mueve sobre la mesa puede representar cada acción.
Hay tres escenas mezcladas. El perro encuentra la pelota, el perro juega con ella y la pelota se pierde detrás de un árbol. ¿Cómo las presentarías?
Empieza mostrando al perro mientras juega.|Mueve la pelota de papel detrás del dibujo de un árbol.|Haz que el perro se acerque al árbol, encuentre la pelota y vuelva a jugar.
El perro juega, la pelota se pierde y el perro la encuentra. Cada escena ayuda a entender la siguiente.
Dibuja tres tarjetas para una historia nueva con un animal inventado. Muévelas sobre una mesa y explica cómo resuelve su problema.
Inventa una historia teatral breve con un animal del Perú y un objeto perdido. Pide idear el final y escoger un gesto para cada escena.
¿Qué hecho crea el problema de la historia?|La pelota se pierde.|El personaje tiene cuatro patas.|El parque tiene un banco.|La pérdida de la pelota hace que el perro necesite buscarla.
Elige «escena» o «pintura». Cada parte representada del cuento puede ser una ___.|escena|Piensa en los momentos del teatro.|Una escena presenta una parte de la acción.
¿Qué final resuelve el problema?|El perro recupera la pelota.|La pelota sigue perdida.|El perro apenas empieza a buscar.|Al recuperarla puede volver a jugar.|Recuerda qué quería encontrar.
Teatro del parque|Personaje~Un perrito juega.|Problema~Pierde la pelota.|Final~La halla tras el árbol.

5t|El público descubre emociones|🎭 😊 👏
Quien observa una obra puede descubrir cómo se siente un personaje. Los gestos y las acciones son pistas para explicar una interpretación.
Veo y pienso|Una sonrisa puede sugerir alegría. Fíjate también en lo que le ocurre al personaje. Un mismo gesto puede expresar cosas distintas según la historia.
Un comentario respetuoso|Al terminar la obra, cuenta qué observaste y por qué te llamó la atención. Puedes empezar con «Me pareció que…» y añadir una pista de la escena.
Una niña encuentra su dibujo perdido. Sonríe y lo acerca a su pecho. ¿Qué emoción podría representar?
Recuerda el cambio. Recuperó un dibujo que había perdido.|Observa la sonrisa y el modo de abrazar el dibujo.|Propón una emoción que encaje con esas dos pistas.
Podría sentir alegría o alivio al recuperar su dibujo. La sonrisa y el abrazo ayudan a explicar esa interpretación.
Mira una escena breve inventada por alguien de casa. Comenta una emoción posible y señala el gesto que te dio la pista. Pregunta qué quería expresar.
Presenta una breve escena original de teatro y pide interpretar una emoción con una pista visible. Acepta respuestas distintas si se justifican.
¿Qué pista del caso sugiere alegría?|La niña sonríe al hallar su dibujo.|El papel es rectangular.|La mesa tiene patas.|La sonrisa aparece al recuperar algo que quería encontrar.
Elige «gesto» o «silla». Una sonrisa es un ___.|gesto|Se hace con el rostro.|El gesto puede acompañar una emoción.
¿Qué comentario explica mejor una impresión del público?|Parecía feliz porque abrazó el dibujo.|Había papel.|Estaba en un salón.|La frase conecta la emoción con una acción de la escena.|Busca una pista unida a la emoción.
Una escena feliz|Obra~Recupera su dibujo.|Pista~Sonríe y lo abraza.|Público~Comenta lo que vio.
""")
block('Escucho y creo con sonidos',"""
5m|Un paisaje que se escucha|🌊 🐦 🚶
Un lugar se puede reconocer por los sonidos que lo rodean. A todos los sonidos que escuchamos en una escena los llamamos paisaje sonoro.
Escucho por partes|Imagina una mañana en la costa del Perú. Se oye el agua de las olas, un ave y unos pasos por el muelle. Al prestar atención a cada sonido puedes imaginar qué lo produce.
Un lugar posible|Junta las pistas y di qué lugar imaginas. Algunos sonidos aparecen en muchos sitios. Una combinación de pistas puede ofrecer más información que un sonido aislado.
Rosa oye olas que llegan a la arena, aves y pasos. ¿Qué paisaje podría representar y qué pista ayuda más?
Identifica los tres sonidos que se mencionan.|Los pasos y las aves también pueden oírse en un parque.|Las olas sobre la arena ayudan a imaginar una playa.
Podría ser una playa. El sonido de las olas junto a las otras pistas apoya esa idea.
Desde un lugar seguro, escucha unos momentos con un adulto. Dibuja dos cosas que creas que producen sonidos. También puedes imaginar las pistas a partir de una imagen.
Describe dos paisajes sonoros peruanos con palabras. Pide elegir una pista de cada lugar y explicar qué podría producirla.
¿Qué pista del relato sugiere una playa?|Las olas sobre la arena|Una puerta del aula|Una página que se dobla|Las olas sobre la arena son frecuentes en una playa.
Elige «aves» o «mesas». Un trino puede venir de las ___.|aves|Piensa en un pájaro.|Muchas aves producen trinos.
¿Qué ayuda a identificar un paisaje sonoro?|Juntar varias pistas del lugar.|Contar solo los colores.|Elegir sin escuchar las pistas.|Los sonidos juntos ayudan a imaginar el entorno.|Piensa en las olas y las aves.
La playa suena|Mar~Llegan las olas.|Ave~Se oye un llamado.|Muelle~Pasan personas.

6m|El pulso de mis manos|🫶 👆 🕓
Un pulso es una serie de marcas que llegan a intervalos regulares. Puedes imaginar un reloj y señalar cada paso con un dedo.
Una distancia en el tiempo|Toca suavemente tu rodilla con un dedo. Intenta dejar una espera parecida entre un toque y otro. También puedes indicar el pulso abriendo la mano sin producir sonido.
En pareja|Pide a alguien que marque un pulso tranquilo con la mano. Acompaña cada señal con un pequeño gesto. Si se separan, deténganse y comiencen de nuevo más despacio.
Sara hace cuatro señales. Las dos primeras están muy juntas y luego espera mucho para hacer las otras. ¿Cómo puede marcar un pulso regular?
Elige una velocidad que resulte cómoda.|Haz una señal suave y deja una espera breve.|Repite con esperas parecidas. Pide a alguien que siga cada señal con la mano.
Sara puede espaciar las señales de forma pareja para mantener un pulso regular.
Con alguien de confianza, marca cuatro pulsos suaves sobre tus rodillas. Después repite el juego con cuatro gestos silenciosos. Comparen si pudieron seguirse.
Guía cuatro marcas de pulso regular sin melodía. Pide probar también una señal visual y comparar si los intervalos fueron parecidos.
¿Qué característica tiene un pulso regular?|Las esperas son parecidas.|Cada espera cambia mucho.|Todos los gestos ocurren a la vez.|La distancia en el tiempo entre los pulsos se mantiene parecida.
Completa con «pulso» o «dibujo». Una serie de marcas regulares puede formar un ___.|pulso|Imagina los pasos del reloj.|Un pulso regular mantiene una separación parecida.
¿Cómo puedes marcarlo sin hacer ruido?|Abriendo la mano a intervalos parecidos.|Gritando cada vez.|Golpeando fuerte una mesa.|Un gesto visible permite seguir el pulso en silencio.|Usa un movimiento que se vea.
Un pulso tranquilo|Preparo~Manos cómodas.|Marco~Toques suaves.|Mantengo~Esperas parecidas.

6m|Sonidos suaves y pausas|🌧️ 🤲 🤫
En una escena sonora también cuentan los momentos de silencio. Puedes crear una lluvia de mentira alternando sonidos suaves y pausas.
La intensidad|Un sonido puede ser más suave o más fuerte que otro. Frota las palmas con cuidado y después toca tus rodillas con las yemas de los dedos. Compara lo que escuchas sin subir mucho el volumen.
Un descanso en la escena|Una pausa es un momento en que dejamos de producir el sonido. Puedes usarla para mostrar que terminó la lluvia y dar tiempo al público para imaginar lo que sigue.
Un grupo quiere representar una lluvia que va terminando. ¿Cómo podría hacerlo usando solo las manos?
Empieza con toques suaves de los dedos sobre las rodillas.|Haz los toques cada vez más suaves como si quedaran pocas gotas.|Deja las manos quietas un instante para indicar que paró la lluvia.
Los toques se van apagando y una pausa representa el final de la lluvia.
Prueba una lluvia de manos muy suave y otra sin sonido, moviendo los dedos. Pide a otra persona que identifique cuándo terminó cada una.
Invita a crear una breve lluvia con dedos y pausas a volumen cómodo. Pregunta qué efecto produce el silencio final. No uses melodías.
¿Qué indica una pausa en el juego de lluvia?|Que dejamos de hacer los toques un momento.|Que todos deben gritar.|Que los toques se vuelven más fuertes.|La pausa permite percibir el momento en que cesan los sonidos.
Elige «suave» o «fuerte». Un toque que apenas se oye es ___.|suave|Su volumen es bajo.|Un sonido de poca intensidad es suave.
¿Qué cambio sugiere que la lluvia termina?|Los toques se apagan poco a poco.|Los toques aumentan sin parar.|El volumen se mantiene siempre igual.|Una disminución seguida de silencio sugiere el final de la lluvia.|Piensa en las últimas gotas.
Lluvia de manos|Escena~Caen gotas.|Manos~Toques más suaves.|Pausa~Dejó de llover.

5ma|El cajón peruano|📦 👐 👂
El cajón peruano es un instrumento de percusión con una historia ligada a la cultura afroperuana. Su cuerpo de madera tiene forma de caja.
Observo cómo se toca|Quien toca el cajón suele sentarse sobre el instrumento y usar las manos sobre su cara delantera. Fíjate en sus movimientos y en los lugares que toca. Para observar basta una imagen o una presentación.
Escucho diferencias|Un mismo cajón puede dar sonidos distintos según cómo y dónde se toque. Puedes describirlos con palabras propias, por ejemplo un sonido profundo y otro más seco.
En una presentación, Inés reconoce una caja de madera. La persona que toca usa las manos sobre la parte delantera y produce sonidos diferentes. ¿Qué instrumento podría ser?
Reconoce la forma de caja de madera.|Observa que las manos producen el sonido al tocar la cara delantera.|Relaciona ambas pistas con el cajón peruano.
Podría ser un cajón peruano, un instrumento de percusión ligado a la cultura afroperuana.
Con una persona adulta, busca una imagen del cajón en una fuente cultural. Dibuja su forma y señala dónde se colocan las manos al tocarlo. Evita sentarte sobre cajas comunes.
Describe el cajón peruano y su vínculo afroperuano. Invita a reconocer su forma y cómo se produce el sonido, sin recrear ninguna obra musical.
¿Con qué se suele tocar la cara delantera del cajón?|Las manos|Un soplo entre tubos|Un arco de violín|Las manos producen sonidos al tocar la superficie del cajón.
Elige «madera» o «agua». El cuerpo del cajón suele ser de ___.|madera|Recuerda la forma de una caja.|El cajón peruano tiene un cuerpo de madera.
¿A qué tradición está ligada la historia del cajón peruano?|A la cultura afroperuana|A los juegos de nieve|A una carrera de autos|El cajón es una expresión importante de la cultura afroperuana.|Recuerda el origen mencionado en la presentación.
Conozco el cajón|Forma~Caja de madera.|Acción~Toques de manos.|Escucho~Sonidos diferentes.

5mi|La quena y la zampoña|🎵 🎋 🌬️
La quena y la zampoña son instrumentos de viento presentes en tradiciones andinas del Perú. Sus formas dan pistas para distinguirlas.
Un tubo con agujeros|La quena tiene un tubo con agujeros para los dedos. Quien la toca dirige el aire hacia la parte superior y cubre o descubre agujeros para cambiar los sonidos.
Varios tubos|La zampoña reúne tubos de distintos largos. Quien la toca dirige el aire hacia la abertura de un tubo y luego puede elegir otro. Observa cómo se mueve el instrumento al cambiar de tubo.
En una imagen, un instrumento tiene varios tubos juntos de distintos largos. El otro muestra un solo tubo con agujeros. ¿Cuál es la zampoña?
Cuenta si ves un tubo o varios.|Encuentra el grupo de tubos de distintos largos.|Compara con el instrumento de un tubo y agujeros, que corresponde a la quena.
La zampoña es el conjunto de tubos. La quena tiene un tubo con agujeros para los dedos.
Dibuja un tubo con agujeros junto a un grupo de tubos de diferente largo. Pide a alguien que identifique cada instrumento a partir de tu esquema.
Presenta una comparación visual entre quena y zampoña de los Andes peruanos. Pregunta qué tienen en común y qué pista visual las distingue. No reproduzcas melodías.
¿Qué pista visual ayuda a reconocer una zampoña?|Varios tubos de distinto largo|Una caja de madera sin tubos|Un grupo de cuerdas|La zampoña reúne varios tubos que se pueden reconocer a simple vista.
Elige «quena» o «cajón». El tubo con agujeros del relato es una ___.|quena|Es un instrumento de viento.|La quena tiene agujeros que se cubren con los dedos.
¿Qué tienen en común los dos instrumentos del relato?|Se usa aire para producir sus sonidos.|Ambos tienen un solo tubo.|Ambos se tocan con un arco.|Los dos son instrumentos de viento aunque sus formas sean diferentes.|Recuerda qué hace quien sopla.
Instrumentos andinos|Quena~Un tubo con agujeros.|Zampoña~Tubos de varios largos.|Aire~Ambos son de viento.

6tm|Mi pequeño teatro de sonidos|📖 🍃 👏
Puedes combinar una historia, movimientos y sonidos inventados para que el público imagine un lugar. Un ensayo corto permite descubrir si se entiende tu idea.
Elijo una escena|Imagina que una hoja de papel representa una hoja de árbol en un parque. Una persona la mueve despacio y otra frota suavemente sus manos para representar el viento.
Ensayo y reviso|Acuerden cómo empezar y cuándo detenerse. Pidan a alguien que diga qué imaginó. Si el sonido sigue cuando la hoja ya se detuvo, decidan si prefieren terminar juntos.
Rina mueve la hoja y Joel crea el sonido del viento. Quieren terminar al mismo tiempo, pero Joel sigue cuando la hoja se detiene. ¿Cómo podrían mejorar?
Reconozcan qué quieren lograr. El movimiento y el sonido deben acabar juntos.|Acuerden que Rina baje la hoja como señal del final.|Repitan la escena y comprueben si Joel detiene el sonido al ver la señal.
Una señal visible, como bajar la hoja, ayuda a cerrar juntos el movimiento y el sonido.
Presenta la escena usando una hoja y sonidos propios. Pide una opinión a otra persona. Repite con un pequeño cambio y explica qué mejoró.
Guía una escena original de viento con una hoja de papel y manos que se frotan. Ayuda a acordar una señal de cierre y una pregunta para el público. Evita canciones.
¿Qué ayuda a terminar juntos una escena?|Una señal que todos conocen.|Una señal que solo conoce una persona.|No mirar nunca la señal.|Conocer la señal permite coordinar cuándo terminan los movimientos y sonidos.
Elige «ensayo» o «viaje». Probar una escena antes de mostrarla es hacer un ___.|ensayo|Practicas lo que presentarás.|Un ensayo permite probar las ideas y hacer pequeños cambios.
¿Qué pregunta al público ayuda a revisar el paisaje creado?|¿Qué lugar imaginaste al vernos y escucharnos?|¿Dónde está mi lápiz?|¿Qué día naciste?|Saber qué imaginó el público ayuda a descubrir si la escena comunicó la idea.|Pregunta por lo que se entendió al observar.
Una escena compartida|Historia~Una hoja en el parque.|Acción~El viento la mueve.|Final~Nos detenemos juntos.
""")
assert len(items)==13 and len({r['id'] for r in items})==13
for row in items:
    assert row['extras'][0]['answers'][0].lower() in row['extras'][0]['q'].lower()
    for pic in row['iconos']:
        nm='-'.join(f'{ord(c):x}' for c in pic if ord(c)!=0xfe0f)
        if (root/'node_modules/@twemoji/svg').is_dir():assert (root/'node_modules/@twemoji/svg'/(nm+'.svg')).is_file(),(pic,nm)
p=root/'content/peru/series/g01ar_escena.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print(len(items),'fichas de Arte y Cultura',len(items)*3,'ejercicios',len(items)*3,'pictogramas')
