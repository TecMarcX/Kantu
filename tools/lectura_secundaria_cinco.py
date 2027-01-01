"""Esquemas de lectura y literatura de quinto de secundaria."""

import json
from functools import lru_cache as recordar
from pathlib import Path as Ruta

from figures import SVG, gray as gris, ink as tinta, white as blanco

acentos = ("#1b589a", "#0b6d5b", "#6544a4")
fondos = ("#edf4ff", "#e6f5ef", "#f2edfb")
contrastes = {
    9,
    15,
    17,
    19,
    20,
    21,
    23,
    26,
    32,
    34,
    35,
    36,
    38,
    42,
    48,
    49,
    56,
    62,
    63,
}
secuencias = {
    4,
    6,
    8,
    13,
    18,
    22,
    24,
    25,
    28,
    29,
    31,
    41,
    45,
    46,
    47,
    50,
    51,
    52,
    54,
    55,
    61,
}


@recordar(1)
def _diagramas():
    carpeta = Ruta(__file__).resolve().parents[1] / "content" / "peru" / "series"
    fichas = json.loads((carpeta / "g11col.json").read_text(encoding="utf-8"))
    return {ficha["id"][-2:]: ficha["diagram"] for ficha in fichas}


def _tarjeta(lienzo, parte, x, y, ancho, alto, pos):
    color = acentos[pos]
    lienzo.box(x, y, ancho, alto, fondos[pos], 13)
    lienzo.box(x + 17, y + 13, 22, 4, color, 2)
    lienzo.lines(
        x + ancho / 2, y + 45, parte["label"], ancho - 28, 47, 22, color, True, 2
    )
    lienzo.line(x + 17, y + 66, x + ancho - 17, y + 66, color, 1)
    lienzo.lines(
        x + ancho / 2,
        y + (alto + 67) / 2,
        parte["detail"],
        ancho - 26,
        alto - 72,
        20,
        tinta,
        False,
        4,
    )


def _contraste(lienzo, partes):
    for pos in range(2):
        x = 33 + 336 * pos
        _tarjeta(lienzo, partes[pos], x, 83, 318, 143, pos)
        lienzo.path(
            f"M{x + 159} 229 v10 h{168 if pos == 0 else -168} v10", l=gris, lw=2
        )
    _renglon(lienzo, partes[2], 250, 2)


def _ruta(lienzo, partes):
    for pos, parte in enumerate(partes):
        _tarjeta(lienzo, parte, 33 + 228 * pos, 103, 198, 189, pos)
        if pos < 2:
            x = 238 + 228 * pos
            lienzo.path(f"M{x} 191 l12 8 -12 8", l=gris, lw=2)


def _renglon(lienzo, parte, y, pos):
    color = acentos[pos]
    lienzo.box(33, y, 654, 66, fondos[pos], 12)
    lienzo.box(33, y + 6, 5, 54, color, 2)
    lienzo.lines(144, y + 34, parte["label"], 191, 49, 22, color, True, 2)
    lienzo.line(250, y + 13, 250, y + 53, color, 1)
    lienzo.lines(462, y + 34, parte["detail"], 403, 49, 21, tinta, False, 2)


def lectura_cinco(clave):
    diagrama = _diagramas()[clave]
    partes = diagrama["items"]
    numero = int(clave)
    esquema = SVG(0)
    esquema.box(16, 16, 688, 312, blanco, 20, "#c1d0e2", 1)
    esquema.lines(360, 51, diagrama["title"], 631, 44, 27, tinta, True, 2)
    if numero in contrastes:
        _contraste(esquema, partes)
    elif numero in secuencias:
        _ruta(esquema, partes)
    else:
        for pos, parte in enumerate(partes):
            _renglon(esquema, parte, 84 + 78 * pos, pos)
    return esquema.out()
