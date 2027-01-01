"""Paneles de escritura en inglés para primero de secundaria."""
from tecnologia_quinto import SVG,blanco,tinta,gris,azul,verde,violeta,cielo,arena,lila,menta,tabla,texto
fondos=[cielo,menta,lila]
colores=[azul,'#046455','#6533a0']

def escriturain7(codigo):
    numero=int(codigo)
    rotulos,pie=esquemas[numero]
    d=SVG(numero%5)
    d.box(17,12,686,240,blanco,17)
    for orden,(rotulo,frase) in enumerate(rotulos):
        y=58+orden*74
        x=156
        d.box(35,y-32,648,64,fondos[orden],12)
        if numero%3==1:
            d.dot(64,y,19,colores[orden])
            texto(d,64,y+7,orden+1,35,blanco,21)
            texto(d,x,y+7,rotulo,132,colores[orden],21)
        elif numero%3==2:
            d.box(42,y-23,176,46,colores[orden],10)
            texto(d,130,y+7,rotulo,164,blanco,21)
        else:
            d.box(39,y-22,11,44,colores[orden],4)
            texto(d,128,y+7,rotulo,143,colores[orden],21)
            d.arrow(214,y,239,y,colores[orden],3)
        d.lines(459,y,frase,409,59,24,tinta,True,2)
    d.cap(pie,tinta)
    return d.out()

esquemas = {1: ([['Quién', 'I am a student in Piura.'], ['Actividad', 'I draw birds in my notebook.'], ['Aporte', 'My drawings show local birds.']],
     'Tres datos que respaldan una postulación'),
 2: ([['Persona', 'Lia is our new artist.'], ['Costumbre', 'She draws flowers after school.'], ['Trabajo', 'Her pictures fill two pages.']],
     'La voz cambia y los datos se conservan'),
 3: ([['Puesto', 'I want to join the map team.'], ['Capacidad', 'I can draw simple maps.'], ['Prueba', 'Here is my map of our school.']],
     'Una muestra respalda lo que sé hacer'),
 4: ([['Coincidencia', 'We both like watching volleyball.'],
      ['Primer gusto', 'Joel enjoys taking pictures.'],
      ['Contraste', 'But I enjoy writing reports.']],
     'El mismo interés puede llevar a tareas distintas'),
 5: ([['Una dueña', "This is Eva's notebook."], ['Varios dueños', "These are the boys' pencils."], ['Grupo propio', 'Our books are on the shelf.']],
     'Primero identifica a quién pertenece el objeto'),
 6: ([['Cerca', 'Whose bag is this?'], ['Lejos', 'Whose gloves are those?'], ['Pista', 'They are by the window.']],
     'La distancia se mide desde quien escribe'),
 7: ([['Autoría', 'Elisa writes a book review.'], ['Apoyo', 'Rosa helps her with the title.'], ['Resultado', 'They check the text together.']],
     'El pronombre necesita un referente claro'),
 8: ([['Grupo', 'We study in the workshop.'], ['Persona', 'Luz checks the tools.'], ['Grupo', 'We put them away after class.']],
     'En cada oración busca quién actúa'),
 9: ([['Estado', 'The library is usually quiet.'], ['Hábito', 'We often read there.'], ['Límite', 'We never eat in the library.']],
     'El verbo ayuda a ubicar la frecuencia'),
 10: ([['Frecuencia', 'We meet twice a week.'], ['Días', 'We meet on Tuesdays and Fridays.'], ['Hora', 'Both meetings start at four.']],
      'De la frecuencia al horario preciso'),
 11: ([['Escena', 'The students are making a mural.'], ['Detalle', 'Nina is painting a river.'], ['Ubicación', 'Two boys are sitting nearby.']],
      'Una escena y dos detalles visibles'),
 12: ([['Costumbre', 'We usually train outside.'], ['Situación', 'It is raining now.'], ['Cambio', 'We are practising indoors today.']],
      'Un mismo equipo en dos situaciones'),
 13: ([['Responsable', 'Who checks the books?'], ['Contenido', 'What do the groups read?'], ['Lugar', 'Where does each group leave the books?']],
      'La pregunta se ajusta al dato que falta'),
 14: ([['Periodo', 'This report covers five days.'],
       ['Repetición', 'We played chess on three of those days.'],
       ['Evento', 'We drew pictures only once.']],
      'Una semana registrada tiene un límite'),
 15: ([['Elemento', 'There is a river in the valley.'], ['Cantidad', 'There are two bridges.'], ['Ubicación', 'The bridges cross the river.']],
      'Presenta los elementos antes de relacionarlos'),
 16: ([['Primera vez', 'We can see an island.'], ['Detalle nuevo', 'There is a small hill on it.'], ['Lugar conocido', 'The hill is green.']],
      'Un artículo introduce y otro permite retomar'),
 17: ([['Vista', 'We are at the entrance.'], ['Posición', 'The lake is next to the path.'], ['Referencia', 'The hill is behind the lake.']],
      'Conviene conservar el mismo punto de vista'),
 18: ([['Conjunto', 'There are two small green bridges.'],
       ['Otro detalle', 'A tall tree stands nearby.'],
       ['Descripción', 'Its leaves are large and dark.']],
      'Tamaño y color ayudan a elegir el detalle'),
 19: ([['Medida A', 'The red trail is five kilometres long.'],
       ['Medida B', 'The blue trail is three kilometres long.'],
       ['Diferencia', 'The red trail is two kilometres longer.']],
      'Comparar exige una misma unidad de medida'),
 20: ([['Grupo', 'Our map shows three hills.'],
       ['Comparación', 'Pine Hill is higher than Red Hill.'],
       ['Máximo', 'Lake Hill is the highest of the three.']],
      'Un máximo necesita un grupo de referencia'),
 21: ([['Semejanza', 'Both beaches have rocks.'],
       ['Diferencia', 'The northern beach is wider.'],
       ['Contraste', 'But the southern one has more trees.']],
      'Mantén los mismos criterios en ambos paisajes'),
 22: ([['Medida', 'We need two kilos of rice.'], ['Unidades', 'We also need six tomatoes.'], ['Destino', 'The food is for our class project.']],
      'El plural puede estar en la unidad de medida'),
 23: ([['Piezas', 'How many apples do we need?'], ['Cantidad', 'How much juice do we need?'], ['Precio', 'How much do the apples cost?']],
      'La respuesta esperada guía la pregunta'),
 24: ([['Disponible', 'We have some carrots.'], ['Agotado', 'We do not have any milk.'], ['Consulta', 'Do we have any bread?']],
      'Afirmar, negar y preguntar son tareas distintas'),
 25: ([['Se cuenta', 'We have a few potatoes.'], ['Se mide', 'We have a little milk.'], ['Falta un dato', 'Is that enough for the soup?']],
      'Una pequeña cantidad no garantiza que alcance'),
 26: ([['Incluido', 'The meal includes soup and bread.'], ['Elección', 'Choose rice or salad.'], ['Bebida', 'We serve juice without sugar.']],
      'El menú distingue lo incluido de lo opcional'),
 27: ([['Pedido', 'We ordered five rolls.'], ['Entrega', 'We received only three.'], ['Solicitud', 'Could you check the order, please?']],
      'Una consulta precisa facilita la revisión'),
 28: ([['Producto', 'We do not have any pears.'], ['Opción', 'We have fresh oranges.'], ['Consulta', 'Would you like four oranges instead?']],
      'La alternativa se ofrece antes de confirmarla'),
 29: ([['Ayer', 'The room was empty yesterday.'], ['Antes', 'The chairs were outside.'], ['Ahora', 'Today the room is full.']],
      'El tiempo y el sujeto deciden la forma de «be»'),
 30: ([['Llegada', 'We visited an art studio.'],
       ['Recorrido', 'We explored the main room.'],
       ['Apunte', 'We copied a pattern into our notebooks.']],
      'Cada verbo regular conserva la marca de pasado'),
 31: ([['Destino', 'We went to a cultural centre.'], ['Hallazgo', 'We saw a model of the town.'], ['Registro', 'I took notes about the streets.']],
      'Del movimiento a una observación documentada'),
 32: ([['Hecho', 'We visited the first room.'], ['Sin visita', 'We did not enter the second room.'], ['Motivo', 'Its door was closed.']],
      'Una crónica distingue la visita de la intención'),
 33: ([['Destino', 'Where did your class go?'], ['Observación', 'What did you see there?'], ['Estado', 'Was the exhibition open?']],
      'Una pregunta para cada vacío del relato'),
 34: ([['Comienzo', 'First, we walked to the library.'],
       ['Continuación', 'Then we looked at old maps.'],
       ['Cierre', 'Finally, we returned to school.']],
      'El orden del texto sigue el orden de los hechos'),
 35: ([['Oficio', 'Rosa makes woven bags.'],
       ['Rutina', 'She works with coloured thread.'],
       ['Demostración', 'Last Friday she showed us a new pattern.']],
      'Una labor habitual y un hecho documentado'),
 36: ([['Procedencia', 'I am a Peruvian student.'], ['Idioma', 'My class and I study English.'], ['Día', 'We write to our friends on Mondays.']],
      'Un nombre propio puede aparecer en medio de la línea'),
 37: ([['Aporte', 'Thank you for sending your map.'], ['Utilidad', 'It helped us find the river.'], ['Cierre', 'We enjoyed the drawings too.']],
      'Un agradecimiento identifica una ayuda concreta'),
 38: ([['Opinión', 'I think chess is a good choice.'],
       ['Evidencia', 'Six students asked for a chess club.'],
       ['Reserva', 'But we only have two boards.']],
      'Una reserva concreta mejora la propuesta'),
 39: ([['Aviso', 'The club is open.'], ['Necesidad', 'We need more helpers.'], ['Contraste', 'We have space, but we need more chairs.']],
      'El signo y el conector muestran la relación'),
 40: ([['Valoración', 'This map is useful for new students.'],
       ['Rasgo', 'It shows every classroom number.'],
       ['Efecto', 'Students can find their rooms easily.']],
      'Del rasgo del material al uso que permite'),
 41: ([['Hábito', 'We meet in the library every week.'],
       ['Cambio', 'Last Tuesday we visited another school.'],
       ['Hecho', 'We exchanged books with another class.']],
      'El cambio de tema y de tiempo orienta el párrafo'),
 42: ([['Identidad', 'Our club makes maps for visitors.'],
       ['Evidencia', 'Last week we drew a map of the library.'],
       ['Utilidad', 'It helped a new class find the books.']],
      'Antes de publicar, vuelve a cotejar los datos')}
