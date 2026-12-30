"""Modelos de vida, ambiente, planeta y clima para primero de secundaria.

Las cantidades de barras y rectas conservan una escala común dentro de cada
eje. Los recorridos y las estructuras cualitativas son esquemas sin escala.
"""

from figures import SVG, ink as tinta, gray as gris, white as blanco
from figures import B as fondos, drawicon as dibujar_icono
from datos_secundaria_uno import _barras
from datos_sexto import _series

azul, verde, morado, rojo, ocre = "#2261ad", "#087b69", "#704bb1", "#b03e24", "#8d5416"
colores = [azul, verde, morado, rojo, ocre]
celeste, menta, lila, coral, crema = fondos
rejilla = "#c2d3e0"


def _cantidad(cifra):
    return str(cifra).replace(".", ",")


def _porciones(l, encabezado, filas, leyenda, total=100):
    l.text(360, 40, encabezado, 21)
    alto = 148 / len(filas)
    for i, (nombre, cantidad) in enumerate(filas):
        y = 52 + (i + 0.5) * alto
        l.text(164, y + 7, nombre, 21, tinta, True, 132, "end")
        l.box(176, y - alto * 0.32, 435, alto * 0.64, crema, 0)
        l.box(176, y - alto * 0.32, 435 * cantidad / total, alto * 0.64, azul, 0)
        l.text(621, y + 7, _cantidad(cantidad), 20, azul, True, 67, "start")
    for x, nombre, color in ((70, leyenda[0], azul), (380, leyenda[1], crema)):
        l.box(x, 214, 25, 20, color, 4, gris, 1)
        l.text(x + 34, 231, nombre, 19, tinta, True, 262, "start")


def _trio(l, filas, pie, flechas=True):
    for i, (icono, nombre, detalle) in enumerate(filas):
        x = 136 + 224 * i
        l.box(x - 94, 25, 188, 210, fondos[i], 17)
        if len(icono) < 4 and not icono.isascii():
            assert dibujar_icono(l, x, 86, icono, 82)
        else:
            l.text(x, 96, icono, 34, colores[i], True, 165)
        l.text(x, 160, nombre, 22, colores[i], True, 171)
        l.lines(x, 198, detalle, 168, 52, 20, tinta, False, 2)
        if i and flechas:
            l.arrow(x - 124, 108, x - 100, 108, gris, 4)
    l.cap(pie)


def _puntos(l, x, y, colores_puntos, radio=13):
    for i, color in enumerate(colores_puntos):
        l.dot(x + i * (2 * radio + 5), y, radio, color)


def _celdas(l, i):
    if i == 1:
        _porciones(
            l,
            "Composición por 100 g comestibles",
            [("Papa nativa", 73.2), ("Quinua", 11.1)],
            ("Agua (g)", "Otros componentes"),
        )
        l.cap("La misma masa, distinta cantidad de agua")
    elif i == 2:
        for x, n in ((202, 12), (518, 3)):
            l.box(x - 143, 28, 286, 159, celeste, 13, azul, 2)
            for j in range(n):
                xx, yy = x - 93 + 62 * (j % 4), 60 + 48 * (j // 4)
                l.dot(xx, yy, 21, azul)
                l.text(xx, yy + 6, "K+", 19, blanco)
            l.text(x, 222, f"{n} símbolos de potasio", 22)
        l.cap("Dos espacios del mismo volumen")
    elif i == 3:
        l.text(182, 47, "Almidón", 24, morado)
        l.text(519, 47, "Celulosa", 24, verde)
        for j in range(3):
            _puntos(l, 418, 89 + j * 43, [verde] * 7, 14)
        _puntos(l, 67, 153, [morado] * 8)
        for j in range(3):
            l.dot(129 + 24 * j, 122 - 23 * j, 13, morado)
        _puntos(l, 233, 114, [morado] * 3)
        l.line(221, 138, 232, 128, morado, 5)
        l.text(182, 222, "Cadena ramificada", 21)
        l.text(519, 222, "Cadenas alineadas", 21)
        l.cap("Cada círculo representa una glucosa")
    elif i == 4:
        l.box(48, 22, 374, 214, celeste)
        l.box(48, 79, 374, 100, crema, 0)
        for x in range(70, 417, 34):
            for y, sentido in ((76, 1), (182, -1)):
                for signo in (-1, 1):
                    l.line(x + signo * 5, y, x + signo * 7, y + sentido * 45, ocre, 5)
                l.dot(x, y, 13, azul)
        l.text(235, 48, "Agua exterior", 20, azul)
        l.text(235, 224, "Agua interior", 20, azul)
        for y, nombre, color in ((76, "Cabezas", azul), (130, "Colas", ocre), (182, "Cabezas", azul)):
            l.line(422, y, 487, y, color, 3)
            l.text(499, y + 8, nombre, 22, color, True, 157, "start")
        l.cap("Fosfolípidos en una bicapa")
    elif i == 5:
        for x, paleta, orden in (
            (195, [azul, verde, rojo], "Verde al centro"),
            (525, [azul, rojo, verde], "Verde al final"),
        ):
            l.line(x - 84, 107, x + 84, 107, gris, 8)
            for j, color in enumerate(paleta):
                l.dot(x + (j - 1) * 83, 107, 35, color)
                l.text(x + (j - 1) * 83, 116, {azul: "A", verde: "V", rojo: "R"}[color], 25, blanco)
            l.text(x, 199, orden, 23)
        l.cap("Mismas unidades, secuencias distintas")
    elif i == 6:
        l.text(360, 39, "Perfil de energía en unidades del modelo", 21)
        for indice, valor in enumerate((8, 5)):
            x = 86 + 325 * indice
            y = 219 - valor * 18
            color = [azul, verde][indice]
            l.line(x, 183, x + 234, 183, rejilla, 2)
            l.path(
                f"M{x} 183 C{x+66} 183 {x+55} {y} {x+115} {y} S{x+172} 201 {x+234} 201", "none", color, 5
            )
            l.text(x - 15, 189, 2, 20, tinta)
            l.text(x + 115, y - 8, valor, 20, color)
            l.text(x + 250, 208, 1, 20, tinta)
            l.text(x + 115, 232, ["Sin enzima", "Con enzima"][indice], 20, color)
        l.cap("La barrera se mide desde el nivel inicial")
    elif i == 7:
        _trio(
            l,
            [
                ("🧬", "ADN", "Gen del núcleo"),
                ("📄", "ARN", "Mensaje para el ribosoma"),
                ("🧶", "Proteína", "Cadena que se pliega"),
            ],
            "Información para producir una proteína",
        )
    elif i == 8:
        l.box(47, 32, 302, 198, celeste)
        l.box(371, 32, 302, 198, menta)
        l.text(198, 67, "Exterior", 23, azul)
        l.text(522, 67, "Interior", 23, verde)
        l.box(351, 32, 18, 198, morado, 3)
        l.arrow(115, 128, 605, 128, azul)
        l.text(203, 110, "Entran 18", 21, azul)
        l.arrow(605, 197, 115, 197, verde)
        l.text(510, 180, "Salen 11", 21, verde)
        l.cap("Cruces de una molécula en un minuto")
    elif i == 9:
        for x, nombre in ((198, "A"), (521, "B")):
            l.box(x - 142, 131, 284, 61, celeste)
            l.box(x - 142, 123, 284, 14, verde, 1)
            l.box(x - 48, 87, 96, 80, morado)
            l.dot(x, 45, 17, ocre)
            if nombre == "A":
                l.dot(x, 87, 23, blanco)
            else:
                l.path(f"M{x-25} 85 L{x+25} 85 L{x} 112 Z", blanco)
            l.text(x, 225, "Receptor " + nombre, 22, tinta)
        l.cap("La misma señal llega a dos receptores")
    elif i == 10:
        l.box(40, 92, 183, 77, crema)
        l.text(131, 139, "ADP + fosfato", 21, ocre)
        l.box(498, 92, 178, 77, menta)
        l.text(587, 139, "ATP", 26, verde)
        l.text(360, 56, "Regeneración con aporte de energía", 22, azul)
        l.arrow(229, 102, 491, 102, azul)
        l.arrow(491, 159, 229, 159, verde)
        l.text(360, 216, "Transformación que permite trabajo celular", 22, verde)
        l.cap("El ATP se utiliza y se vuelve a formar")
    elif i == 11:
        for x, y, rotulo, copias in (
            (133, 112, "Original", 1),
            (353, 112, "Duplicado", 2),
            (584, 65, "", 1),
            (584, 159, "Reparto", 1),
        ):
            l.oval(x, y, 90, 43, celeste)
            for j, color in enumerate(colores[:4]):
                for copia in range(copias):
                    xx = x - 56 + j * 37 + (copia - (copias - 1) / 2) * 11
                    l.line(xx, y - 18, xx, y + 18, color, 8)
            if rotulo:
                l.text(x, 232, rotulo, 21)
        l.arrow(228, 112, 257, 112)
        l.arrow(448, 104, 490, 72)
        l.arrow(448, 120, 490, 155)
        l.cap("Un cromosoma de cada color por núcleo")
    elif i == 12:
        for j, palabra in enumerate(("Cercanía", "Extensiones", "Incorporación")):
            x = 133 + 226 * j
            if j == 1:
                l.path(
                    "M285 96 C291 24 420 19 448 58 Q358 57 365 109 Q368 154 448 159 C414 205 274 195 285 96Z",
                    menta,
                    verde,
                    4,
                )
            else:
                l.oval(x - 12, 108, 74, 81, verde)
                l.oval(x - 12, 108, 70, 77, menta)
            l.dot(x - 37, 102, 18, morado)
            if j == 2:
                l.dot(x + 20, 106, 29, azul)
                l.dot(x + 20, 106, 25, blanco)
            l.dot(x + [88, 51, 20][j], 106, 15, ocre)
            l.text(x, 227, palabra, 21)
        l.cap("El borde de la célula rodea la partícula")


def _dobles(l, datos, paso, pie, tipo="pares"):
    filas = [fila.split("|") for fila in datos.split("/")]
    _series(l, filas, paso, tipo)
    l.cap(pie)


def _columnas(l, titulo, filas, paso, pie):
    valores = [("", titulo)] + [(texto, str(cifra)) for texto, cifra in filas]
    _barras(l, valores, paso)
    l.cap(pie)


def _flecha_alimento(l, x, y, texto, fondo, ancho=144):
    l.box(x - ancho / 2, y - 29, ancho, 58, fondo, 15)
    l.text(x, y + 7, texto, 21, tinta, True, ancho - 12)


def _formula(lienzo, x, y, formula, color):
    # Cada índice se imprime más bajo y en cuerpo menor aun sin fuentes científicas.
    anchos = {"C": 21, "O": 22, "H": 21, " ": 9}

    def ancho(caracter):
        return anchos.get(caracter, 11 if caracter in "₁₂₆" else 16)

    inicio = x - sum(ancho(signo) for signo in formula) / 2
    for signo in formula:
        indice = signo in "₁₂₆"
        simbolo = {"₁": "1", "₂": "2", "₆": "6"}.get(signo, signo)
        lienzo.text(
            inicio + ancho(signo) / 2, y + 8 + (6 if indice else 0), simbolo, 18 if indice else 28, color
        )
        inicio += ancho(signo)


def _biodiversidad(l, i):
    if i == 13:
        dibujar_icono(l, 348, 49, "☀️", 62)
        l.text(415, 58, "Luz", 22, ocre)
        l.arrow(348, 83, 348, 106, ocre, 4)
        dibujar_icono(l, 348, 161, "🍃", 87)
        for y, entrada, salida in ((118, "6 CO₂", "C₆H₁₂O₆"), (192, "6 H₂O", "6 O₂")):
            _formula(l, 124, y, entrada, azul)
            l.arrow(206, y, 287, y, azul)
            l.arrow(410, y, 487, y, verde)
            _formula(l, 589, y, salida, verde)
        l.cap("Fotosíntesis · Balance simplificado")
    elif i == 14:
        _dobles(
            l,
            "Hora|Fijación|Liberación/Con luz|16|6/A oscuras|0|5",
            4,
            "Dióxido de carbono · Unidades por hora",
        )
    elif i == 15:
        for j, texto in enumerate(("Algas", "Zooplancton", "Pez pequeño", "Pez grande", "Tiburón")):
            x = 94 + j * 133
            _flecha_alimento(l, x, 104, texto, fondos[j], 111)
            if j:
                l.arrow(x - 74, 104, x - 59, 104, gris, 3)
        l.text(360, 193, "El organismo de la izquierda sirve de alimento", 22)
        l.text(360, 220, "al que está a su derecha.", 22)
        l.cap("Una ruta alimentaria marina")
    elif i == 16:
        _columnas(
            l,
            "Energía anual producida en una misma área",
            [("Plantas", 2400), ("Herbívoros", 360), ("Aves", 36)],
            400,
            "Producción por nivel · Modelo en unidades",
        )
    elif i == 17:
        for x, y, nombre, color in (
            (155, 72, "Hoja", menta),
            (492, 72, "Descomponedores", crema),
            (492, 187, "Dióxido de carbono", celeste),
            (155, 187, "Planta", menta),
        ):
            _flecha_alimento(l, x, y, nombre, color, 224)
        for tramo in (
            (274, 72, 373, 72),
            (492, 110, 492, 150),
            (373, 187, 274, 187),
            (155, 150, 155, 110),
        ):
            l.arrow(*tramo, verde, 5)
        l.cap("Un recorrido posible del carbono")
    elif i == 18:
        for x, y, nombre, color in (
            (116, 156, "Fitoplancton", menta),
            (288, 55, "Zooplancton", crema),
            (437, 156, "Anchoveta", celeste),
            (617, 156, "Guanay", lila),
        ):
            _flecha_alimento(l, x, y, nombre, color)
        l.arrow(195, 156, 358, 156, verde, 5)
        l.arrow(152, 120, 214, 68, azul, 5)
        l.arrow(364, 68, 424, 119, azul, 5)
        l.arrow(515, 156, 538, 156, gris, 5)
        l.text(360, 225, "Dos caminos hacia la anchoveta", 22)
        l.cap("Las flechas van del alimento al consumidor")
    elif i == 19:
        l.dot(292, 129, 104, celeste)
        l.dot(428, 129, 104, menta)
        l.path("M360 50 A104 104 0 0 1 360 208 A104 104 0 0 1 360 50Z", lila)
        for x, marca, color, nombre in (
            (253, 4, azul, "Valle A"),
            (360, 2, morado, "Ambos"),
            (465, 4, verde, "Valle B"),
        ):
            l.text(x, 141, marca, 35, color)
            l.text(
                {253: 108, 360: 360, 465: 613}[x],
                {253: 136, 360: 93, 465: 136}[x],
                nombre,
                21,
                color,
                True,
                118 if x != 360 else 57,
            )
        l.cap("Especies exclusivas y compartidas")
    elif i == 20:
        l.path("M48 138 H145 V52 H432 M145 138 V175 H281 V130 H432 M281 175 V213 H432", "none", verde, 6)
        for x, y, letra in ((145, 138, "A"), (281, 175, "B")):
            l.dot(x, y, 21, morado)
            l.text(x, y + 7, letra, 21, blanco)
        for y, nombre, icono in ((52, "Guanay", "🐦"), (130, "Ballena", "🐋"), (213, "Llama", "🦙")):
            l.text(448, y + 7, nombre, 22, tinta, True, 144, "start")
            if y == 52:
                l.path(
                    "M578 52 Q575 41 595 45 L617 54 Q612 26 640 28 L660 32 L640 36 Q632 44 636 59 Q612 83 578 52Z",
                    tinta,
                )
                l.oval(611, 61, 12, 6, blanco)
                l.dot(630, 32, 2, blanco)
            else:
                dibujar_icono(l, 624, y, icono, 57)
        l.cap("Árbol de parentesco sin escala de tiempo")
    elif i == 21:
        for x, nombre, detalle in (
            (191, "Ballena jorobada", "Pulmones y lactancia"),
            (529, "Tiburón ballena", "Pez con branquias"),
        ):
            l.box(x - 157, 27, 314, 207, celeste)
            if x == 191:
                l.path(
                    "M 62 85 Q 83 44 148 51 Q 210 54 279 105 L 310 77 L 304 107 L 307 134 L 275 120 Q 124 153 62 85Z",
                    azul,
                )
                l.path("M 70 95 Q 110 127 204 123 Q 127 151 70 95Z", blanco)
                l.path("M 133 95 Q 155 134 220 146 Q 214 132 163 97 Z", tinta)
                l.path("M 192 65 L 218 59 L 219 75 Z", azul)
                l.dot(102, 85, 5, tinta)
            else:
                l.path(
                    "M 400 87 Q 407 64 503 61 L 534 33 L 543 66 L 623 91 L 657 44 L 648 95 L 653 130 L 623 104 Q 402 141 400 87Z",
                    gris,
                )
                l.path("M 458 99 L 526 140 L 505 103 Z", gris)
                l.dot(420, 84, 4, tinta)
                for j in range(10):
                    l.dot(445 + 17 * j, 80 + 4 * (j % 2), 3, blanco)
                    l.dot(448 + 17 * j, 98 + 4 * (j % 2), 3, blanco)
            l.text(x, 178, nombre, 23, azul)
            l.text(x, 214, detalle, 20)
        l.cap("Dos grupos con silueta hidrodinámica")
    elif i == 22:
        _porciones(
            l,
            "Color del pelaje de 100 individuos simulados",
            [("Inicial", 30), ("Siguiente", 48)],
            ("Oscuros", "Claros"),
        )
        l.cap("Frecuencias en dos generaciones")
    elif i == 23:
        for x, titulo, descripcion, estrecho in (
            (199, "Distribución restringida", "Concentrada en una zona", True),
            (521, "Distribución extensa", "Varios sectores ocupados", False),
        ):
            l.box(x - 144, 26, 288, 132, menta, 9, verde, 2)
            for j in range(8):
                xx = x + (j % 4 - 1.5) * (27 if estrecho else 65)
                yy = 92 + (j // 4 - 0.5) * (28 if estrecho else 73)
                l.dot(xx, yy, 9, morado)
            l.text(x, 194, titulo, 21, tinta, True, 287)
            l.text(x, 224, descripcion, 18, gris, False, 285)
        l.cap("Áreas iguales con ocho registros cada una")
    elif i == 24:
        _dobles(
            l,
            "Grupo|Visitas|Depósitos compatibles/Planta A|12|4/Planta B|8|6",
            2,
            "Polinización en una animación escolar",
        )


def _territorios(l, i):
    if i == 25:
        _trio(
            l,
            [
                ("🗺️", "Mapa SN02", "Santuario de Calipuy"),
                ("🌱", "Puya", "Santuario de Calipuy"),
                ("🦉", "Lechuza", "Reserva de Calipuy"),
            ],
            "Referencias de los documentos de Calipuy",
            False,
        )
    elif i == 26:
        l.text(165, 53, "Río Manu", 22, azul)
        l.text(547, 53, "Alto Madre de Dios", 22, verde)
        l.arrow(165, 73, 347, 131, azul, 10)
        l.arrow(547, 73, 373, 131, verde, 10)
        l.arrow(360, 139, 360, 193, morado, 10)
        l.text(360, 230, "Río Madre de Dios", 23, morado)
        l.cap("Confluencia de dos ríos · Esquema")
    elif i == 27:
        _columnas(
            l,
            "Especies en dos grupos del santuario",
            [("Crustáceos", 34), ("Bivalvos", 24)],
            5,
            "Los Manglares de Tumbes · Sernanp",
        )
    elif i == 28:
        _dobles(
            l,
            "Ruta|Encuentros|Alejamientos/Ruta A|30|6/Ruta B|10|4/Ruta C|20|3",
            5,
            "Registros simulados de observación de aves",
        )
    elif i == 29:
        l.text(360, 39, "Cobertura de árboles (%)", 21)
        for j in range(5):
            y = 207 - 36 * j
            l.line(104, y, 652, y, rejilla, 1.8)
            l.text(91, y + 5, 20 * j, 17, gris, True, 46, "end")
        l.box(383, 63, 269, 54, menta, 0)
        l.line(104, 117, 652, 117, verde, 3)
        l.line(383, 63, 383, 207, verde, 3)
        for j in range(5):
            l.text(113 + 135 * j, 232, str(j + 6) + " sacos", 18)
        for nombre, sacos, porcentaje in [("A", 10, 30), ("B", 9, 60), ("C", 7, 75)]:
            x, y = 113 + (sacos - 6) * 135, 207 - porcentaje * 1.8
            l.dot(x, y, 9, morado)
            l.text(x - 18, y + 6, nombre, 20, morado, True, 25, "end")

        l.cap("Café · Zona verde desde 8 sacos y 50 %")
    elif i == 30:
        _trio(
            l,
            [
                ("🌱", "Cacao nativo", "Beneficio de provisión"),
                ("💬", "Saberes", "Conocimiento local"),
                ("📊", "Tendencia", "Datos de varios años"),
            ],
            "Preguntas sobre la Reserva Comunal Yanesha",
            False,
        )


def _intervalos(l, titulo, filas, marcas, pie):
    l.text(360, 40, titulo, 22)

    def posicion(valor):
        return 182 + 455 * (valor - marcas[0]) / (marcas[-1] - marcas[0])

    for marca in marcas:
        x = posicion(marca)
        l.line(x, 59, x, 199, rejilla, 2)
        l.text(x, 230, _cantidad(marca), 18, gris, True, 60)
    for indice, (nombre, minimo, maximo) in enumerate(filas):
        y = 88 + 79 * indice
        color = colores[indice]
        l.text(161, y + 6, nombre, 18, color, True, 130, "end")
        l.line(posicion(minimo), y, posicion(maximo), y, color, 10)
        for limite in (minimo, maximo):
            l.dot(posicion(limite), y, 9, color)
            l.dot(posicion(limite), y, 4, blanco)
            l.text(posicion(limite), y - 15, _cantidad(limite), 18, color)
    l.cap(pie)


def _tierra(l, i):
    if i == 31:
        l.text(360, 43, "Antigüedad en millones de años", 21)
        l.arrow(73, 135, 659, 135, gris)
        for x, rotulo, cifra, color in (
            (83, "Universo temprano", "13 800", morado),
            (459, "Sistema solar", "4600", azul),
            (647, "Hoy", "0", verde),
        ):
            l.dot(x, 135, 10, color)
            l.text(x, 107, cifra, 22, color)
            l.text(x if x != 83 else 144, 181, rotulo, 20, color)
        l.cap("Desde el universo temprano hasta hoy")
    elif i == 32:
        _trio(
            l,
            [
                ("⭐", "Estrella", "Fusión de núcleos"),
                ("💥", "Supernova", "Dispersión de materia"),
                ("🌌", "Nube", "Gas y polvo enriquecidos"),
            ],
            "Un camino de los elementos por el espacio",
        )
    elif i == 33:
        l.text(360, 40, "Dos criterios para describir el mismo tramo", 21)
        for x, y, ancho, alto, nombre, color, fondo in [
            (52, 63, 293, 47, "Corteza", ocre, crema),
            (52, 110, 293, 105, "Manto superior", rojo, coral),
            (375, 63, 293, 96, "Litósfera rígida", verde, menta),
            (375, 159, 293, 56, "Zona más deformable", morado, lila),
        ]:
            l.box(x, y, ancho, alto, fondo, 0, color, 2)
            l.text(x + ancho / 2, y + alto / 2 + 7, nombre, 20, color)
        l.text(198, 241, "Composición", 19)
        l.text(521, 241, "Comportamiento", 19)
        l.cap("Capas externas · Espesores sin escala")
    elif i == 34:
        _porciones(
            l,
            "Agua en un sistema cerrado de 100 unidades",
            [("Inicio", 80), ("Condensación", 45), ("Evaporación", 55)],
            ("Vapor", "Agua líquida"),
        )
        l.cap("Cambia el estado y se conserva el total")
    elif i == 35:
        _dobles(
            l,
            "Etapa|Liberado|Consumido/Primera|12|12/Segunda|12|8",
            2,
            "Oxígeno por etapa · Unidades del modelo",
        )
    elif i == 36:
        l.box(48, 121, 327, 109, crema, 8)
        l.box(48, 94, 327, 40, "#bb7d47", 6)
        for j in range(5):
            x = 80 + 65 * j
            l.oval(x, 167 + 9 * (j % 2), 24, 19, "#9b653f")
            l.oval(x - 8, 207, 19, 12, "#bd9160")
            l.dot(x - 25, 186, 7, azul)
            l.oval(x, 92, 22, 6, verde)
        for j in (0, 1, 2):
            x = 128 + 82 * j
            l.line(x, 96, x, 49, verde, 5)
            l.oval(x - 13, 55, 17, 8, verde)
            l.oval(x + 13, 66, 17, 8, verde)
        for y, rotulo, color in (
            (67, "Cubierta vegetal", verde),
            (111, "Restos orgánicos", ocre),
            (168, "Partículas de suelo", ocre),
            (208, "Agua en los poros", azul),
        ):
            l.line(380, y, 412, y, color, 3)
            l.text(430, y + 6, rotulo, 20, color, True, 238, "start")
        l.cap("Suelo · Esquema de sus componentes")
    elif i == 37:
        l.box(52, 202, 616, 31, menta, 8)
        l.box(52, 87, 616, 52, celeste, 10)
        dibujar_icono(l, 128, 49, "☀️", 49)
        l.arrow(127, 83, 127, 192, ocre)
        l.text(210, 166, "Solar", 20, ocre)
        l.arrow(320, 192, 320, 143, rojo)
        l.text(387, 179, "Infrarroja", 18, rojo)
        l.text(405, 120, "Gases de la atmósfera", 20, azul)
        l.arrow(515, 81, 515, 31, rojo)
        l.text(396, 56, "Al espacio", 20, rojo)
        l.arrow(559, 145, 559, 192, rojo)
        l.text(360, 225, "Superficie", 20, verde)
        l.cap("Parte de la radiación vuelve a la superficie")
    elif i == 38:
        for x, cielo, color, nombre, detalle in (
            (196, crema, ocre, "Venus", "Mucho dióxido de carbono"),
            (524, celeste, azul, "Tierra", "Agua líquida en superficie"),
        ):
            l.dot(x, 104, 74 if x == 196 else 65, cielo)
            l.dot(x, 104, 54, color)
            for y in (76, 103, 129):
                l.line(x - 31, y, x + 31, y, cielo, 10)
            l.text(x, 205, nombre, 24, color)
            l.text(x, 235, detalle, 19, tinta, True, 303)
        l.cap("Condiciones en dos planetas · Sin escala")
    elif i == 39:
        _columnas(
            l,
            "Lluvia en el mismo lugar y mes (mm)",
            [("Promedio", 20), ("Un año", 34)],
            5,
            "Registro ilustrativo frente a su referencia",
        )
    elif i == 40:
        _intervalos(
            l,
            "Precipitación anual en San José de Sisa (mm)",
            [("Predominante", 2000, 3500), ("Zonas altas", 1200, 3000)],
            [1000, 1500, 2000, 2500, 3000, 3500],
            "Dos climas del distrito · Senamhi",
        )
    elif i == 41:
        l.box(34, 22, 652, 77, crema)
        l.box(34, 99, 652, 106, celeste, 0)
        l.box(34, 199, 309, 39, azul, 6)
        l.path("M282 238 L406 157 L555 45 L679 174 L679 238 Z", menta, verde, 3)
        l.text(196, 66, "Aire más cálido", 22, ocre)
        l.text(167, 128, "Aire frío y húmedo", 20, azul)
        l.text(167, 226, "Mar", 21, blanco)
        for x, y in ((194, 171), (258, 164), (325, 159), (390, 146), (440, 132)):
            l.oval(x, y, 49, 21, blanco)
        l.text(311, 166, "Neblina", 20, azul)
        l.text(558, 204, "Ladera", 21, verde)
        l.cap("Una capa de neblina alcanza la loma")
    elif i == 42:
        l.text(360, 44, "120 unidades de energía en cada fila", 22)
        for fila, cantidad in enumerate((3, 6)):
            y = 72 + 82 * fila
            l.text(78, y + 32, "AB"[fila], 25)
            for j in range(cantidad):
                x = 126 + 88 * j
                l.box(x, y, 83, 54, [crema, celeste][fila], 6, [ocre, azul][fila], 2)
                l.text(x + 41, y + 34, 120 // cantidad, 23, [ocre, azul][fila])
        l.text(360, 238, "Cada casilla representa un metro cuadrado", 18)
        l.cap("La misma energía en áreas diferentes")
    elif i == 43:
        _dobles(
            l,
            "Sector|Observación|Referencia/A|24|21/B|24|25",
            5,
            "Temperatura del mar (°C) · Datos ficticios",
        )
    elif i == 44:
        _dobles(
            l,
            "Hora|Bosque|Abierto/07:00|20|21/13:00|27|32/19:00|23|24",
            5,
            "Temperatura del aire (°C) · Datos simulados",
            "lineas",
        )
    elif i == 45:
        l.text(360, 43, "Lluvia anual para una base ficticia de 2000 mm", 21)
        l.line(97, 140, 623, 140, gris, 4)
        for j, marca in enumerate(("-5 %", "Referencia", "+5 %")):
            x = 106 + 254 * j
            l.dot(x, 140, 13, colores[j])
            l.text(x, 98, marca, 24, colores[j])
            l.text(x, 201, 1900 + 100 * j, 24, colores[j])
        l.cap("Cambio en porcentaje y total en milímetros")
    elif i == 46:
        _intervalos(
            l,
            "Aumento de temperatura proyectado (°C)",
            [("Máxima", 2.2, 2.4), ("Mínima", 2.0, 2.2)],
            [2.0, 2.1, 2.2, 2.3, 2.4],
            "Copal Sacha hacia 2050 · Senamhi",
        )
    elif i == 47:
        l.text(360, 39, "Velocidad de alejamiento (km/s)", 21)
        for j in range(5):
            x, y = 117 + 125 * j, 198 - 35 * j
            l.line(117, y, 617, y, rejilla, 1.5)
            l.text(102, y + 6, j * 70, 17, gris, True, 62, "end")
            l.text(x, 219, j, 17, gris)
            if j in (1, 2, 4):
                l.dot(x, y, 9, azul)
        l.text(360, 241, "Distancia relativa", 18)
        l.cap("Tres galaxias de un modelo idealizado")
    elif i == 48:
        _porciones(
            l,
            "Cobertura en un territorio de 100 hectáreas",
            [("Inicial", 76), ("Posterior", 64)],
            ("Bosque (ha)", "Otras coberturas"),
        )
        l.cap("Comparación de dos mapas simulados")


def vida7(clave):
    numero = int(clave)
    if not 1 <= numero <= 48:
        raise ValueError("Esquema de vida desconocido")
    lienzo = SVG((numero - 1) // 6 % 5)
    lienzo.box(18, 10, 684, 241, blanco, 16)
    if numero <= 12:
        _celdas(lienzo, numero)
    elif numero <= 24:
        _biodiversidad(lienzo, numero)
    elif numero <= 30:
        _territorios(lienzo, numero)
    else:
        _tierra(lienzo, numero)
    return lienzo.out()
