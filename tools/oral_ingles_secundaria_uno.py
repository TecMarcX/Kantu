"""Esquemas y diálogos originales para práctica oral del inglés, 1.º de secundaria.

Los textos y pictogramas se toman de la ficha de cada conversación.
"""

from pathlib import Path as Ruta
from functools import lru_cache as recordar
import json
from figures import SVG, drawicon as icono, ink as tinta, white as blanco, gray as gris, B as fondos

colores = ("#185595", "#087360", "#604099", "#a33923", "#844813")
estilos = {
    1: "p",
    2: "v",
    3: "f",
    4: "m",
    5: "p",
    6: "f",
    7: "v",
    8: "o",
    9: "m",
    10: "v",
    11: "f",
    12: "e",
    13: "t",
    14: "p",
    15: "m",
    16: "v",
    17: "f",
    18: "g",
    19: "m",
    20: "v",
    21: "f",
    22: "r",
    23: "t",
    24: "f",
    25: "f",
    26: "v",
    27: "t",
    28: "p",
    29: "f",
    30: "v",
    31: "m",
    32: "v",
    33: "p",
    34: "m",
    35: "r",
    36: "f",
    37: "v",
    38: "t",
    39: "f",
    40: "m",
    41: "p",
    42: "g",
}


def _simbolo(lienzo, x, y, signo, tamano):
    if not icono(lienzo, x, y, signo, tamano):
        raise ValueError(f"El símbolo {signo} no está disponible en el material local")


def _personaje(lienzo, x, y, turno, tono):
    """Miradas enfrentadas y expresiones acordes a la situación."""
    piel = (("#f5c39f", "#f0ac76"), ("#d69c76", "#a96144"), ("#98603e", "#77452e"))[tono % 3]
    cabello = ("#3d3033", "#53372f", "#2e2e39")[(tono + 1) % 3]
    lienzo.dot(x, y, 44, fondos[turno])
    lienzo.path(f"M{x-34} {y+36} q 34 -40 68 0 q -34 16 -68 0 Z", colores[turno])
    lienzo.box(x - 9, y + 8, 18, 19, piel[1], 4)
    lienzo.oval(x, y - 7, 27, 29, cabello)
    lienzo.oval(x, y - 3, 24, 25, piel[0])
    lienzo.path(f"M{x-24} {y-9} q 0 -25 24 -23 q 25 0 25 24 q -16 -1 -20 -13 q -11 13 -29 12 Z", cabello)
    if tono % 2 == 0:
        for j, h in enumerate([3, 0, 3, 0, 4]):
            lienzo.dot(x - 19 + 9.5 * j, y - 28 + h, 7.8, cabello)
    for desplazamiento in (-10, 10):
        lienzo.dot(x + desplazamiento + (2 if turno == 0 else -2), y - 1, 2.6, "#362e2b")
    curva = 2 if turno else 1
    lienzo.path(f"M{x-6} {y+10} q6 {curva} 12 0", "none", "#532820", 2)


def _conversacion(lienzo, numero, parlamentos, simbolos):
    for j, linea in enumerate(parlamentos):
        nombre, frase = linea.split(" — ", 1)
        x = 81 if j == 0 else 639
        centro = 394 if j == 0 else 326
        inicio = centro - 247
        y = 72 + 119 * j
        _personaje(lienzo, x, y, j, numero + j)
        fondo = fondos[j]
        lienzo.box(inicio, y - 51, 494, 102, fondo, 21)
        lienzo.path(("M151 62 L127 79 L160 83Z" if not j else "M567 177 L593 194 L565 204Z"), fondo)
        lienzo.text(inicio + 24, y - 20, nombre, 20, colores[j], True, 365, "start")
        lienzo.dot(inicio + 459, y - 30, 16, blanco)
        _simbolo(lienzo, inicio + 459, y - 30, simbolos[j], 21)
        lienzo.lines(centro, y + 14, frase, 444, 58, 22, tinta, True, 2)


@recordar(maxsize=1)
def _leer_conversaciones():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g07ino.json"
    return {f["id"]: f for f in json.loads(ruta.read_text(encoding="utf-8"))}


def _tarjetas(lienzo, elementos, simbolos, conectar):
    for j, (elemento, signo) in enumerate(zip(elementos, simbolos, strict=True)):
        x = 138 + j * 222
        lienzo.box(x - 104, 23, 208, 215, fondos[j], 14)
        lienzo.dot(x, 76, 41, blanco)
        if signo == "🏝️":
            # Plataforma flotante de totora y casas, inspiradas en la fotografía del lago.
            lienzo.line(x - 31, 96, x + 31, 96, colores[0], 3)
            lienzo.line(x - 19, 103, x + 23, 103, "#5397bd", 2)
            lienzo.box(x - 32, 84, 64, 9, "#bc8836", 2)
            for centro, y in ((x - 14, 66), (x + 13, 58)):
                lienzo.box(centro - 11, y, 22, 84 - y, "#eed498", 2)
                lienzo.path(f"M{centro-13} {y+4} l13 -18 13 18 Z", "#ad7939")
                lienzo.box(centro - 4, 75, 8, 9, "#75522c", 1)
        elif signo == "🏖️":
            lienzo.dot(x, 76, 32, "#4a93c1")
            lienzo.path(f"M{x} 44 a32 32 0 0 0 0 64 q28 -14 12 -27 q-10 -11 -12 -37 Z", "#ffda86")
            lienzo.path(f"M{x} 44 q-7 16 4 31 q11 18 -4 33 a32 32 0 0 1 0 -64 Z", "#ab743d")
        else:
            _simbolo(lienzo, x, 76, signo, 55)
        lienzo.lines(x, 148, elemento["label"], 191, 56, 23, colores[j], True, 2)
        lienzo.lines(x, 204, elemento["detail"], 190, 58, 20, tinta, False, 2)
        if j and conectar:
            lienzo.arrow(x - 134, 76, x - 88, 76, gris, 4)


def _bloques(lienzo, elementos, simbolos):
    for j, (elemento, signo) in enumerate(zip(elementos, simbolos, strict=True)):
        y = 55 + 76 * j
        lienzo.box(39, y - 33, 643, 66, fondos[j], 12)
        lienzo.dot(81, y, 25, blanco)
        _simbolo(lienzo, 81, y, signo, 37)
        lienzo.lines(267, y, elemento["label"], 300, 60, 23, colores[j], True, 2)
        lienzo.line(434, y - 19, 434, y + 19, blanco, 3)
        lienzo.lines(555, y, elemento["detail"], 222, 60, 20, tinta, False, 2)


def _asientos(lienzo):
    lienzo.box(528, 35, 130, 182, "#d0e2fb", 3, colores[0], 3)
    lienzo.box(544, 51, 97, 54, blanco, 4)
    lienzo.text(592, 86, "Door", 22, colores[0])
    lienzo.dot(552, 146, 8, colores[0])
    for j, (rotulo, detalle) in enumerate(
        (("For my friend", "Reservado"), ("By the door", "Disponible"))
    ):
        x = 153 + 237 * j
        lienzo.box(x - 66, 34, 132, 91, colores[j], 19)
        lienzo.box(x - 82, 112, 164, 29, fondos[j], 7, colores[j], 3)
        for lado in (-1, 1):
            lienzo.line(x + lado * 66, 142, x + lado * 66, 158, colores[j], 5)
        if j == 0:
            _simbolo(lienzo, x, 84, "🧥", 77)
        else:
            lienzo.text(x, 89, "Free", 26, blanco)
        lienzo.text(x, 193, rotulo, 24, colores[j])
        lienzo.text(x, 224, detalle, 21, tinta, False)


def _dos_grupos(lienzo, n):
    datos = {
        8: (("These pencils", "Estos lápices", "✏️"), ("Those markers", "Esos plumones", "🖍️")),
        9: (("An atlas", "Para Rosa", "📘"), ("Notebooks", "Para Ben", "📚")),
        12: (("The blue box", "¿La caja?", "📦"), ("The blue folder", "El fólder", "📁")),
    }
    for j, (frase, detalle, signo) in enumerate(datos[n]):
        x = 199 + 324 * j
        lienzo.box(x - 151, 25, 302, 211, fondos[j], 15)
        if n == 12:
            if not j:
                lienzo.box(x - 45, 55, 90, 69, colores[0], 4)
                lienzo.box(x - 50, 48, 100, 17, "#317ec7", 4)
                lienzo.line(x - 45, 67, x + 45, 67, blanco, 2)
            else:
                lienzo.path(f"M{x-53} 124 v-77 h44 l11 10 h51 v67 Z", colores[0])
                lienzo.path(f"M{x-53} 124 l10 -48 h101 l-8 48 Z", "#327dca")
        elif n == 8:
            if j:
                lienzo.box(x - 51, 30, 102, 76, blanco, 7, colores[0], 3)
                lienzo.line(x, 30, x, 104, colores[0], 3)
                lienzo.line(x - 50, 64, x + 50, 64, colores[0], 3)
            if j:
                for k, tono in enumerate((colores[3], colores[0])):
                    centro = x - 79 + 158 * k
                    for desplazamiento in (-11, 11):
                        lienzo.box(centro + desplazamiento - 8, 82, 16, 50, tono, 3)
                        lienzo.box(centro + desplazamiento - 8, 94, 16, 21, blanco, 2, tono, 2)
                    lienzo.text(centro, 67, ("Red", "Blue")[k], 17, tono)
                lienzo.arrow(x - 122, 81, x - 122, 43, colores[3], 3)
                lienzo.arrow(x + 122, 43, x + 122, 81, colores[0], 3)
            else:
                for k in (-1, 1):
                    _simbolo(lienzo, x + 32 * k, 87, signo, 60)
        else:
            _simbolo(lienzo, x, 83, signo, 80)
        lienzo.text(x, 165, frase, 25, colores[j], True, 271)
        lienzo.text(x, 207, detalle, 22, tinta, False, 276)
    if n == 12:
        lienzo.line(559, 174, 649, 174, colores[1], 3)


def _ropa(lienzo, n):
    if n == 7:
        for j, (rasgo, propietario) in enumerate(
            (("With the star", "Rosa's"), ("Plain", "«Mine» (Andrés)"))
        ):
            x = 197 + 326 * j
            lienzo.box(x - 152, 24, 304, 215, fondos[j], 15)
            lienzo.path(f"M{x-60} 114 Q{x-61} 42 {x-2} 42 Q{x+56} 42 {x+56} 114 Z", colores[0])
            lienzo.path(f"M{x-59} 109 H{x+55} l29 15 Q{x+41} 144 {x-14} 120 Z", "#347dcc")
            if j == 0:
                lienzo.star(x + 11, 81, 21)
            lienzo.text(x, 171, rasgo, 24, colores[j])
            lienzo.text(x, 210, propietario, 24, tinta)
    else:
        for j, (rotulo, detalle) in enumerate((("Longer", "Cotton"), ("Shorter", "Wool"))):
            x = 197 + 326 * j
            lienzo.box(x - 152, 24, 304, 215, fondos[j], 15)
            largo = 232 - 80 * j
            lienzo.box(x - largo / 2, 49, largo, 70, "#d87013", 6)
            for direccion in (-1, 1):
                extremo = x + direccion * largo / 2
                for k in range(8):
                    y = 54 + k * 8
                    lienzo.line(extremo, y, extremo + direccion * 11, y, "#ae5309", 3)
                if j == 1:
                    for k in (16, 33):
                        centro = extremo - direccion * k
                        lienzo.box(centro - 4, 49, 8, 70, blanco, 0)
            lienzo.text(x, 167, rotulo, 24, colores[j])
            lienzo.text(x, 208, detalle, 23, tinta)


def _horario(lienzo):
    lienzo.text(360, 51, "Leo puede llegar a las tres y media", 25)
    lienzo.line(91, 154, 629, 154, gris, 4)
    lienzo.box(225.5, 112, 403.5, 39, fondos[1], 0)
    lienzo.text(423, 139, "Después de llegar y hasta la salida", 19, colores[1])
    for j, valor in enumerate(("3:00", "3:30", "4:00", "4:30", "5:00")):
        x = 91 + 134.5 * j
        lienzo.line(x, 148, x, 166, tinta, 3)
        lienzo.text(x, 196, valor, 23, tinta)
        if j in (1, 4):
            lienzo.dot(x, 154, 9, colores[1])
    lienzo.text(225, 98, "Half past three", 22, colores[0])
    lienzo.text(603, 98, "By five", 22, colores[0])
    lienzo.text(360, 230, "Hora de la tarde", 18, gris, False)


def _circuitos(lienzo):
    for j, (nombre, valor, detalle, tono) in enumerate(
        (
            ("Orange", 140, "Shortest", "#c65506"),
            ("Blue", 225, "Longer than orange", colores[0]),
            ("Green", 310, "Longest", colores[1]),
        )
    ):
        y = 49 + 66 * j
        lienzo.text(137, y + 7, nombre, 23, tono, True, 105, "end")
        lienzo.box(153, y - 16, valor, 32, tono, 16)
        lienzo.line(170, y, 153 + valor - 17, y, blanco, 2)
        lienzo.text(581, y + 7, detalle, 21, tono, True, 211)
    lienzo.text(360, 229, "Orden ilustrativo, sin medidas en metros", 19, gris, False)


def _marcador(lienzo):
    for k, (rotulo, marcas) in enumerate(
        (("At halftime", ("Tigers", "Bears")), ("In the end", ("Bears won", "by two points")))
    ):
        x = 191 + 338 * k
        lienzo.box(x - 150, 26, 300, 210, tinta, 19)
        lienzo.text(x, 70, rotulo, 25, "#98dfda")
        if not k:
            for j, marca in enumerate(marcas):
                lienzo.text(x - 69 + 138 * j, 116, marca, 22, blanco)
                lienzo.text(x - 69 + 138 * j, 186, (20, 16)[j], 53, "#ffe1a0")
        else:
            lienzo.text(x, 128, marcas[0], 30, "#ffe1a0")
            lienzo.text(x, 174, marcas[1], 24, blanco)
            lienzo.text(x, 211, "Margen de victoria", 18, "#98dfda")


def _bolsas(lienzo):
    for j in range(3):
        x = 154 + j * 206
        lienzo.oval(x, 87, 50, 55, colores[j])
        lienzo.oval(x, 87, 43, 48, blanco)
        lienzo.box(x - 88, 68, 176, 125, fondos[j], 18, colores[j], 3)
        for k in range(6):
            cx = x + (k % 3 - 1) * 49
            cy = 107 + k // 3 * 51
            lienzo.dot(cx, cy, 18, "#ff971b", "#a3440a", 1.5)
            lienzo.oval(cx + 8, cy - 18, 9, 4, colores[1])
        lienzo.text(x, 225, "Six oranges", 22, colores[j])


def oral7(clave):
    """Esquema de apoyo para una conversación de primero de secundaria."""
    n = int(clave)
    ficha = _leer_conversaciones()[f"g07ino{n:02d}"]
    simbolos = ficha["iconos"]
    elementos = ficha["diagram"]["items"]
    estilo = estilos[n]
    lienzo = SVG((n - 1) // 6 % 5)
    lienzo.box(18, 10, 684, 241, blanco, 16)
    if n == 3:
        _asientos(lienzo)
    elif n in (8, 9, 12):
        _dos_grupos(lienzo, n)
    elif n in (7, 10):
        _ropa(lienzo, n)
    elif n == 21:
        _horario(lienzo)
    elif n == 22:
        _circuitos(lienzo)
    elif n == 23:
        _marcador(lienzo)
    elif n == 35:
        _bolsas(lienzo)
    elif estilo in ("p", "m", "f"):
        inicio = {"p": 0, "m": 1, "f": 2}[estilo]
        frases = ficha["sections"][0]["text"].splitlines()[inicio : inicio + 2]
        _conversacion(lienzo, n, frases, (ficha["icono"], simbolos[2]))
    elif estilo == "g":
        _bloques(lienzo, elementos, simbolos)
    elif estilo in ("v", "t"):
        _tarjetas(lienzo, elementos, simbolos, estilo == "t")
    else:
        raise ValueError("Esquema desconocido")
    lienzo.cap(ficha["diagram"]["title"])
    return lienzo.out()
