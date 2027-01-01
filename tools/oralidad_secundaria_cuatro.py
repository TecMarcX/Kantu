"""Esquemas de escucha, argumentación y presentación para cuarto de secundaria."""
from functools import lru_cache as conservar
from json import loads as leer
from pathlib import Path as Ruta
from figures import SVG as Lienzo, ink as tinta, blue as azul, mint as verde, violet as morado, white as blanco
from oralidad_secundaria_tres import _dialogo as dialogo, _dos_pistas as contraste, _escena as secuencia, _turnos as turnos

colores = (azul, morado, verde)


@conservar(maxsize=1)
def _materiales():
    archivo = Ruta(__file__).resolve().parents[1] / 'content/peru/series/g10coo.json'
    return {int(f['id'][-2:]): f['diagram'] for f in leer(archivo.read_text(encoding='utf-8'))}


def _argumento(dibujo, partes):
    for i, parte in enumerate(partes):
        y = 90 + i*70
        color = colores[i]
        dibujo.box(54, y - 30, 638, 60, blanco, 15)
        dibujo.dot(53, y, 23, color, blanco, 3)
        dibujo.text(53, y+8, i+1, 23, blanco)
        dibujo.lines(192, y, parte['label'], 213, 54, 23, color, True, 2)
        dibujo.arrow(308, y, 337, y, color, 3)
        dibujo.lines(515, y, parte['detail'], 324, 55, 22, tinta, False, 2)


def _tiempo(dibujo, partes):
    for i, parte in enumerate(partes):
        x = 129 + i*231
        color = colores[i]
        dibujo.box(x-108, 63, 216, 151, blanco, 18)
        dibujo.lines(x, 101, parte['label'], 193, 62, 24, color, True, 2)
        dibujo.lines(x, 165, parte['detail'], 199, 81, 21, tinta, False, 3)
        dibujo.line(x, 214, x, 240, color, 4)
        if i < 2:
            dibujo.arrow(x+16, 241, x+207, 241, color, 4)
        dibujo.dot(x, 241, 14, color, blanco, 2)


def _ensayo(dibujo, partes):
    for i, parte in enumerate(partes):
        color = colores[i]
        y = 90 + i*70
        dibujo.box(28, y-30, 664, 60, blanco, 13)
        for j, alto in enumerate(((4, 9, 15, 19, 8), (18, 12, 5, 6, 13), (9, 17, 12, 7, 4))[i]):
            x = 49 + j*8
            dibujo.line(x, y-alto, x, y+alto, color, 4)
        dibujo.lines(199, y, parte['label'], 201, 55, 23, color, True, 2)
        dibujo.line(310, y-17, 310, y+17, color, 3)
        dibujo.lines(502, y, parte['detail'], 345, 54, 22, tinta, False, 2)


def oralidad_cuatro(codigo):
    """Dibuja las evidencias y el resultado interpretativo de cada guion."""
    n = int(codigo)
    esquema = _materiales()[n]
    grupo = (n - 1)//10
    dibujo = Lienzo(grupo)
    dibujo.text(360, 40, ('Información y alcance', 'Revisión de argumentos', 'Voces e interpretación', 'Expresión oral', 'Debate y acuerdos')[grupo], 29, tinta)
    partes = esquema['items']
    if n in (1, 3, 5, 6, 7, 8, 9, 12, 15, 21, 26, 27, 42, 46, 49):
        contraste(dibujo, partes)
    elif n in (2, 11, 13, 17, 18, 20, 25, 31, 40, 41, 43, 45, 48):
        dialogo(dibujo, partes)
    elif n in (4, 10, 14, 16, 19, 24, 35, 47, 50):
        _argumento(dibujo, partes)
    elif n in (22, 23, 28, 29, 32, 37, 44):
        _tiempo(dibujo, partes)
    elif n in (36, 38, 39):
        _ensayo(dibujo, partes)
    elif n in (30, 34):
        secuencia(dibujo, partes)
    else:
        turnos(dibujo, partes, False)
    dibujo.box(24, 277, 672, 54, blanco, 21)
    dibujo.text(360, 312, esquema['title'], 26, tinta, w=640)
    return dibujo.out()
