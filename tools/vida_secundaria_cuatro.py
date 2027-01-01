"""Biología de cuarto. Esquemas interpretativos y gráficos de cantidades con sus unidades.
Los dibujos de las estructuras no representan escalas anatómicas.
"""

from functools import lru_cache as recordar
from pathlib import Path as Ruta
import json
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#235da6", "#0b7567", "#7047b0", "#b44532", "#894c15"
oro, naranja, cielo, hoja = "#ffbb39", "#ec8641", "#a6d9ed", "#80c56b"
celeste, menta, lavanda, coral, crema = fondos
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10ctv.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf-8"))}


def _numero(valor):
    return str(valor).replace(".", ",")


def _pie(p, texto):
    p.box(35, 194, 650, 44, tinta, 12)
    p.text(360, 223, texto, 21, blanco, True, 621)


def _barras(p, nombre, filas, series, tope=0):
    p.text(360, 42, nombre, 22, tinta, True, 627)
    alto = 137 / len(filas)
    ancho = alto * 0.8 / len(series)
    escala = 398 / (tope or max(max(f[1:]) for f in filas))
    for i, (nombre, *datos) in enumerate(filas):
        y = 53 + (i + 0.5) * alto
        p.text(177, y + 7, nombre, 20, tinta, True, 143, "end")
        for j, valor in enumerate(datos):
            centro = y + (j - (len(datos) - 1) / 2) * ancho
            p.box(193, centro - ancho * 0.42, 398, ancho * 0.84, fondos[j], 4)
            if valor:
                p.box(193, centro - ancho * 0.42, valor * escala, ancho * 0.84, colores[j], 4)
            p.text(610, centro + 6, _numero(valor), min(ancho + 3, 21), colores[j], True, 61, "start")
    p.line(192, 55, 192, 189, gris, 2)
    for j, etiqueta in enumerate(series):
        x = 54 + 315 * j
        p.box(x, 210, 25, 20, colores[j], 5)
        p.text(x + 36, 228, etiqueta, 19, tinta, True, 270, "start")


def _franjas(p, filas, pie):
    paso = 135 / len(filas)
    for j, (etiqueta, cifras) in enumerate(filas):
        p.text(172, 54 + (j + 0.5) * paso, etiqueta, 19, tinta, True, 133, "end")
        x = 191
        for i, dato in enumerate(cifras):
            w = 470 * dato / sum(cifras)
            p.box(x, 48 + paso * (0.13 + j), w, paso * 0.74, colores[i], 4)
            p.text(x + w / 2, 54 + (j + 0.5) * paso, _numero(dato), 21, blanco, True, w - 6)
            x += w
    _pie(p, pie)


def _fases(p, datos, iconos, unir=True):
    for i, (parte, simbolo) in enumerate(zip(datos, iconos)):
        x = 137 + 223 * i
        p.box(x - 99, 27, 198, 208, fondos[i], 16)
        icono(p, x, 77, simbolo, 65)
        p.lines(x, 140, parte["label"], 178, 49, 20, colores[i], True, 2)
        p.lines(x, 195, parte["detail"].replace("NAD⁺", "NAD+"), 180, 67, 19, tinta, True, 3)
        if i and unir:
            p.arrow(x - 119, 87, x - 102, 87, gris, 3)


def _saldo(p, titulo, valores, etiquetas, pie):
    p.text(360, 43, titulo, 23, tinta)
    for i, (v, m) in enumerate(zip(valores, etiquetas)):
        x = 119 + 161 * i
        p.box(x - 71, 59, 142, 115, fondos[i], 16)
        p.text(x, 108, v, 34, colores[i], True, 122)
        p.lines(x, 146, m, 131, 51, 19, tinta, True, 2)
    _pie(p, pie)


def _red(p, nodos, rotulos, cierre):
    for i, (nombre, detalle) in enumerate(nodos):
        x = 137 + i * 223
        p.box(x - 93, 43, 186, 93, fondos[i], 17)
        p.text(x, 78, nombre, 21, colores[i], True, 168)
        p.text(x, 112, detalle, 18, tinta, True, 167)
        if i:
            p.arrow(x - 126, 86, x - 99, 86, verde, 4)
            p.text(x - 112, 31, rotulos[i - 1], 16, verde, True, 114)
    p.path("M583 141 V163 H137 V146", "none", rojo, 4)
    p.line(137, 144, 129, 154, rojo, 4)
    p.line(137, 144, 145, 154, rojo, 4)
    _pie(p, cierre)


def _particulas(p, x, y, t, cuantas, color):
    for i in range(cuantas):
        if i:
            p.line(x + (i - 1) * t, y, x + i * t, y, gris, 4)
        p.dot(x + i * t, y, 10, color)


def _energia(p, n):
    if n == 1:
        p.text(360, 42, "Carbohidratos por 100 g de kiwicha", 22)
        p.box(63, 66, 594, 54, menta, 8)
        corte = 594 * 59.8 / 69.1
        p.box(63, 66, corte, 54, azul, 8)
        p.box(63 + corte, 66, 594 - corte, 54, verde, 8)
        p.text(300, 100, "Disponibles · 59,8 g", 24, blanco)
        p.text(617, 100, "9,3 g", 19, blanco)
        p.text(616, 155, "Fibra", 20, verde)
        p.text(257, 158, "59,8 + 9,3 = 69,1 g", 24, azul)
        _pie(p, "La fibra ya está incluida en el total · INS 2017")
    elif n == 2:
        for i, t in enumerate(("Una cadena", "Tres tramos", "Unidades")):
            y = 48 + 56 * i
            p.text(197, y + 6, t, 20, colores[i], True, 158, "end")
            for j in range(9):
                x = 231 + j * 48
                if j and (i == 0 or (i == 1 and j % 3)):
                    p.line(x - 48, y, x, y, gris, 5)
                p.dot(x, y, 12, colores[i])
        _pie(p, "Nueve unidades · 8, 6 y 0 uniones respectivamente")
    elif n == 4:
        p.dot(145, 99, 54, oro, pardo, 3)
        p.arrow(225, 96, 289, 96, gris, 5)
        for t in range(8):
            p.dot(349 + (t % 4) * 73, 65 + (t // 4) * 63, 27, oro, pardo, 2)
        p.text(145, 181, "Área 48", 21, pardo)
        p.text(458, 181, "8 áreas de 12", 21, pardo)
        _pie(p, "Mismo volumen total · Área de 48 a 96")
    elif n == 5:
        for i, (a, b) in enumerate([("Alvéolo", "Oxígeno"), ("Intestino", "Glucosa")]):
            y = 72 + i * 105
            p.box(48, y - 35, 176, 73, fondos[i], 14)
            p.text(136, y + 7, a, 22, colores[i])
            p.arrow(236, y, 328, 124, colores[i], 5)
            p.text(296, 50 + 171 * i, b, 18, colores[i])
        p.oval(399, 124, 66, 54, coral)
        p.text(399, 131, "Sangre", 21, rojo)
        p.arrow(472, 124, 533, 124, rojo, 5)
        p.box(545, 61, 133, 126, lavanda, 15)
        for i in range(4):
            p.line(571, 87 + i * 12, 651, 87 + i * 12, lila, 6)
        p.text(611, 164, "Músculo", 20, lila)
    elif n == 8:
        _particulas(p, 90, 87, 34, 6, azul)
        p.arrow(287, 87, 386, 87, gris, 5)
        _particulas(p, 424, 87, 34, 3, verde)
        _particulas(p, 565, 87, 34, 3, verde)
        p.text(532, 94, "+", 24)
        p.text(174, 143, "Glucosa · 6 carbonos", 21, azul)
        p.text(527, 143, "2 piruvatos · 3 cada uno", 21, verde)
        _pie(p, "ATP neto por glucosa · 4 formados menos 2 utilizados")
    elif n == 9:
        for i, (texto, dato) in enumerate(
            [("Glucólisis", 0), ("Paso al acetilo", 2), ("Dos vueltas", 4)]
        ):
            x = 140 + i * 220
            p.text(x, 49, texto, 20, colores[i])
            p.box(x - 89, 71, 178, 66, fondos[i], 14)
            for j in range(dato):
                p.dot(x + (j - (dato - 1) / 2) * 37, 104, 14, colores[i])
            p.text(x, 171, f"{dato} CO2", 22, colores[i])
        _pie(p, "La oxidación completa libera seis carbonos por glucosa")
    elif n == 10:
        p.box(37, 25, 646, 58, celeste, 11)
        p.box(37, 85, 646, 40, crema, 9)
        p.box(37, 128, 646, 51, menta, 10)
        p.text(360, 58, "Espacio entre membranas", 19, azul)
        p.text(360, 112, "Membrana interna", 19, pardo)
        p.text(360, 161, "Matriz", 19, verde)
        for x, nombre, sube, color in [(137, "Cadena", True, azul), (579, "ATP sintasa", False, verde)]:
            p.box(x - 66, 72, 132, 67, color, 13)
            p.text(x, 112, nombre, 18, blanco)
            p.arrow(x - 78, 162 if sube else 44, x - 78, 44 if sube else 162, color, 4)
            p.text(x, 57, "Protones", 17, color)
            p.text(x, 163, "Salida" if sube else "Retorno", 17, color)
        _pie(p, "El retorno de protones favorece la formación de ATP")


def _equilibrio(p, n):
    if n == 13:
        for i, (serie, color, nombre) in enumerate(
            [([0, 4, 2, 0], azul, "Desviación"), ([1, 7, 5, 1], verde, "Enfriamiento")]
        ):
            for j, d in enumerate(serie):
                x = 133 + j * 150
                y = 149 - d * 16
                if j:
                    p.line(x - 150, 149 - serie[j - 1] * 16, x, y, color, 4)
                p.dot(x, y, 7, color)
                p.text(x, y - 12 if i else y + 23, d, 17, color)
                if not i:
                    p.text(x, 193, ["Inicio", "Pico", "Retorno", "Cierre"][j], 17)
            p.dot(117 + i * 269, 219, 8, color)
            p.text(137 + i * 269, 225, nombre, 20, color, True, 212, "start")
    elif n == 14:
        for j, r in enumerate((70, 35)):
            x = 56 + 320 * j
            for t in range(100):
                p.dot(x + (t % 10) * 15, 36 + (t // 10) * 15, 6, azul if t < r else "#d7e2ec")
            p.text(x + 220, 96, str(r) + " %", 28, azul)
            p.text(x + 220, 129, "evaporado", 18)
        _pie(p, "Cada punto representa una gota · En azul, las evaporadas")
    elif n == 17:
        for i, (inicio, fin) in enumerate([(0, -4), (-4, -3)]):
            p.line(117 + i * 226, 61 - inicio * 28, 343 + i * 226, 61 - fin * 28, colores[i], 6)
        for i, (v, t) in enumerate([(0, "Inicio"), (-4, "Minuto 1"), (-3, "Minuto 2")]):
            x = 117 + i * 226
            y = 61 - v * 28
            p.dot(x, y, 9, colores[max(0, i - 1)])
            p.text(x, y - 18, str(v).replace("-", "−"), 21)
            p.text(x, 222, t, 20)
        p.text(424, 47, "Cambio acumulado en fichas", 21, gris)
    elif n in (20, 21, 22):
        datos = {
            20: ("Tramo A", "12 de 20", "Tramo B", "17 de 20", "Retorno de agua al medio interno", True),
            21: (
                "Reabsorción",
                "96 regresan",
                "Secreción",
                "4 se añaden",
                "100 filtradas menos 96 más 4 = 8 excretadas",
                False,
            ),
            22: (
                "Sodio",
                "Hacia la sangre",
                "Potasio",
                "Hacia el túbulo",
                "La aldosterona favorece ambos movimientos",
                False,
            ),
        }
        a, b, c, d, pie, sube = datos[n]
        for j, txt in enumerate(("Medio interno", "Líquido tubular")):
            p.box(40, 28 + 110 * j, 640, 41, fondos[j], 11)
            p.text(345, 55 + 110 * j, txt, 19, colores[j])
        for j, (nombre, dato) in enumerate(((a, b), (c, d))):
            x = 101 + 354 * j
            inv = bool(j and not sube)
            p.arrow(x, 54 if inv else 155, x, 155 if inv else 54, colores[j], 5)
            p.text(x + 114, 98, nombre, 20, colores[j])
            p.text(x + 114, 122, dato, 17)
        _pie(p, pie)
    elif n == 23:
        for j, (x, alto) in enumerate(((54, 80), (431, 120))):
            p.box(x, 40, 235, 136, "#f7fafd", 7, gris, 2)
            p.box(x + 2, 174 - alto, 231, alto, celeste, 5)
            for t in range(24):
                p.dot(x + 25 + (t % 6) * 37, 174 - alto + (t // 6 + 0.5) * alto / 4, 5, colores[j])
            p.text(x + 117, 32, ("A · 24 en 8", "B · 24 en 12")[j], 18, colores[j])
        p.arrow(416, 119, 303, 119, azul, 6)
        p.text(360, 96, "Agua", 18, azul)
        _pie(p, "Presiones iguales · Soluto retenido en ambos lados")


def _mensajes(p, n):
    if n == 25:
        for j in range(40):
            x = 78 + j * 14.5
            p.line(x, 68, x, 120, gris, 2)
            p.dot(x, 68, 6, azul if j < 15 else verde)
            p.dot(x, 120, 6, lila if j < 15 else pardo)
        p.text(178, 41, "15 pares", 20, azul)
        p.text(469, 41, "25 pares", 20, verde)
        p.text(178, 161, "Adenina y timina", 19)
        p.text(469, 161, "Citosina y guanina", 19)
        _pie(p, "40 pares · Dos hebras con 80 nucleótidos en total")
    elif n == 26:
        for j in range(100):
            p.box(
                67 + (j % 20) * 29,
                33 + (j // 20) * 23,
                24,
                19,
                azul if j < 20 else verde if j < 32 else "#d6e0eb",
                4,
            )
        for j, (texto, color) in enumerate(
            [("20 codifican", azul), ("12 regulan", verde), ("68 sin etiqueta", gris)]
        ):
            p.text(152 + 207 * j, 177, texto, 20, color)
        _pie(p, "Mapa ficticio · Cada casilla representa una región")
    elif n in (28, 30):
        p.box(42, 30, 303, 143, celeste, 63, azul, 2)
        p.text(185, 62, "Núcleo", 22, azul)
        p.text(185, 103, "2 copias del gen" if n == 28 else "15 iniciales + 9", 23)
        p.text(185, 139, "ADN conservado" if n == 28 else "Quedan 10", 20, gris)
        if n == 30:
            p.box(337, 81, 20, 43, blanco)
            p.arrow(296, 102, 431, 102, verde, 4)
            p.text(397, 70, "Salen", 18, verde)
        for j in range(12 if n == 28 else 14):
            x = 460 + (j % (6 if n == 28 else 7)) * 30
            y = 70 + (j // (6 if n == 28 else 7)) * 38
            p.path(f"M{x} {y-19} q16 8 2 13 q-16 8 3 15", "none", verde, 4)
        p.text(547, 160, "12 mensajes" if n == 28 else "14 mensajes", 21, verde)
        _pie(
            p,
            (
                "Producir ARN no multiplica los genes"
                if n == 28
                else "24 disponibles menos 14 que cruzan la envoltura"
            ),
        )
    elif n == 29:
        for r, (etiqueta, lista) in enumerate(
            [("Inicial", [0, 1, 2, 3, 4]), ("Versión A", [0, 2, 4]), ("Versión B", [0, 4])]
        ):
            y = 47 + r * 54
            p.text(158, y + 7, etiqueta, 19, tinta, True, 122, "end")
            x = 180
            for i in lista:
                for _ in range([4, 2, 3, 2, 5][i]):
                    p.box(x, y - 15, 28, 30, [azul, "#c5cfdb", verde, "#c5cfdb", lila][i], 4)
                    x += 30
        _pie(p, "Gris · Intrones retirados en las dos versiones")
    elif n == 31:
        for i in range(11):
            x = 42 + i * 58
            p.box(x, 51, 52, 66, crema if i == 10 else celeste, 8)
            for j in range(3):
                p.box(x + 5 + j * 15, 62, 12, 43, pardo if i == 10 else azul, 4)
            if i < 10:
                p.dot(x + 26, 149, 12, verde)
                if i:
                    p.line(x - 20, 149, x + 14, 149, verde, 5)
            else:
                p.text(x + 26, 155, "Fin", 18, pardo)
        p.text(360, 36, "11 grupos de tres casillas", 20)
        _pie(p, "10 aminoácidos · El grupo final indica terminación")
    elif n == 32:
        p.oval(335, 122, 113, 62, lavanda)
        for j in range(15):
            p.box(70 + j * 40, 121, 36, 24, azul, 5)
        p.text(170, 170, "ARN mensajero", 18, azul)
        p.text(340, 102, "Ribosoma", 19, lila)
        for i in range(5):
            x = 102 + 34 * i
            y = 43 + i * 7
            if i:
                p.line(x - 34, y - 7, x, y, verde, 5)
            p.dot(x, y, 11, verde)
        p.text(148, 99, "Cadena", 18, verde)
        p.line(522, 58, 522, 102, pardo, 6)
        p.line(493, 102, 551, 102, pardo, 5)
        p.dot(522, 50, 12, verde)
        p.text(605, 59, "Unidad", 17, verde)
        p.text(539, 171, "ARN de transferencia", 18, pardo)
        _pie(p, "Las unidades llegan al ribosoma con los portadores")
    elif n == 33:
        for j in range(2):
            y = 67 + j * 74
            p.text(148, y + 6, "Una cadena" if not j else "Tres cadenas", 17, tinta, True, 116, "end")
            for i in range(60):
                x = 173 + i * 7.6 + (i // 20) * 17 * j
                if i and (not j or i % 20):
                    p.line(x - 7.6, y, x, y, gris, 2)
                p.dot(x, y, 3.4, colores[0 if not j else 1 + i // 20])
        _pie(p, "60 unidades · 59 enlaces arriba y 57 abajo")
    elif n == 35:
        for i in range(4):
            p.path(f"M67 {51+i*25} q33 12 64 1 t76 0", "none", azul, 8)
            for j in range(5):
                p.dot(80 + 25 * j, 44 + i * 25, 4, tinta)
            p.path(f"M281 {44+i*24} q70 37 135 0", "none", verde, 10)
        p.arrow(212, 88, 257, 88, gris, 4)
        p.arrow(423, 88, 458, 88, gris, 4)
        p.dot(505, 88, 33, crema, pardo, 4)
        for i in range(3):
            p.dot(489 + 16 * i, 87, 5, lila)
        p.arrow(548, 88, 579, 88, gris, 4)
        p.path("M608 38 V65 Q557 88 608 111 V142", "none", lila, 5)
        for x, y in [(613, 88), (637, 68), (651, 103)]:
            p.dot(x, y, 6, lila)
        for x, t in [(135, "Retículo"), (344, "Golgi"), (507, "Vesícula"), (622, "Salida")]:
            p.text(x, 170, t, 18)
        _pie(p, "La vesícula se fusiona con la membrana celular")


def _cromosoma(p, x, y, color, largo=22, doble=True):
    p.line(x - 8 if doble else x, y - largo, x + 8 if doble else x, y + largo, color, 6)
    if doble:
        p.line(x + 8, y - largo, x - 8, y + largo, color, 6)
    p.dot(x, y, 4, tinta)


def _genetica(p, n):
    if n == 37:
        for j, alto in enumerate([39, 32, 25, 18]):
            x = 120 + j * 160
            p.box(x - 64, 33, 128, 141, fondos[j], 17)
            for i in range(2):
                _cromosoma(p, x - 26 + 52 * i, 92, colores[i], alto)
            p.text(x, 156, f"Par {j+1}", 19)
        _pie(p, "8 cromosomas duplicados · 16 cromátidas")
    elif n in (38, 44):
        for i in range(2):
            xx = 191 + 338 * i
            p.box(xx - 144, 46, 288, 122, fondos[i], 15)
            if n == 38:
                p.text(xx, 34, "Falta el mediano" if not i else "Juego completo", 18, colores[i])
                for j, largo in enumerate(([39, 39, 17], [39, 28, 17])[i]):
                    _cromosoma(
                        p, xx - 78 + 78 * j, 105, colores[int(largo != 39) + int(largo == 17)], largo
                    )
            else:
                p.text(xx, 34, "Cuatro pares" if not i else "Una copia adicional", 18, colores[i])
                for j in range(4):
                    for t in range(2 + int(i and j == 3)):
                        _cromosoma(p, xx - 120 + 63 * j + 17 * t, 105, colores[j], 39 - 7 * j, False)
        _pie(
            p,
            (
                "Tres cromosomas en cada lado · Revisa los tipos"
                if n == 38
                else "El tipo más corto tiene tres copias en el panel derecho"
            ),
        )
    elif n == 39:
        for j, nucleos in enumerate((1, 2, 4)):
            x = 136 + j * 224
            p.text(x, 42, ("Inicio", "Tras meiosis I", "Tras meiosis II")[j], 19, colores[j])
            for i in range(nucleos):
                xx = x + (i % 2 - 0.5) * 91 if nucleos > 1 else x
                y = 108 + (i // 2 - 0.5) * 64 if nucleos == 4 else 108
                p.oval(xx, y, 40 if nucleos > 1 else 72, 27 if nucleos == 4 else 49, fondos[j])
                p.text(xx, y + 9, 20 // nucleos, 26, colores[j])
            if j:
                p.arrow(x - 128, 108, x - 98, 108, gris, 3)
        _pie(p, "Moléculas de ADN por núcleo · 20 en total en cada etapa")
    elif n == 40:
        for i in range(2):
            for j in range(4):
                y = 48 + j * 38
                x = 82 + i * 342
                a, b = (azul, naranja) if j < 2 else (naranja, azul)
                p.box(x, y - 11, 144, 22, a, 6)
                p.box(x + 141, y - 11, 76, 22, b if i and j in [1, 2] else a, 6)
                p.dot(x + 78, y, 6, tinta)
        p.arrow(334, 101, 389, 101, gris, 6)
        p.text(187, 219, "Antes", 22)
        p.text(529, 219, "Después", 22)
    elif n == 41:
        for i in range(5):
            cantidad = 2**i
            x = 104 + i * 128
            for j in range(cantidad):
                y = 27 + (j + 0.5) * 156 / cantidad
                if i < 4:
                    for b in (0, 1):
                        y2 = 27 + (j * 2 + b + 0.5) * 156 / (2 * cantidad)
                        p.line(x, y, x + 128, y2, colores[b], 2.5)
                p.dot(x, y, 4 if i == 4 else 6, tinta)
            p.text(x, 221, ("Origen", "2", "4", "8", "16")[i], 20)
    elif n == 42:
        for i, (x, radio) in enumerate(((193, 72), (510, 39))):
            p.dot(x, 100, radio, fondos[i], colores[i], 3)
            p.dot(x, 100, 30, blanco, gris, 2)
            p.text(x, 107, "n = 6", 18)
        p.text(365, 117, "n = n", 22, gris)
        p.text(365, 77, "Comparación", 17, gris)
        _pie(p, "Distintos volúmenes de citoplasma · Un juego por núcleo")
    elif n == 43:
        p.oval(126, 106, 82, 60, celeste)
        p.text(126, 114, "2n = 16", 23, azul)
        for i in range(2):
            y = 64 + 84 * i
            p.oval(356, y, 58, 32, fondos[i])
            p.text(356, y + 7, "n = 8", 21, colores[i])
            p.arrow(209, 105, 291, y, gris, 4)
            p.arrow(420, y, 506, 106, gris, 4)
        p.oval(591, 106, 81, 60, lavanda)
        p.text(591, 114, "2n = 16", 23, lila)
        _pie(p, "La reducción y la fecundación se compensan en el ciclo")
    elif n == 45:
        for i, t in enumerate(("AA", "Aa", "Aa", "aa")):
            x = 116 + 162 * i
            c = (0, 1, 1, 2)[i]
            p.box(x - 66, 41, 132, 89, fondos[c], 14)
            p.text(x, 80, t, 29, colores[c])
            p.text(x, 112, "30 casos", 18, tinta)
        p.line(49, 149, 505, 149, verde, 4)
        p.text(277, 180, "90 sin manifestación", 18, verde)
        _pie(p, "60 portadores entre los 90 casos sin manifestación")
    elif n == 46:
        for lado in range(2):
            x = 199 + 322 * lado
            p.line(360, 43, x, 100, gris, 3)
            for i in range(4):
                final = x + (i - 1.5) * 71
                p.line(x, 100, final, 162, gris, 3)
                p.dot(final, 162, 16, lavanda if lado else verde)
                if not lado:
                    p.dot(final, 162, 5, blanco)
            p.dot(x, 100, 17, lavanda if lado else verde)
            if not lado:
                p.dot(x, 100, 6, blanco)
        p.dot(360, 43, 17, lavanda)
        _pie(p, "Solo la rama verde conserva la marca en sus cuatro células")


def _paisaje(p, n):
    if n == 56:
        p.box(40, 25, 640, 158, menta, 13)
        p.path("M326 26 Q362 105 311 181 H385 Q438 110 387 26 Z", cielo)
        for x in (202, 518):
            p.dot(x, 104, 13, verde)
            p.text(x, 66, "Sitio", 18, verde)
        p.line(221, 104, 499, 104, azul, 4)
        p.text(359, 91, "8 km", 19)
        p.dot(202, 145, 13, verde)
        p.line(202, 106, 202, 145, verde, 4)
        p.text(152, 134, "1 km", 19)
        _pie(p, "Esquema · Hay que comparar distancias semejantes")
    elif n == 57:
        p.path("M47 177 L167 33 L335 162 H389 L551 33 L672 177 Z", menta, verde, 3)
        p.path("M250 120 L335 161 H389 L471 120 L491 176 H230 Z", crema)
        for i, x in enumerate([141, 200, 522, 580]):
            p.line(x, 102, x, 145, pardo, 7)
            p.oval(x, 94, 27, 40, verde)
        p.text(362, 98, "Valle seco", 21, pardo)
        _pie(p, "Dos parches de bosque · ¿Qué limita la conexión?")
    elif n == 58:
        for j in range(10):
            x = 143 + 55 * j
            p.text(x, 46, j + 1, 18, tinta)
            for i, inicio in enumerate((2, 5)):
                y = 65 + 54 * i
                p.box(x - 24, y, 48, 40, colores[i] if inicio <= j <= inicio + 4 else "#e7edf3", 6)
                if j in [5, 6]:
                    p.dot(x, y + 20, 8, oro)
        p.text(76, 91, "A", 23, azul)
        p.text(76, 145, "B", 23, verde)
        _pie(p, "Puntos amarillos · Semanas de coincidencia")
    elif n == 61:
        for j, d in enumerate((9, 3)):
            y = 63 + 80 * j
            w = (521 - 35 * d) / 2
            p.box(138, y - 24, 521, 48, crema, 6)
            p.box(138, y - 24, w, 48, verde, 6)
            p.box(659 - w, y - 24, w, 48, verde, 6)
            p.text(394, y + 6, str(d) + " km", 19, pardo)
            p.text(127, y + 6, ("Seca", "Húmeda")[j], 18, gris, True, 91, "end")
        _pie(p, "Verde · Vegetación visible en cada temporada")
    elif n == 64:
        for j, num in enumerate((40, 60)):
            x = 155 + j * 410
            p.box(x - 103, 29, 206, 74, fondos[j], 14)
            p.text(x, 58, "Origen " + ("A", "B")[j], 18, colores[j])
            p.text(x, 89, str(num) + " aves", 24, colores[j])
            p.arrow(x, 105, 284 + j * 152, 138, colores[j], 4)
        p.oval(360, 160, 137, 25, cielo)
        p.text(360, 166, "100 en el humedal", 19)
        _pie(p, "El lugar de descanso no indica dónde se reproducen")
    elif n == 66:
        for t in range(6):
            x = 150 + t * 99
            p.line(x, 39, x, 168, "#d6e0ed", 2)
            p.text(x, 31, 50 + 15 * t, 16, gris)
        for j, (a, b) in enumerate(((60, 70), (98, 114))):
            y = 83 + j * 69
            x = 150 + (a - 50) * 6.6
            fin = 150 + (b - 50) * 6.6
            p.line(x, y, fin, y, colores[j], 11)
            for u, t in [(x, a), (fin, b)]:
                p.dot(u, y, 9, colores[j])
                p.text(u, y - 18, t, 18, colores[j])
            p.text(88, y + 7, ["17 m", "20 m"][j], 20, colores[j])
        _pie(p, "Toneladas estimadas según la longitud supuesta")


def vida10(clave):
    n = int(clave)
    f = _fichas()[n]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 238, blanco, 16)
    barras = {
        15: (
            "Calor por minuto · Unidades del modelo",
            [("Antes", 40, 60), ("Después", 48, 48)],
            ("Producción", "Pérdida"),
        ),
        18: (
            "Flujos de glucosa por intervalo",
            [("Lectura", 12, 12), ("Juego", 20, 20)],
            ("Aportes totales", "Uso de tejidos"),
        ),
        24: (
            "Calor durante un mismo intervalo",
            [("Local A", 70, 45), ("Local B", 50, 42)],
            ("Recibido", "Perdido"),
        ),
        27: ("Mensajes de un mismo gen", [("Grupo H", 24), ("Grupo P", 6)], ("Recuento ficticio",)),
        34: (
            "Transporte con igual cantidad de proteína",
            [("Inicial", 40), ("Otra forma", 30)],
            ("Fichas por minuto",),
        ),
        36: (
            "Recuento de proteínas del modelo",
            [("Acumuladas", 32), ("Al cierre", 24), ("Activas", 18)],
            ("Cantidad de proteínas",),
        ),
        47: (
            "Resultado en dos grupos ficticios de 200",
            [("Grupo A", 15), ("Grupo B", 10)],
            ("Porcentaje de casos",),
            20,
        ),
        52: (
            "Contribución por individuo inicial",
            [("Claros", 1.5), ("Oscuros", 2)],
            ("Promedio de descendientes",),
        ),
        53: (
            "Huaytapallana · Superficie de hielo en km²",
            [("Expansión", 52), ("1962", 32), ("2016", 14)],
            ("Área de hielo",),
        ),
        54: (
            "Frecuencia de fichas azules en cada grupo",
            [("Inicial", 40), ("Reducido", 10)],
            ("Porcentaje de fichas azules",),
            100,
        ),
        55: (
            "Porcentaje de copias de la variante azul",
            [("Local", 25), ("Externo", 75), ("Conjunto", 35)],
            ("Frecuencia porcentual",),
            100,
        ),
        62: (
            "Avistamientos simulados según esfuerzo",
            [("Periodo A", 6), ("Periodo B", 5)],
            ("Registros por hora",),
        ),
        65: (
            "Área delimitada y área con humedad persistente · ha",
            [("Inicial", 50, 40), ("Propuesta", 50, 28)],
            ("Delimitada", "Húmeda"),
        ),
    }
    cuentas = {
        6: (
            "Unidades de glucosa en reserva",
            ["240", "+70", "−55", "255"],
            ["Inicio", "Incorporadas", "Liberadas", "Cierre"],
            "Cambio neto · 15 unidades adicionales",
        ),
        7: (
            "Reposición de ATP durante un minuto",
            ["18", "+50", "−48", "20"],
            ["Inicio", "Formadas", "Usadas", "Cierre"],
            "El consumo puede superar la cantidad inicial",
        ),
        16: (
            "Fichas de glucosa en la sangre",
            ["90", "+32", "−25", "97"],
            ["Inicio", "Entradas", "Captadas", "Cierre"],
            "Las entradas incluyen 28 del intestino y 4 del hígado",
        ),
    }
    if n in barras:
        _barras(p, *barras[n])
    elif n in cuentas:
        _saldo(p, *cuentas[n])
    elif n == 3:
        _franjas(
            p,
            [("Nitrógeno", [52, 21, 7])],
            "Azul = Proteínas   /   Verde = Urea   /   Violeta = Sin ubicar",
        )
    elif n == 11:
        _franjas(
            p,
            [("Aporte de 500 J", [120, 350, 30])],
            "Azul = Trabajo   /   Verde = Calor   /   Violeta = Por explicar",
        )
    elif n == 19:
        _red(
            p,
            [("Hipotálamo", "Señal inicial"), ("Hipófisis", "Libera TSH"), ("Tiroides", "Señal final")],
            ["Estimula", "Estimula"],
            "Rojo · El retorno modera los estímulos iniciales",
        )
    elif n in (1, 2, 4, 5, 8, 9, 10):
        _energia(p, n)
    elif n in (13, 14, 17, 20, 21, 22, 23):
        _equilibrio(p, n)
    elif n in (25, 26, 28, 29, 30, 31, 32, 33, 35):
        _mensajes(p, n)
    elif 37 <= n <= 46:
        _genetica(p, n)
    elif n in (56, 57, 58, 61, 64, 66):
        _paisaje(p, n)
    else:
        _fases(p, f["diagram"]["items"], f["iconos"], n not in (49, 50, 51, 60, 63))
    p.cap(f["diagram"]["title"])
    return p.out()
