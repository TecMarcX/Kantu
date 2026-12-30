"""Representaciones estadísticas y situaciones de azar de quinto de primaria."""
from math import ceil as techo, pi, cos as coseno, sin as seno
from figures import SVG, A as tonos, B as fondos, white as blanco, ink as tinta, gray as gris, red as rojo, blue as azul, mint as verde


def _tabla(lienzo, filas):
    """Reserva más espacio a la primera columna, donde se identifican los grupos."""
    cantidad = len(filas[0])
    assert 2 <= cantidad <= 5 and 2 <= len(filas) <= 7
    anchos = [218] + [454 / (cantidad - 1)] * (cantidad - 1)
    alto = 234 / len(filas)
    lienzo.box(24, 14, 672, 234, blanco, 15)
    lienzo.box(24, 14, 672, alto, tinta, 11)
    for indice, fila in enumerate(filas):
        assert len(fila) == cantidad
        arriba = 14 + alto * indice
        if indice > 1:
            lienzo.line(38, arriba, 682, arriba, '#c7dce8', 1.5)
        izquierda = 24
        for columna, (ancho, valor) in enumerate(zip(anchos, fila)):
            if indice == 0 and columna > 0:
                lienzo.line(izquierda, 14 + alto, izquierda, 244, '#c7dce8', 1.5)
            color = blanco if indice == 0 else tonos[(indice - 1) % 4] if columna == 0 else rojo if valor == '?' else tinta
            lienzo.text(izquierda + ancho / 2, arriba + alto / 2 + 7, valor, min(25, alto * .68), color, True, ancho - 12)
            izquierda += ancho


def _pictograma(lienzo, etiquetas, valores, clave, vertical):
    assert clave > 1 and all(valor % clave == 0 for valor in valores)
    cantidades = [valor // clave for valor in valores]
    mayor = max(cantidades)
    assert 1 <= mayor <= 8 and len(cantidades) <= 5
    lienzo.box(18, 12, 684, 237, blanco, 18)
    for indice, (etiqueta, cantidad) in enumerate(zip(etiquetas, cantidades)):
        if vertical:
            ancho = 656 / len(cantidades)
            centro = 32 + ancho * (indice + .5)
            salto = 185 / mayor
            lienzo.text(centro, 235, etiqueta, 23, tinta, True, ancho - 10)
            lienzo.line(centro - ancho * .4, 207, centro + ancho * .4, 207, tonos[indice], 3)
            for numero in range(cantidad):
                lienzo.star(centro, 206 - salto * (numero + .5), min(23, salto * .46))
        else:
            alto = 226 / len(cantidades)
            centro = 18 + alto * (indice + .5)
            salto = min(69, 468 / mayor)
            lienzo.text(191, centro + 8, etiqueta, 24, tonos[indice], True, 158, 'end')
            for numero in range(cantidad):
                lienzo.star(209 + salto * (numero + .5), centro, min(23, alto * .4, salto * .44))
            if indice:
                lienzo.line(38, centro - alto / 2, 685, centro - alto / 2, '#d5e3ec', 1.4)


def _barras(lienzo, etiquetas, valores, escala, vertical):
    assert escala > 0 and escala % 10 == 0 and max(valores) > 0
    saltos = techo(max(valores) / escala)
    assert 1 <= saltos <= 7 and len(valores) <= 5
    lienzo.box(18, 12, 684, 237, blanco, 18)
    if vertical:
        unidad = 159 / (saltos * escala)
        espacio = 594 / len(valores)
        for numero in range(saltos + 1):
            nivel = 205 - numero * escala * unidad
            lienzo.line(87, nivel, 681, nivel, '#bcd7e8', 1.8)
            lienzo.text(75, nivel + 7, numero * escala, 20, gris, True, 55, 'end')
        for indice, (nombre, valor) in enumerate(zip(etiquetas, valores)):
            centro = 87 + espacio * (indice + .5)
            alto = valor * unidad
            if valor:
                lienzo.box(centro - espacio * .28, 205 - alto, espacio * .56, alto, tonos[indice], 0)
            lienzo.text(centro, 199 - alto, valor, 22, tinta)
            lienzo.text(centro, 235, nombre, 22, tinta, True, espacio - 9)
        lienzo.line(87, 205, 681, 205, tinta, 2)
        lienzo.line(87, 205, 87, 42, tinta, 2)
    else:
        unidad = 450 / (saltos * escala)
        espacio = 187 / len(valores)
        for numero in range(saltos + 1):
            lugar = 178 + numero * escala * unidad
            lienzo.line(lugar, 23, lugar, 210, '#bcd7e8', 1.7)
            lienzo.text(lugar, 235, numero * escala, 20, gris)
        for indice, (nombre, valor) in enumerate(zip(etiquetas, valores)):
            centro = 23 + espacio * (indice + .5)
            ancho = valor * unidad
            if valor:
                lienzo.box(178, centro - espacio * .29, ancho, espacio * .58, tonos[indice], 0)
            lienzo.text(166, centro + 7, nombre, 22, tinta, True, 134, 'end')
            lienzo.text(187 + ancho, centro + 7, valor, 21, tinta, True, 55, 'start')
        lienzo.line(178, 23, 178, 210, tinta, 2)
        lienzo.line(178, 210, 628, 210, tinta, 2)


def _columnas(lienzo, etiquetas, valores, nivel, puntos):
    """Representa frecuencias con puntos o compara cantidades con una línea de referencia."""
    assert 2 <= len(valores) <= 7
    maximo = max(max(valores), nivel)
    assert 1 <= maximo <= 18
    lienzo.box(18, 12, 684, 237, blanco, 18)
    ancho = 648 / len(valores)
    alto = 156 / maximo
    for indice, (etiqueta, valor) in enumerate(zip(etiquetas, valores)):
        centro = 36 + ancho * (indice + .5)
        tono = tonos[indice % 4] if not puntos else (verde if valor == max(valores) else azul)
        for numero in range(valor):
            arriba = 206 - (numero + 1) * alto
            if puntos:
                lienzo.dot(centro, arriba + alto / 2, min(15, alto * .4), tono)
            else:
                lienzo.box(centro - ancho * .29, arriba + 1, ancho * .58, alto - 1.8, tono, 2)
        if not nivel:
            lienzo.text(centro, 198 - valor * alto, valor, 22, tinta)
        lienzo.text(centro, 237, etiqueta, 23, tinta, True, ancho - 8)
    lienzo.line(37, 206, 683, 206, gris, 2)
    if nivel:
        altura = 206 - nivel * alto
        lienzo.elem('line', x1=28, x2=692, y1=altura, y2=altura, stroke='#b92330', stroke_width=3, stroke_dasharray='8 5')

        # Una pequeña reserva blanca mantiene las cifras legibles si tocan la referencia.
        for indice, valor in enumerate(valores):
            centro = 36 + ancho * (indice + .5)
            posicion = 198 - valor * alto
            if posicion - 20 < altura < posicion + 5:
                lienzo.box(centro - 17, posicion - 19, 34, 23, blanco, 4)
            lienzo.text(centro, posicion, valor, 22, tinta)


def _azar(lienzo, etiquetas, cantidades, ruleta):
    total = sum(cantidades)
    assert 2 <= len(etiquetas) <= 4 and 2 <= total <= 12
    lienzo.box(18, 12, 684, 237, blanco, 18)
    if not ruleta:
        lienzo.box(42, 31, 348, 198, '#eef5fc', 20, '#cadae8', 2)
    posicion = 0
    for indice, (nombre, cantidad) in enumerate(zip(etiquetas, cantidades)):
        tono = tonos[indice]
        letra = chr(65 + indice)
        altura = 129 + 55 * (indice - (len(etiquetas) - 1) / 2)
        lienzo.dot(441, altura, 19, tono)
        lienzo.text(441, altura + 7, letra, 21, blanco)
        lienzo.text(478, altura + 7, nombre, 23, tinta, True, 163, 'start')
        lienzo.text(666, altura + 7, cantidad, 24, tono, True, 41, 'end')
        for _ in range(cantidad):
            if ruleta:
                inicio = -pi / 2 + posicion * 2 * pi / total
                fin = inicio + 2 * pi / total
                medio = (inicio + fin) / 2
                borde = f'M215 130 L{215 + 106*coseno(inicio):.3f} {130 + 106*seno(inicio):.3f} A106 106 0 0 1 {215 + 106*coseno(fin):.3f} {130 + 106*seno(fin):.3f} Z'
                lienzo.path(borde, tono, blanco, 2.5)
                lienzo.text(215 + 73 * coseno(medio), 137 + 73 * seno(medio), letra, 24, blanco)
            else:
                filas = techo(total / 4)
                fila, columna = divmod(posicion, 4)
                centro = 216 + 79 * (columna - (min(4, total - 4 * fila) - 1) / 2)
                arriba = 130 + 61 * (fila - (filas - 1) / 2)
                lienzo.dot(centro, arriba, 24, tono)
                lienzo.text(centro, arriba + 8, letra, 25, blanco)
            posicion += 1
    if ruleta:
        lienzo.dot(215, 130, 8, tinta)


def datos5(figura):
    """Recibe tipo, escala, leyenda y filas. Cada fila usa ~ para separar celdas."""
    prefijo, tipo, medida, leyenda, *filas = [parte.replace('_', ' ') for parte in figura.split()]
    assert prefijo == 'datos5'
    filas = [fila.split('~') for fila in filas]
    lienzo = SVG(0)
    if tipo == 'tabla':
        _tabla(lienzo, filas)
    else:
        etiquetas = [fila[0] for fila in filas]
        valores = [int(fila[1]) for fila in filas]
        assert min(valores) >= 0
        paso = int(medida)
        if tipo in ('estrellas', 'torres'):
            _pictograma(lienzo, etiquetas, valores, paso, tipo == 'torres')
        elif tipo in ('barras', 'bandas'):
            _barras(lienzo, etiquetas, valores, paso, tipo == 'barras')
        elif tipo in ('nivel', 'puntos'):
            _columnas(lienzo, etiquetas, valores, paso, tipo == 'puntos')
        elif tipo in ('bolsa', 'ruleta'):
            _azar(lienzo, etiquetas, valores, tipo == 'ruleta')
        else:
            raise ValueError(figura)
    lienzo.cap(leyenda)
    return lienzo.out()
