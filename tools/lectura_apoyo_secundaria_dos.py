"""Esquemas para interpretar lecturas, cuadros y documentos en castellano."""

from figures import SVG as Lienzo, drawicon as pictograma
from figures import blue as azul, ink as tinta, mint as verde, violet as morado, white as blanco

_tonos = (azul, verde, morado, '#a34a22')
_fondos = ('#e3efff', '#d8f5ed', '#f1e8ff', '#ffe9d2')


def _figura(lienzo, x, y, simbolo, ancho):
    if not pictograma(lienzo, x, y, simbolo, ancho):
        raise ValueError('No hay pictograma para ' + simbolo)


def _marco(lienzo, titulo, cierre):
    lienzo.box(17, 12, 686, 235, blanco, 20)
    lienzo.text(360, 48, titulo, 27, tinta, w=635)
    lienzo.cap(cierre)


def _doble(lienzo, titulo, cierre, izquierda, derecha):
    _marco(lienzo, titulo, cierre)
    for indice, (icono, nombre, descripcion) in enumerate((izquierda, derecha)):
        centro = 198 + indice * 324
        lienzo.box(centro-157, 65, 314, 166, _fondos[indice], 17)
        _figura(lienzo, centro, 100, icono, 52)
        lienzo.text(centro, 155, nombre, 25, _tonos[indice], w=285)
        lienzo.lines(centro, 191, descripcion, 286, 61, 23, tinta, n=2)


def _secuencia(lienzo, titulo, cierre, *hitos):
    _marco(lienzo, titulo, cierre)
    lienzo.line(145, 125, 575, 125, '#a9bfd3', 7)
    for i, (fecha, accion) in enumerate(hitos):
        centro = 145 + 215*i
        lienzo.text(centro, 92, fecha, 25, _tonos[i], w=196)
        lienzo.dot(centro, 125, 13, _tonos[i])
        lienzo.dot(centro, 125, 5, blanco)
        lienzo.box(centro-103, 150, 206, 80, _fondos[i], 12)
        lienzo.lines(centro, 190, accion, 188, 72, 22, tinta, n=3)


def _preguntas(lienzo, titulo, cierre, *filas):
    _marco(lienzo, titulo, cierre)
    for indice, (etiqueta, contenido) in enumerate(filas):
        y = 63 + 58 * indice
        lienzo.box(44, y, 190, 52, _fondos[indice], 11)
        lienzo.text(139, y+34, etiqueta, 22, _tonos[indice], w=176)
        lienzo.arrow(247, y+26, 282, y+26, _tonos[indice], 4)
        lienzo.lines(484, y+26, contenido, 391, 50, 22, tinta, n=2)


def _gradas(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for indice, (lugar, detalle) in enumerate((('Puerta', 'Punto más alto'),
                                               ('Gradas', 'Etapas de la bajada'),
                                               ('Calle', 'Encuentro de voces'))):
        x = 41 + 215 * indice
        y = 63 + 43 * indice
        lienzo.box(x, y, 208, 80, _fondos[indice], 12)
        lienzo.text(x+104, y+31, lugar, 24, _tonos[indice], w=180)
        lienzo.text(x+104, y+60, detalle, 21, tinta, w=194)
    lienzo.path('M 66 149 H 250 V 191 H 460 V 234 H 655', 'none', '#b95a24', 4)


def _cuadricula(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    casillas = ((3, 0, 1, 3), (0, 1, 0, 1), (0, 3, 3, 0), (3, 1, 3, 0))
    for fila, tarjetas in enumerate(casillas):
        for columna, color in enumerate(tarjetas):
            x, y = 98 + 53*columna, 64 + 43*fila
            lienzo.box(x, y, 46, 36, _fondos[color], 6, _tonos[color], 2)
            lienzo.text(x+23, y+26, ('A', 'V', '', 'N')[color], 22, _tonos[color])
    lienzo.line(345, 66, 345, 230, '#c2d1de', 2)
    for i, (etiqueta, color) in enumerate((('A • Azules', 0), ('N • Anaranjadas', 3), ('V • Verdes', 1))):
        y = 72 + 55*i
        lienzo.box(379, y, 194, 40, _fondos[color], 9)
        lienzo.text(476, y+27, etiqueta, 22, _tonos[color], w=179)
        lienzo.text(595, y+27, '=', 26, tinta)
        lienzo.line(615, y+31, 652, y+31, tinta, 3)


def _intervalo(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    lienzo.line(100, 151, 620, 151, '#8badca', 5)
    for i in range(26):
        x = 100 + i * 20.8
        if i in (0, 25):
            lienzo.dot(x, 151, 11, azul)
            lienzo.text(x, 110, 1999+i, 29, azul)
            lienzo.text(x, 202, 'Setiembre', 21, tinta, w=130)
        else:
            lienzo.line(x, 144, x, 158, '#8badca', 2)
    lienzo.text(360, 107, '25 años', 28, verde)
    lienzo.text(360, 203, 'Sin imágenes intermedias', 21, morado, w=345)


def _barras(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, (lugar, porcentaje) in enumerate((('Piura', 17.5), ('Loreto', 17.5), ('Tacna', 15.4))):
        y = 93 + i*55
        lienzo.text(135, y+8, lugar, 24, tinta, align='end', w=96)
        lienzo.box(158, y-16, porcentaje*22, 32, _tonos[i], 4)
        lienzo.text(609, y+7, str(porcentaje).replace('.', ',')+' %', 23, _tonos[i])
    lienzo.line(156, 67, 156, 229, tinta, 3)


def _avance(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    lienzo.text(360, 92, 'Presupuesto asignado • S/ 291 135 millones', 23, tinta)
    lienzo.box(67, 114, 586, 51, '#e5eaf2', 6)
    lienzo.box(67, 114, 586 * 0.743, 51, verde, 6)
    lienzo.text(286, 149, '74,3 % de avance', 26, blanco, w=408)
    lienzo.text(360, 211, 'Ejecución total • S/ 216 371 millones', 24, verde)


def _consulta(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, (nombre, cantidad, simbolo) in enumerate((('Horario 1', 12, '1'),
                                                      ('Horario 2', 6, '2'),
                                                      ('Sin respuesta', 6, '–'))):
        y = 68 + 56*i
        lienzo.text(172, y+32, nombre, 22, tinta, align='end', w=139)
        for lugar in range(cantidad):
            x = 205 + lugar*36
            lienzo.dot(x, y+24, 16, _tonos[i])
            lienzo.text(x, y+31, simbolo, 20, blanco)
        lienzo.text(656, y+32, cantidad, 23, _tonos[i])


def _formatos(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for indice, (rotulo, tamano) in enumerate((('Letra regular', 20), ('Letra grande', 32))):
        x = 198 + 324*indice
        lienzo.box(x-157, 64, 314, 168, _fondos[indice], 16)
        lienzo.text(x, 100, rotulo, 22, _tonos[indice])
        lienzo.box(x-142, 112, 284, 103, blanco, 12)
        lienzo.text(x, 155, 'Feria de relatos', tamano, tinta, w=272)
        lienzo.text(x, 190, '4 de la tarde', tamano-2, tinta, w=269)


def lectura_apoyo_dos(codigo):
    numero = int(codigo)
    lienzo = Lienzo(numero % 5)
    if numero == 1:
        _secuencia(lienzo, 'Una acción que el cuento deja fuera',
            'La pista del hilo permite proponer quién ayudó.',
            ('Antes', 'El bolsillo está descosido.'),
            ('Indicio', 'La hebra coincide con las puntadas.'),
            ('Después', 'La llave vuelve al bolsillo.'))
    elif numero == 2:
        _secuencia(lienzo, 'Tres fechas, dos puntos de vista',
            'La lluvia del miércoles 10 se deduce desde el viernes.',
            ('Escritura', 'Lunes 8 de abril.'),
            ('Matasellos', 'Martes 9 de abril.'),
            ('Recepción', 'Viernes 12 de abril.'))
    elif numero == 3:
        _preguntas(lienzo, 'Un yo que se reconoce por sus huellas',
            '¿Qué objeto queda en el puesto después de la venta?',
            ('Sonido', 'Las monedas sobre la madera.'),
            ('Huella', 'Las marcas de las cajas.'),
            ('Voz', 'Una superficie que sostiene el puesto.'))
    elif numero == 4:
        _preguntas(lienzo, 'El sentido de las indicaciones escénicas',
            '¿Qué cambia con la nueva ubicación del público?',
            ('Silla', 'Sale de la fila del fondo.'),
            ('Ensayo', 'Se escucha al personaje desde el patio.'),
            ('Posición', 'El público mira en otra dirección.'))
    elif numero == 5:
        _gradas(lienzo, 'La forma escrita modifica el ritmo',
            'Cada línea hace más visible el descenso.')
    elif numero == 6:
        _preguntas(lienzo, 'Interpretar una excusa con indicios',
            'Volver con pan y traer una solución son compatibles.',
            ('Recorrido', 'Marina vuelve por otra calle.'),
            ('Objeto', 'Aparece la caja de herramientas.'),
            ('Consecuencia', 'El equipo puede continuar.'))
    elif numero == 7:
        _doble(lienzo, 'Cruce entre un boletín y una reseña',
            'Distingue una característica del libro de una opinión.',
            ('📖', 'Boletín', 'Describe el formato acordeón.'),
            ('📏', 'Reseña', 'Comenta la experiencia de desplegar.'))
    elif numero == 8:
        _preguntas(lienzo, 'Una sala y dos servicios',
            'El símbolo indica dónde consultar por el bolso.',
            ('Custodia', 'Un símbolo indica dónde dejar objetos.'),
            ('Tejidos', 'El rótulo indica el tema de una sala.'),
            ('Rampa', 'El rayado identifica un tipo de acceso.'))
    elif numero == 9:
        _preguntas(lienzo, '¿Qué acredita cada documento?',
            'Un mismo monto puede aparecer en papeles distintos.',
            ('Proforma', 'Anticipa un costo posible.'),
            ('Boleta de venta', 'Registra la compra de los ejemplares.'),
            ('Honorarios', 'Corresponden al trabajo independiente.'))
    elif numero == 10:
        _secuencia(lienzo, 'Tres horas, dos registros de lluvia',
            'Cero y falta de dato comunican cosas distintas.',
            ('07 h', 'Hay un dato de cero milímetros.'),
            ('13 h', 'Falta la lectura de precipitación.'),
            ('19 h', 'Hay una lectura de dos milímetros.'))
    elif numero == 11:
        _preguntas(lienzo, 'Dos semanas de una ficha de cacao',
            'El comentario sobre el cielo no confirma un daño.',
            ('Semana 1', 'La fase anotada es botón floral.'),
            ('Semana 2', 'El registro señala floración.'),
            ('Observación', 'El comentario no atribuye un daño.'))
    elif numero == 12:
        _preguntas(lienzo, 'De la ubicación al detalle',
            'La medida en pantalla depende del tamaño del mapa.',
            ('Perú', 'El recuadro sitúa el área en el país.'),
            ('Mejía', 'El dibujo principal muestra la costa.'),
            ('Escala', 'Cada mapa tiene su propia barra.'))
    elif numero == 13:
        _preguntas(lienzo, 'Una elección con condiciones simultáneas',
            'Una preferencia y una decisión de apertura son distintas.',
            ('Demanda', 'Hay interés por los dos talleres.'),
            ('Espacio', 'La sala permite el taller de ajedrez.'),
            ('Perfil', 'La especialidad debe coincidir.'))
    elif numero == 14:
        _secuencia(lienzo, 'Cómo ubicar el comentario correcto',
            'Dos proyectos comparten el nombre «Patio para todos».',
            ('Filtrar', 'Región y asunto acotan la búsqueda.'),
            ('Identificar', 'La propuesta confirma el proyecto.'),
            ('Comentar', 'La sección precisa a qué se responde.'))
    elif numero == 15:
        _preguntas(lienzo, 'Una escena en tres registros',
            'La emoción nace en el relato imaginado por la clase.',
            ('Escena', 'La taricaya descansa en un tronco.'),
            ('Pie de foto', 'Las mariposas aprovechan sus lágrimas.'),
            ('Relato', 'La tristeza es una interpretación.'))
    elif numero == 16:
        _preguntas(lienzo, 'Cómo leer dos nombres propios',
            '¿Dónde dice la fuente que se registró la escena?',
            ('Animal', 'Zorro de Sechura es su nombre común.'),
            ('Escena', 'La ficha la sitúa en Lachay.'),
            ('Ambiente', 'La nota menciona ecosistemas áridos.'))
    elif numero == 17:
        _doble(lienzo, 'Dos productos y dos énfasis',
            'Café y cacao vinculan productos y territorios distintos.',
            ('☕', 'Alto Mayo', 'Café y técnicas agroforestales.'),
            ('🌱', 'Yanesha', 'Cacao nativo y saber local.'))
    elif numero == 18:
        _doble(lienzo, 'De la expresión al paisaje',
            'Un dato de altitud convive con una metáfora.',
            ('🏔️', 'Llaca', 'La laguna como espejo turquesa.'),
            ('🌊', 'Paracas', 'El encuentro del desierto y el mar.'))
    elif numero == 19:
        _preguntas(lienzo, 'Crédito, ubicación y voz del aula',
            'Diferencia la voz de la clase del crédito fotográfico.',
            ('Crédito', 'Daniel Ampuero figura con el SERNANP.'),
            ('Referencia', 'La página identifica un área protegida.'),
            ('Comentario', 'La clase agrega su propia comparación.'))
    elif numero == 20:
        _preguntas(lienzo, 'Quién habla y a quién incluye',
            '«Además» incorpora a otros polinizadores.',
            ('Narradora', 'Una abeja cuenta su visita.'),
            ('Divulgación', 'Se explica el transporte de polen.'),
            ('Ampliación', 'Hay otros insectos polinizadores.'))
    elif numero == 21:
        _secuencia(lienzo, 'Tres pistas para leer una definición',
            '«Puede» conserva el alcance de la explicación.',
            ('Ambiente', 'Hay un fondo arenoso.'),
            ('Acción', 'Algunas especies remueven la arena.'),
            ('Efecto', 'Otros organismos aprovechan nutrientes.'))
    elif numero == 22:
        _cuadricula(lienzo, 'Dos funciones del mismo dibujo',
            'Los tres modelos están fuera de las dieciséis tarjetas.')
    elif numero == 23:
        _preguntas(lienzo, 'La pieza, el dibujo y la edición',
            'La edición virtual del cuaderno es de mayo de 2020.',
            ('Objeto', 'Fragmento de botella de estilo Chimú.'),
            ('Motivo', 'Perro peruano sin pelo.'),
            ('Cuaderno', 'Diana Morillo firma la ilustración.'))
    elif numero == 24:
        _preguntas(lienzo, 'Objeto y material en cada rótulo',
            'Cada rótulo introduce otro objeto de la colección.',
            ('Canasto', 'Tamshi y carahuasca.'),
            ('Rondador', 'Caña y plumas decorativas.'),
            ('Traje yagua', 'Fibra vegetal de aguaje.'))
    elif numero == 25:
        _doble(lienzo, 'Dos vistas y una explicación histórica',
            'Las fotos muestran las puertas de dos retablos.',
            ('🏠', 'Techado de casa', 'Florentino Jiménez Toma'),
            ('🚪', 'Nacimiento', 'Claudio Jiménez'))
    elif numero == 26:
        _doble(lienzo, 'Tres señales de una sección de museo',
            'La página siguiente reúne piezas de cerámica.',
            ('☕', 'Uso cotidiano', 'Tomar un mate de hierbas.'),
            ('🏺', 'Uso en el catálogo', 'Piezas con escenas grabadas.'))
    elif numero == 27:
        _preguntas(lienzo, 'Quién aporta cada idea',
            'Distingue la observación de la invención literaria.',
            ('Pieza', 'Tiene rasgos y adornos visibles.'),
            ('Globo', 'Invita a imaginar una presentación.'),
            ('Nota', 'Ofrece pistas de interpretación.'))
    elif numero == 28:
        _doble(lienzo, 'Tiempos de una página de Pachacámac',
            'La rueda pertenece al diseño del cuaderno.',
            ('📜', 'Texto antiguo', 'Evoca un santuario y sus visitantes.'),
            ('🔄', 'Composición', 'Las formas metálicas se reorganizan.'))
    elif numero == 29:
        _intervalo(lienzo, 'Dos registros de San José de Sisa',
            'Dos registros dejan abierto lo que pasó entre ambos.')
    elif numero == 30:
        _preguntas(lienzo, 'Cada afirmación tiene un plazo',
            'Elige un plazo que coincida con la consulta.',
            ('Próximos días', 'Pronóstico del tiempo.'),
            ('Mes o trimestre', 'Condiciones climáticas promedio.'),
            ('Hacia 2050', 'Escenario de cambio anual.'))
    elif numero == 31:
        _barras(lienzo, 'Asistencia al teatro en 2024',
            'Personas de 14 años o más • últimos doce meses')
    elif numero == 32:
        _secuencia(lienzo, 'Cómo fechar la comparación',
            'La fecha de impresión corresponde al documento.',
            ('Mayo de 2024', 'Importe de S/ 427,57.'),
            ('Junio de 2024', 'Importe de S/ 421,07.'),
            ('Agosto de 2024', 'Se imprimió el documento.'))
    elif numero == 33:
        _doble(lienzo, 'Dos indicadores de secundaria en 2025',
            'Las tasas se separan por 0,4 puntos porcentuales.',
            ('📝', 'Matrícula', 'La tasa nacional fue 88,1 %.'),
            ('🏫', 'Asistencia', 'La tasa nacional fue 87,7 %.'))
    elif numero == 34:
        _avance(lienzo, 'Presupuesto público a octubre de 2026',
            'Corte de octubre de 2026 • porcentaje acumulado')
    elif numero == 35:
        _preguntas(lienzo, 'El año y la etapa del documento',
            'La elaboración de un proyecto precede a su ejecución.',
            ('Enero de 2026', 'Comienza la preparación indicada.'),
            ('Octubre de 2026', 'Hay un corte de ejecución de 2026.'),
            ('Presupuesto 2027', 'La guía explica un proyecto para ese año.'))
    elif numero == 36:
        _preguntas(lienzo, 'Qué propone la orientación cultural',
            '«Entre otras» deja lugar a más propuestas.',
            ('Ejemplo', 'Una proyección es una posibilidad.'),
            ('Alternativa', 'También cabe una presentación teatral.'),
            ('Continuidad', 'Se puede prolongar una experiencia.'))
    elif numero == 37:
        _consulta(lienzo, 'Qué revela una consulta de aula',
            'Se consultó por la hora, no por actuar en escena.')
    elif numero == 38:
        _preguntas(lienzo, 'Tres decisiones de un equipo ficticio',
            'Revisar puede llevar a conservar la versión previa.',
            ('Objetivo', 'Se conserva la meta.'),
            ('Recursos', 'Se reemplaza el material disponible.'),
            ('Cronograma', 'Se mantiene la fecha prevista.'))
    elif numero == 39:
        _preguntas(lienzo, 'Una muestra de medios bajo la lupa',
            'La conclusión describe esta selección de tres textos.',
            ('Vecinas', 'Nombra a quienes renuevan el mercado.'),
            ('Técnicos', 'Nombra a quienes revisan el techo.'),
            ('Mercado', 'Identifica un lugar que reabre.'))
    elif numero == 40:
        _formatos(lienzo, 'Acceso a una invitación cultural',
            'Ejemplo de aula • mismo aviso en dos tamaños.')
    elif numero == 41:
        _doble(lienzo, 'Voces en un documental imaginario',
            'Participar en las decisiones influye en el relato.',
            ('🎥', 'Primera versión', 'Un visitante elige todas las escenas.'),
            ('👥', 'Segunda versión', 'Vecinos proponen, eligen y revisan.'))
    elif numero == 42:
        _secuencia(lienzo, 'Cómo proteger el propósito de un foro',
            'Retoma el propósito de la invitación al evaluar el plan.',
            ('Mirar', 'Reconocer una escena significativa.'),
            ('Dialogar', 'Comparar dos interpretaciones.'),
            ('Cerrar', 'Justificar la lectura con un indicio.'))
    else:
        raise ValueError("Lectura de apoyo desconocida")
    return lienzo.out()
