"""Croquis, gráficos y esquemas de espacio geográfico en quinto de secundaria."""

import json
from functools import lru_cache as recordar
from math import cos, radians, sin
from pathlib import Path as Ruta

from figures import SVG, gray as gris, ink as tinta, white as blanco

colores = ("#1c588b", "#0a6e57", "#643c90")
claros = ("#e8f3ff", "#e4f5ec", "#f1eafb")
alerta = "#a54531"


@recordar(1)
def _diagramas():
    carpeta = Ruta(__file__).resolve().parents[1] / "content" / "peru" / "series"
    fichas = json.loads((carpeta / "g11hsg.json").read_text(encoding="utf-8"))
    return {ficha["id"][-2:]: ficha["diagram"] for ficha in fichas}


def _renglones(lienzo, partes):
    for i, parte in enumerate(partes):
        y = 84 + 78 * i
        lienzo.box(32, y, 656, 64, claros[i], 10)
        lienzo.box(32, y + 6, 5, 52, colores[i], 2)
        lienzo.lines(144, y + 34, parte["label"], 186, 46, 22, colores[i], True, 2)
        lienzo.line(249, y + 11, 249, y + 53, colores[i], 1)
        lienzo.lines(468, y + 34, parte["detail"], 402, 47, 21, tinta, False, 2)


def _control(lienzo, _):
    lienzo.text(193, 90, "Antes de ajustar", 21, tinta)
    lienzo.text(524, 90, "Tras mover 40 m al oeste", 21, tinta)
    for panel in range(2):
        x = 39 + 332 * panel
        lienzo.box(x, 107, 310, 179, claros[panel], 10)
        lienzo.line(x + 16, 249, x + 289, 249, "#a0b7bf", 1)
        lienzo.text(x + 280, 273, "Este", 16, gris)
        lienzo.text(x + 26, 128, "N", 16, gris)
        lienzo.path(f"M{x + 25} 159 v-18 l-4 6 m4 -6 l4 6", l=gris, lw=1.8)
        for lugar, origen, este, norte in (
            ("A", (53, 225), 40, 0),
            ("B", (160, 225), 40, 0),
            ("C", (108, 201), 50, 60),
        ):
            ox, oy = x + origen[0], origen[1]
            dato_x = ox + 1.1 * (este - 40 * panel)
            dato_y = oy - 1.1 * norte
            lienzo.dot(ox, oy, 5, blanco, colores[0], 2)
            if dato_x != ox or dato_y != oy:
                lienzo.line(ox, oy, dato_x, dato_y, gris, 1.5)
            lienzo.dot(dato_x, dato_y, 4, colores[2])
            lienzo.text(ox, oy + 19, lugar, 18, tinta)
            if lugar == "C":
                diferencia = f"{este - 40 * panel} m E, {norte} m N"
                lienzo.text(
                    dato_x + 47, dato_y - 10, diferencia, 16, colores[2], True, 102
                )
    lienzo.dot(198, 308, 5, blanco, colores[0], 2)
    lienzo.text(210, 314, "Referencia", 17, tinta, align="start")
    lienzo.dot(383, 308, 5, colores[2])
    lienzo.text(395, 314, "Punto de la capa", 17, tinta, align="start")


def _escalas(lienzo, _):
    x, factor = 201, 63
    for i, (etiqueta, longitud, rotulo) in enumerate(
        (
            ("Barra original", 4, "4 cm"),
            ("Barra en la copia", 3.2, "3,2 cm"),
            ("Ruta en la copia", 6.4, "6,4 cm"),
        )
    ):
        y = 111 + 66 * i
        ancho = factor * longitud
        lienzo.text(113, y + 17, etiqueta, 18, colores[i], True, 152)
        lienzo.box(x, y, ancho, 22, colores[i], 3)
        lienzo.line(x, y - 5, x, y + 28, gris, 1)
        lienzo.line(x + ancho, y - 5, x + ancho, y + 28, gris, 1)
        lienzo.text(x + ancho + 41, y + 17, rotulo, 19, tinta)
        if i < 2:
            lienzo.text(x + ancho / 2, y + 17, "1 km", 17, blanco)
    particion = x + 3.2 * factor
    lienzo.line(particion, 235, particion, 284, colores[2], 1.5)
    for j in range(2):
        lienzo.text(x + (j + 0.5) * 3.2 * factor, 296, "1 km", 17, colores[2])


def _calendario(lienzo, _):
    lienzo.dot(220, 85, 5, colores[0])
    lienzo.text(233, 91, "Temporada húmeda", 17, colores[0], align="start")
    lienzo.dot(432, 85, 5, colores[1])
    lienzo.text(445, 91, "Temporada seca", 17, colores[1], align="start")
    for pos, (humeda, seca) in enumerate(((70, 30), (55, 45))):
        y = 123 + 67 * pos
        lienzo.text(97, y + 24, "AB"[pos], 23, tinta)
        lienzo.box(138, y, humeda * 4.9, 37, colores[0], 4)
        lienzo.box(138 + humeda * 4.9, y, seca * 4.9, 37, colores[1], 4)
        lienzo.text(138 + humeda * 2.45, y + 24, humeda, 20, blanco)
        lienzo.text(138 + humeda * 4.9 + seca * 2.45, y + 24, seca, 20, blanco)
    lienzo.box(138, 253, 490, 49, claros[2], 9)
    lienzo.text(382, 284, "Meta de temporada seca: al menos 40", 20, colores[2])


def _polo(lienzo, _):
    cx, cy, factor = 292, 199, 3.05
    for grados, rumbo, renglon in ((80, 140, 263), (70, 180, 199), (60, 220, 126)):
        radio = (90 - grados) * factor
        borde = colores[2] if grados == 60 else "#a7c1c9"
        lienzo.dot(cx, cy, radio, "none", borde, 2)
        angulo = radians(rumbo)
        x, y = cx + radio * cos(angulo), cy + radio * sin(angulo)
        lienzo.path(f"M144 {renglon} H176 L{x:.2f} {y:.2f}", l=borde, lw=1.5)
        lienzo.text(
            108, renglon + 5, f"{grados}° S", 17, colores[2] if grados == 60 else gris
        )
    lienzo.dot(cx, cy, 4, tinta)
    lienzo.text(cx, cy + 23, "Polo sur", 16, tinta)
    for nombre, grados, rumbo, renglon, color in (
        ("Estación A", 62, -43, 150, colores[0]),
        ("Estación B", 57, 39, 247, colores[1]),
    ):
        radio = (90 - grados) * factor
        angulo = radians(rumbo)
        x, y = cx + radio * cos(angulo), cy + radio * sin(angulo)
        lienzo.dot(x, y, 6, color, blanco, 2)
        lienzo.path(f"M{x:.2f} {y:.2f} L414 {renglon - 6} H472", l=color, lw=2)
        lienzo.text(571, renglon, f"{nombre} · {grados}° S", 21, color)
    lienzo.text(562, 309, "Esquema sin longitudes", 16, gris)


def _carga(lienzo, _):
    x0, y0 = 128, 275
    dx, dy = 7.6, 0.54
    for valor in (0, 100, 200, 300):
        y = y0 - valor * dy
        lienzo.text(97, y + 5, valor, 16, gris)
        lienzo.line(x0, y, x0 + 60 * dx, y, "#cae0e4", 1)
    lienzo.text(81, 89, "Unidades", 15, gris)
    for valor in (0, 20, 40, 60):
        lienzo.text(x0 + dx * valor, 298, valor, 17, gris)
    lienzo.text(641, 298, "Servicios", 16, gris)
    for inicial, final, i in ((0, 300, 0), (80, 260, 1)):
        lienzo.line(x0, y0 - inicial * dy, x0 + 60 * dx, y0 - final * dy, colores[i], 4)
        lienzo.dot(x0 + 60 * dx, y0 - final * dy, 5, colores[i])
        lienzo.text(616, y0 - final * dy + 5, final, 16, colores[i])
    lienzo.dot(x0 + 40 * dx, y0 - 200 * dy, 7, colores[2], blanco, 2)
    lienzo.text(376, 140, "200 a los 40 usos", 16, colores[2])
    lienzo.text(332, 91, "Descartable", 17, colores[0])
    lienzo.text(477, 91, "Reutilizable", 17, colores[1])


def _litoral(lienzo, _):
    lienzo.box(35, 94, 650, 198, "#d9edf4", 12)
    lienzo.path(
        "M35 171 Q111 153 196 171 T360 171 T526 171 T685 171 V292 H35 Z", "#f6efe2"
    )
    lienzo.text(360, 124, "Ensenada ficticia", 20, colores[0])
    for pos, (estado, detalle) in enumerate(
        (
            ("Cerrada", "Observación confirmada"),
            ("Cerrada", "Resultado pendiente"),
            ("Abierta", "Cambio de actividad"),
        )
    ):
        x = 62 + 213 * pos
        color = alerta if pos < 2 else colores[1]
        lienzo.line(x, 183, x + 172, 183, color, 5)
        lienzo.text(x + 86, 219, "Playa " + "ABC"[pos], 20, tinta)
        lienzo.text(x + 86, 244, estado, 19, color)
        lienzo.text(x + 86, 271, detalle, 16, gris, False, 184)
    lienzo.text(
        360, 313, "Leyenda: acceso y evidencia se registran por separado", 17, tinta
    )


def _rutas(lienzo, _):
    lienzo.box(37, 120, 130, 108, claros[0], 12)
    lienzo.text(103, 179, "Colegio", 24, colores[0])
    lienzo.box(552, 120, 130, 108, claros[1], 12)
    lienzo.lines(617, 175, "Punto de encuentro", 111, 63, 19, colores[1], True, 2)
    lienzo.line(168, 149, 322, 149, alerta, 4)
    lienzo.line(390, 149, 550, 149, "#e4c7b7", 4)
    lienzo.path("M339 137 L364 162 M364 137 L339 162", l=alerta, lw=4)
    lienzo.text(358, 118, "Ruta A · 90 m", 19, alerta)
    lienzo.text(358, 179, "Patio bajo cerrado", 18, alerta)
    lienzo.path("M167 204 H262 V254 H475 V204 H552", l=colores[1], lw=4)
    lienzo.dot(475, 254, 7, blanco, colores[2], 2)
    lienzo.text(368, 236, "Ruta B · 130 m", 19, colores[1])
    lienzo.text(368, 291, "Tramo final por validar", 18, colores[2])


especiales = {
    1: _control,
    2: _escalas,
    5: _calendario,
    7: _polo,
    8: _carga,
    11: _litoral,
    15: _rutas,
}


def espacio_cinco(clave):
    diagrama = _diagramas()[clave]
    lienzo = SVG(0)
    lienzo.box(16, 16, 688, 312, blanco, 20, "#b9d1d9", 1)
    lienzo.lines(360, 49, diagrama["title"], 630, 45, 27, tinta, True, 2)
    dibujo = especiales.get(int(clave), _renglones)
    dibujo(lienzo, diagrama["items"])
    return lienzo.out()
