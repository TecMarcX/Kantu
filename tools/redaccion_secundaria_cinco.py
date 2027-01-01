"""Taller de escritura. Estructura, voces, edición y efectos en el lector."""
from figures import SVG, white as papel, ink as tinta, gray as gris

tonos = ('#194F83', '#734179', '#096353')
fondos = ('#E1EFFF', '#F7E9FD', '#D9F7EC')


def folio(d, partes):
    d.box(37, 23, 646, 217, '#F8FAFD', 9, '#C7D4E6', 2)
    d.line(222, 34, 222, 229, '#DC927E', 2)
    for i, (nota, frase) in enumerate(partes):
        y = 59 + i * 72
        d.lines(136, y, nota, 156, 53, 22, tonos[i], True, 2)
        d.dot(222, y, 8, tonos[i])
        d.lines(452, y, frase, 428, 59, 24, tinta, True, 2)
        if i < 2:
            d.line(53, y + 36, 667, y + 36, '#BDCFDF', 1.5)


def contraste(d, partes):
    for i, (nota, frase) in enumerate(partes[:2]):
        x = 196 + 328 * i
        d.box(x - 155, 22, 310, 136, fondos[i], 14)
        d.box(x - 147, 29, 294, 38, tonos[i], 10)
        d.text(x, 55, nota, 22, papel, True, 278)
        d.lines(x, 111, frase, 288, 79, 23, tinta, True, 3)
        d.line(x, 159, x, 170, gris, 2.5)
        d.line(x, 170, 361, 170, gris, 2.5)
    d.arrow(361, 170, 361, 188, gris, 3)
    d.box(41, 190, 638, 54, fondos[2], 10)
    nota, frase = partes[2]
    d.lines(140, 217, nota, 175, 49, 21, tonos[2], True, 2)
    d.line(236, 196, 236, 238, tonos[2], 2)
    d.lines(455, 217, frase, 421, 50, 22, tinta, True, 2)


def notas(d, partes):
    for i, (nota, frase) in enumerate(partes[:2]):
        y = 76 + i * 111
        d.box(31, y - 49, 305, 98, fondos[i], 11)
        d.box(31, y - 42, 7, 84, tonos[i], 3)
        d.text(185, y - 19, nota, 22, tonos[i], True, 274)
        d.lines(185, y + 16, frase, 287, 55, 21, tinta, True, 2)
        d.arrow(341, y, 376, 132 + (i * 2 - 1) * 18, tonos[i], 3)
    nota, frase = partes[2]
    d.box(383, 40, 304, 185, fondos[2], 15)
    d.lines(534, 79, nota, 271, 57, 24, tonos[2], True, 2)
    d.line(443, 114, 625, 114, tonos[2], 2)
    d.lines(534, 167, frase, 276, 93, 23, tinta, True, 3)


def secuencia(d, partes):
    d.line(125, 51, 595, 51, gris, 3)
    for i, (nota, frase) in enumerate(partes):
        x = 137 + 223 * i
        d.dot(x, 51, 23, tonos[i])
        d.text(x, 59, i + 1, 24, papel, True, 38)
        d.box(x - 104, 84, 208, 153, fondos[i], 14)
        d.lines(x, 116, nota, 192, 51, 22, tonos[i], True, 2)
        d.line(x - 45, 146, x + 45, 146, tonos[i], 2)
        d.lines(x, 190, frase, 190, 81, 22, tinta, True, 3)


def voz(d, partes):
    for i, (nota, frase) in enumerate(partes):
        y = 60 + 71 * i
        d.box(32, y - 31, 170, 62, tonos[i], 11)
        d.lines(117, y, nota, 157, 51, 22, papel, True, 2)
        d.path(f'M213 {y} l20 -14 v28 Z', fondos[i], 'none', 0)
        d.box(228, y - 31, 462, 62, fondos[i], 11)
        d.lines(458, y, frase, 438, 56, 23, tinta, True, 2)


def versos(d, partes):
    d.line(503, 30, 503, 230, '#C4D9DE', 3)
    for i, (nota, frase) in enumerate(partes):
        y = 60 + i * 71
        d.line(47, y - 21, 47, y + 21, tonos[i], 6)
        d.lines(274, y, frase, 431, 56, 24, tinta, True, 2)
        d.dot(503, y, 7, tonos[i])
        d.lines(600, y, nota, 160, 52, 21, tonos[i], True, 2)


def redacta11(codigo):
    numero = int(codigo)
    titulo, partes, modo = esquemas[numero]
    d = SVG(numero % 5)
    d.box(18, 12, 684, 239, papel, 18)
    dibujar = {'folio': folio, 'pares': contraste, 'fuentes': notas, 'ruta': secuencia, 'voz': voz, 'verso': versos}[modo]
    dibujar(d, partes)
    d.cap(titulo, tinta)
    return d.out()

esquemas = {1: ('La pregunta del lector decide la nota',
     [['Colección textil', '¿Cómo se repite una forma?'],
      ['Archivo fotográfico', '¿Qué cambió en la calle?'],
      ['Encargo', 'Comparar dos opciones en 250 palabras.']],
     'pares'),
 2: ('Guardar y enviar son acciones distintas',
     [['Campo', 'Resumen de 137 palabras'], ['Ajuste', 'Quitar al menos 17 para llegar a 120'], ['Estado', 'Borrador guardado. Envío pendiente.']],
     'voz'),
 3: ('Una apertura y dos caminos posibles',
     [['Apertura', 'Comparar paradas'], ['Si hubo cambio', 'Pedir un episodio'], ['Sin registro', 'Precisar qué falta']],
     'ruta'),
 4: ('Un código orienta, no cuenta personas',
     [['Código 12', 'Aimara'], ['Código 37', 'Quechua'], ['Lectura', 'La leyenda asocia números y lenguas.']],
     'fuentes'),
 5: ('La consulta precede a una decisión libre',
     [['Propósito', 'Presentar una idea escolar'],
      ['Consulta', 'Preguntar por el canal adecuado'],
      ['Límite', 'Sin permiso para registrar o difundir']],
     'voz'),
 6: ('Una candidatura avanza del hecho al aporte',
     [['Motivo', 'Ampliar las voces del diálogo'],
      ['Experiencia', 'Cuatro encuentros y tarjetas anónimas'],
      ['Aporte', 'Registrar las preguntas discutidas']],
     'folio'),
 7: ('Un mismo cierre, dos referencias',
     [['Trimestre previo', '10 452 préstamos'], ['Un año atrás', '13 688 préstamos'], ['Tercer trim. 2026', '11 699 en San Borja']],
     'fuentes'),
 8: ('Menciones y personas responden preguntas distintas',
     [['Base', '1200 informantes'], ['Menciones', '985 de la web y 808 de las redes'], ['Coincidencia', 'Al menos 593 marcaron ambas vías.']],
     'folio'),
 9: ('Dos preguntas de una encuesta cultural',
     [['Asistencia en 2024', '15,7 % de la población estudiada'],
      ['Falta de interés', '52,5 % de inasistentes'],
      ['Precisión', 'Las bases de cálculo son distintas.']],
     'pares'),
 10: ('El rótulo y la cobertura se citan por separado',
      [['Rótulo original', '«Total anual»'], ['Registros', 'Enero a junio de 2026'], ['Acumulado', '416 638,80 kWh en seis meses']],
      'folio'),
 11: ('Una categoría tiene reglas de lectura',
      [['En trámite', '2641 solicitudes'], ['Sin respuesta', '3631 solicitudes'], ['Precisión', 'Una denegación sí comunica una decisión.']],
      'fuentes'),
 12: ('El resumen empieza por lo que se contó',
      [['Servicio', 'Impresión en braille'], ['Total', '114 solicitudes'], ['Grupo principal', '76 académicas']],
      'ruta'),
 13: ('El desacuerdo está en la modalidad',
      [['Comisión', 'Originales en talleres guiados'], ['Club', 'También consulta individual'], ['Pregunta', '¿Cuándo se justifica esa consulta?']],
      'pares'),
 14: ('Dos accesos, dos comprobaciones',
      [['Biblioteca', 'Llegar a los libros'], ['Portal', 'Llegar al catálogo'], ['Prueba digital', '¿El menú responde al teclado?']],
      'fuentes'),
 15: ('La prueba cambia con la palabra',
      [['Reciclable', 'Destino posible'], ['Reciclado', 'Origen del material'], ['Comprobación', 'Revisar cada parte']],
      'ruta'),
 16: ('La finalidad decide qué comparar',
      [['Relatos', '30 entregas de 60, el 50 %'], ['Edición', '27 entregas de 36, el 75 %'], ['Criterio', 'Proporción de inscritos que culminan']],
      'voz'),
 17: ('Se puede combinar sin perder simultaneidad',
      [['Papel', '30 ejemplares individuales'], ['Pantalla', '60 equipos con copias locales'], ['Alcance', '90 lecturas en un mismo turno']],
      'fuentes'),
 18: ('Una comprobación puede repetirse',
      [['Operación', 'Cotejar fichas y portadas'],
       ['Resultado', '18 fechas coinciden y 2 difieren'],
       ['Pendiente', 'Verificar las ediciones de esos dos libros']],
      'folio'),
 19: ('El lugar conserva su preposición',
      [['Pertenencia', 'Los cuadernos de Luz Rey'], ['Lugar', 'En los cuadernos'], ['Unión', 'Luz Rey, en cuyos cuadernos…']],
      'folio'),
 20: ('Cada verbo conserva su relación',
      [['Interesarse', 'Por la propuesta'], ['Insistir', 'En la propuesta'], ['Versión breve', 'Se interesó por la propuesta e insistió en ella.']],
      'pares'),
 21: ('El propósito también tiene un responsable',
      [['Comisión', 'Prepara la lista.'], ['Delegados', 'Comprueban la cantidad de libros.'], ['Finalidad', 'Para que los delegados comprueben…']],
      'voz'),
 22: ('El foco selecciona qué se añade',
      [['Otra lectura', 'Leyó también los poemas.'],
       ['Otro grupo', 'También el jurado los leyó.'],
       ['Otro momento', 'Los leyó también el viernes.']],
      'folio'),
 23: ('Lo pendiente aún tiene plazo',
      [['Al jueves', '7 actas de 10 entregadas'], ['Por entregar', '3 actas todavía pendientes'], ['Cierre', 'El plazo vence el viernes.']],
      'pares'),
 24: ('Proponer, aprobar y ejecutar son actos distintos',
      [['Tutoría', 'Propuso cambiar el reparto.'], ['Consejo', 'Aprobó el cambio ayer.'], ['Brigada', 'Empezará el lunes.']],
      'voz'),
 25: ('Desde el jueves se mira al miércoles',
      [['Martes', 'Se publica el plan.'], ['Miércoles', 'Cierre de textos'], ['Jueves', 'Llegada del camión']],
      'ruta'),
 26: ('El contexto sitúa la revisión',
      [['Duda', 'Tal vez no ocurrió ayer.'],
       ['Requisito', 'Debe terminar antes de publicar.'],
       ['Forma común', 'Que el jurado haya revisado la reseña.']],
      'pares'),
 27: ('Un mismo pedido en dos variantes',
      [['Mensaje', 'Traigan los catálogos el martes.'],
       ['Acta', 'Pidió que los trajeran el martes.'],
       ['Variante', 'Pidió que los trajesen el martes.']],
      'voz'),
 28: ('Dos verbos, dos acontecimientos',
      [['Prever', 'La comisión previó una falta.'],
       ['Proveer', 'Proveyó de copias a tres aulas.'],
       ['Balance', 'Ha provisto o ha proveído de material.']],
      'pares'),
 29: ('El tipo de cantidad orienta la edición',
      [['Grupo', 'La mayoría de los asistentes'],
       ['Dos formas', 'Propuso cambios o propusieron cambios'],
       ['Duración', 'La mayor parte del tiempo']],
      'folio'),
 30: ('El total depende de a quién se distribuye',
      [['Cuatro talleres', 'Una crónica por taller'], ['Dos finalistas', 'Se publicaron las dos.'], ['Acta', 'Sendas crónicas y ambas finalistas']],
      'fuentes'),
 31: ('Una coma permite continuar la serie',
      [['Serie', '¿Qué ves?, ¿qué cambia?'], ['Separación', '¿Qué ves? ¿Qué cambia?'], ['Marco previo', 'Al girarlo, ¿qué cambia?']],
      'voz'),
 32: ('El punto cierra la oración completa',
      [['Base', 'Se dispuso la instalación del reloj.'],
       ['Inciso', '—una obra de casi seis años—'],
       ['Cierre', '… del reloj —una obra de casi seis años—.']],
      'folio'),
 33: ('Preguntar por la meta o recuperar un lugar',
      [['Interrogativo', 'Preguntaron adónde iremos.'], ['Relativo', 'El museo adonde iremos'], ['Ubicación', '¿Dónde está el museo?']],
      'pares'),
 34: ('La base decide si se mantiene la tilde', [['Fácil', 'Fácilmente'], ['Atenta', 'Atentamente'], ['Cortés', 'Cortésmente']], 'ruta'),
 35: ('Una cifra necesita una base y una lectura',
      [['Base', '975 usuarios de publicaciones digitales'],
       ['Valoración', 'El 60,9 % indicó fácil comprensión.'],
       ['Convención', 'Separar la cifra del signo de porcentaje.']],
      'folio'),
 36: ('El anuncio se interpreta desde su origen',
      [['Emisión', 'Ilo, 10 de agosto'], ['Publicación', 'Tacna, 13 de agosto'], ['Fecha prevista', '«Mañana» equivale al 11 de agosto.']],
      'pares'),
 37: ('El ensayo distingue fuente e interpretación',
      [['Guaman Poma', 'La expectativa ante el libro'],
       ['Garcilaso', 'Las pausas para el intérprete'],
       ['Comparación', '¿Qué permite entender un mensaje?']],
      'fuentes'),
 38: ('La emoción se oye en tercera persona',
      [['Percepción', 'Irene vio alejarse el bote.'], ['Valoración', '¡Era el colmo!'], ['Reacción', 'Dobló el pasaje hasta esconder la hora.']],
      'voz'),
 39: ('La apariencia prepara una revisión',
      [['Rasgo exterior', 'Labios apretados y mirada al reloj'],
       ['Conducta', 'Acerca la lámpara a la mesa.'],
       ['Lectura', 'La lectora reconsidera su impresión.']],
      'pares'),
 40: ('El equipaje conduce la mirada',
      [['En la obra', 'Techo del bus'], ['En la ficción', 'Bultos parecidos'], ['Resolución', 'Un borde amarillo']],
      'ruta'),
 41: ('La imagen final permite reconstruir el salto',
      [['Antes', 'Sol azul y papel rasgado'], ['Intervalo', 'Al caer la tarde'], ['Después', 'Sol azul y una franja sobre el desgarro']],
      'folio'),
 42: ('Los números del mapa no son fechas',
      [['Punto 9', 'Teatro Ideal'], ['Punto 10', 'Colegio Nacional San Juan'], ['Ficción', 'Una entrada abre una función escolar.']],
      'fuentes'),
 43: ('El giro cambia lo que ve la voz',
      [['Superficie', 'Guardo una cosecha en la piel.'], ['Movimiento', 'Una mano me gira.'], ['Nueva escena', 'Por mi costado entra la danza.']],
      'verso'),
 44: ('El sonido cambia junto con la acción',
      [['Roce', 'Sobre las losas se desliza la arena.'], ['Suspensión', 'Se suspende.'], ['Golpe', 'La puerta del patio golpea el poste.']],
      'verso'),
 45: ('Un cambio de vocal acerca dos espacios',
      [['Partida', 'La maleta avanza por el puerto.'],
       ['Demora', 'La mano se queda en la puerta.'],
       ['Efecto', 'El sonido se acerca y las acciones se oponen.']],
      'pares'),
 46: ('Tres relaciones con el mismo puente',
      [['Paso', 'Una bicicleta cruza el puente.'], ['Reflejo', 'El río dibuja al revés el puente.'], ['Espera', 'Mi abuela vigila el puente.']],
      'verso'),
 47: ('El sujeto se reserva hasta el último verso',
      [['Objeto', 'El camino'], ['Acción', 'lo cruza al amanecer'], ['Sujeto', 'la sombra del nogal.']],
      'verso'),
 48: ('Las iniciales abren otra lectura',
      [['R', 'Rueda un camino de colores.'], ['E', 'Entre dos cerros se detiene.'], ['D', 'Desde la orilla lo recoge otra mano.']],
      'verso'),
 49: ('El aviso acompaña la primera lectura',
      [['Pantalla', 'Canje explícito antes de «ver más».'],
       ['Audio', 'Canje explícito antes de la opinión.'],
       ['Prueba', 'Una hoja, lápiz y plumón.']],
      'pares'),
 50: ('La condición se queda en el mensaje',
      [['Observación', 'Tres gotas en cada funda cerrada.'], ['Resultado', 'Papel seco en esas dos pruebas.'], ['Límite', 'Inmersión sin probar.']],
      'folio'),
 51: ('Tres datos con alcances distintos',
      [['Marca', 'Identifica el chocolate Nube de Río.'],
       ['Ingrediente', 'Cacao de origen acreditado.'],
       ['Lote', 'Vincula la frase a un registro.']],
      'fuentes'),
 52: ('La base determina el mensaje',
      [['Ingreso', '30 bolsas en setiembre.'], ['Reparación', '18 bolsas reparadas.'], ['Retorno', '15 de las 18 vuelven al préstamo.']],
      'ruta'),
 53: ('Propuesta, imagen y decisión',
      [['Rótulo', 'Propuesta para el punto de lectura.'],
       ['Crédito', 'Ilustración generada de la distribución.'],
       ['Nota', 'Espacio aprobado, mobiliario pendiente.']],
      'voz'),
 54: ('Cada fecha se lee con su acción',
      [['Solicitud', 'Hasta el martes a las 4 p. m.'],
       ['Recojo', 'Confirmados, viernes a las 9 a. m.'],
       ['Devolución', 'El viernes hasta la 1 p. m.']],
      'pares'),
 55: ('Una entrada, dos consultas',
      [['Propósito', 'Mirar el relato desde el final o la voz.'],
       ['Visita', 'Escoger la práctica y conocer su duración.'],
       ['Mediación', 'Reservar la duración más la preparación.']],
      'folio'),
 56: ('La devolución conserva la intención del poema',
      [['Antes', 'El bolsillo permite dos lecturas.'],
       ['Al cierre', 'Añadir un contacto propio de la llave.'],
       ['Comprobación', 'Ubicar cuándo cambia la interpretación.']],
      'pares'),
 57: ('Dos soportes, un itinerario',
      [['Plano', 'Los hitos se consultan en una lista.'],
       ['Audio', 'Los hitos se oyen en orden de llegada.'],
       ['Desvío', 'La señal del patio llega antes de elegir.']],
      'voz'),
 58: ('Dos mediciones conservan su alcance',
      [['Registro', '27 de 36 solicitudes a tiempo.'],
       ['Encuesta', '18 de 20 entienden el horario.'],
       ['Pendiente', 'Motivos de las solicitudes demoradas.']],
      'fuentes'),
 59: ('El error de lectura orienta la edición',
      [['Prueba A', 'Se confunden la entrega y el canje.'],
       ['Prueba B', 'Los pasos se separan, falta la hora.'],
       ['Nueva prueba', 'Llegada después del límite.']],
      'ruta'),
 60: ('Una corrección alcanza todos los soportes',
      [['Respaldo', '32 plazas y 23 confirmaciones.'],
       ['Consecuencia', '9 plazas aún sin confirmar.'],
       ['Concordancia', 'Título, cuerpo, recuadro y resumen.']],
      'folio')}
