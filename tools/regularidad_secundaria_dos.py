"""Problemas de regularidad, equivalencia y cambio para segundo de secundaria."""
from figures import SVG as Lienzo, blue as azul, ink as tinta, mint as verde, red as rojo, white as blanco, violet as morado

gris = '#cfdee8'
pizarra = '#426174'
fondo = '#edf5fa'
colores = (azul, verde, morado, rojo)


def _numero(valor):
    if isinstance(valor, float) and valor.is_integer():
        valor = int(valor)
    return str(valor).replace('-', '−').replace('.', ',')


def _plano(lienzo, abscisas, ordenadas, misma_escala=False):
    ancho = 394
    alto = 168
    paso_x = ancho / (abscisas[-1] - abscisas[0])
    paso_y = alto / (ordenadas[-1] - ordenadas[0])
    if misma_escala:
        paso_x = paso_y = min(paso_x, paso_y)
    def punto(x, y):
        return 268 + (x - (abscisas[0] + abscisas[-1]) / 2) * paso_x, 120 - (y - (ordenadas[0] + ordenadas[-1]) / 2) * paso_y
    izquierda, abajo = punto(abscisas[0], ordenadas[0])
    derecha, arriba = punto(abscisas[-1], ordenadas[-1])
    for x in abscisas:
        lugar = punto(x, 0)[0]
        lienzo.line(lugar, arriba, lugar, abajo, gris, 2)
        if paso_x * (abscisas[1] - abscisas[0]) > 21 or x % 2 == 0:
            lienzo.text(lugar, abajo + 30, _numero(x), 20, pizarra)
    for y in ordenadas:
        lugar = punto(0, y)[1]
        lienzo.line(izquierda, lugar, derecha, lugar, gris, 2)
        lienzo.text(izquierda - 11, lugar + 7, _numero(y), 20, pizarra, align='end')
    cruce_x, cruce_y = punto(0, 0)
    lienzo.line(cruce_x, arriba - 5, cruce_x, abajo + 3, tinta, 3)
    lienzo.line(izquierda - 3, cruce_y, derecha + 5, cruce_y, tinta, 3)
    lienzo.text(derecha + 14, cruce_y + 7, "x", 20, tinta)
    lienzo.text(cruce_x + 15, arriba - 6, "y", 20, tinta)
    return punto


def _leyenda(lienzo, textos, x=585, ancho=185):
    for i, (texto, color) in enumerate(textos):
        y = 121 + (i - (len(textos) - 1) / 2) * 51
        lienzo.box(x - ancho/2, y - 21, ancho, 42, fondo)
        lienzo.text(x, y + 8, texto, 24, color, w=ancho - 10)


def _trazo(lienzo, punto, serie, color, grosor=5):
    for inicio, fin in zip(serie, serie[1:]):
        lienzo.line(*punto(*inicio), *punto(*fin), color, grosor)


def _puntos(lienzo, punto, serie, color, radio=7):
    for par in serie:
        lienzo.dot(*punto(*par), radio, color, blanco, 1.5)


def _transformacion(lienzo, numero):
    if numero == 1:
        punto = _plano(lienzo, range(-2, 7), range(7), True)
        for ruta, color in [([(2, 1), (5, 1), (-1, 5)], azul), ([(2, 1), (-1, 2), (2, 2)], verde)]:
            _trazo(lienzo, punto, ruta, color, 4)
            _puntos(lienzo, punto, ruta[1:], color)
        _puntos(lienzo, punto, [(2, 1)], morado)
        _leyenda(lienzo, [('Inicio (2, 1)', morado), ('Rita (−1, 5)', azul), ('Leo (2, 2)', verde)])
        lienzo.cap('Puntos sucesivos al cambiar el orden de las operaciones')
    elif numero == 2:
        punto = _plano(lienzo, range(11), range(5), True)
        for indice, (x, y) in enumerate([(5, 3), (7, 0), (7, 1)]):
            centro = (3 * (indice + 1), 2)
            lienzo.arrow(*punto(*centro), *punto(x, y), colores[indice], 5)
            _puntos(lienzo, punto, [centro], tinta)
        _leyenda(lienzo, [('1.ª  (5, 3)', azul), ('2.ª  (7, 0)', verde), ('3.ª  (7, 1)', morado)])
        lienzo.cap('Desde cada centro, la punta gira un cuarto de vuelta')
    elif numero == 3:
        punto = _plano(lienzo, range(10), range(7), True)
        for x, y, color in [(8, 5, verde), (5, 3, azul)]:
            vertices = [(2, 1), (x, 1), (x, y), (2, y), (2, 1)]
            _trazo(lienzo, punto, vertices, color)
            _puntos(lienzo, punto, [(x, y)], color)
        _puntos(lienzo, punto, [(2, 1)], morado)
        _leyenda(lienzo, [('A fija (2, 1)', morado), ('3 × 2 = 6', azul), ('6 × 4 = 24', verde)])
        lienzo.cap('Los lados se duplican y el área se cuadruplica')
    elif numero == 4:
        punto = _plano(lienzo, range(-8, 7, 2), range(0, 11, 2), True)
        ruta = [(4, 3), (-3, 4), (-6, 8), (-4, 6)]
        _trazo(lienzo, punto, ruta, pizarra, 3)
        for par, color in zip(ruta, colores):
            _puntos(lienzo, punto, [par], color)
        _leyenda(lienzo, [('Inicio (4, 3)', azul), ('Giro (−3, 4)', verde), ('Doble (−6, 8)', morado), ('Fin (−4, 6)', rojo)])
        lienzo.cap('Para deshacer la secuencia se empieza por el final')
    elif numero == 5:
        for paso, (dx, dy) in enumerate([(0, -1), (1, 0), (0, 1)]):
            x, y, lado = 125 + paso * 220, 112, 44 * 2**paso
            lienzo.box(x-lado/2, y-lado/2, lado, lado, fondo, 3, colores[paso], 3)
            tramo = lado * .32
            lienzo.arrow(x-dx*tramo, y-dy*tramo, x+dx*tramo, y+dy*tramo, colores[paso], 5)
            lienzo.text(x, 231, str(2**(paso+1)) + ' cm', 24, tinta)
        lienzo.cap('Tras cuatro pasos, lado de 32 cm y flecha hacia arriba')
    else:
        for i, (n, dx, dy) in enumerate([(1, 0, -1), (2, 1, 0), (3, 0, 1), (4, -1, 0), (24, -1, 0)]):
            x = 90 + i*122 + (48 if n == 24 else 0)
            color = colores[(n-1) % 4]
            lienzo.text(x, 54, f'Copia {n}', 23, tinta)
            lienzo.box(x-49, 76, 98, 98, fondo, 16)
            lienzo.arrow(x-28*dx, 125-28*dy, x+28*dx, 125+28*dy, color)
            lienzo.text(x, 215, f'Col. {2+4*(n-1)}', 23, color)
        for x in [528, 541, 554]:
            lienzo.dot(x, 125, 4, pizarra)
        lienzo.cap('La copia 24 ocupa la columna 2 + 4 × 23 = 94')


def _cuadro(lienzo, titulo, filas, pie):
    lienzo.text(360, 54, titulo, 27, tinta, w=628)
    for i, (nombre, valores) in enumerate(filas):
        y = 90 + i*76
        lienzo.text(102, y+24, nombre, 22, pizarra, w=133)
        ancho = 502 / len(valores)
        for j, valor in enumerate(valores):
            x = 182 + (j+.5)*ancho
            lienzo.box(x-ancho/2+3, y-13, ancho-6, 56, fondo, 12)
            lienzo.text(x, y+24, _numero(valor), 26, colores[i], w=ancho-12)
    lienzo.cap(pie)


def _progresion(lienzo, numero):
    if numero == 15:
        for n in [2, 3, 4]:
            x = 360 + (n-3)*220
            for i in range(n):
                for j in range(n):
                    lienzo.box(x+(i-n/2)*40, 109+(j-n/2)*40, 37, 37, colores[max(i, j)], 6)
            lienzo.text(x, 227, f'{n*n} en total', 23, tinta)
        lienzo.cap('La capa 12 agrega 23 fichas a las 121 anteriores')
        return
    cuadros = {
        7: ('Cada columna reúne dos lotes y suma 45', [('Inicio', [12, 15, 18, 21]), ('Final', [33, 30, 27, 24])], 'Cuatro parejas de 45 libros reúnen 180 libros'),
        8: ('Cada pareja de extremos suma 2', [('Ronda', range(1, 8)), ('Cambio', range(-11, 14, 4))], 'Tres parejas y el valor central dan 3 × 2 + 1 = 7'),
        9: ('Duplicar la lista en orden inverso', [('Ida', [5, 7, 9, '· · ·', 43, 45, 47]), ('Vuelta', [47, 45, 43, '· · ·', 9, 7, 5])], 'Veintidós columnas de 52 suman el doble de 572'),
        10: ('Siete semanas dentro de la campaña', [('Semana', range(4, 11)), ('Hojas', range(20, 45, 4))], 'Del cuarto al décimo registro se reúnen 224 hojas'),
        11: ('Los extremos tienen promedio 23', [('Fila', range(1, 8)), ('Asientos', range(14, 33, 3))], '161 ÷ 23 = 7 filas con seis aumentos de 3'),
        12: ('Seis días y cinco descensos de 4', [('Día', range(1, 7)), ('Préstamos', range(35, 14, -4))], 'Tres parejas de extremos suman 3 × 50 = 150'),
        13: ('Termómetro simulado con cambios de −3 °C', [('Día', range(1, 9)), ('Lectura °C', range(14, -8, -3))], 'Desde el día 3 hasta el 8 hay cinco cambios'),
        14: ('Seleccionar solo los turnos impares', [('Turno', range(1, 12, 2)), ('Minutos', range(5, 26, 4))], 'Seis turnos de 15 minutos en promedio suman 90'),
        16: ('¿Cuántas postales corresponden a cada día?', [('Aporte', range(8, 29, 5)), ('Acumulado', [8, 21, 39, 62, 90])], 'Día 5 · 90 − 62 = 28 postales añadidas')
    }
    _cuadro(lienzo, *cuadros[numero])


def _operaciones(lienzo, filas, pie):
    for i, (etiqueta, formula) in enumerate(filas):
        y = 58+72*i
        lienzo.box(38, y-28, 644, 56, fondo)
        lienzo.text(142, y+8, etiqueta, 22, pizarra, w=192)
        lienzo.text(460, y+10, formula, 26, colores[i], w=412)
    lienzo.cap(pie)


def _equivalencia(lienzo, numero):
    if numero in (21, 23):
        cinta = numero == 21
        partes = [('Primer uso', 4.5), ('Segundo uso', 4.5), ('Queda', 4.5)] if cinta else [('Primer taller', 36), ('Segundo taller', 24)]
        lienzo.text(360, 56, 'Cinta completa de 13,5 m' if cinta else 'Sesión de lectura de 60 minutos', 28)
        total, x = sum(valor for _, valor in partes), 54
        for i, (texto, valor) in enumerate(partes):
            ancho = 612 * valor / total
            lienzo.box(x+2, 84, ancho-4, 68, colores[i], 6)
            lienzo.text(x+ancho/2, 127, _numero(valor) + (' m' if cinta else ' min'), 27, blanco)
            lienzo.text(x+ancho/2, 203, texto, 24, tinta)
            x += ancho
        lienzo.cap('La mitad de los 9 m restantes equivale a 4,5 m' if cinta else '0,5 × 36 = 0,75 × 24 = 18 páginas por taller')
        return
    casos = {
        17: ([('Medidas', 'x/2 + x/3 − x/4 − 2'), ('Doceavos', '(6x + 4x − 3x)/12 − 2'), ('Con x = 24', '7 × 24/12 − 2 = 12')], 'La superposición se resta una sola vez'),
        18: ([('Distribuir', '(3/4)(8x + 12) − (1/2)(4x − 6)'), ('Restar', '6x + 9 − (2x − 3)'), ('Simplificar', '6x − 2x + 9 + 3 = 4x + 12')], 'Con x = 5 se obtiene 4 × 5 + 12 = 32'),
        19: ([('Igualdad', '(x + 3)/3 + 2 = (x + 18)/4'), ('Por doce', '4(x + 3) + 24 = 3(x + 18)'), ('Reducir', '4x + 36 = 3x + 54')], 'Con x = 18 ambos miembros valen 9'),
        20: ([('Masa A', '1,2 + 0,35 × 6 = 3,3 kg'), ('Masa B', '2,4 + 0,15 × 6 = 3,3 kg'), ('Diferencia', '1,2 − 0,2 × 6 = 0 kg')], 'Los dos registros coinciden en el sexto turno'),
        22: ([('Igualdad', '(x + 2)/2 = x/4 + 5'), ('Por cuatro', '2(x + 2) = x + 20'), ('Distribuir', '2x + 4 = x + 20')], 'El factor 2 multiplica también al 2 del numerador'),
        24: ([('Masa en kg', '3(x + 0,05) = 2x + 0,9'), ('Tres taras', '3x + 0,15 = 2x + 0,9'), ('Masa neta', 'x = 0,9 − 0,15 = 0,75')], 'Con la bolsa incluida cada porción pesa 0,80 kg')
    }
    _operaciones(lienzo, *casos[numero])
def _inecuacion(lienzo, numero):
    if numero == 27:
        for cantidad, y in [(6, 89), (7, 186)]:
            lienzo.text(114, y+7, f'{cantidad} paneles', 22, pizarra)
            for i in range(cantidad):
                lienzo.box(194+60*i, y-24, 70, 48, fondo, 2, azul, 2)
                if i > 0:
                    lienzo.box(194+60*i, y-24, 10, 48, morado, 0)
            lienzo.text(194+(60*cantidad+10)/2, y+52, '3,7 m' if cantidad == 6 else '4,3 m', 22, tinta)
        lienzo.line(594, 50, 594, 222, rojo, 4)
        lienzo.text(594, 40, 'Meta de 4 m', 22, rojo)
        lienzo.cap('Cada unión superpone 0,1 m de dos paneles vecinos')
        return
    if numero == 31:
        for y, origen, fin, color, texto in [(67, 18, 20, verde, 'n ≥ 18'), (161, 16, 17.5, azul, 'n ≤ 17,5')]:
            lienzo.text(112, y+7, texto, 23, color)
            lienzo.line(215, y, 665, y, gris, 4)
            for i in range(9):
                x = 240+50*i
                lienzo.line(x, y-8, x, y+8, pizarra, 3)
                if i%2 == 0 or i == 3:
                    lienzo.text(x, y+35, _numero(16+i/2), 21, tinta)
            inicio = 240+100*(origen-16) if origen == 18 else 240+100*(fin-16)
            lienzo.arrow(inicio, y, 670 if origen == 18 else 210, y, color)
            lienzo.dot(inicio, y, 10, color)
        lienzo.cap('No hay valores comunes a las dos condiciones')
        return
    casos = {
        25: ('(12 + x)/4 > 5', range(5, 12), 8, None, False, 'Con lecturas en décimas la primera posible es 8,1 mm'),
        26: ('(−3/4)x ≥ 6', range(-11, -4), None, -8, True, 'El punto cerrado incluye a −8 y la flecha va a la izquierda'),
        29: ('4,5 ≤ x < 7  ·  marcas cada 0,5 cm', [4+i/2 for i in range(8)], 4.5, 7, True, 'Solo se eligen las cinco marcas del catálogo'),
        30: ('2 < 8 − 2x ≤ 14', range(-4, 5), -3, 3, True, 'Los enteros admitidos van desde −3 hasta 2'),
        32: ('ax > 12  ·  frontera en x = −4', range(-7, 0), None, -4, False, 'El corte exige −4a = 12 y la dirección exige a negativo')
    }
    titulo, marcas, inferior, superior, cerrado, pie = casos[numero]
    lienzo.text(360, 67, titulo, 28, tinta)
    def lugar(valor):
        return 90+540*(valor-marcas[0])/(marcas[-1]-marcas[0])
    lienzo.line(50, 137, 670, 137, gris)
    for valor in marcas:
        x = lugar(valor)
        lienzo.line(x, 127, x, 147, pizarra, 3)
        lienzo.text(x, 190, _numero(valor), 22, tinta)
    if inferior is None or superior is None:
        x = lugar(superior if inferior is None else inferior)
        lienzo.arrow(x, 137, 50 if inferior is None else 670, 137, azul, 7)
        lienzo.dot(x, 137, 10, azul if cerrado else blanco, azul, 4)
    else:
        if numero == 30:
            lienzo.line(lugar(inferior), 137, lugar(superior), 137, azul, 7)
        for valor in marcas:
            if inferior <= valor < superior:
                lienzo.dot(lugar(valor), 137, 9, azul)
        lienzo.dot(lugar(superior), 137, 10, blanco, azul, 4)
    lienzo.cap(pie)


def _detalle(lienzo):
    # El recorte permite distinguir los puntos separados por un minuto.
    def punto(n, minutos):
        return 125 + (n-3)*95, 203 - (minutos-14)*12
    for valor in range(14, 29, 2):
        x, y = punto(3, valor)
        lienzo.line(75, y, 460, y, gris, 2)
        lienzo.text(59, y+6, valor, 18, pizarra)
    for n in range(3, 7):
        x, y = punto(n, 14)
        lienzo.line(x, 35, x, y, gris, 2)
        lienzo.text(x, y+30, n, 22, pizarra)
        _puntos(lienzo, punto, [(n, 3+4*n)], azul, 5.5)
        _puntos(lienzo, punto, [(n, 12+2*n)], verde, 5.5)
    _leyenda(lienzo, [('A = 3 + 4n', azul), ('B = 12 + 2n', verde), ('n en clubes', pizarra), ('Altura en min', pizarra)])
    lienzo.cap('Detalle de 3 a 6 clubes · el orden cambia entre 4 y 5')


def _funcion(lienzo, numero):
    if numero == 40:
        _detalle(lienzo)
        return
    series = {
        28: (range(11), range(0, 19, 3), [[(0, 18), (6, 9), (10, 3)], [(0, 12), (6, 9), (10, 7)]], ['A = 18 − 1,5t', 'B = 12 − 0,5t', 't en horas', 'y en litros'], 'De 6 a 10 horas, sin incluir 6, A queda por debajo de B'),
        33: (range(9), range(0, 17, 4), [[(0, 4), (2, 7), (5, 11.5), (8, 16)]], ['V = 4 + 1,5t', 'x en minutos', 'y en litros'], 'Al minuto 5 hay 4 + 1,5 × 5 = 11,5 litros'),
        34: (range(8), range(0, 16, 3), [[(0, 15), (2, 10), (4, 5), (6, 0)]], ['V = 15 − 2,5t', 'x en minutos', 'y en litros'], 'La recta del vaciado termina en (6, 0)'),
        35: (range(4), range(0, 11, 2), [[(i, 4+2*i) for i in range(4)], [(i, 2*i) for i in range(4)]], ['T = 4 + 2t', 'Cambio = 2t', 'x en horas', 'y en °C'], 'Igual pendiente y cuatro grados de separación'),
        36: (range(7), range(0, 16, 3), [[(i, 2+1.5*i) for i in range(0, 7, 2)], [(i, 5+1.5*i) for i in range(0, 7, 2)]], ['A = 1,5t + 2', 'B = 1,5t + 5', 'x en horas', 'y en metros'], 'Al comparar una misma hora se obtiene B − A = 3 m'),
        37: (range(7), range(0, 37, 6), [[(0, 0), (2, 36), (3, 36), (6, 0)]], ['Al origen', 'x en horas', 'y en km'], 'La distancia al embarcadero disminuye en el regreso'),
        38: (range(0, 16, 3), range(0, 21, 4), [[(0, 0), (3, 12), (5, 20), (9, 12), (15, 0)]], ['Posición', 'x en segundos', 'y en metros'], 'En los segundos 3 y 9 la posición es de 12 metros'),
        39: (range(7), range(0, 13, 2), [[(1, 10.5), (5, 4.5)]], ['R = 12 − 1,5t', 'x en horas', 'y en kg'], 'El punto abierto deja fuera t = 5 y R = 4,5'),
        41: ([i/4 for i in range(6)], range(0, 31, 6), [[(i/4, 6*i) for i in range(6)]], ['I = 24m', 'x en kg', 'y en soles'], 'Cada cuarto de kilogramo aumenta el importe en S/ 6'),
        42: (range(7), range(7), [[(2, 6), (2.5, 4.8), (3, 4), (4, 3), (6, 2)]], ['h = 12/b', 'x es la base', 'y es la altura'], 'Las medidas en metros conservan un área de 12 m²'),
        43: (range(9), range(0, 13, 2), [[(i, 12/i) for i in range(1, 9)]], ['t = 12/n', 'x en equipos', 'y en horas'], 'El número de equipos solo admite enteros positivos'),
        44: (range(0, 41, 10), [i/2 for i in range(9)], [[(v, 60/v) for v in (20, 30, 40)], [(v, 60/v+.5) for v in (20, 30, 40)]], ['Marcha', 'Con parada', 'x en km/h', 'y en horas'], 'En todos los casos la parada añade media hora'),
        46: (range(7), range(0, 19, 3), [[(x, 3*x) for x in (1, 2, 3, 4, 6)], [(x, 12/x) for x in (1, 2, 3, 4, 6)], [(x, 8-x) for x in (1, 2, 3, 4, 6)]], ['y = 3x', 'y = 12/x', 'y = 8 − x'], 'El par (2, 6) pertenece a las tres gráficas')
    }
    xs, ys, trazos, nombres, pie = series[numero]
    punto = _plano(lienzo, xs, ys)
    if numero == 38:
        lienzo.line(*punto(0, 12), *punto(15, 12), rojo, 3)
    for i, valores in enumerate(trazos):
        linea = valores
        if numero in (42, 44) or (numero == 46 and i == 1):
            divisor = 60 if numero == 44 else 12
            pausa = .5 if numero == 44 and i == 1 else 0
            minimo, maximo = valores[0][0], valores[-1][0]
            dominio = [minimo+(maximo-minimo)*j/64 for j in range(65)]
            linea = [(x, divisor/x+pausa) for x in dominio]
        if numero != 43:
            _trazo(lienzo, punto, linea, colores[i], 4.5)
        _puntos(lienzo, punto, valores, colores[i], 5 if numero == 46 else 7)
    if numero == 39:
        lienzo.dot(*punto(5, 4.5), 8, blanco, azul, 4)
    if numero == 28:
        _puntos(lienzo, punto, [(6, 9)], morado)
    _leyenda(lienzo, [(texto, colores[i] if i < len(trazos) else pizarra) for i, texto in enumerate(nombres)], x=595)
    lienzo.cap(pie)


def _aplicacion(lienzo, numero):
    if numero == 45:
        for i in range(8):
            x = 43 + i*80
            lienzo.box(x, 46, 74, 112, fondo, 9, gris, 2)
            for pieza in range(12):
                llena = i < 7 or pieza < 6
                lienzo.dot(x+15+22*(pieza%3), 65+25*(pieza//3), 8, azul if llena else blanco, azul if llena else pizarra, 1.5)
            lienzo.text(x+37, 201, '12' if i < 7 else '6', 24, tinta)
        lienzo.cap('Siete cajas llenas y seis piezas más completan el lote de 90')
    elif numero == 47:
        for i, (base, altura, texto) in enumerate([(8, 5, '8 × 5 = 40 m²'), (10, 4, '10 × 4 = 40 m²')]):
            x = 185 + i*340
            for fila in range(altura):
                for columna in range(base):
                    lienzo.box(x+26*(columna-base/2), 108+26*(fila-altura/2), 24, 24, colores[i], 3)
            lienzo.text(x, 216, texto, 26, tinta)
        lienzo.cap('Los factores de la base y la altura cumplen 1,25 × 0,8 = 1')
    else:
        _operaciones(lienzo, [('Ruta A', '18 km/h × 2 h = 36 km'), ('Ruta B', '18 km/h × 3 h = 54 km'), ('Ruta C', '27 km/h × 2 h = 54 km')], 'A y B comparten rapidez. B y C comparten distancia.')


def regularidad_dos(clave):
    numero = int(clave)
    if not 1 <= numero <= 48:
        raise ValueError(clave)
    lienzo = Lienzo((numero-1) % 5)
    lienzo.box(17, 12, 686, 236, blanco, 18)
    if numero <= 6:
        funcion = _transformacion
    elif numero <= 16:
        funcion = _progresion
    elif numero <= 24:
        funcion = _equivalencia
    elif numero <= 32 and numero != 28:
        funcion = _inecuacion
    elif numero in (45, 47, 48):
        funcion = _aplicacion
    else:
        funcion = _funcion
    funcion(lienzo, numero)
    return lienzo.out()
