"""Apoyos para presentar, contrastar y evaluar textos orales en tercero de secundaria."""
from functools import lru_cache as conservar
from json import loads as leer
from pathlib import Path as Ruta

from figures import SVG as Lienzo, ink as tinta, blue as azul, mint as verde, violet as morado, white as blanco

colores = (azul, morado, verde)
tonos = ('#e3efff', '#f2eaff', '#d9f5ed')


@conservar(maxsize=1)
def _contenidos():
    origen = Ruta(__file__).resolve().parents[1] / 'content/peru/series/g09coo.json'
    return {int(ficha['id'][-2:]): ficha['diagram'] for ficha in leer(origen.read_text(encoding='utf-8'))}


def _dos_pistas(dibujo, partes):
    for i in range(2):
        x, fila = 181 + i * 358, partes[i]
        dibujo.box(x - 162, 62, 324, 114, blanco, 17)
        dibujo.text(x, 95, fila['label'], 24, colores[i], w=301)
        dibujo.lines(x, 136, fila['detail'], 294, 70, 23, tinta, False, 3)
        dibujo.arrow(x, 176, x, 194, colores[i], 4)
    dibujo.box(34, 197, 652, 72, blanco, 19)
    dibujo.text(156, 241, partes[2]['label'], 23, verde, w=215)
    dibujo.line(274, 212, 274, 254, verde, 3)
    dibujo.lines(477, 233, partes[2]['detail'], 365, 64, 23, tinta, False, 2)


def _escena(dibujo, partes):
    for i, fila in enumerate(partes):
        x = 127 + 233 * i
        dibujo.box(x - 108, 65, 216, 186, blanco, 18)
        dibujo.dot(x, 88, 19, colores[i])
        dibujo.text(x, 96, i + 1, 22, blanco)
        dibujo.lines(x, 140, fila['label'], 196, 57, 23, colores[i], True, 2)
        dibujo.lines(x, 203, fila['detail'], 195, 84, 22, tinta, False, 3)
        if i:
            dibujo.arrow(x - 131, 142, x - 103, 142, tinta, 3)


def _dialogo(dibujo, partes):
    for i, fila in enumerate(partes):
        x = 127 + 233 * i
        dibujo.box(x - 109, 64, 218, 180, blanco, 20)
        sentido = -1 if i != 1 else 1
        dibujo.path(f'M{x + 30*sentido} 240 L{x + 80*sentido} 240 L{x + 70*sentido} 264 Z', blanco)
        dibujo.lines(x, 107, fila['label'], 195, 62, 24, colores[i], True, 2)
        dibujo.line(x - 43, 143, x + 43, 143, tonos[i], 5)
        dibujo.lines(x, 191, fila['detail'], 193, 88, 23, tinta, False, 3)


def _turnos(dibujo, partes, gestos):
    for i, fila in enumerate(partes):
        y = 94 + i * 68
        dibujo.box(23, y - 31, 674, 62, blanco, 13)
        if gestos:
            for j, altura in enumerate((6, 12, 19, 10, 5)):
                x = 42 + 8 * j
                dibujo.line(x, y - altura, x, y + altura, colores[i], 4)
        else:
            dibujo.dot(57, y, 20, tonos[i])
            dibujo.text(57, y + 8, str(i + 1), 24, colores[i])
        dibujo.text(190, y + 8, fila['label'], 23, colores[i], w=200)
        dibujo.line(300, y - 17, 300, y + 17, tonos[i], 4)
        dibujo.lines(496, y, fila['detail'], 363, 57, 22, tinta, False, 2)


def oralidad_tres(codigo):
    numero = int(codigo)
    esquema = _contenidos()[numero]
    grupo = next(i for i, fin in enumerate((8, 16, 23, 30, 37, 44)) if numero <= fin)
    dibujo = Lienzo(grupo % 5)
    partes = esquema['items']
    tipos = ('Escucha y contraste', 'Relaciones de poder', 'Claves del relato', 'Exposición oral', 'Voz y presencia', 'Diálogo y evaluación')
    dibujo.text(360, 41, tipos[grupo], 28, tinta)
    if numero in (1, 2, 3, 4, 5, 7, 8, 10, 15, 19, 23, 27, 29, 36, 40, 41):
        _dos_pistas(dibujo, partes)
    elif numero in (9, 11, 12, 13, 14, 16, 18, 22, 26, 37, 38, 39, 43):
        _dialogo(dibujo, partes)
    elif numero in (17, 20, 21, 24, 25, 28, 30, 33, 34, 44):
        _escena(dibujo, partes)
    else:
        _turnos(dibujo, partes, grupo == 4)
    dibujo.box(24, 277, 672, 54, blanco, 21)
    dibujo.text(360, 312, esquema['title'], 26, tinta, w=640)
    return dibujo.out()
