"""Cuarenta y ocho esquemas de juegos y coordinación sociomotriz para tercero de secundaria."""
from math import sin, cos, pi, hypot
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, rojo, verde, oro, violeta, gris, cielo, agua,
    menta, arena, rosa, lila, madera, oscuro, linea, naranja, texto,
)

papel = '#fff9e9'
marino = '#164565'
terracota = '#af4725'
selva = '#126354'
ocre = '#d69731'
lavanda = '#7253ab'
claro = '#e7edf4'


def rotulo(d, valor, x=100, y=168, color=tinta, tamano=19, ancho=182):
    texto(d, x, y, valor, ancho, color, tamano)


def puesto(d, punto, nombre, color=marino, radio=15):
    x, y = punto
    d.dot(x, y, radio, color, blanco, 2)
    if nombre:
        rotulo(d, nombre, x, y+6, blanco, 17, 2*radio-4)


def marca(d, x, y):
    d.box(x-11, y-11, 22, 22, rosa, 4, terracota, 2)
    d.line(x-5, y-5, x+5, y+5, terracota, 3)
    d.line(x-5, y+5, x+5, y-5, terracota, 3)


def pase(d, inicio, fin, color=selva, hueco=16, grosor=4):
    x, y = inicio
    u, v = fin
    largo = hypot(u-x, v-y)
    k = min(.23, hueco / largo)
    x1, y1, x2, y2 = x+k*(u-x), y+k*(v-y), u+k*(x-u), v+k*(y-v)
    d.line(x1, y1, x2, y2, color, grosor)
    a, b = (u-x)/largo, (v-y)/largo
    punta = min(11, largo/5)
    for sentido in (1, -1):
        lado = punta*.65*sentido
        d.line(x2, y2, x2-a*punta-b*lado, y2-b*punta+a*lado, color, grosor)


def banda(d, puntos, colores=None, y=83, paso=42, radio=16):
    origen = 100 - paso*(len(puntos)-1)/2
    for j, nombre in enumerate(puntos):
        puesto(d, (origen+paso*j, y), nombre, colores[j] if colores else (azul, selva)[j%2], radio)


def pista(d):
    d.box(4, 6, 192, 167, '#e4f4ed', 10, '#8acdb4', 2)
    d.line(5, 89, 195, 89, blanco, 3)
    d.dot(100, 89, 23, 'none', blanco, 3)
    d.box(70, 7, 60, 19, 'none', 3, blanco, 3)
    d.box(70, 154, 60, 19, 'none', 3, blanco, 3)


def grafico(d, etiquetas, valores, tope, colores=(azul, selva), base=134, alto=91):
    paso = 166 / len(valores)
    for j, (nombre, valor) in enumerate(zip(etiquetas, valores)):
        x = 17 + paso*(j+.5)
        y = base - valor*alto/tope
        color = colores[j%len(colores)]
        d.box(x-paso*.33, y, paso*.66, base-y, color, 4)
        rotulo(d, valor, x, y-7, color, 20)
        rotulo(d, nombre, x, base+23, tinta, 18, paso-5)
    d.line(16, base, 184, base, linea, 2)


def celdas(d, fondos, flecha=False):
    for j, letra in enumerate('ABCDEF'):
        x, y = 40+60*(j%3), 51+75*(j//3)
        d.box(x-29, y-36, 58, 72, fondos[j], 6)
        rotulo(d, letra, x, y+6, marino, 23)
    if flecha:
        pase(d, (100, 51), (160, 51))
        pase(d, (160, 51), (160, 126))
        d.star(176, 148, 11)


def popular(d, n, i):
    if n == 1:
        for j in range(3):
            x = 41+59*j
            d.dot(x, 78, 26, (arena, menta, cielo)[j] if i == j else claro, tinta, 2)
        if i == 0:
            d.star(41, 78, 15)
            rotulo(d, 'Ya cubierto')
        else:
            puntos = [(94, 68), (109, 85), (101, 121)] if i == 1 else [(126, 59), (165, 37), (146, 114)]
            for x, y in puntos:
                d.dot(x, y, 7, selva if hypot(x-(41+59*i), y-78) < 26 else terracota)
            rotulo(d, '2 de 3' if i == 1 else '0 de 3')
    elif n == 2:
        puntos = [(100, 26), (164, 89), (100, 151), (36, 89)]
        for j, p in enumerate(puntos):
            puesto(d, p, 'ABCD'[j], terracota if j == 2 else marino)
        if i:
            for a, b in ([(2, 3), (3, 0), (0, 1)] if i == 1 else [(2, 1), (1, 0), (0, 3)]):
                pase(d, puntos[a], puntos[b])
        else:
            for x in (86, 104):
                d.box(x, 72, 10, 34, terracota, 3)
    elif n == 3:
        celdas(d, [menta if j == (1, 0, 2)[i] else claro for j in range(3)]*2)
        x = [100, 40, 160][i]
        pase(d, (x, 51), (x, 126))
    elif n == 4:
        for j, cantidad in enumerate([3, 1, 2] if i < 2 else [2, 2, 2]):
            x = 41+j*59
            d.box(x-20, 119, 40, 15, marino, 4)
            d.line(x-15, 134, x-15, 159, marino, 5)
            d.line(x+15, 134, x+15, 159, marino, 5)
            for k in range(cantidad):
                d.dot(x, 101-k*29, 11, terracota if k == 2 else azul)
        if i == 1:
            pase(d, (54, 44), (99, 70), selva, 2)
    elif n == 5:
        celdas(d, [(arena if j in ([3, 4, 5], [2, 5], [5])[i] else claro) for j in range(6)], i == 2)
    else:
        for j, (nombre, origen, fin) in enumerate([('Sol', 5, 8 if i == 2 else 5), ('Luna', 6, 8 if i else 6)]):
            y = 55+j*82
            rotulo(d, nombre, y=y-25)
            for x in range(5, 9):
                xx = 31+46*(x-5)
                d.box(xx-21, y-18, 42, 36, arena if x == fin else claro, 5)
                rotulo(d, x, xx, y+6)
            if fin != origen:
                pase(d, (31+46*(origen-5), y+26), (169, y+26), selva, 0)


def region(d, n, i):
    if n == 7:
        banda(d, ('123', '34', '4567')[i], y=87)
        if i == 1:
            rotulo(d, 'Cerrar', y=38)
            rotulo(d, 'Iniciar', y=144)
        else:
            rotulo(d, ('3 marcas', '', '4 marcas')[i])
    elif n == 8:
        y = 102
        d.line(16, y, 184, y, linea, 3)
        for j in range(7):
            x = 16+j*28
            d.dot(x, y, 11 if j == (4, 4, 3)[i] else 4, terracota if j == (4, 4, 3)[i] else marino)
            rotulo(d, j-3, x, y+31, tinta, 16)
        if i != 2:
            pase(d, (84, 42), (141, 42), selva, 0)
        if i != 0:
            pase(d, (141, 65), (84, 65), terracota, 0)
    elif n == 9:
        if i == 0:
            d.dot(100, 85, 53, arena, madera, 5)
            pase(d, (47, 91), (47, 78), madera, 0, 4)
        elif i == 1:
            d.path('M20 89 Q60 9 100 89 Q140 169 180 89', 'none', azul, 7)
            pase(d, (161, 118), (181, 89), azul, 0)
        else:
            for j in range(-2, 3):
                pase(d, (100+j*6, 147), (100+j*38, 31+12*j*j), selva, 0)
    elif n == 10:
        pista(d)
        for y, cantidad in [(154, 1), (116, 2), (76, 3 if i < 2 else 2), (31, 1 if i < 2 else 2)]:
            for j in range(cantidad):
                x = {154: [100], 116: [53, 147], 76: [36, 100, 164], 31: [54, 147]}[y]
                d.dot(x[j], y, 12, terracota if (x[j], y) in [(164, 76), (147, 31)] else marino, blanco, 2)
        if i == 1:
            pase(d, (164, 76), (147, 31), terracota, 12)
    elif n == 11:
        if i == 0:
            d.box(21, 22, 158, 131, papel, 10, madera, 2)
            rotulo(d, 'Pangoa', y=61, tamano=23)
            rotulo(d, '2014', y=92, color=selva)
            for y in (112, 130):
                d.line(43, y, 158, y, linea, 5)
        else:
            x, z = (37, 163) if i == 1 else (163, 37)
            d.oval(x, 83, 17, 30, verde)
            d.line(x, 71, x, 120, selva, 3)
            d.dot(z, 83, 21, oro, madera, 2)
            for y in (68, 83, 98):
                d.path(f'M76 {y} q12 -13 24 0 t24 0', 'none', azul, 4)
            pase(d, (23, 148), (177, 148), selva, 0)
    else:
        if i < 2:
            d.path('M25 123 Q90 12 173 123' if i == 0 else 'M25 56 Q90 167 173 56', 'none', linea, 7)
            y = [123, 56][i]
            puesto(d, (25, y), 'AB'[i])
            puesto(d, (173, y), 'BA'[i], selva)
            d.star(97, 69 if i == 0 else 110, 16)
        else:
            for j in range(2):
                puesto(d, (34, 57+63*j), 'AB'[j])
                for x in [90, 148]:
                    d.path(f'M{x-9} {58+j*63} l7 8 l15 -18', 'none', selva, 6)
            rotulo(d, 'Diseñar', 85, 26, tinta, 15)
            rotulo(d, 'Seguir', 155, 26, tinta, 15)


def acuerdos(d, n, i):
    if n == 13:
        if i < 2:
            grafico(d, 'AB', ([7, 3], [4, 6])[i], 10)
        else:
            grafico(d, ['Ancha', 'Angosta'], [13, 7], 20, (marino, terracota))
    elif n == 14:
        if i == 1:
            grafico(d, 'ABC', [4]*3, 4)
        else:
            for j in range(12):
                x, y = 37+42*(j%4), 31+42*(j//4)
                puesto(d, (x, y), '' if not i else 1, selva if i or j < 9 else linea, 14)
            rotulo(d, '9 de 12' if not i else '12 inicios')
    elif n == 15:
        for j in range(5):
            x = 26+37*j
            if j < 3:
                d.dot(x, 97, 14, selva if i != 1 else claro)
            else:
                d.box(x-13, 76, 26, 38, azul if i else claro, 5)
        rotulo(d, ['3 gestos', '2 tarjetas', '3 + 2 = 5'][i], y=43)
        if i == 2:
            pase(d, (47, 148), (153, 148), selva, 0)
    elif n == 16:
        if i < 2:
            for j in range(5):
                x, y = [(55, 37), (145, 37), (100, 89), (55, 141), (145, 141)][j]
                d.box(x-30, y-18, 60, 36, cielo, 4, marino, 2)
                d.dot(x, y, 7, terracota)
                if i:
                    for u, v in [(-36, 0), (36, 0), (0, 23)]:
                        d.dot(x+u, y+v, 5, selva)
        else:
            lugares = [(100, 22), (165, 132), (35, 132)]
            for j, punto in enumerate(lugares):
                pase(d, punto, lugares[(j+1)%3])
                puesto(d, punto, 'ABC'[j])
    elif n == 17:
        if i == 2:
            rotulo(d, '¿Se entiende?', y=61)
            rotulo(d, '¿Es seguro?', y=128, color=selva)
        else:
            grafico(d, ['Grupo A', 'Grupo B'], [2, 2 if i else 0], 2)
    elif i < 2:
        grafico(d, 'ABCD', [2]*4 if not i else [5, 2, 1, 0], 5)
    else:
        banda(d, 'ABCD')
        for x in (37, 79, 121, 163):
            d.path(f'M{x-9} 127 l6 7 l13 -15', 'none', selva, 4)
        rotulo(d, '¿Se aplicó?', y=42)


def acceso(d, n, i):
    if n == 19:
        for j, nombre in enumerate(['Tarjeta', 'Voz', 'Elegir']):
            y = 56+43*j
            rotulo(d, nombre, 39, y+6, tinta, 16, 70)
            d.line(88, y, 172, y, linea, 2)
            donde = (1, 3 if i == 0 else 1, 2 if i == 0 else 3)[j]
            d.dot(88+42*(donde-1), y, 10, [azul, selva, terracota][j])
        for j in range(3):
            rotulo(d, j+1, 88+42*j, 26)
        if i == 2:
            pase(d, (88, 169), (172, 169), madera, 0, 3)
    elif n == 20:
        puntos = [(28, 28), (28, 150), (100, 77), (169, 28), (169, 150)]
        for j, (a, b) in enumerate([(0, 2), (2, 3), (2, 4), (1, 4), (1, 2)]):
            if j == 4 and i != 2:
                continue
            pase(d, puntos[a], puntos[b], [selva if i == 0 else linea, selva if i != 1 else linea, selva if i != 1 else linea, azul if i else linea, terracota][j])
        for j, p in enumerate(puntos):
            puesto(d, p, 'NS+AB'[j])
    elif n == 21:
        d.line(14, 105, 182, 105, linea, 3)
        d.dot(182, 105, 14, arena, madera, 3)
        x = 62 if i == 2 else 14
        d.line(x, 69, x, 139, marino, 5)
        if i:
            pase(d, (x, 105), (x+120, 105), azul, 0)
            d.dot(x+120, 105, 6, terracota)
        rotulo(d, ('35 cm', '25 cm + 10 cm', '25 cm')[i], y=46)
    elif n == 22:
        if i != 1:
            d.path('M18 90 Q55 25 100 47', 'none', gris if i == 2 else terracota, 4)
            d.path('M18 90 C10 174 114 172 100 131', 'none', selva, 5)
            d.dot(18, 90, 8, marino)
        if i:
            pantalla = gris if i == 2 else madera
            pase(d, (100, 47), (174, 47), pantalla)
            pase(d, (100, 131), (174, 131))
            d.dot(174, 47, 17, oro, madera, 2)
            d.dot(174, 131, 17, azul)
        d.dot(100, 47, 12, blanco, marino, 4)
        d.path('M100 115 l15 27 h-30 Z', blanco, marino, 4)
    elif n == 23:
        if i == 2:
            puesto(d, (100, 86), 'B', selva, 43)
            rotulo(d, '8 de 10', y=155)
        else:
            grafico(d, 'AB', [[9, 8], [6, 10]][i], [10, 12][i])
    else:
        for j in range(3):
            x = 42+58*j
            d.box(x-23, 70, 46, 51, menta if i != 1 or j < 2 else claro, 6)
            if not i:
                d.line(x, 28, x, 57, marino, 5)
                d.path(f'M{x} 29 h23 l-6 8 l6 8 h-23 Z', terracota)
            elif j < 2 or i == 2:
                d.dot(x, 96, 12, selva)
            rotulo(d, j+1, x, 154)
        if i == 2:
            d.star(158, 38, 20)


def futbol(d, n, i):
    pista(d)
    if n == 25:
        a, b, x = (44, 148), (158, 93), (44, 33)
        marca(d, 44, 91)
        if i != 1:
            pase(d, a if not i else b, b if not i else x)
        else:
            d.path('M44 148 Q-6 93 44 33', 'none', selva, 4)
        puesto(d, a, 'A', marino if not i else gris)
        puesto(d, b, 'B')
        puesto(d, x, 'X' if i < 2 else 'A', selva)
    elif n == 26:
        a, b, c = (36, 149), (37, 45), (159, 66)
        if not i:
            d.line(*a, *c, terracota, 3)
        else:
            pase(d, a, b)
        if i == 2:
            pase(d, b, c)
            pase(d, c, (159, 9), azul, 0)
        marca(d, 95, 109)
        for p, nombre in zip([a, b, c], 'ABC'):
            puesto(d, p, nombre)
    elif n == 27:
        d.dot(70, 93, 12, azul)
        d.path('M150 78 l15 27 h-30 Z', selva)
        marca(d, 30, 93)
        puesto(d, (110, 133), 'R')
        if i < 2:
            x = (70, 150)[i]
            d.line(30, 56, x, 56, marino, 3)
            for xx in [30, x]:
                d.line(xx, 49, xx, 65, marino, 3)
            rotulo(d, ('2 cm', '6 cm')[i], (30+x)/2, 37)
        else:
            pase(d, (150, 78), (154, 21), selva, 1)
    elif n == 28:
        lugares = [(27, 35), (63, 137), (138, 137), (173, 35)]
        if not i:
            d.line(*lugares[0], *lugares[3], terracota)
            marca(d, 100, 35)
        else:
            for j in range(i+1):
                pase(d, lugares[j], lugares[j+1])
        for j, p in enumerate(lugares):
            puesto(d, p, 'IMND'[j])
    elif n == 29:
        lugares = [(40, 141), (108, 141), (161, 36 if i == 2 else 141), (40, 36)]
        for j, p in enumerate(lugares):
            puesto(d, p, 'LMRP'[j], selva if j == 2 else marino)
        if i == 1:
            pase(d, lugares[2], (161, 36))
        if i == 2:
            pase(d, lugares[0], lugares[3])
            pase(d, lugares[1], lugares[2])
    else:
        d.line(100, 9, 100, 171, blanco, 5)
        puesto(d, (50, 139), 'L')
        puesto(d, (150, 139), 'R')
        puesto(d, (68 if not i else 150, 59), 'X', terracota)
        if not i:
            pase(d, (68, 59), (155, 59), terracota)
        elif i == 1:
            pase(d, (150, 139), (150, 59))
            pase(d, (150, 139), (50, 139), azul)
        else:
            puesto(d, (50, 59), 'Y', terracota)
            for x in [50, 150]:
                pase(d, (x, 139), (x, 59))


def aro(d, n, i):
    if n in [31, 34]:
        pista(d)
        d.dot(100, 25, 10, 'none', terracota, 4)
        if n == 31:
            a, b, c = (100, 148), (161, 91), (40, 92)
            if not i:
                pase(d, a, b)
            else:
                pase(d, a, (100, 57))
                a = (100, 57)
                marca(d, 130, 74)
            if i == 2:
                pase(d, c, (100, 148), azul)
                c = (100, 148)
                pase(d, b, c)
            for j, p in enumerate([a, b, c]):
                puesto(d, p, 'ABC'[j])
        else:
            a, b, c = (37, 145), (109, 135), (168, 39)
            d.line(*b, *c, linea, 3)
            marca(d, *[(139, 86), (139, 86), (72, 68)][i])
            if i:
                pase(d, a, b)
            if i == 2:
                pase(d, b, c)
            for j, p in enumerate([a, b, c]):
                puesto(d, p, 'CLE'[j])
    elif n == 32:
        for j in range(6):
            x = 20+32*j
            d.line(x, 19, x, 133, linea, 1)
            rotulo(d, j+1, x, 163)
        for y in (32, 76, 120):
            d.line(19, y, 181, y, linea, 1)
        c = [(148, 120), (180, 120), (148, 32)][i]
        d.line(20, 120, *c, selva if i == 2 else terracota, 4)
        if i == 2:
            d.line(84, 120, *c, azul, 3)
        marca(d, 52, 120)
        for j, punto in enumerate([(20, 120), (84, 120), c]):
            puesto(d, punto, 'ABC'[j], marino, 13)
    elif n == 33:
        d.line(15, 155, 185, 155, tinta, 3)
        d.box(96, 29, 8, 54, rosa, 0, terracota, 2)
        for y, v in [(29, 7), (83, 4)]:
            d.line(83, y, 114, y, terracota, 2)
            rotulo(d, str(v)+' cm', 167, y+6, madera, 17, 56)
        if i:
            if i == 1:
                d.line(16, 47, 142, 47, azul, 5)
            else:
                d.path('M16 47 L79 155 L142 47', 'none', selva, 4)
            d.dot(100, 47 if i == 1 else 119, 7, marino)
        else:
            rotulo(d, 'Piso', y=145)
    elif n == 35:
        d.line(21, 90, 179, 90, cielo, 31)
        d.line(100, 31, 100, 149, menta, 31)
        d.box(85, 75, 30, 30, arena, 1)
        rotulo(d, 'X', y=96)
        if not i:
            pase(d, (21, 90), (85, 90), azul, 0)
        if i == 1:
            pase(d, (115, 90), (179, 90), azul, 0)
        if i == 2:
            pase(d, (100, 149), (100, 105), selva, 0)
        rotulo(d, ('2', '3 a 4', '4')[i], 50, 38, marino, 20)
    else:
        pista(d)
        a, b, c = (33, 145), (94, 42), (165, 128)
        pase(d, a, b)
        pase(d, b, c)
        if not i:
            marca(d, 130, 85)
        if i == 2:
            marca(d, 63, 94)
        for punto, nombre in zip([a, b, c], ['C', 'PQR'[i], 'L']):
            puesto(d, punto, nombre)


def red(d, n, i):
    if n == 37:
        inicial = 'ABC' if i == 0 else 'BAC'
        for j, nombre in enumerate(inicial):
            x = 40+60*j
            puesto(d, (x, 87), nombre if i != 1 or not j else '?', marino if j else selva, 20)
            rotulo(d, j+1, x, 46)
            if j and i != 1:
                d.line(x-37, 87, x-23, 87, linea, 4)
        rotulo(d, ['Tres contactos', 'Recibe B', 'Arma A'][i], y=151)
    elif n == 38:
        if i < 2:
            for j in range(2):
                d.dot(64+72*j, 91, 57, 'none', [azul, selva][j], 4)
                puesto(d, (47+106*j, 91), 'ABC'[i+j])
            if not i:
                d.dot(100, 91, 15, ocre)
                d.dot(107, 87, 12, blanco)
            else:
                for y in [86, 96]:
                    d.path(f'M84 {y} q8 -10 16 0 t16 0', 'none', azul, 4)
        else:
            banda(d, 'ABC', paso=66)
            for x in [34, 100]:
                pase(d, (x, 83), (x+66, 83))
            rotulo(d, 'Luna', 64, 47)
            rotulo(d, 'Río', 132, 47)
    elif n == 39:
        for j in range(6):
            x = 20+32*j
            d.box(x-15, 69, 30, 48, cielo if j < 3 else arena, 3)
            rotulo(d, j+1, x, 100)
        x = [84, 148, 52][i]
        if i:
            pase(d, (84, 43), (x, 43), selva, 0)
        d.dot(x, 134, 11, terracota)
    elif n == 40:
        for j in range(1+int(i > 0)):
            y = 45+j*82
            for k, v in enumerate('AXAY' if j and i == 1 else 'AXBY'):
                x = 37+42*k
                puesto(d, (x, y), v, terracota if i == 1 and j and k == 2 else [marino, selva][k%2])
                rotulo(d, 1+4*j+k, x, y+38, tinta, 17)
    elif n == 41:
        for j in range(9):
            d.line(16+21*j, 37, 16+21*j, 121, linea, 1)
            rotulo(d, j+1, 16+21*j, 156, tinta, 16)
        for j in range(5):
            d.line(16, 37+21*j, 184, 37+21*j, linea, 1)
        d.line(15, 37, 185, 37, marino, 6)
        rotulo(d, 'Pared', y=24)
        d.dot(37, 100, 8, terracota)
        if i:
            pase(d, (37, 100), (100, 37), azul, 5)
            d.dot(100, 37, 7, marino)
        if i == 2:
            pase(d, (100, 37), (163, 100), selva, 5)
            d.dot(163, 100, 7, selva)
    else:
        d.dot(104, 87, 69, '#e4f4ed', linea, 2)
        d.dot(104, 87, 11, blanco, marino, 3)
        d.dot(132, 56, 8, cielo, azul, 2)
        pase(d, (132, 163), (132, 56), selva, 0)
        if not i:
            puesto(d, (132, 87), 'P', terracota, 13)
        else:
            puesto(d, (49, 87), 'Q', azul, 13)
            if i == 2:
                puesto(d, (132, 56), 'R', terracota, 13)


def comprobar(d, n, i):
    if n == 43:
        for j, signos in enumerate(['SCL', 'SL', 'SC', 'SCL']):
            y = 27+j*41
            rotulo(d, j+1, 21, y+7)
            for k, letra in enumerate('SCL'):
                x = 65+50*k
                if letra in signos:
                    puesto(d, (x, y), letra, (marino, selva, azul)[k] if not i or ('SC', 'SCL')[i-1] in signos else gris)
                else:
                    d.line(x-7, y, x+7, y, linea, 3)
    elif n == 44:
        if i < 2:
            grafico(d, ['Recta', 'Curva'], ([8, 0], [5, 3])[i], 8, ([selva, selva], [azul, azul])[i])
        else:
            d.path('M22 140 Q113 155 161 32', 'none', selva, 6)
            d.line(22, 140, 22, 32, linea, 5)
            marca(d, 22, 75)
            d.star(161, 32, 15)
    elif n == 45:
        grafico(d, ['Individual', 'Colectiva'], ([3, 2], [1, 2], [2, 6])[i], [3, 3, 6][i])
    elif n == 46:
        if i < 2:
            grafico(d, ['Corta', 'Larga'], ([4, 2], [0, 4])[i], 4)
        else:
            d.box(23, 14, 154, 150, menta, 3, marino, 3)
            for y in [38, 87, 145]:
                d.line(24, y, 176, y, blanco, 3)
            d.line(100, 38, 100, 145, blanco, 3)
            d.line(10, 13, 190, 13, marino, 6)
            puesto(d, (61, 53), 'A')
            puesto(d, (143, 132), 'B', selva)
    elif n == 47:
        if not i:
            d.dot(100, 90, 52, menta, selva, 5)
            d.path('M86 63 L126 90 L86 117 Z', selva)
        elif i == 1:
            d.box(48, 37, 104, 104, rosa, 7, terracota, 5)
            for x in (77, 107):
                d.box(x, 62, 16, 55, terracota, 4)
        else:
            d.star(100, 90, 63)
    else:
        grafico(d, ['Sol', 'Río'], [[7, 6], [4, 6], [5, 4]][i], [8, 6, 6][i], [madera, azul])
def interaccion9(codigo):
    numero = int(codigo)
    rotulos, pie = titulos[numero]
    ilustrar = (popular, region, acuerdos, acceso, futbol, aro, red, comprobar)[(numero-1)//6]
    dibujo = SVG(numero % 5)
    for i, rotulo in enumerate(rotulos):
        x = 25+226*i
        dibujo.box(x, 13, 218, 239, blanco, 14)
        dibujo.add(f'<g transform="translate({x+9} 20)">')
        ilustrar(dibujo, numero, i)
        dibujo.add('</g>')
        dibujo.box(x+8, 203, 202, 41, (cielo, menta, arena)[i], 10)
        texto(dibujo, x+109, 231, rotulo, 183, (marino, selva, madera)[i], 22)
    dibujo.box(25, 263, 670, 62, blanco, 18)
    dibujo.lines(360, 294, pie, 635, 59, 23, tinta, True, 2)
    return dibujo.out()


titulos = {1: (['Izquierda', 'Centro', 'Derecha'], 'Destino de la segunda marca'),
 2: (['Pausa en C', 'Continuar', 'Invertir'], 'Desde C faltan tres pases'),
 3: (['Juntar B y E', 'Un costado', 'Otro costado'], 'Parejas de borde común'),
 4: (['Reparto', 'Cambio', 'Resultado'], 'Seis señales y tres sillas'),
 5: (['Fila', 'Columna', 'Encuentro'], 'La estrella oculta'),
 6: (['Inicio', 'Tarjeta 2', 'Tarjeta 3'], 'Dos llegadas al ocho'),
 7: (['Primer tramo', 'Enlace', 'Segundo tramo'], 'El turno cambia después de la llegada'),
 8: (['Derecha', 'Ambos lados', 'Izquierda'], 'Un avance que se compensa'),
 9: (['Naranja', 'Pez', 'Brote'], 'Tres categorías fáciles de reconocer'),
 10: (['Antes', 'Enlace', 'Después'], 'Cambiar una ficha de línea'),
 11: (['Referencia', 'Propuesta', 'Intercambio'], 'Lo que el aula creó'),
 12: (['Propuesta A', 'Propuesta B', 'Control'], 'Dos recorridos con papeles intercambiados'),
 13: (['Ensayo 1', 'Ensayo 2', 'Por puerta'], 'Intercambiar puertas antes de concluir'),
 14: (['Votos', 'Concentración', 'Rotación'], 'Doce inicios, dos formas de repartir'),
 15: (['Gesto', 'Tarjeta', 'Salida'], 'Cinco confirmaciones para empezar'),
 16: (['Recursos', 'Organización', 'Cambio'], 'Cinco mesas para quince participantes'),
 17: (['Desigualdad', 'Restitución', 'Comparación'], 'Dos demostraciones con iguales criterios'),
 18: (['Previsto', 'Aplicado', 'Revisión'], '¿Quién toma realmente la decisión?'),
 19: (['Desfase', 'A la vez', 'Respuesta'], 'Las dos pistas a tiempo'),
 20: (['Desde norte', 'Desde sur', 'Nueva unión'], 'Dos entradas con posibilidad de elegir'),
 21: (['Salida inicial', 'Recorrido', 'Nueva prueba'], 'Conservar el rumbo y ajustar el alcance'),
 22: (['Curvas', 'Destinos', 'Unión'], 'Cada mapa aporta una parte'),
 23: (['Aciertos', 'Preferencia', 'Elección'], 'Coordinar y querer repetir'),
 24: (['Avisos', 'Avances', 'Cierre'], 'Tres avisos no siempre son tres avances'),
 25: (['Entrega', 'Desmarque', 'Pared'], 'Dos pases para volver a encontrarse'),
 26: (['Bloqueo', 'Enlace', 'Descarga'], 'Llegar de frente mediante una descarga'),
 27: (['Círculo', 'Triángulo', 'Continuar'], 'Separación y alcance del pase'),
 28: (['Inicio', 'Enlaces', 'Cambio'], 'De una banda a otra'),
 29: (['Forma 3–1', 'Banda libre', 'Forma 2–2'], 'Otra referencia para el avance'),
 30: (['Cruce', 'Entrega', 'Recuperar'], 'Transferir una referencia sin dejar un vacío'),
 31: (['Pase', 'Corte', 'Reemplazo'], 'Después del corte aparece otra opción'),
 32: (['Alineados', 'Más lejos', 'Al costado'], 'Separación no siempre significa ángulo'),
 33: (['Franja', 'Directo', 'Picado'], 'El mismo rumbo a diferentes alturas'),
 34: (['Espera', 'Enlace', 'Apertura'], 'El extremo conserva el costado'),
 35: (['Entrada', 'Libre', 'Relevo'], 'Un cruce de fichas con intervalo libre'),
 36: (['P', 'Q', 'R'], 'Entrada y salida en la misma posición'),
 37: (['Plan inicial', 'Cambio', 'Relevo'], 'Un relevo para el segundo contacto'),
 38: (['A y B', 'B y C', 'Secuencia'], 'Dos enlaces mediante un puesto común'),
 39: (['Prevista', 'Dos más', 'Una menos'], 'Una predicción y dos correcciones'),
 40: (['Primer ciclo', 'Repetición', 'Corrección'], 'Mirar el turno dentro de cada dupla'),
 41: (['Salida', 'Pared', 'Regreso'], 'Ida y vuelta en una pared de papel'),
 42: (['P a 2 cm', 'Q a 4 cm', 'R a 3 cm'], 'Dos posiciones cerca del blanco'),
 43: (['Acciones', 'Acuerdo', 'Logro doble'], 'Señal, confirmación y llegada'),
 44: (['Verde', 'Azul', 'Cambio'], 'Ocho aciertos con rutas distintas'),
 45: (['Antes', 'Después', 'Prueba'], 'El puntaje también orienta el juego'),
 46: (['Al fondo', 'En corto', 'Preparación'], 'Una tendencia depende de cómo empezó'),
 47: (['Círculo', 'Cuadrado', 'Estrella'], 'Una guía que otra aula puede usar'),
 48: (['Ejecución', 'Decisiones', 'Opiniones'], 'Una estrategia debe cumplir las tres metas')}
