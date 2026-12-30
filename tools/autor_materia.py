"""Ciencia y Tecnología de primero de primaria, materia y diseño."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
bases={k:r for k,r in [(int(x['id'][-2:])+11,x) for x in json.loads((root/'content/colegio/lessons.json').read_text()) if x['id'] in {'c0109','c0110','c0111'}]}
def sources(comp):
    pg={20:279,21:288,22:298}[comp]
    refs=[s for s in bases[comp]['sources'] if s['name'].startswith('MINEDU') and 'láminas' not in s['name']]
    return refs+[dict(name=f'MINEDU · Desempeños de 1.º de primaria (PDF, pág. {pg}, 124 MB)',url=f'https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page={pg}')]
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
        comp,title,icons=hdr.split('|');comp=int(comp)
        secs=[dict(zip(['title','text'],s.split('|'),strict=True)) for s in [s1,s2]]
        q,a,h,e=word.split('|')
        extra1=dict(type='word',q=q,answers=a.split('/'),hint=h,explanation=e)
        head,*parts=diag.split('|')
        assert len(parts)==3 and len(steps.split('|'))==3 and len(icons.split())==3
        diag=dict(title=head,items=[dict(zip(['label','detail'],p.split('~'),strict=True)) for p in parts])
        items.append(dict(id=f'g01cm{i:02}',grade=1,subject='Ciencia y Tecnología',competency=bases[comp]['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Usa ejemplos seguros y espera su respuesta antes de dar pistas.',quiz=choice(quiz,[2,1,0,2,0,1,1,2,0,1,2,0,2,0,1][i-1]),extras=[extra1,choice(choice2,[1,2,2,0,1,2,0,1,1,0,1,2,0,2,0][i-1],True)],diagram=diag,iconos=icons.split(),sources=sources(comp)))
block('Objetos y materiales',"""
21|¿De qué está hecho?|🥄 🪵 🪑
Una cuchara de madera y una de metal tienen el mismo nombre. Lo que cambia es el material con que se hicieron.
Objeto y material|El objeto es la cosa que usas, como una cuchara. El material es aquello de lo que está hecha. La madera, el metal, la tela y el plástico son materiales.
Un material, muchos usos|Una mesa y un cajón pueden ser de madera. Aunque sirvan para cosas distintas, puedes ponerlos juntos si agrupas por material. También hay objetos que tienen varias partes de materiales diferentes.
En una cocina de Cajamarca hay una cuchara de madera, una silla de madera y una cuchara de metal. ¿Qué dos objetos juntarías por su material?
Nombra los objetos. Hay dos cucharas y una silla.|Ahora di de qué está hecho cada uno. Escuchas «madera» dos veces.|Reúne la cuchara y la silla que comparten ese material.
La cuchara de madera y la silla de madera van juntas. Las dos cucharas se juntarían si el criterio fuera su uso.
Con ayuda de un adulto, mira una mochila. Dibuja dos partes y averigua de qué material es cada una. Si no lo sabes, anota tu pregunta.
Propón cuatro objetos comunes de una casa peruana. Di sus materiales y pide agrupar primero por uso y después por material.
¿Cuál de estas palabras nombra un material?|Madera|Mesa|Silla|Con madera se pueden fabricar objetos como una mesa o una silla.
Elige «metal» o «tenedor». En un tenedor de metal, el material es el ___.|metal|Busca de qué está hecho.|El objeto se llama tenedor y está hecho de metal.
¿Qué pareja puede ir en el grupo de la tela?|Una camisa de tela y una bolsa de tela|Un peine de plástico y una bolsa de tela|Dos cucharas de metal|La camisa y la bolsa comparten el mismo material.|Escucha qué se repite después de «de».
Dos objetos de madera|Objeto~Cuchara de madera.|Material~Madera en los dos.|Otro uso~Silla de madera.

21|Un sólido y un líquido cambian de lugar|🧊 💧 🥣
Al pasar agua de un vaso a un tazón, vemos que se acomoda al nuevo recipiente. Un objeto sólido se comporta de otra manera.
La forma del sólido|Una pieza de hielo mantiene su forma al cambiarla de plato mientras sigue congelada. Una cuchara también es sólida. Hay sólidos que se doblan o se deforman si reciben una fuerza.
El líquido fluye|El agua líquida corre al inclinar un vaso abierto y toma la forma de la parte del recipiente que ocupa. Si la pasas toda sin derramarla, sigue siendo la misma cantidad aunque cambie la altura.
Luz pasa toda el agua de un vaso angosto a un tazón ancho. Luego cambia de lugar una cuchara. ¿Cuál se acomoda a la forma del tazón?
Imagina el agua en el vaso estrecho.|Piensa cómo se extiende al fondo del tazón ancho cuando la viertes.|Compara con la cuchara. Al moverla de un recipiente a otro conserva su forma.
El agua líquida se acomoda al tazón. La cuchara sigue teniendo su propia forma.
Junto a un adulto, usa dos recipientes de plástico y poca agua sobre una bandeja. Dibuja el agua en cada uno. Devuélvela al primero y seca la mesa.
Compara una cuchara y agua en recipientes de plástico de distinta forma. Pide predecir qué ocurrirá con la forma y la cantidad al trasladarlas.
¿Qué material puede fluir de un vaso a otro a temperatura del aula?|Agua líquida|Una regla de madera|Una cuchara de metal|El agua líquida fluye al inclinar el recipiente. Los otros objetos conservan su forma.
Elige «sólido» o «líquido». El hielo que sigue congelado es un ___.|sólido/solido|Mantiene su forma al moverlo.|El hielo es agua en estado sólido.
Pasas toda el agua a un plato hondo sin perder gotas. ¿Qué ocurre con la cantidad?|Se conserva.|Se duplica.|Desaparece.|Cambiar de recipiente modifica la forma del agua, pero la cantidad se conserva si no se pierde nada.|Piensa si añadiste o quitaste agua.
Dos formas del agua|Sólido~Hielo con forma propia.|Líquido~Agua que fluye.|Recipiente~Se acomoda al tazón.

20|¿Qué pasó con el hielo?|🧊 🕒 💧
Un trocito de hielo sobre un plato puede encogerse mientras aparece agua a su alrededor. Observar en distintos momentos ayuda a explicar el cambio.
Una pregunta para investigar|Antes de observar, piensa qué pasará con el hielo en una habitación templada. Puedes dibujar tu idea. Luego mira el plato varias veces para comparar lo que ocurre con tu predicción.
Del hielo al agua|Cuando el hielo recibe calor de un ambiente más cálido, puede derretirse. Sigue siendo agua, ahora en estado líquido. Llamamos derretimiento a este paso de sólido a líquido.
En Piura, un adulto pone hielo en un plato seco. Ana ve un cubo entero al inicio, un cubo pequeño con agua después y al final solo agua. ¿Cómo lo explica?
Compara el tamaño del hielo en la primera y la segunda observación.|Mira qué apareció alrededor mientras el cubo se hacía pequeño.|Relaciona los dos cambios. En el ambiente templado, el hielo se derritió.
El agua del plato viene del hielo que se derritió. Cambió de estado y siguió siendo agua.
Pide a un adulto que coloque un cubo de hielo en un plato de plástico. Obsérvalo sin tocarlo ni probarlo. Haz tres dibujos a lo largo del cambio y compara tu idea inicial con el final.
Ayuda a registrar con tres dibujos un cubo de hielo que se derrite en un plato a temperatura ambiente. Evita fuentes de calor. Pregunta qué evidencia explica el agua final.
¿Qué observación indica que un cubo de hielo se derrite?|Se hace pequeño y aparece agua.|El plato cambia de sitio.|El reloj sigue andando.|El hielo que se vuelve líquido deja agua alrededor y disminuye de tamaño.
Completa con «agua» o «arena». Cuando se derrite el hielo queda ___.|agua|Piensa en lo que se congeló.|El hielo es agua sólida. Al derretirse pasa a ser agua líquida.
¿Qué ayuda a conocer cómo ocurrió el cambio?|Dibujos del mismo plato en varios momentos.|Un dibujo de otro plato vacío.|Solo el nombre del lugar.|Una serie de dibujos permite comparar el hielo y el agua a través del tiempo.|Busca un registro del antes y el después.
Una observación a la vez|Inicio~Cubo de hielo.|Después~Hielo pequeño y agua.|Final~Solo agua líquida.

20|El vaso que parecía vacío|🥛 💧 🫧
Un vaso puede parecer vacío porque no ves nada dentro. ¿Qué ocurre cuando entra en el agua con la boca hacia abajo? Las burbujas pueden darte una pista.
Una idea para probar|Dentro de un vaso sin bebida hay aire. El aire ocupa espacio aunque no lo veamos. Antes de observar, predice si el agua podrá llenar todo un vaso que baja recto y boca abajo.
La pista de las burbujas|Cuando un adulto baja el borde de un vaso de plástico boca abajo en agua, queda aire atrapado. Al inclinar el vaso un poco, parte del aire puede salir en burbujas y el agua ocupa su lugar.
En una bandeja con poca agua, un adulto mete la boca de un vaso de plástico hacia abajo. Al inclinarlo suavemente salen burbujas por un borde. ¿Qué había dentro del vaso?
Recuerda que el vaso parecía vacío antes de entrar en el agua.|Observa de dónde salen las burbujas cuando el adulto inclina el vaso. Salen de su interior.|Las burbujas muestran el aire atrapado que ahora encuentra por dónde salir.
Dentro del vaso había aire. Al inclinarlo, parte de ese aire salió por el agua en forma de burbujas.
Pide a un adulto que haga la prueba con un vaso transparente de plástico en una bandeja con poca agua. Dibuja el vaso recto e inclinado, y marca las burbujas si aparecen. Al final, sequen la mesa.
Cuenta una prueba en la que un adulto sumerge la boca de un vaso de plástico en poca agua y lo inclina. Pide distinguir qué se observa y qué se deduce sobre el aire atrapado.
¿Qué señal muestra que sale aire al inclinar el vaso bajo el agua?|Las burbujas que salen del borde|El color de la bandeja|La forma de la mesa|El aire que atraviesa el agua forma burbujas visibles.
Elige «aire» o «arena». Dentro de un vaso limpio y seco que parece vacío hay ___.|aire|Nos rodea y no solemos verlo.|El aire ocupa espacio dentro del vaso aunque sea invisible.
¿Qué dos momentos conviene comparar en esta prueba?|El vaso boca abajo y después inclinado|Dos bandejas sin agua|Dos dibujos de una mesa vacía|Ver el cambio de posición permite relacionarlo con la salida de burbujas.|Busca qué movimiento hace el adulto con el vaso.
Hay aire en el vaso|Inicio~Parece vacío.|Agua~El aire queda dentro.|Inclino~Salen burbujas.

21|Al apretar y soltar un material|🧽 🧣 📏
Una esponja limpia puede cambiar de forma al apretarla y recuperar gran parte de su forma cuando la sueltas. Otros objetos conservan el cambio.
Flexible o rígido|Una bufanda es flexible porque se dobla con facilidad. Una regla gruesa de madera es rígida y suele mantener su forma con el uso normal. El material y el grosor influyen en cómo se dobla un objeto.
¿Recupera su forma?|Algunos materiales vuelven a su forma al dejar de apretarlos o estirarlos un poco. Otros, como la plastilina, pueden conservar la nueva forma. Observa siempre qué pasa después de soltar.
Un adulto aprieta una esponja seca y una bola de plastilina escolar. Al soltarlas, la esponja vuelve a crecer y la plastilina sigue plana. ¿Cuál recupera su forma?
Compara cómo eran los objetos antes de apretarlos.|Mientras se aprietan, los dos cambian de forma.|Fíjate en lo que pasa al soltar. Solo la esponja vuelve a parecerse a la de antes.
La esponja recupera gran parte de su forma. La plastilina conserva la huella de la presión.
Compara una tela doblada y una esponja nueva apretada con suavidad. Dibuja cada una antes y después de soltar. Evita forzar objetos duros.
Usa como ejemplos una esponja y plastilina escolar. Pide explicar qué parte de la observación permite saber si se recuperó la forma después de soltar.
¿Qué objeto suele doblarse con más facilidad?|Una bufanda de tela|Una tabla gruesa|Una taza rígida|La tela se dobla con poca fuerza y puede rodear el cuello.
Elige «flexible» o «rígida». Una tela que se dobla con facilidad es ___.|flexible|Puede doblarse sin romperse.|La flexibilidad permite doblar el objeto con facilidad.
¿Cuándo sabes si una esponja recupera su forma?|Después de soltarla|Solo antes de apretarla|Al mirar el color de su envase|Hay que comparar la forma inicial y la que tiene una vez que deja de actuar la presión.|Piensa cuándo deja de apretarse.
Tres comportamientos|Esponja~Se aprieta y vuelve.|Bufanda~Se dobla fácilmente.|Regla gruesa~Mantiene su forma.
""")
block('Luz, sonido y energía',"""
21|¿De dónde viene la luz?|☀️ 📚 👀
Para ver un cuento ilustrado, necesitamos que llegue luz a sus páginas y de ellas a nuestros ojos. Algunas cosas producen luz y otras la devuelven.
Una fuente de luz|El Sol y una lámpara encendida son fuentes de luz. El Sol ilumina la Tierra durante el día. Cuida tus ojos y evita mirar directamente el Sol o una luz intensa.
La luz que vuelve|Una página iluminada devuelve parte de la luz. Cuando esa luz llega a los ojos, podemos ver el dibujo. Una lámpara apagada también puede verse si recibe luz de otra fuente.
De día, Celia ve un libro junto a una ventana, aunque la lámpara está apagada. ¿Cómo llega la luz a sus ojos?
Busca una fuente de luz durante el día. La luz del Sol entra por la ventana.|Parte de esa luz llega a la portada del libro.|La portada devuelve luz en distintas direcciones. Una parte llega a los ojos de Celia.
Celia ve la portada porque la luz del día la ilumina y parte de esa luz llega a sus ojos.
Durante el día, observa un dibujo cerca de una ventana y luego en un rincón con menos luz. Sin mirar al Sol, explica dónde ves mejor los detalles.
Propón una escena con una ventana y una ilustración. Pide explicar el viaje de la luz hasta los ojos sin mirar al Sol ni usar luces intensas.
¿Cuál produce luz cuando está encendida?|Una lámpara|Una mesa|Una mochila|La lámpara encendida produce luz. La mesa y la mochila se ven cuando reciben luz.
Elige «luz» o «sonido». Para ver una página con los ojos necesitamos ___.|luz|La página debe estar iluminada.|La luz que devuelve la página permite ver sus detalles.
¿Por qué ves una pelota de día aunque no tenga un foco?|Devuelve parte de la luz que recibe.|Hace ruido al botar.|Tiene forma redonda.|Parte de la luz que llega a la pelota vuelve hacia tus ojos.|Piensa en qué recibe la pelota.
El camino de la luz|Fuente~Luz del día.|Objeto~Ilumina el cuento.|Ojos~Reciben luz del libro.

20|La ventana y los materiales|🪟 📄 📦
Hay materiales que dejan ver un dibujo con claridad. Otros dejan pasar un poco de luz y vuelven borrosa la imagen. Algunos bloquean casi toda la luz.
Comparo con el mismo dibujo|Observa una figura detrás de una tapa de plástico transparente y lisa. Luego prueba un papel delgado y un cartón grueso. Conserva la misma luz y la distancia para comparar lo que ves.
Tres palabras útiles|Un material transparente deja ver con claridad. Uno translúcido deja pasar luz y puede ocultar los detalles. Uno opaco impide el paso de la luz visible a través de él. El grosor también puede cambiar el resultado.
Al mirar por una tapa se distinguen los ojos de un gato dibujado. Con papel delgado solo se ve una mancha clara. Con cartón grueso no se ve pasar luz. ¿Cuál es translúcido en la prueba?
Recuerda que «translúcido» significa que pasa luz pero no se distinguen bien los detalles.|La tapa deja ver incluso los ojos. El cartón bloquea la luz.|La mancha clara a través del papel indica que pasó luz sin mostrar bien el dibujo.
El papel delgado de esta prueba se comporta como un material translúcido.
Con un adulto, mira la misma figura detrás de una tapa transparente limpia y de un cartón. Anota qué detalles distingues en cada caso. Usa luz normal del aula.
Describe tres resultados de observar un dibujo a través de materiales distintos. Pide clasificarlos según la claridad y el paso de luz. Evita usar vidrio o luces fuertes.
¿Qué palabra describe una tapa que permite ver claramente el dibujo detrás?|Transparente|Opaca|Ruidosa|Si los detalles se distinguen a través de la tapa, esta se comporta como transparente.
Elige «opaco» o «transparente». Un cartón que bloquea el paso de luz es ___.|opaco|El dibujo queda oculto.|El material opaco impide que la luz visible lo atraviese.
¿Qué mantienes igual para comparar dos cubiertas?|El dibujo y la iluminación|Un dibujo distinto en cada prueba|La cantidad de mesas del colegio|Usar el mismo dibujo y la misma luz permite comparar mejor las cubiertas.|Cambia solo el material que observas.
¿Qué puedo ver?|Transparente~Veo bien el dibujo.|Translúcido~Veo luz sin detalles.|Opaco~Bloquea la luz.

20|La sombra de mi figura|🔦 🧸 ⬛
Una sombra aparece cuando un objeto bloquea la luz que iba a llegar a una superficie. Con la ayuda de un adulto puedes explorar qué pasa al mover ese objeto.
Tres lugares|Imagina una luz suave, un juguete opaco y una pared. Si el juguete queda entre la luz y la pared, una parte de la pared recibe menos luz y aparece una zona más oscura.
Muevo una sola cosa|Un adulto puede sostener una linterna pequeña y dirigirla a la pared, lejos de los ojos. Mantén la pared y la luz en su lugar. Mueve el juguete hacia un lado y observa si la sombra también se desplaza.
En un teatrín, el oso de cartón tapa parte de la luz de una linterna. Cuando lo retiran del camino de la luz, desaparece la sombra del oso. ¿Por qué?
Identifica la zona que el oso dejaba con menos luz.|Piensa qué ocurre al retirar el cartón. La luz vuelve a llegar a esa zona.|Compara el antes y el después. El cambio ocurrió al retirar el objeto que bloqueaba la luz.
La sombra del oso desaparece porque el cartón ya no bloquea el camino de la luz hacia la pared.
Con luz de una ventana, acerca tu mano a una hoja sobre la mesa. Mueve la mano hacia un lado sin mirar al Sol. Dibuja dónde aparece la sombra en cada posición.
Guía un teatro de sombras usando luz ambiental y la mano sobre una hoja. Pide nombrar la fuente, el objeto y la superficie. Cuida que nadie mire directamente al Sol.
¿Qué tiene que hacer un objeto para formar una sombra marcada?|Bloquear parte de la luz|Producir un sonido fuerte|Estar pintado de negro|La zona que recibe menos luz se ve más oscura. Un objeto opaco de color claro también forma sombra.
Elige «sombra» o «música». Una zona oscura tras un objeto iluminado puede ser su ___.|sombra|Al objeto le llega luz.|La sombra se forma donde el objeto impide que llegue parte de la luz.
¿Dónde colocas el muñeco para proyectar su sombra en una pared?|Entre la luz y la pared|Detrás de la lámpara, fuera del haz|En una caja cerrada y lejos de la luz|El muñeco tiene que interceptar luz que se dirige hacia la pared.|Busca el camino de la luz.
Teatro de sombras|Fuente~Luz hacia la pared.|Objeto~El oso tapa la luz.|Pared~Aparece una sombra.

21|El sonido nace de una vibración|🎵 ✋ 📦
Al tararear una nota suave, puedes sentir un pequeño movimiento en la garganta. Un movimiento rápido de ida y vuelta se llama vibración.
Vibra y suena|Cuando tarareas, algunas partes de tu garganta vibran y producen sonido. También vibra la tapa de una caja cuando la tocas suavemente. La vibración puede ser tan pequeña que cuesta verla.
Escuchar y sentir|El sonido viaja por el aire hasta los oídos. También puedes sentir vibraciones con la mano apoyada en una caja. Hazlo siempre con sonidos suaves y lejos de los oídos.
Dani apoya la mano en una caja de cartón vacía. Otra persona toca la tapa con un dedo y Dani siente un temblor breve. ¿Qué indica esa sensación?
Antes del toque, la caja estaba quieta.|Al tocar la tapa, el cartón se mueve muy rápido de ida y vuelta.|El pequeño temblor y el sonido coinciden con el toque en la caja.
La tapa vibró al recibir el toque. Esa vibración produjo un sonido y Dani pudo sentirla con la mano.
Con ayuda de alguien, apoya la mano en una caja y pide un toque suave en la tapa. Compara lo que notas antes, durante y después. También puedes describir el movimiento sin usar el oído.
Propón una observación de una caja que vibra al tocarla suavemente. Ofrece una forma de percibir el cambio por el tacto. Evita sonidos fuertes y objetos junto al oído.
¿Qué significa que la tapa vibra?|Se mueve de ida y vuelta rápidamente.|Se vuelve transparente.|Cambia de color.|Una vibración es un movimiento de ida y vuelta alrededor de una posición.
Completa con «vibra» o «pinta». Una tapa que tiembla al sonar ___.|vibra|Sientes un movimiento rápido.|Al vibrar, la tapa produce un sonido que puede viajar por el aire.
¿Qué práctica protege tus oídos durante la actividad?|Dar toques suaves lejos de los oídos.|Pegar la caja a una oreja.|Gritar dentro de la caja.|Una prueba con sonidos suaves y a distancia permite observar sin exponer el oído a ruidos fuertes.|Piensa en un volumen cómodo.
Una caja sonora|Sonido~Un toque suave.|Mano~Siento el temblor.|Caja~Vibra su tapa.

21|Energía para los objetos de casa|🔋 🔦 📻
Una linterna puede iluminar un camino y una radio puede contar noticias. Para funcionar, estos objetos necesitan energía.
¿De dónde la obtienen?|Algunos aparatos obtienen energía de las pilas que llevan dentro. Otros usan electricidad de la red. Hay equipos que aprovechan la luz del Sol. Identifica cada fuente con ayuda de un adulto, sin abrir ni conectar equipos.
¿Qué cambio producen?|Una linterna encendida produce luz. Una radio produce sonido y un ventilador mueve el aire. Las personas aprovechan estos cambios para ver, escuchar o refrescarse.
En un paseo familiar, la abuela lleva una linterna a pilas para ver un camino oscuro y una radio a pilas para oír las noticias. ¿Qué tienen en común y qué hacen diferente?
Identifica de dónde obtienen energía los dos aparatos. Ambos funcionan con pilas.|Piensa qué necesita la abuela para ver el camino. La linterna produce luz.|Recuerda para qué usa la radio. Su sonido permite oír las noticias.
Ambos usan energía de las pilas. La linterna ayuda a ver con su luz y la radio permite escuchar con su sonido.
Dibuja tres aparatos de casa sin tocarlos. Pregunta a un adulto de dónde obtienen energía y qué producen. Elige uno y cuenta cuándo conviene apagarlo.
Describe tres aparatos familiares sin pedir que el niño los manipule. Ayuda a distinguir la fuente de energía de la luz, el sonido o el movimiento que producen.
¿Qué cambio permite que una linterna ilumine el camino?|Produce luz.|Produce una voz.|Mueve una rueda.|La energía de la fuente permite que la linterna emita luz.
Completa con «sonido» o «hielo». Para oír noticias, una radio produce ___.|sonido|Lo percibes con los oídos.|La radio convierte parte de la energía que recibe en sonido.
¿Cómo averiguas qué fuente de energía usa un equipo sin correr riesgos?|Pregunto a una persona adulta.|Abro la parte de las pilas.|Pruebo distintos enchufes.|Una persona adulta puede explicar el equipo sin que tengas que tocar pilas o enchufes.|Puedes investigar haciendo preguntas.
Dos usos de la energía|Fuente~Pilas del aparato.|Linterna~Produce luz.|Radio~Produce sonido.
""")
block('Fuerzas y movimiento',"""
21|Empujar y jalar una caja|👐 📦 🤲
Cuando acercas una caja de juguetes a ti, puedes jalarla. Cuando la alejas con las manos, puedes empujarla. En los dos casos aplicas una fuerza.
Hacia dónde va la fuerza|Imagina una caja liviana en el suelo delante de ti. Al empujarla hacia delante haces fuerza para alejarla. Al sujetar un borde y jalarlo hacia ti haces fuerza para acercarla.
Cambios de movimiento|Una fuerza puede poner en movimiento un objeto, cambiar su dirección o ayudar a detenerlo. A veces hacemos fuerza y el objeto sigue quieto, como cuando otra persona lo sostiene en su lugar.
Santi tiene una caja vacía delante de él. Primero la aleja con las palmas. Después agarra un borde y la acerca a sus rodillas. ¿Qué hizo en cada momento?
Ubica a Santi como punto de partida para comparar cerca y lejos.|Observa el primer cambio. La caja se aleja cuando Santi usa las palmas.|En el segundo cambio la caja vuelve hacia él porque jala el borde.
Primero Santi empujó la caja y después la jaló hacia él. En cada acción cambió la dirección de su fuerza.
Con una caja pequeña y vacía en el suelo, siéntate y prueba un empujón suave y un jalón corto. Dibuja una flecha para cada movimiento. Deja libre el espacio.
Plantea un juego con una caja vacía, sin cargas ni objetos pesados. Describe dos movimientos desde la posición del niño y pide distinguir empujar de jalar.
Si sujetas una caja y la acercas a ti tirando del borde, ¿qué haces?|La jalas.|La pintas.|La iluminas.|Jalar del borde hacia ti aplica una fuerza para acercar la caja.
Elige «empujo» o «leo». Para alejar la caja con las palmas, la ___.|empujo|Haces fuerza hacia delante.|Empujar permite alejar una caja liviana situada delante de ti.
¿Qué puede pasar si empujas con suavidad una caja que alguien sujeta con firmeza?|La caja puede quedarse quieta.|La caja siempre sale rodando.|La caja cambia de material.|La otra persona también hace fuerza y puede mantener la caja en el mismo lugar.|Piensa en lo que hace la otra persona.
La caja de Santi|Empujo~La alejo de mí.|Observo~La caja se mueve.|Jalo~La acerco hacia mí.

20|¿Dónde avanza más el carrito?|🚗 🧣 📏
Un carrito puede recorrer distancias diferentes sobre un piso liso o sobre una tela. Para saber qué pasa, prepara una comparación que puedas repetir.
Una pregunta y una idea|Piensa en dos caminos en el suelo, uno liso y otro cubierto con una tela extendida. ¿En cuál crees que llegará más lejos el mismo carrito? Cuenta tu idea antes de probarla.
Una salida parecida|Una rampa baja de cartón sostenida por un adulto permite soltar el carrito desde la misma marca sin darle un empujón extra. Cambia solo el camino al final de la rampa. Mide con tiras iguales desde el final de la rampa hasta el lugar donde se detiene.
Mar suelta el mismo carrito desde la misma marca. En el suelo liso avanza seis tiras y sobre la tela avanza tres. ¿Qué camino le permitió avanzar más en esta prueba?
Comprueba dónde empieza la medida. En ambos casos es el final de la rampa.|Compara las seis tiras con las tres tiras del mismo tamaño.|El suelo liso permitió avanzar tres tiras más. Repite la prueba para ver si sucede de nuevo.
En esta prueba el carrito llegó más lejos sobre el suelo liso. La tela puede ofrecer mayor resistencia al movimiento.
Con un adulto y un carrito grande de juguete, prepara una rampa de cartón muy baja en el piso despejado. Repite dos veces por camino. Marca los finales con papel y recoge todo al terminar.
Simula dos ensayos del mismo carrito en un suelo liso y sobre tela. Usa distancias pequeñas en tiras iguales y pregunta qué variable debe permanecer sin cambios.
¿Qué ayuda a comparar dos caminos de manera justa?|Soltar el mismo carrito desde la misma marca.|Cambiar de carrito y de altura cada vez.|Dar un empujón extra en un camino.|Una salida semejante permite investigar mejor cómo influye el camino.
Elige «tela» o «piso». Si recorre 2 tiras sobre tela y 5 sobre el piso, avanza más sobre el ___.|piso|Compara 2 con 5.|Cinco tiras indican una distancia mayor que dos tiras iguales.
¿Por qué conviene repetir la prueba?|Para ver si el resultado se parece al anterior.|Para cambiar todas las cosas juntas.|Para elegir solo el dato que más gusta.|Repetir ayuda a descubrir si el resultado se mantiene o cambia entre intentos.|Piensa qué puedes comparar al tener dos intentos.
Un carrito, dos caminos|Salida~La misma marca.|Tela~Avanza 3 tiras.|Suelo liso~Avanza 6 tiras.
""")
block('Diseño, pruebo y mejoro',"""
22|Un puente de papel para un juguete|📄 🌉 🚗
En una maqueta del aula hay un río dibujado. Un carrito necesita pasar al otro lado. ¿Cómo puedes hacer que una hoja lo sostenga sin hundirse mucho?
Piensa antes de construir|Dibuja el río y dos apoyos bajos, uno en cada orilla. Piensa cómo colocar una hoja de papel de manera que llegue de un lado al otro. El carrito debe caber y el centro del puente debe quedar separado del río.
Cambia la forma del papel|Una hoja plana puede doblarse en el centro. Al hacer dos pliegues largos en los bordes hacia arriba formas una pista con paredes. Esa forma puede ayudar a que el papel resista mejor al doblarse. Pruébalo con el mismo juguete y los mismos apoyos.
Una hoja plana entre dos cuadernos se hundió hasta tocar el río dibujado. Con los bordes largos doblados hacia arriba sostuvo el mismo carrito sin tocar el río. ¿Qué diseño cumplió la meta?
Recuerda la meta. El papel debe sostener el carrito por encima del dibujo.|Compara las dos formas de la hoja. La plana tocó el río y la doblada mantuvo el espacio.|Revisa que la pista siga teniendo ancho para el carrito y que ambos extremos estén apoyados.
Funcionó el puente con los bordes doblados. Cambiar la forma del papel ayudó a sostener el carrito en esta maqueta.
Con un adulto, usa dos cuadernos bajos, una hoja y un juguete liviano sobre el piso. Dibuja dos diseños y prueba cada uno. Usa el puente solo para juguetes.
Propón una maqueta de un puente de papel entre dos cuadernos sobre el suelo, solo para un juguete ligero. Pide comparar una hoja plana y otra con bordes plegados y comentar qué mejorar.
¿Qué debes comprobar para saber si el puente funciona?|Si sostiene el juguete sin tocar el río.|Si tiene el color más bonito.|Si el dibujo del río tiene peces.|La meta del puente es mantener el juguete sobre el espacio del río.
Elige «bordes» o «colores». Para hacer dos paredes en la pista doblo los ___ del papel.|bordes|Son los lados largos de la hoja.|Al plegar los bordes hacia arriba se modifica la forma de la pista.
¿Qué mantienes igual al comparar dos formas del puente?|El juguete y la separación de los apoyos.|Un juguete más pesado en cada prueba.|Un río más ancho en cada prueba.|Conservar la carga y la distancia permite observar mejor el efecto del plegado.|Cambia solo la forma de la hoja.
Un puente en miniatura|Material~Una hoja de papel.|Cambio~Doblo dos bordes.|Prueba~¿Sostiene el carrito?

22|Un organizador para mis útiles|🖍️ 📦 ✏️
En una caja se mezclan crayones y lápices. Una separación interior puede ayudar a encontrar cada útil y volver a guardarlo sin perder tiempo.
¿Qué necesitamos?|Piensa en las personas que usarán el organizador. Los lápices deben caber y los crayones deben quedar en otro espacio. Antes de construir, dibuja la caja desde arriba y marca dónde irá cada grupo.
Una prueba de uso|Coloca dentro dos cajitas abiertas de cartón limpio, una para cada grupo. Prueba a guardar y sacar un útil. Si los lápices sobresalen demasiado o las cajas se mueven, busca una posición que funcione mejor.
En el primer organizador, los lápices no caben a lo ancho de la caja pero sí a lo largo. Los crayones caben en una cajita corta. ¿Qué cambio probarías?
Compara los lápices con el lado largo de la caja antes de guardar las piezas.|Reserva un espacio largo para los lápices y coloca la cajita de crayones al lado.|Guarda y saca un útil de cada grupo. Comprueba que siguen separados después de usarlos.
Colocaría los lápices a lo largo y los crayones en su cajita. La prueba final es poder sacar y guardar ambos sin mezclarlos.
Con un adulto, reúne cajas de cartón limpias, abiertas y sin grapas. Sin cortar, prueba dos maneras de colocarlas. Pide a alguien que encuentre un crayón y devuélvalo a su lugar.
Ayuda a diseñar una caja organizadora con envases de cartón ya abiertos. Pide dibujar dos distribuciones y juzgarlas según si los útiles caben y se encuentran fácilmente.
¿Qué dato necesitas para reservar un espacio a los lápices?|El largo de los lápices.|La hora del recreo.|El color del patio.|El espacio debe tener suficiente longitud para que quepan los lápices.
Elige «separados» o «mezclados». En dos cajitas distintas, lápices y crayones quedan ___.|separados|Cada grupo tiene su lugar.|Dos espacios distintos ayudan a mantener cada grupo de útiles junto.
¿Cómo puedes probar si el organizador es fácil de usar?|Pido a alguien que saque y guarde un crayón.|Solo cuento los dibujos de la tapa.|Dejo la caja cerrada y vacía.|Una prueba de uso muestra si se identifica el espacio y si resulta fácil devolver el útil.|Imagina una acción de la hora de dibujo.
Cada útil en su lugar|Crayones~Una cajita corta.|Organizo~Dos espacios.|Lápices~Un lado largo.

22|Un cartel que se mantiene de pie|📃 ⛺ 👀
En la feria escolar de Huancayo se necesitan carteles para nombrar los trabajos. El reto es que un cartel de cartulina se vea bien y quede de pie sin que nadie lo sujete.
Imagina la base|Un borde delgado puede hacer que una hoja vertical se caiga. Si doblas una cartulina por la mitad como una tienda de campaña, dos bordes pueden tocar la mesa y formar una base más ancha.
Revisa y mejora|Dibuja el mensaje en una cara y abre un poco el doblez. Comprueba si el cartel se sostiene y si se ve el dibujo desde delante. Si queda muy acostado, acerca un poco los bordes sin perder estabilidad.
El primer cartel se cae al soltarlo. El segundo se sostiene abierto como una tienda, pero el dibujo quedó dentro. ¿Qué harías para cumplir las dos condiciones?
Recuerda que el cartel debe mantenerse de pie y mostrar el dibujo.|Conserva la forma de tienda que funcionó para sostenerlo.|Invierte el doblez para que el dibujo mire hacia fuera. Colócalo otra vez y revisa las dos condiciones.
El cartel puede quedar como una tienda con el dibujo hacia fuera. Al soltarlo debe seguir de pie y el dibujo debe verse desde delante.
Dobla una cartulina limpia con ayuda de un adulto. Haz un símbolo grande para una mesa de lectura. Prueba dos aperturas de la base y pregunta qué posición se ve mejor.
Plantea un cartel de mesa hecho con una cartulina doblada sin herramientas. Pide proponer un diseño y comprobar dos metas, que se sostenga y que el dibujo quede visible.
¿Qué forma puede ayudar a sostener el cartel por sí solo?|Un pliegue que forme dos apoyos.|Un dibujo más pequeño en la cara interior.|Una hoja vertical sobre un solo borde fino.|Los dos apoyos separados dan al cartel una base más ancha.
Elige «fuera» o «dentro». Para mostrar el dibujo, lo dejo mirando hacia ___.|fuera|Piensa en quien mira el cartel de frente.|La cara exterior permite ver el dibujo sin abrir el cartel.
El cartel se sostiene y el dibujo está oculto. ¿Qué falta revisar?|Que se vea el mensaje.|El color del techo.|La cantidad de mesas del patio.|Un cartel útil tiene que sostenerse y comunicar lo que muestra.|Recuerda el segundo requisito del diseño.
Cartel para la feria|Material~Cartulina con dibujo.|Forma~Como una tienda.|Prueba~Se sostiene y se ve.
""")
assert len(items)==15 and len({r['id'] for r in items})==15 and len({r['title'] for r in items})==15
for row in items:
    assert row['extras'][0]['answers'][0] in row['extras'][0]['q'].lower()
    assert 'lámina' not in str(row).lower()
    for pic in row['iconos']:
        nm='-'.join(f'{ord(c):x}' for c in pic if ord(c)!=0xfe0f)
        if (root/'node_modules/@twemoji/svg').is_dir():assert (root/'node_modules/@twemoji/svg'/(nm+'.svg')).is_file(),(pic,nm)
p=root/'content/peru/series/g01ct_materia.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print(len(items),'fichas de Ciencia y Tecnología',len(items)*3,'ejercicios',len(items)*3,'pictogramas')
