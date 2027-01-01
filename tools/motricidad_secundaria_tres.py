"""Relaciones de espacio, tiempo y movimiento en Educación Física de tercero de secundaria."""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09efm.json"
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
    p.dot(110, 207, 24, blanco)
    _simbolo(p, 110, 207, simbolos[-1], 34)
    p.text(389, 216, partes[-1]["label"] + " · " + partes[-1]["detail"], 24, blanco, True, 494)


def _etiquetas(p, *textos):
    ancho = 646 / len(textos)
    for i, s in enumerate(textos):
        x = 37 + ancho * i
        p.box(x, 190, ancho - 6, 48, fondos[i], 10)
        p.text(x + ancho / 2 - 3, 221, s, 21, colores[i], True, ancho - 20)


def _recta(p, n):
    marcas = {
        2: list(range(1, 9)),
        9: list(range(5, 12)),
        18: list(range(4, 11)),
        11: list(range(1, 8)),
        20: list(range(1, 7)),
    }[n]
    ancho = 585 / (len(marcas) - 1)

    def x(a):
        return 65 + (a - marcas[0]) * ancho

    fondo = {
        2: {2: 0, 6: 1, 7: 3},
        9: {6: 3, 8: 1, 10: 0},
        18: {6: 0, 7: 1, 8: 1, 9: 3, 10: 3},
        11: {4: 0, 5: 1, 6: 1},
        20: {3: 0, 4: 1, 5: 3},
    }[n]
    for v in marcas:
        p.box(x(v) - 30, 78, 60, 54, fondos[fondo[v]] if v in fondo else "#e5ebf0", 12)
        p.text(x(v), 114, v, 26, colores[fondo[v]] if v in fondo else gris)
    a, b, c, t = {
        2: (2, 6, 7, "Inicio en 2 · Meta en 6 · La primera llegada fue 7"),
        9: (6, 8, 10, "Dos espacios a cada lado de la referencia 8"),
        18: (6, 8, 9, "Recepción en 6 · Margen de 7 a 8 · Franja desde 9"),
        11: (4, 6, 5, "Dos intervalos de viaje · Salida en 4 y llegada en 6"),
        20: (3, 4, 5, "Al detenerse en 4, la receptora ya no llegará a 5"),
    }[n]
    p.arrow(x(a), 55, x(b), 55, verde, 4)
    if n == 9:
        p.arrow(x(c), 55, x(b) + 12, 55, azul, 4)
    if n in (2, 20):
        p.arrow(x(a), 155, x(c), 155, rojo, 4)
    if n == 18:
        p.line((x(8) + x(9)) / 2, 38, (x(8) + x(9)) / 2, 167, rojo, 5)
    _pie(p, t)


def _cuadricula(p):
    for c, l in enumerate("ABC"):
        x = 136 + c * 80
        p.text(x, 48, l, 22, tinta)
        for i in (1, 2, 3):
            y = 207 - (i - 1) * 59
            u = {(1, 2): 1, (1, 1): 0, (2, 2): 3}.get((c, i))
            p.box(x - 38, y - 27, 75, 54, fondos[u] if u != None else "#edf1f4", 4)
            if u != None:
                p.text(x, y + 7, l + str(i), 23, colores[u])
            if c == 0:
                p.text(69, y + 6, str(i), 22, gris)
    for i, (titulo, j) in enumerate(
        [("B2 · Meta", 1), ("B1 · Llegada corta", 0), ("C2 · A la derecha", 3)]
    ):
        p.dot(379, 84 + i * 50, 11, colores[j])
        p.text(411, 92 + i * 50, titulo, 22, colores[j], True, 246, "start")


def _opciones(p, n):
    a, textos = {
        7: (0, ["Izquierda", "Recibir", "Derecha"]),
        10: (-1, ["Confirmada", "Esperar", "Posible"]),
        13: (1, ["Otra salida", "Control", "Compañera"]),
    }[n]
    p.box(226, 101, 268, 71, fondos[1], 11)
    p.text(360, 145, textos[1], 26, verde)
    p.arrow(360, 27, 360, 90, tinta, 5)
    for j in [-1, 1]:
        x = 360 + 218 * j
        c = verde if j == a else azul if not a else gris
        p.box(x - 100, 36, 200, 55, fondos[1] if c == verde else fondos[0], 12)
        p.text(x, 70, textos[1 + j], 23, c)
        p.arrow(360 + 57 * j, 111, x, 97, c, 4)
    _pie(
        p,
        {
            7: "Primero, control · Después, dirección",
            10: "La posición nueva permite elegir la izquierda",
            13: "Un toque corto deja preparado el pase lateral",
        }[n],
    )


def _campo(p, n):
    p.box(92, 24, 536, 218, fondos[1], 8, verde, 3)
    if n == 14:
        p.line(360, 28, 360, 236, blanco, 5)
        p.line(94, 132, 626, 132, tinta, 6)
        for i, x in enumerate([153, 563]):
            for y in [65, 218]:
                p.text(x, y, ["Sol", "Luna"][i], 20, verde)
        p.dot(469, 197, 13, azul)
        p.arrow(453, 186, 249, 68, azul)
        p.dot(237, 61, 12, rojo)
        p.text(534, 176, "Contacto", 18, azul)
        p.text(298, 52, "Meta", 18, rojo)
    elif n == 15:
        p.dot(200, 145, 14, azul)
        p.dot(526, 190, 14, lila)
        p.arrow(219, 138, 355, 82, azul, 5)
        p.arrow(506, 176, 392, 85, lila, 5)
        p.dot(374, 73, 14, verde)
        p.text(374, 50, "Segundo contacto", 20, verde)
        p.text(201, 189, "Pilar", 22, azul)
        p.text(540, 225, "Rosa", 22, lila)
    elif n == 16:
        p.box(308, 27, 104, 211, fondos[4], 2)
        p.dot(205, 138, 14, azul)
        p.arrow(223, 129, 339, 100, azul)
        p.dot(360, 94, 13, pardo)
        p.dot(514, 145, 14, lila)
        for x, y, t, c in [
            (360, 57, "Franja común", pardo),
            (205, 185, "Sonia", azul),
            (514, 188, "Matías", lila),
            (514, 214, "Apoyo", gris),
        ]:
            p.text(x, y, t, 21, c)
    elif n == 19:
        for x, y, t, c in [
            (409, 56, "Joel", azul),
            (409, 134, "Eva", rojo),
            (409, 209, "Ana antes", gris),
            (180, 209, "Ana", verde),
        ]:
            p.dot(x, y, 14, c)
            p.text(x + 28, y + 6, t, 21, c, True, 160, "start")
        p.elem(
            "line", x1=409, x2=409, y1=77, y2=190, stroke=gris, stroke_width=2, stroke_dasharray="6 5"
        )
        p.arrow(390, 65, 197, 194, verde, 5)
        p.arrow(389, 209, 274, 209, gris, 3)
    elif n == 21:
        for i, t in enumerate(["Izquierda", "Centro", "Derecha"]):
            x = 186 + 172 * i
            p.box(x - 74, 43, 148, 104, blanco, 7)
            p.text(x, 76, t, 20, colores[i])
        p.dot(186, 109, 15, azul)
        p.arrow(369, 109, 514, 109, lila)
        p.dot(358, 196, 15, verde)
        p.arrow(358, 172, 358, 112, verde)
        p.text(394, 203, "Desde la base", 20, verde, True, 177, "start")
    elif n == 44:
        for i in range(5):
            x = 154 + 103 * i
            p.text(x, 57, i + 1, 19, gris)
            p.dot(x, 96 if i % 2 else 157, 21, verde if i % 2 else azul)
            p.line(x, 185, x, 126 if i % 2 else 181, gris, 2)
        p.text(360, 224, "Vista frontal · Dos filas intercaladas", 21, tinta)


def _bote(p):
    p.line(53, 168, 653, 168, tinta)
    p.path("M83 71 Q171 61 311 166", "none", gris, 5)
    p.box(521, 99, 111, 46, fondos[1], 8)
    p.path("M311 166 Q414 29 575 56", "none", rojo, 5)
    p.path("M311 166 Q434 82 575 121", "none", verde, 5)
    for x, y, c in ((83, 71, gris), (311, 166, pardo), (575, 56, rojo), (575, 121, verde)):
        p.dot(x, y, 11, c)
    p.text(611, 62, "P", 23, rojo)
    p.text(611, 128, "Q", 23, verde)
    _pie(p, "Trayectorias posibles · Q llega dentro de la banda")


def _cuentas(p, filas, total, cierre):
    ancho = 468 / total
    alto = 105 / len(filas)
    for j in range(total):
        x = 204 + ancho * (j + 0.5)
        p.text(x, 48, j + 1, 20, tinta)
    for i, (t, a, b) in enumerate(filas):
        y = 60 + alto * i
        p.text(181, y + alto * 0.5 + 6, t, 20, colores[i], True, 137, "end")
        for j in range(1, total + 1):
            p.box(
                204 + (j - 1) * ancho,
                y,
                ancho - 4,
                alto - 4,
                colores[i] if a <= j <= b else "#e7edf3",
                5,
            )
    _pie(p, cierre)


def _tiempo(p, n):
    if n == 12:
        _cuentas(
            p,
            [("Flecha", 2, 5), ("Quieta", 4, 5), ("Sin apoyo", 5, 5)],
            5,
            "El cierre reúne las condiciones en la cuenta 5",
        )
    elif n == 31:
        _cuentas(
            p,
            [("Cambios", 1, 3), ("Transición", 4, 5), ("Reposo", 6, 8)],
            8,
            "El pulso continúa durante el reposo",
        )
    elif n == 34:
        _cuentas(p, [("Abrir", 1, 3), ("Orientar", 3, 5)], 5, "Dos acciones comparten la cuenta 3")
    elif n == 35:
        _cuentas(
            p,
            [("Propuesta", 1, 2), ("Duda", 3, 4), ("Retorno", 5, 8)],
            8,
            "Se conserva el destino y se amplía la duración",
        )
    elif n == 37:
        _cuentas(
            p,
            [("Río", 1, 2), ("Puente", 2, 3), ("Orilla", 3, 4)],
            4,
            "Cada sector usa dos cuentas · Subir y volver",
        )
    elif n == 38:
        _cuentas(
            p,
            [("Izquierda", 1, 2), ("Centro", 3, 4), ("Derecha", 5, 6)],
            6,
            "Solo un sector activo en cada tramo",
        )
    elif n == 42:
        _cuentas(
            p,
            [("Norte", 3, 3), ("Centro", 4, 4), ("Sur", 5, 5)],
            6,
            "Guardados en 3, 4 y 5 · Inicio de la línea en 6",
        )
    elif n == 43:
        _cuentas(
            p,
            [("Alba", 1, 4), ("Brisa", 3, 6), ("Nube", 5, 8)],
            8,
            "Una frase de cuatro cuentas por grupo",
        )
    elif n == 45:
        _cuentas(
            p,
            [("Propuesta", 1, 2), ("Respuesta", 3, 6), ("Cierre", 7, 10)],
            10,
            "El cierre recoge la duración de la respuesta",
        )
    elif n == 47:
        _cuentas(
            p,
            [("Entrada", 1, 4), ("Acción", 5, 10), ("Guardado", 11, 12), ("Cierre", 13, 16)],
            16,
            "La transición tiene dos cuentas reservadas",
        )


def _hueco(p):
    for i, x in enumerate((143, 360, 577)):
        cantidad = 5 - i
        inicio = x - cantidad * 13
        for j in range(cantidad):
            p.box(inicio + j * 26, 82, 25, 35, fondos[i], 2, colores[i], 1)
        for j in (-1, 1):
            p.box(x + j * (cantidad * 13 + 11) - 7, 56, 14, 87, colores[i], 6)
    _etiquetas(p, "Cinco espacios", "Cuatro espacios", "Tres espacios")


def _altura(p):
    for i, s in enumerate(["Alta", "Media", "Baja"]):
        y = 59 + i * 47
        p.box(165, y - 21, 483, 42, fondos[i], 6)
        p.text(142, y + 7, s, 22, colores[i], True, 97, "end")
    p.arrow(224, 153, 399, 63, azul)
    p.arrow(417, 61, 590, 105, verde)
    p.dot(224, 153, 11, azul)
    _pie(p, "El regreso parcial puede sugerir vacilación")


def _gesto(p, n):
    if n == 33:
        for i, x in enumerate((194, 522)):
            a, b = (x - 97, x + 97) if i == 0 else (x + 97, x - 97)
            p.path(f"M{a} 133 Q{x} -9 {b} 133", "none", colores[i], 6)
            p.dot(a, 134, 10, colores[i])
            p.box(b - 11, 124, 22, 22, colores[i], 3)
            p.text(x, 174, "Inicio a la " + ["izquierda", "derecha"][i], 19, tinta)
        _pie(p, "Dos tiempos para el arco y uno para la pausa")
    elif n == 39:
        for x, alturas in [(191, (63, 152)), (530, (152, 63))]:
            a, b = alturas
            p.line(x, 28, x, 172, gris, 2)
            p.line(x - 119, b, x - 15, a, azul, 15)
            p.line(x + 15, a, x + 119, b, verde, 15)
        _etiquetas(p, "Techo · Centro alto", "Valle · Centro bajo")
    elif n == 40:
        for i, (x, t) in enumerate([(42, 2), (373, 4)]):
            p.box(x, 26, 305, 152, fondos[i], 12)
            p.path(f"M{x+24} 132 Q{x+152} 15 {x+281} 132", "none", colores[i], 5)
            p.dot(x + 152, 74, 10, colores[i])
            p.text(x + 152, 53, f"Cresta en {t}", 20, colores[i])
            p.text(x + 24, 161, "0", 20, gris)
            p.text(x + 281, 161, "6", 20, gris)
        _etiquetas(p, "Río · Sube en 2", "Brisa · Sube en 4")
    elif n in (41, 48):
        p.box(296, 61, 128, 97, fondos[4], 14)
        p.text(360, 116, "Saludo" if n == 41 else "Centro", 23, pardo, True, 109)
        for i, x in enumerate([159, 561]):
            for j in range(3):
                p.box(x - 46, 42 + j * 47, 92, 41, colores[i], 8)
            a = x + (1 - 2 * i) * 114
            b = x + (1 - 2 * i) * 62
            if n == 48:
                a, b = b, a
            p.arrow(a, 105, b, 105, tinta, 5)
        _pie(
            p,
            (
                "El dibujo se revela al abrir dos filas"
                if n == 41
                else "Las tarjetas indican una referencia común"
            ),
        )
    elif n == 46:
        p.dot(192, 99, 58, azul)
        p.box(474, 42, 114, 114, verde, 7)
        _etiquetas(p, "Círculo · Inicio", "Cuadrado · Respuesta")


def _intentos(p):
    for j, t in enumerate(["Intento", "Control", "Oportunidad", "Completa"]):
        p.text(121 + 156 * j, 52, t, 20, tinta, True, 145)
    for i, par in enumerate([(1, 1), (1, 0), (0, 1), (1, 1)]):
        y = 63 + 44 * i
        p.text(120, y + 24, i + 1, 20, gris)
        for j, v in enumerate([*par, all(par)]):
            x = 277 + 156 * j
            p.box(x - 66, y, 132, 36, fondos[1 if v else 3], 6)
            p.text(x, y + 25, "Sí" if v else "No", 20, verde if v else rojo)


def motriz9(clave):
    numero = int(clave)
    ficha = _fichas()[numero]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((numero - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if numero in (2, 9, 11, 18, 20):
        _recta(p, numero)
    elif numero in (7, 10, 13):
        _opciones(p, numero)
    elif numero in (14, 15, 16, 19, 21, 44):
        _campo(p, numero)
    elif numero in (12, 31, 34, 35, 37, 38, 42, 43, 45, 47):
        _tiempo(p, numero)
    elif numero in (33, 39, 40, 41, 46, 48):
        _gesto(p, numero)
    elif numero == 8:
        _cuadricula(p)
    elif numero == 17:
        _bote(p)
    elif numero == 23:
        _intentos(p)
    elif numero == 26:
        _hueco(p)
    elif numero == 27:
        _altura(p)
    elif numero in (4, 6, 29):
        _bifurcar(p, partes, simbolos)
    elif numero in (1, 5, 36):
        _globos(p, partes, simbolos)
    elif numero in (3, 24, 32):
        _ficha(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, True)
    p.cap(ficha["diagram"]["title"])
    return p.out()
