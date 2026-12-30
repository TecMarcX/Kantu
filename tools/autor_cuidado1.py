from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
school=json.loads((root/'content/colegio/lessons.json').read_text())
base=next(v for v in school if v['id']=='c0130')
def sources(code):
    refs=base['sources'].copy()
    refs.append(dict(name='MINEDU · Desempeños de 1.º de primaria (PDF, pág. 330, 124 MB)',url='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page=330'))
    if code=='priv':refs.append(dict(name='Perú · Autoridad Nacional de Protección de Datos Personales',url='https://www.gob.pe/anpd'))
    if code=='paz':refs.append(next(v for r in school for v in r['sources'] if 'Cómo actuar ante el ciberacoso' in v['name']))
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
        items.append(dict(id=f'g01trp{i:02}',grade=1,subject='Competencias transversales',competency=base['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Usa papel, personajes y datos imaginarios. Evita pedir cuentas, mensajes reales o información personal. Espera la respuesta del niño junto a un adulto.',quiz=choice(quiz,[2,1,0,2,0,1,1,2,0,1,2,0,2,0,1][i-1]),extras=[extra1,choice(choice2,[1,2,2,0,1,2,0,1,1,0,1,2,0,2,0][i-1],True)],diagram=diag,iconos=icons.split(),sources=sources(comp)))
block('Mi información en la pantalla',"""
priv|La dirección se queda en privado|🏠 🔒 🙋
La dirección de una casa permite localizarla. En un juego de clase puedes hablar de lugares imaginarios sin decir dónde vives.
Datos de mi vida|El nombre de la calle donde vives y el número de tu casa son datos personales. Si una pantalla pide esa información, deja el espacio vacío y consulta a quien te cuida.
Un ejemplo inventado|Para crear un cuento, usa un lugar de fantasía como el Bosque de las Nubes. Un adulto puede ayudarte a revisar que no aparezcan datos reales.
Una actividad propone inventar dónde vive un dragón. ¿Conviene poner la dirección de tu casa o una cueva imaginaria?
Recuerda que el personaje es inventado.|Elige un lugar que sirva para el cuento sin señalar una vivienda real.|Pide a un adulto que revise tu idea.
Una cueva imaginaria sirve para el dragón y mantiene en privado la dirección de tu hogar.
Dibuja una isla de fantasía en papel. Ponle un nombre inventado sin incluir datos de tu casa ni de tu escuela.
Presenta dos lugares para un cuento infantil, uno imaginario y otro que pediría revelar el domicilio. Pregunta cuál protege la privacidad.
¿Qué dato permite ubicar tu vivienda?|La dirección de tu casa|El color de un dragón|El nombre de una nube inventada|La dirección indica un lugar real y debe cuidarse.
Elige «privado» o «público». Mantengo el número de mi casa en ___.|privado|Es información de tu hogar.|Proteger ese dato ayuda a cuidar a quienes viven allí.
¿Qué haces si un juego pide tu dirección?|Dejo el campo vacío y consulto a un adulto de confianza.|La escribo enseguida.|Doy la dirección de otra familia.|Un adulto puede ayudarte a decidir qué hacer sin revelar datos de ninguna familia.|Puedes hacer una pausa.
Mi casa se cuida|Dato~La dirección.|Decisión~La guardo en privado.|Apoyo~Consulto a un adulto.

priv|Un personaje para el aula digital|🐢 ⭐ 🛡️
Un avatar es un dibujo que puede representar a una persona en una actividad digital. Puedes crear uno en papel con una forma o un animal.
Elijo una imagen|Una tortuga, una estrella o una montaña pueden servir para reconocer una ficha de juego. Elige una imagen que te guste y que no se burle de nadie.
Un nombre de juego|Para una actividad ficticia, inventa un apodo con dos palabras, como «Tortuga Azul». Evita usar nombre completo, edad, escuela o dirección. En clase sigue las indicaciones del docente.
Luz prepara una ficha de juego. Tiene un dibujo de una tortuga. ¿Qué nombre inventado puede usar sin contar datos personales?
Observa el animal de la ficha.|Añade una característica imaginaria, como una estrella en su caparazón.|Combina esas palabras y revisa el nombre con un adulto.
«Tortuga Estrella» permite reconocer el dibujo sin mencionar datos de Luz.
En una hoja dibuja un personaje y crea un nombre de dos palabras. Pide a un adulto revisar si el nombre protege tu información.
Propón tres avatares infantiles de animales del Perú. Pide elegir un nombre de juego sin usar nombres reales ni datos de la escuela.
¿Cuál es un nombre de juego que evita datos personales?|Cóndor Alegre|Mi nombre y apellido reales|Mi nombre con mi dirección|Cóndor Alegre combina un animal con una característica imaginaria.
Elige «avatar» o «calle». Un dibujo que me representa en un juego es un ___.|avatar|Es la imagen de tu personaje.|El avatar representa al participante en la actividad.
¿Qué detalle conviene dejar fuera del apodo?|La escuela a la que asistes|Un color de fantasía|Una estrella inventada|El nombre de la escuela puede indicar dónde estudias.|Busca un dato de tu vida real.
Una ficha de juego|Animal~Tortuga.|Detalle~Una estrella.|Nombre~Tortuga Estrella.

priv|Mi contraseña es una llave privada|🔑 💬 🧑
Una contraseña ayuda a cuidar el acceso a una cuenta. En primero, una persona adulta de confianza te acompaña cuando hace falta entrar a una actividad.
Una petición inesperada|Si alguien pide una contraseña en un chat, evita escribirla o decirla en voz alta. Un mensaje que parece de un amigo también se puede consultar con un adulto.
Pido apoyo|Si ya compartiste una clave por error, cuenta de inmediato lo ocurrido a quien te cuida. Esa persona puede ayudarte a proteger la cuenta. Pedir ayuda es una buena decisión.
En una historia, un jugador ofrece un premio a cambio de una contraseña. ¿Qué puede hacer Leo?
Detecta el dato que le piden. Es una clave privada.|Detén la conversación sin escribir la contraseña.|Avisa a una persona adulta de confianza y muestra el aviso si es seguro hacerlo.
Leo protege la contraseña y solicita ayuda. Un premio anunciado en pantalla no justifica compartir la clave.
Dibuja una llave de papel como recordatorio de privacidad. Practica cómo pedir ayuda sin escribir ninguna contraseña real.
Cuenta una historia inventada en la que alguien ofrece un premio por una contraseña. Pide una decisión segura sin solicitar claves ni ejemplos de ellas.
¿Qué dato debes proteger si alguien ofrece un premio?|La contraseña|Un nombre de animal imaginario|El color del cielo|La contraseña permite acceder a una cuenta y debe mantenerse privada.
Elige «clave» o «silla». Otra palabra para contraseña es ___.|clave|Se usa para entrar a una cuenta.|Una clave de acceso es información privada.
¿Y si un personaje ya compartió su clave por error?|Avisa de inmediato a quien lo cuida.|Espera en secreto.|La envía a más jugadores.|Un adulto puede ayudar a proteger la cuenta y solucionar el problema.|Se puede pedir ayuda incluso después de un error.
Una llave privada|Cuido~Mi contraseña.|Mensaje~No envío la clave.|Ayuda~Aviso a quien me cuida.

priv|Si escribe alguien desconocido|📨 ✋ 👪
En una pantalla puede aparecer un mensaje de alguien a quien no conoces. Detente y busca a una persona adulta de confianza para decidir qué hacer.
Una conversación inesperada|Un nombre simpático o una figura amistosa no prueban quién escribe. Evita responder preguntas sobre tus horarios, el lugar donde estudias o quién está contigo.
Sin secretos que preocupan|Si alguien te pide guardar la conversación en secreto, puedes contárselo a quien te cuida. Si esa persona no está disponible, busca otro adulto de confianza.
Un desconocido pregunta a Sol a qué hora sale del colegio y le pide no contarlo. ¿Cómo puede protegerse?
Reconoce que el horario es un dato de su vida diaria.|Evita responder al mensaje o seguir la conversación.|Busca a un familiar o docente de confianza y cuéntale lo sucedido.
Sol puede dejar el mensaje sin responder y pedir ayuda. Tiene derecho a contar lo que le preocupa.
Representa con muñecos cómo acudir a un adulto ante un mensaje extraño. Usa solo frases inventadas y evita dar horarios reales.
Inventa un mensaje de desconocido que pida datos de la rutina escolar. Pide ensayar una frase para contar lo ocurrido a un adulto.
¿A quién puedes acudir por un mensaje que te preocupa?|A una persona adulta de confianza|A otro desconocido en el chat|Solo a quien escribió el mensaje|Una persona adulta de confianza puede acompañarte y tomar medidas de cuidado.
Elige «ayuda» o «premio». Si un mensaje me preocupa, pido ___.|ayuda|Busca a alguien que te cuide.|Pedir ayuda permite compartir la preocupación con una persona responsable.
¿Qué haces si alguien pide guardar un secreto que te incomoda?|Se lo cuento a un adulto de confianza.|Obedezco siempre al desconocido.|Le doy más datos para que se calme.|Puedes hablar de lo que te preocupa aunque alguien te pida callarlo.|Tu cuidado es importante.
Un mensaje extraño|Aparece~Alguien desconocido.|Pausa~Evito responder.|Apoyo~Hablo con mi familia.
""")
block('Nos comunicamos con cuidado',"""
paz|Palabras amables en la pantalla|💬 💡 ✏️
Un mensaje escrito también puede alegrar o hacer sentir mal a otra persona. Antes de compartirlo, pide a un adulto que lo lea contigo.
Hablo del trabajo|Si una idea de un cuento te confunde, pregunta por esa parte. Puedes decir «¿Me explicas el final?». Así comentas el trabajo sin poner apodos a quien lo hizo.
Leo antes de enviar|Escucha el mensaje como si te lo hubieran enviado a ti. Si suena a burla, prueba una frase más amable. En estas prácticas basta con escribir en papel.
Rosa quiere comentar que no entendió un dibujo del grupo. ¿Cómo puede pedir una explicación sin burlarse?
Identifica qué parte le causó duda.|Convierte esa duda en una pregunta sobre el dibujo.|Revisa con un adulto si la frase invita a explicar.
Rosa podría escribir «¿Me cuentas qué pasa en esta parte del dibujo?». Es una pregunta amable sobre la obra.
En papel, inventa un comentario para un dibujo de un personaje. Lee la frase con un adulto antes de decidir si quieres cambiarla.
Muestra dos mensajes ficticios sobre un dibujo, uno amable y otro poco claro. Invita a redactar una pregunta respetuosa sin enviar mensajes.
¿Qué comentario pide una explicación sin burlarse?|¿Me explicas el final?|Tu trabajo es horrible.|Nadie quiere ver eso.|Preguntar por el final permite aclarar el cuento sin insultar a su autor.
Elige «leer» o «romper». Antes de compartir un mensaje puedo volverlo a ___.|leer|Compruebo cómo suena.|Releer permite cambiar palabras que puedan herir.
¿Qué puedes cambiar si una frase parece una burla?|Las palabras para preguntar con amabilidad.|El nombre del otro niño por un apodo ofensivo.|La frase por otra que insulte más.|Una pregunta respetuosa comunica la duda sin provocar una burla.|Busca una frase que invite a responder.
Un mensaje amable|Pienso~Tengo una duda.|Idea~Puedo preguntar.|Escribo~¿Me lo explicas?

paz|Detengo una burla sin repetirla|😟 🚫 🤝
Si alguien se burla de un compañero en una actividad digital, puedes ayudar sin copiar el mensaje ni participar en la burla.
Evito ampliarla|Compartir una burla hace que más personas la vean. Aunque otra persona la haya escrito, puedes decidir no reenviarla ni añadir risas.
Busco apoyo|Cuenta a un adulto de confianza lo que viste. Puedes acompañar a quien recibió el mensaje y preguntar si quiere ayuda para hablar con el docente.
En el chat escolar simulado se ríen de la forma de hablar de Lía. Un compañero quiere reenviar la burla a otro grupo. ¿Qué alternativa tiene?
Piensa cómo se sentiría Lía si más personas vieran la burla.|Evita compartirla o añadir comentarios de risa.|Pide apoyo al docente y ofrece compañía a Lía.
El compañero puede evitar el reenvío y acudir al docente. Acompañar a Lía ayuda sin difundir el mensaje.
Practica con títeres una frase para ofrecer compañía a un personaje que recibió una burla. No repitas insultos ni uses nombres reales.
Simula una burla escolar sin reproducir insultos. Pide dos formas de apoyar a la persona afectada sin reenviar el mensaje.
¿Qué acción evita que la burla se extienda?|Dejarla sin reenviar|Copiarla en otro grupo|Mandarla a más personas|Evitar el reenvío limita la difusión del mensaje que hace daño.
Completa con «apoyo» o «burla». A quien se siente mal puedo ofrecerle ___.|apoyo|Piensa en acompañar.|Apoyar incluye escuchar y acudir juntos a un adulto.
¿Qué frase ofrece compañía?|¿Quieres que hablemos con la profesora?|Todos deberían reírse.|Lo mandaré a otros grupos.|La pregunta ofrece ayuda y permite que la otra persona exprese lo que necesita.|Busca una propuesta amable.
Corto la burla|Noto~Alguien está triste.|Evito~No reenvío la burla.|Apoyo~Acudimos al docente.
""")
block('Decisiones en el aula digital',"""
priv|Reviso a quién va mi mensaje|✉️ 👩‍🏫 👥
Una actividad puede mostrar el nombre de la docente o el de todo el grupo. Antes de compartir un trabajo, comprueba con un adulto quién lo recibiría.
Una persona o varias|Un mensaje para la profesora puede contener una pregunta que solo quieres hacerle a ella. En cambio, una felicitación de clase puede estar pensada para varias personas.
Una pausa para revisar|En papel, dibuja el nombre del destinatario encima de un mensaje de práctica. Si aparece otro nombre, espera y pide ayuda. No hace falta enviar nada de verdad para aprender.
En una pantalla de papel, Diego quiere hacer una pregunta a su profesora. Arriba dice «Toda la clase». ¿Qué debe revisar?
Identifica a quién quiere preguntar Diego. Es su profesora.|Compara con el nombre de arriba. «Toda la clase» incluye a muchas personas.|Detén el envío y pide a un adulto que ayude a identificar el destinatario correcto.
Diego debe comprobar que el mensaje esté dirigido a su profesora antes de compartirlo.
Dibuja dos sobres, uno para una profesora inventada y otro para el grupo del cuento. Decide dónde pondrías una pregunta individual y una felicitación colectiva.
Crea dos sobres de práctica, uno dirigido a una docente y otro al aula. Pide elegir dónde iría una pregunta individual sin abrir ninguna aplicación.
¿Quién podría leer un mensaje dirigido a toda la clase?|Las personas del grupo de clase|Solo la profesora|Solo quien lo escribió|Un mensaje de grupo se comparte con sus integrantes.
Elige «grupo» o «lápiz». Varias personas de la clase forman un ___.|grupo|Piensa en los compañeros reunidos.|Un grupo tiene varios integrantes.
Si el nombre del destinatario no coincide con el que buscabas, ¿qué haces?|Espero y reviso con un adulto.|Envío sin comprobar.|Lo mando a todos para probar.|La revisión evita que el mensaje llegue a alguien distinto de quien se esperaba.|Todavía puedes detener el envío.
Un mensaje con destino|Mensaje~Una duda de Diego.|Quiero~Solo la profesora.|Reviso~¿Dice todo el grupo?

priv|Una voz también necesita permiso|🎤 ✋ 📝
Un audio puede conservar la voz de una persona. En las actividades escolares, las personas deben poder decidir si desean que su voz se grabe.
Preguntar antes|En una dramatización, pregunta si cada participante quiere que se registre su voz. Una persona puede actuar sin aceptar una grabación. El docente debe comprobar los permisos que correspondan.
Otra forma de participar|Si alguien prefiere que no se grabe su voz, pueden representar el cuento en vivo o hacer dibujos. Compartir una grabación requeriría una revisión adicional con el adulto responsable.
La clase inventa una historia. Mar quiere representar un personaje y pide que no graben su voz. ¿Cómo puede participar?
Reconoce las dos decisiones de Mar. Quiere actuar y prefiere evitar la grabación.|Propón representar el cuento en vivo sin grabar.|Comprueba que todos conozcan el acuerdo antes de empezar.
Mar puede actuar en una presentación sin grabación. El grupo también puede hacer dibujos para recordar la escena.
Ensaya un cuento breve con personajes de papel, sin grabar. Dibuja una alternativa para recordar la historia.
Plantea una actuación escolar ficticia donde un personaje no desea que se registre su voz. Pide una alternativa de participación sin grabaciones.
¿Qué decisión permite a Mar actuar como desea?|Hacer la presentación en vivo sin grabarla.|Grabarla a escondidas.|Obligarla a dejar el grupo.|Actuar en vivo permite participar sin conservar una grabación de su voz.
Elige «permiso» o «premio». Antes de grabar la voz de otra persona se pide ___.|permiso|La persona puede decidir.|Pedir permiso permite saber si acepta o prefiere otra opción.
¿Cómo puede recordarse la escena sin guardar voces?|Con dibujos de los personajes.|Con una grabación secreta.|Con un audio sin consultar.|Los dibujos permiten representar el cuento sin registrar las voces del grupo.|Piensa en lápices y papel.
Un cuento en vivo|Propuesta~¿Quieren grabar?|Elección~Prefiero que no.|Alternativa~Hacemos dibujos.

priv|Un botón ofrece un premio|🎁 ⏸️ 🧑
Cuando aparece una oferta inesperada en una pantalla, puedes detenerte. Un botón brillante y una cuenta regresiva pueden hacer que quieras tocarlo sin pensar.
Un mensaje con apuro|Algunos avisos usan palabras como «ahora» o «última oportunidad». Eso no obliga a aceptar. Deja el aviso sin tocar y busca a quien acompaña la actividad.
Un adulto revisa|Una persona adulta puede comprobar si el aviso corresponde a la tarea o si incluye una compra. Evita pulsar botones de pago o escribir datos para recibir regalos.
En una práctica de lectura aparece «¡Gana una corona! Toca aquí ahora. Quedan diez segundos». La tarea era leer un cuento. ¿Qué hace Amaro?
Recuerda el propósito de la actividad. Amaro estaba leyendo un cuento.|Reconoce que el premio y el límite de tiempo son inesperados.|Deja el aviso sin tocar y enseña la pantalla a un adulto de confianza.
Amaro puede esperar y pedir apoyo aunque termine la cuenta regresiva. Un premio anunciado no obliga a participar.
En papel, inventa un aviso con una estrella y la palabra «ahora». Practica cómo detenerte y explicar a un adulto qué apareció.
Describe un botón ficticio que anuncia un premio durante una lectura. Pide identificar la señal de apuro y practicar una pausa sin visitar enlaces.
¿Qué palabra del aviso intenta crear apuro?|Ahora|Cuento|Lápiz|«Ahora» intenta que actúes de inmediato. Puedes tomarte tiempo y pedir ayuda.
Elige «pausa» o «compra». Ante una oferta inesperada hago una ___.|pausa|Primero me detengo.|Pausar la actividad permite revisar con un adulto qué apareció.
¿Qué haces si la oferta pide pulsar un botón de pago?|Dejo el botón sin tocar y aviso a un adulto.|Pago para probar.|Escribo datos de otra persona.|Una compra debe revisarla la persona adulta responsable.|No tienes que aceptar una oferta.
Un aviso sorpresa|Oferta~Aparece un premio.|Pausa~Dejo el botón quieto.|Revisión~Consulto con un adulto.

priv|Una tableta de uso compartido|📱 ⏳ 🔄
En algunas escuelas varias personas usan la misma tableta en turnos distintos. Cuidar el equipo incluye respetar los trabajos y el tiempo de los demás.
Preparo el turno|Con un adulto, acuerden cuánto durará cada turno y qué actividad pueden usar. Dejen los líquidos lejos de la tableta y colóquenla sobre una mesa estable.
Entrego con cuidado|Al terminar, pide al docente que te ayude a guardar tu actividad y cerrar el espacio personal si corresponde. Si aparece el trabajo de otra persona, evita abrirlo o cambiarlo y avisa.
Al empezar su turno, Rosa ve un cuento que escribió otro compañero y quedó abierto. Quiere crear uno nuevo. ¿Qué puede hacer?
Reconoce que el cuento pertenece a otra persona.|Evita escribir encima, borrarlo o leerlo en voz alta.|Avisa al docente y pide ayuda para iniciar tu propia actividad.
Rosa puede esperar a que el docente proteja el trabajo anterior y prepare un espacio nuevo.
Simula una tableta con dos hojas de papel. Una representa el trabajo anterior y otra el nuevo. Practica pedir el cambio sin escribir encima de la primera.
Prepara un juego de turnos con una tableta de papel y un cuento ajeno abierto. Pregunta cómo conservarlo y empezar un trabajo nuevo con el docente.
¿Qué haces si aparece el trabajo de otra persona?|Aviso al docente antes de cambiar algo.|Lo borro para empezar.|Cambio el título por mi nombre.|Cada trabajo pertenece a quien lo creó. Un adulto puede ayudar a protegerlo.
Elige «turno» o «secreto». El tiempo acordado para usar la tableta es mi ___.|turno|También habrá un momento para otra persona.|El turno organiza el uso compartido del equipo.
¿Dónde conviene apoyar la tableta al trabajar?|En una mesa estable y sin bebidas cerca.|Sobre una mochila que se mueve.|Al borde de una mesa mojada.|Una base firme y seca ayuda a cuidar el equipo compartido.|Busca una superficie segura.
Una tableta compartida|Equipo~Mesa estable.|Tiempo~Cumplo mi turno.|Cambio~Guardo con ayuda.

paz|Reconozco quién creó una idea|💡 🖍️ 🏷️
En un cuento digital, una persona puede inventar la historia y otra hacer los dibujos. Reconocer cada aporte ayuda a contar cómo trabajó el grupo.
Cada quien aporta|Antes de mostrar un trabajo, recuerden quién inventó las escenas, quién dibujó y quién revisó. Pregunten al docente cómo reconocer la colaboración sin publicar datos personales.
Un permiso diferente|Mencionar a alguien como creador no reemplaza el permiso para usar su trabajo. Si una persona no quiere compartir su dibujo, pueden crear otro con materiales propios.
Lila escribió un cuento y Joel dibujó el paisaje para la actividad. Ambos aceptan mostrarlo solo en clase con apodos de juego. ¿Cómo reconocen las dos tareas?
Identifica quién creó el cuento y quién dibujó el paisaje.|Elijan con el docente apodos que ambos acepten para la actividad.|Indiquen qué hizo cada personaje y mantengan la presentación dentro del grupo acordado.
Pueden escribir «Cuento de Colibrí. Dibujo de Río» si son los apodos elegidos por Lila y Joel. Cada aporte queda reconocido.
Con dos muñecos, inventa un cuento de una línea y un dibujo. Prepara una tarjeta de papel que indique qué aportó cada personaje.
Presenta una creación escolar ficticia en pareja. Pide proponer créditos con apodos inventados y explicar por qué se necesita permiso para mostrar la obra.
¿A quién se reconoce por el paisaje del ejemplo?|A Joel, que lo dibujó.|A quien encontró el archivo.|Solo a quien leyó el cuento.|Joel hizo el dibujo y por eso se reconoce su aporte.
Elige «dibujo» o «cuento». Lila escribió la historia, es decir, el ___.|cuento|Recuerda qué parte creó Lila.|Lila escribió el cuento y Joel preparó la imagen.
¿Qué haces si alguien no desea que se comparta su dibujo?|Respeto su decisión y preparo otra imagen propia.|Lo publico con mi nombre.|Lo comparto sin avisar.|La persona puede decidir sobre su creación. Un dibujo propio permite seguir la actividad.|Busca una alternativa que respete el permiso.
Un cuento en pareja|Idea~Historia de Colibrí.|Imagen~Dibujo de Río.|Autoría~Dos aportes distintos.
""")
assert len(items)==11 and len({r['id'] for r in items})==11
for row in items:
    assert row['extras'][0]['answers'][0].lower() in row['extras'][0]['q'].lower()
    for pic in row['iconos']:
        nm='-'.join(f'{ord(c):x}' for c in pic if ord(c)!=0xfe0f)
        if (root/'node_modules/@twemoji/svg').is_dir():assert (root/'node_modules/@twemoji/svg'/(nm+'.svg')).is_file(),(pic,nm)
p=root/'content/peru/series/g01tr_cuidado.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print(len(items),'fichas de Competencias transversales',len(items)*3,'ejercicios',len(items)*3,'pictogramas')
