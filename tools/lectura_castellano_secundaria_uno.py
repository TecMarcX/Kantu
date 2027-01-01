"""Esquemas originales de lectura en castellano para primero."""
from figures import SVG as Lienzo, mint as verde, blue as azul, violet as morado
from figures import gold as amarillo, white as blanco, gray as gris, ink as tinta
from figures import drawicon as ilustrar

_colores = (azul, verde, morado)
_pasteles = ('#d5e7fe', '#d2f3e8', '#f1e7ff')
_naranja = "#b95320"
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


def _jueves(dibujo):
    _banda(dibujo, 'Julia y dos jueves · ¿En qué orden los leemos?',
           'La radio abre el relato. El recuerdo explica lo que oímos.')
    for indice, (rotulo, escenas) in enumerate((
        ('Hechos', ('Entrevista', 'Repetición', 'Lee la hoja')),
        ('Relato', ('Repetición', 'Entrevista', 'Lee la hoja')),
    )):
        y = 81 + 85 * indice
        dibujo.text(100, y+38, rotulo, 24, tinta)
        for posicion, escena in enumerate(escenas):
            x = 174 + 174 * posicion
            color = ('Entrevista', 'Repetición', 'Lee la hoja').index(escena)
            dibujo.box(x, y, 149, 60, _pasteles[color], 10)
            dibujo.text(x+75, y+38, escena, 24, _colores[color], w=135)
            if posicion:
                dibujo.arrow(x-23, y+30, x-4, y+30, gris, 3)


def _caja(dibujo):
    _banda(dibujo, 'Seis pares y un pasajero en la plaza',
           'Los doce tazones siguen allí. El pájaro es otra pieza.')
    dibujo.box(51, 82, 392, 145, _palido, 10, _naranja, 2)
    for columna in range(6):
        for fila in range(2):
            x, y = 60+64*columna, 92+65*fila
            dibujo.box(x, y, 55, 58, blanco, 5)
            dibujo.oval(x+28, y+29, 22, 22, _naranja)
            dibujo.dot(x+28, y+29, 15, '#f1bc8e')
    dibujo.text(474, 169, '+', 38)
    _icono(dibujo, 576, 133, '🐦', 86)
    dibujo.text(576, 214, 'Figura de barro', 23, morado, w=189)


def _horario(dibujo):
    _banda(dibujo, 'Ica · Domingo 6 de diciembre de 2026',
           'Los talleres terminaban 90 minutos antes del cierre.')
    dibujo.text(116, 133, 'Museo', 24, azul)
    dibujo.text(116, 202, 'Talleres', 24, verde)
    dibujo.box(213, 112, 460, 27, azul, 7)
    dibujo.box(236, 181, 368, 27, verde, 7)
    for x, hora, y, color in ((213, '8:30 a. m.', 99, azul), (673, '6:30 p. m.', 99, azul),
                             (236, '9:00 a. m.', 234, verde), (604, '5:00 p. m.', 234, verde)):
        dibujo.text(x, y, hora, 21, color, w=130, align='end' if x==673 else 'middle')
    dibujo.line(604, 145, 604, 174, gris, 3)
    dibujo.line(673, 145, 673, 174, gris, 3)
    dibujo.line(604, 160, 673, 160, gris, 3)


def _lomas(dibujo):
    _banda(dibujo, 'Lachay · Cuando las lomas «despiertan»',
           'Los pétalos dan una pista sobre las «luces amarillas».')
    dibujo.box(43, 77, 306, 154, _pasteles[0], 12)
    dibujo.path('M43 166 Q118 101 216 168 Q286 126 349 145 V229 H43Z', '#91bd62')
    dibujo.path('M43 215 Q123 145 266 181 Q311 190 349 170 V229 H43Z', '#4b9858')
    for x, y in ((106, 110), (250, 105), (206, 130)):
        dibujo.oval(x, y, 50, 11, blanco)
    for x, y in ((77, 200), (143, 171), (212, 206), (279, 176), (325, 196)):
        dibujo.line(x, y, x, y+20, verde, 4)
        for dx, dy in ((7,0),(-7,0),(0,7),(0,-7)):
            dibujo.dot(x+dx, y+dy, 6, '#ffdd56')
        dibujo.dot(x, y, 5, _naranja)
    for i, (etiqueta, concepto) in enumerate((
        ('Neblina marina', 'Humedad disponible'),
        ('Color amarillo', 'Flores de amancaes'),
    )):
        dibujo.text(516, 103+85*i, etiqueta, 24, _colores[i], w=300)
        dibujo.text(516, 134+85*i, concepto, 23, tinta, w=300)


def _pomac(dibujo):
    _banda(dibujo, 'Lambayeque · Un sitio dentro del santuario',
           'Para ubicar la huaca, lee los recuadros de fuera hacia dentro.')
    for i, (texto, color) in enumerate((
        ('Santuario Histórico Bosque de Pómac', azul),
        ('Sector La Merced', verde),
        ('Huaca El Oro', morado),
    )):
        dibujo.box(56+82*i, 72+51*i, 608-164*i, 163-54*i, _pasteles[i], 13, color, 2)
        dibujo.text(360, 106+52*i, texto, 24, color, w=576-164*i)


def _rios(dibujo):
    _banda(dibujo, 'El encuentro de dos ríos · Esquema sin escala',
           'Las flechas indican el sentido del agua en la confluencia.')
    dibujo.text(153, 103, 'Manu', 26, azul)
    dibujo.text(156, 214, 'Alto Madre de Dios', 24, verde, w=238)
    dibujo.arrow(243, 96, 364, 155, azul, 10)
    dibujo.arrow(276, 205, 364, 155, verde, 10)
    dibujo.dot(382, 155, 10, tinta)
    dibujo.arrow(402, 155, 640, 155, morado, 10)
    dibujo.text(520, 118, 'Madre de Dios', 26, morado)
    dibujo.text(520, 211, 'Después de la unión', 21, gris)


def _quenuas(dibujo):
    _banda(dibujo, 'Dos acciones con queñuas en Puno',
           'Las cantidades suman 350. Las acciones fueron distintas.')
    for indice, (lugar, verbo, cantidad) in enumerate((
        ('Salcedo', 'Plantadas', 200), ('Aconsaya', 'Entregadas', 150),
    )):
        y = 94 + 83*indice
        color = _colores[indice]
        dibujo.text(135, y+8, lugar, 25, color)
        dibujo.text(135, y+38, verbo, 21, gris)
        dibujo.box(225, y-8, 1.8*cantidad, 40, color, 6)
        dibujo.text(273+1.8*cantidad, y+22, cantidad, 29, color)


def _biomasa(dibujo):
    _banda(dibujo, 'Áncash · ¿Qué mide el 15,1 %?',
           'El porcentaje mide biomasa. La influencia se explica aparte.')
    dibujo.text(360, 105, 'Biomasa total de la red estudiada', 26)
    dibujo.box(60, 124, 600, 45, _pasteles[0], 6)
    dibujo.box(60, 124, 600*0.151, 45, verde, 4)
    dibujo.text(106, 154, '15,1 %', 23, blanco)
    dibujo.text(409, 154, '84,9 %', 23, azul)
    dibujo.line(106, 174, 106, 198, verde, 3)
    dibujo.text(173, 227, 'Grupo estudiado', 22, verde, w=243)
    dibujo.text(462, 227, 'Resto de la biomasa', 22, azul)


def _duplas(dibujo):
    _banda(dibujo, 'Vóley playa · Una dupla por recuadro',
           '16 duplas de dos escolares reúnen a 32 participantes.')
    for fila in range(2):
        for columna in range(8):
            x, y = 51+78*columna, 82+82*fila
            dibujo.box(x, y, 69, 63, _pasteles[fila], 11)
            for persona in range(2):
                medio = x+20+29*persona
                dibujo.dot(medio, y+19, 10, _colores[fila])
                dibujo.box(medio-12, y+32, 24, 21, _colores[fila], 8)


def _puerta(dibujo):
    _banda(dibujo, 'Un colegio con tres pabellones · Caso ficticio',
           'La flecha orienta al ingresar. La lista confirma el salón.')
    for i, nombre in enumerate(('Arte', 'Ciencias', 'Música')):
        x = 44+215*i
        dibujo.box(x, 75, 199, 70, _pasteles[i], 12)
        dibujo.text(x+100, 117, nombre, 23, _colores[i], w=175)
    dibujo.text(119, 210, 'Ingreso', 25)
    dibujo.path('M179 202 H359 V187', 'none', verde, 7)
    dibujo.arrow(359, 191, 359, 153, verde, 7)
    _icono(dibujo, 451, 177, '📋', 44)
    dibujo.lines(579, 194, 'Lista de salones', w=164, h=62, sz=24, n=2)


def _boleto(dibujo):
    _banda(dibujo, 'Boleto imaginario de una exposición de lectura',
           'La estación vincula la historia de los trenes con los libros.')
    dibujo.box(52, 78, 616, 153, _palido, 13, _naranja, 2)
    for i in range(9):
        dibujo.line(204, 82+i*17, 204, 88+i*17, _naranja, 3)
    _icono(dibujo, 128, 132, '🚂', 76)
    dibujo.text(128, 202, 'Lectura', 23, _naranja)
    for i, (nombre, valor) in enumerate((('Salida', 'Desamparados'),
                                        ('Destino', 'Última página'),
                                        ('Regreso', 'Al cerrar el libro'))):
        dibujo.text(297, 115+45*i, nombre, 24, _naranja)
        dibujo.text(503, 115+45*i, valor, 24, tinta, w=275)


_figuras = {'02': _jueves, '03': _caja, '07': _horario, '15': _lomas, '16': _pomac,
            '17': _rios, '27': _quenuas, '28': _biomasa, '29': _duplas,
            '32': _puerta, '34': _boleto}

_tablas = {
    '08': ('Circuito escolar de 2026 · Aulas ficticias',
           'Río coincide con la zona, el grado y el día previstos.',
           ('Aula', 'Grado', 'Disponibilidad'),
           ('Río · Callao', '1.º secundaria', 'Miércoles'),
           ('Sol · Lima', '3.º secundaria', 'Miércoles'),
           ('Nube · Callao', '6.º primaria', 'Viernes')),
    '09': ('Moyobamba · Agenda de mayo de 2026',
           '«Ese mismo día» conserva la fecha del concurso.',
           ('Pista en el texto', 'Fecha', 'Actividad'),
           ('Miércoles 13', '13 de mayo', 'Debate escolar'),
           ('Ese mismo día', '13 de mayo', 'Pasacalle'),
           ('Al día siguiente', '14 de mayo', 'Títeres')),
    '10': ('Elegir una función del planetario por el tema',
           'Los títulos indican temas. La cartelera confirma horarios.',
           ('Título', 'Tema de la función'),
           ('Dos piezas de vidrio', 'Telescopios'),
           ('Una noche de verano', 'Constelaciones'),
           ('De la Tierra al Universo', 'Historia de la astronomía')),
    '12': ('Islas Ballestas · ¿Qué función tiene cada frase?',
           'La recomendación pide una acción a quien lee.',
           ('Parte del texto', 'Función'),
           ('Hay arcos en las rocas', 'Describir el paisaje'),
           ('Evitar el ruido', 'Orientar al visitante'),
           ('Se alteraría su dieta', 'Explicar una razón')),
    '14': ('El estudio del gato andino en Huascarán',
           'Una meta del estudio todavía requiere resultados.',
           ('Señal de tiempo', 'Qué se sabe'),
           ('Había comenzado', 'Inicio de la instalación'),
           ('Se proyectó', 'Nueve meses de estudio'),
           ('Ayudaría', 'Posible utilidad')),
    '18': ('Dos novedades sobre Amarakaeri',
           'Una licencia posterior no explica un envío anterior.',
           ('Fecha', 'Acción', 'Dato'),
           ('Julio de 2025', 'Exportación', '2520 kg'),
           ('Enero de 2026', 'Licencia', 'Cinco años')),
    '20': ('El traje de Coya de Sapallanga',
           'Una pieza permite conocer el aporte de tres personas.',
           ('Pista escrita', 'Nombre asociado'),
           ('Taller de confección', 'Pelayo García Ramos'),
           ('Obsequio de la folclorista', 'Agripina Castro'),
           ('Integrante de su legado', 'Alicia Maguiña')),
    '21': ('¿Qué distingue las imágenes del catálogo?',
           'Para elegir Retorno II, pregunta por el día o la noche.',
           ('Título', 'Indicación', 'Página digital'),
           ('Retorno II', 'Diurno', '4'),
           ('Retorno I', 'Diurno', '4'),
           ('Retorno II', 'Nocturno', '5')),
    '22': ('Dos entradas en un catálogo de textiles',
           'El algodón aparece en las dos descripciones.',
           ('Entrada', 'Qué informa'),
           ('Conjunto de dos prendas', 'Blusa y falda envolvente'),
           ('Falda con cartela propia', 'Teñida y pintada'),
           ('Referencia temporal', 'Solo en la cartela de la falda')),
    '24': ('Identificadores de los textiles de Pachacamac',
           'El número de registro identifica una pieza de la colección.',
           ('Objeto', 'Estilo', 'Registro'),
           ('Tapiz', 'Ychma', '89815'),
           ('Fragmento', 'Ychma', '103792')),
    '26': ('Carania · ¿Qué se mide en cada caso?',
           'La capacidad total ya incluye los tres reservorios.',
           ('Elemento', 'Medida', 'Qué representa'),
           ('Reservorios', '5714,4 m³', 'Capacidad total'),
           ('Cercos', 'Más de 7500 m', 'Longitud')),
    '30': ('Museo Caral Virtual · Balance de 2026',
           'En el recuento, Lima se suma a las otras seis regiones.',
           ('Cantidad', 'Qué se contó'),
           ('22', 'Encuentros digitales'),
           ('1146', 'Participantes informados'),
           ('7', 'Regiones del balance')),
    '33': ('El álbum familiar · Dos momentos de la casa',
           'El pedido de dibujar la casa de antes dejaba abierta la fecha.',
           ('Fotografía', 'Edad de la niña', 'Acceso'),
           ('Primera', 'Cinco años', 'Tres peldaños'),
           ('Cuatro años después', 'Nueve años', 'Rampa')),
}

_carteles = {
    '01': ('El puesto de Rosa · Dos sentidos de «paleta»',
           'Las gotas de azul y el pincel aclaran qué paleta quedó.',
           ('🍦', 'Primera pista', 'La campana del heladero'),
           ('🎨', 'Nuevas pistas', 'Manchas rojas y amarillas')),
    '04': ('Mara encuentra otra foto en la vitrina',
           'La tarea era mostrar la feria. La luz ayudó a otra toma.',
           ('☀️', 'Deseo', 'Fotografiar el cielo azul'),
           ('☁️', 'Cambio', 'La nube suaviza la luz'),
           ('📷', 'Decisión', 'Mostrar a los lectores')),
    '05': ('El gallinazo de cartón · Tres viñetas',
           'Las flechas unen las escenas y explican la sonrisa de Alonso.',
           ('📦', 'Caja', 'Dos marcas negras'),
           ('✏️', 'Moldes', 'Una marca en cada ala'),
           ('🪶', 'Ave', 'El cartón vuelve a servir')),
    '06': ('¿Qué voz reúne las pistas del poema?',
           'La voz de la canoa se reconoce al reunir los tres indicios.',
           ('🎒', 'Carga', 'Lleva las mochilas'),
           ('🌊', 'Viaje', 'La pala deja un rastro'),
           ('🛶', 'Noche', 'Descansa en la orilla')),
    '11': ('La colección de la biblioteca en Lima',
           'El volumen, los signos y el sonido ofrecen apoyos distintos.',
           ('👐', 'Modelo', 'Explorar la forma'),
           ('📖', 'Braille', 'Leer puntos en relieve'),
           ('🎧', 'Audiolibro', 'Escuchar la narración')),
    '13': ('Del viaje de las ballenas al trabajo local',
           'El avistamiento vincula la temporada con el turismo.',
           ('🐋', 'Migración', 'Llegan al norte peruano'),
           ('👀', 'Interés', 'Observar a las ballenas'),
           ('⚓', 'Servicios', 'Guiado y transporte')),
    '19': ('Dos objetos de cestería de Chincha',
           'Los materiales disponibles en la región superan esta lista.',
           ('🧺', 'Canasta con tapa', 'Caña verde entrelazada'),
           ('💡', 'Pantalla de lámpara', 'Junco de Grocio Prado')),
    '23': ('Silbatos en dos relatos de museo',
           'Compartir el tipo de objeto no identifica una misma pieza.',
           ('🐦', 'Pachacamac', 'Un silbato con forma de ave'),
           ('🏛️', 'Pucllana', 'Varios instrumentos del sitio')),
    '25': ('Wilcacocha · Una observación de octubre de 2026',
           '«Hasta el momento» limita el alcance de la observación.',
           ('💧', 'Cambio', 'Menos superficie de agua'),
           ('🦆', 'Aves', 'Aún tenían espacio'),
           ('🔍', 'Seguimiento', 'Faltan nuevos datos')),
    '31': ('El afiche de los viernes · Una propuesta',
           'La fecha nueva debe leerse desde la última fila.',
           ('🎨', 'Conservar', 'Base y cortinas'),
           ('📝', 'Cambiar', 'Título y fecha'),
           ('👀', 'Probar', 'Lectura a distancia')),
    '35': ('El silencio de la abuela en tres gestos',
           'El cierre permite volver a pensar en la espera del poema.',
           ('✏️', 'Lápiz', 'Invita a observar'),
           ('🌾', 'Espigas', 'Comparar sus posiciones'),
           ('📖', 'Cuaderno', 'Otra pregunta posible')),
    '36': ('La fila del fondo y la viajera del cuento',
           'La firma identifica la autoría. La última línea agradece.',
           ('🙋', 'Lectores', '¿Cuál hermana volvió?'),
           ('🖊️', 'Eva', 'Sustituye el pronombre'),
           ('📚', 'Folleto', 'Reconoce la ayuda')),
}


def lectura_castellano_uno(clave):
    """Representa relaciones entre las pistas de la lectura escolar."""
    if not clave.isdigit() or not 1 <= int(clave) <= 36:
        return None
    clave = clave.zfill(2)
    dibujo = Lienzo(int(clave) % 3)
    if clave in _figuras:
        _figuras[clave](dibujo)
    elif clave in _tablas:
        _tabla(dibujo, *_tablas[clave])
    else:
        _contraste(dibujo, *_carteles[clave])
    return dibujo.out()
