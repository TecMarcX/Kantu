"""Esquemas de regularidad, equivalencia y cambio para primero de secundaria."""
from figures import SVG as Lienzo, blue as azul, ink as tinta, mint as verde, red as rojo, white as blanco, violet as morado

gris = '#cfdee8'
pizarra = '#426174'
fondo = '#edf5fa'
colores = (azul, verde, morado, rojo)


def _numero(valor):
    return str(valor).replace('-', '−').replace('.', ',')


def _plano(lienzo, abscisas, ordenadas, misma_escala=False):
    ancho = 350 if ordenadas[-1] == 1400 else 402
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
    lienzo.text(cruce_x + 10, arriba - 6, "y", 20, tinta)
    return punto


def _leyenda(lienzo, textos, x=585, ancho=185):
    for i, (texto, color) in enumerate(textos):
        y = 121 + (i - (len(textos) - 1) / 2) * 51
        lienzo.box(x - ancho/2, y - 21, ancho, 42, fondo)
        lienzo.text(x, y + 8, texto, 24, color, w=ancho - 10)


def _patron(lienzo, numero):
    if numero == 5:
        for n in (1, 2, 3):
            centro = 360 + (n - 2) * 220
            for i in range(n + 2):
                for j in range(n + 2):
                    borde = min(i, j) == 0 or max(i, j) == n + 1
                    lienzo.box(centro + (i - (n + 2)/2) * 29, 106 + (j - (n + 2)/2) * 29, 27, 27, azul if borde else fondo, 4)
            lienzo.text(centro, 221, f'n = {n}   ·   {4*n+4} fichas', 24, tinta, w=206)
        lienzo.cap('Dos filas de n + 2 y dos columnas de n')
        return
    abscisas = range(-4, 5) if numero in (1, 2) else range(7) if numero == 3 else range(-4, 7, 2)
    ordenadas = range(-2, 4) if numero == 1 else range(-4, 5) if numero == 2 else range(5) if numero == 3 else range(-4, 7, 2)
    punto = _plano(lienzo, abscisas, ordenadas, True)
    if numero == 3:
        for k, color in ((3, verde), (1, azul)):
            vertices = [(0, 0), (2*k, 0), (2*k, k), (0, 0)]
            for a, b in zip(vertices, vertices[1:]):
                lienzo.line(*punto(*a), *punto(*b), color, 5)
            for a in vertices:
                lienzo.dot(*punto(*a), 6, color)
        _leyenda(lienzo, [('Centro (0, 0)', tinta), ('Base 2', azul), ('Base 6', verde)])
        lienzo.cap('Factor 3 en ambas coordenadas')
        return
    datos, pie = {
        1: ([(-3, -1), (-1, 0), (1, 1), (3, 2)], 'Cada salto suma 2 a x y 1 a y'),
        2: ([(3, 1), (-1, 3), (-3, -1), (1, -3)], 'Giro de 90° antihorario alrededor de (0, 0)'),
        4: ([(-3, 5), (-1, 3), (1, 1), (3, -1), (5, -3)], 'De la posición 2 a la 5 hay tres saltos')
    }[numero]
    if numero == 2:
        for lugar, color in zip(datos, colores):
            lienzo.line(*punto(0, 0), *punto(*lugar), color, 4)
    else:
        for a, b in zip(datos, datos[1:]):
            lienzo.arrow(*punto(*a), *punto(*b), pizarra, 3)
    etiquetas = []
    for indice, (x, y) in enumerate(datos):
        color = colores[indice % 4] if numero != 4 else (rojo, azul, verde, verde, morado)[indice]
        lienzo.dot(*punto(x, y), 7, color, blanco, 1)
        if numero != 4 or indice in (0, 1, 4):
            etiquetas.append((f'{indice+1}   ({_numero(x)}, {_numero(y)})', color))
    _leyenda(lienzo, etiquetas)
    lienzo.cap(pie)


def _progresion(lienzo, numero):
    posiciones, valores, marcas, encabezado, pie = {
        6: ([1, 2, 3, 4, 5, 6, 7], [14, 11, 8, 5, 2, -1, -4], [0, 6], 'Hacia la izquierda se recuperan 3', 'Del séptimo al primero hay seis saltos'),
        7: ([1, 2, 3, 4, 5], [-11, -6, -1, 4, 9], [0, 4], 'Cambio total de 20 en cuatro saltos', '−11 + 4 × 5 = 9'),
        8: ([1, 2, 3, 4, 5], [3, 6, 9, 12, 15], [0, 4], 'Con saltos de 3 se llega a 15', 'Para llegar a 16 harían falta saltos de 3,25'),
        9: ([1, 2, 3, 4, 5], [31, 25, 19, 13, 7], [2], 'Corrección del término central', '25 − 6 = 19   y   19 − 6 = 13'),
        10: ([3, 4, 5, 6, 7, 8, 9], [-2, 1, 4, 7, 10, 13, 16], [0, 3, 6], 'Tres saltos a cada lado del centro', '−2 + 9 = 7   y   7 + 9 = 16'),
        11: ([1, 2, 3, 4, 5, 6, 7], [10, 14, 18, 22, 26, 30, 34], [5], 'Uno suma 4 y otro resta 2', 'Posición 6  ·  Ambos llegan a 30'),
        12: ([1, 2, 3, 4, 5, 6], [2, 5, 8, 11, 14, 17], [4, 5], 'Dos reglas comparten los cuatro primeros', 'La quinta posición permite distinguirlas')
    }[numero]
    lienzo.text(360, 58, encabezado, 29)
    paso = 644/len(posiciones)
    doble = numero in (11, 12)
    for i, (posicion, valor) in enumerate(zip(posiciones, valores)):
        x = 38 + paso*(i + 0.5)
        lienzo.text(x, 97 if doble else 118, f'n = {posicion}', 23, pizarra)
        for fila in range(2 if doble else 1):
            y = (137 + 64*fila) if doble else 175
            cantidad = ([40, 38, 36, 34, 32, 30, 28] if numero == 11 else [2, 5, 8, 11, 16, 19])[i] if fila else valor
            color = morado if i in marcas else verde if fila else azul
            lienzo.box(x-paso/2+4, y-27, paso-8, 55, color, 12)
            lienzo.text(x, y+11, _numero(cantidad), 33, blanco)
    lienzo.cap(pie)


def _cuentas(lienzo, numero):
    pasos, pie = {
        13: ([('3x − 2y', 'x = −2,  y = −5'), ('3(−2) − 2(−5)', 'Sustituye'), ('−6 − (−10) = 4', 'Resta un negativo')], 'Los paréntesis conservan cada signo'),
        14: ([('6x + 2 − 4x + 7', 'Separa los tipos'), ('(6 − 4)x + (2 + 7)', 'Agrupa'), ('2x + 9', 'Simplifica')], 'El signo menos acompaña a 4x'),
        15: ([('7 − 2(3x − 4)', 'El factor es −2'), ('7 − 6x + 8', '(−2)(−4) = 8'), ('15 − 6x', 'Suma 7 y 8')], 'Comprobación en x = 0  ·  Ambas dan 15'),
        16: ([('2(x + 4) + 2(2x − 1)', 'Dos pares de lados'), ('2x + 8 + 4x − 2', 'Distribuye'), ('6x + 6', 'Reúne términos')], 'Si x = 3, el perímetro es 24'),
        17: ([('2x + 3    y    4x + 1', 'Compara'), ('5 = 5', 'Si x = 1'), ('3 ≠ 1', 'Si x = 0')], 'Una sola diferencia descarta la identidad'),
        18: ([('7x − 5 = 3x + 23', 'Resta 3x'), ('4x − 5 = 23', 'Suma 5'), ('4x = 28', 'Divide entre 4')], 'Con x = 7 ambos miembros dan 44'),
        19: ([('14 − 3x = 2x + 34', 'Suma 3x'), ('14 = 5x + 34', 'Resta 34'), ('−20 = 5x', 'Divide entre 5')], 'Con x = −4 ambos miembros dan 26'),
        20: ([('5x + 2 = x + 12', 'Resta x'), ('4x + 2 = 12', 'Resta 2'), ('4x = 10', 'Divide entre 4')], 'La medida x = 2,5 m sí es posible'),
        21: ([('4x + 3 = 2x + 20', 'Resta 2x'), ('2x = 17', 'Al restar 3'), ('x = 8,5', '¿Paquetes enteros?')], 'El resultado queda fuera del contexto'),
        22: ([('3(x − 2) + 7 = 2(x + 3)', 'Distribuye'), ('3x + 1 = 2x + 6', 'Resta 2x'), ('x + 1 = 6', 'Resta 1')], 'Para x = 5, los dos lados valen 16'),
        23: ([('x + (x + 2) + (x + 4)', 'Tres impares'), ('3x + 6 = 75', 'Resta 6'), ('3x = 69', 'Divide entre 3')], '23 + 25 + 27 = 75'),
        24: ([('6x + 15 = 39', 'Todo entre 3'), ('2x + 5 = 13', 'Resta 5'), ('2x = 8', 'Todo entre 2')], 'x = 4 sirve en las tres ecuaciones'),
        25: ([('4(x − 2) = 4x − 8', 'Identidad'), ('4(x − 2) = 4x + 1', 'Al restar 4x'), ('−8 ≠ 1', 'Contradicción')], 'Primera, todo valor  ·  Segunda, ninguno'),
        26: ([('5x + k = 2x + 9', 'Se pide x = −2'), ('−10 + k = −4 + 9', 'Evalúa'), ('−10 + k = 5', 'Suma 10')], 'k = 15 permite que x = −2 sea solución')
    }[numero]
    for i, (expresion, operacion) in enumerate(pasos):
        y = 57 + 78*i
        lienzo.box(37, y-30, 372, 60, fondo)
        lienzo.text(223, y+10, expresion, 31, tinta, w=352)
        lienzo.box(421, y-30, 262, 60, colores[i])
        lienzo.text(552, y+9, operacion, 26, blanco, w=248)
    lienzo.cap(pie)


def _recta(lienzo, numero):
    inicio, titulo, pie = {
        27: (-5, 'x < −2  (azul)       x > −2  (verde)', 'El círculo abierto excluye a −2'),
        28: (-3, 'Enteros que cumplen −2 < x < 3', 'Se incluyen −1, 0, 1 y 2'),
        29: (-8, '4 − x > 9   equivale a   x < −5', 'Señala los valores menores que −5'),
        30: (17, 'Volumen mayor que 20 litros', '20,5 cumple  ·  El menor entero es 21'),
        31: (16, 'x < 20  (azul)       x ≤ 19  (verde)', '19,5 solo pertenece a la primera solución'),
        32: (0, 'A la vez, x > 2   y   x < 3', '2,5 cumple  ·  Ningún entero cumple')
    }[numero]
    lienzo.text(360, 60, titulo, 28)
    def lugar(valor):
        return 75 + 95*(valor-inicio)
    y = 145
    lienzo.line(54, y, 666, y, pizarra, 3)
    for entero in range(inicio, inicio+7):
        x = lugar(entero)
        lienzo.line(x, y-7, x, y+8, pizarra, 3)
        lienzo.text(x, y+39, _numero(entero), 25)
    if numero in (27, 29, 30, 31):
        for corte, direccion, altura, color, cerrado in {
            27: [(-2,-1,145,azul,False),(-2,1,145,verde,False)],
            29: [(-5,-1,145,azul,False)],
            30: [(20,1,145,verde,False)],
            31: [(20,-1,99,azul,False),(19,-1,218,verde,True)]
        }[numero]:
            x = lugar(corte)
            if altura != y:
                lienzo.line(x, y, x, altura, gris, 2)
            lienzo.arrow(x, altura, 360+direccion*309, altura, color, 6)
            lienzo.dot(x, altura, 10, color if cerrado else blanco, color, 4)
    if numero in (28, 32):
        izquierda, derecha = (-2, 3) if numero == 28 else (2, 3)
        if numero == 32:
            lienzo.line(lugar(izquierda), y, lugar(derecha), y, verde, 6)
        for limite in [izquierda, derecha]:
            lienzo.dot(lugar(limite), y, 10, blanco, verde, 4)
        if numero == 28:
            for valor in range(izquierda+1, derecha):
                lienzo.dot(lugar(valor), y, 10, azul)
    if numero in (30, 31, 32):
        muestra = {30:20.5,31:19.5,32:2.5}[numero]
        x = lugar(muestra)
        lienzo.dot(x, y, 8, morado)
        lienzo.text(x, 126 if numero == 31 else 104, _numero(muestra), 22, morado)
    lienzo.cap(pie)


def _grafica(lienzo, numero):
    abscisas, ordenadas, trazos, ejemplos, etiquetas, pie = {
        33: (range(5), range(0, 10, 3), [], [(1, 3), (2, 6), (2, 7), (3, 9)],
             [('x = 2', tinta), ('y = 6', azul), ('y = 7', rojo)], 'Una entrada tiene dos salidas distintas'),
        34: (range(-3, 4), range(-9, 10, 3), [((-3, -9), (3, 9))], [(-2, -6), (0, 0), (2, 6)],
             [('y = 3x', azul), ('(−2, −6)', tinta), ('(2, 6)', tinta)], 'Multiplicar por 3 también funciona en 0'),
        35: (range(0, 9, 2), range(0, 33, 8), [((0, 0), (8, 32))], [(2, 8), (6, 24)],
             [('x sube 4', verde), ('y sube 16', morado), ('16 ÷ 4 = 4', tinta)], 'Pendiente 4  ·  Revisa la escala de cada eje'),
        36: (range(5), range(0, 17, 4), [((0, 0), (4, 8))], [(i, i*i) for i in range(5)],
             [('Recta', azul), ('y = 2x', azul), ('Puntos', morado), ('y = x²', morado)], 'El origen común no asegura la misma regla'),
        37: (range(6), range(0, 31, 6), [], [(i, i*6) for i in range(6)],
             [('x paquetes', tinta), ('y fichas', tinta), ('y = 6x', azul)], 'Paquetes enteros  ·  Seis puntos aislados'),
        38: (range(0, 9, 2), range(0, 21, 5), [((0, 0), (8, 20))], [(0, 0), (5, 12.5), (8, 20)],
             [('x en kg', tinta), ('y en soles', tinta), ('y = 2,5x', azul)], 'Cada cantidad entre 0 y 8 kg tiene un costo'),
        39: (range(6), range(-10, 1, 2), [((0, 0), (5, -10))], [(0, 0), (3, -6), (5, -10)],
             [('x en horas', tinta), ('y en °C', tinta), ('y = −2x', azul)], 'Cambio de temperatura respecto del inicio'),
        40: (range(5), range(0, 17, 4), [((0,0), (4,m*4)) for m in (2,3,4)], [],
             [('A   y = 2x', azul), ('B   y = 3x', verde), ('C   y = 4x', morado)], 'Mismos kilos en x  ·  Costos en soles en y'),
        41: (range(0, 25, 4), range(0, 25, 4), [], [(x, 24/x) for x in [1,2,3,4,6,8,12,24]],
             [('x grupos', tinta), ('y por grupo', tinta), ('x × y = 24', azul)], 'Repartos exactos sin dejar fichas sueltas'),
        42: (range(0, 101, 25), range(0, 1401, 350), [], [(x, 35000/x) for x in [25,35,50,70,100]],
             [('x kg por saco', tinta), ('y sacos', tinta), ('x × y', azul), ('35 000 kg', azul)], 'Cinco posibles repartos de la misma masa')
    }[numero]
    punto = _plano(lienzo, abscisas, ordenadas)
    if numero == 35:
        lienzo.line(*punto(2,8), *punto(6,8), verde, 5)
        lienzo.line(*punto(6,8), *punto(6,24), morado, 5)
    if numero == 33:
        lienzo.line(*punto(2,0), *punto(2,9), rojo, 3)
    for indice, (origen, extremo) in enumerate(trazos):
        lienzo.line(*punto(*origen), *punto(*extremo), colores[indice], 5)
    for x, y in ejemplos:
        color = morado if numero == 36 else rojo if numero == 33 and y == 7 else azul
        lienzo.dot(*punto(x,y), 7, color, blanco, 1.5)
    _leyenda(lienzo, etiquetas)
    lienzo.cap(pie)


def regularidad7(clave):
    numero = int(clave)
    if not 1 <= numero <= 42:
        raise ValueError(clave)
    lienzo = Lienzo((numero - 1) % 5)
    lienzo.box(17, 12, 686, 236, blanco, 18)
    funcion = _patron if numero <= 5 else _progresion if numero <= 12 else _cuentas if numero <= 26 else _recta if numero <= 32 else _grafica
    funcion(lienzo, numero)
    return lienzo.out()
