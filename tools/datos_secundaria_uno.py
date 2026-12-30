"""Representaciones de datos e incertidumbre para primero de secundaria.

El campo fig usa una fila por espacio, celdas unidas por ~ y palabras por _.
Las cantidades se leen como fracciones antes de calcular posiciones en el dibujo.
"""
from fractions import Fraction as Fraccion
from math import ceil as techo, sin as seno, cos as coseno, pi
from figures import SVG, ink as tinta, gray as gris, white as blanco, B as fondos
from datos_sexto import _series, _tabla

colores = ['#2261ad', '#087b69', '#6c4bb1', '#ba4428', '#965a12']
linea = '#cfdee9'


def _cantidad(texto):
    return Fraccion(texto.replace(',', '.').strip(' %°'))


def _numero(cantidad):
    return str(round(float(cantidad), 4)).removesuffix('.0').replace('.', ',')


def _barras(lienzo, filas, salto):
    nombres, cifras = zip(*filas[1:], strict=True)
    valores = [_cantidad(cifra) for cifra in cifras]
    tramos = techo(max(valores) / salto)
    assert 1 <= tramos <= 8 and 2 <= len(cifras) <= 6 and min(valores) >= 0
    alto = 166 / len(cifras)
    lienzo.text(360, 35, filas[0][1], 21, tinta)
    for indice in range(tramos + 1):
        lugar = 176 + 435 * indice / tramos
        lienzo.line(lugar, 48, lugar, 214, linea, 1.7)
        lienzo.text(lugar, 237, _numero(salto * indice), 18, gris, True, 420 / tramos)
    for indice, (nombre, valor) in enumerate(zip(nombres, valores)):
        centro = 48 + (indice + .5) * alto
        largo = 435 * float(valor / (salto * tramos))
        lienzo.text(163, centro + 6, nombre, 20, tinta, True, 133, 'end')
        if valor:
            lienzo.box(176, centro - alto * .315, largo, alto * .63, colores[0], 0)
        lienzo.text(184 + largo, centro + 6, cifras[indice], 19, tinta, True, 70, 'start')
    lienzo.line(176, 48, 176, 214, gris, 2)


def _franjas(lienzo, filas):
    encabezados, *datos = filas
    grupos = len(encabezados) - 1
    assert 2 <= grupos <= 4 and 2 <= len(datos) <= 4
    espacio = 650 / grupos
    for indice, nombre in enumerate(encabezados[1:]):
        x = 35 + espacio * indice
        lienzo.dot(x + 14, 31, 11, colores[indice])
        lienzo.text(x + 14, 37, chr(65+indice), 16, blanco)
        lienzo.text(x + 34, 38, nombre, 19, tinta, True, espacio - 40, 'start')
    alto = 155 / len(datos)
    for indice, fila in enumerate(datos):
        medidas = [_cantidad(numero) for numero in fila[1:]]
        total = sum(medidas)
        assert total and min(medidas) >= 0
        centro = 54 + (indice + .5) * alto
        lienzo.text(158, centro + 7, fila[0], 19, tinta, True, 124, 'end')
        x = 171
        for clase, cantidad in enumerate(medidas):
            if not cantidad:
                continue
            ancho = 486 * float(cantidad / total)
            lienzo.box(x, centro - 15, ancho, 30, colores[clase], 0)
            etiqueta = chr(65 + clase) + ' ' + _numero(cantidad * 100 / total) + ' %'
            lienzo.text(x + ancho / 2, centro + 6, etiqueta, 19, blanco, True, ancho-6)
            x += ancho
        assert abs(x-657) < 1e-7
    for indice in range(5):
        x = 171 + 486 * indice / 4
        lienzo.line(x, 206, x, 215, gris, 2)
        lienzo.text(x, 237, f'{indice*25} %', 17, gris)


def _circular(lienzo, filas, modo):
    partes = [_cantidad(fila[1]) for fila in filas[1:]]
    total = sum(partes)
    assert 2 <= len(partes) <= 5 and min(partes) > 0
    centro, altura, radio = 169, 130, 111
    acumulado = Fraccion(0)
    for indice, parte in enumerate(partes):
        angulo = 2 * pi * float(acumulado / total) - pi / 2
        arco = 2 * pi * float(parte / total)
        def borde(a):
            return f'{centro + radio * coseno(a):.6f} {altura + radio * seno(a):.6f}'
        trazado = f'M{centro} {altura} L{borde(angulo)} A{radio} {radio} 0 {int(2 * parte > total)} 1 {borde(angulo + arco)} Z'
        lienzo.path(trazado, colores[indice], blanco, 2)
        letra = chr(65 + indice)
        medio = angulo + arco / 2
        assert parte * 20 >= total
        lienzo.text(centro + 80*coseno(medio), altura + 7 + 80*seno(medio), letra, 21, blanco)
        y = 130 + (indice - (len(partes)-1) / 2) * 45
        lienzo.dot(336, y, 16, colores[indice])
        lienzo.text(336, y+7, letra, 20, blanco)
        lienzo.text(362, y+7, filas[indice+1][0], 21, tinta, True, 200, 'start')
        etiqueta = _numero(parte)
        if modo == 'porcentaje':
            assert (parte*1000/total).denominator == 1
            etiqueta = _numero(parte*100/total)+' %'
        if modo == 'grados':
            assert (parte*3600/total).denominator == 1
            etiqueta = _numero(parte*360/total)+'°'
        if len(filas[indice+1]) == 3:
            etiqueta = filas[indice+1][2]
        lienzo.text(670, y+7, etiqueta, 22, tinta, True, 91, 'end')
        acumulado += parte
    assert acumulado == total


def _orden(lienzo, filas):
    valores = sorted([int(fila[0]) for fila in filas[1:] for _ in range(int(fila[1]))])
    total = len(valores)
    assert 3 <= total <= 16
    ancho = 637 / total
    lienzo.text(360, 40, filas[0][0] + ' en orden de menor a mayor', 22, tinta)
    for indice, valor in enumerate(valores):
        x = 41 + ancho * (indice + .5)
        central = (total - 1)//2 <= indice <= total//2
        color = colores[2] if central else colores[0]
        lienzo.text(x, 90, indice+1, 18, color, True, ancho - 4)
        lienzo.box(x - ancho*.46, 101, ancho*.92, 58, color if central else fondos[0], 6)
        lienzo.text(x, 139, valor, 25, blanco if central else tinta, True, ancho - 9)
        if central:
            lienzo.arrow(x, 192, x, 167, color, 3)
    rotulo = f'Posición central  ·  {(total+1)//2}' if total % 2 else f'Posiciones centrales  ·  {total//2} y {total//2+1}'
    lienzo.text(360, 229, rotulo, 21, colores[2])


def _puntos(lienzo, filas):
    frecuencias = {int(f[0]):int(f[1]) for f in filas[1:]}
    primero, ultimo = min(frecuencias), max(frecuencias)
    numero = ultimo - primero + 1
    maximo = max(frecuencias.values())
    assert 2 <= numero <= 16 and 1 <= maximo <= 9 and min(frecuencias.values()) >= 0
    ancho = 640 / numero
    alto = min(40, 155 / maximo)
    lienzo.text(360, 38, filas[0][0]+'   ·   Cada punto representa '+filas[0][1], 20, tinta)
    lienzo.line(40, 209, 680, 209, gris, 2)
    for indice in range(numero):
        valor = primero + indice
        frecuencia = frecuencias.get(valor, 0)
        x = 40 + (indice+.5) * ancho
        lienzo.text(x, 235, valor, 20, tinta, True, ancho-2)
        for nivel in range(frecuencia):
            lienzo.dot(x, 204 - alto * (nivel+.5), min(14, alto * .41), colores[0])


def _recta(lienzo, filas):
    assert 2 <= len(filas)-1 <= 4
    for indice in range(6):
        x = 209 + 435 * indice / 5
        lienzo.line(x, 46, x, 232, linea, 2)
        lienzo.text(x, 33, _numero(indice / 5), 19, gris)
    for indice, (nombre, favorables, casos) in enumerate(filas[1:]):
        p = _cantidad(favorables) / _cantidad(casos)
        assert 0 <= p <= 1 and (p*10000).denominator == 1
        y = 48 + (indice+.5) * 186 / (len(filas) - 1)
        lienzo.text(184, y+6, nombre, 20, tinta, True, 149, 'end')
        lienzo.line(209, y, 644, y, linea, 4)
        x = 209 + 435 * float(p)
        if p:
            lienzo.line(209, y, x, y, colores[indice], 5)
        lienzo.dot(x, y, 8, colores[indice])
        alineacion = 'end' if p > .82 else 'start'
        lugar = x - 13 if p > .82 else x + 13
        lienzo.box(lugar - (71 if p > .82 else 0), y-14, 71, 29, blanco, 5)
        lienzo.text(lugar, y+7, _numero(p), 19, colores[indice], True, 70, alineacion)


def _tarjetas(lienzo, filas):
    grupos = [fila[0]for fila in filas[1:]]
    assert 2 <= len(grupos) <= 5
    cantidad = [int(fila[1])for fila in filas[1:]]
    total = sum(cantidad)
    assert 4 <= total <= 20 and min(cantidad)>0
    columnas = techo(total/2) if total>7 else total
    ancho = 645 / columnas
    lugar = 0
    for indice, repeticiones in enumerate(cantidad):
        for numero in range(repeticiones):
            x = 37 + (lugar%columnas+.5)*ancho
            y = 125 if total<=7 else 72 + (lugar // columnas)*111
            lienzo.box(x-ancho*.455, y-45, ancho*.91, 90, fondos[indice], 11, colores[indice], 1.6)
            lienzo.text(x, y - 4, grupos[indice], 21, colores[indice], True, ancho*.85)
            lienzo.text(x, y + 27, numero+1, 19, tinta)
            lugar += 1


def datos7(figura):
    prefijo, estilo, escala, pie, *datos = (parte.replace('_',' ') for parte in figura.split())
    assert prefijo == 'datos7'
    filas = [fila.split('~')for fila in datos]
    lienzo = SVG(0)
    lienzo.box(18, 10, 684, 241, blanco, 16)
    if estilo == 'tabla':
        _tabla(lienzo, filas, False)
    elif estilo == 'dobles':
        _series(lienzo, filas, int(escala), 'dobles')
    elif estilo == 'barras':
        _barras(lienzo, filas, _cantidad(escala))
    elif estilo == 'franjas':
        _franjas(lienzo, filas)
    elif estilo == 'circular':
        _circular(lienzo, filas, escala)
    elif estilo == 'orden':
        _orden(lienzo, filas)
    elif estilo == 'puntos':
        _puntos(lienzo, filas)
    elif estilo == 'recta':
        _recta(lienzo, filas)
    elif estilo == 'tarjetas':
        _tarjetas(lienzo, filas)
    else:
        raise ValueError(figura)
    lienzo.cap(pie)
    return lienzo.out()
