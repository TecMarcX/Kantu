"""Guías para revisar la función de cada oración en textos de cuarto de secundaria."""
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, oscuro, linea, cielo, arena, lila, menta, madera, texto,
)

tonos = (azul, '#0a6453', '#633995', madera, oscuro, '#8e3650')
fondos = (cielo, menta, lila, arena, '#e6eef2', '#f8dce5')


def escribe10(codigo):
    numero = int(codigo)
    campos, pie = esquemas[numero]
    unidad = (numero - 1) // 6
    dibujo = SVG((unidad + numero) % 5)
    dibujo.box(17, 10, 686, 243, blanco, 17)
    paso = 232 / len(campos)
    altura = paso - 5
    if unidad == 1:
        dibujo.line(53, 44, 53, 217, linea, 6)
    if unidad == 8:
        division = (3 if len(campos) >= 5 else 2) * paso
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
            dibujo.line(228, inicio + altura + 2, 670, inicio + altura + 2, tono, 1)
        elif unidad == 6:
            dibujo.box(24, inicio, 666, altura, fondo, 11)
            dibujo.box(34, y - 11, 32, 22, blanco, 2, tono, 2)
            dibujo.path(f'M35 {y-10} l15 12 l15 -12', 'none', tono, 2)
            dibujo.lines(143, y, etiqueta, 136, altura, 20, tono, True, 2)
        elif unidad == 7:
            dibujo.box(27, inicio, 661, altura, fondo, 10)
            dibujo.dot(52, y, 15, blanco, tono, 3)
            dibujo.path(f'M52 {y-10} v10 l7 2', 'none', tono, 3)
            dibujo.lines(145, y, etiqueta, 138, altura, 20, tono, True, 2)
        else:
            dibujo.box(63, inicio, 628, altura, fondo, 6)
            dibujo.lines(139, y, etiqueta, 141, altura + 1, 18, tono, True, 2)
            dibujo.line(213, y - 11, 213, y + 11, tono, 2)
        dibujo.lines(centro, y, frase, ancho, paso - 1.5, 22, tinta, True, 2)
    dibujo.box(25, 263, 670, 62, blanco, 17)
    dibujo.lines(360, 294, pie, 637, 59, 23, tinta, True, 2)
    return dibujo.out()


esquemas = {1: ([['Rutina', 'I usually write about school events.'],
      ['Cambio', 'This month I am working at a local museum.'],
      ['Duración', 'I am helping the museum team for two weeks.'],
      ['Tarea', 'We are preparing a guide for young visitors.'],
      ['Regreso', 'After the visit, I will return to the school paper.']],
     'Una colaboración breve con un museo'),
 2: ([['Lugar', 'Our reading group usually meets outside.'],
      ['Ambiente', 'The yard is often quiet after lunch.'],
      ['Excepción', 'We sometimes move indoors when it rains.'],
      ['Frecuencia', 'We hardly ever cancel a meeting.'],
      ['Razón', 'There is always another place to read.']],
     'Una costumbre flexible en días de lluvia'),
 3: ([['Opinión', 'I think our map is clear.'],
      ['Evidencia', 'The symbols are easy to recognise.'],
      ['Duda', 'Some visitors need more detail.'],
      ['Propuesta', 'We are thinking about adding a second page.'],
      ['Consulta', 'Which places would you include on it?']],
     'Una opinión y una propuesta abierta'),
 4: ([['Registro', 'We count visits to the reading room every week.'],
      ['Tendencia', 'The number of visits is growing this month.'],
      ['Inicio', 'We recorded twenty visits in the first week.'],
      ['Dato reciente', 'The latest count was thirty.'],
      ['Seguimiento', 'We will check the figures again next week.']],
     'Del conteo habitual al cambio observado'),
 5: ([['Escena', 'One player is moving towards the basket.'],
      ['Apoyo', 'A teammate is turning to the left.'],
      ['Detalle', 'Both players are watching the ball.'],
      ['Explicación', 'Teams use open spaces to create passing options.']],
     'Una jugada imaginada para una revista'),
 6: ([['Motivo', 'I am writing about our meeting on Friday.'],
      ['Cambio', 'We are using the library this week.'],
      ['Referencia', 'The usual room is closed for repairs.'],
      ['Pedido', 'Could you please confirm that you received this message?']],
     'Aviso formal de un cambio temporal'),
 7: ([['Antes', 'This room used to be a small shop.'],
      ['Costumbre', 'My cousins used to buy wool here.'],
      ['Cambio', 'The shop closed five years ago.'],
      ['Presente', 'Today the room is a community library.'],
      ['Continuidad', 'Our family still visits the same building.']],
     'Una antigua tienda y sus nuevos lectores'),
 8: ([['Evidencia', 'This old photograph shows a street in Lima.'],
      ['Detalle', 'There are flags above the street.'],
      ['Pregunta', 'Did people use to gather here on holidays?'],
      ['Límite', 'One picture cannot answer that question.'],
      ['Fuente', 'We need accounts from the same period.']],
     'De una imagen a una pregunta histórica'),
 9: ([['Marco', 'Our boat used to carry a box of books.'],
      ['Ritual', 'Every Friday we would stop at the same village.'],
      ['Turno', 'Children would choose a book and leave another one.'],
      ['Quiebre', 'One Friday a new box arrived.'],
      ['Desenlace', 'It contained stories written by local children.']],
     'Un viernes distinto en la ruta de los libros'),
 10: ([['Pasado', 'I used to take the bus to school.'],
       ['Cambio', 'My new school is close to home.'],
       ['Adaptación', 'I am used to walking there now.'],
       ['Proceso', 'I am still getting used to the early start.']],
      'Costumbre anterior y adaptación actual'),
 11: ([['Dato', 'Eleven people took part in a photography project.'],
       ['Presentación', 'They showed their work in December.'],
       ['Vínculo', 'Our school club read about the exhibition.'],
       ['Efecto', 'We have added captions to our own photographs.'],
       ['Alcance', 'Visitors can now read the story behind each image.']],
      'Una noticia real inspira una respuesta escolar ficticia'),
 12: ([['Pasado', 'We used to offer only printed guides.'],
       ['Novedad', 'We have added audio guides this year.'],
       ['Continuidad', 'We still lend the printed guides.'],
       ['Cambio', 'Visitors no longer need to choose just one format.'],
       ['Opción', 'They can use both on the same visit.']],
      'Un servicio que crece sin perder la versión anterior'),
 13: ([['Acuerdo', 'We share a study table at home.'],
       ['Regla', 'Everyone has to leave it clean.'],
       ['Turno', 'I have to put the pencils away.'],
       ['Reparto', 'My brother has to return the books.'],
       ['Cierre', 'We must leave space for the next person.']],
      'De una regla general a dos responsabilidades'),
 14: ([['Materiales', 'You do not have to bring a notebook.'],
       ['Permiso', 'You can use your own if you prefer.'],
       ['Apoyo', 'We provide paper and pencils.'],
       ['Límite', 'You must not take the models home.']],
      'Entrada al taller y cuidado de los modelos'),
 15: ([['Visita', 'Our class is planning a visit in June.'],
       ['Reserva', 'Do we have to book in advance?'],
       ['Docente', 'Does our teacher have to send a letter?'],
       ['Material', 'What do we need to bring?'],
       ['Cortesía', 'Thank you for your help.']],
      'Tres preguntas para precisar requisitos'),
 16: ([['Condición', 'The team must keep the main route clear.'],
       ['Finalidad', 'Visitors need space to turn near the tables.'],
       ['Consejo', 'We should mark the route on the plan.'],
       ['Razón', 'This will help us spot possible obstacles.']],
      'Reglas y apoyos para revisar un plano'),
 17: ([['Ayer', 'Yesterday we had to number all the boxes.'],
       ['Evidencia', 'We finished that job before lunch.'],
       ['Hoy', 'Today we have to check the labels.'],
       ['Mañana', 'Tomorrow we will have to return the empty boxes.'],
       ['Control', 'We will record each return on a list.']],
      'Una obligación y la prueba de su cumplimiento'),
 18: ([['Proyecto', 'Our newsletter uses original drawings.'],
       ['Regla', 'We must check each drawing before publication.'],
       ['Límite', 'We must not include private details.'],
       ['Alternativa', 'If a label gives a real address, replace it.'],
       ['Ejemplo', 'Use an imaginary street name instead.']],
      'Un envío escolar sin información privada'),
 19: ([['Interés', 'Our group enjoys drawing local pottery.'],
       ['Preferencia', 'We prefer sketching the shapes to taking photos.'],
       ['Otra voz', 'Some classmates enjoy writing about the colours.'],
       ['Coincidencia', 'Both groups want to make a small guide.'],
       ['Acuerdo', 'We can combine our pictures and their descriptions.']],
      'Una guía sobre cerámica hecha entre dos equipos'),
 20: ([['Opciones', 'We can visit the exhibition or attend the play.'],
       ['Decisión', 'I would rather see the play today.'],
       ['Razón', 'The exhibition is open all week.'],
       ['Alternativa', 'We could visit it on Friday.'],
       ['Pregunta', 'Would that plan work for you?']],
      'Una elección de hoy que deja abierta otra fecha'),
 21: ([['Objeto', 'The cards are on the front desk.'],
       ['Acción', 'Please hand them out before the game.'],
       ['Reserva', 'We have some spare cards in a box.'],
       ['Cuidado', 'Put them away after the last round.'],
       ['Comprobación', 'Check that the box is closed.']],
      'Entregar y guardar las tarjetas'),
 22: ([['Problema', 'We are looking for our project notebook.'],
       ['Detalle', 'It has a green cover and a yellow label.'],
       ['Pedido', 'Please look for it in the reading room.'],
       ['Cuidado', 'If you find it, please look after it.'],
       ['Entrega', 'Our teacher will collect it after class.']],
      'Buscar un cuaderno y cuidarlo hasta la entrega'),
 23: ([['Motivo', 'The hall is unavailable on Monday.'],
       ['Decisión', 'We have put off the workshop until Thursday.'],
       ['Continuidad', 'The same group will lead the session.'],
       ['Registro', 'The committee has postponed the workshop until Thursday.']],
      'Dos registros para una misma postergación'),
 24: ([['Recuerdo', 'I remember saving the final version.'],
       ['Ubicación', 'It is in the project folder.'],
       ['Encargo', 'Remember to send a copy to the editor.'],
       ['Seguimiento', 'Please record the date after you send it.']],
      'Una experiencia pasada y una tarea pendiente'),
 25: ([['Situación', 'Our school play starts late in the afternoon.'],
       ['Problema', 'Some students leave before it ends.'],
       ['Hipótesis', 'If the play started earlier, more students would stay.'],
       ['Límite', 'This is only a proposal.'],
       ['Consulta', 'Which time would work best for your class?']],
      'Una modificación que el grupo todavía discute'),
 26: ([['Dilema', 'You have more sketches than space on the wall.'],
       ['Consejo', 'If I were you, I would choose three.'],
       ['Razón', 'Each drawing needs room for a short caption.'],
       ['Opción', 'You could keep the others in a folder.'],
       ['Cierre', 'The final choice is yours.']],
      'Una sugerencia con espacio para decidir'),
 27: ([['Hipótesis', 'If we had more space, we could add two tables.'],
       ['Uso previsto', 'We would use them for group work.'],
       ['Posibilidad', 'More readers might join us after school.'],
       ['Límite', 'We need to check how much room each table takes.']],
      'Una misma condición con tres alcances'),
 28: ([['Contexto', 'Our school has an open court.'],
       ['Plan', 'If it rains, we will move the games indoors.'],
       ['Alternativa', 'We do not have a covered court.'],
       ['Hipótesis', 'If we had one, we would still play on the court.']],
      'Dos escenarios con distinto grado de realidad'),
 29: ([['Condición', 'If the signs were larger, visitors would find the hall faster.'],
       ['Razón', 'The current signs are hard to read from a distance.'],
       ['Resultado', 'We would save paper if we reused the old frames.'],
       ['Precisión', 'We would only need new labels.']],
      'Dos órdenes para destacar ideas distintas'),
 30: ([['Necesidad', 'Late visitors often miss the first demonstration.'],
       ['Propuesta', 'If we repeated it, more people could see the model.'],
       ['Beneficio', 'They could also ask questions.'],
       ['Objeción', 'However, our team has little time between sessions.'],
       ['Prueba', 'We could try a shorter version on Friday.'],
       ['Medida', 'We would count how many visitors stay.']],
      'Una mejora con una condición para probarla'),
 31: ([['Lugar', 'These fishing boats are used on the coast of Peru.'],
       ['Material', 'They are made of reeds.'],
       ['Forma', 'The reeds are tied together in bundles.'],
       ['Oficio', 'Local fishers keep this tradition alive.']],
      'Material, forma y trabajo en Huanchaco'),
 32: ([['Soporte', 'A loom holds the threads in place.'],
       ['Inicio', 'First, several threads are held parallel to each other.'],
       ['Cruce', 'Then another thread is passed across them.'],
       ['Patrón', 'The pattern is repeated many times.'],
       ['Producto', 'The cloth is woven on the loom.']],
      'Del hilo a la tela en una descripción breve'),
 33: ([['Conjunto', 'The catalogue shows two painted doors from Peru.'],
       ['Función', 'Each door is part of a small wooden box.'],
       ['Detalle', 'The painted scenes are shown side by side.'],
       ['Crédito', 'The artists are named below the pictures.'],
       ['Lectura', 'Check each name before writing a caption.']],
      'Dos puertas y dos créditos de autor'),
 34: ([['Nombre', 'This is a folding book stand.'],
       ['Material', 'It is made of thick cardboard.'],
       ['Propósito', 'It is designed to hold a book open.'],
       ['Uso', 'The stand is used for reading at a desk.'],
       ['Ventaja', 'It folds flat after use.']],
      'Un soporte descrito para quien lo va a usar'),
 35: ([['Encargo', 'Return the empty bag to the collection desk.'],
       ['Revisión', 'Each bag is checked by our team.'],
       ['Condición', 'Bags in good condition are used again.'],
       ['Excepción', 'Other bags are set aside for a second check.'],
       ['Información', 'Our team records the result of each check.']],
      'Qué ocurre después de devolver la bolsa'),
 36: ([['Lugar', 'This metal bridge is in southern Peru.'],
       ['Detalle', 'Diagonal bars are visible in the photograph.'],
       ['Nombre', 'It is known locally as the Iron Bridge.'],
       ['Historia', 'The bridge was opened in the nineteenth century.'],
       ['Lectura', 'The photograph shows a later stage in its history.']],
      'Descripción actual y apertura histórica'),
 37: ([['Regla', 'Only the revised map shows the new bridge.'],
       ['Pista', 'This copy shows the bridge near the station.'],
       ['Resultado', 'It must be the revised map.'],
       ['Control', 'The date on the back matches our records.']],
      'Una pista exclusiva y un segundo control'),
 38: ([['Criterio', 'The final notice says Friday.'],
       ['Observación', 'This copy says Wednesday.'],
       ['Descarte', 'It cannot be the final notice.'],
       ['Medida', 'We need to request the correct copy.']],
      'Una fecha incompatible con el acta'),
 39: ([['Hecho', 'The workshop room is empty.'],
       ['Hipótesis', 'The group may be in the library.'],
       ['Alternativa', 'The session might start later today.'],
       ['Control', 'I will check the programme and ask the organiser.']],
      'Una observación y dos hipótesis'),
 40: ([['Fuente', 'A public report described gulls on a river in Peru.'],
       ['Hallazgo', 'The birds were resting near the water.'],
       ['Pregunta', 'Will the same birds be there next week?'],
       ['Posibilidad', 'Some may move to another area.'],
       ['Límite', 'The report does not answer our question.']],
      'Un dato de noviembre y una pregunta posterior'),
 41: ([['Regla', 'Every folder must be on the desk by noon.'],
       ['Dato', 'Only the blue team uses a star on its label.'],
       ['Pista', 'This folder has a star on its label.'],
       ['Conclusión', 'It must be the blue team folder.']],
      'Dos usos del mismo modal'),
 42: ([['Observación', 'The title is missing from the printed map.'],
       ['Archivo', 'The latest file contains the title.'],
       ['Alternativa', 'We may have an old copy or a printing problem.'],
       ['Prueba', 'We need to compare the file names first.'],
       ['Límite', 'Other explanations are still possible.']],
      'Del síntoma a una comparación que ayuda a decidir'),
 43: ([['Inicio', 'Our reading session starts at nine.'],
       ['Desarrollo', 'At ten, we will be reading a story together.'],
       ['Momento', 'Visitors can join us during the break.'],
       ['Cierre', 'The session ends at eleven.']],
      'Una actividad vista desde dentro del horario'),
 44: ([['Horario', 'Both teams start at ten tomorrow.'],
       ['Grupo uno', 'The first team will be welcoming visitors.'],
       ['Grupo dos', 'The second team will be explaining the pictures.'],
       ['Encuentro', 'Both groups will meet in the garden at noon.']],
      'Coincidencia y reunión posterior'),
 45: ([['Consulta', 'Will you be using the panels on Friday afternoon?'],
       ['Necesidad', 'Our class is preparing a small exhibition.'],
       ['Petición', 'If the panels are free, could we borrow them?'],
       ['Compromiso', 'We can return them before the end of the day.']],
      'Dos decisiones antes de usar el material'),
 46: ([['Dato', 'The game is on Friday.'],
       ['Duda', 'The starting time is not final, is it?'],
       ['Otra duda', 'The players are not late, are they?'],
       ['Respuesta', 'We are still waiting for the new timetable.']],
      'Confirmación de datos pendientes'),
 47: ([['Presente', 'The office does not open on Sundays, does it?'],
       ['Hábito', 'The volunteers never work alone, do they?'],
       ['Pasado', 'The team did not send the forms yesterday, did it?'],
       ['Seguimiento', 'Please check the schedule before we reply.']],
      'Una pregunta corta que conserva el tiempo'),
 48: ([['Previsión', 'Our visitors will be arriving on Friday.'],
       ['Consulta', 'They will not be arriving before noon, will they?'],
       ['Lugar', 'We plan to meet them at the main entrance.'],
       ['Petición', 'Could you please confirm the arrival time?']],
      'Un dato compartido y una confirmación formal'),
 49: ([['Lugar', 'Our art fair takes place in Peru.'],
       ['Fecha', 'The workshops begin on Friday.'],
       ['Idioma', 'The programme is available in English and Spanish.'],
       ['Público', 'One room displays work by young artists.'],
       ['Visita', 'Families can visit the exhibition on Saturday.']],
      'Un programa que precisa días, lenguas y participantes'),
 50: ([['Autoría', 'The art team designed a map.'],
       ['Otro aporte', 'The reading team prepared a guide.'],
       ['Diálogo', 'The two teams compared their plans.'],
       ['Revisión', 'The art team changed the map after the meeting.'],
       ['Detalle', 'It now shows the entrance more clearly.']],
      'Dos equipos y una corrección bien atribuida'),
 51: ([['Concesión', 'Although the digital edition is useful, some readers prefer paper.'],
       ['Postura', 'We should keep a small printed edition.'],
       ['Razón', 'Some families share a single device.'],
       ['Resultado', 'A printed copy would give them another option.'],
       ['Medida', 'We could count requests before printing.']],
      'Una opinión que reconoce dos formas de acceso'),
 52: ([['Fuente', 'The national library published a summary of its services.'],
       ['Periodo', 'The figures cover three months.'],
       ['Dato', 'One branch recorded more than nineteen thousand visits.'],
       ['Comparación', 'It also recorded more than eleven thousand loans.'],
       ['Cautela', 'One person can visit a library several times.']],
      'Un resumen de tres meses sin confundir visitas y visitantes'),
 53: ([['Valoración', 'Your report describes the model clearly.'],
       ['Pregunta', 'Who checks each part before the exhibition?'],
       ['Sugerencia', 'Please add the name of the team responsible.'],
       ['Criterio', 'Explain what the team checks for.'],
       ['Control', 'Then compare the results with your original goal.']],
      'Comentarios que producen una revisión verificable'),
 54: ([['Antecedente', 'The national library reported on a travelling book service.'],
       ['Cobertura', 'The service reached nine regions of Peru.'],
       ['Vínculo', 'That report gave our class an idea.'],
       ['Propuesta', 'If we had a book cart, we could visit other classes.'],
       ['Plan', 'Next week we will be preparing a proposal.'],
       ['Consulta', 'Which books would your class like to borrow?']],
      'De una noticia nacional a una propuesta del aula')}
