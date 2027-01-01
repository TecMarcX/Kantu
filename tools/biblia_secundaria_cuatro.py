"""Interpretación de fuentes en Educación Religiosa de cuarto de secundaria."""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10erb.json"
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


def _marcas(p, datos, nota):
    p.line(133, 101, 587, 101, gris, 4)
    for i, (a, b) in enumerate(datos):
        x = 133 + 227 * i
        p.box(x - 98, 27, 196, 46, fondos[i], 12)
        p.text(x, 58, a, 24, colores[i], True, 182)
        p.dot(x, 101, 19, colores[i])
        p.dot(x, 101, 12, blanco)
        p.lines(x, 148, b, 205, 54, 21, tinta, True, 2)
    _pie(p, nota)


def _movimiento(p, datos):
    for punto in ((251, 78, 300, 118), (422, 118, 470, 78)):
        p.arrow(*punto, gris, 5)
    for i, (x, y, r, leyenda) in enumerate(datos):
        p.box(x - 103, y - 25, 206, 53, fondos[i], 13)
        p.text(x, y + 11, r, 24, colores[i], True, 188)
        p.text(x, y + 57, leyenda, 21, tinta, True, 212)


def _cuotas(p):
    for i, cantidad in enumerate((20, 30, 50)):
        x, y = 179, 30 + i * 53
        p.text(102, y + 26, str(cantidad) + " uds.", 22, tinta, True, 124)
        ancho = cantidad * 1.52
        for j in range(5):
            p.box(x + j * ancho, y, ancho - 4, 36, colores[i] if not j else fondos[i], 5)
        p.text(624, y + 26, "Da " + str(cantidad // 5), 23, colores[i], True, 93)
    _pie(p, "Se entrega la parte oscura de cada barra · 4 + 6 + 10 = 20")


def _jornales(p):
    for i in range(8):
        x = 78 + 80 * i
        p.dot(x, 65, 31, verde if i < 6 else rojo)
        p.text(x, 73, "65", 24, blanco)
        p.text(x, 128, str(i + 1), 21, gris)
    p.line(49, 148, 509, 148, verde, 7)
    p.line(530, 148, 664, 148, rojo, 7)
    _etiquetas(p, "8 jornadas", "S/ 390 pagados", "S/ 130 pendientes")


def _grilla(p):
    for fila in range(4):
        for columna in range(10):
            x = 55 + 38 * columna
            y = 46 + 40 * fila
            p.dot(x, y, 14, verde if fila < 3 else blanco, verde, 3)
    p.box(446, 37, 231, 136, fondos[0], 12)
    for i, texto in enumerate(("40 lugares", "30 ocupados", "10 sin ocupar")):
        p.text(561, 69 + 41 * i, texto, 23, tinta, True, 216)
    _pie(p, "Para explicar las ausencias se necesitan más datos.")


def _cosecha(p):
    for i, leyenda in enumerate(("Amanecer", "Atardecer")):
        y = 55 + 75 * i
        p.text(131, y + 9, leyenda, 25, colores[i], True, 164)
        for j in range(6 - i * 2):
            x = 271 + j * 72
            p.dot(x, y, 26, "#fff6d2", pardo, 3)
            p.text(x, y + 9, "1", 26, pardo)
    _pie(p, "Ejemplo hipotético · Cada círculo equivale a un denario.")


def _calendario(p):
    for i in range(7):
        for j in range(7):
            p.dot(64 + 47 * j, 34 + 23 * i, 9, colores[i % 3])
    p.box(400, 31, 273, 147, fondos[4], 17)
    p.text(536, 76, "7 × 7 = 49", 28, pardo, True, 245)
    p.text(536, 118, "Año siguiente", 23, tinta)
    p.text(536, 151, "Jubileo · 50", 26, pardo)
    _pie(p, "Un punto por año · Siete grupos de siete años")


def _pesaje(p):
    for i, (marca, unidades) in enumerate((("Anuncio", 10), ("Entrega", 8))):
        y = 39 + i * 77
        p.text(115, y + 30, marca, 24, colores[i])
        for j in range(10):
            p.box(198 + j * 37, y, 31, 44, colores[i] if j < unidades else blanco, 5, colores[i], 2)
        p.text(622, y + 30, str(unidades * 100) + " g", 22, tinta, True, 118)
    _pie(p, "S/ 10 por 800 g equivale a S/ 12,50 por kilogramo.")


def _geometria(p):
    p.box(38, 27, 644, 147, "#fff4e4", 16)
    for x, y, a, b, color in [
        (101, 112, 52, 48, pardo),
        (178, 73, 71, 87, "#653614"),
        (297, 132, 50, 28, "#c48246"),
        (430, 91, 47, 69, "#ab6530"),
        (532, 92, 61, 68, "#734528"),
        (481, 128, 44, 32, "#c78d50"),
    ]:
        p.box(x, y, a, b, color, 3)
        p.path(f"M{x} {y-4} l{a/2} {-a/2} {a/2} {a/2}Z", color)
    p.arrow(371, 97, 410, 97, pardo)
    _pie(p, "Ejemplo de agrupación libre · Esquema para interpretar")


def _dos_casas(p):
    for i in range(2):
        x = 190 + 340 * i
        p.box(x - 103, 104, 206, 57, fondos[i], 3)
        p.path(f"M{x-117} 103 L{x} 46 L{x+117} 103Z", colores[i])
        p.box(x - 22, 114, 44, 47, colores[i], 3)
        for k in [-1, 1]:
            p.box(x + k * 64 - 14, 115, 28, 24, blanco, 3)
        if i:
            for k in range(13):
                p.dot(x - 96 + 16 * k, 171, 6, "#dfb972")
        else:
            p.box(x - 118, 161, 236, 17, gris, 5)
    _etiquetas(p, "Roca · Lleva a la práctica", "Arena · Solo escucha")


def _bandeja(p):
    p.oval(350, 114, 211, 58, "#efe0bc")
    for i in range(5):
        x = 223 + i * 63
        p.oval(x, 91, 25, 18, "#ce822b")
        p.path(f"M{x-9} 92 q10 -15 21 -12", "none", "#ffe7b6", 4)
    for x in (284, 416):
        _simbolo(p, x, 134, "🐟", 47)
    _pie(p, "Antes del reparto · 5 panes y 2 peces (Marcos 6, 38)")


def _rectificar(p):
    for i, (hora, detalle) in enumerate(
        (("2 p. m.", "Rectificación"), ("4 p. m.", "Hora errada"), ("5 p. m.", "Hora vigente"))
    ):
        x = (92, 444, 620)[i]
        if i != 2:
            p.line(x, 110, ((444, 620)[i]), 110, gris, 4)
        p.text(x, 61, hora, 26, colores[i])
        p.dot(x, 110, 18, (azul, rojo, verde)[i])
        p.text(x, 163, detalle, 21, tinta, True, 157)
    _pie(p, "El aviso se corrige antes de la primera hora publicada.")


def biblia10(clave):
    """Devuelve el esquema de una fuente o de un caso de la serie de cuarto."""
    n = int(clave)
    f = _fichas()[n]
    partes = f["diagram"]["items"]
    simbolos = f["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    medidas = {
        7: _calendario,
        9: _pesaje,
        12: _grilla,
        13: _cosecha,
        18: _dos_casas,
        26: _cuotas,
        31: _jornales,
        41: _bandeja,
        44: _geometria,
        52: _rectificar,
    }
    fechas = {
        32: ("Romanos", "1963", "1965", "La disposición personal y las condiciones de una paz justa"),
        36: ("Mateo", "1975", "2013", "Nuevas formas de expresión y memoria compartida"),
        37: ("Antioquía", "1551", "2026", "Un episodio antiguo y dos fechas de la historia agustina"),
        38: ("1591", "2025", "2026", "Seminario Santo Toribio · Lima"),
        42: ("Lucas", "2025", "2026", "De la invitación a compartir a las jornadas en Lima"),
        47: (
            "Lucas",
            "2 de febrero",
            "2014",
            "La fiesta puneña es anterior al reconocimiento de la Unesco",
        ),
    }
    if n in medidas:
        medidas[n](p)
    elif n in fechas:
        a, b, c, nota = fechas[n]
        ramas = [r["detail"] for r in partes]
        if n == 42:
            ramas = ["Compartir", "Novena jornada", "Décima jornada"]
        if n == 47:
            ramas = ["Viaje por la Pascua", "Día central en Puno", "Reconocimiento"]
        _marcas(p, zip((a, b, c), ramas), nota)
    elif n == 21:
        _movimiento(
            p,
            [
                (141, 59, "Cristo", "Elige servir"),
                (354, 150, "Servidor", "Se humilla"),
                (579, 59, "Dios", "Exalta a Cristo"),
            ],
        )
    elif n in (2, 4, 14, 16, 22, 27, 28, 34, 53, 54):
        _globos(p, partes, simbolos)
    elif n in (8, 10, 15, 17, 24, 29, 35, 39, 45, 49):
        _bifurcar(p, partes, simbolos)
    elif n in (3, 6, 11, 23, 30, 40, 43, 46, 48, 50, 51):
        _ficha(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, n not in (20, 33))
    p.cap(f["diagram"]["title"])
    return p.out()
