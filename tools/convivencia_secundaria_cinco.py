"""Esquemas de convivencia, garantías y mediación para quinto de secundaria."""

import json
import re
from functools import lru_cache as recordar
from pathlib import Path as Ruta

from figures import SVG, gray as gris, ink as tinta, white as blanco

acentos = ("#1c5793", "#0b6c58", "#63418f")
claros = ("#eaf2ff", "#e6f5ee", "#f2edfa")
advertencia = "#9a4631"
fondo_alerta = "#faece5"
secuencias = {1, 3, 6, 9, 10, 11, 13}


@recordar(1)
def _diagramas():
    carpeta = Ruta(__file__).resolve().parents[1] / "content" / "peru" / "series"
    datos = json.loads((carpeta / "g11dpv.json").read_text(encoding="utf-8"))
    return {ficha["id"][-2:]: ficha["diagram"] for ficha in datos}


def _renglones(lienzo, partes):
    for i, parte in enumerate(partes):
        y = 85 + 78 * i
        color = acentos[i]
        lienzo.box(32, y, 656, 64, claros[i], 11)
        lienzo.box(32, y + 6, 5, 52, color, 2)
        lienzo.lines(147, y + 34, parte["label"], 198, 48, 21, color, True, 2)
        lienzo.line(262, y + 12, 262, y + 52, color, 1.3)
        lienzo.lines(472, y + 34, parte["detail"], 389, 48, 20, tinta, False, 2)


def _secuencia(lienzo, partes):
    for i, parte in enumerate(partes):
        x = 34 + 227 * i
        color = acentos[i]
        lienzo.box(x, 87, 198, 216, claros[i], 13)
        lienzo.box(x + 17, 106, 25, 5, color, 2)
        rotulo = parte["label"]
        if " " in rotulo:
            lienzo.lines(x + 99, 150, rotulo, 166, 55, 22, color, True, 2)
        else:
            lienzo.text(x + 99, 157, rotulo, 22, color, True, 168)
        lienzo.line(x + 20, 177, x + 178, 177, color, 1.2)
        lienzo.lines(x + 99, 235, parte["detail"], 167, 98, 20, tinta, False, 4)
        if i < 2:
            lienzo.path(f"M{x + 204} 185 l12 9 -12 9", l=gris, lw=2.3)


def _aviso(lienzo, partes):
    for x, palabra, color in (
        (238, "Borrador", acentos[0]),
        (414, "Versión revisada", acentos[1]),
    ):
        lienzo.dot(x, 89, 5, color)
        lienzo.text(x + 13, 95, palabra, 17, color, align="start")
    for i, parte in enumerate(partes[:2]):
        antes, base_antes, despues, base_despues = map(
            int, re.findall(r"\d+", parte["detail"])
        )
        assert base_antes == base_despues
        y = 118 + 83 * i
        lienzo.lines(133, y + 26, parte["label"], 180, 47, 21, tinta, True, 2)
        for j, valor in enumerate((antes, despues)):
            l_y = y + j * 27
            lienzo.box(235, l_y, 368, 21, claros[j], 5)
            lienzo.box(235, l_y, 368 * valor / base_antes, 21, acentos[j], 5)
            lienzo.text(642, l_y + 16, f"{valor}/{base_antes}", 17, acentos[j])
    lienzo.box(123, 277, 474, 33, claros[2], 6)
    lienzo.text(360, 300, "Aciertos entre 15 respuestas de práctica", 17, acentos[2])


def _auditorio(lienzo, _):
    for i, nombre in enumerate(("Plano A", "Plano B")):
        x = 39 + 333 * i
        lienzo.box(x, 88, 309, 193, claros[0], 10)
        lienzo.text(x + 154, 118, nombre, 21, tinta)
        lienzo.box(x + 40, 134, 229, 20, "#bfd3e2", 5)
        lienzo.text(x + 154, 149, "Área de actividad", 15, tinta)
        accesibles = (
            {(2, j) for j in range(1, 5)}
            if i == 0
            else {(0, 1), (0, 4), (2, 1), (2, 4)}
        )
        for fila in range(3):
            for columna in range(6):
                px, py = x + 40 + columna * 39, 167 + fila * 32
                destacada = (fila, columna) in accesibles
                if i == 0 and fila == 2 and not destacada:
                    continue
                lienzo.box(px, py, 28, 22, acentos[1] if destacada else "#bfcfda", 5)
        if i == 0:
            pie = "Las cuatro plazas quedan en una fila apartada"
        else:
            pie = "Dos sectores con asientos contiguos"
        lienzo.text(x + 154, 269, pie, 15, tinta, True, 279)
    lienzo.box(207, 293, 18, 13, acentos[1], 3)
    lienzo.text(
        235, 305, "Plaza accesible en el croquis", 17, acentos[1], align="start"
    )


def _ruta_de_proteccion(lienzo, _):
    lienzo.box(130, 86, 460, 54, claros[2], 12)
    lienzo.text(
        360, 120, "¿Es seguro y pueden negarse libremente?", 22, acentos[2], True, 410
    )
    for i, (encabezado, accion, texto) in enumerate(
        (
            (
                "Desacuerdo seguro",
                "Ofrecer diálogo",
                "Entre pares y con aceptación de todas las partes",
            ),
            (
                "Riesgo o presión",
                "Suspender el encuentro",
                "Buscar protección y apoyo adulto por una vía reservada",
            ),
        )
    ):
        x = 33 + 336 * i
        centro = x + 159
        color, fondo = (
            (acentos[1], claros[1]) if i == 0 else (advertencia, fondo_alerta)
        )
        lienzo.path(f"M360 140 V154 H{centro} V174", l=gris, lw=2)
        lienzo.box(x, 175, 318, 133, fondo, 12)
        lienzo.text(centro, 203, encabezado, 19, color)
        lienzo.lines(centro, 236, accion, 286, 39, 22, color, True, 2)
        lienzo.lines(centro, 279, texto, 282, 53, 18, tinta, False, 2)


def _horario(lienzo, _):
    inicio = 68
    factor = 9.7
    for i, (a, b, rotulo) in enumerate(
        ((0, 25, "Coro"), (25, 30, ""), (30, 50, "Teatro"), (50, 60, "Disponible"))
    ):
        color = acentos[i] if i < 3 else "#e3ebef"
        x = inicio + a * factor
        ancho = (b - a) * factor
        lienzo.box(x, 163, ancho - 3, 59, color, 7)
        if rotulo:
            lienzo.text(
                x + ancho / 2,
                199,
                rotulo,
                20,
                blanco if i < 3 else tinta,
                True,
                ancho - 14,
            )
    for minuto in (0, 25, 30, 50, 60):
        x = inicio + minuto * factor
        lienzo.line(x, 228, x, 238, gris, 1.4)
        lienzo.text(x, 259, minuto, 19, gris)
    x = inicio + 27.5 * factor
    lienzo.line(x, 163, x, 145, acentos[1], 2)
    lienzo.text(x, 137, "Transición · 5 min", 18, acentos[1])
    lienzo.text(360, 293, "Minutos desde el inicio del turno", 18, gris)


def _revision(lienzo, _):
    lienzo.text(360, 97, "Ocho turnos programados", 21, tinta)
    for i in range(8):
        x = 60 + 77 * i
        color = acentos[1] if i < 7 else advertencia
        fondo = claros[1] if i < 7 else fondo_alerta
        lienzo.box(x, 118, 61, 60, fondo, 8)
        if i < 7:
            lienzo.path(f"M{x+17} 147 l9 9 16 -18", l=color, lw=3.5)
        else:
            lienzo.line(x + 20, 148, x + 42, 148, color, 3.5)
    lienzo.text(359, 209, "Siete cumplidos · un turno por reprogramar", 20, acentos[1])
    lienzo.box(56, 237, 608, 63, fondo_alerta, 10)
    lienzo.lines(
        360,
        269,
        "La amenaza requiere apoyo adulto por una vía reservada",
        535,
        48,
        21,
        advertencia,
        True,
        2,
    )


especiales = {
    2: _aviso,
    4: _auditorio,
    14: _ruta_de_proteccion,
    15: _horario,
    16: _revision,
}


def convivencia_cinco(clave):
    diagrama = _diagramas()[clave]
    lienzo = SVG(2)
    lienzo.box(16, 16, 688, 312, blanco, 20, "#cfc4e0", 1)
    lienzo.lines(360, 49, diagrama["title"], 630, 44, 27, tinta, True, 2)
    i = int(clave)
    dibujo = especiales.get(i, _secuencia if i in secuencias else _renglones)
    dibujo(lienzo, diagrama["items"])
    return lienzo.out()
