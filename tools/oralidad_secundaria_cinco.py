"""Ilustra comparaciones, acuerdos y turnos en Comunicación oral de 5.º."""

from functools import lru_cache
import json
from pathlib import Path

from figures import B as fondos
from figures import SVG as Lienzo
from figures import drawicon, gray as gris, ink as tinta, white as blanco

colores = ("#245cac", "#08755d", "#6944a4")


@lru_cache(maxsize=1)
def esquemas():
    archivo = Path(__file__).resolve().parents[1] / "content/peru/series/g11coo.json"
    return {ficha["id"][-2:]: ficha for ficha in json.loads(archivo.read_text(encoding="utf-8"))}


def secuencia(lienzo, partes, iconos):
    for indice, (parte, icono) in enumerate(zip(partes, iconos, strict=True)):
        x = 136 + 224 * indice
        color = colores[indice]
        lienzo.box(x - 99, 33, 198, 209, fondos[indice], 17)
        lienzo.dot(x, 88, 37, blanco)
        if not drawicon(lienzo, x, 88, icono, 50):
            lienzo.dot(x, 88, 12, color)
        lienzo.lines(x, 146, parte["label"], 168, 68, 23, color, n=2)
        lienzo.lines(x, 197, parte["detail"], 175, 68, 21, tinta, False, n=3)
        if indice < 2:
            lienzo.arrow(x + 100, 88, x + 124, 88, gris, 3)


def turnos(lienzo, partes, iconos):
    for indice, (parte, icono) in enumerate(zip(partes, iconos, strict=True)):
        y = 27 + 76 * indice
        color = colores[indice]
        derecha = indice == 1
        x = 47 if derecha else 127
        lienzo.box(x, y, 546, 61, fondos[indice], 17)
        if derecha:
            lienzo.path(f"M{x + 538} {y + 19}l30 12l-30 12Z", fondos[indice])
            centro = 647
        else:
            lienzo.path(f"M{x + 8} {y + 19}l-30 12l30 12Z", fondos[indice])
            centro = 73
        lienzo.dot(centro, y + 31, 27, blanco, color, 2)
        if not drawicon(lienzo, centro, y + 31, icono, 35):
            lienzo.dot(centro, y + 31, 8, color)
        lienzo.lines(x + 116, y + 30, parte["label"], 205, 55, 22, color, n=2)
        lienzo.line(x + 231, y + 12, x + 231, y + 49, blanco, 3)
        lienzo.lines(x + 385, y + 30, parte["detail"], 285, 56, 21, tinta, False, n=2)


def contraste(lienzo, partes):
    for indice, parte in enumerate(partes[:2]):
        x = 196 + 328 * indice
        color = colores[indice]
        lienzo.box(x - 146, 39, 292, 119, fondos[indice], 16)
        lienzo.lines(x, 72, parte["label"], 266, 50, 24, color, n=2)
        lienzo.lines(x, 120, parte["detail"], 265, 49, 22, tinta, False, n=2)
        lienzo.path(f"M{x} 158v18h{360 - x}v16", "none", color, 3)
    cierre = partes[2]
    lienzo.box(52, 187, 616, 57, tinta, 16)
    lienzo.lines(199, 215, cierre["label"], 244, 51, 22, blanco, n=2)
    lienzo.line(333, 197, 333, 234, blanco, 2)
    lienzo.lines(493, 215, cierre["detail"], 290, 53, 21, blanco, False, n=2)


def barras(lienzo, grupos, maximo, unidad):
    origen = 200
    ancho = 351
    for indice, (nombre, valor, rotulo) in enumerate(grupos):
        y = 47 + 58 * indice
        color = colores[indice]
        lienzo.text(112, y + 22, nombre, 21, tinta, w=151)
        lienzo.box(origen, y, ancho, 29, "#edf2f7", 4)
        lienzo.box(origen, y, ancho * valor / maximo, 29, color, 4)
        lienzo.text(614, y + 23, rotulo, 23, color, w=103)
    base = 47 + 58 * (len(grupos) - 1) + 47
    lienzo.line(origen, base, origen + ancho, base, gris, 2)
    lienzo.text(origen, base + 23, "0", 16, gris)
    lienzo.text(origen + ancho, base + 23, f"{maximo}{unidad}", 16, gris)


def anomalía(lienzo):
    inicio, final = 167, 560
    lienzo.arrow(inicio, 124, final, 124, colores[1], 5)
    lienzo.dot(inicio, 124, 12, colores[0])
    lienzo.text(362, 93, "+9 °C respecto de la referencia", 24, colores[1])
    lienzo.text(inicio, 172, "Valor de referencia", 23, tinta)
    lienzo.text(final, 172, "Valor observado", 23, tinta)
    lienzo.text(360, 224, "Falta conocer el punto de partida", 23, gris)


def oralidad11(clave):
    """Devuelve el esquema SVG del tema solicitado."""
    ficha = esquemas()[clave]
    numero = int(clave)
    diagrama = ficha["diagram"]
    partes = diagrama["items"]
    lienzo = Lienzo((numero - 1) // 12)
    lienzo.box(17, 15, 686, 241, blanco, 20)
    titulo = diagrama["title"]
    if numero == 48:
        barras(lienzo, [("A favor", 15, "15"), ("En contra", 5, "5")], 20, " votos")
        lienzo.text(360, 224, "Antes de abrir · Presentar opciones de transporte", 21, tinta)
    elif numero == 49:
        barras(lienzo, [("Quintil I", 85.3, "85,3 %"), ("Quintil V", 88.5, "88,5 %")], 100, " %")
        titulo = "2025 · Brecha de 3,2 puntos porcentuales"
    elif numero == 50:
        anomalía(lienzo)
    elif numero == 52:
        barras(lienzo, [("2023", 13.6, "13,6 %"), ("2024", 15.7, "15,7 %")], 20, " %")
        titulo = "Antes de la pandemia, alrededor de 19 %"
    elif numero in (1, 3, 5, 11, 12, 15, 17, 21, 22, 23, 26, 28, 33, 38, 45, 47, 53, 54, 58):
        contraste(lienzo, partes)
    elif numero in (7, 10, 13, 14, 20, 24, 27, 31, 32, 34, 36, 37, 39, 42, 43, 44, 46, 55, 56, 57, 60):
        turnos(lienzo, partes, ficha["iconos"])
    else:
        secuencia(lienzo, partes, ficha["iconos"])
    lienzo.box(26, 269, 668, 58, blanco, 20)
    lienzo.lines(360, 296, titulo, 624, 50, 25, tinta, n=2)
    return lienzo.out()
