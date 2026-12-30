from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
school=json.loads((root/'content/colegio/lessons.json').read_text())
base=next(v for v in school if v['id']=='c0122')
def sources(code):
    refs=base['sources'].copy()
    refs.append(dict(name='MINEDU · Desempeños de 1.º de primaria (PDF, pág. 128, 124 MB)',url='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page=128'))
    refs.append(next(v for r in school for v in r['sources'] if 'Activa los 10 minutos' in v['name']))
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
        items.append(dict(id=f'g01efj{i:02}',grade=1,subject='Educación Física',competency=base['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Sugiere una versión sentada con apoyo adulto, sin contacto brusco y con pausas. Espera el intento del niño antes de dar pistas.',quiz=choice(quiz,[2,1,0,2,0,1,1,2,0,1,2,0,2,0,1][i-1]),extras=[extra1,choice(choice2,[1,2,2,0,1,2,0,1,1,0,1,2,0,2,0][i-1],True)],diagram=diag,iconos=icons.split(),sources=sources(comp)))
block('Nos ponemos de acuerdo',"""
4|Una señal para parar el juego|👋 🛑 🤝
En un juego de grupo, cualquiera puede necesitar una pausa. Una señal conocida ayuda a que todos sepan cuándo detener el movimiento.
Un acuerdo claro|Antes de jugar, elijan una señal que puedan reconocer. Pueden levantar una mano y decir «alto». Quien lo necesite puede usar otra señal que el grupo reconozca.
Volver a empezar|Al recibir la señal, detengan el juego con calma. Dejen el material en su lugar y pregunten si necesitan ayuda. Para continuar, comprueben que todos estén listos.
Tres amigos se pasan una pelota de tela. Rita levanta la mano y dice «alto», como habían acordado. ¿Qué hacen los demás?
Reconoce la señal de pausa que acordó el equipo.|Detén los pases y deja la pelota quieta.|Pregunta a Rita qué necesita. Si requiere ayuda, avisa al adulto que acompaña el juego.
Todos hacen una pausa. Los pases se reanudan cuando el grupo esté listo y pueda jugar con comodidad.
Con un adulto, ensaya dos señales de pausa mientras mueves una pelota de tela sobre la mesa. Elijan las señales más fáciles de reconocer para el grupo.
Prepara una ronda con una señal visible y otra oral para detener el juego. Pregunta qué debe ocurrir antes de reiniciar.
¿Qué haces al ver la señal de alto acordada?|Pauso el juego con calma.|Acelero los pases.|Ignoro la señal.|La señal permite detener el juego en conjunto y atender lo que alguien necesite.
Elige «pausa» o «carrera». Si necesito descansar, puedo pedir una ___.|pausa|Es un descanso breve.|Una pausa da tiempo para descansar o pedir apoyo.
¿Cuándo pueden reanudar la ronda?|Cuando el grupo confirma que está listo.|Mientras alguien sigue pidiendo ayuda.|Sin revisar si se puede continuar.|Comprobar que todos están listos permite compartir el juego con seguridad.|Pregunta a las personas del equipo.
Una pausa compartida|Señal~Mano arriba.|Pausa~Pelota quieta.|Acuerdo~¿Podemos seguir?

4|Una ronda con turnos para todos|👥 ⚽ 🔄
Un orden sencillo ayuda a saber quién participa ahora y quién sigue. Pueden usar una ronda de pases o señalar dibujos con los nombres de los personajes.
Hago visible el orden|Elijan a una persona para empezar. Sigan alrededor del círculo pasando una pelota blanda de mano en mano. Quien reciba la pelota puede tocarla o pedir apoyo para pasarla.
Compruebo la ronda|Cuando la pelota vuelva al inicio, pregunten si llegó a cada participante. Si faltó alguien, inclúyanlo antes de iniciar otra vuelta.
En una ronda están Luz, José, Mía y Nico, en ese orden. La pelota pasó de Luz a José y de José a Nico. ¿A quién le faltó recibirla?
Repite los nombres de la ronda en el orden acordado.|Señala a quienes ya recibieron o tuvieron la pelota. Luz, José y Nico.|Busca el nombre que quedó sin turno e invítalo a participar.
A Mía le faltó recibir la pelota. El equipo puede darle su turno y luego retomar el orden acordado.
Prueba una ronda en una mesa con dos personas y un muñeco. Pasa una pelota de tela y señala el turno de cada participante.
Inventa una ronda de cuatro personajes y cuenta un recorrido que omita a uno. Pide descubrir quién falta y reparar el turno.
Si el orden es Ana, Sol y Omar, ¿quién sigue después de Ana?|Sol|Omar|Ana otra vez|Sol ocupa el siguiente lugar en el orden de la ronda.
Completa con «turno» o «salto». Cuando me corresponde participar, es mi ___.|turno|Es tu momento en el juego.|El turno indica cuándo puedes realizar la acción acordada.
¿Qué revisan al terminar una vuelta?|Si todos tuvieron oportunidad de participar.|Solo quién fue más rápido.|El color de las paredes.|La vuelta se completa cuando cada persona pudo intervenir.|Piensa en quien pudo quedar fuera.
Una ronda completa|Equipo~Todos en círculo.|Pase~Una persona por vez.|Revisión~¿Llegó a cada uno?

4|Cambio de tarea en mi equipo|🚩 👐 🔁
En un mismo juego se necesitan tareas distintas. Un equipo puede decidir quién da la salida, quién mueve el material y quién comprueba la llegada.
Cada tarea aporta|En una mesa despejada, una persona indica que se puede empezar. Otra desliza una tarjeta hasta una línea y la tercera avisa cuándo llega. Todas contribuyen a la meta.
Turnos para elegir|Después de cada intento, cambien los papeles según las posibilidades y gustos de cada participante. Pueden dar una señal con la mano, con la voz o con una tarjeta.
En tres intentos, Tania siempre deslizó la tarjeta y Lalo siempre indicó la salida. Lalo también quiere deslizar. ¿Qué pueden acordar?
Nombra las dos tareas que están haciendo.|Explica qué acción quiere probar Lalo.|Propón que cambien en el siguiente intento y pregunta si ambos están de acuerdo.
Lalo puede deslizar la tarjeta y Tania indicar la salida. Así prueban una tarea distinta sin detener la participación de nadie.
Con otra persona, hagan dos turnos de juego en mesa. Uno señala el inicio y el otro mueve una tarjeta. Cambien de tarea y cuenten qué aportó cada uno.
Plantea un equipo de tres personajes con tareas distintas en una prueba de mesa. Pregunta cómo rotar los papeles para participar.
¿Qué tarea cumple quien da la señal para comenzar?|Indica la salida.|Esconde la tarjeta.|Cierra el paso.|La señal de salida permite empezar a la vez y conocer cuándo actuar.
Elige «papeles» o «colores». Si hoy doy la salida y luego muevo la tarjeta, cambio de ___.|papeles|Se trata de la tarea que cumples.|Cambiar de papeles permite probar otras tareas del juego.
¿Qué facilita que otra persona pruebe tu tarea?|Acordar un intercambio.|Hacer siempre lo mismo sin preguntar.|Guardar el material para ti.|El intercambio permite repartir tareas de forma acordada.|Piensa en cambiar de función.
Tres tareas útiles|Salida~Doy la señal.|Acción~Muevo la tarjeta.|Cambio~Probamos otro papel.

4|Cuando una jugada deja dudas|🎯 💬 🤝
A veces una ficha cae justo sobre una línea y dos personas interpretan el resultado de forma diferente. Se puede resolver la duda sin discutir ni dejar a nadie fuera.
Recupero la regla|Pregunten qué habían acordado sobre la línea. Si había una regla clara, aplíquenla igual para todos. Si faltaba una regla, pueden proponerla juntos.
Un intento justo|Cuando nadie sabía cómo contar una situación, el grupo puede acordar repetir ese intento sin ventaja para nadie. Antes de seguir, prueben un ejemplo para confirmar que todos entendieron.
Una ficha de tela toca el borde del círculo. Ada dice que cuenta y José dice que no. Nunca acordaron qué pasaba en el borde. ¿Cómo podrían continuar?
Hagan una pausa y escuchen las dos ideas.|Elijan una regla para la línea que sirva a ambos por igual.|Si los dos aceptan, repitan el intento y usen desde entonces la nueva regla.
Pueden acordar que el borde cuenta, repetir la jugada dudosa y aplicar el mismo criterio a los siguientes intentos.
Dibuja un círculo grande sobre papel y prueba una ficha dentro, otra fuera y otra en el borde. Acuerden qué cuenta y enseñen la regla con ejemplos.
Plantea una ficha que toca una línea sin regla previa. Pide dos posibles acuerdos justos y una manera de comprobar que ambos jugadores los entienden.
Si antes acordaron que la línea cuenta, ¿qué hacen cuando una ficha la toca?|Cuentan el intento según el acuerdo.|Cambian la regla solo para un amigo.|Terminan el juego sin revisar nada.|La regla conocida se aplica a todas las personas de la misma manera.
Elige «acuerdo» o «empujón». Para resolver una duda buscamos un ___.|acuerdo|Todos pueden proponer ideas.|Un acuerdo permite saber cómo seguir con justicia.
¿Qué ayuda a explicar una regla nueva?|Mostrar un ejemplo de ficha sobre la línea.|Hablar sin dejar responder.|Ocultar el círculo.|Una demostración permite comprobar qué ocurrirá en un caso parecido.|Haz visible la jugada que causó duda.
Una ficha en el borde|Duda~¿Cuenta la línea?|Diálogo~Oímos dos ideas.|Regla~Igual para todos.
""")
block('Cooperamos para llegar a la meta',"""
4|Un pase que llega con cuidado|👀 🟢 🤲
Un buen pase ayuda a la otra persona a recibir la pelota. Antes de hacerla rodar, comprueba que tiene espacio y está preparada.
Preparados para recibir|Dos participantes pueden sentarse frente a frente en una mesa despejada. Usen una pelota grande y blanda con un adulto cerca. Quien recibe da una señal cuando ya está listo.
Ajusto mi fuerza|Haz rodar la pelota despacio hacia el lugar acordado. Si se queda corta, acérquense o prueben un empuje un poco mayor. Si pasa de largo, reduzcan la fuerza.
En el primer pase, la pelota de tela se queda a mitad del camino. ¿Cómo pueden conseguir que llegue sin lanzarla por el aire?
Comprueba que la ruta esté libre.|Pregunta a quien recibe si prefiere acortar la distancia.|Hagan rodar la pelota otra vez desde más cerca y comparen dónde se detiene.
Una opción es acercar los lugares de salida y llegada. Un pase suave y dirigido ayuda a recibir la pelota con comodidad.
Con un adulto, prueba dos distancias cortas sobre una mesa. Cuenta en cuál pueden completar tres pases seguidos con más comodidad.
Inventa un juego de pases rodados para dos personas. Incluye un pase que se queda corto y pide elegir una mejora sin lanzar la pelota.
¿Qué haces antes de enviar un pase?|Espero la señal de quien recibe.|Paso sin avisar.|Lanzo hacia la cara.|La señal permite saber que la otra persona puede recibir el pase.
Completa con «rodar» o «volar». Para mantener la pelota sobre la mesa la hago ___.|rodar|Debe avanzar tocando la superficie.|La pelota rueda al desplazarse sobre la mesa.
La pelota pasa demasiado rápido. ¿Qué ajuste probarías?|Empujar con menos fuerza.|Empujar mucho más fuerte.|Alejar las manos de quien recibe sin avisar.|Un impulso menor suele hacer más fácil recibir el pase.|Busca una forma de disminuir la velocidad.
Un pase en pareja|Miro~Camino libre.|Señal~Ya estoy listo.|Recibo~Pelota suave.

4|La manta y la pelota de tela|🧺 ⚽ 👥
En este juego dos personas mueven una tela para que una pelota liviana quede en el centro. El reto consiste en coordinar movimientos pequeños.
Una tarea compartida|Extiendan un paño pequeño sobre una mesa baja. Coloquen en el centro una media limpia hecha bola. Cada persona toma dos esquinas de su lado sin enrollar la tela en las manos.
Movemos juntos|Levanten los bordes apenas un poco y mantengan la tela cerca de la mesa. Si un lado se eleva demasiado, la pelota puede rodar al otro extremo. Prueben alturas parecidas.
Eva levanta mucho su lado y la pelota rueda hacia su compañero. ¿Cómo podrían ayudarla a volver al centro?
Hagan una pausa y apoyen el paño sobre la mesa.|Devuelvan la pelota al centro con la mano.|Acuerden levantar los dos lados un poquito y a la misma altura.
Pueden volver a empezar con la pelota centrada y elevar ambos lados de forma pareja. El objetivo es sostenerla juntos.
Con un adulto, hagan el juego sentados y sin caminar. Prueben una señal para subir y otra para bajar el paño. Dejen de jugar si algo incomoda.
Describe un reto cooperativo con un paño sobre una mesa y una media enrollada. Pide acordar señales para mover ambos lados lentamente.
¿Qué ayuda a mantener la pelota en el centro?|Elevar los lados a alturas parecidas.|Tirar de la tela con fuerza.|Soltar un lado sin avisar.|Al mantener el paño parejo se reduce la inclinación que hace rodar la pelota.
Elige «centro» o «suelo». La pelota empieza en el ___ del paño.|centro|Busca la parte de en medio.|Colocarla en el centro deja espacio alrededor.
¿Qué hacen si pierden el control de la pelota?|Apoyan el paño y vuelven a acomodarla.|Corren con la tela elevada.|Se jalan de los brazos.|Apoyar la tela permite hacer una pausa y preparar otro intento tranquilo.|La mesa está cerca del paño.
Una manta compartida|Preparo~Paño en la mesa.|Coloco~Pelota al centro.|Coordino~Subimos juntos.
""")
block('Cooperamos para llegar a la meta',"""
4|Relevo de postales del Perú|🏔️ ✉️ 🌊
En este relevo, el equipo lleva una postal por varias estaciones de una mesa. El reto es que todos ayuden a completar el recorrido.
Un camino de manos|Dibujen una montaña, un río y una playa en tarjetas grandes. Coloquen las tarjetas en ese orden sobre una mesa. Un adulto ayuda a dejar cada estación al alcance de quien participa.
Una entrega tranquila|Deslicen una postal de papel de una estación a otra. La persona que entrega espera la señal de quien la recibe. Pueden mover la postal con una mano o con apoyo de otra persona.
La postal va de la montaña a la playa pasando por el río. El equipo la envió directamente a la playa. ¿Qué faltó?
Recuerda las tres estaciones previstas.|Encuentra la tarjeta del río, que debía estar en medio.|Vuelvan al comienzo del recorrido y pasen la postal por las tres estaciones.
Se saltaron la estación del río. Al pasar por cada lugar, todas las personas pueden cumplir su tarea.
Armen tres estaciones con dibujos en una mesa. Hagan el viaje de ida y luego el de vuelta. Señalen qué persona entrega la postal al final.
Organiza un relevo de mesa con tres paisajes peruanos. Pide identificar una estación olvidada y preparar el camino de regreso.
¿Qué estación está entre la montaña y la playa en este juego?|El río|La montaña|La playa|El recorrido acordado pasa por el río en segundo lugar.
Elige «postal» o «mesa». De una estación a otra se desliza una ___.|postal|Es la tarjeta que viaja.|El equipo hace avanzar la postal sin correr.
Si vuelven desde la playa por el mismo camino, ¿dónde terminan?|En la montaña|En el río|En la misma playa sin pasar por otra estación|La vuelta invierte el camino de ida. Se pasa por el río hasta la montaña.|Busca el lugar donde empezó la ida.
Un viaje en equipo|Salida~La montaña.|Relevo~Paso por el río.|Llegada~La playa.

4|Un juego que todos pueden compartir|💬 🪑 🎈
Un grupo puede adaptar la manera de jugar para que cada integrante tenga una tarea real. El primer paso es preguntar qué forma de participar le resulta cómoda.
Distintas posibilidades|Una ficha blanda puede moverse con la palma, con el antebrazo o con apoyo. Si el recorrido es muy largo, es posible acercar la meta o jugar sobre una mesa.
La misma meta|Conserven el objetivo de que la ficha alcance una zona. Prueben las ideas y pregunten a cada persona si le resulta cómodo participar. Ajusten lo necesario.
Alba quiere participar sentada en el juego de llevar una ficha a una meta. El recorrido está lejos de su asiento. ¿Qué puede proponer el grupo?
Pregunten a Alba qué movimiento prefiere hacer.|Preparen un recorrido corto sobre una mesa a su alcance.|Prueben la nueva versión y pregunten si todos pueden participar.
Pueden acercar la meta y mover la ficha en la mesa. Alba puede elegir cómo hacerlo y compartir el reto.
Con un adulto, inventa dos maneras de mover un paño hasta una meta de mesa. Prueba la que prefieras y explica cómo podrían compartirla.
Describe una meta que queda fuera del alcance de un participante. Pide adaptar el espacio consultando su preferencia.
¿Qué pregunta ayuda a adaptar un juego?|¿Cómo te resulta cómodo participar?|¿Por qué no te quedas fuera?|¿Quién puede decidir sin escucharte?|Preguntar permite conocer la preferencia real de cada participante.
Elige «acercar» o «alejar». Si la meta queda demasiado lejos, se puede ___.|acercar|Busca una distancia más corta.|Acercar la meta puede ponerla al alcance de quien juega.
¿Qué indica que la adaptación funciona?|Todos pueden aportar a la meta.|Una persona queda siempre mirando sin quererlo.|Solo una persona controla todos los turnos.|El objetivo es que cada integrante tenga oportunidades de participar.|Piensa en la experiencia de todo el equipo.
Un reto accesible|Pregunto~¿Cómo prefieres jugar?|Adapto~Juego en mesa.|Disfruto~Todos participan.
""")
block('Estrategias y juegos del Perú',"""
4|Dos caminos y una meta|↔️ 🟦 🎯
En un juego de oposición, dos personas pueden buscar resultados distintos respetando las mismas reglas. En esta versión se elige una ruta libre para una ficha.
Preparo el tablero|Dibujen dos caminos anchos en un papel grande sobre una mesa. Uno se llama río y el otro puente. La primera persona pone una tarjeta en uno de los dos para cerrarlo.
Elijo una estrategia|La otra persona observa cuál quedó libre y desliza una ficha de tela por esa ruta. La tarjeta de cierre queda quieta durante el intento. Luego cambien de tarea.
En el tablero, una tarjeta bloquea el camino del río. El otro camino se llama puente. ¿Cómo puede llegar la ficha sin mover la tarjeta?
Identifica la ruta cerrada. Es el río.|Busca la ruta que sigue libre. Es el puente.|Desliza la ficha por el puente hasta el final y cambia de papel.
Conviene elegir el camino del puente porque está libre. Al intercambiar tareas ambos pueden decidir y responder.
Juega dos veces con un adulto. Primero coloca la tarjeta y después elige el camino libre. Comenta en qué te fijaste.
Prepara un juego sencillo de oposición sin contacto con dos rutas en papel. Pide elegir la ruta libre y explicar la decisión.
Si el puente está cerrado y el río libre, ¿qué ruta eliges?|Río|Puente|Ambas a la vez|La regla permite usar la ruta que no tiene la tarjeta de cierre.
Elige «libre» o «cerrada». Para avanzar busco la ruta que está ___.|libre|La tarjeta bloquea la otra.|Una ruta libre permite pasar sin retirar la tarjeta.
¿Cuándo cambia de sitio la tarjeta de cierre?|Al preparar el siguiente intento.|Mientras la ficha está pasando.|Cada vez que alguien esté por llegar.|Mantener la tarjeta quieta durante la jugada respeta el acuerdo inicial.|Recuerda cuándo comienza un intento nuevo.
Dos caminos|Observo~Río y puente.|Cierre~Tarjeta sobre el río.|Decido~Paso por el puente.

4|Mundo con los dedos|🖐️ 🔢 ⭐
En muchos patios del Perú se juega al mundo, también conocido como rayuela. Esta adaptación usa una cuadrícula de papel y los dedos para recorrerla sin saltar.
Un acuerdo para empezar|Dibujen en una hoja seis casillas grandes numeradas del 1 al 6 en fila. Marquen una con una estrella. Acuerden que en esa ronda se pasará por las demás sin tocar la estrella.
Un recorrido compartido|Una persona avanza con un dedo y otra nombra las casillas. Si tocan la estrella, vuelvan al número anterior y prueben otra vez. Cambien de tarea al llegar al final.
La estrella está en el 3. Después de tocar el 1 y el 2, ¿qué casilla debes tocar y cómo sigue el recorrido?
Ubica la estrella en la casilla 3.|Levanta el dedo desde el 2 y colócalo en el 4.|Continúa por el 5 y el 6. Luego intercambia tu tarea con la otra persona.
El recorrido es 1, 2, 4, 5 y 6. Se omite el 3 porque tiene la estrella en esta ronda.
Pregunta a alguien de confianza cómo jugaba al mundo. Compara una regla que recuerde con nuestra versión de mesa y prueba una nueva posición para la estrella.
Propón una versión de mundo o rayuela en papel con seis casillas y una marca interior que se omite. Pide describir el recorrido con un dedo.
Si la estrella pasa al 4, ¿qué casilla tocas justo después del 3?|5|4|2|El 4 está marcado y se pasa al siguiente número permitido, el 5.
Elige «dedo» o «codo». En esta versión recorremos las casillas con un ___.|dedo|Puedes señalar cada número.|El dedo permite recorrer el tablero desde una posición sentada.
¿Qué hace la persona que acompaña el recorrido?|Nombra las casillas que siguen.|Mueve la estrella mientras avanza el dedo.|Tapa los números.|Nombrar las casillas ayuda a seguir la ruta acordada.|Piensa en cómo colaborar con quien señala.
Mundo en papel|Movimiento~Avanzo con un dedo.|Tablero~Casillas del 1 al 6.|Regla~Evito la estrella.

4|Kiwi en la mesa|📦 🟠 🏗️
El kiwi es un juego conocido en patios del Perú. En esta versión cooperativa de mesa usamos vasos de papel livianos y una pelota de tela que rueda solo hacia los vasos.
Preparamos una torre|Un adulto ayuda a colocar dos vasos de papel invertidos juntos y otro encima. Retiren las manos de la torre. Desde cerca, una persona hace rodar la pelota suavemente hacia la base.
Nos ayudamos a reconstruir|Cuando la pelota se detenga, otra persona recoge los vasos de la mesa y el equipo vuelve a apilarlos. La pelota se dirige solo a los vasos. Cambien de tarea en cada ronda.
La torre vuelve a caer porque el equipo intenta poner dos vasos encima de uno solo. ¿Qué cambio podrían probar en esta versión?
Cuenta los tres vasos.|Forma una base con dos vasos juntos y quietos.|Con ayuda, coloca el tercer vaso centrado sobre los otros dos y comprueba la estabilidad.
Una base de dos vasos deja un apoyo más ancho para colocar el tercero. Después se turnan para rodar la pelota y reconstruir.
Con un adulto, prepara la versión de mesa con tres vasos de papel y una media limpia hecha bola. Espera la señal de manos fuera antes de rodarla hacia la torre.
Describe una adaptación cooperativa del kiwi con tres vasos de papel y una pelota blanda rodada solo hacia la torre. Pide revisar el orden de armado y la rotación.
¿Hacia dónde se rueda la pelota en esta versión?|Hacia la base de vasos.|Hacia un compañero.|Hacia una ventana.|Los vasos son el único objetivo y las personas se mantienen fuera del recorrido.
Completa con «dos» o «uno». La base de nuestra torre lleva ___ vasos.|dos|El tercer vaso va encima.|Dos vasos juntos forman la base en esta propuesta.
¿Cuándo se empieza a reconstruir la torre?|Cuando la pelota se ha detenido.|Mientras la pelota sigue avanzando.|Al mismo tiempo que otra persona rueda la pelota.|Esperar que la pelota esté quieta separa la acción de rodar y la de reconstruir.|Separen las dos tareas.
Kiwi cooperativo|Base~Dos vasos de papel.|Pelota~Rueda hacia los vasos.|Equipo~Armamos otra vez.

4|Yases con fichas grandes|🖐️ 🟡 🧺
Los yases se juegan de distintas maneras en el Perú. En esta adaptación para primero cambiamos las piezas pequeñas por paños grandes y una señal de mano.
Preparamos el reto|Coloca tres pañuelos limpios y separados sobre una mesa. Acerca una cesta liviana. Una persona muestra la mano abierta para dar la señal. La otra toma un solo pañuelo y lo lleva a la cesta.
Un movimiento por señal|Esperen a que el pañuelo quede en la cesta antes de dar otra señal. Jueguen sin apuro y cambien de función cuando hayan recogido los tres. Pueden deslizar cada paño si resulta más cómodo.
Julia da una señal y Mateo toma dos pañuelos juntos. Habían acordado recoger uno por señal. ¿Cómo corrigen el intento?
Recuerden juntos la regla de una pieza por señal.|Dejen un pañuelo en la cesta y devuelvan el otro a la mesa.|Esperen una nueva señal para mover el siguiente pañuelo.
La pareja puede corregir el intento devolviendo un pañuelo y continuar con calma. Cada señal permite mover una sola pieza.
Juega con un adulto usando pañuelos grandes. Cambien la señal por una palabra si les resulta más fácil. Pregunten en casa si conocen otra manera de jugar yases.
Prepara un juego de yases adaptado con paños grandes sobre una mesa y una señal por movimiento. Sin piezas pequeñas ni lanzamientos, pide revisar cómo repartir los turnos.
¿Cuántos pañuelos se mueven con una señal en esta versión?|Uno|Dos|Todos a la vez|La regla de una pieza por señal ayuda a coordinar la atención y el movimiento.
Elige «cesta» o «puerta». Cada pañuelo que recojo va a la ___.|cesta|Es el recipiente que está sobre la mesa.|Colocar los paños en la cesta permite ver cuáles faltan.
¿Cómo ajustan el juego si cuesta ver la señal de la mano?|Acuerdan una palabra que se pueda oír.|Quitan todos los turnos a esa persona.|Hacen la señal detrás de la espalda.|Una señal que se pueda reconocer facilita que ambas personas participen.|Pueden usar la voz en vez de una señal visual.
Yases adaptados|Señal~Abro la mano.|Pieza~Un paño por turno.|Destino~Cesta en la mesa.
""")
assert len(items)==12 and len({r['id'] for r in items})==12
for row in items:
    assert row['extras'][0]['answers'][0].lower() in row['extras'][0]['q'].lower()
    for pic in row['iconos']:
        nm='-'.join(f'{ord(c):x}' for c in pic if ord(c)!=0xfe0f)
        if (root/'node_modules/@twemoji/svg').is_dir():assert (root/'node_modules/@twemoji/svg'/(nm+'.svg')).is_file(),(pic,nm)
p=root/'content/peru/series/g01ef_juego.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print(len(items),'fichas de Educación Física',len(items)*3,'ejercicios',len(items)*3,'pictogramas')
