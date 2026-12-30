"""Gráficos de sexto. Las cifras de cada ficha alimentan el gráfico y su tabla."""
from math import ceil as techo, pi, cos as coseno, sin as seno
from figures import SVG, A as tonos, B as fondos, white as blanco, ink as tinta, gray as gris, red as rojo, blue as azul, mint as verde, violet as violeta

rejilla = '#c5d9e6'


def _tabla(lienzo, filas, cruce):
    cantidad = len(filas[0])
    assert 2 <= cantidad <= 7 and 2 <= len(filas) <= 7
    primero = 124 if cruce else 184
    anchos = [primero] + [(674 - primero) / (cantidad - 1)] * (cantidad - 1)
    alto = 232 / len(filas)
    for indice, fila in enumerate(filas):
        assert len(fila) == cantidad
        altura = 14 + indice * alto
        lugar = 23
        for columna, (ancho, valor) in enumerate(zip(anchos, fila)):
            fondo, color = (blanco if indice % 2 else '#f2f7fb'), tinta
            if not indice:
                fondo, color = tinta, blanco
            elif not columna:
                fondo, color = fondos[0], azul
            elif valor == '?':
                fondo, color = fondos[3], '#9b342a'
            elif valor == '×':
                fondo, color = '#dce4ec', gris
            elif valor.startswith('*'):
                fondo, color, valor = '#caeee1', '#075d47', valor[1:]
            elif fila[0] == 'Total' or filas[0][columna] == 'Total':
                fondo, color = fondos[2], violeta
            lienzo.box(lugar + 1, altura + 1, ancho - 2, alto - 2, fondo, 5)
            lienzo.text(lugar + ancho / 2, altura + alto * .5 + 7, valor, min(25, alto * .64), color, True, ancho - 13)
            lugar += ancho


def _numero(texto):
    return None if texto == '?' else float(texto.replace(',', '.'))


def _leyenda(lienzo, rotulos, linea):
    if len(rotulos) == 1:
        lienzo.text(360, 38, rotulos[0], 21, tinta)
        return
    for indice, nombre in enumerate(rotulos):
        lugar = 121 + 280 * indice
        if linea:
            _trazo(lienzo, lugar, 31, lugar + 36, 31, indice)
            _marca(lienzo, lugar + 18, 31, indice)
        else:
            lienzo.box(lugar, 21, 34, 18, tonos[indice], 3)
            if indice:
                lienzo.line(lugar + 7, 30, lugar + 27, 30, blanco, 2)
        lienzo.text(lugar + 47, 38, nombre, 21, tinta, True, 212, 'start')


def _trazo(lienzo, x1, y1, x2, y2, indice):
    if indice == 0:
        lienzo.line(x1, y1, x2, y2, azul, 4)
    else:
        lienzo.elem('line', x1=x1, y1=y1, x2=x2, y2=y2, stroke=verde, stroke_width=4, stroke_dasharray='10 6')


def _marca(lienzo, x, y, indice):
    if indice:
        lienzo.box(x - 5, y - 5, 10, 10, verde, 1, blanco, 1.3)
    else:
        lienzo.dot(x, y, 7.5, azul, blanco, 1.5)


def _series(lienzo, filas, paso, tipo):
    linea = tipo == 'lineas'
    etiquetas = [fila[0] for fila in filas[1:]]
    rotulos = filas[0][1:]
    columnas = [list(columna) for columna in zip(*(fila[1:] for fila in filas[1:]), strict=True)]
    assert len(columnas) == len(rotulos) and len(columnas) in (1, 2)
    cantidades = [_numero(t) for columna in columnas for t in columna if t != '?']
    assert min(cantidades) >= 0 and paso > 0
    saltos = techo(max(cantidades) / paso)
    assert 1 <= saltos <= 7
    _leyenda(lienzo, rotulos, linea)
    if tipo == 'pares':
        assert 2 <= len(etiquetas) <= 4
        escala = 456 / (saltos * paso)
        alto = 164 / len(etiquetas)
        for marca in range(saltos + 1):
            x = 163 + marca * paso * escala
            lienzo.line(x, 52, x, 215, rejilla, 1.8)
            lienzo.text(x, 238, marca * paso, 18, gris)
        for indice, nombre in enumerate(etiquetas):
            centro = 52 + alto * (indice + .5)
            lienzo.text(147, centro + 7, nombre, 21, tinta, True, 117, 'end')
            for serie, columna in enumerate(columnas):
                y = centro + (serie - .5) * 18
                ancho = _numero(columna[indice]) * escala
                lienzo.box(163, y - 7, ancho, 14, tonos[serie], 0)
                if serie and ancho > 24:
                    lienzo.line(170, y, 158 + ancho, y, blanco, 1.5)
                lienzo.text(171 + ancho, y + 6, columna[indice], 18, tinta, True, 51, 'start')
        return
    origen = 77
    base = 209
    escala = 135 / (saltos * paso)
    for marca in range(saltos + 1):
        y = base - marca * paso * escala
        lienzo.line(origen, y, 683, y, rejilla, 1.6)
        lienzo.text(65, y + 6, marca * paso, 18, gris, True, 40, 'end')
    ancho = 600 / len(etiquetas)
    for indice, nombre in enumerate(etiquetas):
        x = origen + ancho * (indice + .5)
        lienzo.text(x, 239, nombre, 21, tinta, True, ancho - 7)
        if linea:
            lienzo.line(x, 73, x, base, '#e2edf3', 1.2)
    for serie, columna in enumerate(columnas):
        anterior = None
        for indice, texto in enumerate(columna):
            x = origen + ancho * (indice + .5)
            dato = _numero(texto)
            if dato is None:
                assert linea
                lienzo.box(x - 15, 123, 30, 32, fondos[3], 9)
                lienzo.text(x, 147, '?', 24, rojo)
                anterior = None
                continue
            y = base - dato * escala
            if linea:
                if anterior:
                    _trazo(lienzo, *anterior, x, y, serie)
                anterior = x, y
            else:
                x += (serie - .5) * ancho * .35
                grueso = ancho * .29
                if dato:
                    lienzo.box(x - grueso / 2, y, grueso, base - y, tonos[serie], 0)
                if dato and serie and base - y > 12:
                    lienzo.line(x, y + 5, x, base - 5, blanco, 2)
                lienzo.text(x, y - 5, texto, 19, tinta, True, ancho * .34)
    if linea:
        for serie, columna in enumerate(columnas):
            for indice, texto in enumerate(columna):
                if texto == '?':
                    continue
                x = origen + ancho * (indice + .5)
                y = base - _numero(texto) * escala
                _marca(lienzo, x, y, serie)
                if len(columnas) == 1:
                    lienzo.box(x - 20, y - 31, 40, 21, blanco, 5)
                    lienzo.text(x, y - 15, texto, 18, azul, True, 40)
    lienzo.line(origen, base, 683, base, gris, 1.7)


def _reparto(lienzo, filas, meta):
    cantidades = [int(fila[1]) for fila in filas[1:] if fila[1] != '?']
    mayor = max([meta, *cantidades])
    assert 0 < mayor <= 20 and min(cantidades) >= 0
    alto = 157 / mayor
    ancho = 632 / (len(filas) - 1)
    if meta:
        y = 207 - meta * alto
        lienzo.elem('line', x1=38, x2=682, y1=y, y2=y, stroke='#a52d34', stroke_width=3, stroke_dasharray='9 6')
    for indice, (nombre, valor) in enumerate(filas[1:]):
        x = 44 + (indice + .5) * ancho
        if valor == '?':
            lienzo.box(x - 28, 93, 56, 61, fondos[3], 17)
            lienzo.text(x, 137, '?', 39, rojo)
        else:
            cantidad = int(valor)
            for bloque in range(cantidad):
                color = violeta if meta and bloque >= meta else azul
                lienzo.box(x - ancho * .28, 208 - (bloque + 1) * alto, ancho * .56, alto - 1.8, color, 2)
            y = 207 - cantidad * alto
            lienzo.box(x - 18, y - 23, 36, 21, blanco, 5)
            lienzo.text(x, y - 6, cantidad, 20, tinta)
        lienzo.text(x, 236, nombre, 21, tinta, True, ancho - 9)
    lienzo.line(35, 207, 685, 207, gris, 2)


def _disco(lienzo, filas):
    partes = [int(fila[1]) for fila in filas[1:]]
    total = sum(partes)
    assert len(partes) <= 4 and min(partes) > 0 and 2 <= total <= 16
    posicion = 0
    for indice, (fila, cantidad) in enumerate(zip(filas[1:], partes)):
        color = tonos[indice]
        altura = 131 + (indice - (len(partes) - 1) / 2) * 53
        lienzo.dot(367, altura, 17, color)
        inicial = chr(65 + indice)
        lienzo.text(367, altura + 7, inicial, 20, blanco)
        lienzo.text(397, altura + 7, fila[0], 22, tinta, True, 199, 'start')
        lienzo.text(663, altura + 8, f'{cantidad}/{total}', 23, tinta, True, 65, 'end')
        for _ in range(cantidad):
            inicio = -pi / 2 + 2 * pi * posicion / total
            fin = inicio + 2 * pi / total
            medio = (inicio + fin) / 2
            borde = f'M180 130 L{180 + 107*coseno(inicio):.3f} {130 + 107*seno(inicio):.3f} A107 107 0 0 1 {180 + 107*coseno(fin):.3f} {130 + 107*seno(fin):.3f} Z'
            lienzo.path(borde, color, blanco, 2.4)
            lienzo.text(180 + 79*coseno(medio), 137 + 79*seno(medio), inicial, 21, blanco)
            posicion += 1
    lienzo.dot(180, 130, 9, tinta)


def datos6(figura):
    """Cada fila proviene de la ficha. Se usa ~ para las celdas y _ para espacios."""
    prefijo, tipo, medida, pie, *filas = [parte.replace('_', ' ') for parte in figura.split()]
    assert prefijo == 'datos6'
    filas = [fila.split('~') for fila in filas]
    lienzo = SVG(0)
    lienzo.box(18, 10, 684, 241, blanco, 16)
    if tipo in ('tabla', 'cruce'):
        _tabla(lienzo, filas, tipo == 'cruce')
    elif tipo in ('dobles', 'pares', 'lineas'):
        _series(lienzo, filas, int(medida), tipo)
    elif tipo == 'reparto':
        _reparto(lienzo, filas, int(medida))
    elif tipo == 'disco':
        _disco(lienzo, filas)
    else:
        raise ValueError(figura)
    lienzo.cap(pie)
    return lienzo.out()
