"""Esquemas originales de diálogo y patrimonio religioso para primero."""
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


def _recorrido(dibujo):
    _banda(dibujo, 'Dos rutas hacia la plaza · Plano ficticio',
           'La ruta 2 mantiene libre el acceso a la biblioteca.')
    dibujo.box(169, 109, 338, 73, _pasteles[0], 8)
    dibujo.text(339, 157, 'Biblioteca', 27, azul)
    dibujo.box(310, 175, 58, 16, azul, 4)
    dibujo.text(338, 213, 'Acceso', 20, azul)
    dibujo.box(548, 81, 120, 151, _pasteles[1], 18)
    _icono(dibujo, 607, 134, '🌳', 65)
    dibujo.text(609, 200, 'Plaza', 25, tinta)
    dibujo.text(96, 159, 'Inicio', 24)
    dibujo.path('M96 131 V86 H535', 'none', verde, 7)
    dibujo.arrow(473, 86, 534, 86, verde, 7)
    dibujo.path('M96 177 V229 H535', 'none', _naranja, 7)
    dibujo.arrow(473, 229, 534, 229, _naranja, 7)
    for numero, y, color in [('1', 225, _naranja), ('2', 88, verde)]:
        dibujo.dot(53, y, 18, color)
        dibujo.text(53, y+7, numero, 22, blanco)
    dibujo.line(319, 220, 319, 240, _naranja, 4)
    dibujo.line(361, 220, 361, 240, _naranja, 4)


def _umbral(dibujo):
    _banda(dibujo, 'Ejemplo ficticio · Solo se admite desde 80',
           'En el caso inventado, 45 y 79 están debajo del mínimo.')
    for indice, numero in enumerate((45, 79, 80, 95)):
        y = 92 + indice * 40
        color = _naranja if numero < 80 else verde
        dibujo.text(87, y+7, numero, 23, color)
        dibujo.box(132, y-12, numero*4, 24, color, 4)
        dibujo.text(598, y+7, 'No alcanza' if numero < 80 else 'Alcanza', 22, color)
    dibujo.line(452, 73, 452, 235, tinta, 3)


def _quinquenio(dibujo):
    _banda(dibujo, 'Marcabal · Calendario ilustrativo de seis años',
           'Entre el año 1 y el año 6 transcurren cinco años.')
    for indice, texto in enumerate(('Año', 'Fiesta anual', 'Salida especial')):
        dibujo.text(139, 109 + indice*55, texto, 23, tinta, w=180)
    for indice in range(6):
        x = 270 + indice * 73
        dibujo.box(x-29, 80, 58, 42, _pasteles[0], 10)
        dibujo.text(x, 110, indice+1, 24, azul)
        dibujo.dot(x, 157, 13, verde)
        if indice in (0, 5):
            dibujo.star(x, 212, 19, amarillo)
        else:
            dibujo.line(x-8, 212, x+8, 212, gris, 3)


def _arco(dibujo):
    from math import pi, sin, cos
    _banda(dibujo, 'San Isidro Labrador · Moche',
           'El arco reúne productos del campo y trabajo colectivo.')
    dibujo.path('M78 222 V172 A101 86 0 0 1 280 172 V222', 'none', verde, 11)
    colores_frutos = ('#e95636', '#ffb52c', '#8dc647')
    for indice in range(11):
        angulo = pi * indice / 10
        dibujo.fruit(179+101*cos(angulo), 172-86*sin(angulo), 13, colores_frutos[indice%3])
    for x in (78, 280):
        dibujo.fruit(x, 198, 13, colores_frutos[1])
        dibujo.fruit(x, 223, 13, colores_frutos[2])
    dibujo.text(178, 191, 'Arco', 29, verde)
    for indice, (fecha, hecho) in enumerate((('15 de mayo', 'Misa y ofrendas'), ('15 de noviembre', 'Homenaje de medio año'))):
        y = 77 + 82*indice
        dibujo.box(323, y, 356, 74, _pasteles[indice], 12)
        dibujo.text(501, y+30, fecha, 24, _colores[indice])
        dibujo.text(501, y+59, hecho, 22, tinta, w=326)


def _bienes(dibujo):
    _banda(dibujo, 'Lambayeque · 66 bienes en cuatro templos',
           'Los registros cuentan piezas, no miden la devoción.')
    for indice, (lugar, cantidad) in enumerate((('Chiclayo', 19), ('Ciudad Eten', 14),
                                                ('Monsefú', 9), ('Ferreñafe', 24))):
        y = 92 + indice*41
        color = _colores[indice%3]
        dibujo.text(114, y+8, lugar, 23)
        dibujo.box(216, y-13, cantidad*16, 26, color, 6)
        dibujo.text(247+cantidad*16, y+8, cantidad, 25, color)


def _altar(dibujo):
    _banda(dibujo, 'Altar de espejos · Esquema de las secciones',
           'En los arcos y las columnas se colocan los espejos.')
    dibujo.path('M94 123 Q209 25 324 123 Z', _palido, _naranja, 3)
    dibujo.box(78, 123, 262, 70, _pasteles[0], 4, azul, 3)
    for x in (124, 209, 294):
        dibujo.path(f'M{x-32} 191 V164 a32 31 0 0 1 64 0 V191 Z', blanco, azul, 3)
        dibujo.dot(x, 164, 13, morado if x == 209 else verde)
    dibujo.box(78, 195, 262, 34, _pasteles[2], 5, morado, 3)
    for indice in range(12):
        dibujo.box(84+21*indice, 201, 17, 22, blanco, 3, morado, 1)
    for y, salida, color, texto in ((96, 278, _naranja, 'Cabecera en abanico'),
                                     (158, 341, azul, 'Tres nichos'),
                                     (212, 341, morado, 'Cajuelas inferiores')):
        dibujo.line(salida, y, 391, y, color, 3)
        dibujo.dot(391, y, 5, color)
        dibujo.text(536, y+7, texto, 23, color, w=256)


def _emisiones(dibujo):
    _banda(dibujo, 'Puentes de Fe · Registro de febrero de 2026',
           '43 ediciones de 5 minutos suman 215 minutos.')
    for indice in range(43):
        x, y = 58 + 42*(indice%10), 89 + 33*(indice//10)
        dibujo.box(x-15, y-12, 30, 24, verde if indice >= 40 else azul, 6)
    dibujo.text(558, 99, 'Cada marca', 22)
    dibujo.text(558, 132, 'es una edición', 22)
    dibujo.text(558, 181, '40 × 5 = 200', 26, azul)
    dibujo.text(558, 217, '3 × 5 = 15', 26, verde)


_figuras = {'03': _recorrido, '07': _umbral, '10': _quinquenio, '12': _arco,
            '16': _bienes, '19': _altar, '34': _emisiones}

_tablas = {
    '02': ('La radio escolar de Iquitos · Guion ficticio', 'Las convicciones de la cronista pueden quedar en reserva.',
           ('Frase', 'Qué expresa'),
           ('El recorrido llegó a la plaza', 'Hecho verificable'),
           ('Fue fácil seguir la ruta', 'Valoración'),
           ('La cronista es devota', 'Atribución sin sustento')),
    '04': ('La Convención sobre los Derechos del Niño', 'Orientar exige atender al desarrollo de las capacidades.',
           ('Artículo', 'Qué protege', 'Cómo aplicarlo'),
           ('12', 'La opinión', 'Tomarla en cuenta'),
           ('14', 'La conciencia', 'Orientar con respeto')),
    '08': ('Antes de atribuir una declaración', 'La representación requiere un encargo para el tema.',
           ('Quién habla', 'Alcance de sus palabras'),
           ('Una visitante', 'Su experiencia personal'),
           ('Una vocera del archivo', 'El tema encomendado'),
           ('Una entidad en su boletín', 'Su posición institucional')),
    '13': ('El Señor del Mar · Memoria del Callao', 'La conmemoración de mayo se incorporó en 1940.',
           ('Fecha del recorrido', 'Desastre recordado'),
           ('28 de octubre', 'Terremoto y tsunami de 1746'),
           ('24 de mayo', 'Terremoto y tsunami de 1940')),
    '17': ('Ubicación y acción patrimonial en 2026', 'Orurillo está en Puno. El equipo llegó de Cusco.',
           ('Templo', 'Región', 'Acción'),
           ('Santa Ana de Aucará', 'Ayacucho', 'Declaratoria'),
           ('Orurillo', 'Puno', 'Restauración')),
    '22': ('Dos maneras de representar la agricultura', 'La forma de expresar el agradecimiento varía.',
           ('Localidad', 'Expresión', 'Fiesta'),
           ('Urinsaya', 'Ronda agrícola', 'San Sebastián'),
           ('Moche', 'Arcos con frutas', 'San Isidro Labrador')),
    '24': ('Mochumí · Dos versiones de un origen', 'La tradición oral conserva ambas explicaciones.',
           ('Protagonista', 'Posible origen de la danza'),
           ('Un viajero peruano', 'Aprendió en Inglaterra'),
           ('Una familia inglesa', 'Su visita inspiró la danza')),
    '28': ('El huito y una práctica ceremonial Yine', '«Podría» comunica que se propone una hipótesis.',
           ('Afirmación', 'Tipo de información'),
           ('Uso ceremonial del tinte', 'Práctica documentada'),
           ('Vínculo posible con un relato', 'Hipótesis de Smith'),
           ('Una sola causa para todo', 'Falta evidencia')),
    '30': ('Comparar los criterios de dos tradiciones', 'La cantidad de categorías no determina su valor.',
           ('Pueblo', 'Organización en el relato'),
           ('Cashinahua', 'Visible e invisible'),
           ('Shiwilu', 'Tres ámbitos del mundo')),
    '32': ('¿Quién sostiene cada afirmación?', 'La colaboración puede respetar convicciones distintas.',
           ('Fuente', 'Qué comunica'),
           ('Concilio de 1965', 'Aprecio hacia los musulmanes'),
           ('Firma conjunta de 2019', 'Libertad de credo'),
           ('Nota del Perú de 2023', 'Participación en una reunión')),
    '33': ('Concilio Nacional Evangélico del Perú', 'La participación en una mesa se distingue de la afiliación.',
           ('Año', 'Hecho'),
           ('1916', 'Comité de cooperación'),
           ('1940', 'Fundación del CONEP'),
           ('2023', 'Encuentro interreligioso')),
    '35': ('Mujeres y jóvenes en la mesa de diálogo', 'Para saber qué cambió se necesita un seguimiento.',
           ('Pregunta', 'Qué sabemos'),
           ('¿Quiénes participaron?', 'El MIMP y redes del Consejo'),
           ('¿Para qué se reunieron?', 'Prevención y buen trato'),
           ('¿Qué resultados hubo?', 'Falta información posterior')),
}


_carteles = {
    '01': ('Una guía disponible para cada visitante', 'La guía se entrega también a quien decide abstenerse.',
           ('🎫', 'Entrada', 'Acceso a la muestra'),
           ('📖', 'Guía', 'Material común'),
           ('🕊️', 'Oración', 'Invitación libre')),
    '05': ('Dos fórmulas para asumir un encargo', 'La responsabilidad se verifica por el cumplimiento.',
           ('📜', 'Juramento', 'Según las convicciones'),
           ('💬', 'Promesa', 'Alternativa prevista en la ley')),
    '06': ('Un convenio para proteger el patrimonio', 'El artículo 50 permite la colaboración con autonomía.',
           ('🏛️', 'Estado', 'Protección del patrimonio'),
           ('⛪', 'Iglesia', 'Custodia de bienes'),
           ('📚', 'Tarea común', 'Inventario e investigación')),
    '09': ('Corpus Christi en el Cusco', 'Una cofradía puede acompañar una imagen parroquial.',
           ('⛪', 'Sentido católico', 'Celebración de la Eucaristía'),
           ('👣', 'Expresión cusqueña', 'Procesión de imágenes')),
    '11': ('Dos imágenes del Señor de la Soledad', 'Huaraz · La función de la imagen aclara su ubicación.',
           ('⛪', 'Imagen principal', 'Permanece en el altar'),
           ('👣', 'Imagen procesional', 'Recorre las calles')),
    '14': ('¿Qué hacen los jueces de aguas de Corongo?', 'Áncash · Un cargo voluntario que dura un año.',
           ('💧', 'Riego', 'Distribuir el agua'),
           ('🤝', 'Faena', 'Mantener los canales'),
           ('🎊', 'Fiesta', 'Fiesta de San Pedro')),
    '15': ('Dos formas de conservar la memoria en Locumba', 'La instalación de la talla se documenta en 1729.',
           ('🖼️', 'Patrimonio mueble', 'La escultura del templo'),
           ('👥', 'Patrimonio inmaterial', 'La fiesta de septiembre')),
    '18': ('Cani Cruz · Dos notas de Cultura de 2026', 'La entrega final requiere una confirmación posterior.',
           ('📋', '9 de noviembre', 'Proyecto de restauración'),
           ('📐', '7 de diciembre', 'Inicio de acciones previas')),
    '20': ('Una tradición con variantes regionales', 'El festival anunciado en Lima reúne diversas procedencias.',
           ('🍞', 'Preparación', 'Dulce o salada'),
           ('🕊️', 'Figura', 'Paloma o llama'),
           ('🏠', 'Memoria', 'Vínculos familiares')),
    '21': ('Mercedes Achachi · Vilquechico, Puno', 'El personaje de una sátira se entiende en su contexto.',
           ('🎭', 'Humor', 'Autoridades coloniales'),
           ('🌱', 'Territorio', 'Homenaje a la tierra'),
           ('⛪', 'Devoción', 'Virgen de las Mercedes')),
    '23': ('Dos fiestas peruanas en honor a San Pedro', 'El trabajo y la memoria local aportan rasgos propios.',
           ('⚓', 'Chimbote · Áncash', 'Devoción de los pescadores'),
           ('🎻', 'Chilcayoc · Ayacucho', 'Toril con arpa y violín')),
    '25': ('Tres fuentes sobre el territorio Ese Eja', 'La narración de origen menciona la cabecera del Tambopata.',
           ('🗺️', 'Mapa', 'Ubicación de un río'),
           ('🧵', 'Memoria oral', 'Soga de algodón'),
           ('🌴', 'Estudio', 'Usos de las palmeras')),
    '26': ('Una forma Shiwilu de comprender el mundo', 'El esquema presenta asociaciones sin medir distancias.',
           ('💧', 'Agua', 'Entorno acuático'),
           ('🌿', 'Tierra', 'Personas y animales'),
           ('⭐', 'Estrellas', 'Asociadas a los espíritus')),
    '27': ('La greda en la tradición kichwa lamista', 'La reciprocidad implica corresponder a lo recibido.',
           ('🏺', 'Uso del material', 'Arcilla para la cerámica'),
           ('🌳', 'Dimensión espiritual', 'La guardiana de la greda')),
    '29': ('La escucha en una narración kakataibo', 'El relato muestra el valor de transmitir lo aprendido.',
           ('☀️', 'Bari', 'Comunica saberes'),
           ('👂', 'Escucha', 'Atención a los antepasados'),
           ('💬', 'Continuidad', 'Aprendizaje compartido')),
    '31': ('Fuentes para conocer y respetar al otro', 'El concilio católico rechaza el antisemitismo.',
           ('🏠', 'Beit Jabad', 'Sus servicios en el Perú'),
           ('📖', 'Concilio', 'Conocimiento mutuo'),
           ('⚖️', 'Constitución', 'Igualdad ante la ley')),
    '36': ('Una mesa de diálogo con libertad de conciencia', 'Un acuerdo sobre el formato puede reunir distintas voces.',
           ('👂', 'Escuchar', 'Conocer el motivo'),
           ('💬', 'Reformular', 'Verificar el sentido'),
           ('📝', 'Acordar', 'Registrar el alcance')),
}


def dialogo_uno(clave):
    """Devuelve el esquema de la ficha como un gráfico vectorial."""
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
