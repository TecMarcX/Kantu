"""Esquemas de apreciación de Arte y Cultura para tercero de secundaria.

Los trazos ayudan a discutir relaciones formales. No sustituyen las fotografías,
obras ni registros originales. La gráfica de asistencia cita la ENAPRES 2024.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09ara.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf-8"))}


def _simbolo(p, x, y, s, t=70):
    if not icono(p, x, y, s, t):
        p.text(x, y + 9, s, 31, azul, True, t + 34)


def _pie(p, s):
    p.box(34, 191, 652, 47, tinta, 12)
    p.text(360, 222, s, 21, blanco, True, 625)


def _tramos(p, partes, simbolos, conectar):
    for i, (parte, simbolo) in enumerate(zip(partes, simbolos)):
        x = 138 + 222 * i
        p.box(x - 99, 25, 198, 212, fondos[i], 15)
        p.dot(x, 79, 43, blanco)
        _simbolo(p, x, 79, simbolo, 57)
        p.lines(x, 149, parte["label"], 185, 50, 22, colores[i], True, 2)
        p.lines(x, 203, parte["detail"], 178, 55, 21, tinta, False, 2)
        if i and conectar:
            p.arrow(x - 124, 80, x - 98, 80, gris, 4)


def _ficha(p, partes, simbolos):
    for i, parte in enumerate(partes):
        y = 59 + i * 74
        p.box(41, y - 31, 638, 62, fondos[i], 14)
        _simbolo(p, 81, y, simbolos[i], 44)
        p.text(123, y + 8, parte["label"], 24, colores[i], True, 216, "start")
        p.line(353, y - 19, 353, y + 19, blanco, 4)
        p.text(374, y + 8, parte["detail"], 23, tinta, True, 283, "start")


def _globos(p, partes, simbolos):
    for i, parte in enumerate(partes):
        x = 58 if i == 1 else 149
        y = 25 + i * 75
        p.box(x, y, 515, 61, fondos[i], 18)
        if i == 1:
            p.path(f"M{x+502} {y+14} l32 21 -32 11Z", fondos[i])
            _simbolo(p, 635, y + 30, simbolos[i], 51)
        else:
            p.path(f"M{x+10} {y+14} l-33 21 33 11Z", fondos[i])
            _simbolo(p, 83, y + 30, simbolos[i], 51)
        p.text(x + 117, y + 38, parte["label"], 22, colores[i], True, 208)
        p.line(x + 232, y + 14, x + 232, y + 47, blanco, 3)
        p.text(x + 373, y + 38, parte["detail"], 21, tinta, True, 257)


def _bifurcar(p, partes, simbolos):
    for i, parte in enumerate(partes[:2]):
        x = 196 + i * 328
        p.box(x - 155, 26, 310, 125, fondos[i], 15)
        _simbolo(p, x - 105, 88, simbolos[i], 64)
        p.lines(x + 37, 61, parte["label"], 208, 54, 24, colores[i], True, 2)
        p.lines(x + 37, 110, parte["detail"], 208, 48, 20, tinta, False, 2)
        p.path(f"M{x} 151 V163 H360 V181", "none", gris, 4)
    p.box(65, 177, 590, 61, tinta, 15)
    _simbolo(p, 110, 207, simbolos[-1], 39)
    p.text(389, 216, partes[-1]["label"] + " · " + partes[-1]["detail"], 24, blanco, True, 494)


def _etiquetas(p, *textos):
    ancho = 646 / len(textos)
    for i, s in enumerate(textos):
        x = 37 + ancho * i
        p.box(x, 190, ancho - 6, 48, fondos[i], 10)
        p.text(x + ancho / 2 - 3, 221, s, 21, colores[i], True, ancho - 20)


def _registros(p):
    for i, (x, t) in enumerate([(145, "Agudo"), (360, "Intermedio"), (575, "Grave")]):
        p.text(x, 52, t, 23, colores[i])
        for j in range(6):
            u = x - 56 + 19 * j
            p.box(u, 71, 17, 52 + 27 * i - 6 * j, "#f5ba54", 5, pardo, 2)
            p.oval(u + 8.5, 73, 7, 3, pardo)
        p.box(x - 59, 82, 118, 8, colores[i], 2)
    _etiquetas(p, "Niños", "Jóvenes", "Adultos")


def _partes(p):
    p.text(360, 52, "Tres generaciones en el ejemplo del MINEDU", 24, tinta)
    for x, s in zip((185, 360, 535), ("Niños", "Jóvenes", "Adultos")):
        p.box(x - 77, 67, 154, 47, fondos[0], 10)
        p.text(x, 98, s, 23, azul)
    p.text(360, 149, "Dos partes complementarias del siku", 22, tinta)
    for x, a, c, f in [(219, "Ira", verde, 1), (501, "Arka", lila, 2)]:
        p.box(x - 132, 164, 264, 65, fondos[f], 15)
        p.text(x, 205, a, 28, c)
    p.path("M342 165 V182 Q381 175 381 197 Q381 217 342 212 V228", fondos[1], verde, 3)


def _arco(p):
    p.path("M170 174V130C170 2 550 2 550 130V174", "none", verde, 15)
    for x, y in (
        (170, 144),
        (177, 105),
        (206, 77),
        (249, 57),
        (302, 42),
        (360, 38),
        (418, 42),
        (471, 57),
        (514, 77),
        (543, 105),
        (550, 144),
    ):
        p.flower(x, y, 16)
    _simbolo(p, 360, 124, "👥", 91)
    p.arrow(42, 134, 122, 134, azul)
    p.arrow(678, 134, 598, 134, azul)
    _pie(p, "Mililaya · Recibimiento de la agrupación")


def _cajas(p):
    p.path("M154 51H241L277 72V173H188L154 155Z", pardo, tinta, 2)
    p.path("M154 51L188 72H277L241 51Z", "#f4c584", tinta, 2)
    p.box(188, 72, 89, 101, "#c98943", 0, tinta, 2)
    p.dot(232, 116, 23, tinta)
    p.path("M423 127 Q454 -50 546 124", "none", rojo, 8)
    p.path("M427 123L455 88L544 88L552 123Z", "#f9c06a", tinta, 3)
    p.box(426, 122, 126, 52, "#bd7336", 3, tinta, 3)
    p.box(414, 111, 151, 12, "#f2c786", 2, tinta, 2)
    _etiquetas(p, "Cajón · Abertura circular", "Cajita · Tapa y correa")


def _distancia(p):
    p.text(163, 54, "Un contorno", 23, azul)
    p.text(487, 54, "La repetición en el grupo", 22, verde)
    for x, y, t in [(163, 128, 1)] + [(x, 137, 0.54) for x in range(321, 680, 75)]:
        p.dot(x, y, 33 * t, azul)
        p.path(
            f"M{x-31*t} {y-8*t} l{-14*t} {-40*t} l{30*t} {21*t} l{15*t} {-32*t} l{15*t} {32*t} l{30*t} {-21*t} l{-14*t} {40*t}Z",
            rojo,
        )
        for j in (-1, 1):
            p.dot(x + j * 12 * t, y, 5 * t, blanco)
        p.box(x - 40 * t, y + 27 * t, 80 * t, 19 * t, verde, 8)
    _pie(p, "Esquema de comparsa · Cambia la distancia")


def _encuadre(p, n):
    if n == 14:
        simbolos = ["🎻", "👣", "arpa"]
        cierre = "La foto puede aislar un gesto de la cuadrilla"
    elif n == 9:
        simbolos = ["📦", "👐", "👥"]
        cierre = "La cámara privilegia el gesto de las manos"
    elif n == 48:
        simbolos = ["👤", "🏭", "👤"]
        cierre = "Al recortar el centro se pierden los dos perfiles"
    else:
        simbolos = ["🏡", "🎭", "🏠"]
        cierre = "Campo de la cámara dentro del espacio de actuación"
    p.box(70, 34, 580, 142, fondos[0], 13)
    for i, s in enumerate(simbolos):
        if n == 14 and i == 2:
            for j in range(5):
                p.line(535 + 11 * j, 75 + j * 2, 535 + 11 * j, 132 - j * 9, pardo, 2)
            p.path("M528 146 V68 Q560 82 591 74 L542 144Z", "none", pardo, 7)
        elif n == 48 and i != 1:
            x = 159 + i * 201
            d = 1 if not i else -1
            p.path(
                f"M{x-25*d} 141 V78 Q{x+4*d} 45 {x+25*d} 76 V91 L{x+38*d} 109 H{x+27*d} V132 H{x+4*d} V146Z",
                azul,
            )
            p.dot(x + 13 * d, 91, 5, blanco)
        else:
            _simbolo(p, 159 + i * 201, 107, s, 78)
    p.box(280, 45, 160, 120, "none", 6, rojo, 5)
    _pie(p, cierre)


def _muñecos(p):
    p.path("M165 173V137L132 109L150 90L198 121L248 90L267 112L232 138V173Z", verde, tinta, 3)
    p.dot(198, 82, 29, fondos[4], pardo, 3)
    _simbolo(p, 199, 142, "✋", 49)
    p.line(424, 35, 570, 35, pardo, 10)
    for a, b in [(431, 87), (494, 64), (564, 96)]:
        p.line(a, 39, a, b, gris, 2)
    p.dot(494, 80, 20, fondos[4], pardo, 3)
    p.box(475, 101, 38, 42, azul, 7)
    for a, b in [(431, 87), (564, 96), (467, 174), (527, 174)]:
        p.line(494, 115 if b < 100 else 134, a, b, azul, 8)
    _etiquetas(p, "Guante · Soporte interior", "Hilos · Suspensión")


def _iluminar(p):
    for i, x in enumerate([197, 523]):
        p.box(x - 153, 24, 306, 151, tinta, 8)
        for j, dx in enumerate([-62, 62]):
            u = x + dx
            visible = i or not j
            if visible:
                p.path(f"M{u} 32 l-52 129 h104Z", "#fdf0b3")
            p.dot(u, 96, 15, lila if visible else gris)
            p.box(u - 17, 115, 34, 44, lila if visible else gris, 7)
    _etiquetas(p, "Luz sobre quien habla", "También se ve la reacción")


def _ceramica(p):
    p.path(
        "M220 80 Q141 84 156 144 Q161 174 223 174 Q294 173 299 142 Q313 89 232 80Z", "#dab08a", pardo, 3
    )
    p.dot(228, 62, 36, "#dab08a", pardo, 3)
    p.oval(228, 40, 35, 10, tinta)
    for x in [217, 241]:
        p.dot(x, 69, 3.4, tinta)
    p.path("M185 114 Q188 146 216 136 M273 114 Q279 141 250 136", "none", pardo, 9)
    p.path("M200 117H262 Q255 160 212 143Z", tinta)
    p.oval(231, 117, 30, 7, pardo)
    for y, x, t in [(46, 270, "Figura"), (105, 303, "Cuerpo principal"), (134, 261, "Recipiente menor")]:
        p.line(x, y, 362, y, azul, 2)
        p.text(375, y + 6, t, 22, azul, True, 281, "start")
    _pie(p, "Esquema de lectura · Volumen y función")


def _toros(p):
    p.path("M99 171 L308 88H420 L627 171Z", "#e09459", pardo, 3)
    for x in [178, 259, 336, 411, 487, 563]:
        p.line(x, 166, 360 + (x - 360) * 0.27, 96, pardo, 4)
    for x in [299, 421]:
        _simbolo(p, x, 64, "🐂", 76)
    _pie(p, "Dos figuras sobre el techo · Vista desde abajo")


def _mate(p):
    p.box(48, 50, 289, 107, fondos[4], 8, pardo, 3)
    for x in [102, 192, 282]:
        p.flower(x, 115, 27)
    p.arrow(73, 74, 314, 74, pardo, 4)
    for r in [75, 48, 21]:
        p.dot(511, 104, r, fondos[4], pardo, 2)
    p.flower(511, 104, 18)
    for dx, dy in [(1, 0), (0, -1), (-1, 0), (0, 1)]:
        p.arrow(511 + dx * 24, 104 + dy * 24, 511 + dx * 68, 104 + dy * 68, verde, 4)
    _etiquetas(p, "Recorrido de lado a lado", "Del centro hacia el borde")


def _modulos(p):
    for i in range(7):
        x = 86 + 80 * i
        p.box(x, 43, 69, 69, fondos[i % 3], 1, tinta, 2)
        if i % 2:
            p.path(f"M{x+34} 51 l26 26 -26 26 -26 -26Z", verde)
        else:
            p.box(x + 15, 58, 39, 39, azul, 4)
    p.box(238, 35, 86, 86, "none", 4, rojo, 4)
    p.arrow(280, 125, 280, 159, rojo, 3)
    p.text(302, 164, "Módulo", 23, rojo, True, 197, "start")
    _pie(p, "Ejemplo inventado de una franja · Sin valor histórico")


def _fragmento(p):
    for i in range(7):
        x = 79 + 80 * i
        p.box(x, 49, 78, 95, fondos[4] if i < 4 else fondos[0], 2)
        if i < 4:
            p.path(f"M{x+2} 121 l36 -47 39 47", "none", pardo, 8)
        else:
            p.elem(
                "path",
                d=f"M{x+2} 121 l36 -47 39 47",
                fill="none",
                stroke=azul,
                stroke_width=5,
                stroke_dasharray="9 8",
            )
    p.line(398, 35, 398, 169, gris, 2)
    _etiquetas(p, "Trazo conservado", "Continuación posible")


def _textil(p):
    p.box(53, 28, 615, 157, fondos[4], 11)
    for x in range(73, 638, 24):
        p.line(x, 42, x, 170, "#e1c78b", 2)
    for y in range(46, 166, 18):
        p.line(64, y, 654, y, "#e1c78b", 2)
    for x in range(73, 232, 27):
        p.line(x, 103, x + 15, 95, azul, 5)
        p.dot(x, 103, 3, tinta)
    p.box(301, 60, 110, 78, verde, 7)
    p.elem(
        "rect",
        x=308,
        y=67,
        width=96,
        height=64,
        fill="none",
        stroke=blanco,
        stroke_width=2,
        stroke_dasharray="6 5",
    )
    p.path("M475 128Q541 31 639 115", "none", lila, 13)
    _etiquetas(p, "Puntadas", "Retazo", "Trazo pintado")


def _entrelazar(p):
    for x in [201, 518]:
        fondo = fondos[4] if x == 201 else fondos[1]
        color = pardo if x == 201 else verde
        p.box(x - 132, 29, 264, 147, fondo, 12)
        for k in range(6):
            u = x - 100 + 40 * k
            p.box(u - 13, 33, 26, 139, color, 3)
        for j in range(4):
            y = 43 + 34 * j
            p.box(x - 125, y, 250, 17, azul, 4)
            for k in range(j % 2, 6, 2):
                u = x - 100 + 40 * k
                p.box(u - 13, y, 26, 17, color, 0)
    _etiquetas(p, "Fibras de caña", "Tiras de cartulina")


def _dos_espacios(p):
    for x in [191, 526]:
        p.box(x - 149, 29, 298, 145, fondos[4] if x < 250 else fondos[0], 11)
    p.oval(191, 98, 87, 40, pardo)
    for x, y in [(102, 78), (147, 50), (223, 51), (285, 91), (221, 144), (141, 146)]:
        p.dot(x, y, 14, rojo)
    p.box(159, 89, 63, 23, blanco, 1)
    p.box(451, 69, 152, 17, pardo, 2)
    p.dot(527, 50, 14, rojo)
    for i in range(8):
        for j in range(2):
            p.dot(416 + i * 31 + j * 10, 110 + j * 33, 12, azul)
    _etiquetas(p, "En torno a la mesa", "Frente al tabladillo")


def _eje(p):
    p.box(70, 30, 246, 143, fondos[0], 12)
    p.dot(193, 59, 19, azul)
    p.path("M125 139L193 70L261 139Z", lila)
    p.line(193, 25, 193, 162, rojo, 3)
    p.text(371, 82, "Eje central", 25, azul, True, 269, "start")
    p.text(371, 126, "Contorno triangular", 23, lila, True, 293, "start")
    _pie(p, "Organización del campo · La autoría se investiga aparte")


def _margen(p):
    for i, x in enumerate([189, 525]):
        p.box(x - 138, 33, 276, 140, fondos[i], 3)
        if not i:
            p.text(x, 60, "SELLO", 20, azul)
        else:
            p.box(x - 55, 69, 110, 86, blanco, 1, rojo, 3)
        _simbolo(p, x, 111, "🏃", 81)
    _etiquetas(p, "Con texto", "Detalle sin texto")


def _matriz(p):
    for x, f in [(126, 1), (344, 2), (561, 2)]:
        p.box(x - 72, 37, 144, 131, fondos[f], 3, colores[f], 3)
        p.oval(x, 105, 44, 34, colores[f])
        for j in range(3):
            p.dot(x - 18 + j * 16, 93 + 17 * (j % 2), 4, blanco)
    p.arrow(210, 105, 254, 105, tinta, 4)
    _etiquetas(p, "Matriz", "Impresión", "Otra impresión")


def _bandeja(p):
    p.box(60, 29, 256, 145, fondos[4], 45, pardo, 3)
    for u in range(106, 283, 36):
        for y in (52, 151):
            p.flower(u, y, 13)
    for u in (102, 161, 220):
        for i in range(2):
            p.fruit(u + 20 + 20 * i, 100, 11, verde if u == 161 else rojo)
    p.box(382, 29, 260, 145, fondos[1], 10)
    p.box(457, 29, 109, 145, gris, 0)
    for i in range(3):
        for j in range(2):
            x, y = 471 + 46 * j, 33 + 48 * i
            p.box(x, y, 32, 39, (fondos[4], fondos[3], fondos[0])[(i + j) % 3], 5)
            p.box(x + 4, y + 7, 24, 11, azul, 2)
    _etiquetas(p, "Frutos agrupados", "Vehículos próximos")


def _secuencia(p):
    for i in range(3):
        x = 142 + i * 218
        p.box(x - 94, 30, 188, 146, fondos[i], 11)
        p.box(x - 25, 83, 50, 68, colores[i], 8)
        p.dot(x - 10, 101, 4, blanco)
        p.dot(x + 10, 101, 4, blanco)
        p.path(f"M{x-9} 119 q9 11 19 0", "none", blanco, 3)
        p.line(x + 24, 127, x + 57, 146 - 44 * i, colores[i], 8)
        p.dot(x + 57, 146 - 44 * i, 11, colores[i])
        if i:
            p.arrow(x - 122, 107, x - 99, 107, tinta, 3)
    _pie(p, "Secuencia inventada · Un objeto parece saludar")


def _asistencia(p):
    p.text(360, 47, "Asistencia de la población de 14 años a más", 22, tinta)
    for i, (l, v) in enumerate([("Selva", 9.7), ("Costa", 8.9), ("Sierra", 7.6)]):
        y = 63 + 40 * i
        p.text(118, y + 20, l, 21, tinta, True, 90, "end")
        p.box(136, y, 425, 27, "#e8edf0", 0)
        p.box(136, y, 42.5 * v, 27, colores[i], 0)
        p.text(613, y + 21, str(v).replace(".", ",") + " %", 22, colores[i], True, 101)
    p.text(136, 209, "0 %", 16, tinta)
    p.text(561, 209, "10 %", 16, tinta)
    p.text(360, 234, "INEI · ENAPRES 2024 / Ministerio de Cultura", 17, gris)


def aprecia9(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    esquemas = {
        1: _registros,
        2: _partes,
        6: _arco,
        8: _cajas,
        13: _distancia,
        19: _muñecos,
        20: _iluminar,
        25: _ceramica,
        26: _toros,
        29: _mate,
        31: _modulos,
        32: _fragmento,
        35: _textil,
        36: _entrelazar,
        40: _dos_espacios,
        41: _eje,
        42: _margen,
        44: _matriz,
        45: _bandeja,
        47: _secuencia,
        50: _asistencia,
    }
    if n in esquemas:
        esquemas[n](p)
    elif n in {9, 14, 24, 48}:
        _encuadre(p, n)
    elif n in {3, 7, 12, 18, 21, 30, 37, 39, 51}:
        _ficha(p, partes, simbolos)
    elif n in {5, 11, 16, 22, 28, 33, 49, 53}:
        _bifurcar(p, partes, simbolos)
    elif n in {4, 17, 23, 34, 46, 54}:
        _globos(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, n in {10, 27, 38, 43})
    p.cap(ficha["diagram"]["title"])
    return p.out()
