from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
school=json.loads((root/'content/colegio/lessons.json').read_text())
base=next(v for v in school if v['id']=='c0131')
extra={'lp': {'name': 'Congreso del Perú · Ley 29635, Libertad Religiosa (PDF)', 'url': 'https://www.leyes.congreso.gob.pe/Documentos/Leyes/29635.pdf'}, 'cep': {'name': 'Conferencia Episcopal Peruana', 'url': 'https://iglesia.org.pe/'}, 'ls': {'name': 'Vaticano · Laudato si’, sobre el cuidado de la casa común (2015)', 'url': 'https://www.vatican.va/content/francesco/es/encyclicals/documents/papa-francesco_20150524_enciclica-laudato-si.html'}, 'ft': {'name': 'Vaticano · Fratelli tutti, sobre la fraternidad (2020)', 'url': 'https://www.vatican.va/content/francesco/es/encyclicals/documents/papa-francesco_20201003_enciclica-fratelli-tutti.html'}, 'agua': {'name': 'Autoridad Nacional del Agua · Cultura del agua', 'url': 'https://www.gob.pe/ana'}, 'as': {'name': 'MINAM · Protección del ambiente', 'url': 'https://www.gob.pe/minam'}}
extra['car']=dict(name='Conferencia Episcopal Peruana · Cáritas del Perú',url='https://iglesia.org.pe/caritas-del-peru/')
def sources(code):
    refs=base['sources'].copy()
    refs.append(dict(name='MINEDU · Desempeños de 1.º de primaria (PDF, pág. 316, 124 MB)',url='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page=316'))
    return refs+[extra[k] for k in code.split()]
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
        items.append(dict(id=f'g01erv{i:02}',grade=1,subject='Educación Religiosa',competency=base['competency'],unit=unit,title=title,intro=intro,sections=secs,problem=problem,steps=steps.split('|'),answer=answer,research=research,prompt='Guía a una familia del Perú con un estudiante de 1.º de primaria. '+prompt+' Presenta el ejemplo cristiano de manera respetuosa. No pidas revelar creencias ni evalúes la fe. Acepta una respuesta oral o dibujada.',quiz=choice(quiz,[2,1,0,2,0,1,1,2,0,1,2,0,2,0,1][i-1]),extras=[extra1,choice(choice2,[1,2,2,0,1,2,0,1,1,0,1,2,0,2,0][i-1],True)],diagram=diag,iconos=icons.split(),sources=sources(comp)))
block('Solidaridad en comunidad',"""
car ft|Una campaña que escucha primero|👂 📚 📦
En muchas comunidades cristianas, servir al prójimo significa prestar atención a lo que otra persona necesita. El prójimo puede ser alguien de cerca o de lejos.
Preguntar antes de reunir|Imagina que una escuela quiere ayudar a otra a formar un rincón de lectura. Los adultos pueden preguntar qué cuentos hacen falta y en qué lenguas se leerán.
Una tarea para cada quien|Algunas personas pueden compartir libros con permiso de su familia. Otras pueden dibujar carteles u ordenar los cuentos. Hay varias formas de colaborar y nadie tiene que llevar cosas de casa.
Una escuela pide cuentos con dibujos para sus primeros lectores. El grupo tiene libros ilustrados y revistas para adultos. ¿Qué conviene seleccionar?
Recuerda qué pidió la escuela.|Busca los cuentos con imágenes grandes y revisa su estado con un adulto.|Separa los que sirven para el rincón de lectura.
Los cuentos ilustrados en buen estado responden a lo que pidió la escuela. También puede ayudar quien prepare un cartel.
Inventa un pedido para una biblioteca de aula. Dibuja dos maneras de colaborar sin comprar ni entregar objetos reales.
Presenta una campaña escolar ficticia de libros. Pide distinguir lo que se necesita de lo que se ofrece y proponer una forma de apoyo sin donaciones.
¿Qué conviene hacer al empezar una campaña de ayuda?|Preguntar qué se necesita.|Reunir cualquier cosa sin preguntar.|Exigir un regalo a cada familia.|Escuchar primero permite elegir una ayuda útil.
Elige «cuentos» o «revistas». La escuela pidió ___ con dibujos.|cuentos|Recuerda el rincón de lectura.|Los cuentos ilustrados eran el pedido del grupo.
¿Cómo puede colaborar quien no lleva un libro?|Dibujando el cartel de la campaña.|Quedándose fuera por obligación.|Pidiendo dinero a sus compañeros.|El tiempo y las ideas también ayudan a una tarea común.|Piensa en otra tarea del grupo.
Libros para compartir|Escucho~Piden cuentos.|Elijo~Libros con dibujos.|Organizo~Una caja de lectura.

car ft|Compartir los útiles del aula|🖍️ 👫 🕒
En la tradición cristiana, compartir lo que se tiene puede expresar amor al prójimo. En el aula se puede empezar por los materiales comunes.
Lo que es de todos|Un estuche del aula está para que el grupo lo use. Si varios quieren el mismo crayón, es posible organizar turnos. Para usar un objeto personal hace falta permiso.
Un turno que se cumple|Un acuerdo funciona cuando todos saben cuándo empieza y termina cada turno. Al acabar, devuelve el útil para que otra persona pueda usarlo.
Dos niños quieren el único crayón morado del aula. Cada uno necesita pintar una flor. ¿Qué acuerdo permite que ambos terminen?
Nombra lo que necesitan los dos.|Propón que uno pinte su flor mientras el otro dibuja el tallo con otro color.|Al terminar la primera flor, pasen el crayón al segundo niño.
Pueden usar el crayón por turnos. Así las dos flores quedan pintadas y el útil vuelve a su lugar.
Con un adulto, representa con dos personajes un turno de uso de un libro común. Explica qué acuerdo permite compartirlo.
Plantea dos personajes que desean el mismo material común. Invita a diseñar turnos y a distinguir un útil compartido de uno personal.
¿Qué hace posible compartir un solo crayón?|Usarlo por turnos.|Esconderlo al terminar.|Quedárselo todo el día.|Los turnos dan a cada persona una oportunidad de usar el material.
Elige «permiso» o «ruido». Para usar un útil personal de alguien pido ___.|permiso|Su dueño puede aceptar o decir que no.|Pedir permiso reconoce que otra persona decide sobre su objeto.
¿Qué haces al terminar con el crayón común?|Lo devuelvo al estuche o al siguiente compañero.|Me lo llevo sin preguntar.|Lo guardo bajo la mesa.|Devolverlo mantiene disponible el material del grupo.|Recuerda quién sigue.
Un crayón para dos|Material~Un crayón morado.|Personas~Dos niños lo necesitan.|Acuerdo~Un turno para cada uno.

ft cep|Acompañar a quien extraña su hogar|🏠 💬 🧩
Algunas comunidades cristianas llaman acogida a recibir con cariño a quien llega. En una escuela nueva, una invitación sencilla puede ayudar a sentirse acompañado.
Primero escucho|Una niña que acaba de llegar puede extrañar a sus amigos. Puedes preguntarle si desea compañía. También puede preferir un rato tranquilo junto a una persona adulta de confianza.
Una invitación libre|Ofrece una actividad concreta que puedan compartir. Pregunta «¿Quieres armar este rompecabezas conmigo?». Acepta su respuesta y deja abierta la posibilidad de jugar en otro momento.
Milo llega a una escuela de Arequipa. Mira el juego del grupo y dice que hoy prefiere observar. ¿Cómo pueden recibirlo?
Reconoce lo que Milo acaba de elegir.|Muéstrale un sitio cómodo desde donde pueda mirar.|Cuéntale que puede participar más tarde si lo desea.
El grupo puede hacerle un lugar para observar y mantener abierta la invitación sin presionarlo.
Dibuja una escena de bienvenida para un personaje nuevo. Prepara dos frases, una para invitar y otra para aceptar su decisión.
Propón una escena de acogida escolar en la que un personaje quiera observar por ahora. Pide una invitación que permita decidir libremente.
Milo quiere observar. ¿Qué frase recoge su elección?|Puedes mirar y sumarte cuando quieras.|Tienes que jugar ya.|Si no juegas hoy, nunca podrás jugar.|La invitación le permite escoger si participa y cuándo.
Elige «mirar» o «correr». Milo dijo que prefería observar, es decir, ___.|mirar|Piensa en lo que pidió.|Mirar el juego puede ayudar a conocer al grupo.
¿Qué pregunta ofrece compañía sin obligar?|¿Quieres que me siente contigo?|¿Por qué tienes que hacer lo que digo?|¿Debes contarme toda tu historia?|Preguntar si desea compañía permite aceptar o rechazarla.|Busca una invitación sencilla.
Una bienvenida|Llegada~Escuela nueva.|Pregunta~¿Quieres compañía?|Actividad~Juego si quiero.

ft car|Pido ayuda para quien se lastimó|🚶 🫶 🧑
En una historia contada por Jesús, un viajero llamado samaritano se detiene a ayudar a una persona herida. La tradición cristiana recuerda este relato para hablar del cuidado del prójimo.
Una necesidad|El viajero nota que alguien necesita apoyo. Su decisión de detenerse y buscar cuidado es una parte importante del relato que aparece en Lucas 10, 25 a 37.
Ayudar según mi edad|Si ves que alguien se lastima en el patio, busca a un adulto responsable y señala el lugar. Deja espacio y evita mover a la persona. Acompañar también puede ser conseguir ayuda.
Una compañera cae en el patio y dice que le duele el pie. La profesora está cerca. ¿Cómo puede ayudar Tomás?
Reconoce que la compañera necesita atención.|Llama a la profesora y dile dónde está la compañera.|Deja espacio para que el adulto se acerque y atienda la situación.
Tomás puede avisar a la profesora de inmediato. Así ayuda a que su compañera reciba atención de una persona responsable.
Con un adulto, señala en un dibujo del patio a quién se podría avisar si un personaje necesita ayuda. Practica decir el lugar con claridad.
Resume en palabras propias la ayuda del buen samaritano. Pide elegir una acción segura para un niño que ve a alguien lastimado en el colegio.
¿Qué decisión del samaritano muestra que se preocupa por el viajero?|Se detiene a buscarle ayuda.|Sigue sin prestar atención.|Se burla del viajero.|El samaritano presta atención a la necesidad y actúa para que el viajero reciba cuidado.
Elige «adulto» o «juguete». En el patio puedo buscar a un ___ responsable.|adulto|Piensa en la profesora.|Una persona adulta responsable puede atender la situación.
¿Qué dato conviene comunicar al pedir ayuda en el patio?|Dónde está quien necesita apoyo.|El color de tu cuaderno.|La fecha de la próxima fiesta.|Indicar el lugar permite que la persona responsable llegue hasta allí.|Ayuda a localizar el sitio.
Me detengo a ayudar|Viajero~Ve una necesidad.|Cuidado~Busca apoyo.|Escuela~Aviso a un adulto.
""")
block('Acciones de paz y reflexión',"""
ft|Construimos paz en el recreo|🏫 💬 🤝
En la tradición cristiana, construir la paz se expresa en la manera de resolver desacuerdos. Dos grupos pueden buscar una solución que cuide a ambos.
Una necesidad de cada lado|En el patio, algunas personas quieren jugar con una pelota y otras quieren leer tranquilas. Escuchar lo que busca cada grupo permite entender por qué hay una dificultad.
Una propuesta en común|Con ayuda del docente, el grupo puede reconocer zonas adecuadas para cada actividad. Si los espacios se cruzan, conviene cambiar la propuesta hasta que todos puedan usarlos con tranquilidad.
En una escuela de Tacna, la pelota pasa junto a quienes leen. Hay una cancha disponible y un rincón de lectura a la sombra. ¿Qué acuerdo podrían probar?
Nombra las dos actividades que comparten el patio.|Pregunta a cada grupo qué necesita. Unos buscan espacio para jugar y otros un sitio tranquilo.|Propón usar la cancha para la pelota y el rincón tranquilo para leer. Comprueben con el docente si les funciona.
Pueden acordar usar espacios separados y seguros para las dos actividades. Después del recreo, pregunten si ambos grupos pudieron disfrutarlo.
Dibuja un patio imaginario y marca dos lugares donde puedan convivir un juego y una actividad tranquila. Explica cómo sabrías si el acuerdo funcionó.
Plantea un desacuerdo entre dos grupos del recreo que desean actividades diferentes. Pide proponer un acuerdo de paz y una manera de comprobar si ayuda a ambos.
¿Qué permite empezar a resolver el desacuerdo?|Escuchar lo que busca cada grupo.|Expulsar al grupo más pequeño.|Prohibir que hablen quienes leen.|Conocer ambas necesidades ayuda a buscar una solución compartida.
Elige «paz» o «burla». Buscar un acuerdo sin insultos ayuda a construir la ___.|paz|Piensa en una convivencia tranquila.|La paz se puede construir mediante decisiones y palabras cotidianas.
¿Cómo comprueban si funcionó el acuerdo?|Preguntan a ambos grupos cómo les fue.|Preguntan solo al equipo de la pelota.|Cuentan las puertas de la escuela.|Consultar a ambos grupos permite conocer si el cambio ayudó a todos.|Recuerda quiénes compartían el patio.
Un patio compartido|Lugar~Recreo en el patio.|Diálogo~Dos grupos se escuchan.|Acuerdo~Espacio para ambos.

lp cep|Silencio, oración y elección|🤫 🙏 🌱
En la tradición cristiana, algunas personas hacen silencio para orar y hablar con Dios. Otras pueden aprovechar un momento tranquilo para pensar o descansar.
Distintas maneras de participar|En una comunidad cristiana, la oración puede hacerse en grupo o en silencio. Cada persona puede decidir cómo participar según su conciencia y las opciones de su familia.
Un momento sin presión|Guardar tranquilidad mientras alguien ora permite compartir un espacio. Una persona puede pensar en cómo cuidar una planta, permanecer en calma o realizar una actividad alternativa acordada.
Durante un momento de reflexión, una parte del grupo desea orar y otra quiere dibujar en silencio. Ambas actividades están permitidas. ¿Cómo se organizan?
Reconoce las dos opciones disponibles.|Prepara un espacio tranquilo para que cada persona elija.|Al terminar, guarden los materiales sin exigir que nadie cuente lo que pensó.
El grupo puede orar o dibujar tranquilamente según la elección de cada persona. Nadie necesita explicar sus creencias.
Dibuja un rincón tranquilo con dos actividades posibles para personajes de un cuento. Explica cómo podrían compartirlo sin interrumpirse.
Describe una pausa de reflexión en un grupo con distintas convicciones. Ofrece opciones voluntarias de oración, silencio o dibujo y pregunta cómo organizar el espacio.
¿Qué acuerdo permite compartir el momento de reflexión?|Cada persona elige una opción tranquila.|Todos deben repetir las mismas palabras.|Hay que explicar en público cada creencia.|La elección libre permite compartir la calma sin imponer una práctica.
Elige «silencio» o «grito». Un momento tranquilo sin hablar es un momento de ___.|silencio|Piensa en una pausa sin voces.|El silencio puede acompañar actividades diferentes.
¿Quién decide si comparte lo que pensó en la pausa?|La propia persona.|Quien habla más fuerte.|El compañero de la última fila.|Cada persona puede reservarse sus pensamientos o compartirlos si así lo desea.|La experiencia pertenece a quien la vivió.
Un tiempo tranquilo|Pausa~Hacemos silencio.|Una opción~Oración voluntaria.|Otra opción~Dibujo una planta.
""")
block('Cuidamos la casa común',"""
ls agua|Agua para todos|🚰 💧 👥
En la tradición cristiana, cuidar la creación incluye valorar el agua. En la escuela, muchas personas usan los mismos caños y pueden ayudar a cuidarlos.
Una acción sencilla|Mientras te enjabonas las manos, cierra el caño si puedes hacerlo cómodamente. Ábrelo de nuevo para enjuagarte. El cuidado del agua va junto con la higiene.
Avisar a tiempo|Cuando un caño sigue goteando después de cerrarlo, una persona adulta puede pedir que lo revisen. Un niño puede avisar dónde está la pérdida.
El caño del patio sigue goteando aunque ya está cerrado. ¿Qué puede hacer Ana?
Observa qué caño tiene la pérdida.|Avisa a la profesora que sigue cayendo agua.|Indica el lugar para que una persona responsable lo revise.
Ana puede comunicar que el caño del patio gotea sin intentar repararlo.
Dibuja una señal para recordar el cuidado del agua al lavarse las manos. Explica cuándo cerrar y cuándo abrir el caño.
Describe un caño del patio que gotea. Pide pensar en un aviso sencillo a un adulto y una acción de ahorro compatible con la higiene.
¿Qué haces si un caño cerrado sigue goteando?|Aviso a un adulto.|Uso herramientas por mi cuenta.|Dejo correr más agua.|Un adulto puede conseguir una revisión adecuada.
Elige «agua» o «papel». Al cerrar el caño mientras me enjabono cuido el ___.|agua|Sale del caño.|Cerrar el caño evita que el agua corra sin usarse.
¿Cuándo debes volver a abrir el caño al lavarte las manos?|Para enjuagar el jabón.|Para dejar el agua corriendo al salir.|Para mojar el piso.|El agua ayuda a retirar el jabón durante el enjuague.|Recuerda el paso después del jabón.
Agua compartida|Caño~Lo cierro al enjabonar.|Gotas~Veo una pérdida.|Equipo~Aviso a un adulto.

ls as|Un patio sin papeles sueltos|📄 🗑️ 🌳
La expresión «casa común» se usa en una enseñanza cristiana sobre el cuidado del planeta. Podemos pensar en el patio como un pequeño espacio que compartimos.
Mi propia tarea|Cuando terminas una actividad, revisa los papeles limpios que utilizaste. Guarda los que todavía sirven y coloca los demás en el recipiente que indique la escuela.
Cuidado seguro|Si encuentras un objeto desconocido, sucio o con filo, déjalo donde está y avisa a un adulto. Puedes colaborar haciendo un aviso para recordar cómo cuidar el patio.
A Leo le queda una hoja limpia por un lado y dos retazos de su trabajo. ¿Cómo puede cuidar los materiales y el espacio común?
Identifica la cara que todavía sirve para dibujar.|Guarda la hoja para otro trabajo.|Coloca los retazos que ya no sirven en el recipiente indicado.
Leo puede aprovechar la cara en blanco y dejar su lugar ordenado al terminar.
Diseña un cartel con dos dibujos para mostrar qué papel guardar y dónde poner tus propios retazos limpios.
Propón una actividad de reutilización con papel limpio del aula. Pide separar lo que aún sirve y señalar cuándo pedir apoyo a un adulto.
¿Qué hoja sirve para otro dibujo?|La que tiene una cara limpia.|Una hoja mojada y sucia del patio.|Una hoja ajena sin permiso.|Una cara en blanco ofrece espacio para un nuevo uso.
Elige «guardar» o «mojar». Una hoja útil se puede ___ para otra tarea.|guardar|La usarás en otro momento.|Guardar el papel limpio permite volver a usarlo.
¿Qué haces si ves un objeto con filo en el patio?|Aviso a un adulto sin tocarlo.|Lo recojo con las manos.|Lo llevo a otro niño.|Avisar permite cuidar el espacio sin exponerse a una herida.|Busca apoyo responsable.
Cuidamos el patio|Hoja~Aprovecho otra cara.|Retazos~Uso el recipiente.|Patio~Lugar compartido.

ls cep|Un turno para cuidar la planta|🪴 📅 💧
Algunas comunidades cristianas expresan su aprecio por la creación cuidando un jardín. Una planta del aula permite pensar cómo compartir una responsabilidad.
Un cuidado acordado|Pregunten a la maestra qué necesita la planta y cuándo conviene regarla. Un grupo puede observarla y otro puede avisar si nota un cambio.
Recordar lo realizado|Una tarjeta con un dibujo de gota permite señalar que ya se regó cuando correspondía. Conocer la tarea del otro grupo ayuda a evitar que la planta reciba demasiada agua.
La profesora indicó regar una sola vez hoy. Un grupo ya lo hizo y dibujó una gota. ¿Qué debe hacer el siguiente grupo?
Recuerda la indicación de la profesora.|Mira la tarjeta y reconoce que el riego ya se realizó.|Deja la regadera guardada y avisa que la tarea está completa.
El segundo grupo puede observar la planta sin añadir agua. La tarjeta evita repetir un cuidado ya realizado.
Dibuja una tarjeta con dos tareas para un jardín imaginario. Usa una señal para indicar cuál ya se hizo.
Imagina una planta de aula con un registro de cuidado supervisado. Pide interpretar una marca y decidir cómo colaborar sin repetir la misma tarea.
¿Para qué sirve marcar la gota después del riego?|Para saber que la planta ya recibió agua.|Para cambiar el color de las hojas.|Para borrar los turnos.|La señal comparte información con el siguiente equipo.
Elige «turno» o «ruido». Cuando me corresponde una tarea llega mi ___.|turno|Es el momento asignado.|Los turnos permiten organizar la colaboración.
Si no sabes si hace falta regar, ¿qué haces?|Consulto a la profesora.|Echo toda la regadera.|Riego muchas veces sin preguntar.|La planta necesita cuidados adecuados y un adulto puede orientar la decisión.|Busca la indicación de cuidado.
Jardín del aula|Planta~Observamos sus hojas.|Turno~Revisamos la tarjeta.|Gota~Ya se regó.

ft car|Un gesto de compañía a distancia|✉️ 🖍️ 🤲
En una comunidad cristiana, acompañar a quien está lejos puede ser una manera de mostrar cercanía. Una tarjeta hecha entre varios permite enviar un saludo sin invadir la privacidad.
Pensar en quien recibe|Una persona que falta a clase puede alegrarse con un dibujo del grupo. Pregunten al docente si es buena idea ofrecer un saludo y respeten la decisión de quien lo recibe.
Un mensaje sencillo|Puedes dibujar una escena alegre o proponer una frase amable. Evita pedir información personal o exigir una respuesta. Un adulto de confianza se encarga de cualquier entrega.
El aula prepara una tarjeta para una compañera que está ausente. ¿Qué mensaje la acompaña sin pedirle detalles privados?
Elige una frase de saludo.|Añade algo amable sobre el grupo.|Revisa que el mensaje no exija explicar la ausencia ni contestar.
«Te mandamos un saludo de toda la clase. Pensamos en ti». La tarjeta expresa cercanía sin pedir explicaciones.
Inventa una tarjeta para un personaje de cuento. Haz un dibujo y dicta un saludo a una persona de confianza. No hace falta enviarla.
Imagina una tarjeta colectiva para un personaje ausente. Pide una frase de compañía sin preguntar por datos privados ni solicitar un envío real.
¿Qué mensaje ofrece compañía sin presionar?|Te enviamos un saludo del aula.|Cuéntanos por qué faltaste.|Debes responder hoy.|Un saludo amable deja libre a la persona para responder o guardar silencio.
Elige «saludo» o «reclamo». «Hola, pensamos en ti» es un ___.|saludo|Busca la intención de la tarjeta.|La frase comunica cercanía sin exigir nada.
¿Quién puede coordinar la entrega de una tarjeta escolar?|Un docente de confianza.|Un desconocido de internet.|Alguien que pide publicar direcciones.|El adulto responsable puede comprobar si la persona desea recibir el saludo y cuidar sus datos.|Piensa en alguien que acompaña al aula.
Un saludo de clase|Tarjeta~Pensamos en ti.|Dibujo~Una escena alegre.|Entrega~Con apoyo adulto.
""")
assert len(items)==10 and len({r['id'] for r in items})==10
for row in items:
    assert row['extras'][0]['answers'][0].lower() in row['extras'][0]['q'].lower()
    for pic in row['iconos']:
        nm='-'.join(f'{ord(c):x}' for c in pic if ord(c)!=0xfe0f)
        if (root/'node_modules/@twemoji/svg').is_dir():assert (root/'node_modules/@twemoji/svg'/(nm+'.svg')).is_file(),(pic,nm)
p=root/'content/peru/series/g01er_vida.json'
p.with_suffix('.new').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
p.with_suffix('.new').replace(p)
print(len(items),'fichas de Educación Religiosa',len(items)*3,'ejercicios',len(items)*3,'pictogramas')
