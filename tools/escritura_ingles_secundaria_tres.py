"""Guías para revisar la función de cada oración en textos de tercero de secundaria."""
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, oscuro, linea, cielo, arena, lila, menta, madera, texto,
)

tonos = (azul, '#0a6453', '#633995', madera, oscuro, '#8e3650')
fondos = (cielo, menta, lila, arena, '#e6eef2', '#f8dce5')


def escribe9(codigo):
    numero = int(codigo)
    campos, pie = esquemas[numero]
    unidad = (numero - 1) // 6
    dibujo = SVG((unidad + numero) % 5)
    dibujo.box(17, 10, 686, 243, blanco, 17)
    paso = 232 / len(campos)
    altura = paso - 5
    if unidad == 1:
        dibujo.line(53, 44, 53, 217, linea, 6)
    if unidad == 7:
        division = 3 * paso
        for i, alto in enumerate([division, 232 - division]):
            inicio = 16 + i * division
            dibujo.box(25, inicio, 33, alto - 2, tonos[i], 8)
            texto(dibujo, 41, inicio + alto / 2 + 7, i + 1, 25, blanco, 23)
    for i, (etiqueta, frase) in enumerate(campos):
        y = 16 + (i + .5) * paso
        tono, fondo = tonos[i], fondos[i]
        ancho, centro = 459, 451
        inicio = y - altura / 2
        if unidad == 0:
            dibujo.box(28, inicio, 660, altura, fondo, 13)
            dibujo.dot(51, y - 5, 8, tono)
            dibujo.path(f'M37 {y+12} q14 -21 28 0 Z', tono, tono, 2)
            dibujo.lines(144, y, etiqueta, 139, altura, 20, tono, True, 2)
        elif unidad == 1:
            dibujo.dot(53, y, 17, tono, blanco, 2)
            texto(dibujo, 53, y + 7, i + 1, 25, blanco, 20)
            dibujo.lines(146, y, etiqueta, 133, altura, 20, tono, True, 2)
            dibujo.box(217, inicio, 472, altura, fondo, 14)
        elif unidad == 2:
            dibujo.box(26, inicio, 664, altura, fondo, 9)
            dibujo.box(26, inicio, 184, altura, tono, 9)
            dibujo.lines(118, y, etiqueta, 161, altura, 20, blanco, True, 2)
        elif unidad == 3:
            dibujo.box(29, inicio, 6, altura, tono, 2)
            dibujo.lines(124, y, etiqueta, 159, altura, 22, tono, True, 2)
            dibujo.line(206, y - 14, 206, y + 14, linea, 2)
            if i:
                dibujo.line(45, inicio - 2.5, 677, inicio - 2.5, linea, 1)
        elif unidad == 4:
            dibujo.box(27, inicio, 661, altura, fondo, 11)
            dibujo.path(f'M43 {y-10} h12 v20 h-12 M65 {y-10} h-5 v20 h5', 'none', tono, 3)
            dibujo.lines(142, y, etiqueta, 141, altura, 21, tono, True, 2)
        elif unidad == 5:
            dibujo.box(30, inicio, 160, altura, fondo, 12)
            dibujo.lines(109, y, etiqueta, 144, altura, 20, tono, True, 2)
            dibujo.path(f'M198 {y-7} l8 7 l-8 7', 'none', tono, 4)
            dibujo.line(228, y + 25, 670, y + 25, tono, 1)
        elif unidad == 6:
            dibujo.box(24, inicio, 666, altura, fondo, 11)
            dibujo.box(34, y - 11, 32, 22, blanco, 2, tono, 2)
            dibujo.path(f'M35 {y-10} l15 12 l15 -12', 'none', tono, 2)
            dibujo.lines(143, y, etiqueta, 136, altura, 20, tono, True, 2)
        else:
            dibujo.box(63, inicio, 628, altura, fondo, 6)
            dibujo.lines(139, y, etiqueta, 141, altura + 1, 18, tono, True, 2)
            dibujo.line(213, y - 11, 213, y + 11, tono, 2)
        dibujo.lines(centro, y, frase, ancho, paso - 1.5, 22, tinta, True, 2)
    dibujo.box(25, 263, 670, 62, blanco, 17)
    dibujo.lines(360, 294, pie, 637, 59, 23, tinta, True, 2)
    return dibujo.out()


esquemas = {1: ([['Firma', 'I write for our school magazine.'],
      ['Colega', 'My friend Rosa takes the photos.'],
      ['Colaboración', 'We choose the best pictures together.'],
      ['Cierre', 'We hope you enjoy our first issue.']],
     'Del trabajo de cada integrante a la bienvenida conjunta'),
 2: ([['Costumbre', 'I usually go to the workshop on foot.'],
      ['Excepción', 'On rainy days I take the bus.'],
      ['Razón', 'It stops right outside the building.'],
      ['Efecto', 'My drawings stay dry in my bag.']],
     'Una condición recurrente explica la elección del transporte'),
 3: ([['Coincidencia', 'Both students enjoy competition.'],
      ['Contraste', 'Luis plays volleyball while Marta prefers swimming.'],
      ['Motivo', 'He likes working with a team.'],
      ['Otra razón', 'She likes improving her own time.']],
     'Una coincidencia abre el texto y dos razones explican el contraste'),
 4: ([['Lugar', 'A group of artisans worked on new designs in southern Peru.'],
      ['Producto', 'They developed twelve textile prototypes.'],
      ['Apoyo', 'A local technical team supported the group.'],
      ['Detalle', 'The artisans worked on sizes and new stitches.']],
     'El sujeto permite distinguir la creación del apoyo técnico'),
 5: ([['Costumbre', 'Our class shares a story every Friday.'],
      ['Origen', 'The tradition started last year.'],
      ['Episodio', 'A visitor told us a story about a river.'],
      ['Continuidad', 'Now a different student chooses the story each week.']],
     'Una escena del pasado explica la práctica de hoy'),
 6: ([['Presentación', 'Elena draws scenes from her neighbourhood.'],
      ['Rutina', 'She keeps her sketches in a folder.'],
      ['Trabajo común', 'She and her friends choose a picture each month.'],
      ['Destino', 'They display it in the school library.']],
     'La voz pasa de una autora a todo su equipo'),
 7: ([['Producción', 'I have designed three posters for our art club.'],
      ['Apoyo', 'My sister has helped me with the colours.'],
      ['Resultado', 'The posters show different parts of our town.'],
      ['Propuesta', 'We can display them at the school fair.']],
     'Los logros explican qué material está disponible hoy'),
 8: ([['Texto', 'Lucia has written a short article.'],
      ['Ilustración', 'I have drawn a map of the valley.'],
      ['Fotos', 'Our friends have taken photos of the river.'],
      ['Destino', 'All three contributions will appear in our magazine.']],
     'La lista combina tres participios irregulares y un destino'),
 9: ([['Pregunta', 'Have you ever travelled by boat?'],
      ['Experiencia', 'I have crossed a river by boat.'],
      ['Pendiente', 'I have never spent a night on a boat.'],
      ['Interés', 'I would like to try it one day.']],
     'Una pregunta de experiencia admite una respuesta con matices'),
 10: ([['Rutina', 'We train twice a week.'],
       ['Acumulado', 'We have entered three competitions this year.'],
       ['Resultado', 'Our team has won once.'],
       ['Próximo paso', 'We are preparing for another event.']],
      'El total de participaciones se distingue de la rutina semanal'),
 11: ([['Visita', 'Our class has been to the museum.'],
       ['Regreso', 'We are back at school now.'],
       ['Otra salida', 'Our teacher has gone to the museum with another group.'],
       ['Referencia', 'She will return this afternoon.']],
      'Quien escribe ya volvió y la docente todavía está fuera'),
 12: ([['Experiencia', 'I have visited the reserve twice.'],
       ['Momento', 'I went there with my class last July.'],
       ['Paisaje', 'We saw the desert next to the sea.'],
       ['Recuerdo', 'I drew the coastline in my notebook.']],
      'El relato cambia de tiempo cuando nombra una ocasión terminada'),
 13: ([['Relación', 'I have known Sara for three years.'],
       ['Origen', 'We met at a school debate.'],
       ['Continuidad', 'We have been friends for a long time.'],
       ['Presente', 'We still prepare our speeches together.']],
      'La duración se conecta con una amistad que continúa'),
 14: ([['Inicio', 'We have kept a notebook since we joined the club.'],
       ['Contenido', 'It contains notes about our school garden.'],
       ['Otro hito', 'Our teacher has kept copies since March.'],
       ['Uso', 'We compare our notes at the end of each month.']],
      'Un hecho y una fecha pueden señalar el comienzo'),
 15: ([['Avance', 'We have already printed the poster.'],
       ['Verificación', 'The dates are correct.'],
       ['Pendiente', 'We have not added the captions yet.'],
       ['Acción', 'We will check them after lunch.']],
      'El acta distingue un resultado comprobado de una tarea pendiente'),
 16: ([['Novedad', 'The museum has just confirmed our visit.'],
       ['Fecha', 'We can enter on Friday morning.'],
       ['Cantidad', 'We need just one copy of the letter.'],
       ['Siguiente paso', 'I will bring it to class.']],
      'El mismo adverbio marca cercanía temporal o cantidad'),
 17: ([['Antecedente', 'We sent our proposal on Monday.'],
       ['Pregunta', 'Have you chosen a date yet?'],
       ['Motivo', 'We need to arrange transport for the group.'],
       ['Cortesía', 'Thank you for your time.']],
      'La pregunta consulta el estado sin atribuir una demora'),
 18: ([['Cierre', 'We lent thirty books last week.'],
       ['Avance', 'We have lent eighteen books so far this week.'],
       ['Corte', 'Today is Wednesday.'],
       ['Revisión', 'We will compare the totals on Friday.']],
      'El dato parcial se distingue de una semana completa'),
 19: ([['Fundación', 'Arturo founded the museum in the nineteen sixties.'],
       ['Otro momento', 'Its new facilities opened in twenty sixteen.'],
       ['Distinción', 'The two events happened decades apart.'],
       ['Lectura', 'The museum is older than its current building.']],
      'La fecha del museo y la fecha de sus instalaciones no coinciden'),
 20: ([['Lugar', 'Caral is in the valley of the Supe River.'],
       ['Edad', 'The site is about five thousand years old.'],
       ['Construcción', 'People built large platforms and circular plazas there.'],
       ['Inscripción', 'The site joined the World Heritage List in two thousand and nine.']],
      'Una antigüedad aproximada y una fecha de reconocimiento'),
 21: ([['Escena', 'People were waiting at the bus stop.'],
       ['Hecho', 'A van hit an empty parked car.'],
       ['Momento', 'It was raining when the incident happened.'],
       ['Límite', 'The cause is still unknown.']],
      'Una escena conocida no basta para explicar la causa'),
 22: ([['Escena', 'We were waiting for the bus when the news arrived.'],
       ['Motivo', 'The road was closed because of heavy rain.'],
       ['Cambio', 'We took a different route.'],
       ['Aviso', 'Our teacher sent the new arrival time to the school.']],
      'Una noticia confirmada explica el cambio de ruta'),
 23: ([['Fuente', 'The national library shared its annual figures.'],
       ['Alcance', 'The programme reached more than six thousand people.'],
       ['Servicio', 'It brought books to communities far from libraries.'],
       ['Sentido', 'Readers could find books closer to home.']],
      'Una cifra de personas se distingue de una cantidad de libros'),
 24: ([['Resultado', 'Our school won the relay race on Friday.'],
       ['Retroceso', 'Earlier that morning the team felt nervous.'],
       ['Escena', 'The crowd was cheering as the last runner turned the corner.'],
       ['Cierre', 'She crossed the line just ahead of the other runners.']],
      'El resultado abre la crónica y una señal permite volver atrás'),
 25: ([['Rutina', 'I play volleyball three times a week.'],
       ['Otra rutina', 'My cousin runs three times a week.'],
       ['Igualdad', 'She trains as often as I do.'],
       ['Diferencia', 'Her sessions are shorter than mine.']],
      'La frecuencia coincide aunque cambie la duración de cada sesión'),
 26: ([['Momento', 'We timed both routes on Monday.'],
       ['Recorrido', 'The river route took thirty minutes.'],
       ['Referencia', 'The park route took twenty minutes.'],
       ['Diferencia', 'The river route took ten minutes longer than the park route.']],
      'Una resta de tiempos acompaña la comparación'),
 27: ([['Criterio', 'We checked attendance at three practice sessions.'],
       ['Pareja', 'Tuesday was better than Monday for attendance.'],
       ['Grupo', 'Thursday was the best of the three.'],
       ['Propuesta', 'We suggest another practice session on Thursday.']],
      'La recomendación depende de qué se midió en el club'),
 28: ([['Elección', 'I chose the spectacled bear for our blog.'],
       ['Opinión', 'For me, it is one of the most interesting animals in Peru.'],
       ['Alimento', 'It eats fruit and bromeliads.'],
       ['Refugio', 'It uses trees for shelter.']],
      'Una preferencia personal y dos datos sobre el oso'),
 29: ([['Tema', 'Both films tell the same story.'],
       ['Extensión', 'The first film is much shorter.'],
       ['Claridad', 'The second film is less confusing.'],
       ['Juicio', 'I find the second ending more interesting.']],
      'Un mismo criterio de comparación para cada oración'),
 30: ([['Contexto', 'We compared our travel journals.'],
       ['Mapas', 'Your map is clearer than mine.'],
       ['Relatos', 'My story is longer than yours.'],
       ['Propuesta', 'We can use your map with my story.']],
      'El nombre omitido se recupera de la misma comparación'),
 31: ([['Elemento', 'The title is very small.'],
       ['Prueba', 'I can still read it.'],
       ['Problema', 'The caption is too small for me to read.'],
       ['Solicitud', 'Could you make the caption larger?']],
      'El límite de lectura determina qué parte necesita un cambio'),
 32: ([['Documento', 'I tested the guide at our school fair.'],
       ['Partes', 'The first page has too many steps.'],
       ['Contenido', 'It also has too much information.'],
       ['Propuesta', 'We can move some details to the back.']],
      'El nombre elegido determina cómo se expresa el exceso'),
 33: ([['Grupo', 'Twelve readers are coming today.'],
       ['Capacidad', 'The room is large enough for everyone.'],
       ['Falta', 'We do not have enough chairs.'],
       ['Acción', 'We need two more chairs.']],
      'El tamaño del aula y el número de asientos son requisitos distintos'),
 34: ([['Elección', 'I chose a painted door from Ayacucho.'],
       ['Cualidad', 'The design was so detailed that I looked again.'],
       ['Cambio', 'I noticed a pattern near the edge.'],
       ['Actividad', 'I drew the pattern in my notebook.']],
      'La reacción se apoya en un detalle de una pieza elegida'),
 35: ([['Contexto', 'We saw a play at school.'],
       ['Escena', 'It had such an unusual ending that we talked for hours.'],
       ['Imágenes', 'The costumes had such bright colours that we drew them.'],
       ['Cierre', 'Our sketches are in the school magazine.']],
      'El artículo depende del número y del sonido que sigue'),
 36: ([['Inicio', 'We chose a short film because we had little time.'],
       ['Efecto', 'The story was clear, so we followed it easily.'],
       ['Intensidad', 'The ending was so surprising that we watched it again.'],
       ['Balance', 'We recommend it for a short break.']],
      'Lee qué información aparece inmediatamente después del enlace'),
 37: ([['Destino', 'We are going to Trujillo next week.'],
       ['Visita', 'We are going to visit Chan Chan.'],
       ['Tarea', 'Each team is going to study a different detail.'],
       ['Producto', 'We will share our sketches in class.']],
      'El primer destino es una ciudad y la segunda línea anuncia una actividad'),
 38: ([['Acuerdo', 'We are going to display six photographs.'],
       ['Pendiente', 'We still need the names of the photographers.'],
       ['Oferta', 'I will check the credits for you.'],
       ['Pregunta', 'Could you send me the list?']],
      'La intención del grupo y la tarea individual tienen sujetos diferentes'),
 39: ([['Registro', 'Sixty people visited the fair on the first Saturday.'],
       ['Cambio', 'The next Saturday we counted fifteen more visitors.'],
       ['Previsión', 'We think attendance will rise again.'],
       ['Límite', 'We do not know the final number yet.']],
      'Dos recuentos pasados y una predicción sin cifra confirmada'),
 40: ([['Continuidad', 'We are still going to Huancayo on Saturday.'],
       ['Cambio', 'We are not going to visit the museum.'],
       ['Reemplazo', 'We are going to visit the park instead.'],
       ['Constante', 'Our return time will stay the same.']],
      'Solo una actividad cambia en la nueva versión'),
 41: ([['Pedido', 'I booked a place for Saturday.'],
       ['Registro', 'My ticket shows Sunday.'],
       ['Solicitud', 'Could you please change my ticket to Saturday?'],
       ['Verificación', 'Please let me know when the change is complete.']],
      'El pedido original y lo que figura en el comprobante deben distinguirse'),
 42: ([['Encargo', 'We ordered twenty folders for the fair.'],
       ['Recibido', 'We have received sixteen folders so far.'],
       ['Pedido', 'Could you send the remaining four by Friday?'],
       ['Cierre', 'Please confirm the delivery date.']],
      'El saldo se verifica antes de pedir la entrega pendiente'),
 43: ([['Autoría', 'You drew the map for our newsletter.'],
       ['Disculpa', 'I am sorry for leaving out your name.'],
       ['Efecto', 'The map appeared without a credit.'],
       ['Reparación', 'I will add your name today.'],
       ['Consulta', 'Could you check the corrected page?']],
      'La persona afectada puede revisar la reparación que se propone'),
 44: ([['Apertura', 'Thank you for telling us about the error.'],
       ['Disculpa', 'We are sorry about the wrong date.'],
       ['Hecho', 'We have already corrected the list.'],
       ['Pendiente', 'We will send your new tickets tomorrow.'],
       ['Seguimiento', 'Please contact us if you need help.']],
      'El tiempo de cada verbo distingue reparación y compromiso'),
 45: ([['Contexto', 'We compared two ways to reach the library.'],
       ['Ventaja', 'Cycling usually takes less time.'],
       ['Condición', 'We have several boxes of books today.'],
       ['Decisión', 'Although cycling is faster, we prefer the bus today.'],
       ['Razón', 'We can carry the boxes together.']],
      'Una ventaja reconocida no obliga a recomendar siempre lo mismo'),
 46: ([['Origen', 'I chose a photograph from southern Peru.'],
       ['Tema', 'It shows lines in the desert near Nasca.'],
       ['Equipo', 'Our Peruvian team prepared the display.'],
       ['Versión', 'We wrote the first caption in Spanish.'],
       ['Edición', 'I checked the English version for our visitors.']],
      'País, localidad, nacionalidad y lenguas requieren revisión'),
 47: ([['Momento', 'We tested our guide on Monday.'],
       ['Obstáculo', 'Two readers missed the entrance on the map.'],
       ['Respuesta', 'We marked the entrance with a circle.'],
       ['Avance', 'Since then, we have improved the labels.'],
       ['Pendiente', 'We have not tested the new map yet.'],
       ['Siguiente paso', 'We will test it on Friday.']],
      'La primera prueba explica qué queda por comprobar en la versión nueva'),
 48: ([['Objetivo', 'We are preparing a guide for the cultural fair.'],
       ['Prueba', 'We tested two covers last week.'],
       ['Hallazgo', 'More readers chose the cover with the map.'],
       ['Cambio', 'We have added the map to our final design.'],
       ['Plan', 'We are going to print a sample on Friday.'],
       ['Decisión', 'Could you approve the design by Thursday?']],
      'La solicitud final debe poder resolverse antes del paso que depende de ella')}
