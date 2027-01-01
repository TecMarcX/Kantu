"""Esquemas de fuentes, registros y colaboración digital para primero de secundaria."""
from figures import SVG as Lienzo, mint as verde, blue as azul, violet as morado
from figures import white as blanco, gray as gris, ink as tinta
from figures import drawicon as ilustrar

_colores = (azul, verde, morado)
_pasteles = ('#d5e7fe', '#d2f3e8', '#f1e7ff')
_palido = "#fff1d5"


def _icono(dibujo, x, y, simbolo, medida):
    if not ilustrar(dibujo, x, y, simbolo, medida):
        raise ValueError('Falta un pictograma para la ficha ' + simbolo)


def _banda(dibujo, titulo, cierre):
    dibujo.text(360, 44, titulo, 29)
    dibujo.box(25, 63, 670, 183, blanco, 17)
    dibujo.cap(cierre)


def _contraste(dibujo, titulo, cierre, *carteles):
    dibujo.text(360, 46, titulo, 28)
    ancho = 670 / len(carteles)
    for i, (simbolo, texto, detalle) in enumerate(carteles):
        centro = 25 + ancho * (i + .5)
        dibujo.box(centro - ancho / 2 + 4, 62, ancho - 8, 184, blanco, 15)
        _icono(dibujo, centro, 106, simbolo, 68)
        dibujo.text(centro, 173, texto, 26, _colores[i], w=ancho-25)
        dibujo.lines(centro, 210, detalle, w=ancho-27, h=55, sz=23, n=2)
    dibujo.cap(cierre)


def _tabla(dibujo, titulo, cierre, *filas):
    dibujo.text(360, 44, titulo, 29)
    ancho = 660 / len(filas[0])
    alto = 190 / len(filas)
    for f, fila in enumerate(filas):
        for c, valor in enumerate(fila):
            x, y = 30 + ancho * c, 61 + alto * f
            fondo = blanco if f else _colores[c % 3]
            color = tinta if f else blanco
            dibujo.box(x + 2, y, ancho - 4, alto - 4, fondo, 8)
            dibujo.text(x + ancho / 2, y + alto / 2 + 6, valor, 24, color, w=ancho-20)
    dibujo.cap(cierre)


def _mensajes(dibujo, titulo, cierre, *frases):
    dibujo.text(360, 44, titulo, 29)
    for i, (fuente, texto) in enumerate(frases):
        x, y = 25 + 44*(i % 2), 60 + 65*i
        dibujo.box(x, y, 626, 56, blanco, 14)
        dibujo.box(x+5, y+5, 148, 46, _pasteles[i], 11)
        dibujo.text(x+79, y+36, fuente, 22, _colores[i], w=133)
        dibujo.text(x+389, y+36, texto, 24, tinta, w=446)
    dibujo.cap(cierre)


def _paginas(dibujo):
    _banda(dibujo, '¿En qué página aparece Pancho Fierro?',
           'Indica la entrada y ambos números al citar el libro.')
    dibujo.box(48, 76, 208, 154, _pasteles[0], 12)
    dibujo.text(152, 113, 'Visor digital', 26, azul)
    dibujo.text(152, 183, '17', 59, azul)
    dibujo.arrow(274, 155, 318, 155, verde)
    for i, rotulo in enumerate(('Pancho Fierro', 'Vida en Lima')):
        x = 337 + 174*i
        dibujo.box(x, 76, 168, 154, _palido, 10, '#c48224', 2)
        dibujo.text(x+84, 112, rotulo, 23, tinta, w=155)
        for fila in range(3):
            dibujo.line(x+20, 134+14*fila, x+144-23*(fila==2), 134+14*fila, gris, 5)
        dibujo.text(x+84, 211, 26+i, 29, tinta)


def _conjuntos(dibujo):
    _banda(dibujo, '¿Qué registros selecciona el filtro?',
           'Café y revisada → A. Café o revisada → A, B y C.')
    dibujo.oval(256, 156, 154, 75, _pasteles[0])
    dibujo.oval(450, 156, 154, 75, _pasteles[1])
    dibujo.elem('ellipse', cx=256, cy=156, rx=154, ry=75, fill='none', stroke=azul, stroke_width=4)
    dibujo.elem('ellipse', cx=450, cy=156, rx=154, ry=75, fill='none', stroke=verde, stroke_width=4)
    dibujo.text(215, 132, 'Café', 25, azul)
    dibujo.text(495, 132, 'Revisada', 25, verde)
    for x, y, rotulo in ((213, 192, 'B'), (353, 172, 'A'), (494, 192, 'C'), (648, 171, 'D')):
        dibujo.text(x, y, rotulo, 38, tinta)


def _ensayo(dibujo):
    _banda(dibujo, 'Hojas nuevas y lectura de los cinco avisos',
           'Se ahorraron ocho hojas y quedó un aviso por ajustar.')
    dibujo.text(291, 101, 'Hojas usadas', 23, azul)
    dibujo.text(563, 101, 'Avisos legibles', 23, verde)
    for i, (etapa, cantidad) in enumerate((('Inicio', 20), ('Prueba', 12))):
        y = 119 + 56*i
        dibujo.text(98, y+30, etapa, 24)
        dibujo.box(159, y, cantidad*12, 40, azul, 9)
        dibujo.text(159+cantidad*6, y+29, cantidad, 25, blanco)
        for j in range(5):
            x = 468+47*j
            color = verde if j < 5-i else '#91420a'
            dibujo.box(x-19, y, 38, 40, color, 8)
            dibujo.text(x, y+27, 'Sí' if j < 5-i else 'No', 22, blanco)


def _turnos(dibujo):
    _banda(dibujo, 'Una ronda de preguntas para el museo virtual',
           'Tres equipos reciben un turno antes de repetir.')
    for fila, (nombre, orden) in enumerate((('Consultas', 'AAABCC'), ('Turnos', 'ABC?'))):
        y = 113 + fila*85
        dibujo.text(126, y+9, nombre, 27)
        for i, letra in enumerate(orden):
            x = 257 + 75*i
            indice = 'ABC'.find(letra)
            dibujo.dot(x, y, 31, _pasteles[indice] if indice >= 0 else _palido)
            dibujo.text(x, y+10, letra, 29, _colores[indice] if indice >= 0 else tinta)
    dibujo.text(591, 206, '2 pendientes', 23, tinta, w=161)


def _video(dibujo):
    _banda(dibujo, 'Una escena en dos versiones de un video',
           'Se omitieron los primeros 40 s. La escena se adelanta.')
    for i, nombre in enumerate(('Completa', 'Recorte')):
        y = 115 + 88*i
        inicio = 192 + 120*i
        dibujo.text(107, y+7, nombre, 24)
        dibujo.box(inicio, y-16, 660-inicio, 32, _pasteles[i], 9)
        dibujo.line(inicio, y-18, inicio, y+18, _colores[i], 4)
        dibujo.text(inicio, y-24, '00:00', 21, _colores[i])
        dibujo.dot(582, y, 12, morado)
        dibujo.text(582, y-24, ('02:10', '01:30')[i], 22, morado)
    dibujo.line(582, 132, 582, 152, morado, 4)
    dibujo.text(247, 211, '−40 s', 24, tinta)


def _votos(dibujo):
    _banda(dibujo, 'Seis mensajes y cuatro equipos de aula',
           'Tres votos confirmados. El equipo C debe aclarar su voto.')
    for i, (equipo, eleccion, resultado) in enumerate((
        ('A', 'Arte + arte', 'Arte'), ('B', 'Agua', 'Agua'),
        ('C', 'Arte + agua', 'Pendiente'), ('D', 'Agua', 'Agua')
    )):
        x = 111+166*i
        dibujo.text(x, 99, 'Equipo '+equipo, 23)
        dibujo.text(x, 135, eleccion, 24, tinta, w=150)
        dibujo.arrow(x, 144, x, 172, gris, 4)
        j = ('Agua', 'Arte', 'Pendiente').index(resultado)
        dibujo.box(x-73, 182, 146, 47, _pasteles[j], 9)
        dibujo.text(x, 214, resultado, 24, _colores[j], w=136)


_especiales = {7: _paginas, 15: _conjuntos, 24: _ensayo,
               27: _turnos, 29: _video, 34: _votos}

_carteles = {
    1: ('Dos recursos de la Biblioteca Escolar Digital',
        'La noticia respalda la cifra inicial. La obra permite leer.',
        ('📣', '23 de julio de 2026', '426 materiales al inicio'),
        ('📚', 'Catálogo del Minedu', 'Antología literaria 1')),
    3: ('Explorar el territorio y orientarse en el museo',
        'Elige la escala y luego revisa la leyenda.',
        ('🗺️', 'Mapa del Perú', 'Ubicación de museos'),
        ('🏛️', 'Museo Larco', 'Plano de salas'),
        ('🔍', 'Leyenda', 'Símbolo de rampa')),
    4: ('Refugios de vida · Dos páginas cercanas',
        'Cada página permite comprobar una pareja distinta.',
        ('🐻', 'Oso de anteojos', 'Machupicchu · Pág. digital 7'),
        ('🦊', 'Zorro de Sechura', 'Lachay · Pág. digital 8')),
    8: ('Una crónica y una novela gráfica',
        'Agosto de 2021 corresponde a la edición digital.',
        ('📜', 'Obra de origen', 'Joan de Santacruz Pachacuti'),
        ('✏️', 'Versión gráfica', 'Gonzalo Macalopú Chiu')),
    9: ('La bibliografía del libro Hijos e hijas del Perú',
        'Anota por separado la consulta y las pistas por revisar.',
        ('📗', 'Texto leído', 'Entrada de Pancho Fierro'),
        ('🔖', 'Pista bibliográfica', 'Burke y Majluf, 2008')),
    11: ('La foto de un oso y la procedencia de la imagen',
         'Una consulta al atlas no demuestra una visita de campo.',
         ('🐻', 'Autor', 'Wilfredo Rodríguez'),
         ('🔓', 'Instrumento', 'CC0'),
         ('📚', 'Referencia', 'Origen de la foto')),
    12: ('Tres voces en un solo informe sobre las lomas',
         'La propuesta del aula merece su propia identificación.',
         ('📘', 'Minedu', 'Guía de proyectos'),
         ('🏫', 'Minam', 'Visita de escolares de Ancón'),
         ('💬', 'Equipo', 'Foro propuesto')),
    17: ('Cuaderno simulado · Precipitación diaria',
         'Hay dos mediciones disponibles y solo un cero registrado.',
         ('🌂', 'Lunes', '0 milímetros'),
         ('📭', 'Martes', 'Falta el reporte'),
         ('🌧️', 'Miércoles', '6 milímetros')),
    20: ('¿Qué puede aportar cada fuente al foro?',
         'Cuatro y ocho son visitas en una simulación.',
         ('📷', 'Fotografía', 'Un abejorro en una flor'),
         ('📖', 'Historieta', 'Un regreso en el relato'),
         ('📋', 'Tabla', '4 y 8 visitas')),
    26: ('Dos escenas urbanas de Lima',
         'Cada encuadre representa una parte de la ciudad.',
         ('🏛️', 'La Plaza Mayor', 'Edificios y espacio público'),
         ('🌊', 'El río Rímac', 'Agua y entorno urbano')),
    28: ('Apoyos anunciados en una cartelera ficticia',
         'Comprueba los servicios disponibles en cada función.',
         ('🎧', 'Viernes · Audiodescripción', 'Gestos descritos con palabras'),
         ('📝', 'Sábado · Sobretitulación', 'Diálogos por escrito')),
    31: ('¿Quién puede relacionar la respuesta y el nombre?',
         'El acceso limitado permite reserva, pero hay identificación.',
         ('🔐', 'Coordinación', 'Nombre vinculado a la respuesta'),
         ('📊', 'Resto del aula', 'Solo el recuento de preferencias')),
    33: ('Feria virtual · Información según el público',
         'La coordinación adulta se encarga del traslado.',
         ('📣', 'Aviso abierto', 'Tema y hora de la exposición'),
         ('🔒', 'Coordinación interna', 'Traslado de menores')),
}

_tablas = {
    2: ('El patio de todos · Registro ficticio de búsqueda',
        'El título puede omitir un término presente en la materia.',
        ('Campo', 'Contenido del registro'), ('Título', 'El patio de todos'),
        ('Materia', 'Inclusión escolar'), ('Nivel', 'Primaria')),
    5: ('San José de Sisa en el atlas de Copal Sacha',
        'Las dos imágenes se tomaron con 25 años de diferencia.',
        ('Página digital', 'Tiempo', 'Contenido'), ('4', 'Setiembre de 1999', 'Imagen satelital'),
        ('16', 'Setiembre de 2024', 'Imagen satelital'), ('24', 'Hacia 2050', 'Lluvia proyectada')),
    10: ('Zorro de Sechura · Dos créditos para dos fotos',
         'El permiso corresponde a la fotografía elegida.',
         ('Recurso', 'Crédito'), ('Refugios de vida, pág. digital 8', 'Christian Quispe, Sernanp'),
         ('Fotografía del atlas', 'Renzo Tirado, CC BY-SA 4.0')),
    13: ('Códigos del archivo fotográfico de práctica',
         'Los códigos de este inventario usan tres caracteres.',
         ('Recibido', 'Original', 'Ceros perdidos'), ('7', '007', '2'),
         ('17', '017', '1'), ('107', '107', '0')),
    14: ('Secuencia de junio ordenada por día y hora',
         'Cada hora se mantiene junto a su código y su fecha.',
         ('Código', 'Día', 'Hora'), ('A', '4', '13:00'),
         ('B', '4', '19:00'), ('C', '5', '07:00')),
    16: ('Encuentro de clubes · Día 3',
         'Cuatro reportes, tres participaciones y dos clubes.',
         ('Club', 'Turno', 'Reportes recibidos'), ('Río', 'Mañana', '1 y 2'),
         ('Río', 'Tarde', '3'), ('Sol', 'Mañana', '4')),
    18: ('Horas permitidas en la hoja de práctica · 7, 13 y 19',
         'La lista acepta 13, pero en B la fuente dice 7.',
         ('Original → copia', '¿Admitida?', '¿Coincide?'), ('A · 19 → 17', 'No', 'No'),
         ('B · 7 → 13', 'Sí', 'No'), ('C · 19 → 19', 'Sí', 'Sí')),
    21: ('Priorizar alternativas para los avisos semanales',
         'La tarjeta se puede probar con los recursos disponibles.',
         ('Opción', 'Condición', 'Decisión'), ('Tarjeta', 'Papel disponible', 'Probar'),
         ('Pantalla', 'Falta equipo', 'Ver recursos'), ('Charla', 'Otro problema', 'Replantear')),
    30: ('Una muestra sobre Victoria y Nicomedes Santa Cruz',
         'La bitácora aclara cómo se repartieron las tareas.',
         ('Equipo', 'Tarea registrada'), ('Sur', 'Ubicar las biografías'),
         ('Centro', 'Comparar los temas'), ('Norte', 'Revisar y publicar')),
    32: ('Orden de los préstamos inventados · Mayo',
         'Comprueba que las tres filas aparezcan en la respuesta.',
         ('Orden por fecha', 'Día', 'Material'), ('1.º', '3', 'Atlas'),
         ('2.º', '5', 'Cuaderno'), ('3.º', '8', 'Cuento')),
    36: ('Informe de cuatro propuestas de la feria',
         'Aprobar una propuesta y realizarla son pasos distintos.',
         ('Estado', 'Cantidad', 'Paso siguiente'), ('Aprobadas', '2', 'Preparar'),
         ('Pendiente', '1', 'Revisar horario'), ('No viable ahora', '1', 'Revisar recursos')),
}

_dialogos = {
    6: ('Una búsqueda repetible en PerúEduca',
        'Conserva el título aunque cambie la posición del resultado.',
        ('Inicio', 'Agua en primero de secundaria'), ('Cambio', 'Aceptar textos además de videos'),
        ('Elección', 'Un texto con un esquema del valle')),
    19: ('Dos mensajes sobre los patios del colegio',
         'La comparación necesita el mismo objeto y momento.',
         ('Norte', '9 envolturas al acabar el recreo'), ('Sur', '11 residuos en toda la mañana'),
         ('Consulta', '¿Cuántas envolturas al cierre?')),
    22: ('Revisar un anuncio sobre residuos electrónicos',
         'El día de atención sigue pendiente de comprobación.',
         ('Borrador', 'La campaña atenderá este viernes.'), ('Revisión', 'La guía no indica el día local.'),
         ('Mejora', 'Consultar el aviso con el docente.')),
    23: ('Foro escolar sobre el parque Cordillera Azul',
         'Asistir a una reunión no implica aprobar los carteles.',
         ('Sernanp', 'Participaron actores de cuatro regiones.'), ('Aula', 'Proponemos carteles informativos.'),
         ('Pendiente', '¿Qué temas consideran prioritarios?')),
    25: ('Abrir el diálogo sobre una presentación cultural',
         'Un ejemplo concreto permite conversar sobre variantes.',
         ('Observación', 'Una escena de marinera norteña.'), ('Interés', 'Nos llama la atención un gesto.'),
         ('Invitación', '¿Cómo lo interpretan ustedes?')),
    35: ('Restituir un turno en el foro escolar',
         'La participación se recupera con apoyo y sin presiones.',
         ('Cuidado', 'Evitar que se repita la burla.'), ('Apoyo', 'Pedir ayuda al docente en privado.'),
         ('Alternativa', 'Ofrecer la opción de escribir después.')),
}


def ciudadania_digital_uno(clave):
    """Devuelve un esquema de ciudadanía digital a partir del número de la ficha."""
    if not clave.isdigit() or not 1 <= int(clave) <= 36:
        return None
    numero = int(clave)
    dibujo = Lienzo(numero % 3)
    if numero in _especiales:
        _especiales[numero](dibujo)
    elif numero in _tablas:
        _tabla(dibujo, *_tablas[numero])
    elif numero in _dialogos:
        _mensajes(dibujo, *_dialogos[numero])
    else:
        _contraste(dibujo, *_carteles[numero])
    return dibujo.out()
