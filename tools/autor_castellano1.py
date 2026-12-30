from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
school=json.loads((root/'content/colegio/lessons.json').read_text())
base=next(v for v in school if v['id']=='c0125')
support=next(v for v in school if v['id']=='c0118')
def sources(code):
    refs=[r for r in base['sources'] if 'Kit de' not in r['name']]
    refs.append(dict(name='MINEDU · Escritura de palabras en 1.º (PDF, pág. 202, 124 MB)',url='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page=202'))
    refs.extend(x for x in support['sources'] if 'Glosario multilingüe' in x['name'] or (code=='aim' and 'aimara' in x['name'].lower()))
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
        items.append(dict(id=f'g01cse{i:02}',grade=1,subject='Castellano como segunda lengua',competency=base['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Permite responder primero en la lengua del hogar o con gestos. Modela en castellano sin inventar traducciones. Pide escribir una sola palabra y espera el intento.',quiz=choice(quiz,[2,1,0,2,0,1,1,2,0,1,2,0,2,0,1][i-1]),extras=[extra1,choice(choice2,[1,2,2,0,1,2,0,1,1,0,1,2,0,2,0][i-1],True)],diagram=diag,iconos=icons.split(),sources=sources(comp)))
block('Palabras para participar en clase',"""
cs|Firmo como un personaje|🧸 📛 ✍️
Puedes firmar una tarjeta de juego con el nombre de un personaje. Escucha cómo se llama, busca su nombre entre varios modelos y copia solo esa palabra.
¿Quién firma?|Una familia puede contar historias en la lengua que usa en casa. Para el juego, inventen un personaje y pidan a una persona adulta que escriba su nombre tal como lo eligieron.
Una inicial grande|Mira el modelo «Luna». Empieza con L mayúscula. Copia el nombre al pie de la tarjeta y compara las letras con el ejemplo.
El oso de un cuento se llama Lino. Hay dos tarjetas, «Lino» y «Luna». ¿Qué palabra copias para firmar como el oso?
Escucha el nombre del oso y repítelo si deseas.|Las dos palabras empiezan con L. Busca la que sigue con i y termina con o.|Copia «Lino» al final de la tarjeta y compárala con el modelo.
La firma es «Lino». La primera letra se escribe con mayúscula porque es su nombre.
Elige un nombre inventado para un muñeco. Pide a alguien que lo escriba en una tarjeta. Firma como el personaje en otra hoja usando ese modelo.
Ofrece dos nombres ficticios que empiecen con la misma letra. Presenta a un personaje y pide elegir y copiar su firma sin solicitar nombres personales.
El personaje se llama Mila. ¿Qué firma coincide?|Mila|Milo|Mula|Mila se escribe con i después de la M y termina en a.
Copia el nombre del oso. Elige «Lino» o «Luna».|lino|Termina con o.|El personaje del ejemplo se llama Lino.
¿Qué forma empieza con mayúscula como el modelo «Sol»?|Sol|sol|soL|Sol lleva S mayúscula al inicio cuando es el nombre del personaje.|Mira la primera letra.
La firma del oso|Personaje~Un oso de cuento.|Modelo~Lino|Firma~Copio Lino.

aim|Una palabra en dos lenguas|🗣️ ☀️ 📖
En un aula se pueden escuchar varias lenguas. Una página de palabras compartidas permite anotar cómo nombran las familias algo que conocen.
Primero nombro|Piensa en el Sol. Puedes decir su nombre en la lengua de tu hogar, señalar una imagen o hacer un gesto. Pide que te lean «sol» en castellano y observa sus tres letras.
Dos espacios para escuchar|En una página separen un espacio para el castellano y otro para la lengua que la familia quiera compartir. Para escribir una palabra en otra lengua, consulten a alguien que la conozca.
En una clase de Puno se prepara una página sobre el astro que ilumina el día. En la parte de castellano hay que elegir «sol» o «sal». ¿Cuál escribes?
Reconoce de qué se habla. Es el Sol que se ve de día.|Escucha «sol» y «sal». Fíjate en la vocal del medio.|Copia s, o y l en el espacio de castellano.
La palabra que corresponde es «sol». La letra del medio es o.
Con permiso, pregunta a alguien que hable aimara u otra lengua cómo nombra el Sol. Puedes escuchar sin escribir esa palabra. En el espacio de castellano copia «sol».
Presenta una página con espacio para dos lenguas de un aula del Perú. Da el modelo sol en castellano y deja la otra palabra a una persona conocedora de la lengua.
¿Qué palabra en castellano nombra al astro que ilumina el día?|Sol|Sal|Sopa|«Sol» tiene una o en el centro y nombra el astro de la actividad.
Completa la palabra «s_l» de esta actividad con «o» o «a».|o|Recuerda cómo suena «sol».|Al poner o entre s y l se forma «sol».
¿A quién puedes preguntar cómo escribir una palabra en otra lengua?|A una persona que conozca esa lengua.|A alguien que inventa sonidos al azar.|A quien nunca ha oído la palabra.|Una persona conocedora puede mostrar la palabra y explicar cómo se usa.|Busca a quien sepa hablarla y escribirla.
Palabras del aula|Escucho~La lengua de casa.|Castellano~sol|Comparto~Una página común.

cs|Mi voto en una palabra|⚽ 🪢 🗳️
El aula va a elegir un juego. Para votar puedes escribir una sola palabra tomada de una lista que todos conocen.
Las opciones|Una persona adulta lee las opciones «pelota» y «soga». Puedes indicar con un gesto cuál prefieres y buscar la palabra junto a su imagen.
Un voto por persona|Copia solo la opción que elegiste en un papel. Comprueba que coincida con el modelo. Después los votos se pueden juntar y contar.
A Eva le gustaría saltar soga. En el cartel aparecen «pelota» y «soga». ¿Qué escribe en su papel?
Nombra el juego de Eva en la lengua que prefieras o representa el salto con las manos.|Busca la palabra que empieza con s. Es «soga».|Copia esa palabra una sola vez y revisa la última letra.
Eva escribe «soga» para mostrar su elección.
Inventa una votación entre dos juegos de tu zona. Pide a alguien que anote en castellano una palabra para cada juego. Copia tu elección sin poner tu nombre.
Ofrece dos juegos conocidos en los patios del Perú y sus nombres escritos en castellano. Simula una votación con una sola palabra por persona.
¿Cuál es el voto de alguien que eligió jugar con pelota?|pelota|soga|patio|El voto lleva el nombre de la opción elegida.
Copia el voto de Eva. Elige «soga» o «pelota».|soga|Eva quiere saltar soga.|La palabra soga expresa la preferencia de Eva.
Si el acuerdo es votar por una opción, ¿cuántas copias en tu papel?|Una|Las dos|Tres opciones nuevas|Un voto representa una sola elección en este juego.|Recuerda cuántos juegos debes elegir.
Votamos en clase|Opción 1~pelota|Opción 2~soga|Voto de Eva~soga

cs|Hoy me siento…|🙂 😴 😮
Una palabra puede contar cómo se siente un personaje. Un gesto o una palabra en la lengua de casa pueden ayudar a encontrar el modelo en castellano.
Observo la situación|En un cuento, una niña termina de caminar y pide descansar. Puede decir que está cansada. Para saberlo con más seguridad escuchamos sus propias palabras.
Completo con apoyo|Una persona adulta puede escribir «Hoy me siento» y dejar un espacio. Elige entre «feliz», «triste» o «cansada» según lo que dice la protagonista. Solo tienes que copiar la palabra final.
Sara dice «Estoy muy contenta porque llegó mi amiga». Elige «feliz» o «triste» para su tarjeta.
Escucha la pista «muy contenta».|Busca otra palabra que exprese esa alegría. Es «feliz».|Cópiala después de «Hoy me siento» y pide que te lean la tarjeta completa.
Sara escribe «feliz». La tarjeta queda «Hoy me siento feliz».
Dibuja un personaje inventado. Con ayuda, elige una palabra para su emoción. Puedes mantener tus propios sentimientos en privado.
Inventa una escena alegre o triste con un personaje escolar. Da dos palabras posibles para completar Hoy me siento. Evita preguntar por emociones privadas del estudiante.
Si un personaje dice «Me da mucha alegría», ¿qué palabra puede copiar?|feliz|triste|mesa|Sentir alegría se relaciona con estar feliz.
Elige «triste» o «feliz». El personaje dice «Siento tristeza». Se siente ___.|triste|Busca una palabra que se parezca a tristeza.|La palabra triste expresa lo que dijo el personaje.
¿Qué pista ayuda más a completar la tarjeta de Sara?|Ella dice que está contenta.|La tarjeta tiene forma rectangular.|El lápiz está en el estuche.|Lo que Sara dice aporta información directa sobre cómo se siente.|Escucha la frase de Sara.
Elijo una palabra|Alegría~feliz|Necesito descanso~cansada|Algo inesperado~sorprendida
""")
block('Palabras para recordar',"""
cs|Anoto la fruta que falta|🍐 🍌 🧺
Una lista ayuda a recordar lo que buscamos. En la feria se puede usar una palabra por producto y marcar cada compra al encontrarla.
Nombres conocidos|Piensa en alimentos que conozcas de tu localidad. Pide escuchar sus nombres en castellano. En esta lista usamos «pera» y «plátano». Separa los productos en renglones distintos.
Reviso el modelo|Si falta una fruta, elige su nombre y cópialo. Observa la tilde en «plátano». Una marca junto a una palabra puede señalar que esa fruta ya está en la canasta.
La familia de Tomás quiere una pera y un plátano. La lista ya dice «pera». ¿Qué palabra falta copiar?
Señala las dos frutas que se necesitan.|Encuentra «pera» en la lista y comprueba que ya está.|Copia «plátano» en la línea siguiente siguiendo el modelo.
Falta «plátano». La lista queda con una fruta en cada línea.
En una feria de juego, dibuja dos alimentos locales. Pide sus nombres escritos en castellano. Elige uno y cópialo en una lista de compras ficticia.
Simula una lista de dos frutas de un mercado peruano. Escribe la primera y ofrece dos modelos para copiar el producto que falta.
¿Qué lista tiene los dos productos del ejemplo?|pera y plátano|pera y pan|plátano y arroz|El encargo incluye una pera y un plátano.
Elige «pera» o «pan». ¿Qué palabra de la lista termina en a?|pera|Busca la fruta de cuatro letras.|La palabra pera se escribe p, e, r, a.
¿Cómo separa Tomás cada producto en su lista?|Usa una línea por producto.|Une todos los nombres sin espacio.|Borra la primera fruta.|Los renglones separados permiten reconocer qué producto falta.|Piensa en la línea siguiente.
Vamos a la feria|Primera fruta~pera|Segunda fruta~plátano|Reviso~Las dos en la lista.

cs|Un día en el calendario del aula|🗓️ 📚 ✍️
En un calendario puedes completar el día de una actividad. Escucha los nombres de los días y busca la tarjeta que corresponde.
Un modelo cercano|Pide a alguien que lea «lunes», «martes» y «viernes» señalando cada palabra. Los nombres de los días se escriben con minúscula dentro de una oración.
El dato que cambia|El grupo puede dictar «Leemos el» y una persona adulta lo escribe. Tú eliges y copias el día que falta para recordar el encuentro.
La docente anunció que el día del cuento será el viernes. ¿Qué palabra completas en «Leemos el ___»?
Escucha el día anunciado. Es viernes.|Busca «viernes» entre los modelos. Comienza con v.|Copia la palabra en el espacio y pide que te lean el aviso.
Falta «viernes». El mensaje completo dice «Leemos el viernes».
Elige un día para una lectura familiar imaginaria. Con ayuda, copia su nombre en un calendario de papel y añade un símbolo de libro.
Ofrece tres días escritos y anuncia una actividad de aula ficticia. Pide elegir el día que completa un calendario de lectura.
¿Qué palabra de la lista comienza con v?|viernes|lunes|martes|Viernes tiene v al inicio. Lunes empieza con l y martes con m.
Elige «lunes» o «martes». Si la actividad es el lunes, copia ___.|lunes|Busca la palabra que empieza con l.|«Lunes» es el día nombrado en la consigna.
¿Cuál es la forma del día dentro de «Leemos el viernes»?|viernes|VierNes|v iernes|Dentro de la frase, viernes se escribe como una sola palabra con letras minúsculas.|Busca un día sin espacios entre sus letras.
El calendario|Escucho~viernes|Actividad~Lectura de cuentos.|Escribo~Leemos el viernes.
""")
block('Mensajes para la escuela',"""
cs|Completo «Busco mi gorra»|🧢 🔎 📝
Un aviso sirve para que otras personas sepan qué estás buscando. Con ayuda puedes escribir el nombre del objeto perdido y contar otros detalles de palabra.
Lo que se busca|Si un personaje perdió una gorra, puede señalar una imagen o decirlo en su lengua. Pide a una persona adulta que muestre cómo se escribe «gorra» en castellano.
Una palabra precisa|En «Busco mi ___», la última palabra indica qué falta. Revisa las dos letras r juntas de «gorra». El aviso de juego puede entregarse al docente sin escribir datos personales.
Leo perdió su gorra durante el recreo. El modelo del aula ofrece «goma» y «gorra». ¿Qué palabra elige?
Recuerda qué usa Leo para cubrirse la cabeza.|Las dos opciones empiezan con go. Mira cuál sigue con dos letras r.|Copia «gorra» al final del aviso y compara con el modelo.
Leo completa el aviso con «gorra». El mensaje queda «Busco mi gorra».
Imagina que un títere perdió una prenda. Dile a una persona adulta qué prenda es y usa su modelo para copiar una palabra en el aviso.
Crea un aviso ficticio de objeto perdido con dos palabras parecidas como gorra y goma. Pide elegir la que corresponde. Evita pedir teléfonos, nombres o direcciones.
¿Qué aviso indica que se perdió algo para cubrir la cabeza?|Busco mi gorra.|Busco mi goma.|Busco mi libro.|La gorra es la prenda que cubre la cabeza.
Elige «gorra» o «goma». ¿Qué palabra tiene dos letras r juntas?|gorra|Mira las letras del medio.|Gorra contiene rr entre las vocales o y a.
¿A quién puede mostrar el personaje su aviso escolar?|A su docente|A personas desconocidas por internet|A nadie, aunque quiera ayuda|Un docente puede ayudar a buscar sin divulgar información personal.|Busca una persona de confianza del aula.
Un objeto perdido|Prenda~gorra|Pregunta~¿Dónde está?|Aviso~Busco mi gorra.

cs|Un pedido de ayuda por escrito|🤲 💧 🙋
Si te falta algo, puedes pedirlo con un gesto, una palabra o un mensaje. Una tarjeta puede ayudarte a mostrar una necesidad mientras aprendes castellano.
Lo que necesito|Una persona adulta prepara dos modelos. «Agua» nombra lo que tomamos cuando tenemos sed. «Ayuda» sirve para pedir que alguien nos acompañe o explique una tarea.
Mi tarjeta|Elige la palabra que necesitas y cópiala si quieres practicar. Para pedir ayuda de verdad puedes acudir enseguida a una persona de confianza, aunque todavía no sepas escribir la palabra.
El personaje de un cuento no entiende una tarea y quiere que la profesora le explique. ¿Qué tarjeta conviene mostrar, «agua» o «ayuda»?
Escucha qué necesita el personaje. Quiere una explicación.|Señala la palabra «ayuda». Observa la y detrás de la a inicial.|Copia «ayuda» como práctica y compara la palabra con el modelo.
La tarjeta «ayuda» permite pedir que la profesora se acerque. El personaje también puede señalar la tarea que le causa duda.
Prepara con un adulto dos tarjetas para un personaje. Copia una palabra de cada modelo o señala cuál usarías en distintas escenas de juego.
Propón dos situaciones ficticias, una de sed y otra de duda escolar. Presenta las palabras agua y ayuda para elegir. Recuerda que pedir apoyo no exige escribir primero.
Un personaje tiene sed. ¿Qué tarjeta expresa mejor su necesidad?|agua|ayuda para sumar|libro|La palabra agua indica de manera directa qué quiere beber.
Completa con «ayuda» o «agua». Si no entiendo una tarea puedo pedir ___.|ayuda|Quiero que alguien me explique.|Pedir ayuda permite comunicar que se necesita apoyo.
Si necesito ayuda ahora y aún no sé escribir, ¿qué puedo hacer?|Llamar o señalar a un adulto de confianza.|Esperar hasta aprender todas las letras.|Esconder siempre lo que necesito.|Un gesto o una palabra también permiten pedir ayuda cuando se necesita.|La tarjeta es solo una opción.
Dos tarjetas útiles|Necesito~Puedo señalar.|Sed~agua|Una duda~ayuda

cs|Una invitación con un lugar|🎉 🏫 📍
Una invitación cuenta dónde se realizará una actividad. Una palabra puede completar el sitio de encuentro de una celebración escolar.
El nombre del lugar|Escucha «aula» y «patio». En la escuela se usan para lugares distintos. Señala dónde ocurriría cada actividad en un dibujo del colegio.
Un mensaje que orienta|Una persona adulta puede escribir «Nos vemos en el» para que completes «patio». Comprueba que el lugar escrito coincide con el que se mencionó al invitar.
La clase de Huamanga hará una ronda en el patio. La invitación dice «Nos vemos en el ___». ¿Qué palabra falta?
Recuerda dónde será la ronda.|Busca «patio» en las opciones y señala la p del inicio.|Copia «patio» después de «el» y escucha cómo queda la invitación.
La palabra es «patio». Queda «Nos vemos en el patio».
Usa un plano inventado de una escuela y elige un lugar para una actividad. Pide un modelo de su nombre en castellano y cópialo en una tarjeta de juego.
Propón una invitación escolar imaginaria con un lugar dentro del colegio. Pide completar el sitio a partir de dos modelos sin solicitar información de la escuela real.
¿Qué palabra indica un lugar de la escuela?|patio|cantar|feliz|El patio es un sitio. Cantar es una acción y feliz expresa un estado.
Elige «aula» o «patio». La ronda será al aire libre en el ___.|patio|Busca el sitio que empieza con p.|Patio es el lugar de la ronda del relato.
¿Qué dato aporta la palabra «patio» en la invitación?|Dónde será la reunión|Qué día será|Cuántas personas irán|El nombre del sitio indica adónde debe ir el grupo.|Pregunta «¿dónde?».
Nos vemos en la escuela|Actividad~Una ronda.|Modelo~patio|Lugar~En el patio.

cs|Un mensaje para cuidar el huerto|🌱 🚶 ⚠️
Un cartel con palabras breves orienta a las personas que pasan junto al huerto escolar. Una palabra pequeña puede cambiar todo el mensaje.
Escucho dos ideas|Compara «Pisar» y «No pisar». En el segundo mensaje, «no» indica que se debe evitar esa acción. Puedes acompañarlo de un dibujo del sendero seguro.
Dos palabras separadas|Pide a un adulto que escriba «pisar». Copia «No» al comienzo y deja un espacio. Después escucha el mensaje entero en castellano y explícalo con un gesto.
Los brotes están junto al camino. La clase quiere pedir que nadie los pise. El aviso dice «___ pisar». ¿Qué agregas?
Identifica qué se quiere evitar. Es pisar los brotes.|Escucha cómo suena «No pisar».|Copia «No» en el espacio delante de «pisar» y separa ambas palabras.
El aviso queda «No pisar». La palabra «No» indica que hay que evitar la acción.
En una maqueta de papel, dibuja un camino junto a un huerto. Usa la palabra «No» para completar el aviso y señala por dónde podrían caminar los personajes.
Crea un cartel incompleto para cuidar brotes del huerto con el modelo No pisar. Invita a comparar el sentido del aviso con y sin la palabra No.
¿Qué aviso pide evitar que se pisen las plantas?|No pisar|Pisar aquí|Saltar aquí|La palabra «No» señala que la acción se debe evitar.
Copia «No» o «Sí» para pedir que nadie pise los brotes. «___ pisar».|no|Buscamos evitar esa acción.|«No» cambia la indicación y protege la zona de plantas.
¿Qué cartel separa correctamente sus palabras?|No pisar|Nopisar|N opisar|«No» y «pisar» son dos palabras y hay un espacio entre ellas.|Mira qué ocurre después de la o.
El huerto del aula|Cuido~Brotes pequeños.|Acción~pisar|Aviso~No pisar
""")
block('Escribo y reviso con apoyo',"""
cs|Elijo una acción para el cuento|🐦 🪽 🌳
Una palabra puede contar qué hace el personaje de una historia. Para elegirla, primero imagina el movimiento y di la idea como prefieras.
La acción que veo|Un ave puede volar, caminar o cantar. Si se eleva con las alas abiertas, podemos decir «vuela». Si escuchamos su canto, podemos decir «canta».
Completo una línea|Una persona adulta escribe «El ave». Mira el dibujo o escucha la escena. Busca la acción en los modelos y copia una palabra para terminar esa parte del cuento.
En el cuento, un ave abre sus alas, se eleva y pasa por encima de un árbol. ¿Qué palabra completa mejor «El ave ___», «vuela» o «canta»?
Reconoce las pistas. El ave se eleva y pasa sobre el árbol.|Representa ese movimiento con tus dedos si lo deseas.|Elige «vuela» y copia la palabra después de «El ave».
«El ave vuela» cuenta la acción que se describe en la escena.
Elige un personaje animal de un cuento conocido por tu familia. Representa una acción y pide que alguien anote su nombre en castellano. Copia la palabra junto al inicio del cuento.
Narra una escena muy corta con un ave en un árbol. Ofrece dos acciones escritas, vuela y canta. Pide señalar qué pista permite completar la frase.
El cuento dice que el ave entona un canto. ¿Qué palabra completa «El ave ___»?|canta|dibuja|lee|«Canta» cuenta lo que hace el ave al emitir su canto.
Elige «vuela» o «canta». El ave se eleva con sus alas y ___.|vuela|Imagina el movimiento por el aire.|Vuela es la acción de desplazarse por el aire.
¿Qué palabra del mensaje «El ave vuela» dice lo que hace el personaje?|vuela|ave|El|«Vuela» indica la acción y «ave» nombra al personaje.|Pregunta qué hace el ave.
Una frase con acción|Personaje~El ave|Acción~vuela|Escena~Sobre el árbol

aim|Reviso una palabra con mi compañero|📄 👀 ✏️
Al aprender a escribir en castellano, puedes comparar tu intento con un modelo. Revisar juntos ayuda a descubrir qué letra falta sin borrar todo el trabajo.
Miro con calma|Escucha el modelo «lago». Recorre con el dedo sus letras de una en una. Puedes decir cómo nombras ese lugar en la lengua que usas en casa y luego volver al modelo escrito.
Una pista amable|Si otra persona pide ayuda, muestra dónde se parecen las palabras. Pregunta si quiere revisar la parte distinta. Dale tiempo para que haga su propio cambio.
Para una página sobre el lago Titicaca, Ana quiso copiar «lago» y escribió «lao». ¿Qué letra falta y dónde debe ir?
Compara el inicio de las dos palabras. Las dos empiezan con l y a.|Observa el modelo y busca la letra situada entre a y o. Es g.|Añade la g y vuelve a comparar el resultado con «lago».
Faltaba la g entre a y o. La palabra completa es «lago».
Pide a una persona de confianza que escriba el modelo «lago» y una copia con una letra ausente. Compara los dos intentos y muestra qué cambiarías con una pista amable.
Presenta la palabra lago y una copia que omita una letra. Pide compararlas con el dedo y proponer una corrección amable. Evita corregir la lengua del hogar.
¿Qué copia coincide con el modelo «lago»?|lago|lao|lagoa|La copia «lago» conserva las cuatro letras en el mismo orden.
Elige «g» o «p». ¿Qué letra completa «la_o» para formar «lago»?|g|Está entre a y o en el modelo.|La secuencia l, a, g, o forma la palabra lago.
¿Qué frase ayuda a otra persona a revisar su trabajo?|¿Comparamos juntos con el modelo?|No sabes nada.|Borraré tu trabajo sin avisarte.|La invitación permite revisar juntos y deja la decisión a quien escribe.|Busca una pregunta amable.
Reviso mi palabra|Modelo~lago|Comparo~lao|Completo~lago
""")
assert len(items)==12 and len({r['id'] for r in items})==12
for row in items:
    assert row['extras'][0]['answers'][0].lower() in row['extras'][0]['q'].lower()
    for pic in row['iconos']:
        nm='-'.join(f'{ord(c):x}' for c in pic if ord(c)!=0xfe0f)
        if (root/'node_modules/@twemoji/svg').is_dir():assert (root/'node_modules/@twemoji/svg'/(nm+'.svg')).is_file(),(pic,nm)
p=root/'content/peru/series/g01cs_escribir.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print(len(items),'fichas de Castellano',len(items)*3,'ejercicios',len(items)*3,'pictogramas')
