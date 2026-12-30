"""Esquemas de interpretación histórica de los Andes para primero de secundaria.

Las fechas se ubican a escala en las franjas y rectas numéricas. Las demás
ilustraciones son reconstrucciones conceptuales, no planos de excavaciones.
"""

from math import pi, cos as coseno, sin as seno
from figures import SVG, ink as tinta, gray as gris, white as blanco, B as fondos, drawicon as icono

azul, verde, morado, rojo, ocre = "#2261ad", "#087b69", "#704bb1", "#b03e24", "#8d5416"
adobe, tierra, arena, negro = "#c98448", "#98522c", "#f4d5af", "#443b38"
celeste, menta, lila, coral, crema = fondos
colores = (azul, verde, morado, rojo, ocre)
rejilla = "#cad9e4"


def _cartelas(lienzo, datos, pie, secuencia=False):
    for j, (simbolo, nombre, detalle) in enumerate(datos):
        x = 135 + j * 225
        lienzo.box(x - 95, 26, 190, 210, fondos[j], 17)
        if simbolo[0].isascii():
            lienzo.text(x, 94, simbolo, 29, colores[j], True, 171)
        else:
            assert icono(lienzo, x, 79, simbolo, 77)
        lienzo.text(x, 150, nombre, 22, colores[j], True, 171)
        lienzo.lines(x, 195, detalle, 169, 61, 19, tinta, False, 3)
        if j and secuencia:
            lienzo.arrow(x - 124, 125, x - 100, 125, gris, 4)
    lienzo.cap(pie)


def _franjas(lienzo, filas, marcas, titulo, pie):
    lienzo.text(360, 39, titulo, 22)

    def posicion(anio):
        return 179 + 451 * (anio - marcas[0]) / (marcas[-1] - marcas[0])

    for marca in marcas:
        x = posicion(marca)
        lienzo.line(x, 64, x, 201, rejilla, 1.8)
        lienzo.text(x, 233, marca, 18, gris)
    for j, (nombre, inicio, fin) in enumerate(filas):
        y = 92 + j * 80
        c = colores[j]
        lienzo.text(155, y + 7, nombre, 20, c, True, 123, "end")
        lienzo.line(posicion(inicio), y, posicion(fin), y, c, 12)
        for anio in (inicio, fin):
            x = posicion(anio)
            lienzo.dot(x, y, 10, c)
            lienzo.dot(x, y, 4, blanco)
            lienzo.text(x, y - 16, anio, 19, c)
    lienzo.cap(pie)


def _tramo(lienzo, antes, despues, titulo, pie):
    lienzo.text(360, 41, titulo, 22)
    lienzo.line(91, 126, 629, 126, gris, 4)
    for j in range(5):
        x = 91 + j * 134.5
        lienzo.line(x, 119, x, 133, gris, 3)
    for x, rotulo, color in ((91, antes, azul), (629, despues, verde)):
        lienzo.dot(x, 126, 11, color)
        lienzo.text(x, 97, rotulo, 22, color, True, 130)
    lienzo.arrow(278, 192, 442, 192, morado, 4)
    lienzo.text(194, 199, "Antes", 21, morado)
    lienzo.text(526, 199, "Después", 21, morado)
    lienzo.cap(pie)


def _fases(lienzo, primera, segunda, tercera, pie):
    lienzo.line(121, 117, 599, 117, gris, 5)
    for j, (marca, descripcion) in enumerate((primera, segunda, tercera)):
        x = 126 + 234 * j
        lienzo.box(x - 100, 30, 200, 61, fondos[j], 10)
        lienzo.text(x, 69, marca, 24, colores[j], True, 182)
        lienzo.dot(x, 117, 14, colores[j])
        lienzo.lines(x, 184, descripcion, 200, 92, 21, tinta, True, 3)
    lienzo.cap(pie)


def _perfil(lienzo, niveles, pie, cronologia=True):
    for j, (nombre, detalle) in enumerate(niveles):
        y = 24 + 72 * j
        fondo, tono = ((crema, ocre), (coral, rojo), (lila, morado))[j]
        lienzo.box(103, y, 261, 65, fondo, 7, tono, 1.8)
        lienzo.text(234, y + 40, nombre, 23, tono, True, 242)
        lienzo.lines(529, y + 32, detalle, 289, 56, 20, tinta, True, 2)
    if cronologia:
        lienzo.arrow(66, 219, 66, 40, gris)
    lienzo.cap(pie)


def _vasija(lienzo, x, y, tono, ancho=58):
    lienzo.oval(x, y, ancho, 45, tono)
    lienzo.box(x - 17, y - 63, 34, 36, tono, 3)
    lienzo.box(x - 23, y - 67, 46, 9, tierra, 4)
    lienzo.line(x - ancho * 0.69, y + 4, x + ancho * 0.69, y + 4, blanco, 5)
    lienzo.line(x - ancho * 0.62, y + 13, x + ancho * 0.62, y + 13, blanco, 3)


def _cuenco(lienzo, x, y, color, patron=False):
    lienzo.path(
        f"M{x-74} {y} H{x+74} Q{x+61} {y+52} {x} {y+52} Q{x-61} {y+52} {x-74} {y}Z", color, tierra, 3
    )
    lienzo.oval(x, y, 74, 13, tierra)
    if patron:
        lienzo.path(f"M{x-50} {y+20} l 14 13 14 -13 14 13 14 -13 14 13 14 -13 14 13", "none", blanco, 5)


def _piedras(lienzo, x, y, radio, cantidad):
    for j in range(cantidad):
        angulo = 2 * pi * j / cantidad
        lienzo.dot(
            x + coseno(angulo) * radio, y + seno(angulo) * radio, radio * 0.125, adobe, tierra, 1.8
        )


def _conjunto(lienzo, x, y, columnas, filas, separacion=3):
    for j in range(filas):
        for k in range(columnas):
            xx, yy = x + 51 * k, y + 41 * j
            lienzo.box(xx, yy, 51 - separacion, 41 - separacion, crema, 2, tierra, 3)
            lienzo.line(xx + 16, yy + 41 - separacion, xx + 26, yy + 41 - separacion, blanco, 4)


def _primeros(l, i):
    if i == 1:
        _cartelas(
            l,
            [
                ("1868", "Raimondi", "Impresión de un cerro natural"),
                ("1946", "Bird", "Estudio de cámaras y capas"),
                ("2006 a 2013", "Nuevos estudios", "Ocupaciones previas al montículo"),
            ],
            "Momentos de investigación en Huaca Prieta",
            True,
        )
    elif i == 2:
        l.text(188, 45, "Planta esquemática", 22)
        _piedras(l, 188, 144, 76, 17)
        l.arrow(284, 131, 378, 92, azul, 4)
        l.arrow(284, 154, 378, 193, verde, 4)
        for y, etiqueta, color, fondo in [
            (89, "¿Uso doméstico?", azul, celeste),
            (194, "¿Más de un uso?", verde, menta),
        ]:
            l.box(393, y - 33, 258, 66, fondo)
            l.text(522, y + 8, etiqueta, 23, color)
        l.cap("Una forma permite varias hipótesis")
    elif i == 3:
        _cartelas(
            l,
            [
                ("🐚", "Conchas", "Recolección de moluscos"),
                ("🐟", "Peces", "Recursos marinos diversos"),
                ("🦀", "Cangrejos", "Más de un tipo de alimento"),
            ],
            "Indicios de subsistencia en la costa de Tacna",
        )
    elif i == 4:
        _franjas(
            l,
            [("Sitio A", 6200, 5800), ("Sitio B", 5600, 5200)],
            [6200, 6000, 5800, 5600, 5400, 5200],
            "Dos depósitos de práctica · Años a. C.",
            "Misma etiqueta de capa, distintas fechas",
        )
    elif i == 5:
        _franjas(
            l,
            [("Ocupación", 7800, 4700), ("Humedad", 6500, 5000)],
            [8000, 7000, 6000, 5000, 4000],
            "Paloma · Años antes del presente (AP)",
            "La franja inferior indica mayor humedad",
        )
    elif i == 6:
        l.text(360, 44, "Paredones · Fechas aproximadas en años a. C.", 23)
        l.line(97, 155, 623, 155, gris, 4)
        for j in range(5):
            x = 97 + 131.5 * j
            l.line(x, 147, x, 165, gris, 3)
            l.text(x, 202, 8500 - 1000 * j, 21)
        for x, simbolo, nombre, color in [(97, "🌶️", "Ají", rojo), (623, "🌽", "Maíz", verde)]:
            icono(l, x, 98, simbolo, 65)
            l.text(x + (88 if x < 300 else -88), 104, nombre, 23, color)
            l.dot(x, 155, 11, color)
        l.cap("Registros de consumo en el sector")
    elif i == 7:
        l.text(360, 44, "Dos mates del contexto 903", 23)
        _cuenco(l, 160, 99, arena)
        _cuenco(l, 352, 99, adobe)
        l.text(251, 203, "Lugar de hallazgo documentado", 21, azul)
        l.box(457, 69, 218, 149, lila, 14)
        l.text(566, 107, "¿Dónde se", 21, morado)
        l.text(566, 136, "fabricaron?", 21, morado)
        l.text(566, 184, "Pregunta abierta", 20, morado)
        l.cap("Contornos ilustrativos de recipientes")
    elif i == 8:
        for j, (x, y, ancho, alto, etiqueta) in enumerate(
            [
                (52, 28, 615, 211, "Valle de Supe"),
                (133, 86, 450, 137, "Caral · Sector residencial A"),
                (217, 146, 282, 61, "Recinto 6"),
            ]
        ):
            l.box(x, y, ancho, alto, fondos[j], 13, colores[j], 2)
            l.text(360, y + 38, etiqueta, 22, colores[j])
        l.cap("Tres escalas de una investigación")
    elif i == 9:
        _cartelas(
            l,
            [
                ("🌱", "En Supe", "Algodón nativo de colores"),
                ("📜", "Restricciones", "Dificultades para su continuidad"),
                ("🧵", "En 2026", "Recuperación de saberes textiles"),
            ],
            "Permanencias y cambios en una tradición",
            True,
        )
    elif i == 10:
        _cartelas(
            l,
            [
                ("👐", "Relieves", "Evidencia de Kotosh-Mito"),
                ("2002", "Inicio", "Procedimiento de protección legal"),
                ("2024", "Registro", "Inscripción a nombre del Estado"),
            ],
            "El monumento y su historia legal",
        )
    elif i == 11:
        _perfil(
            l,
            [
                ("Tercer edificio", "Obra de dimensiones monumentales"),
                ("Segundo edificio", "Dos fases de construcción"),
                ("Primer edificio", "Ampliaciones y plazas circulares hundidas"),
            ],
            "Orden de las obras en Sechín Bajo",
        )
    elif i == 12:
        _cuenco(l, 190, 104, arena)
        _vasija(l, 523, 118, adobe, 71)
        for x, nombre, detalle in (
            (190, "Mate", "Calabaza en Huaca Prieta"),
            (523, "Vasija", "Arcilla cocida en Queneto"),
        ):
            l.text(x, 201, nombre, 23, ocre)
            l.text(x, 231, detalle, 20)
        l.cap("Materia prima y forma · Esquemas")


def _formativo(l, i):
    if i == 13:
        for x, c, f, titulo, codigo in [
            (192, azul, celeste, "Escultura de felino", "ML301346"),
            (523, morado, lila, "Estela con rasgos mixtos", "ML300025"),
        ]:
            l.box(x - 154, 26, 308, 210, f, 10)
            l.text(x, 61, codigo, 22, c)
            l.text(x, 214, titulo, 22, c, True, 280)
        icono(l, 192, 131, "🐆", 99)
        for j, simbolo in enumerate(("🐦", "🐆", "🐍")):
            icono(l, 433 + 90 * j, 131, simbolo, 76)
        l.cap("Pacopampa · Motivos de dos esculturas")
    elif i == 14:
        l.text(192, 43, "Planta", 23)
        l.text(523, 43, "Corte", 23)
        l.box(164, 63, 56, 168, menta, 1, verde, 3)
        l.box(58, 118, 268, 56, celeste, 1, azul, 3)
        l.text(192, 156, "?", 28, azul)
        l.box(379, 63, 288, 167, arena, 4)
        l.box(385, 76, 276, 47, celeste, 2, azul, 3)
        l.box(491, 168, 64, 47, menta, 2, verde, 3)
        l.line(422, 123, 422, 215, negro, 3)
        for y in (123, 215):
            l.line(411, y, 433, y, negro, 3)
        l.text(457, 183, "4 m", 19, negro)
        l.cap("Caso ficticio · Dos pasajes a distinta altura")
    elif i == 15:
        for rx, ry, c in [
            (145, 101, tierra),
            (132, 88, adobe),
            (113, 72, arena),
            (93, 61, ocre),
            (79, 49, crema),
        ]:
            l.oval(211, 132, rx, ry, c)
        for x in (181, 241):
            l.oval(x, 132, 18, 21, rojo)
        for inicio, alto, y, etiqueta in [
            (294, 60, 60, "Manto exterior"),
            (310, 104, 115, "Otras envolturas"),
            (241, 132, 201, "Objetos asociados"),
        ]:
            l.line(inicio, alto, 427, y, negro, 3)
            l.dot(inicio, alto, 5, blanco, negro, 2)
            l.text(551, y + 8, etiqueta, 21, tinta, True, 222)
        l.cap("Fardo · Modelo de capas y asociaciones")
    elif i == 16:
        _cartelas(
            l,
            [
                ("🪨", "Granito", "Material de algunas estelas"),
                ("🦙", "Zoomorfo", "Motivo con rasgos de animal"),
                ("👤", "Antropomorfo", "Motivo con rasgos humanos"),
            ],
            "Pukara · ¿Qué clasifica cada término?",
        )
    elif i == 17:
        for j, (lugar, y) in enumerate([("Kotosh · Huánuco", 53), ("Tarma", 131), ("Chanchamayo", 209)]):
            for k in range(10):
                x = 256 + 17 * k
                l.line(
                    x, 131 + (y - 131) * k / 10, x + 9, 131 + (y - 131) * (k + 0.55) / 10, colores[j], 3
                )
            l.box(425, y - 27, 244, 54, fondos[j], 9)
            l.text(547, y + 7, lugar, 21, colores[j])
        l.box(42, 81, 211, 100, crema, 15)
        l.text(147, 123, "San Blas", 25, ocre)
        l.text(147, 155, "Salinas de Junín", 20, ocre)
        l.cap("Conexiones posibles · Sin trazar rutas")
    elif i == 18:
        l.text(360, 43, "Las trece torres de Chankillo", 23)
        l.path("M44 175 Q360 105 676 175 V223 H44Z", arena)
        for j in range(13):
            x = 71 + 48 * j
            y = 139 + 31 * ((j - 6) / 6) ** 2
            l.box(x - 17, y - 44, 34, 49, adobe, 2, tierra, 2)
            l.text(x, 209, j + 1, 18, negro)
        icono(l, 545, 76, "☀️", 61)
        l.cap("Esquema · Uso hacia 250 a 200 a. C.")
    elif i == 19:
        _cartelas(
            l,
            [
                ("⛰️", "Cerro Lechuza", "Pisco · Rasgos Paracas"),
                ("🏜️", "Cerro Pico", "Valle de Ica · Rasgos Paracas"),
                ("🐦", "Nasca y Palpa", "Tradición con varios periodos"),
            ],
            "Geoglifos en distintos paisajes de Ica",
        )
    elif i == 20:
        l.box(168, 65, 222, 160, crema, 6, tierra, 4)
        l.text(278, 153, "Plaza", 25, ocre)
        l.text(278, 44, "Reunión", 22, ocre)
        for y in (89, 143, 197):
            icono(l, 73, y, "👤", 39)
            l.arrow(101, y, 152, y, azul, 4)
        _conjunto(l, 485, 110, 3, 1)
        l.text(557, 84, "Recintos", 22)
        l.text(557, 191, "¿Residencia?", 21, azul)
        l.cap("Plano de práctica · Dos formas de ocupar")
    elif i == 21:
        _cartelas(
            l,
            [
                ("📷", "Cantalloc", "Aberturas de acceso en la foto"),
                ("💧", "Ocongalla", "Agua en canales abiertos"),
                ("📍", "Achaco", "Delimitación del patrimonio"),
            ],
            "Tres lugares en el entorno de Nasca",
        )
    elif i == 22:
        for j in range(5):
            for k in range(11):
                l.box(44 + 33 * k, 49 + j * 33, 30, 30, (verde if k < 8 else azul), 4)
        for y, tono, fondo, numero, etapa in [
            (83, verde, menta, 40, "Área inicial"),
            (179, azul, celeste, 15, "Ampliación"),
        ]:
            l.box(438, y - 42, 228, 84, fondo, 11)
            l.text(552, y - 7, etapa, 20, tono)
            l.text(552, y + 25, str(numero) + " ha", 25, tono)
        l.cap("Ejemplo de riego · Cada cuadrado vale 1 ha")
    elif i == 23:
        l.path("M45 130 H308 V200 H675 V230 H45Z", arena, tierra, 4)
        l.text(175, 165, "Plaza alta", 22, ocre)
        l.text(168, 77, "¿Origen?", 23, azul)
        l.arrow(238, 77, 417, 165, azul, 4)
        for j in range(8):
            l.dot(439 + 21 * j, 190 - 15 * (j % 2), 9, tierra)
        l.text(520, 115, "Acumulación", 22, ocre)
        l.text(520, 142, "sobre un piso", 20)
        l.cap("Pucllana · Hipótesis de traslado")
    elif i == 24:
        _fases(
            l,
            ("Intermedio Temprano", "Materiales Lima Medio"),
            ("Horizonte Medio", "Cambios y abandono"),
            ("Intermedio Tardío", "Reutilización funeraria"),
            "Huaca 20 · Secuencia de ocupación",
        )


def _mochicas_wari(l, i):
    if i == 25:
        for j, (x, c, f, titulo, nombre) in enumerate(
            [
                (188, azul, celeste, "Sitio completo", "Estación general"),
                (532, verde, menta, "Sector de un muro", "Medición local"),
            ]
        ):
            l.box(x - 149, 24, 298, 171, f, 10, c, 2)
            l.text(x, 58, titulo, 22, c)
            if not j:
                _conjunto(l, x - 99, 78, 4, 2)
                l.box(x + 53, 119, 49, 39, menta, 2, verde, 4)
            else:
                for z in range(4):
                    l.path(f"M{x-119+60*z} 163 l30 -76 30 76Z", adobe, tierra, 2)
                l.line(x - 120, 105, x + 120, 105, rojo, 6)
                l.dot(x, 124, 12, blanco, verde, 4)
            l.text(x, 233, nombre, 21, c)
        l.cap("Temperatura y humedad en dos escalas")
    elif i == 26:
        _cartelas(
            l,
            [
                ("1987", "Huaca Rajada", "Hallazgo del Señor de Sipán"),
                ("2009", "Museo de sitio", "Inauguración del museo local"),
                ("14, 15 y 16", "Tumbas", "Contextos destacados en ese museo"),
            ],
            "En Sipán · Dos fechas y tres identificadores",
        )
    elif i == 27:
        _cartelas(
            l,
            [
                ("🏛️", "Cao Viejo", "Contexto del hallazgo"),
                ("🏺", "Ajuar", "Evidencia para estudiar el rango"),
                ("🖼️", "Reconstrucción", "Propuesta contemporánea"),
            ],
            "Señora de Cao · Los alcances de cada fuente",
        )
    elif i == 28:
        _perfil(
            l,
            [
                ("Colmillos de felino", "Mundo de arriba"),
                ("Tocado", "Mundo terrenal"),
                ("Rostro mortuorio", "Mundo de abajo"),
            ],
            "Botellas retrato · Lectura del Museo Larco",
            cronologia=False,
        )
    elif i == 29:
        l.path("M152 139 C75 16 330 16 253 139", "none", tierra, 21)
        l.box(190, 30, 25, 23, tierra, 1)
        l.box(181, 22, 43, 10, adobe, 3)
        l.oval(203, 170, 103, 65, adobe)
        l.line(140, 168, 266, 168, blanco, 6)
        l.line(140, 181, 266, 181, blanco, 3)
        for y, x, etiqueta in [
            (29, 224, "Pico y borde"),
            (88, 269, "Asa estribo"),
            (184, 307, "Cuerpo de la botella"),
        ]:
            l.line(x, y, 373, y, gris, 3)
            l.dot(x, y, 5, negro)
            l.text(399, y + 7, etiqueta, 23, azul, True, 280, "start")
        l.cap("Rasgos para comparar en una seriación")
    elif i == 30:
        _franjas(
            l,
            [("Producción A", 550, 750), ("Circulación B", 650, 850)],
            [550, 600, 650, 700, 750, 800, 850],
            "Ejemplo ficticio · Años d. C.",
            "Busca los años compartidos por las franjas",
        )
    elif i == 31:
        for j, (x, titulo, letrero) in enumerate(
            [
                (182, "Sector A", "Solo piezas terminadas"),
                (535, "Sector B", "Con moldes y zona de cocción"),
            ]
        ):
            l.box(x - 154, 24, 308, 214, fondos[j], 11)
            l.text(x, 57, titulo, 21, colores[j])
            _vasija(l, x - 50, 140, adobe)
            l.text(x + 67, 143, "× 10", 30, colores[j])
            l.text(x, 219, letrero, 20, tinta, True, 290)
        l.cap("Caso ficticio · Evidencias de producción")
    elif i == 32:
        l.text(193, 47, "Módulos repetidos", 22)
        _conjunto(l, 92, 81, 4, 3)
        l.line(391, 134, 655, 134, azul, 6)
        l.line(510, 46, 510, 211, morado, 6)
        l.path("M510 103 H541 V134", "none", tierra, 4)
        l.text(585, 99, "90°", 25, tierra)
        l.text(572, 196, "Ejes", 21)
        l.cap("Trazado ortogonal · Esquema de práctica")
    elif i == 33:
        _tramo(l, 500, 900, "Apogeo de Tiwanaku · Años d. C.", "Intervalo aproximado del auge regional")
    elif i == 34:
        _cartelas(
            l,
            [
                ("🏔️", "Cerro Baúl", "Centro de filiación wari"),
                ("12 fechas", "Cronología", "Una interacción de unos 200 años"),
                ("🏞️", "Valle del Osmore", "Presencia de Tiwanaku"),
            ],
            "Moquegua · Comunidades e interacción",
        )
    elif i == 35:
        l.box(404, 63, 240, 137, crema, 16, tierra, 2)
        l.text(524, 121, "Pachacamac", 24, ocre)
        l.text(524, 155, "Oráculo", 22, ocre)
        for j, y in enumerate((49, 129, 209)):
            icono(l, 87, y, "👤", 50)
            l.arrow(139, y, 383, 80 + j * 51, colores[j], 4)
        l.text(241, 115, "Peregrinos", 21, azul)
        l.cap("Santuario y peregrinación · Esquema")
    elif i == 36:
        for j, nombre in enumerate(("A", "B")):
            y = 60 + 65 * j
            l.text(85, y + 7, "Sector " + nombre, 21)
            for k in range(15):
                l.dot(170 + 35 * k, y, 13, verde if j or k < 12 else morado)
        for x, rotulo, c in [(112, "Estilo local", verde), (359, "Estilo externo", morado)]:
            l.dot(x, 206, 12, c)
            l.text(x + 24, 214, rotulo, 21, c, True, 255, "start")
        l.cap("Caso de práctica · Un punto por hallazgo")


def _regionales(l, i):
    if i == 37:
        _tramo(l, 750, 1375, "Cultura Sicán · Años d. C.", "Estimación regional de PromPerú")
    elif i == 38:
        _cartelas(
            l,
            [
                ("💬", "Relato", "Tradición de Naylamp"),
                ("🎨", "Recreación", "Cómo el museo narra el arribo"),
                ("🏺", "Bienes", "Cerámica y metales del sitio"),
            ],
            "Chotuna-Chornancap · Tres fuentes",
        )
    elif i == 39:
        l.box(133, 101, 391, 120, crema, 2, tierra, 5)
        for j in range(4):
            x = 133 + j * 98
            l.box(x, 33, 97, 68, arena, 2, tierra, 4)
            l.line(x + 38, 101, x + 59, 101, crema, 6)
            l.text(x + 48, 76, str(j + 1), 23, ocre)
        l.line(133, 148, 133, 175, blanco, 6)
        l.arrow(44, 161, 232, 161, azul, 5)
        l.text(336, 170, "Patio", 24, ocre)
        l.text(613, 66, "Depósitos", 21, tinta, True, 139)
        l.text(613, 98, "1 a 4", 20)
        l.cap("Plano ficticio · Un acceso al patio")
    elif i == 40:
        l.path("M70 70 H201 V214 Q86 213 70 70Z", "#c7cfd8", negro, 3)
        l.path("M201 70 H332 Q316 213 201 214Z", "#e7ae28", negro, 3)
        l.oval(201, 70, 131, 22, negro)
        for y, x, texto in [(111, 124, "Plata y cobre"), (168, 255, "Oro, plata y cobre")]:
            l.line(x, y, 390, y, negro, 3)
            l.dot(x, y, 6, blanco, negro, 2)
            l.text(412, y + 7, texto, 22, tinta, True, 256, "start")
        l.cap("ML100865 · Esquema de las dos aleaciones")
    elif i == 41:
        for j in range(18):
            x, y = 75 + (j % 6) * 52, 53 + (j // 6) * 62
            c = morado if j < 5 else gris
            l.dot(x, y, 10, c)
            l.path(f"M{x-15} {y+35} l7 -20 h16 l7 20 Z", c)
        for y, etiqueta, detalle, c in [
            (65, "5 figurinas", "Con fragmentos de tela", morado),
            (164, "13 figurinas", "Sin tela conservada", gris),
        ]:
            l.text(523, y, etiqueta, 24, c)
            l.text(523, y + 32, detalle, 21, c, True, 287)
        l.cap("18 figurinas · Registro de práctica")
    elif i == 42:
        _cuenco(l, 143, 103, adobe, True)
        l.text(143, 205, "Cuenco", 22, ocre)
        l.arrow(244, 128, 406, 128, morado, 4)
        l.arrow(406, 128, 244, 128, morado, 4)
        l.text(324, 102, "¿Diseño?", 21, morado)
        l.box(447, 75, 201, 103, adobe, 5, tierra, 3)
        for y in (87, 121):
            l.path(
                f"M457 {y} l15 22 15 -22 15 22 15 -22 15 22 15 -22 15 22 15 -22 15 22 15 -22 15 22 15 -22",
                "none",
                blanco,
                5,
            )
        l.text(547, 205, "Tejido", 22, ocre)
        l.cap("Motivos similares en dos soportes · Ejemplo")
    elif i == 43:
        l.box(79, 134, 302, 93, arena, 3, tierra, 3)
        l.box(102, 37, 256, 97, rojo, 3, negro, 3)
        l.line(102, 56, 358, 56, "#eec442", 13)
        l.line(102, 116, 358, 116, "#eec442", 13)
        for x, simbolo in ((155, "🐦"), (229, "🐟"), (303, "🌿")):
            icono(l, x, 85, simbolo, 40)
        l.text(522, 78, "Templo Pintado", 22, rojo)
        l.text(522, 107, "Etapa ychma", 20, rojo)
        l.text(522, 178, "Construcción", 22, ocre)
        l.text(522, 206, "de época Lima", 20, ocre)
        l.cap("Superposición · Colores y motivos ilustrativos")
    elif i == 44:
        _cartelas(
            l,
            [
                ("🏘️", "Curacazgo", "Organización de la población y el territorio"),
                ("👤", "Curaca", "Autoridad local"),
                ("🏛️", "Palacio", "Ejemplo de una etapa posterior"),
            ],
            "Lati · Institución, autoridad y edificio",
        )
    elif i == 45:
        for j, (x, centros) in enumerate(
            ((186, [(125, 94), (247, 94), (186, 163)]), (529, [(476, 85), (576, 151)]))
        ):
            l.box(x - 146, 26, 292, 210, fondos[j], 20)
            for a, b in centros:
                l.dot(a, b, 34, crema, tierra, 6)
                l.line(a - 8, b + 34, a + 8, b + 34, fondos[j], 7)
            l.text(x, 223, "Sitio " + ("A" if j == 0 else "B"), 21, colores[j])
        l.cap("Recintos circulares · Comparación ficticia")
    elif i == 46:
        _cartelas(
            l,
            [
                ("⛰️", "Karajía", "Sarcófagos de forma humana"),
                ("🏛️", "La Petaca", "Mausoleos para entierros"),
                ("📄", "Carajía", "Grafía de la resolución de 2019"),
            ],
            "Amazonas · Dos lugares y un nombre alternativo",
        )
    elif i == 47:
        _cartelas(
            l,
            [
                ("1990", "Valor natural", "Bosques de neblina"),
                ("1992", "Valor cultural", "Gran Pajatén y Los Pinchudos"),
                ("🌳", "Bien mixto", "Valores naturales y culturales"),
            ],
            "Río Abiseo · Fechas del reconocimiento",
            True,
        )
    elif i == 48:
        l.box(40, 175, 640, 39, arena, 1)
        l.path("M110 175 L95 52 H267 L252 175Z", adobe, tierra, 4)
        l.oval(181, 52, 86, 17, tierra)
        for y in (86, 115, 144):
            l.line(108, y, 254, y, tierra, 3)
        l.box(168, 143, 26, 32, negro, 2)
        l.text(182, 238, "Chullpa", 21, ocre)
        l.dot(399, 193, 12, azul)
        l.arrow(466, 134, 409, 178, azul, 4)
        l.text(501, 66, "Ofrenda documentada", 21, azul)
        l.text(501, 96, "en 1971 cerca de la torre", 21, azul)
        l.cap("Sillustani · Esquema sin escala")


def andes7(clave):
    numero = int(clave)
    if not 1 <= numero <= 48:
        raise ValueError("Clave de los Andes fuera de rango")
    lienzo = SVG((numero - 1) // 6 % 5)
    lienzo.box(18, 10, 684, 241, blanco, 16)
    dibujar = (_primeros, _formativo, _mochicas_wari, _regionales)[(numero - 1) // 12]
    dibujar(lienzo, numero)
    return lienzo.out()
