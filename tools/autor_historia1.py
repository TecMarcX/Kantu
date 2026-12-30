"""Personal Social de 1.º de primaria, historias y patrimonio del Perú."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
base=next(x for x in json.loads((root/'content/colegio/lessons.json').read_text()) if x['id']=='c0113')
refs={
'arch':('Archivo General de la Nación · Archivos y memoria del Perú','https://www.gob.pe/agn'),
'bnp':('Biblioteca Nacional del Perú · BNP Digital','https://bibliotecadigital.bnp.gob.pe/'),
'visit':('Ministerio de Cultura · Visitas virtuales','https://visitavirtual.cultura.pe/'),
'mus':('Ministerio de Cultura · Museos en Línea','https://museos.cultura.pe/'),
'peru':('Ministerio de Cultura · Pueblo Shipibo-Konibo y diseño kené','https://bdpi.cultura.gob.pe/pueblos/shipibo-konibo'),
'chan':('UNESCO · Zona arqueológica de Chan Chan','https://whc.unesco.org/es/list/366'),
'caral':('Ministerio de Cultura · Zona Arqueológica Caral','https://www.gob.pe/caral'),
}
refs.update({'chanoff': ('Ministerio de Cultura · Zona Arqueológica Chan Chan', 'https://patrimoniomundial.cultura.pe/sitiosdelpatrimoniomundial/zona-arqueol%C3%B3gica-chan-chan'), 'we': ('PROMPERÚ · Puno y la festividad de la Candelaria', 'https://www.peru.travel/es/destinos/puno'), 'hsma1': ('UCV (2026) · Marinera norteña e identidad en La Libertad', 'https://alicia.concytec.gob.pe/vufind/Record/UCVV_154b8765fc1ffffd611048d69227fdd7'), 'hscu3': ('Ministerio de Cultura (2024) · El Inti Raymi y el lienzo del centinela', 'https://alicia.concytec.gob.pe/vufind/Record/MCUL_34867a44bf87eae3dbcd13bbb449ef9f'), 'hsca2': ('PUCP (2026) · Danza e identidad en la Candelaria de Puno', 'https://alicia.concytec.gob.pe/vufind/Record/PUCP_6213d19feed3cdf277105e01a5369b16'), 'hsta2': ('PUCP (2025) · Tradiciones en el arte de Taquile', 'https://alicia.concytec.gob.pe/vufind/Record/RPUC_e7335153666ff1d9267009b443c7a480'), 'inti': ('EMUFEC del Cusco · Inti Raymi, Fiesta del Sol', 'https://www.emufec.gob.pe/inti-raymi')})
def sources(codes):
    src=[s for s in base['sources'] if s['name'].startswith('MINEDU')]
    src.append(dict(name='MINEDU · Desempeños de 1.º de primaria (PDF, pág. 94, 124 MB)',url='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page=94'))
    return src+[dict(name=refs[key][0],url=refs[key][1]) for key in codes.split()]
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
        items.append(dict(id=f'g01psh{i:02}',grade=1,subject='Personal Social',competency=base['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Usa personajes inventados. Evita pedir datos personales o fotos. Espera su respuesta antes de darle pistas.',quiz=choice(quiz,[2,1,0,2,0,1,1,2,0,1,2,0,2,0,1][i-1]),extras=[extra1,choice(choice2,[1,2,2,0,1,2,0,1,1,0,1,2,0,2,0][i-1],True)],diagram=diag,iconos=icons.split(),sources=sources(comp)))
block('Huellas de mi historia',"""
arch|Dos voces para un recuerdo|👵 🧑 🎤
Si dos personas te cuentan el mismo día, cada una puede recordar un detalle distinto. Escuchar ambas voces ayuda a completar la historia.
Lo que alguien vivió|Un testimonio es lo que cuenta una persona sobre algo que vio, escuchó o vivió. Para conocer una experiencia, haz una pregunta sencilla como «¿Qué recuerdas de ese día?».
Detalles que se juntan|Compara qué recuerdan las dos personas. Una puede contar dónde estaban y otra qué hicieron allí. Si los recuerdos no coinciden, pregunta por otra pista sin decidir a la fuerza.
La abuela de Luz recuerda «En tu primer día de clase llevaste una mochila verde». Su tío dice «Ese día saludaste a tu maestra con una sonrisa». ¿Qué sabemos al juntar las dos voces?
Identifica el hecho compartido. Ambos hablan del primer día de clase de Luz.|Guarda el dato de la abuela sobre la mochila.|Añade lo que observó el tío sobre el saludo.
Según esos recuerdos, Luz llevó una mochila verde y saludó sonriendo a su maestra el primer día de clase.
Pregunta a dos personas de confianza por un momento alegre que compartieron. Dibuja algo que ambas recuerden y un detalle que solo una haya contado. También puedes usar personajes de un cuento.
Da dos testimonios cortos de un mismo primer día de escuela. Pide encontrar un dato común y otro que aporte solo una persona.
¿Quién da un testimonio sobre una actuación del aula?|Quien cuenta lo que vio al asistir.|Quien inventa una actuación futura.|Quien escoge un disfraz sin conocer el hecho.|Una persona que asistió puede contar lo que vio y oyó.
Elige «dos» o «una». Si escucho a Rita y a José, tengo ___ voces.|dos|Cuenta a las personas que hablan.|Rita aporta una voz y José aporta otra.
Un familiar recuerda la música y otro el baile de la misma fiesta. ¿Qué haces?|Junto ambos detalles.|Borro el recuerdo de la música.|Digo que nadie estuvo allí.|Una fiesta puede tener música y baile. Cada voz añade una parte.|Piensa si ambas cosas pudieron ocurrir.
Un día de clase|Abuela~Mochila verde.|Tío~Saludo con sonrisa.|Junto~El primer día de Luz.

arch bnp|Lo que cuenta una fotografía|📷 🎂 ❓
Una foto conserva una parte de un momento. Mirarla con atención permite separar los detalles que aparecen de las cosas que todavía necesitamos averiguar.
Lo que está a la vista|Imagina una foto donde dos personas sonríen junto a una torta. Puedes describir la torta y las sonrisas. Hay detalles que quedan fuera de la imagen, como quién tomó la foto.
Lo que queda por preguntar|Una fecha al dorso o el relato de alguien que estuvo allí pueden dar más información. Si la imagen no indica un lugar ni una fecha, puedes decir «Todavía no lo sé».
En una foto sin fecha se ve a una niña junto a una torta con velas. Leo dice que la fiesta fue un domingo. ¿Cómo podría comprobarlo?
Describe la pista visible. Aparecen una niña, una torta y velas.|Busca una fecha, un calendario o un mensaje que indique el día. En esta foto faltan.|Pregunta a alguien que estuvo allí o busca una invitación de la misma fiesta con el día anotado.
La foto sola no permite saber si fue domingo. Una invitación de esa fiesta o un testimonio puede aportar el dato.
Con permiso, observen una foto familiar sin enviarla a nadie. También sirve un dibujo inventado. Di dos cosas visibles y una pregunta que la imagen deje abierta.
Describe una fotografía ficticia de una celebración en Perú sin fecha visible. Pide separar lo que se observa de lo que habría que preguntar a alguien presente.
Una foto muestra una pelota sobre el pasto. ¿Qué puedes afirmar directamente?|Hay una pelota sobre el pasto.|El partido terminó empatado.|La foto se tomó un martes.|La ubicación de la pelota aparece en la imagen. El día y el marcador requieren otras pistas.
Elige «fecha» o «color». Para saber en qué día se tomó una foto busco la ___.|fecha|Busca un dato del calendario.|La fecha ubica el momento de la fotografía.
¿Qué pregunta puede aclarar quién hizo una foto familiar?|¿Quién tomó esta foto?|¿Cuántas ventanas veo?|¿Cuál es mi fruta preferida?|Preguntar por quien tomó la foto puede identificar a la persona detrás de la cámara.|Buscas a quien usó la cámara.
Una foto sin fecha|Observo~Una niña en la foto.|Veo~Una torta con velas.|Pregunto~¿Qué día fue?

mus|Un objeto guarda una historia|📻 🔋 👂
Un objeto que ya se dejó de usar puede dar pistas sobre la vida cotidiana de otra época. Su forma y los recuerdos de quienes lo usaron se complementan.
Busca señales de uso|Una radio antigua puede tener una perilla para elegir la estación y una rejilla por donde sale el sonido. Su aspecto permite hacer preguntas sobre la manera de escuchar noticias.
Pregunta por las personas|Una radio guardada no te dice quién se reunía a escucharla. Una persona que usó la radio puede explicar qué escuchaban y en qué momento del día.
Rita ve una radio antigua a pilas en un estante. Su abuelo cuenta «Escuchábamos las noticias del valle al desayunar». ¿Qué pista aporta el abuelo que no aparece en la radio?
Identifica el objeto del relato. Es una radio.|La radio permite saber que servía para escuchar sonidos.|El abuelo añade qué escuchaban y a qué hora del día, al desayunar.
El abuelo recuerda que escuchaban noticias del valle durante el desayuno. Esos datos ayudan a conocer una costumbre de su hogar.
Con un adulto, mira un objeto antiguo sin encenderlo ni abrirlo. Pregunta para qué servía y dibuja una escena de su uso. Puedes elegir un objeto de un museo virtual.
Presenta un objeto antiguo como una radio a pilas y un testimonio corto de quien la usaba. Pide distinguir las pistas del objeto y las del relato.
¿Quién puede contar para qué usaba una radio antigua en su casa?|Una persona que la usó.|Quien nunca oyó hablar de ella.|Un dibujo de una radio sin palabras.|Alguien que la utilizó puede recordar situaciones concretas de uso.
Elige «radio» o «silla». En el relato escuchaban las noticias por la ___.|radio|Busca el aparato que produce sonido.|La radio permite escuchar voces, música y noticias.
¿Qué pregunta investiga una costumbre del hogar?|¿En qué momento escuchaban la radio?|¿Cuántos dedos tengo?|¿Cuánto falta para mañana?|Preguntar cuándo usaban la radio ayuda a conocer cómo organizaban su día.|Busca una acción que se repetía.
La radio de casa|Objeto~Radio del estante.|Pista~Funcionaba con pilas.|Recuerdo~Noticias al desayunar.

arch|Crecí y aprendí algo nuevo|👟 👐 🎀
Hay cambios que se notan en lo que ya puedes hacer. Una historia personal también cuenta quién te acompañó y qué te ayudó a aprender.
Reconozco un cambio|Piensa en una tarea cotidiana. Tal vez antes necesitabas ayuda para guardar los colores y hoy puedes hacerlo con menos apoyo. Cada persona aprende a su propio ritmo.
Busco una razón|Para explicar el cambio, recuerda una pista sobre cómo aprendiste. Practicar, observar a otra persona o encontrar una forma distinta de hacer la tarea pueden ayudar.
Cuando Isa era más pequeña pedía ayuda para atar sus pasadores. Su tía le enseñó con dos lazos y practicaron juntas. Ahora Isa los ata sola. ¿Qué cambió y qué la ayudó?
Ubica la tarea. Isa quería atar sus pasadores.|Compara la ayuda que necesitaba con lo que hace en el presente.|Recupera dos pistas sobre el aprendizaje. La tía mostró los lazos y las dos practicaron.
Isa aprendió a atar sus pasadores. El ejemplo de su tía y la práctica la ayudaron a hacerlo por sí misma.
Dibuja una habilidad que hayas aprendido con otras personas o con un apoyo. Cuenta cómo era al empezar y qué te ayudó. Puedes usar una historia inventada.
Plantea un aprendizaje cotidiano con una dificultad inicial, un apoyo y un cambio observado. Invita a explicar el cambio respetando los distintos ritmos de aprendizaje.
¿Qué dato explica cómo aprendió Isa?|Practicó con su tía.|Los zapatos eran azules.|El suelo tenía baldosas.|Practicar los lazos con alguien que sabía hacerlos la ayudó a aprender.
Completa con «práctica» o «ventana». Repetir una tarea para aprender es una forma de ___.|práctica/practica|Lo intentas varias veces.|La práctica ayuda a conocer mejor los pasos.
¿Qué frase muestra un cambio en una habilidad?|Antes me ayudaban a abrocharme y hoy puedo hacerlo.|Mi chompa tiene botones.|Tengo una chompa verde.|Compara cómo se hacía la misma tarea en dos momentos.|Busca algo que se aprendió a hacer.
Atar los pasadores|Al principio~Pedía ayuda.|Aprendí~Practiqué dos lazos.|Hoy~Puedo atarlos.

arch|La memoria de una receta|🌽 🥣 👪
Algunas familias conservan una receta y la adaptan con el tiempo. Escuchar cómo la preparan dos generaciones ayuda a conocer qué cambió y qué se conserva.
Una costumbre compartida|Una persona puede aprender una receta de alguien mayor y luego enseñarla a otra. A veces se mantiene el ingrediente principal o el día en que se comparte el plato.
Una nueva manera de hacerla|Una familia puede usar una herramienta distinta o cambiar un ingrediente por otro que encuentra más cerca. Pregunta el motivo del cambio y evita suponer que en todas las casas ocurre lo mismo.
En una familia de Cusco, la abuela recuerda que desgranaban el choclo a mano para la sopa del domingo. Su hija cuenta que ahora compran choclo desgranado para ahorrar tiempo. ¿Qué se conserva?
Reconoce el plato y el día que comparten ambos relatos.|Compara cómo llega el choclo a la cocina. Antes lo desgranaban y ahora lo compran listo.|Identifica el motivo mencionado por la hija. Quieren ahorrar tiempo.
Se conserva la sopa con choclo del domingo. Cambió la manera de conseguir los granos para ahorrar tiempo.
Pregunta a dos personas por una comida que recuerden. Sin cocinar, dibuja un ingrediente que conserven y una cosa que haya cambiado. Si sus platos son distintos, describe esa diferencia.
Crea dos relatos ficticios sobre una comida familiar peruana transmitida entre generaciones. Pide localizar una costumbre que continúa y la razón de un cambio. No propongas cocinar.
Una familia sigue comiendo sopa de choclo los domingos. ¿Qué se conserva?|La costumbre de compartir esa sopa el domingo.|La obligación de usar la misma olla.|La edad de las personas.|Se repite el plato en el mismo día de la semana aunque puedan cambiar otros detalles.
Elige «tiempo» o «ruido». Según la hija, compran el choclo desgranado para ahorrar ___.|tiempo|Recuerda la razón que contó.|Ya no necesitan separar los granos uno por uno en casa.
¿Cómo puedes comprobar por qué cambió una receta?|Pregunto a quienes la preparaban.|Adivino por el color del plato.|Imagino que todas las familias comen igual.|Quienes prepararon la receta pueden contar sus propios motivos.|Busca una voz que conozca la historia.
Sopa de domingo|Ingrediente~Choclo en granos.|Plato~Sopa de choclo.|Costumbre~Domingo en familia.
""")
block('Tiempo y memoria del barrio',"""
arch|Un calendario de la escuela|📅 🖍️ 🎪
Un calendario permite recuperar el día en que ocurrió una actividad. Puedes marcar una fecha con un dibujo y volver a ella para contar lo que pasó.
Día y mes|Cada mes tiene casillas con números que indican los días. Para contar cuándo ocurrió algo, busca el número y el nombre del mes. El día 5 de mayo y el 5 de junio son fechas distintas.
Un día de referencia|Si señalas el día de hoy, la casilla del día anterior indica ayer y la del siguiente indica mañana. Esas palabras van cambiando a medida que pasan los días.
En el calendario del aula la feria fue el 8 de junio. Hoy es 9 de junio. ¿Qué día fue la feria si contamos desde hoy? ¿Qué fecha será mañana?
Localiza el día 9 de junio como el día de hoy.|Retrocede un día hasta el 8. Ese día fue la feria.|Avanza un día desde el 9. Llegas al 10 de junio.
La feria fue ayer, 8 de junio. Mañana será 10 de junio.
Dibuja tres casillas de días seguidos y marca en la del medio una actividad del aula. Imagina que estás en la última casilla y cuenta cuándo hiciste la actividad.
Presenta tres días seguidos del mismo mes con una feria ficticia en el primero. Cambia el día que se toma como hoy y pide explicar cuándo fue la feria.
Si hoy es 12 de abril, ¿qué fecha fue ayer?|11 de abril|13 de abril|12 de mayo|Ayer es el día inmediatamente anterior. Al retroceder desde el 12 llegas al 11.
Elige «ayer» o «mañana». Si hoy es 6 de mayo, el 7 de mayo será ___.|mañana|Avanza un día desde el 6.|El día que sigue a hoy se llama mañana.
¿Qué dato distingue el 4 de marzo del 4 de abril?|El mes|El número de día|La cantidad de dibujos|Ambas fechas tienen el número 4. Los meses son diferentes.|Escucha la palabra que cambia.
La feria del aula|Hoy~9 de junio.|Marco~Busco el día 8.|Feria~Fue ayer.

bnp|Lo que duró una actividad|🎨 🕐 🗓️
Algunas cosas se hacen en un momento y otras toman muchos días. Para comparar su duración, pregunta cuándo empezó y cuándo terminó cada actividad.
Un rato o varios días|Un aplauso puede durar muy poco. Pintar un mural entre toda la clase puede ocupar varias jornadas. El comienzo y el final nos ayudan a calcular cuánto duró cada cosa.
Días de trabajo|Si trabajamos el lunes, el martes y el miércoles, contamos tres días de trabajo. Conviene marcar los días en que realmente se hizo la actividad, sobre todo cuando hubo descansos.
En una escuela de Huancayo, la clase pintó un mural el lunes, martes y miércoles. El jueves todos aplaudieron al verlo terminado. ¿Qué duró más, pintar el mural o el aplauso breve?
Nombra los días en que pintaron. Son lunes, martes y miércoles.|Cuenta cada día de pintura una vez. Fueron tres días de trabajo.|Compara esas jornadas con el aplauso breve que dieron el jueves.
La pintura duró más. Trabajaron en ella tres días y aplaudieron solo un momento.
Dibuja una actividad del colegio que dure un rato y otra que tome varios días. Pregunta a dos personas cómo recuerdan el comienzo y el final de una de ellas.
Presenta dos actividades escolares de distinta duración, una muy corta y otra que tomó varias jornadas. Pide comparar y justificar usando las pistas del relato.
¿Qué actividad del relato ocupó tres días de trabajo?|Pintar el mural|Aplaudir al final|Mirar el reloj|Los tres días de pintura fueron lunes, martes y miércoles.
Completa con «poco» o «mucho». Frente a tres días de pintura, un aplauso breve dura ___ tiempo.|poco|Un aplauso breve termina pronto.|La duración del aplauso es mucho menor.
Una clase ensayó el lunes y el viernes. Descansó los demás días. ¿Cuántos días ensayó?|Dos|Cinco|Siete|Se cuentan solo los días que tuvieron ensayo, el lunes y el viernes.|Señala las dos jornadas mencionadas.
El mural de la clase|Actividad~Pintar juntos.|Un rato~Aplaudir al final.|Varios días~Tres días de pintura.

arch mus|Cambios en el camino a la escuela|🌧️ 🛤️ 🏫
Un mismo camino puede cambiar con los años. Para saber qué pasó, compara relatos o imágenes del mismo lugar y busca una explicación del cambio.
Reconozco el lugar|Una esquina, un árbol grande o la puerta de una escuela pueden ayudar a reconocer un sitio en dos imágenes distintas. Observa qué sigue en su lugar y qué apareció con el tiempo.
Pregunto por el motivo|Ver una vereda nueva indica un cambio. Para conocer la razón de la obra, pregunta a personas que lo recuerden o revisa un aviso de la comunidad. Distingue sus palabras de tus propias ideas.
En dos dibujos fechados de la entrada de una escuela aparece el mismo árbol. En el más antiguo hay tierra y en el reciente hay una vereda. Una vecina cuenta que se hizo para caminar sin pisar barro cuando llovía. ¿Qué cambió y por qué?
Ubica el árbol y la puerta en las dos escenas para reconocer el lugar.|Compara el suelo. Donde había tierra ahora se ve una vereda.|Recupera el motivo que contó la vecina. La gente quería caminar sin pisar barro.
Apareció una vereda junto al árbol. Según la vecina, la construyeron para evitar el barro de los días de lluvia.
Con una persona adulta, elige un lugar público conocido y pregunta qué ha cambiado allí. Haz dos dibujos sin señalar tu casa ni datos de tu ruta personal.
Inventa dos vistas de una misma entrada de escuela en el Perú. Mantén un elemento y cambia otro. Ofrece un testimonio sobre la razón y pide separar las pistas.
¿Qué se conserva en los dos dibujos de la entrada?|El mismo árbol|La vereda nueva|El camino de tierra sin cambios|El árbol aparece en ambas vistas y permite reconocer el lugar.
Elige «vereda» o «laguna». Para caminar sin pisar barro construyeron una ___.|vereda|Es una parte del camino para peatones.|Según el relato, la vereda facilita el paso en días de lluvia.
¿De dónde conocemos el motivo de la obra en esta historia?|Del relato de la vecina|Del color de la puerta|Del tamaño de las hojas|Los dibujos muestran un cambio. La vecina explica por qué se hizo.|Recuerda quién mencionó la lluvia.
El camino del barrio|Problema~Barro con la lluvia.|Cambio~Una vereda nueva.|Lugar~Cerca de la escuela.

mus visit|Armamos un museo del aula|🏫 🏷️ 🖼️
Un museo reúne y cuida objetos que ayudan a contar historias. En el aula se puede preparar una muestra de dibujos sobre cómo era la escuela en otros años.
Elijo una pista|Un cuaderno antiguo, una foto autorizada o el dibujo de un objeto pueden aportar información. Pregunta quién lo utilizó y para qué servía. Si desconoces la fecha, deja esa pregunta abierta.
Una tarjeta para visitar|Junto a cada dibujo coloca un aviso corto. Di qué representa, para qué se usaba y quién contó la historia. Una copia dibujada permite compartir el recuerdo sin mover el objeto original.
Para el museo, Elena dibuja una campana. Un antiguo profesor contó que la hacían sonar para anunciar el recreo. No recuerda el año. ¿Qué puede poner en la tarjeta?
Nombra lo que se ve en el dibujo. Es una campana escolar.|Añade su uso según el profesor. Anunciaba el recreo.|Aclara de dónde procede el dato y deja la fecha como desconocida.
«Campana escolar. Anunciaba el recreo, según un antiguo profesor. Año por averiguar».
Con un adulto, explora un museo virtual del Ministerio de Cultura. Escoge una pieza, dibújala y explica un dato de su descripción. Señala una pregunta que te quede.
Ayuda a crear una tarjeta de museo escolar sobre una campana antigua. Distingue un dato del testimonio y una fecha desconocida. Invita a presentar la tarjeta en voz alta.
¿Qué información ayuda a entender para qué servía la campana?|Anunciaba el recreo.|El dibujo tiene un borde azul.|El papel es pequeño.|El uso de la campana era avisar a la escuela que empezaba el recreo.
Elige «museo» o «mercado». Un lugar que conserva y muestra objetos de la historia es un ___.|museo|Tiene piezas y avisos que explican su historia.|Los museos conservan objetos y comunican lo que se conoce sobre ellos.
¿Qué haces si no conoces el año de una pieza?|Indico que falta averiguarlo.|Pongo el año que más me gusta.|Copio la fecha de cualquier otra pieza.|Dejar la pregunta abierta permite buscar una pista real.|Una fecha necesita una fuente.
Una pieza del aula|Lugar~Nuestra escuela.|Tarjeta~Campana del recreo.|Muestra~Dibujo de la pieza.
""")
block('Patrimonio y tradiciones del Perú',"""
chanoff chan|Chan Chan y sus muros de tierra|🏛️ 🧱 👀
En la provincia de Trujillo, en La Libertad, se conserva parte de Chan Chan. Fue una gran ciudad del pueblo chimú. Sus muros permiten conocer algo de la vida del pasado.
La tierra como pista|Las personas que construyeron Chan Chan usaron tierra para levantar muros. Una parte de sus paredes tiene figuras en relieve. Observar esos detalles ayuda a conocer los materiales y el trabajo de quienes vivieron allí.
Cuidar para aprender|Un sitio antiguo es parte del patrimonio que compartimos. En una visita, sigue el recorrido permitido y observa los muros sin tocarlos. Puedes dibujar un detalle para recordarlo y dejar la pieza en su lugar.
En una visita imaginaria, Ana observa figuras en un muro de Chan Chan. Quiere mostrarlas al salón sin dañar el lugar. ¿Qué puede hacer y qué contaría?
Reconoce el lugar. Es una antigua ciudad del pueblo chimú en La Libertad.|Observa desde el camino permitido las formas que sobresalen de la pared.|Dibuja el detalle sin tocar el muro y cuenta que la construcción se hizo con tierra.
Ana puede llevar un dibujo al aula y explicar que observó figuras en un muro de tierra de Chan Chan.
Con ayuda de un adulto, mira la ficha de Chan Chan del Ministerio de Cultura. Haz un dibujo de un detalle visible y di qué parte proviene de la imagen y cuál del texto.
Describe una visita imaginaria a Chan Chan con un muro de tierra y un relieve. Pide explicar qué pistas deja el muro y cómo observarlo con respeto.
¿De qué material se levantaron los muros antiguos de Chan Chan?|Tierra|Plástico|Vidrio moderno|La tierra fue un material de construcción de esta antigua ciudad chimú.
Completa con «Chimú» o «Lima». Chan Chan fue una ciudad del pueblo ___.|chimú/chimu|Su nombre empieza con «chi».|El pueblo chimú tuvo en Chan Chan una ciudad muy importante.
¿Qué acción ayuda a conservar un muro antiguo durante la visita?|Observarlo desde el recorrido autorizado.|Escribir el nombre en el muro.|Llevarse un pedacito de tierra del muro.|Seguir el recorrido sin tocar los muros protege las huellas del pasado.|Puedes dibujar lo que observas.
Una ciudad del pasado|Lugar~Chan Chan.|Material~Muros de tierra.|Cuidado~Observo sin tocar.

peru|El kené y la memoria de un pueblo|🌿 🧵 🏺
El pueblo Shipibo-Konibo de la Amazonía peruana conserva un arte de diseños llamado kené. Sus líneas y formas pueden verse en telas, cerámicas y otros objetos.
Una tradición viva|En muchas familias, artistas con experiencia enseñan a otras personas a realizar los diseños. Aprender mirando, practicando y escuchando mantiene vivo ese conocimiento. Cada artista puede crear una obra propia.
Un nombre que importa|El kené expresa una manera de comprender el mundo. En el Perú fue reconocido como Patrimonio Cultural de la Nación en 2008. Al contar su historia, nombra al pueblo y a la persona creadora cuando conozcas su nombre.
Una artista Shipibo-Konibo cuenta que aprendió el kené observando a su madre y que hoy comparte ese saber con su hija. ¿Cómo pasa el conocimiento entre las tres personas?
Ubica a la madre que enseñó a la artista.|La artista observó y practicó los diseños hasta aprender.|Ahora comparte lo aprendido con su hija. Reconoce el saber que continúa.
El conocimiento pasó de la madre a la artista y de la artista a su hija. Las tres participan en la historia de una tradición viva.
Con una persona adulta, consulta la ficha del pueblo Shipibo-Konibo del Ministerio de Cultura. Busca la palabra kené y explica con tus palabras a qué se refiere. Reconoce su origen al compartirlo.
Cuenta una historia ficticia de aprendizaje familiar del kené del pueblo Shipibo-Konibo. Pide identificar quién enseña y quién aprende. Evita inventar significados de diseños específicos.
¿Con qué pueblo se relaciona el arte del kené?|Shipibo-Konibo|Un grupo inventado de la escuela|Un equipo de fútbol|El kené es un arte de diseños del pueblo Shipibo-Konibo de la Amazonía.
Completa con «kené» o «reloj». El arte de diseños de este relato se llama ___.|kené/kene|Su nombre comienza con la letra k.|La palabra kené nombra este arte de diseños.
¿Qué acción mantiene viva una tradición?|Compartir el saber con quienes desean aprender.|Borrar el nombre de sus creadores.|Decir que nadie la practica hoy.|Cuando se comparte y practica un saber, otras personas pueden continuarlo.|Recuerda a la artista y a su hija.
El arte del kené|Origen~Amazonía peruana.|En telas~Diseños con líneas.|En cerámica~Formas que se unen.

we hsta2|Tejidos de la isla de Taquile|🌊 🧶 🧢
En la isla de Taquile, en el lago Titicaca, muchas personas practican el arte textil. Los tejidos cuentan parte de la historia de esta comunidad de Puno.
Una prenda y su historia|Un chullo tejido abriga la cabeza. Para conocer su historia también podemos preguntar quién lo tejió, dónde aprendió esa persona y cómo se usa la prenda. Una sola mirada no responde todas las preguntas.
Aprender de otras personas|Las personas que tejen pueden compartir técnicas y recuerdos con quienes vienen aprendiendo. Si dos prendas tienen colores diferentes, ambas pueden formar parte de una tradición. Conviene escuchar a sus creadores.
En una historia de Taquile, un tejedor muestra un chullo y dice «Aprendí a tejer con mi papá». ¿Qué sabemos por la prenda y qué conocemos por sus palabras?
Observa el chullo. Puedes reconocer una prenda tejida que cubre la cabeza.|Escucha la frase del tejedor. Nombra a la persona que le enseñó.|Une las pistas para explicar la historia de esa prenda.
El chullo permite observar el tejido. El relato indica que el tejedor aprendió de su papá.
Elige una prenda que tengas permiso de observar. Pregunta cómo fue hecha o de dónde llegó. Compara la información visible con la que aporta una persona que conoce su historia.
Presenta un chullo de Taquile y un testimonio ficticio de quien lo tejió. Pide diferenciar detalles visibles de datos que se conocen solo al escuchar el relato.
¿En qué lago se encuentra la isla de Taquile?|Titicaca|Un estanque del aula|Un río de la costa|La isla está en el lago Titicaca, en Puno.
Elige «chullo» o «vaso». La prenda tejida que abriga la cabeza es un ___.|chullo|Busca el nombre del gorro del relato.|Un chullo es una prenda que cubre la cabeza y suele tener orejeras.
¿Qué pregunta permite conocer cómo se aprendió el tejido?|¿Quién te enseñó a tejer?|¿Cuántas sillas hay aquí?|¿Qué hora es?|La respuesta puede mostrar cómo se comparte un saber entre personas.|Pregunta por la persona que enseñó.
Una prenda de Taquile|Lugar~Lago Titicaca.|Trabajo~Tejer con hilo.|Prenda~Un chullo.

hsma1|Un pañuelo en la marinera norteña|🎵 🕺 👋
La marinera norteña es una danza en pareja vinculada a lugares como La Libertad. En ella podemos observar pasos, gestos y pañuelos que se mueven con la música.
Observar una danza|Una foto muestra una posición de quienes bailan y algunos objetos que usan. Para conocer cómo se mueven los pañuelos, podemos mirar una presentación o escuchar a alguien que la presenció.
Lo que continúa|Algunas personas conocen la danza en casa, en una academia o durante una celebración. Preguntar cómo la aprendieron permite descubrir la historia de esa práctica sin suponer que todas las familias la viven de la misma forma.
En Trujillo, Omar ve una foto de dos personas bailando con pañuelos. Su tía explica que los movían al compás de la música. ¿Qué dato añade el testimonio?
Observa qué se distingue en la imagen. Hay una pareja con pañuelos.|Una sola foto muestra un instante y no permite escuchar la música.|La tía recuerda el ritmo y cuenta cómo movían los pañuelos al bailar.
La foto permite reconocer los pañuelos. La tía añade que se movían al compás de la música.
Pregunta a una persona de confianza si recuerda una danza de su localidad. Dibuja qué objeto o gesto menciona y anota quién le enseñó a bailar, si lo sabe.
Describe una fotografía imaginaria de marinera norteña y una frase de una persona que asistió. Pide diferenciar lo que se puede ver de lo que se conoce por el relato.
¿Qué objeto aparece en las manos de la pareja del relato?|Un pañuelo|Una lámpara|Una mochila|En el ejemplo de marinera norteña, la pareja mueve pañuelos con la música.
Completa con «pareja» o «caja». En la marinera norteña dos personas bailan en ___.|pareja|Son dos personas que danzan juntas.|Bailar en pareja significa que dos personas participan juntas en la danza.
¿Qué permite escuchar el ritmo de una presentación pasada?|Una grabación con sonido.|Una foto sin sonido.|El color de un pañuelo.|La grabación conserva sonidos que una foto fija por sí sola no reproduce.|Piensa qué fuente puedes oír.
Marinera norteña|Escucho~Música de la danza.|Observo~Bailan en pareja.|Gesto~Mueven el pañuelo.
""")
block('Celebraciones y memoria',"""
we hsca2|La Candelaria en Puno|📍 🎭 🥁
En Puno, la festividad de la Virgen de la Candelaria reúne a muchas personas en febrero. Algunas participan en actos religiosos, otras en danzas, música o preparativos.
Voces de una celebración|Una bailarina puede contar cómo se preparó para la danza. Una persona que observó la fiesta puede recordar los trajes y la música. Escuchar a ambas ayuda a saber qué pasó en distintos momentos.
Una memoria compartida|Las familias y los grupos participantes conservan recuerdos de distintos años. Muchas personas aprenden los pasos, preparan trajes o ensayan con otras. Cada persona puede vivir la fiesta de forma diferente.
En dos relatos imaginarios de Puno, Julia cuenta «Ensayamos la danza muchas tardes». Daniel recuerda «Ese día vi los trajes y escuché los tambores». ¿Quién habla de los preparativos y quién cuenta lo que vio en la fiesta?
Escucha la palabra «ensayamos». Julia practicó los pasos para la presentación.|Daniel habla de lo que vio y oyó durante la fiesta.|Relaciona las dos voces. Los ensayos ayudan a preparar la presentación que después ve el público.
Julia cuenta los preparativos y Daniel recuerda el día de la fiesta. Sus voces ayudan a conocer dos momentos de la celebración.
Con ayuda de alguien mayor, observa una imagen de la Candelaria en una fuente sobre Puno. Describe un detalle visible y prepara una pregunta para quien haya participado.
Inventa los testimonios de una persona que preparó un traje y otra que asistió a la Candelaria en Puno. Pregunta qué aporta cada relato sin atribuir la misma experiencia a todo el Perú.
¿En qué lugar se desarrolla la celebración de este relato?|Puno|Tacna|Piura|El relato trata de la festividad de la Virgen de la Candelaria en Puno.
Elige «ensayo» o «despedida». Practicar la danza antes de presentarla es un ___.|ensayo|Los pasos se practican con anticipación.|El ensayo permite preparar la presentación.
¿Qué detalle del relato de Daniel se conoce por el oído?|El sonido de los tambores.|El color del traje.|La forma de una máscara.|Los tambores producen un sonido que se puede escuchar durante la celebración.|Busca lo que se escucha.
La Candelaria|Lugar~Puno en febrero.|Fiesta~Trajes y danzas.|Música~Sonido de tambores.

inti hscu3|Inti Raymi, la Fiesta del Sol|☀️ 📆 🎭
En el Cusco se presenta el Inti Raymi cada 24 de junio. Su nombre se relaciona con la Fiesta del Sol. La celebración de hoy recuerda una festividad de la época inca.
Una representación actual|Personas de nuestro tiempo preparan personajes, palabras y movimientos para representar una celebración del pasado. Un visitante puede contar cómo fue la presentación que vio.
Huellas de épocas diferentes|Una foto de la presentación actual permite ver el vestuario usado ese día. Para averiguar cómo se celebraba en tiempos de los incas, los investigadores consultan también relatos antiguos y otras huellas del pasado.
Pedro ve una fotografía del Inti Raymi tomada el 24 de junio de 2025. Dice que la cámara retrató la época de los incas. ¿Qué pista le ayudaría a corregir su idea?
Revisa la fecha de la fotografía. Se tomó en el año 2025.|Recuerda que el Inti Raymi se representa hoy en el Cusco.|Distingue el momento de la foto de la época del pasado que recuerda la presentación.
La cámara registró una presentación de 2025. Los personajes representan una festividad de un pasado mucho más lejano.
Con ayuda de un adulto, consulta la página de EMUFEC del Cusco. Busca la fecha del Inti Raymi y marca el día y el mes en un calendario de papel.
Cuenta una visita imaginaria al Inti Raymi en el Cusco. Ayuda a distinguir una foto actual de la celebración y el pasado que se representa. Pregunta qué pista aporta la fecha.
¿Qué fecha se asocia con la presentación del Inti Raymi en el Cusco?|El 24 de junio|El 1 de enero|El 25 de diciembre|La presentación de la Fiesta del Sol en el Cusco tiene lugar el 24 de junio.
Elige «Sol» o «Mar». El Inti Raymi se conoce como la Fiesta del ___.|sol|Busca el astro que ilumina el día.|El nombre Fiesta del Sol recuerda el sentido de esta celebración.
¿Qué muestra directamente una foto tomada en una representación de este año?|Cómo fue la representación de este año.|Una escena fotografiada en época inca.|Todo lo sucedido hace muchos siglos.|Una fotografía registra un instante de la época en que se tomó, aunque los personajes representen otra época.|Mira cuándo se tomó la foto.
Inti Raymi en el Cusco|Recuerda~La Fiesta del Sol.|Fecha~24 de junio.|Escena~Personajes de hoy.
""")
assert len(items)==15 and len({r['id'] for r in items})==15 and len({r['title'] for r in items})==15
for row in items:
    assert row['extras'][0]['answers'][0].lower() in row['extras'][0]['q'].lower()
    assert row['competency']=='Construye interpretaciones históricas' and row['grade']==1
    for pic in row['iconos']:
        nm='-'.join(f'{ord(c):x}' for c in pic if ord(c)!=0xfe0f)
        if (root/'node_modules/@twemoji/svg').is_dir():assert (root/'node_modules/@twemoji/svg'/(nm+'.svg')).is_file(),(pic,nm)
p=root/'content/peru/series/g01ps_historia.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print(len(items),'fichas de Personal Social',len(items)*3,'ejercicios',len(items)*3,'pictogramas')
