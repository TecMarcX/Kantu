"""Esquemas de regularidad, equivalencia y cambio para cuarto de secundaria."""
from math import sqrt as raiz
from figures import SVG as Lienzo, blue as azul, ink as tinta, mint as verde, white as blanco, violet as morado
from regularidad_secundaria_tres import (
    _ejes as ejes, _grafica as grafica, _leyenda as leyenda, _numero as numero,
    rojo, gris, texto, claro,
)

colores = (azul, verde, morado, rojo)


def _sumas(dibujo, n):
    # Cada columna conserva la posición del término en las tres filas.
    filas = {
        1: ('Lote', 'Aporte', [5, 10, 20, 40, 80], 'Saldo', [5, 15, 35, 75, 155], 'Último lote 80   ·   Total 155   ·   Sobran 5'),
        2: ('Posición', 'Suma', [2, 6, 18, 54, 162, 486, ''], 'Triple', ['', 6, 18, 54, 162, 486, 1458], 'Las columnas centrales se cancelan al restar'),
        3: ('Grupo', 'Retiro (m)', [48, 24, 12, 6, 3], 'Saldo (m)', [48, 24, 12, 6, 3], 'Se retiran 93 m de los 96 m disponibles'),
        4: ('Turno', 'Con r = 1', [7] * 6, 'Con r = 0', [7, 0, 0, 0, 0, 0], 'Seis sumandos iguales o solo el primero no nulo'),
        5: ('Jugada', 'Cambio', [8, -4, 2, -1, .5], 'Saldo', [8, 4, 6, 5, 5.5], 'El saldo baja con cada cambio negativo'),
        6: ('Lote', 'Tarjetas', [3, 6, 12, 24, 48, 96, 192], 'Saldo', [3, 9, 21, 45, 93, 189, 381], 'Del lote 4 al 7 se reservan 381 − 21 = 360'),
        7: ('Colección', 'Peso', [1, 3, 9, 27, 81], 'Tarjetas', [8, 24, 72, 216, 648], 'Los pesos suman 121 y el total es 121 × 8'),
        8: ('Entrega', 'Con r = 3', [6, 18, 54], 'Con r = −4', [6, -24, 96], 'Ambas suman 78, solo una admite entregas positivas'),
        9: ('Día', 'Visitas', [7, 14, 28, 56, 112, 224], 'Saldo', [7, 21, 49, 105, 217, 441], 'El saldo supera 400 por primera vez el día 6'),
    }
    if n == 10:
        for i, (x, lado) in enumerate(zip([136, 321, 472, 606], [16, 8, 4, 2])):
            s = 9 * lado
            dibujo.box(x - s/2, 98 - s/2, s, s, colores[i], 1)
            dibujo.text(x, 202, f'{lado} cm', 23, texto)
            dibujo.text(x, 234, f'{lado**2} cm²', 24, colores[i])
        dibujo.cap('La mitad del lado deja un cuarto del área')
        return
    paso, rotulo, primera, segundo, otra, pie = filas[n]
    ancho = 532 / len(primera)
    for i, (nombre, serie, color) in enumerate(((paso, range(1, len(primera)+1), texto), (rotulo, primera, azul), (segundo, otra, verde))):
        y = 53 + 75 * i
        dibujo.text(97, y + 8, nombre, 22, color, w=129)
        for j, valor in enumerate(serie):
            if valor == '':
                continue
            destacar = (n == 1 and j == 4) or (n == 2 and j in (0, 6)) or (n == 5 and j % 2) or (n == 6 and j >= 3) or (n == 8 and valor < 0) or (n == 9 and valor > 400)
            x = 158 + (j + .5) * ancho
            dibujo.box(x - ancho/2 + 3, y - 28, ancho - 6, 57, '#ffedcf' if destacar else claro)
            dibujo.text(x, y + 9, numero(valor), 27, color, w=ancho - 11)
    dibujo.cap(pie)


def _ampliacion(dibujo, n):
    # Ventana cercana al cruce para distinguir hasta una décima entre las dos rectas.
    if n == 19:
        origen_x, origen_y, amplitud = 3, 4, 3
        filas = [(-1, 10), (-1.1, 10.4), (-1.1, 10.5)]
        detalles = ('x + y = 10', 'b = 10,4', 'b = 10,5', '(4, 6) y (5, 5)')
        puntos = [(4, 6), (5, 5)]
        pie = 'Detalle de los cruces con 1,1x + y = b'
    else:
        origen_x, origen_y, amplitud = 7, 5, 4
        filas = [(-1, 16), (-2/3, 13), (-1.5, 20)]
        detalles = ('x + y = 16', '2x + 3y = 39', '3x + 2y = 40', '(9, 7)')
        puntos = [(9, 7)]
        pie = 'En el cruce de las dos primeras, 3x + 2y vale 41'
    def ubicar(x, y):
        return 70 + 383*(x - origen_x)/amplitud, 209 - 172*(y - origen_y)/amplitud
    for i in range(amplitud+1):
        x, y = ubicar(origen_x + i, origen_y + i)
        dibujo.line(x, 37, x, 209, gris, 2)
        dibujo.line(70, y, 453, y, gris, 2)
        dibujo.text(55, y+6, i+origen_y, 19, texto)
        dibujo.text(x, 232, i+origen_x, 19, texto)
    dibujo.text(65, 27, 'y', 19, tinta)
    dibujo.text(468, 216, 'x', 19, tinta)
    for i, (pendiente, corte) in enumerate(filas):
        inicio = max(origen_x, (origen_y + amplitud - corte)/pendiente)
        fin = min(origen_x + amplitud, (origen_y - corte)/pendiente)
        dibujo.line(*ubicar(inicio, inicio*pendiente+corte), *ubicar(fin, fin*pendiente+corte), colores[i], 3)
    for par in puntos:
        dibujo.dot(*ubicar(*par), 6, rojo, blanco, 1.5)
    leyenda(dibujo, list(zip(colores, detalles)))
    dibujo.cap(pie)


def _sistemas(dibujo, n):
    if n in (19, 20):
        _ampliacion(dibujo, n)
        return
    # Los extremos recortan cada recta al área de dibujo, sin prolongarla fuera de los ejes.
    datos = {
        11: ((0, 100, 0, 80, 20, 20), [(-1, 80, 0, 80), (-2/3, 200/3, 0, 100)], [(40, 40)], ['x + y = 80', '2x + 3y = 200', '(40, 40)'], 'La segunda fila cuenta cuartos de ficha'),
        12: ((0, 60, 0, 60, 10, 15), [(-1, 60, 0, 60), (2, -18, 9, 39)], [(26, 34)], ['x + y = 60', 'y = 2x − 18', '(26, 34)'], 'Las coordenadas son las cantidades iniciales'),
        13: ((0, 10, 0, 10, 2, 2), [(-1, 10, 0, 10), (2, -2, 1, 6)], [(4, 6)], ['x + y = 10', '2x − y = 2', '3x = 12', '(4, 6)'], 'La suma fija x y la primera fila recupera y'),
        14: ((0, 6, 0, 12, 1, 3), [(-2, 11, 0, 5.5)], [(3, 5)], ['2x + y = 11', 'x = 3', '(3, 5)'], 'La recta vertical fija la primera coordenada'),
        15: ((0, 6, 0, 8, 1, 2), [(-1.5, 8, 0, 16/3), (-.25, 3, 0, 6)], [(4, 2)], ['3x + 2y = 16', 'x + 4y = 12', '(4, 2)'], 'Los productos cruzados son distintos, 12 y 2'),
        16: ((0, 9, 0, 6, 1, 2), [(-2/3, 6, 0, 9)], [(9, 0), (6, 2), (3, 4), (0, 6)], ['2x + 3y = 18', 'Cuatro pares'], 'Las dos filas coinciden sobre la misma recta'),
        17: ((0, 14, 0, 8, 2, 2), [(-.5, 6, 0, 12), (-.5, 6.5, 0, 13)], [], ['x + 2y = 12', '3x + 6y = 39'], 'El informe sin corregir da una paralela distinta'),
        18: ((0, 8, 0, 8, 1, 2), [(-1, 8, 0, 8), (-2, 8, 0, 4), (-3, 8, 0, 8/3)], [(0, 8)], ['k = 1', 'k = 2', 'k = 3', '(0, 8)'], 'Las rectas kx + y = 8 pasan por el mismo punto'),
        29: ((0, 8, 0, 40, 1, 10), [(2, 10, 0, 8), (4, 4, 0, 8), (2, 15, 0, 8)], [(3, 16), (5.5, 26)], ['A = 10 + 2x', 'B = 4 + 4x', 'A + 5', 'x = 3 y x = 5,5'], 'Del empate al momento en que B supera a A en 5'),
    }
    limites, rectas, puntos, frases, pie = datos[n]
    detalles = list(zip(colores, frases))
    if puntos:
        detalles[-1] = (rojo, frases[-1])
    grafica(dibujo, limites, [(0, *r) for r in rectas], puntos, detalles, pie)
    if n in (13, 14):
        x = 70 + 383 * puntos[0][0] / limites[1]
        dibujo.line(x, 37, x, 209, morado if n == 13 else verde, 4)
        dibujo.dot(x, 209 - 172 * puntos[0][1] / limites[3], 7, rojo, blanco, 1.5)


def _limites(dibujo, n):
    # Un punto hueco excluye el extremo. La franja representa entradas reales.
    datos = {
        21: (0, 8, 1, 1, 6, True, False, '2 + 5x < 14 + 3x', 'El pedido empieza en 1 y excluye el empate en 6'),
        22: (0, 9, 1, 4, 9, True, True, '36 − 4x ≤ 12 + 2x', 'Se admiten las jornadas completas del 4 al 9'),
        23: (10, 30, 2, 14, 20, True, False, 'Ambos caben y A ocupa más', 'Desde 14 inclusive hasta antes de 20 cm'),
        24: (2, 10, 1, 5, None, True, False, '15 + 3(x − 2) ≥ 12 + 2(x + 1)', 'Se incluyen el empate en 5 y pedidos mayores'),
        25: (0, 10, 1, 2, 9, True, True, '7x + 12 ≤ 7x + 15', 'Todos los pedidos permitidos, ocho en total'),
        26: (1, 9, 1, None, None, False, False, '5(x + 3) < 5x + 12', 'Ningún pedido cumple la condición 15 < 12'),
        27: (2, 10, 1, 5, 8.5, True, False, 'x ≥ 5   y   x < 8,5', 'Se aceptan cuatro tamaños enteros de lote'),
    }
    if n == 28:
        for i, (caso, forma, resultado) in enumerate([('k = 5', '2x ≤ 6', 'x ≤ 3'), ('k = 1', '−2x ≤ 6', 'x ≥ −3'), ('k = 3', '0 ≤ 6', 'Todo real')]):
            y = 53 + 74*i
            for j, valor in enumerate([caso, forma, resultado]):
                x = 140 + j*220
                dibujo.box(x - 91, y - 29, 182, 58, claro)
                dibujo.text(x, y+9, valor, 26, colores[i], w=162)
                if j < 2:
                    dibujo.arrow(x + 98, y, x + 124, y, texto, 3)
        dibujo.cap('El signo de k − 3 determina cómo dividir')
        return
    inicio, fin, salto, a, b, incluye_a, incluye_b, titulo, pie = datos[n]
    def posicion(x):
        return 72 + (x - inicio) * 576 / (fin - inicio)
    dibujo.text(360, 58, titulo, 31, tinta, w=621)
    dibujo.line(50, 124, 670, 124, texto, 3)
    for x in range(inicio, fin + 1, salto):
        u = posicion(x)
        dibujo.line(u, 114, u, 134, texto, 3)
        dibujo.text(u, 162, numero(x), 22, texto)
    if a is None:
        dibujo.text(360, 216, 'Conjunto vacío', 25, rojo)
    else:
        if n == 23:
            dibujo.line(posicion(a), 124, posicion(b), 124, azul, 8)
            dibujo.text(360, 217, 'Tramo continuo de longitudes', 23, azul)
        else:
            for x in range(inicio, fin + 1):
                if a <= x and (b is None or x < b or x == b and incluye_b):
                    dibujo.dot(posicion(x), 124, 10, azul, blanco, 2)
            dibujo.text(360, 217, 'Puntos azules para enteros permitidos', 22, azul)
        for x, incluido in ((a, incluye_a), (b, incluye_b)):
            if x is not None:
                dibujo.dot(posicion(x), 124, 10, azul if incluido else blanco, azul, 3)
                if not incluido:
                    dibujo.text(posicion(x), 101, numero(x), 21, rojo)
        if b is None:
            dibujo.arrow(662, 124, 687, 124, azul, 4)
    dibujo.cap(pie)


def _reparto(dibujo, n):
    # Las longitudes usan las cuotas reales de cada modelo. En 37 y 39 las dos filas tienen la misma escala.
    datos = {
        30: ('Lectores', [15, 20, 25], 'Libros', [45, 60, 75], 'Cada lector equivale a tres libros'),
        31: ('Pesos', [8, 12, 15], 'Etiquetas', [16, 24, 30], 'Las razones son 8/12 = 2/3 y 12/15 = 4/5'),
        32: ('Pesos', [3, 2, 1], 'Piezas', [30, 20, 10], '2 × 30 = 3 × 20 = 6 × 10 = 60 minutos'),
        33: ('Presencias', [12, 24, 12], 'Hojas', [24, 48, 24], 'Dos hojas por cada participación en los turnos'),
        34: ('Fichas', [18, 36, 18], 'Minutos', [36, 36, 40], 'La última sede necesita una quinta ronda'),
        35: ('Extras', [24, 36, 60], 'Final', [44, 56, 80], 'La base común suma 20 a cada cuota'),
        36: ('Ideal', [24, 36, 60], 'Con tope', [30, 45, 45], 'El tercer grupo admite como máximo 45'),
        37: ('Ideal', [3.4, 5.1, 8.5], 'Entradas', [3, 5, 9], 'C obtiene la última plaza por el resto de 0,5'),
        38: ('Pesos', [2, 3, 5], 'Láminas', [30, 45, 75], 'La cuota de 75 revela el peso 75 ÷ 15 = 5'),
        39: ('Antes', [24, 36, 60], 'Después', [20, 30, 50, 20], 'El nuevo grupo recibe 4 + 6 + 10 = 20'),
    }
    primero, fila, segundo, otra, pie = datos[n]
    for i, (rotulo, valores) in enumerate(((primero, fila), (segundo, otra))):
        y = 46 + i * 107
        dibujo.text(94, y+32, rotulo, 24, texto, w=127)
        x = 164
        for j, valor in enumerate(valores):
            largo = 514 * valor/sum(valores)
            dibujo.box(x + 1, y, largo - 2, 51, colores[j], 5)
            dibujo.text(x + largo/2, y + 34, numero(valor), 25, blanco, w=largo - 10)
            dibujo.text(x + largo/2, y - 8, 'ABCD'[j], 20, colores[j])
            x += largo
    dibujo.text(412, 233, 'Cada fila muestra su propio total', 20, texto)
    dibujo.cap(pie)


def _cuadraticas(dibujo, n):
    if n == 46:
        dibujo.box(63, 40, 256, 192, '#d8f5ed', 1, verde, 3)
        dibujo.box(95, 72, 192, 128, blanco, 1, azul, 3)
        dibujo.text(191, 62, '2 cm', 19, verde)
        dibujo.text(191, 131, '12 × 8 cm', 24, azul)
        dibujo.text(191, 160, '96 cm²', 24, azul)
        for i, (rotulo, dato) in enumerate([('Exterior', '16 × 12 = 192 cm²'), ('Solo el borde', '192 − 96 = 96 cm²')]):
            y = 28 + 106*i
            dibujo.box(345, y, 336, 93, claro)
            dibujo.text(513, y+33, rotulo, 21, texto)
            dibujo.text(513, y+70, dato, 25, tinta)
        dibujo.cap('Cada dimensión exterior gana dos veces el borde')
        return
    if n == 55:
        punto = ejes(dibujo, (0, 7, 0, 24, 1, 6), 'xP')
        for x in range(8):
            dibujo.dot(*punto(x, -x*x + 7*x + 8), 8, rojo if x in (3, 4) else azul, blanco, 2)
        leyenda(dibujo, [(azul, 'Equipos enteros'), (rojo, '3 o 4 equipos'), (tinta, 'Máximo de 20')])
        dibujo.cap('Solo se admiten cantidades enteras de equipos')
        return
    # Formato de cada arco: coeficientes a, b, c y extremos del tramo visible.
    datos = {
        40: ((0, 6, 0, 120, 1, 30), [(3, 0, 0, 0, 6), (0, 15, 0, 0, 6)], [(0, 0), (5, 75)], ['3x²', '15x', '(0, 0) y (5, 75)'], 'Dividir por x haría perder el cruce del origen'),
        41: ((0, 9, 0, 24, 1, 6), [(-1, 9, 0, 0, 9), (0, 0, 20, 0, 9)], [(4, 20), (5, 20)], ['x(9 − x)', 'Área 20', 'x = 4 o x = 5'], 'Las dimensiones se intercambian al girar la pieza'),
        42: ((-3, 3, -8, 16, 1, 4), [(2, 1, -6, -3, 3)], [(-2, 0), (1.5, 0)], ['2x² + x − 6', '−2 y 1,5'], 'Con lados positivos, el diseño requiere x > 1,5'),
        43: ((0, 5, -1, 6, 1, 1), [(.5, -2.5, 3, 0, 5), (1, -5, 6, 0, 5)], [(2, 0), (3, 0)], ['f(x)', '2f(x)', 'x = 2 o x = 3'], 'Las alturas se duplican y los ceros permanecen'),
        44: ((0, 6, -2, 8, 1, 2), [(1, -6, 7, 0, 6)], [(3-raiz(2), 0), (3+raiz(2), 0)], ['(x − 3)² − 2', '3 − √2 y 3 + √2'], 'Ambos ceros distan √2 del eje x = 3'),
        45: ((-1, 3, -6, 12, 1, 3), [(3, -5, -2, -1, 3)], [(-1/3, 0), (2, 0)], ['3x² − 5x − 2', '−1/3 y 2'], 'Solo la raíz 2 representa cajas completas'),
        47: ((-3, 6, -40, 30, 1, 10), [(3, -9, -30, -3, 6)], [(-2, 0), (5, 0), (0, -30)], ['3(x + 2)(x − 5)', 'Ceros −2 y 5', '(0, −30)'], 'La altura inicial fija la escala de la parábola'),
        48: ((0, 8, -2, 6, 1, 2), [(1, -8, 16, 4-raiz(6), 4+raiz(6)), (1, -8, 15, 4-raiz(7), 4+raiz(7)), (1, -8, 17, 4-raiz(5), 4+raiz(5))], [(3, 0), (4, 0), (5, 0)], ['f = (x − 4)²', 'g = f − 1', 'h = f + 1', 'Ceros de f y g'], 'La curva superior no alcanza el eje horizontal'),
        49: ((0, 4, 0, 60, 1, 15), [(1, 6, 9, 0, 4), (1, 8, 7, 0, 4)], [(1, 16)], ['(x + 3)²', '(x + 1)(x + 7)', '(1, 16)'], 'Los dos diseños ocupan 16 cm² cuando x = 1'),
        50: ((0, 6, -3, 3, 1, 1), [(.5, -3, 2.5, 0, 6)], [(1, 0), (5, 0), (3, -2), (0, 2.5)], ['0,5(x − 3)² − 2', 'Vértice (3, −2)', 'Ceros 1 y 5'], 'El eje x = 3 divide el perfil en dos mitades'),
        51: ((-5, 5, -2, 8, 1, 2), [(1, -4, 3, -1, 5), (1, 4, 3, -5, 1)], [(2, -1), (-2, -1), (0, 3)], ['(x − 2)² − 1', '(x + 2)² − 1', 'Mínimos en ±2'], 'En los reales ambas alcanzan la altura mínima −1'),
        52: ((-1, 5, 0, 12, 1, 3), [(1, -4, 4, -1, 5), (2, -4, 4, -1, 1+raiz(5))], [(2, 0), (1, 2), (0, 4)], ['x² − 4x + 4', '2x² − 4x + 4', '(2, 0) y (1, 2)'], 'Misma altura inicial y dos vértices distintos'),
        53: ((0, 6, 0, 20, 1, 5), [(1, -10, 27, 1, 3)], [(1, 18), (3, 6)], ['(x − 5)² + 2', '1 ≤ x ≤ 3', '(1, 18) y (3, 6)'], 'Solo se construye el tramo de alturas 6 a 18'),
        54: ((0, 8, 0, 8, 1, 2), [(-.5, 4, 0, 0, 8), (0, 0, 6, 2, 6)], [(2, 6), (6, 6), (4, 8)], ['−0,5x² + 4x', 'Ancho de 4 m', 'Cima (4, 8)'], 'El tramo a 6 m de altura va desde x = 2 hasta x = 6'),
        56: ((0, 24, 0, 1200, 4, 300), [(-4, 56, 960, 0, 24)], [(7, 1156), (0, 960), (24, 0)], ['Rebaja en S/', 'Ingreso en S/', '(7, 1156)'], 'El modelo continuo alcanza su máximo en un entero'),
        57: ((0, 8, 0, 24, 1, 6), [(.5, -2, 5, 0, 8)], [(0, 5), (2, 3), (4, 5), (6, 11), (8, 21)], ['0,5x² − 2x + 5', 'Paso de 2', 'Predicción 21'], 'Con paso 2, la segunda diferencia es 8a = 4'),
        58: ((0, 6, 0, 10, 1, 2), [(-1, 6, 0, 0, 6), (-.5, 3, 0, 0, 6)], [(3, 9), (3, 4.5)], ['A = x(6 − x)', 'B = A/2', '9 frente a 4,5'], 'La altura en el centro distingue los dos perfiles'),
        59: ((0, 5, 0, 12, 1, 3), [(1, -4, 7, 0, 5), (0, 1, 3, 0, 5)], [(1, 4), (4, 7)], ['x² − 4x + 7', 'x + 3', '(1, 4) y (4, 7)'], 'La recta está más alta entre los dos cruces'),
        60: ((0, 10, 0, 40, 1, 8), [(-1, 12, 0, 2, 9), (0, 0, 32, 4, 8)], [(2, 20), (4, 32), (6, 36), (8, 32), (9, 27)], ['A = x(12 − x)', 'Área 32 m²', 'Máximo 36 m²'], 'Para lados de 2 a 9 m, el área va de 20 a 36 m²'),
    }
    limites, curvas, puntos, frases, pie = datos[n]
    detalles = [(azul, frases[0])]
    if len(curvas) > 1:
        detalles.extend(zip((verde, morado), frases[1:len(curvas)]))
    detalles.extend((tinta, t) for t in frases[len(curvas):-1])
    detalles.append((rojo, frases[-1]))
    grafica(dibujo, limites, curvas, puntos, detalles, pie, {54:'xh', 56:'xI', 60:'xA'}.get(n, 'xy'))


def regularidad_cuatro(codigo):
    """Produce un esquema vectorial propio del caso resuelto."""
    n = int(codigo)
    dibujo = Lienzo((n-1) % 5)
    dibujo.box(19, 12, 682, 235, blanco, 18)
    if 1 <= n <= 10:
        _sumas(dibujo, n)
    elif n <= 20 or n == 29:
        _sistemas(dibujo, n)
    elif n <= 28:
        _limites(dibujo, n)
    elif n <= 39:
        _reparto(dibujo, n)
    else:
        _cuadraticas(dibujo, n)
    return dibujo.out()
