"""Modelos gráficos para regularidad, equivalencia y cambio de tercero."""
from figures import SVG as Lienzo, blue as azul, ink as tinta, mint as verde, white as blanco, violet as morado

rojo = '#b53f2d'
gris = '#d4e2ee'
texto = '#445f70'
claro = '#eef5fa'


def _numero(valor):
    return f'{valor:g}'.replace('-', '−').replace('.', ',')


def _leyenda(dibujo, lineas):
    for i, (color, titulo) in enumerate(lineas):
        y = 125 + (i - (len(lineas) - 1) / 2) * 52
        dibujo.box(484, y - 21, 205, 42, claro)
        dibujo.text(586, y + 8, titulo, 24, color, w=186)


def _ejes(dibujo, limites, letras):
    ancho, alto = 383, 172
    izq, der, bajo, alto_y, salto_x, salto_y = limites
    def ubicar(x, y):
        return 70 + ancho * (x - izq) / (der - izq), 209 - alto * (y - bajo) / (alto_y - bajo)
    for x in range(izq, der + 1, salto_x):
        u = ubicar(x, 0)[0]
        dibujo.line(u, 37, u, 209, gris, 2)
        dibujo.text(u, 235, _numero(x), 19, texto)
    for y in range(bajo, alto_y + 1, salto_y):
        v = ubicar(0, y)[1]
        dibujo.line(70, v, 453, v, gris, 2)
        dibujo.text(59, v + 6, _numero(y), 19, texto, align='end')
    centro_x, centro_y = ubicar(0, 0)
    dibujo.line(centro_x, 33, centro_x, 213, tinta, 3)
    dibujo.line(66, centro_y, 457, centro_y, tinta, 3)
    dibujo.text(470, centro_y + 6, letras[0], 19, tinta)
    dibujo.text(centro_x + 13, 29, letras[1], 20, tinta)
    return ubicar


def _grafica(dibujo, limites, curvas, puntos, leyenda, pie, letras='xy'):
    ubicar = _ejes(dibujo, limites, letras)
    for i, (a, b, c, inicio, fin) in enumerate(curvas):
        color = (azul, verde, morado)[i]
        def punto(x):
            return ubicar(x, a * x * x + b * x + c)
        x1, y1 = punto(inicio)
        x2, y2 = punto(fin)
        if a:
            # Un arco de Bézier cuadrático representa la parábola sin aproximarla por segmentos.
            centro = punto((inicio + fin) / 2)
            control = 2 * centro[1] - (y1 + y2) / 2
            dibujo.path(f'M {x1:.3f} {y1:.3f} Q {centro[0]:.3f} {control:.3f} {x2:.3f} {y2:.3f}', l=color, lw=4)
        else:
            dibujo.line(x1, y1, x2, y2, color, 4)
    for x, y in puntos:
        dibujo.dot(*ubicar(x, y), 7, rojo, blanco, 1.5)
    _leyenda(dibujo, leyenda)
    dibujo.cap(pie)


def _secuencia(dibujo, n):
    registros = {
        1: ('Ronda', 'Sumar 12', [6, 18, 30, 42], 'Triplicar', [6, 18, 54, 162], 'Desde la tercera ronda se distinguen las reglas'),
        2: ('Ronda', 'Pares', [5, 10, 20, 40, 80, 160], 'Tarjetas', [10, 20, 40, 80, 160, 320], 'Seis rondas contienen cinco duplicaciones'),
        3: ('Día', 'Quedan', [128, 64, 32, 16, 8], 'Usadas en total', [0, 64, 96, 112, 120], 'El registro del día cero es anterior al primer reparto'),
        4: ('Copia', 'Largo (cm)', [80, 60, 45, 33.75], 'Pérdida del paso', [0, 20, 15, 11.25], 'Conservar tres cuartos reduce cada vez menos cm'),
        5: ('Edición', 'Diseños', [6, 12, 24, 48, 96, 192, 384], 'Cambios', list(range(7)), 'Del segundo al quinto término, el factor es 2³ = 8'),
        6: ('Posición', 'Razón 3', [4, 12, 36], 'Razón −3', [4, -12, 36], 'Distintos términos centrales para los mismos extremos'),
        7: ('Ronda', 'Sumar 6', [10, 16, 22, 28, 34, 40], 'Duplicar', [2, 4, 8, 16, 32, 64], 'En la ronda 6, el segundo taller se adelanta en 24'),
        8: ('Pantalla', 'Puntos', [3, 9, 27, 81, 243, 729], 'Meta', [300] * 6, 'La cantidad supera 300 sin coincidir con 300'),
        10: ('Casilla', 'Anotado', [5, 10, 21, 40, 80], 'Corregido', [5, 10, 20, 40, 80], '10 × 2 = 20 y 40 ÷ 2 = 20'),
    }
    indice, uno, fila_a, dos, fila_b, pie = registros[n]
    inicio = 0 if n in (3, 4) else 1
    ancho = 501 / len(fila_a)
    for i, (nombre, datos, color) in enumerate([(indice, range(inicio, inicio + len(fila_a)), texto), (uno, fila_a, azul), (dos, fila_b, verde)]):
        y = 51 + 72 * i
        dibujo.lines(98, y, nombre, w=139, h=58, sz=23, c=color)
        for j, dato in enumerate(datos):
            x = 180 + ancho * (j + .5)
            destacado = (n == 10 and j == 2) or (n in (7, 8) and j == 5) or (n == 6 and j == 1)
            dibujo.box(x - ancho / 2 + 3, y - 27, ancho - 6, 56, '#ffedcf' if destacado else claro)
            dibujo.text(x, y + 9, _numero(dato), 26, color, w=ancho - 13)
    dibujo.cap(pie)


def _sistema(dibujo, n):
    # Cada recta incluye la expresión matemática y, por separado, sus extremos en el recuadro.
    datos = {
        11: ((0, 20, 0, 20, 5, 5), [('x + y = 18', -1, 18, 0, 18), ('3x + 5y = 74', -.6, 14.8, 0, 20)], [(8, 10)], '8 escolares y 10 generales cumplen ambas condiciones'),
        12: ((0, 24, 0, 24, 4, 6), [('x + y = 24', -1, 24, 0, 24), ('x = 2y + 3', .5, -1.5, 3, 24)], [(17, 7)], 'La relación entre tamaños coincide con el total'),
        13: ((0, 8, 0, 8, 1, 2), [('x + 2y = 13', -.5, 6.5, 0, 8), ('3x + 2y = 19', -1.5, 9.5, 1, 19/3)], [(3, 5)], 'Al restar, el costo de dos jugos se cancela'),
        14: ((0, 12, 0, 14, 2, 2), [('3x + 2y = 26', -1.5, 13, 0, 26/3), ('2x + 3y = 24', -2/3, 8, 0, 12)], [(6, 4)], 'Precio de la carpeta y precio del plumón en soles'),
        15: ((0, 6, 0, 12, 1, 3), [('y = 4 + x', 1, 4, 0, 6), ('y = 10 − x', -1, 10, 0, 6)], [(3, 7)], 'x en minutos e y en centímetros'),
        16: ((0, 4, 0, 24, 1, 4), [('A = 8 + 2x', 2, 8, 0, 4), ('B = 2 + 5x', 5, 2, 0, 4)], [(2, 12)], 'Con dos sellos los dos pedidos cuestan S/ 12'),
        17: ((0, 10, 0, 6, 2, 1), [('x + 2y = 10', -.5, 5, 0, 10), ('2x + 4y = 16', -.5, 4, 0, 8)], [], 'Dos rectas paralelas distintas, ningún cruce'),
        18: ((0, 8, 0, 4, 1, 1), [('x + 2y = 8', -.5, 4, 0, 8)], [(x, 4 - x/2) for x in range(0, 9, 2)], 'La fila 2x + 4y = 16 traza la misma recta'),
        19: ((0, 8, 0, 12, 1, 3), [('2x + y = 11', -2, 11, 0, 5.5), ('x + 3y = 13', -1/3, 13/3, 0, 8), ('3x + 4y = 24', -.75, 6, 0, 8)], [(4, 3)], 'La suma de las dos filas pasa por el mismo punto'),
        20: ((0, 12, 0, 16, 2, 4), [('x + y = 11', -1, 11, 0, 11), ('2x + y = 16', -2, 16, 0, 8)], [(5, 6)], 'La segunda ecuación usa cuartos de litro'),
        21: ((0, 10, 0, 10, 1, 2), [('x + y = 10', -1, 10, 0, 10), ('2x + 4y = 27', -.5, 6.75, 0, 10)], [(6.5, 3.5)], 'El punto de cruce no da cantidades enteras de cajas'),
        22: ((0, 8, 0, 10, 1, 2), [('x + y = 8', -1, 8, 0, 8), ('5x + y = 20', -5, 20, 2, 4)], [(3, 5)], 'El coeficiente 5 se recupera usando el cruce'),
    }
    limites, rectas, puntos, pie = datos[n]
    curvas = [(0, *r[1:]) for r in rectas]
    leyenda = [(color, r[0]) for r, color in zip(rectas, [azul, verde, morado])]
    rotulo = f'({_numero(puntos[0][0])}, {_numero(puntos[0][1])})' if len(puntos) == 1 else '5 conteos' if puntos else 'Sin solución'
    leyenda.append((rojo, rotulo if n != 21 else 'x 6,5  ·  y 3,5'))
    _grafica(dibujo, limites, curvas, puntos, leyenda, pie)


def _intervalo(dibujo, n):
    datos = {
        23: (36, 43, 40, True, False, '8,496x ≤ 340', 'Kilos enteros', '40 kg caben. 41 kg exceden el tope.'),
        24: (7, 14, 10, False, True, '8 + 1,5x > 23', 'Aciertos enteros', 'Diez aciertos igualan la meta. Once la superan.'),
        25: (0, 10, 7, True, False, '14,5 − 0,5x ≥ 11', 'Corrección de 0 a 10', 'El intervalo continuo permitido va de 0 a 7'),
        26: (8, 15, 12, False, False, '12 − 3x/4 > 3', 'Turnos enteros', 'Doce turnos dejarían exactamente la reserva'),
        27: (11, 22, 20, True, False, '5 + 2x ≥ 31', '15 + 3x ≤ 75', 'De 13 a 20 hay ocho cantidades enteras'),
        28: (24, 34, 32, True, False, 'b + 54 > 80', 'b + 48 ≤ 80', 'El costo fijo b debe cumplir 26 < b ≤ 32'),
        29: (13, 24, 22, True, False, '6x + 10 ≤ 100', '4x + 10 ≤ 100', 'Hasta 15 con garantía y hasta 22 en el mejor caso'),
    }
    menor, mayor, extremo, lleno, derecha, condicion, contexto, pie = datos[n]
    def posicion(x):
        return 63 + 594 * (x - menor) / (mayor - menor)
    def eje(y, primero, ultimo, cerrado_izq, cerrado_der, color):
        dibujo.line(47, y, 673, y, texto, 3)
        if n in (25, 28):
            dibujo.line(posicion(primero), y, posicion(ultimo), y, color, 7)
        for x in range(menor, mayor + 1):
            dibujo.line(posicion(x), y - 6, posicion(x), y + 6, tinta, 2)
            dibujo.text(posicion(x), y + 35, x, 21, texto)
            if n not in (25, 28) and primero < x < ultimo:
                dibujo.dot(posicion(x), y, 7, color, blanco, 1)
        if n in (23, 26, 29):
            dibujo.arrow(posicion(primero)-7, y, 30, y, color, 4)
        elif n == 24:
            dibujo.arrow(posicion(ultimo)+7, y, 690, y, color, 4)
        for x, cerrado in [(primero, cerrado_izq), (ultimo, cerrado_der)]:
            dibujo.dot(posicion(x), y, 9, color if cerrado else blanco, color, 3)
    dibujo.text(360, 50, condicion, 29, azul)
    if n == 29:
        eje(80, menor, 15, True, True, azul)
        dibujo.text(360, 161, contexto, 29, verde)
        eje(192, menor, 22, True, True, verde)
    else:
        dibujo.text(360, 93, contexto, 25, tinta)
        inicio = {27: 13, 28: 26}.get(n, menor)
        eje(143, extremo if derecha else inicio, mayor if derecha else extremo, lleno if derecha else n != 28, True if derecha else lleno, verde)
        leyenda = 'Detalle de la recta con los conteos permitidos' if n in (23, 24, 26) else 'Extremo hueco excluido y extremo lleno incluido' if n == 28 else 'El color indica los valores que cumplen'
        dibujo.text(360, 228, leyenda, 21, texto)
    dibujo.cap(pie)


def _proporcion(dibujo, n):
    datos = {
        30: ('Peces de papel', '3 × 4', '12 h de equipo', '48 peces', '5 × 3', '15 h de equipo', '60 peces', 'Cada hora de equipo produce cuatro peces'),
        31: ('Horas de equipo necesarias', '6 × 5', '30 por día', '4 días', '8 × 3', '24 por día', '5 días', '30 × 4 = 24 × 5 = 120 horas de equipo'),
        32: ('Avance y duración', '180 km', '15 × 4 = 60 km/día', '3 días', '300 km', '20 × 3 = 60 km/día', '5 días', 'A igual avance diario, importa la distancia total'),
        33: ('Tarjetas de catálogo', '4 días', '4 × 96', '384 tarjetas', '1,5 horas', '1,5 × 24', '36 tarjetas', '384 + 36 = 420 en cinco fechas'),
        34: ('Asignación para el jardín', '4 × 5', '20 jornadas', '240 L', '6 × 3', '18 jornadas', '216 L', 'Doce litros asignados por grupo y día'),
        35: ('Horas de máquina y tasa', '2 × 3 h', '30 hojas por hora', '180 hojas', '4 × 2 h', '37,5 hojas por hora', '300 hojas', 'El aumento de 25 % se aplica una vez a la tasa'),
        36: ('Una hora fija de revisión', '2 equipos', '12 ÷ 2 = 6 h', '1 + 6 = 7 h', '4 equipos', '12 ÷ 4 = 3 h', '1 + 3 = 4 h', 'Solo el tiempo de clasificación se reparte'),
        37: ('Tasa prevista frente a tasa observada', '18 h', '4 piezas por hora', '72 previstas', '18 h', '3 piezas por hora', '54 obtenidas', '18 piezas menos de lo previsto en la jornada C'),
    }
    titulo, *celdas, pie = datos[n]
    dibujo.text(360, 51, titulo, 27, tinta)
    for i, color in enumerate((azul, verde)):
        y = 107 + 85 * i
        for j, (centro, ancho) in enumerate([(122, 156), (346, 204), (580, 176)]):
            dibujo.box(centro - ancho/2, y - 33, ancho, 66, claro, 15)
            dibujo.lines(centro, y, celdas[3*i+j], w=ancho-10, h=61, sz=24, c=color)
        for x in (204, 453):
            dibujo.arrow(x, y, x + 32, y, color, 4)
    dibujo.cap(pie)


def _areas(dibujo, n):
    if n == 9:
        for x, y, lado in [(106, 123, 1), (302, 123, 3), (547, 123, 9)]:
            for i in range(lado):
                for j in range(lado):
                    dibujo.box(x + (i - lado/2) * 18, y + (j - lado/2) * 18 - 15, 18, 18, azul, 2, blanco, 1.5)
            dibujo.text(x, 229, f'{4*lado**2} cm²', 24, tinta)
        dibujo.cap('Los lados se triplican y las áreas se multiplican por 9')
    elif n in (38, 39):
        lado, base = 198, 138 if n == 38 else 154
        for i, (x, ancho) in enumerate([(80, base), (80 + base, lado - base)]):
            for j, (y, alto) in enumerate([(24, base), (24 + base, lado - base)]):
                color = (azul, verde, morado)[i + j]
                dibujo.box(x, y, ancho, alto, color, 1, blanco, 2)
                valor = ([49, 21, 9] if n == 38 else [49, 14, 4])[i+j]
                dibujo.text(x + ancho/2, y + alto/2 + 8, valor, 22, blanco)
        if n == 38:
            _leyenda(dibujo, [(azul, '7 × 7 = 49'), (verde, '2 × 21 = 42'), (morado, '3 × 3 = 9')])
            dibujo.cap('Área añadida de 42 + 9 = 51 cm²')
        else:
            _leyenda(dibujo, [(azul, '7 × 7 = 49'), (verde, '7 × 2 = 14'), (morado, '2 × 2 = 4')])
            dibujo.cap('Área libre de 81 − 2 × 18 + 4 = 49 cm²')
    elif n == 40:
        for x, ancho, alto, color in [(64, 230, 170, azul), (414, 200, 200, verde)]:
            dibujo.box(x, 22, ancho, alto, claro, 3, color, 3)
            dibujo.text(x + ancho/2, 20 + alto/2, f'{ancho//10} × {alto//10}', 23, tinta)
            dibujo.text(x + ancho/2, 54 + alto/2, f'{ancho*alto//100} cm²', 27, color)
        dibujo.cap('El mismo perímetro de 80 cm y una diferencia de 9 cm²')
    elif n == 43:
        for fila in range(2):
            for columna in range(4):
                dibujo.box(50 + columna * 95, 28 + fila * 95, 95, 95, claro, 2, azul, 2)
                dibujo.text(98 + columna * 95, 83 + fila * 95, '18 cm²', 20, tinta)
        _leyenda(dibujo, [(azul, '8x² = 144'), (verde, 'x² = 18'), (morado, 'x = 3√2 cm')])
        dibujo.cap('Cada pieza tiene un lado entre 4,24 y 4,25 cm')
    else:
        for i in range(3):
            for j in range(3):
                lleno = i != 1 or j != 1
                dibujo.box(91 + i * 70, 20 + j * 70, 70, 70, verde if lleno else blanco, 2, blanco, 2)
                dibujo.text(126 + i * 70, 64 + j * 70, '25' if lleno else 'x²', 23, blanco if lleno else tinta)
        _leyenda(dibujo, [(verde, '8x² = 200'), (azul, 'x = 5 cm'), (morado, '3x = 15 cm')])
        dibujo.cap('Ocho cuadrados de 25 cm² rodean el hueco central')


def _parabola(dibujo, n):
    # Coeficiente, constante y alcance horizontal de la curva en el recuadro.
    datos = {
        41: ((-6, 6, 0, 90, 2, 15), [(3, 0, 30**.5, '3x²'), (0, 75, 6, 'y = 75')], [(-5, 75), (5, 75)], 'Dos cortes', 'Las dos abscisas resuelven 3x² = 75'),
        42: ((-4, 4, -32, 8, 1, 8), [(-2, 0, 4, '−2x²'), (0, -18, 4, 'y = −18'), (0, 8, 4, 'y = 8')], [(-3, -18), (3, -18), (0, 0)], 'Dos, una o cero', 'Cada altura −18, 0 u 8 da distinta cantidad de soluciones'),
        45: ((-3, 3, 0, 9, 1, 3), [(1, 0, 3, 'x²')], [(-2, 4), (-1.5, 2.25), (0, 0), (1.5, 2.25), (2, 4)], 'f(1,5) = 2,25', 'Entradas opuestas producen la misma salida'),
        46: ((-3, 3, -4, 4, 1, 2), [(-2, 4, 2, '−2x² + 4')], [(-1, 2), (0, 4), (1, 2)], 'Máximo 4', 'El punto más alto se alcanza en x = 0'),
        47: ((-4, 4, 0, 12, 1, 3), [(1, 0, 12**.5, 'x²'), (3, 0, 2, '3x²')], [(2, 4), (2, 12)], 'x = 2', 'La curva verde alcanza la altura 12 más cerca del eje'),
        48: ((-3, 3, -2, 12, 1, 2), [(1, -1, 3, 'x² − 1'), (1, 3, 3, 'x² + 3')], [(0, -1), (0, 3)], 'Sube 4', 'La distancia vertical es la misma para cualquier x'),
        49: ((-3, 3, -8, 12, 1, 4), [(2, -8, 3, '2x² − 8')], [(-2, 0), (0, -8), (2, 0)], 'x = −2 y x = 2', 'Cortes en (−2, 0), (2, 0) y (0, −8)'),
        50: ((-3, 3, -4, 6, 1, 2), [(-2, 5, (9/2)**.5, '−2x² + 5')], [(0, 5), (2, -3), (-1, 3)], 'f(−1) = 3', 'El tercer dato verifica la regla recuperada'),
        51: ((0, 5, 0, 60, 1, 10), [(2, 1, 5, '2x² + 1')], [(x, 2*x*x + 1) for x in range(6)], 'Último salto 18', 'La diferencia entre incrementos sucesivos es 4'),
        52: ((-3, 3, 0, 10, 1, 2), [(-1, 9, 3, '9 − x²'), (0, 5, 2, 'h = 5 m')], [(-2, 5), (2, 5), (0, 9)], 'Ancho 4 m', 'La línea verde une dos puntos situados a la misma altura'),
        53: ((0, 5, 0, 60, 1, 10), [], [(x, 2*x*x + 3) for x in range(1, 6)], '2n² + 3', 'Solo se permiten cinco tamaños enteros de mosaico'),
        54: ((-3, 3, 0, 10, 1, 2), [(1, 1, 3, 'A = x² + 1'), (-1, 9, 3, 'B = 9 − x²')], [(-2, 5), (2, 5)], 'Altura 5', 'Entre −2 y 2, el perfil B queda por encima del A'),
    }
    limites, perfiles, puntos, nota, pie = datos[n]
    curvas = [(a, 0, c, max(-r, limites[0]), r) for a, c, r, _ in perfiles]
    leyenda = [(color, fila[-1]) for color, fila in zip((azul, verde, morado), perfiles)]
    leyenda.append((rojo, nota))
    _grafica(dibujo, limites, curvas, puntos, leyenda, pie, {52: 'xh', 53: 'nP'}.get(n, 'xy'))


def regularidad_tres(codigo):
    n = int(codigo)
    if not 1 <= n <= 54:
        raise ValueError(codigo)
    dibujo = Lienzo(n % 5)
    dibujo.box(19, 12, 682, 236, blanco, 21)
    if n in (9, 38, 39, 40, 43, 44):
        _areas(dibujo, n)
    elif n <= 10:
        _secuencia(dibujo, n)
    elif n <= 22:
        _sistema(dibujo, n)
    elif n <= 29:
        _intervalo(dibujo, n)
    elif n <= 37:
        _proporcion(dibujo, n)
    else:
        _parabola(dibujo, n)
    return dibujo.out()
