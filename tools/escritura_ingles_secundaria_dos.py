"""Guías de revisión y planos de lectura para inglés de segundo de secundaria."""
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, verde, violeta, oscuro, linea, cielo, arena,
    lila, menta, madera, texto,
)
from fisica_secundaria_uno import tarjeta

tonos = (azul, '#096553', '#6533a0', madera, oscuro)
fondos = (cielo, menta, lila, arena, '#e6eef2')


def taller(d, numero, campos):
    unidad = (numero - 1) // 5
    paso = 231 / len(campos)
    for i, (rubro, frase) in enumerate(campos):
        y = 18 + (i + .5) * paso
        tono, fondo = tonos[i], fondos[i]
        ancho, centro = 451, 453
        if unidad == 0:
            d.box(34, y - 26, 652, 52, fondo, 14)
            x = 60 if i < 2 else 64
            d.box(x - 17, y - 12, 35, 25, blanco, 3, tono, 3)
            d.path(f'M{x-16} {y-10} l16 13 l16 -13', 'none', tono, 3)
            texto(d, 148, y + 7, rubro, 125, tono, 20)
        elif unidad == 1:
            d.box(32, y - 25, 648, 50, fondo, 8)
            d.box(32, y - 25, 170, 50, tono, 8)
            texto(d, 117, y + 6, rubro, 156, blanco, 22)
            ancho, centro = 454, 441
        elif unidad == 2:
            d.dot(59, y, 18, tono)
            texto(d, 59, y + 7, i + 1, 30, blanco, 20)
            texto(d, 148, y + 7, rubro, 131, tono, 21)
            d.box(219, y - 26, 465, 52, fondo, 14)
        elif unidad == 3:
            if i == 0:
                d.line(53, y, 53, y + 3 * paso, linea, 6)
            d.dot(53, y, 12, tono, blanco, 2)
            d.box(77, y - 24, 149, 48, fondo, 12)
            d.lines(151, y, rubro, 138, 43, 19, tono, True, 2)
            centro, ancho = 459, 448
            if i < 3:
                d.line(243, y + 29, 675, y + 29, linea, 1)
        elif unidad == 4:
            d.box(32, y - 26, 653, 52, fondo, 10)
            d.box(44, y - 16, 32, 34, blanco, 3, tono, 2)
            d.box(44, y - 16, 32, 10, tono, 2)
            d.line(51, y - 19, 51, y - 13, tono, 4)
            d.line(68, y - 19, 68, y - 13, tono, 4)
            texto(d, 60, y + 11, i + 1, 25, tono, 16)
            texto(d, 152, y + 6, rubro, 132, tono, 20)
        elif unidad == 5:
            d.box(31, y - 25, 652, 50, fondo, 12)
            d.path(f'M42 {y-22} h138 l21 22 l-21 22 h-138 Z', tono)
            texto(d, 110, y + 6, rubro, 132, blanco, 20)
            centro, ancho = 441, 455
        elif unidad == 7:
            if i == 0:
                d.box(31, 17, 659, 233, tinta, 13)
                for x in (43, 676):
                    for j in range(12):
                        d.box(x - 5, 25 + 18.7 * j, 11, 10, blanco, 2)
            d.box(56, y - 25, 607, 50, fondo, 6)
            texto(d, 133, y + 6, rubro, 141, tono, 21)
            d.line(212, y - 17, 212, y + 17, tono, 3)
            centro, ancho = 438, 431
        else:
            d.box(32, y - 20, 656, 40, fondo, 8)
            d.box(39, y - 12, 22, 22, blanco, 4, tono, 2)
            d.path(f'M43 {y-1} l6 6 l13 -15', 'none', tono, 3)
            texto(d, 136, y + 6, rubro, 133, tono, 20)
            centro, ancho = 447, 456
        d.lines(centro, y, frase, ancho, paso - 5, 22, tinta, True, 2)


def croquis(d, numero):
    d.box(29, 22, 249, 221, '#eef5fa', 14)
    if numero == 31:
        d.box(54, 49, 199, 151, blanco, 5, oscuro, 4)
        d.line(83, 199, 134, 199, blanco, 7)
        d.arrow(109, 211, 109, 168, azul, 4)
        texto(d, 107, 233, 'Entrada', 132, azul, 18)
        d.box(154, 48, 79, 55, arena, 5, madera, 3)
        d.path('M161 94 l20 -26 l20 14 l19 -19', 'none', madera, 3)
        texto(d, 192, 127, 'Mapa', 92, madera, 18)
        d.line(85, 51, 85, 102, oscuro, 4)
        texto(d, 195, 164, 'Taller', 93, oscuro, 20)
    elif numero == 32:
        d.box(53, 93, 190, 49, blanco, 4)
        d.box(189, 93, 54, 122, blanco, 2)
        for i, x in enumerate((82, 147)):
            d.box(x - 27, 43, 54, 51, (violeta, oscuro)[i], 4)
            texto(d, x, 76, 2 - i, 39, blanco, 22)
            d.line(x - 12, 94, x + 12, 94, arena, 6)
        texto(d, 219, 77, 'Biblioteca', 98, tinta, 18)
        d.arrow(215, 204, 215, 119, azul, 5)
        d.arrow(197, 119, 83, 119, azul, 5)
        d.line(82, 118, 82, 97, violeta, 4)
        texto(d, 82, 168, 'Teatro', 110, violeta, 21)
        texto(d, 214, 233, 'Portón', 117, azul, 19)
    elif numero == 33:
        tarjeta(d, 154, 47, 145, 40, 'Salón', violeta, blanco)
        d.path('M154 213 V70', 'none', madera, 6)
        for y in (116, 132, 148):
            d.line(132, y, 176, y, madera, 6)
        d.path('M154 215 H54 V78 H154 V68', 'none', verde, 6)
        d.arrow(54, 167, 54, 112, verde, 5)
        d.dot(154, 215, 9, tinta)
        d.dot(154, 68, 9, tinta)
        d.box(72, 109, 43, 67, menta, 12)
        for j in range(3):
            d.dot(93, 121 + j * 21, 8, verde)
        texto(d, 94, 197, 'Jardín', 84, oscuro, 17)
        texto(d, 226, 139, 'Gradas', 89, madera, 18)
    elif numero == 35:
        texto(d, 124, 46, 'Norte', 118, violeta, 19)
        texto(d, 124, 232, 'Sur', 118, azul, 19)
        d.arrow(124, 57, 124, 104, violeta, 5)
        d.arrow(124, 206, 124, 160, azul, 5)
        d.dot(124, 132, 22, cielo, oscuro, 3)
        d.dot(124, 132, 10, oscuro)
        d.arrow(146, 123, 218, 123, violeta, 4)
        d.arrow(146, 142, 218, 142, azul, 4)
        texto(d, 236, 107, 'Este', 68, tinta, 18)
        d.box(226, 116, 39, 35, menta, 4, oscuro, 3)
        texto(d, 73, 139, 'Fuente', 78, tinta, 17)
    else:
        tarjeta(d, 153, 58, 198, 46, 'Agosto', azul, blanco)
        tarjeta(d, 153, 108, 198, 43, 'Viernes', lila, violeta)
        for x, hora, descripcion in ((97, 9, 'Inicio'), (209, 11, 'Final')):
            d.dot(x, 175, 34, blanco, oscuro, 3)
            d.line(x, 175, x, 149, azul, 3)
            d.line(x, 175, x - (21 if hora == 9 else 11), 175 if hora == 9 else 155, violeta, 5)
            d.dot(x, 175, 4, tinta)
            texto(d, x, 231, descripcion, 98, tinta, 19)


def escribe8(codigo):
    numero = int(codigo)
    campos, pie = esquemas[numero]
    d = SVG(numero % 5)
    d.box(17, 11, 686, 243, blanco, 17)
    if 31 <= numero <= 35:
        croquis(d, numero)
        for i, (_, frase) in enumerate(campos):
            y = 47 + 57 * i
            d.box(288, y - 26, 398, 52, fondos[i], 9)
            d.lines(487, y, frase, 377, 49, 21, tinta, True, 2)
    else:
        taller(d, numero, campos)
    d.cap(pie, tinta)
    return d.out()

esquemas = {1: ([['Actividad', 'Our class is planning a reading session.'],
      ['Necesidad', 'We need a quiet room for twelve students.'],
      ['Pedido', 'Could you reserve a room for Friday?'],
      ['Horario', 'We can start at ten.']],
     'La reserva queda delimitada por el grupo y la fecha'),
 2: ([['Contexto', 'We are preparing an art show.'],
      ['Permiso', 'Can we use the table by the window?'],
      ['Aporte', 'We can arrange the chairs before the show.'],
      ['Cierre', 'We can put them back afterwards.']],
     'Permiso para usar un espacio y ayuda para ordenarlo'),
 3: ([['Interés', 'We are members of the art club.'],
      ['Solicitud', 'We would like to join the drawing workshop.'],
      ['Motivo', 'We want to learn about light and colour.'],
      ['Consulta', 'Are there any places left?']],
     'El pedido y su motivo tienen funciones diferentes'),
 4: ([['Invitación', 'Would you like to join us for an afternoon of games?'],
      ['Encuentro', 'We are meeting in the hall on Friday.'],
      ['Actividad', 'Each group can bring a board game.'],
      ['Respuesta', 'Please reply by Wednesday.']],
     'Dos fechas para dos acciones distintas'),
 5: ([['Opciones', 'Can we meet at three or at four?'],
      ['Condición', 'Our science class ends at three.'],
      ['Elección', 'Four works for us.'],
      ['Lugar', 'We can meet in the library.']],
     'Propuesta y respuesta en un intercambio escrito'),
 6: ([['Observación', 'The river names are hard to read.'],
      ['Consejo', 'You should use larger letters.'],
      ['Razón', 'Visitors can then read the names from a distance.'],
      ['Cuidado', 'You should not cover the rivers on the map.']],
     'Una sugerencia específica y su efecto en la lectura'),
 7: ([['Regla', 'All teams have to label their folders.'],
      ['Dato', 'Each label needs a title.'],
      ['Responsable', 'The coordinator has to check the list.'],
      ['Entrega', 'We have to hand in our folders today.']],
     'Quién tiene que hacer cada tarea'),
 8: ([['Recurso', 'We have notebooks for all visitors.'],
      ['Opción', "You don't have to bring your own."],
      ['Regla', 'You must not touch the objects.'],
      ['Alternativa', 'You can draw them in your notebook.']],
     'Una opción y un límite en la visita simulada'),
 9: ([['Dificultad', 'Our talk is two minutes too long.'],
      ['Intento', 'We removed one example yesterday.'],
      ['Consulta', 'What should we change next?'],
      ['Posibilidad', 'Should we shorten the introduction?']],
     'Una consulta abierta seguida de una idea concreta'),
 10: ([['Logro', 'The paths are easy to follow.'],
       ['Detalle', 'Two buildings have the same symbol.'],
       ['Opción', 'You could use a different shape for each one.'],
       ['Efecto', 'Visitors could then tell them apart.']],
      'Del detalle observado a una sugerencia respetuosa'),
 11: ([['Imagen', 'The photo shows a blue butterfly.'],
       ['Rasgo', 'The colours on its wings are surprising.'],
       ['Reacción', 'We are surprised by the bright blue wings.'],
       ['Interés', 'We are interested in butterfly photography.']],
      'Una imagen, una reacción y un interés nuevo'),
 12: ([['Inicio', 'I felt nervous before the reading.'],
       ['Motivo', 'I was worried because the room was full.'],
       ['Cambio', 'The audience smiled at my first joke.'],
       ['Final', 'I felt relieved after that.']],
      'El hecho que cambia el ánimo de quien narra'),
 13: ([['Afición', 'I enjoy drawing desert landscapes.'],
       ['Hábito', 'I often sketch the dunes near my town.'],
       ['Meta', 'I want to learn how to paint shadows.'],
       ['Propósito', 'I would like to show my work at school.']],
      'Del interés actual a un proyecto de aprendizaje'),
 14: ([['Producto', 'Our app helps students recognise shapes.'],
       ['Función', 'It shows a circle on the screen.'],
       ['Desarrollo', 'We are adding a new drawing tool.'],
       ['Estado', 'The tool is still in development.']],
      'Una función disponible y una mejora en preparación'),
 15: ([['Situación', 'I am using the bird guide in class.'],
       ['Observación', 'When I open the guide, I see the cover.'],
       ['Contraste', 'The first page opens, but the photo is missing.'],
       ['Pedido', 'Could you check the first page?']],
      'Un informe útil sin adivinar la causa'),
 16: ([['Lugar', 'Our class was in the main square.'],
       ['Hora', 'At nine, I was sketching a balcony.'],
       ['Entorno', 'Two friends were drawing the fountain.'],
       ['Detalle', 'Our teacher was looking at the buildings.']],
      'Varias acciones en curso vistas desde la misma hora'),
 17: ([['Acción', 'We were sorting the drawings in the courtyard.'],
       ['Suceso', 'A gust of wind scattered the papers.'],
       ['Respuesta', 'Our teacher helped us collect them.'],
       ['Resultado', 'We finished the display inside the classroom.']],
      'Lo que sucedía, el cambio y su resultado'),
 18: ([['Momento', 'Our last rehearsal was on Monday.'],
       ['Acción paralela', 'While I was painting the sign, Rosa was taking photos.'],
       ['Otro grupo', 'Two classmates were arranging the tables.'],
       ['Resultado', 'We finished everything before lunch.']],
      'Varios equipos durante el mismo ensayo'),
 19: ([['Tiempo', 'The incident happened after the school fair.'],
       ['Hecho', 'A cardboard model fell off the table.'],
       ['Daño', 'One corner of the model was bent.'],
       ['Límite', 'We do not know why it fell.']],
      'Hecho visible y causa sin confirmar'),
 20: ([['Hecho', 'A box of books arrived at eleven.'],
       ['Grupo uno', 'The guides were helping visitors.'],
       ['Grupo dos', "The readers weren't using the main table."],
       ['Ubicación', 'They were working near the window.']],
      'Dos grupos y un mismo momento de referencia'),
 21: ([['Acuerdo', 'We are going to prepare a photo exhibition.'],
       ['Tema', 'The exhibition will focus on local landscapes.'],
       ['Tarea', 'I am going to choose six photos.'],
       ['Apoyo', 'Rita is going to write the captions.']],
      'Una intención colectiva y dos tareas asignadas'),
 22: ([['Necesidad', 'We still need labels for the models.'],
       ['Detalle', 'Each label needs a short title.'],
       ['Oferta', 'I will make the labels.'],
       ['Plazo', "I'll bring them tomorrow morning."]],
      'Del aviso de una necesidad a un compromiso'),
 23: ([['Señal', 'There are dark clouds over the hills.'],
       ['Pronóstico', 'It is going to rain soon.'],
       ['Opinión', 'I think the fair will still be popular.'],
       ['Posibilidad', 'Some visitors may arrive later.']],
      'Las señales del presente y las opiniones sobre el futuro'),
 24: ([['Preparación', 'We will check the names before we print the guide.'],
       ['Control', 'The editor will read each page.'],
       ['Entrega', 'After the editor approves the guide, we will print it.'],
       ['Destino', 'Each class will receive a copy.']],
      'La secuencia la determina el enlace temporal'),
 25: ([['Estado', 'We are waiting for the school office to reply.'],
       ['Pendiente', 'The meeting time is still uncertain.'],
       ['Compromiso', 'As soon as we get the message, we will tell you.'],
       ['Seguimiento', 'We will confirm the room when we have the details.']],
      'Una promesa vinculada a un hecho pendiente'),
 26: ([['Tablero', 'Our board has two kinds of squares.'],
       ['Condición', 'If you land on blue, you get a card.'],
       ['Otra regla', 'If you land on green, you move one space.'],
       ['Frecuencia', 'These rules apply on every turn.']],
      'Una condición lleva siempre a la misma acción'),
 27: ([['Plan', 'The school fair is on Friday.'],
       ['Lugar', 'We are planning to use the courtyard.'],
       ['Alternativa', 'If it rains, we will use the hall.'],
       ['Aviso', 'We will put a sign by the entrance.']],
      'Una decisión futura depende de la lluvia'),
 28: ([['Acuerdo', 'The classroom opens at nine.'],
       ['Inicio', 'When it opens, we will put up the photos.'],
       ['Posibilidad', 'Another class may join us.'],
       ['Cambio', 'If they come, we will add a second tour.']],
      'Dos decisiones con distinto grado de certeza'),
 29: ([['Proyecto', 'We are preparing the school newsletter.'],
       ['Recurso', 'We need paper for the printed copies.'],
       ['Límite', "If we do not have enough paper, we won't print it."],
       ['Alternativa', 'We will show the newsletter on the classroom screen instead.']],
      'Una condición negativa con una alternativa prevista'),
 30: ([['Capacidad', 'Our small room has twenty seats.'],
       ['Finalidad', 'We want everyone to have a seat.'],
       ['Primer caso', 'If twenty or fewer students come, we will use the small room.'],
       ['Otro caso', 'If more than twenty come, we will use the large hall.']],
      'Diecinueve, veinte y veintiuno prueban el acuerdo'),
 31: ([['Encuentro', 'Meet our guides at the main entrance.'],
       ['Ambiente', 'The workshop is in the art room.'],
       ['Superficie', 'There is a map on the wall.'],
       ['Referencia', 'The map shows the way to the workshop.']],
      'De la entrada al mapa colocado en la pared'),
 32: ([['Inicio', 'Start at the main gate.'],
       ['Trayecto', 'Go straight to the library.'],
       ['Giro', 'Turn left at the library.'],
       ['Destino', 'The theatre room is the second door on your right.']],
      'Un giro necesita una referencia y una dirección'),
 33: ([['Destino', 'Both paths lead to the exhibition hall.'],
       ['Ruta directa', 'The short path has three steps.'],
       ['Alternativa', 'For a step-free route, follow the path beside the garden.'],
       ['Llegada', 'Both paths end at the same door.']],
      'Dos trayectos descritos por sus características'),
 34: ([['Mes', 'Our reading festival takes place in August.'],
       ['Día', 'The first workshop is on Friday morning.'],
       ['Hora', 'It starts at nine.'],
       ['Duración', 'The session ends at eleven.']],
      'Del periodo general al horario de una sesión'),
 35: ([['Entrada sur', 'Start at the south gate and head north.'],
       ['Primer giro', 'At the fountain, turn right.'],
       ['Entrada norte', 'From the north gate, head south.'],
       ['Segundo giro', 'Turn left at the fountain to reach the same room.']],
      'Llegar al este desde dos puntos opuestos'),
 36: ([['Personaje', 'A young artist lives in a mountain town.'],
       ['Hallazgo', 'She finds an old map in a book.'],
       ['Dificultad', 'One part of the map is missing.'],
       ['Pregunta', 'Can she find the lost path?']],
      'Una pista para el público y un desenlace reservado'),
 37: ([['Catálogo', 'The catalogue lists a short film from San Luis.'],
       ['Año', 'The film is from twenty fourteen.'],
       ['Duración', 'It lasts three minutes and two seconds.'],
       ['Propuesta', 'Our class could show it on Friday.']],
      'Datos de la obra y una propuesta de aula'),
 38: ([['Escena', 'A red boat crosses the river.'],
       ['Detalle', 'The camera follows it from the shore.'],
       ['Opinión', 'I like this scene because the boat is easy to follow.'],
       ['Efecto', 'The bright colour helps me see it against the water.']],
      'De un detalle visible a una valoración explicada'),
 39: ([['Interés', 'Some classmates enjoy solving puzzles.'],
       ['Historia', 'This film follows two young detectives.'],
       ['Recomendación', 'I recommend it to mystery fans.'],
       ['Razón', 'Each scene offers a new clue.']],
      'La recomendación responde a un interés determinado'),
 40: ([['Preferencia', 'Some students enjoy comedies.'],
       ['Contraste', 'Others prefer adventure stories.'],
       ['Coincidencia', 'Both groups like films about friendship.'],
       ['Decisión', 'We could choose a funny adventure about two friends.']],
      'Dos preferencias y una razón compartida para elegir'),
 41: ([['Lugar', 'The reading began in the courtyard.'],
       ['Cambio', 'It started to rain.'],
       ['Resultado', 'The chairs got wet, so we moved inside.'],
       ['Continuidad', 'We finished the story in our classroom.'],
       ['Cierre', 'Everyone heard the ending.']],
      'Identificar la causa permite elegir el conector'),
 42: ([['Consulta', 'Twenty students answered our survey.'],
       ['Biblioteca', 'Twelve chose the library.'],
       ['Patio', 'Eight chose the courtyard.'],
       ['Lectura', 'Most of these students preferred the library.'],
       ['Alcance', 'The survey covered one class.']],
      'Una afirmación sobre el grupo que respondió'),
 43: ([['Objeto', 'Our club has a new drawing tablet.'],
       ['Descripción', 'It is small and light.'],
       ['Parte', 'Its screen is bright.'],
       ['Uso', 'We use it to plan our posters.'],
       ['Valoración', "It's easy to carry."]],
      'La pantalla pertenece a la tableta'),
 44: ([['Actividad', 'Our reading session is on Thursday.'],
       ['Cambio', 'Please note that the room has changed.'],
       ['Lugar', 'We will meet in the library.'],
       ['Hora', 'The session starts at four in the afternoon.'],
       ['Cierre', 'Thank you for your understanding.']],
      'Un comunicado que se entiende fuera de la conversación'),
 45: ([['Propuesta', 'We would like to organise a drawing walk.'],
       ['Motivo', 'Our visitors want to sketch local buildings.'],
       ['Encuentro', 'We will meet at the school gate on Friday morning.'],
       ['Horario', 'The walk starts at nine.'],
       ['Alternativa', 'If it rains, we will draw from photos in the classroom.']],
      'Una propuesta y un segundo párrafo para ponerla en práctica')}
