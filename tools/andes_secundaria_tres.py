"""Esquemas para trabajar fuentes andinas de tercero de secundaria.

Los documentos y los edificios se muestran como modelos. Las líneas de
tiempo marcadas en años y las barras numéricas conservan las proporciones.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
oro, hierba, agua = "#f9b529", "#87cb61", "#9ed8ec"
celeste, menta, lavanda, coral, crema = fondos
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09hsa.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf-8"))}


def _simbolo(p, x, y, s, t=70):
    if not icono(p, x, y, s, t):
        p.text(x, y + 9, s, 31, azul, True, t + 34)


def _pie(p, s):
    p.box(34, 191, 652, 47, tinta, 12)
    p.text(360, 222, s, 21, blanco, True, 625)


def _tres(p, partes, simbolos, vincular):
    for i, (parte, simbolo) in enumerate(zip(partes, simbolos)):
        x = 138 + 222 * i
        p.box(x - 99, 25, 198, 212, fondos[i], 15)
        p.dot(x, 80, 44, blanco)
        _simbolo(p, x, 80, simbolo, 62)
        p.lines(x, 152, parte["label"], 185, 46, 21, colores[i], True, 2)
        p.lines(x, 201, parte["detail"], 178, 52, 20, tinta, False, 2)
        if i and vincular:
            p.arrow(x - 125, 82, x - 97, 82, gris, 4)


def _contrastar(p, partes, simbolos):
    for i, parte in enumerate(partes[:2]):
        x = 196 + i * 328
        p.box(x - 155, 26, 310, 125, fondos[i], 15)
        _simbolo(p, x - 105, 88, simbolos[i], 64)
        p.lines(x + 37, 61, parte["label"], 208, 54, 24, colores[i], True, 2)
        p.lines(x + 37, 110, parte["detail"], 208, 48, 20, tinta, False, 2)
        p.path(f"M{x} 151 V163 H360 V181", "none", gris, 4)
    p.box(86, 177, 548, 61, tinta, 15)
    _simbolo(p, 127, 207, simbolos[-1], 39)
    p.text(397, 216, partes[-1]["label"] + " · " + partes[-1]["detail"], 24, blanco, True, 459)


def _orden(p, partes, simbolos):
    p.line(140, 107, 580, 107, gris, 4)
    for i, parte in enumerate(partes):
        x = 140 + i * 220
        p.box(x - 104, 29, 208, 57, fondos[i], 17)
        p.lines(x, 57, parte["label"], 192, 51, 23, colores[i], True, 2)
        p.dot(x, 107, 11, blanco, colores[i], 5)
        p.lines(x, 155, parte["detail"], 197, 58, 21, tinta, True, 2)
    _pie(p, "Orden de los hechos · Intervalos sin escala")


def _cronologia(p, partes):
    anios = [int(parte["label"]) for parte in partes]
    inicio, fin = anios[0], anios[-1]
    escala = 462 / (fin - inicio)
    p.line(129, 117, 591, 117, gris, 5)
    for anio in range(inicio, fin + 1, 10 if fin - inicio > 60 else 5 if fin - inicio >= 20 else 1):
        x = 129 + escala * (anio - inicio)
        p.line(x, 111, x, 123, gris, 3)
    for i, (anio, parte) in enumerate(zip(anios, partes)):
        x = 129 + escala * (anio - inicio)
        y = 164 if i == 1 else 65
        p.box(x - 96, y - 39, 192, 78, fondos[i], 14)
        p.text(x, y - 7, anio, 25, colores[i])
        p.lines(x, y + 14, parte["detail"], 186, 40, 17, tinta, True, 2)
        p.dot(x, 117, 9, colores[i], blanco, 2)
    intervalo = anios[1] - inicio
    tiempo = "1 año" if intervalo == 1 else f"{intervalo} años"
    p.text(
        360,
        233,
        f"{tiempo} hasta el segundo hito y {fin-anios[1]} más hasta el último",
        20,
        tinta,
        True,
        616,
    )


def _columnas(p, partes, simbolos, ancho=321):
    for i, parte in enumerate(partes):
        x = 692 - ancho
        y = 27 + 71 * i
        p.box(x, y, ancho, 64, fondos[i], 12)
        _simbolo(p, x + 33, y + 32, simbolos[i], 40)
        p.text(x + 63, y + 25, parte["label"], 21, colores[i], True, ancho - 78, "start")
        p.text(x + 63, y + 49, parte["detail"], 19, tinta, False, ancho - 78, "start")


def _registro(p, partes, simbolos, n):
    # Un documento ilustrativo diferencia el género y el dato por comprobar.
    p.box(59, 32, 245, 184, "#ebdbbc", 8)
    p.box(50, 24, 245, 184, "#fff5df", 8, pardo, 2)
    p.line(65, 32, 65, 200, "#d6b194", 1)
    fecha, asunto, detalle = {
        1: ("Hacia 1615", "Nueva corónica", "Guaman Poma"),
        4: ("Siglo XVII", "Corregimiento", "Denuncia"),
        13: ("Expediente", "Probanza", "Declaraciones"),
        14: ("1776", "Moquegua", "Testamento"),
        18: ("Libro antiguo", "Licencia", "¿Hubo lectura?"),
        29: ("1781", "San Marcos", "Elogio"),
        31: ("1790", "Mercurio Peruano", "Prospecto"),
        33: ("1799", "Viscardo", "Publicación"),
        36: ("1812", "Artículo 371", "Imprenta"),
        44: ("15 de julio de 1821", "Acta de Lima", "Libro 45"),
        52: ("1822", "Carta pública", "Sayán"),
        53: ("1823", "Constitución", "Ciudadanía"),
        54: ("1824", "Trujillo", "Nombramiento"),
        57: ("Diciembre de 1824", "Capitulación", "Artículo 2"),
        59: ("1825 a 1841", "Moquegua", "Libro de actas"),
    }[n]
    p.text(178, 53, fecha, 18, pardo, True, 201)
    p.text(178, 85, asunto, 22, tinta, True, 203)
    for i, ancho in enumerate([189, 150, 174, 128]):
        p.line(79, 103 + 13 * i, 79 + ancho, 103 + 13 * i, "#b8986e", 3)
    p.text(78, 183, detalle, 18, tinta, True, 163, "start")
    p.dot(263, 173, 17, rojo)
    p.dot(263, 173, 11, "none", blanco, 1)
    p.text(176, 235, "Modelo de lectura", 19, gris)
    _columnas(p, partes, simbolos, 337)


def _mosaico(p):
    # La posición de las celdas responde al conteo, no a identificaciones personales.
    for i in range(144):
        p.box(61 + 17 * (i % 12), 31 + 17 * (i // 12), 15, 15, azul if i < 44 else "#c6e6dc", 2)
    p.text(481, 58, "144 niñas registradas", 23, tinta)
    for i, (valor, nota, color) in enumerate(
        [(44, "en servicio doméstico", azul), (100, "sin esa anotación", "#c6e6dc")]
    ):
        y = 87 + 46 * i
        p.box(301, y, 19, 19, color, 3)
        p.text(334, y + 16, f"{valor} {nota}", 19, tinta, True, 340, "start")
    p.box(294, 179, 375, 50, menta, 12)
    p.text(481, 211, "44 de 144 ≈ 30,6 %", 23, verde)


def _puertos(p):
    p.text(184, 42, "Puerto A", 22, azul)
    p.text(503, 42, "Puerto B", 22, verde)
    for i, serie in enumerate([(80, 72), (20, 48)]):
        x = 66 + 320 * i
        for j, n in enumerate(serie):
            y = 63 + j * 47
            p.text(x + 72, y + 21, ["Antes", "Después"][j], 17, tinta, True, 72, "end")
            p.box(x + 80, y, n * 2.15, 30, colores[i], 1)
            p.text(x + 88 + n * 2.15, y + 22, n, 20, colores[i], True, 33, "start")
        for c in [0, 40, 80]:
            p.line(x + 80 + c * 2.15, 149, x + 80 + c * 2.15, 154, gris, 2)
            p.text(x + 80 + c * 2.15, 175, c, 17, gris)
        p.line(x + 80, 149, x + 252, 149, gris, 2)
    _pie(p, "Operaciones declaradas · Ejemplo ficticio")


def _julio(p):
    for i in range(31):
        x = 48 + (i % 10) * 64
        y = 27 + (i // 10) * 39
        n = i + 1
        p.box(x, y, 51, 33, {15: azul, 28: verde}.get(n, celeste), 7)
        p.text(x + 25, y + 23, n, 19, blanco if n in (15, 28) else tinta)
    p.text(187, 167, "15 · Acta", 20, azul)
    p.text(483, 167, "28 · Proclamación pública", 20, verde)
    _pie(p, "Julio de 1821 · 13 días entre los actos")


def _archivo(p, partes, simbolos):
    for i, parte in enumerate(partes):
        x = 50 + i * 214
        p.box(x, 41, 99, 48, fondos[i], 12)
        p.box(x, 68, 192, 157, fondos[i], 12)
        _simbolo(p, x + 151, 54, simbolos[i], 50)
        p.lines(x + 96, 104, parte["label"], 179, 56, 21, colores[i], True, 2)
        p.box(x + 7, 137, 178, 78, blanco, 10)
        p.lines(x + 96, 176, parte["detail"], 170, 66, 19, tinta, False, 3)


def andes9(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in (1, 4, 13, 14, 18, 29, 31, 33, 36, 44, 52, 53, 54, 57, 59):
        _registro(p, partes, simbolos, n)
    elif n in (6, 16, 19, 22, 26, 30):
        _cronologia(p, partes)
    elif n == 11:
        _mosaico(p)
    elif n == 24:
        _puertos(p)
    elif n == 45:
        _julio(p)
    elif n in (20, 28, 32, 35, 39, 40, 43, 49, 51):
        _contrastar(p, partes, simbolos)
    elif n in (3, 12, 23, 38, 42, 46, 50, 55, 56, 58):
        _orden(p, partes, simbolos)
    elif n in (5, 8, 10, 17, 27, 34, 37, 47, 60):
        _archivo(p, partes, simbolos)
    else:
        _tres(p, partes, simbolos, n in (7, 9, 15, 25, 41))
    p.cap(ficha["diagram"]["title"])
    return p.out()
