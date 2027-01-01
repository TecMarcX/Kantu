"""Esquemas originales de expresión corporal, sonido y escena para primero."""
from figures import SVG as Lienzo, mint as verde, blue as azul, violet as morado
from figures import gold as amarillo, white as blanco, gray as gris, ink as tinta
from figures import drawicon as ilustrar

_colores = (azul, verde, morado)
_pasteles = ('#d5e7fe', '#d2f3e8', '#f1e7ff')
_madera = '#995a28'
_melocoton = '#ffe9cd'


def _icono(dibujo, x, y, simbolo, medida):
    if not ilustrar(dibujo, x, y, simbolo, medida):
        raise ValueError('Falta un pictograma para la escena ' + simbolo)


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


def _instrumentos(dibujo):
    _banda(dibujo, 'Timbres de la orquesta Qallay', 'Dos fuentes de vibración distintas')
    dibujo.box(69, 106, 245, 41, '#f1bd7b', 13, _madera, 3)
    dibujo.path('M69 113 L86 126 L69 140', blanco, _madera, 3)
    for x in (139, 163, 187, 224, 248, 272):
        dibujo.dot(x, 126, 6.7, _madera)
    dibujo.line(360, 77, 360, 230, '#d2dfec', 3)
    dibujo.box(479, 114, 146, 24, _madera, 4)
    dibujo.box(608, 108, 45, 36, '#b1794a', 7)
    dibujo.path('M449 87 C404 87 399 165 449 165 C478 165 472 143 501 149 C521 153 535 145 535 126 C535 107 521 99 501 103 C472 109 478 87 449 87Z', '#cb8646', _madera, 4)
    dibujo.dot(481, 126, 14, tinta)
    for y in (119, 123, 127, 131, 135):
        dibujo.line(443, y, 645, y, '#ffe4a2', 1.2)
    dibujo.line(443, 111, 443, 141, _madera, 6)
    for x, rotulo, detalle in ((193, 'Quena', 'Columna de aire'), (522, 'Charango', 'Cuerdas pulsadas')):
        dibujo.text(x, 195, rotulo, 25)
        dibujo.text(x, 225, detalle, 23, verde)


def _tubos(dibujo):
    _banda(dibujo, 'Tres tubos del mismo tipo', 'Longitud y altura, sin medir el volumen')
    for i, (numero, cualidad) in enumerate(((8, 'Más agudo'), (12, 'Intermedio'), (16, 'Más grave'))):
        y, ancho = 94 + 61 * i, numero * 21
        dibujo.box(68, y - 15, ancho, 30, '#e7ac66', 6, _madera, 2.8)
        dibujo.oval(73, y, 8, 15, _madera)
        dibujo.line(88, y - 7, 58 + ancho, y - 7, '#ffe2ae', 3)
        dibujo.text(119 + ancho, y + 8, str(numero) + ' cm', 22, gris)
        dibujo.text(580, y + 8, cualidad, 24, _colores[i])


def _clarin(dibujo):
    _banda(dibujo, '¿Cuántas personas interpretan el conjunto?', 'Cajamarca · Tres instrumentos, dos intérpretes')
    for y, persona, color in ((112, 'Clarinero', azul), (196, 'Cajero', verde)):
        dibujo.box(62, y - 29, 224, 58, color, 13)
        dibujo.text(174, y + 9, persona, 26, blanco)
    for indice, palabra in enumerate(('Clarín', 'Caja', 'Flauta')):
        y = 99 + 56 * indice
        dibujo.box(467, y - 22, 183, 44, _pasteles[0 if indice == 0 else 1], 12)
        dibujo.text(559, y + 7, palabra, 23)
        dibujo.arrow(299, 112 if indice == 0 else 196, 454, y, azul if indice == 0 else verde, 4)


def _visita(dibujo):
    _banda(dibujo, 'Sarawja · Visita y acogida', 'Los recorridos unen a familias y comunidades')
    _icono(dibujo, 122, 130, '👥', 78)
    _icono(dibujo, 598, 130, '🏠', 78)
    dibujo.text(122, 202, 'Rueda', 24)
    dibujo.text(594, 202, 'Familia anfitriona', 22)
    dibujo.text(360, 100, 'Música y danza', 23, azul)
    dibujo.arrow(221, 120, 499, 120, azul, 5)
    dibujo.arrow(499, 171, 221, 171, verde, 5)
    dibujo.text(360, 209, 'Recibimiento', 23, verde)


def _carta(dibujo):
    _banda(dibujo, 'Ironía dramática', 'El público ve la pista antes que la viajera')
    dibujo.box(344, 82, 151, 72, '#b0e3df', 12)
    dibujo.text(419, 127, 'Horario', 25)
    _icono(dibujo, 126, 121, '👤', 63)
    dibujo.text(126, 184, 'Viajera', 23, azul)
    dibujo.arrow(173, 120, 322, 120, azul, 5)
    dibujo.box(512, 124, 140, 95, '#f5b04c', 5, _madera, 3)
    dibujo.path('M512 125 L583 181 L652 125', 'none', _madera, 3)
    dibujo.box(499, 78, 99, 111, morado, 7)
    dibujo.line(515, 80, 515, 184, blanco, 2)
    dibujo.text(551, 107, 'Notas', 18, blanco)
    dibujo.text(258, 218, 'Público', 24, verde)
    dibujo.arrow(325, 210, 493, 205, verde, 5)


def _banco(dibujo):
    _banda(dibujo, 'Elipsis · Cinco años después', 'La misma plaza en dos momentos de la historia')
    for x, medida, simbolo in [(192, 58, '🌱'), (527, 139, '🌳')]:
        _icono(dibujo, x - 64, 204 - medida / 2, simbolo, medida)
        dibujo.box(x - 31, 144, 138, 44, '#ab6236', 6)
        dibujo.star(x + 39, 165, 16)
        dibujo.box(x - 38, 188, 152, 12, '#804520', 3)
        for dx in (-29, 92):
            dibujo.line(x + dx, 203, x + dx, 219, '#804520', 9)
    dibujo.arrow(329, 170, 394, 170, azul, 5)
    dibujo.text(356, 122, '+5 años', 23, morado)


def _escala(dibujo):
    _banda(dibujo, 'De las casas a una ventana', 'El marco verde conserva la relación de escala')
    dibujo.path('M32 186 Q110 212 215 179 T395 189 V235 H32Z', '#9cd2ec')
    for indice, x in enumerate((98, 212, 326)):
        dibujo.box(x - 43, 117, 86, 58, '#ffdea3', 4)
        dibujo.path(f'M{x-49} 117 l49 -42 l49 42Z', '#b85436')
        if indice == 1:
            dibujo.dot(x, 142, 17, '#fff9f0', verde, 6)
        else:
            dibujo.box(x - 16, 128, 32, 26, '#b7d7ef', 3, azul, 4)
    dibujo.arrow(392, 148, 450, 148, gris, 4)
    dibujo.dot(557, 150, 72, '#e7f2fc', verde, 11)
    _icono(dibujo, 556, 132, '👤', 53)
    dibujo.box(497, 160, 120, 37, '#ffe3a7', 4)
    dibujo.text(556, 186, 'Reunión', 22)


def _continuidad(dibujo):
    _banda(dibujo, 'Iguales extremos, distinta continuidad', 'Las barras dobles representan las pausas')
    for i, (palabra, y) in enumerate((('Continuo', 109), ('Entrecortado', 197))):
        color = _colores[i]
        dibujo.text(141, y + 9, palabra, 25, color)
        dibujo.dot(257, y, 9, color)
        dibujo.arrow(257, y, 633, y, color, 6)
    for x in (392, 525):
        dibujo.box(x - 15, 178, 30, 38, blanco, 0)
        dibujo.line(x - 5, 182, x - 5, 212, tinta, 6)
        dibujo.line(x + 5, 182, x + 5, 212, tinta, 6)


def _intervalos(dibujo, duracion, filas, titulo, cierre):
    _banda(dibujo, titulo, cierre)
    def posicion(segundo):
        return 178 + 472 * segundo / duracion
    for i in range(duracion + 1):
        x = posicion(i)
        dibujo.line(x, 107, x, 230, '#d3e2ea', 2)
        dibujo.text(x, 97, str(i), 21, gris)
    dibujo.text(101, 97, 'Segundos', 21, gris)
    for i, (etiqueta, inicio, fin) in enumerate(filas):
        y = 126 + 43 * i
        color = _colores[i]
        dibujo.text(100, y + 7, etiqueta, 22, color, w=133)
        dibujo.box(posicion(inicio), y - 16, posicion(fin) - posicion(inicio), 32, color, 9)
        dibujo.text((posicion(inicio) + posicion(fin)) / 2, y + 7, f'{inicio} a {fin}', 21, blanco)


def _foco(dibujo):
    _banda(dibujo, 'Foco escénico fuera del centro', 'Las flechas indican hacia dónde se mira')
    for i, (x, y, final) in enumerate(((124, 105, 135), (303, 150, 150), (117, 209, 168))):
        _icono(dibujo, x, y, '👁️', 51)
        dibujo.arrow(x + 37, y, 528, final, _colores[i], 4)
    _icono(dibujo, 601, 151, '📦', 101)


def _trayectorias(dibujo):
    _banda(dibujo, 'Dos rutas con iguales extremos', 'Curva continua y trayectoria con esquinas')
    dibujo.path('M100 158 Q350 -2 620 158', 'none', azul, 6)
    dibujo.path('M100 158 V213 H620 V158', 'none', verde, 6)
    for x, nombre in [(100, 'Inicio'), (620, 'Final')]:
        dibujo.dot(x, 158, 11, tinta)
        dibujo.text(x, 121, nombre, 23)
    dibujo.text(360, 119, 'Curva', 23, azul)
    dibujo.text(360, 192, 'Angular', 23, verde)


def _niveles(dibujo):
    _banda(dibujo, 'Ventanas de abajo hacia arriba', 'El orden se conserva dentro de cada alcance')
    for indice, nivel in enumerate(('Bajo', 'Medio', 'Alto')):
        x, y = 142 + 216 * indice, 199 - 45 * indice
        dibujo.box(x - 80, y - 33, 160, 66, _colores[indice], 9)
        dibujo.box(x - 65, y - 20, 40, 40, '#ffe199', 2)
        dibujo.line(x - 45, y - 20, x - 45, y + 20, _colores[indice], 3)
        dibujo.line(x - 65, y, x - 25, y, _colores[indice], 3)
        dibujo.text(x + 27, y + 9, nivel, 24, blanco)
        if indice:
            dibujo.arrow(x - 127, y + 47, x - 96, y + 9, gris, 4)


def _feria(dibujo):
    _banda(dibujo, 'Una pausa en el ambiente de feria', 'La voz conserva un volumen cómodo')
    for x in (150, 570):
        _icono(dibujo, x, 134, '🧺', 77)
        dibujo.text(x, 206, 'Murmullo', 23, verde)
    dibujo.box(266, 86, 188, 139, '#ffedce', 16)
    dibujo.text(360, 124, 'Aviso', 24, gris)
    dibujo.text(360, 177, 'PATIO', 41, tinta)
    dibujo.line(297, 192, 423, 192, amarillo, 5)


def _plaza(dibujo):
    _banda(dibujo, 'La propuesta que faltaba', 'Del borde al espacio de decisión')
    for x in (198, 521):
        dibujo.box(x - 123, 79, 245, 148, '#f0f4fa', 19, '#9aaebd', 2)
        for i, palabra in enumerate(('Lectura', 'Juego', 'Baile')):
            cx, cy = x, 108 + 45 * i
            if x == 198 and i == 2:
                cx = 105
            dibujo.box(cx - 67, cy - 18, 134, 36, _colores[i], 9)
            dibujo.text(cx, cy + 7, palabra, 22, blanco)
    dibujo.arrow(334, 152, 385, 152, tinta, 5)


def _publico(dibujo):
    _banda(dibujo, 'La pista entre dos sectores del público', 'Dos caras del cartel, una misma información')
    for indice, (x, grupo) in enumerate(((108, 'A'), (612, 'B'))):
        signo = 1 if grupo == 'A' else -1
        _icono(dibujo, x, 137, '👥', 78)
        dibujo.text(x, 207, 'Lado ' + grupo, 23)
        dibujo.arrow(x + signo * 57, 132, x + signo * 135, 132, _colores[indice], 5)
        dibujo.box(259 + 105 * indice, 105, 98, 55, _colores[indice], 8)
        dibujo.text(308 + 105 * indice, 140, 'Baile', 24, blanco)
    dibujo.text(360, 206, 'Doble cara', 23, gris)


def _balance(dibujo):
    _banda(dibujo, '¿Cuántas personas reconocieron la idea?', 'En el segundo ensayo quedaron dos dudas')
    for indice, (texto, cantidad) in enumerate((('Antes', 3), ('Después', 6))):
        y = 111 + 82 * indice
        dibujo.text(104, y + 8, texto, 23)
        for i in range(8):
            color = _colores[indice]
            dibujo.dot(199 + i * 49, y, 19, color if i < cantidad else blanco, color, 3)
        dibujo.text(622, y + 8, f'{cantidad} de 8', 22, color)


_escenas = {
    '01': _instrumentos, '02': _tubos, '03': _clarin, '13': _visita,
    '21': _carta, '22': _banco, '23': _escala, '25': _continuidad, '27': _foco,
    '28': _trayectorias, '29': _niveles, '31': _feria, '34': _plaza,
    '37': _publico, '40': _balance,
}
_tablas = {
    '05': ('Dos formas de acercarse al pasado', '¿Qué es antiguo en cada experiencia?',
           ('Caso', 'Material', 'Interpretación'),
           ('Museo Brüning', 'Cilindros de cera', 'Registro histórico'),
           ('Pucllana', 'Instrumentos', 'Recreación actual')),
    '07': ('Tradiciones de instrumentos de cuerda', 'El objeto y los saberes de quienes lo elaboran',
           ('Localidad', 'Región', 'Instrumento'),
           ('Namora', 'Cajamarca', 'Guitarra'), ('San Pablo', 'Cusco', 'Bandurria')),
    '09': ('La Candelaria en Puno · 2026', '¿Cómo cambia la mirada del público?',
           ('Fecha', 'Lugar', 'Actividad'),
           ('8 de febrero', 'Estadio', 'Concurso'),
           ('9 de febrero', 'Ruta urbana', 'Inicio de la parada')),
    '15': ('Carnavales con vínculos amazónicos', 'Un rasgo compartido en contextos distintos',
           ('Lugar', 'Fuente', 'Participación'),
           ('Iquitos', 'Declaratoria', 'Cuadrillas'),
           ('Cantagallo', 'Convocatoria', 'Organizadoras')),
    '35': ('Cada equipo conoce los tres roles', 'Antes de cambiar de rol se comparte una pregunta',
           ('Ronda', 'Dirección', 'Interpretación', 'Observación'),
           ('1', 'A', 'B', 'C'), ('2', 'C', 'A', 'B'), ('3', 'B', 'C', 'A')),
    '38': ('Una misma palabra para dos lados', 'Prueba simulada de visibilidad',
           ('Recurso', 'Lado A', 'Lado B'),
           ('Pantalla al frente', 'Se lee', 'No se lee'),
           ('Cartel de dos caras', 'Se lee', 'Se lee')),
}
_carteles = {
    '04': ('Yma Súmac y el homenaje de Cajamarca', 'El retrato no permite medir una voz.',
           ('📷', 'Yma Súmac', 'Artista homenajeada'),
           ('🎤', 'Sylvia Falcón', 'Cantante en la propuesta de 2022')),
    '06': ('Los Mirlos, de Moyobamba', 'La fecha de difusión y la de actuación difieren.',
           ('🏟️', 'Festival de 2019', 'Actuación ante el público'),
           ('💻', 'Fiesta de San Juan', 'Transmisión anunciada en 2020')),
    '08': ('Chimaycha con Chinlili en Ayacucho', 'Una práctica que se aprende y se renueva',
           ('🎵', 'Sonoridad', 'Cuerdas del chinlili'),
           ('👣', 'Encuentro', 'Canto y danza'),
           ('🌱', 'Continuidad', 'Nuevas creaciones')),
    '10': ('La Huaconada de Mito, Junín', 'Del 1 al 3 de enero',
           ('👁️', 'Lo observable', 'Perfil de una máscara'),
           ('💭', 'Una impresión', 'Me asombra'),
           ('🏘️', 'Contexto', 'Autoridad ritual')),
    '11': ('Una pareja de tondero', '¿Qué podría ocurrir en el siguiente instante?',
           ('👒', 'Detalle', 'Sombrero en alto'),
           ('👀', 'Direcciones', 'Rostros orientados de modo distinto'),
           ('💬', 'Hipótesis', 'Una invitación')),
    '12': ('Una imagen de marinera norteña', 'Una fotografía no representa todas las variantes.',
           ('👀', 'En esta pareja', 'Rostros que se aproximan'),
           ('🗺️', 'Para comparar', 'Registros de distintas localidades')),
    '14': ('Huaylarsh en el valle del Mantaro', 'Cada encuadre permite estudiar algo distinto.',
           ('👀', 'Vista cercana', 'Rostro y movimiento de brazos'),
           ('👣', 'Vista de cuerpo entero', 'Apoyos de los pies y relación del grupo')),
    '16': ('Inti Raymi en el Cusco', 'Tres espacios de representación el 24 de junio',
           ('🏛️', 'Qorikancha', 'Lugar vinculado al Sol'),
           ('🏙️', 'Plaza de Armas', 'Reunión en la ciudad'),
           ('⛰️', 'Saqsaywaman', 'Actos finales')),
    '17': ('La jornada del títere en marzo de 2026', 'Personas y obras son unidades distintas.',
           ('👏', 'Cuatro artistas', 'Trayectorias reconocidas'),
           ('🎭', 'Seis obras', 'Una función de varieté')),
    '18': ('Un festival de teatro y sus públicos', 'Observar, interpretar y argumentar',
           ('🚪', 'Antesala', 'Una pregunta'),
           ('🎭', 'Función', 'Una pista visible'),
           ('💬', 'Conversatorio', 'Dos lecturas posibles')),
    '19': ('Una llave oculta en la escena', 'Cada vía de acceso aporta información.',
           ('🔑', 'Gesto', 'La llave queda bajo la maceta.'),
           ('🎧', 'Audiodescripción', 'Una voz describe la acción.'),
           ('📄', 'Sobretítulos', 'Los diálogos se leen.')),
    '20': ('Una práctica de Pumahuasi, Espinar', 'Representación y participación comunitaria',
           ('🏘️', 'Comunidad', 'Tradición transmitida en Cusco'),
           ('🎭', 'Escenario', 'Presentación del proyecto en Lima')),
    '24': ('El coro hablado revisa una decisión', 'Una pista del aviso cambia lo que hace el grupo.',
           ('🗣️', 'El grupo', 'Cree que cerraron.'),
           ('📋', 'Una voz', 'Señala otro ingreso.'),
           ('👀', 'El grupo', 'Consulta el aviso.')),
    '32': ('Las mismas palabras, dos intenciones', 'La situación orienta la entonación de la voz.',
           ('✉️', '¿Llegó la respuesta?', 'Se busca confirmación.'),
           ('📄', 'Llegó la respuesta.', 'Se comparte una noticia.')),
    '33': ('De los referentes a la plaza del aula', 'El argumento nace en el equipo escolar.',
           ('🖼️', 'Fotografía', 'Cercanía del público'),
           ('🏘️', 'Noticia', 'Trabajo colectivo'),
           ('💡', 'Creación', 'Una voz busca su lugar')),
    '36': ('Improvisar con dos condiciones', 'Probar y observar si la pista se reconoce',
           ('📌', 'Primera condición', 'Descubrir la tarjeta'),
           ('💬', 'Segunda condición', 'Evitar decir dónde está')),
    '39': ('De la observación a una nueva prueba', 'Se revisa una decisión de la escena.',
           ('👁️', 'Observación', 'Se tapó el cartel.'),
           ('💭', 'Interpretación', 'Parecía que se retiraba.'),
           ('🔁', 'Prueba', 'Cambiar su ubicación.')),
}


def escena_uno(clave):
    """Compone la vista de la escena a partir del número de ficha."""
    if not clave.isdigit() or not 1 <= int(clave) <= 40:
        return None
    dibujo = Lienzo(int(clave) % 3)
    if clave in _escenas:
        _escenas[clave](dibujo)
    elif clave == '26':
        _intervalos(dibujo, 8, [('Tarjeta A', 0, 4), ('Tarjeta B', 2, 6), ('Tarjeta C', 4, 8)],
                    'Canon de movimiento', 'Tres comienzos separados por dos segundos')
    elif clave == '30':
        _intervalos(dibujo, 9, [('Roce', 0, 7), ('Toques', 4, 9), ('Coinciden', 4, 7)],
                    'Dos capas en un paisaje de lluvia', 'Coinciden del segundo 4 al 7.')
    elif clave in _tablas:
        _tabla(dibujo, *_tablas[clave])
    else:
        _contraste(dibujo, *_carteles[clave])
    return dibujo.out()
