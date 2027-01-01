"""Decisiones de equipo y problemas de juego para cuarto de secundaria."""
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
        rotulo(d, nombre, x, base+23, tinta, 18, paso-1)
    d.line(16, base, 184, base, linea, 2)


def discos(d, puntos, indice=-1, nombres='ABC'):
    for j, punto in enumerate(puntos):
        puesto(d, punto, nombres[j], selva if j == indice else marino, 18 if j == indice else 15)


def casillas(d, nombres, activas=(), y=91, paso=43):
    posiciones = [100+paso*(k-(len(nombres)-1)/2) for k in range(len(nombres))]
    for k, (x, nombre) in enumerate(zip(posiciones, nombres)):
        d.box(x-paso/2+1, y-20, paso-2, 40, menta if k in activas else claro, 6, selva if k in activas else linea, 2)
        rotulo(d, nombre, x, y+7, selva if k in activas else tinta, 20, paso-5)
    return posiciones


def columnas(d):
    for j in range(3):
        d.box(5+64*j, 9, 62, 159, (cielo, menta, cielo)[j], 5)


def reloj(d, minuto):
    d.dot(100, 73, 61, papel, marino, 4)
    for j in range(12):
        a = j*pi/6
        d.dot(100+51*sin(a), 73-51*cos(a), 3, marino)
    d.line(100, 73, 66, 73-9*minuto, selva, 7)
    d.line(100, 73, 100, 73+(-45 if not minuto else 45), terracota, 5)
    d.dot(100, 73, 6, marino)
    rotulo(d, '9:30' if minuto else '9:00')


def acuerdos(d, n, i):
    if n == 1:
        for x in (55, 145):
            d.box(x-28, 8, 56, 21, rosa if x == 55 else menta, 5)
        marca(d, 55, 18)
        pase(d, (75, 143), (145, 20), linea if not i else selva)
        puesto(d, (75, 143), 'A')
        puesto(d, (145, 61), 'N', selva if i == 2 else marino)
        puesto(d, (25, 96), 'L', selva if i == 0 else marino)
        if i == 0:
            pase(d, (25, 96), (145, 18), ocre, 23)
        else:
            d.dot(95+24*(i-1), 108-27*(i-1), 9, oro, madera, 2)
    elif n == 2:
        if i == 1:
            for y in (53, 117):
                banda(d, 'ABCD', y=y)
            rotulo(d, '8 decisiones')
        else:
            grafico(d, 'ABCD', [4, 4, 0, 0] if not i else [2]*4, 4)
    elif n == 3:
        puesto(d, (36, 104), 'A', marino, 24)
        puesto(d, (164, 104), 'B', selva, 24)
        pase(d, (36, 104), (164, 104), selva, 30)
        d.box(12, 14, 176, 47, (lila, menta, arena)[i])
        rotulo(d, ('¿Lo acerco?', 'Ya', '¿Qué ajusto?')[i], y=45)
        rotulo(d, ('Ari elige', 'Ari inicia', 'Revisar juntos')[i], y=164)
    elif n == 4:
        if not i:
            d.box(49, 23, 102, 102, terracota, 5)
            for x in (78, 107):
                d.box(x, 48, 15, 52, blanco, 3)
        elif i == 1:
            discos(d, [(41, 124), (159, 124), (100, 39)], 2, 'ABD')
            for x in (41, 159):
                pase(d, (x, 124), (100, 39))
        else:
            d.dot(100, 77, 55, selva)
            d.path('M84 45 L133 77 L84 109 Z', blanco)
        rotulo(d, ('Cuadrado', 'D de docente', 'Círculo')[i])
    elif n == 5:
        for k in range(12):
            x, y = 38+62*(k%3), 25+35*(k//3)
            if k < 6:
                d.dot(x, y, 13, marino)
            elif i:
                d.box(x-13, y-13, 26, 26, selva, 3)
            else:
                d.dot(x, y, 13, blanco, linea, 2)
            if i == 2:
                rotulo(d, 1+k%6, x, y+6, blanco, 16)
        rotulo(d, ('Solo 6 marcas', 'Dos formas', '6 + 6 = 12')[i])
    elif i < 2:
        reloj(d, i)
    else:
        for j, t in enumerate(('Proponer', 'Pasar', 'Recibir')):
            d.box(13, 16+53*j, 174, 43, (menta, cielo, lila)[j])
            rotulo(d, t, y=45+53*j)


def tradicionales(d, n, i):
    if n == 7:
        for j in range(6):
            x, y = 35+65*(j%3 if j < 3 else 5-j), 117 if j < 3 else 46
            d.box(x-24, y-22, 48, 44, menta if j == (0, 1, 5)[i] else claro, 6)
            rotulo(d, j+3, x, y+8, tinta, 23)
        if i == 1:
            pase(d, (35, 117), (100, 117), hueco=22)
        if i == 2:
            pase(d, (100, 117), (165, 46))
            pase(d, (165, 15), (35, 15), hueco=3)
        rotulo(d, ('Inicio', '3 + 1', '4 + 2 + 2')[i])
    elif n == 8:
        for fila in range(3):
            for k in range(3-fila):
                x = 100+(k-1+fila/2)*55
                y = 133-46*fila
                d.box(x-25, y-18, 50, 36, (menta, cielo, arena)[fila] if fila <= i else blanco, 7, linea, 2)
                if fila <= i:
                    rotulo(d, 1+k+(0, 3, 5)[fila], x, y+7)
    elif n == 9:
        origen, meta = (100, 150), (100, 21)
        for j, x in enumerate((33, 167)):
            punto = (x, 87)
            pase(d, origen, punto, selva if i in (0, j+1) else linea)
            if i:
                pase(d, punto, meta, (terracota if j == 0 else selva) if j+1 == i else linea)
            puesto(d, punto, 'AB'[j])
        puesto(d, origen, 'S')
        puesto(d, meta, 'M', selva)
        marca(d, 66, 54)
    elif n == 10:
        if i == 2:
            grafico(d, 'DF', [2, 3], 3)
        else:
            serie = 'DFFDF'[::1-2*i]
            banda(d, serie, [marino if c == 'D' else selva for c in serie], paso=39)
            pase(d, (17, 38), (183, 38))
            rotulo(d, 'Dentro y fuera' if not i else 'Orden inverso')
    elif n == 11:
        d.dot(100, 82, 68, papel, linea, 2)
        origen = (100, 82)
        d.dot(*origen, 6, marino)
        pase(d, origen, (100, 146), marino if not i else linea, 0, 6)
        if i:
            pase(d, origen, (164, 82), selva, 0, 6)
            if i == 1:
                d.path('M100 136 A54 54 0 1 1 154 82', 'none', ocre, 4)
                d.path('M145 68 L154 84 L163 68 Z', madera)
            else:
                d.path('M100 136 A54 54 0 0 0 154 82', 'none', ocre, 4)
                d.path('M145 96 L154 80 L163 96 Z', madera)
        rotulo(d, ('Abajo', '3/4 de vuelta', '1/4 de vuelta')[i], y=174)
    else:
        casillas(d, 'ABCF', (), 91, 45)
        for k, j in enumerate(((0, 1, 2, 4), (0, 1, 3, 4), (1, 2, 3, 4))[i]):
            x = 10+45*j
            d.box(x-8, 118, 16, 21, (ocre, marino, selva, lavanda)[k], 3)
        for j in ((3,), (2,), (1, 0))[i]:
            pase(d, (10+45*j, 52), (55+45*j, 52), hueco=4)
        rotulo(d, ('A la bandeja', 'De B a C', 'De A a B y relevo')[i])


def comunidad(d, n, i):
    if n == 13:
        d.box(8, 18, 184, 39, cielo, 4)
        pase(d, (9, 37), (190, 37))
        d.box(7, 70, 60, 91, menta, 7)
        for j in range(3):
            d.dot(37, 86+30*j, 12, selva)
        d.box(81, 70, 112, 91, papel, 6, ocre, 2)
        if i == 0:
            marca(d, 98, 37)
        if i == 1:
            marca(d, 37, 116)
        if i == 2:
            pase(d, (88, 94), (186, 94))
            pase(d, (186, 136), (88, 136))
        else:
            rotulo(d, 'B', 137, 121)
    elif n == 14:
        if i < 2:
            d.dot(149, 39, 24, oro)
            d.path('M10 77 L73 17 L136 77 Z', marino)
            d.box(17, 75, 111, 77, cielo, 4)
            for j in range(3):
                puesto(d, ((38 if i else 154)+30*j*i, 115 if i else 85+32*j), j+1)
            if i:
                rotulo(d, 'Pausa', 72, 95, marino, 16)
        else:
            for x, y in ((21, 88), (180, 88), (100, 11), (100, 166)):
                pase(d, (100, 88), (x, y), hueco=2)
            d.dot(100, 88, 10, marino)
    elif n == 15:
        for j in range(5):
            d.box(7+38*j, 12, 35, 152, menta if j == 2 else claro, 5)
            rotulo(d, j+1, 24+38*j, 37)
        x = 62 if i else 100
        if i != 1:
            pase(d, (x, 141), (x+38, 51), selva if i else terracota, 9)
        d.dot(x, 141, 11, marino)
    elif n == 16:
        cantidad, reserva = ((8, 3), (5, 2), (3, 2))[i]
        for j in range(cantidad):
            d.dot(100+(j-(cantidad-1)/2)*22, 29, 9, azul)
        for j, total in enumerate((reserva, cantidad-reserva)):
            x = 46+106*j
            pase(d, (100, 44), (x, 94), hueco=4)
            d.box(x-43, 100, 86, 37, (menta, cielo)[j])
            rotulo(d, total, x, 126)
            rotulo(d, ('Local', 'Reserva' if i == 2 else 'Pasa')[j], x, 161, tamano=17, ancho=88)
    elif n == 17:
        d.box(9, 11, 182, 155, cielo)
        d.path('M9 70 Q65 115 113 67 T191 69 V158 Q191 166 182 166 H17 Q9 166 9 158 Z', menta)
        d.path('M9 126 C58 29 109 193 191 97 V154 Q191 166 180 166 H20 Q9 166 9 154 Z', agua, azul if not i else blanco, 4)
        d.line(65, 43, 65, 111, marino if i == 1 else gris, 6)
        d.dot(65, 43, 25, selva)
        for x, y in ((132, 88), (151, 78), (160, 96)):
            d.dot(x, y, 7, terracota if i == 2 else madera)
        x, y = ((124, 137), (65, 92), (150, 89))[i]
        d.dot(x, y, 30, 'none', terracota, 4)
    else:
        for fila in range(3):
            for j in range(3):
                x, y = 42+58*j, 35+54*fila
                d.box(x-27, y-25, 54, 50, menta if (j, fila) in [(1, 2), (0, 1), (1, 0)][:i+1] else claro, 4)
                rotulo(d, 'ABC'[j]+str(3-fila), x, y+6, tamano=17)
        if i:
            marca(d, 158, 89)
            pase(d, (100, 143), (42, 89))
        if i == 2:
            pase(d, (42, 89), (100, 35))
def futbol(d, n, i):
    if n != 24:
        pista(d)
    if n == 19:
        salida, a, b, c = (100, 149), (31, 98), (169, 98), (97, 39)
        for j, p in enumerate((a, b)):
            pase(d, salida, p, selva if i in (0, j+1) else linea)
            if i == j+1:
                pase(d, p, c, terracota if not j else selva)
        discos(d, (a, b, c, salida), (3, 0, 1)[i], 'ABCP')
        marca(d, 63, 69)
    elif n == 20:
        a, b, c = (44, 139), (158, 112), (44, 31)
        pase(d, a, c, linea if i == 1 else selva)
        pase(d, a, b, linea if i == 2 else selva)
        discos(d, (a, b), nombres='AB')
        if i:
            marca(d, *((44, 80) if i == 1 else (100, 125)))
    elif n == 21:
        casillas(d, '1234', (2 if i else 1,), 94)
        a = (43, 146)
        b = (79, 49)
        c = (122, 49)
        if i:
            pase(d, b, c, hueco=11)
        if i == 2:
            pase(d, a, (122, 107), hueco=12)
            d.dot(122, 121, 9, ocre)
        discos(d, (a, b if i != 2 else c), 1)
    elif n == 22:
        a, b, c = (165, 60), (165, 145), (61, 60)
        marca(d, 165, 24)
        marca(d, 111, 60)
        if i:
            pase(d, a, b)
        if i == 2:
            pase(d, b, c)
        discos(d, (a, b, c), i)
    elif n == 23:
        d.box(75, 33, 50, 111, menta, 6)
        discos(d, ((27, 62), (100, 75), (100, 137)), i)
        for j in range(3):
            d.line(44, 46+9*j, 55, 40+15*j, terracota, 3)
    else:
        grafico(d, ('Equipo', 'Rival'), (4+i, 6), 6)
        if i:
            rotulo(d, f'+{i}', 58, 100, blanco, 23)


def cancha(d, n, i):
    if n < 28:
        pista(d)
    else:
        columnas(d)
    if n == 25:
        a, b, c = (161, 134), (101, 36), (32, 99)
        if i:
            d.line(*a, *c, linea, 4)
            marca(d, 96, 116)
        if i == 2:
            pase(d, a, b)
            pase(d, b, c)
        discos(d, (a, b, c), (0, 2, 1)[i])
    elif n == 26:
        puntos = (((26, 146), (172, 26)), ((60, 134), (95, 57), (128, 88)), ((94, 140), (42, 59), (157, 80)))[i]
        for p in puntos[1:]:
            pase(d, puntos[0], p, selva if i == 2 else terracota)
        if i != 2:
            marca(d, *((130, 61) if not i else (85, 104)))
        discos(d, puntos)
    elif n == 27:
        a, b, c = (32, 75), (154, 58), (100, 142)
        d.dot(32, 47, 10, ocre)
        for p in (b, c)[:i]:
            pase(d, a, p)
        discos(d, (a, b, c), i)
    elif n == 28:
        a, b, c = (36, 102), (100, 142), (164, 102)
        if i:
            marca(d, 36, 36)
            marca(d, 100, 36)
            marca(d, 100, 102)
            pase(d, c, (164, 20))
        if i == 2:
            pase(d, a, b)
            pase(d, b, c)
        discos(d, (a, b, c))
    elif n == 29:
        for j in range(3):
            x = 36+64*j
            puesto(d, (x, 41), 'LJR'[j], selva if j == i else marino)
            pase(d, (x, 41), (x, 158), selva if j == i else linea)
    elif not i:
        casillas(d, '123', (), 44, 61)
        banda(d, 'ABCD', y=123)
        rotulo(d, '4 para 3 lugares')
    else:
        d.line(8, 89, 192, 89, blanco, 4)
        discos(d, [(36, 43), (164, 43), (36, 132), (164, 132)], -1, 'ABCD' if i == 1 else 'CDAB')
        if i == 2:
            for x in (36, 164):
                pase(d, (x-12, 43), (x-12, 132))
                pase(d, (x+12, 132), (x+12, 43), azul)


def voley(d, n, i):
    if n == 31:
        for j, pos in enumerate('432561'):
            x, y = 39+61*(j%3), 47+82*(j//3)
            d.box(x-29, y-37, 58, 73, claro, 4)
            rotulo(d, pos, x, y-14, gris, 15)
            nombre = ('ABLCDJ' if not i else 'CABDJL')[j]
            puesto(d, (x, y+10), nombre, selva if nombre in 'LJ' else marino)
    elif n == 32:
        columnas(d)
        d.dot(132, 46, 12, ocre, madera, 2)
        if i == 1:
            rotulo(d, 'Apoyo', 100, 91, selva, 16, 58)
        if i == 2:
            pase(d, (164, 133), (132, 46))
            pase(d, (100, 133), (149, 105), azul)
        discos(d, [(36, 133), (100, 133), (164, 133)], (0, 1, 2)[i] if i else -1, 'ICD')
    elif n == 33:
        casillas(d, '123456', (5,) if i == 2 else (), 28, 31)
        for j, c in enumerate((marino, lavanda, selva)):
            rotulo(d, 'ABC'[j], 13, 78+40*j, c, 17)
            a, b = ((0, 1), (1, 3), (4, 4))[j] if i < 2 else ((0, 1), (2, 3), (4, 5))[j]
            d.box(23+a*29, 62+40*j, (b-a+1)*29-4, 18, c, 6)
        if i == 1:
            pase(d, (171, 151), (191, 151), hueco=0, grosor=3)
    else:
        columnas(d)
        d.line(7, 47, 191, 47, marino, 4)
        if n == 34:
            d.line(8, 108, 192, 108, blanco)
            a, b = (60, 75), (136, 75 if not i else 138)
            discos(d, (a, b))
            if i == 1:
                pase(d, (136, 65), b)
            else:
                d.dot(100, 75, 9, ocre)
                d.dot(100, 138, 9, ocre)
                if not i:
                    marca(d, 134, 138)
                else:
                    pase(d, (60, 75), (100, 75), hueco=10)
                    pase(d, (136, 138), (100, 138), hueco=10)
        elif n == 35:
            origen = (162, 26)
            d.dot(*origen, 10, ocre)
            if i:
                pase(d, origen, (100 if i == 1 else 36, 130))
            discos(d, ((36, 130), (100 if i == 1 else 164, 130)), (-1, 1, 0)[i], 'AB')
        else:
            a, b = (40, 133), (102, 88)
            pase(d, a, b)
            discos(d, (a, b))
            if not i:
                puesto(d, (165, 135), 'C')
            else:
                marca(d, 165, 135)
            if i == 2:
                pase(d, b, (143, 14))


def precision(d, n, i):
    if n == 37:
        for y, valores, color in ((53, [2, 5, 9], terracota), (120, [6, 8] if not i else [3, 6, 8], marino)):
            d.line(14, y, 187, y, linea, 4)
            d.dot(14, y, 8, blanco, gris, 2)
            for j in valores:
                x = 14+18*j
                puesto(d, (x, y), j, color, 14)
                if y == 53 and j < (3 if i == 2 else 6) and i != 1:
                    d.dot(x, y, 19, 'none', ocre, 3)
        rotulo(d, ('2 puntos', 'Azul a 3 cm', '1 punto')[i])
    elif n == 38:
        casillas(d, 'ICD', (2 if i == 1 else 1,), 82, 60)
        rotulo(d, ('Centro', '¿Derecha?', 'Centro')[i], y=37)
        if i == 1:
            marca(d, 160, 127)
        else:
            pase(d, (100, 160), (100, 101), hueco=5)
    elif n == 39:
        d.box(9, 9, 182, 160, cielo, 6)
        d.line(12, 28, 188, 28, marino, 5)
        if i < 2:
            d.line(100, 33, 100, 167, blanco, 4)
            discos(d, [(52, 95), (148, 95)])
            if i:
                pase(d, (52, 95), (100, 43))
                pase(d, (148, 95), (100, 151))
        else:
            d.line(11, 97, 189, 97, blanco, 4)
            discos(d, [(100, 64), (100, 135)])
    elif n == 40:
        d.box(39, 9, 122, 55, marino, 4)
        d.line(41, 36, 159, 36, blanco, 3)
        d.dot(100, 93, 21, blanco, gris, 3)
        discos(d, [(100, 93) if not i else (35, 145), (100, 93) if i == 2 else (165, 145)])
        if i == 1:
            pase(d, (100, 93), (35, 145))
        if i == 2:
            pase(d, (165, 145), (100, 93))
    elif n == 41:
        d.line(8, 14, 192, 14, marino, 7)
        for j in range(7):
            x = 22+26*j
            d.box(x-12, 22, 24, 115, claro, 3)
            rotulo(d, j+1, x, 160)
        a, b, c = (48, 126), (100, 25), (152, 126)
        d.dot(*a, 8, azul)
        if i:
            pase(d, a, b, hueco=3)
        if i == 2:
            pase(d, b, c, hueco=3)
    else:
        for j in range(16 if i == 2 else 8):
            valido = j < (7 if i == 1 else 6) or 8 <= j < 15
            d.dot(40+40*(j%4), 26+32*(j//4)+(28 if i < 2 else 0), 12, selva if valido else blanco, selva, 2)
        rotulo(d, ('6 de 8', '7 de 8', '13 de 16')[i])


def tactica(d, n, i):
    if n == 43:
        columnas(d)
        pase(d, (100, 152), (100, 14), linea if i else selva, 0)
        pase(d, (164, 152), (164, 14), selva if i == 1 else linea, 0)
        puesto(d, (100, 118), '1')
        if i:
            marca(d, 100, 54)
        else:
            puesto(d, (100, 54), '2')
        if i == 2:
            marca(d, 164, 88)
        else:
            puesto(d, (164, 88), 'L')
    elif n == 44:
        if i == 2:
            grafico(d, ('Corto', 'Cambio'), (16, 18), 24)
            rotulo(d, 'Sobre 24', y=27)
        else:
            total, logros = ((12, 8), (8, 6))[i]
            for k in range(total):
                d.box(17+(k%4)*43, 20+(k//4)*43+i*16, 37, 37, (azul, selva)[i] if k < logros else blanco, 5, marino, 2)
            rotulo(d, f'{logros} de {total}')
    elif n == 45:
        posiciones = casillas(d, 'ABCM', (i, i+1))
        for j in (i, i+1):
            d.dot(posiciones[j], 134, 13, (marino, selva)[j-i])
        if i:
            for k in (i, i-1):
                x, y = posiciones[k], 27 if k == i else 56
                pase(d, (x, y), (x+43, y), hueco=1)
                rotulo(d, 1 if k == i else 2, x-16, y+5, tamano=16)
        rotulo(d, 'M es la meta')
    elif n == 46:
        a, b, c, fin = ((27, 86), (100, 35), (100, 139), (173, 86))
        pase(d, a, c)
        if not i:
            pase(d, a, b)
            pase(d, b, fin)
            pase(d, c, b)
            puesto(d, b, 'B')
        else:
            marca(d, *b)
        if i == 2:
            pase(d, c, fin)
        discos(d, (a, c, fin), 2, 'ACD')
    elif n == 47:
        grafico(d, 'ABC', ((3, 1, 2), (0, 4, 2), (0, 1, 2))[i], 4, (marino, lavanda, selva))
    else:
        d.dot(82, 86, 65, menta, selva, 4)
        x = (116, 147, 162)[i]
        d.dot(x, 86, 23, papel, madera, 3)
        d.dot(x, 86, 6, terracota)
        if i:
            d.line(147, 71, 147, 100, selva, 2)
            d.dot(x, 86, 5, terracota)


def feria(d, n, i):
    if n == 49:
        orden = ('ABCD', 'ACBD', 'ADBC')[i]
        for fila in range(2):
            y = 46+83*fila
            d.box(11, y-34, 178, 68, (cielo, menta)[fila], 6)
            rotulo(d, 'con', 100, y+6)
            for j in range(2):
                c = orden[2*fila+j]
                puesto(d, (45+110*j, y), c, (marino, selva, terracota, lavanda)['ABCD'.index(c)], 22)
    elif n == 50:
        if i == 2:
            for j in range(4):
                y = 29+40*j
                rotulo(d, j+1, 22, y+6)
                for k in range(2):
                    x = 72+76*k
                    d.box(x-30, y-17, 60, 34, (cielo, menta)[k], 5)
                    for lado in (-1, 1):
                        d.dot(x+lado*12, y, 9, (marino, selva)[k])
        else:
            d.box(73, 10, 54, 156, claro, 8)
            pase(d, (100, 155), (100, 14), hueco=1)
            for x in ((36, 164, 100) if not i else (36, 164)):
                d.box(x-26, 60, 52, 55, cielo, 6, marino, 3)
                for y in (42, 133):
                    d.dot(x, y, 10, marino)
            if not i:
                marca(d, 100, 87)
    elif n == 51:
        if not i:
            grafico(d, ('Inicio', 'Pausas', 'Cierre'), (4, 6, 3), 6)
        elif i == 1:
            rotulo(d, '28 − 13', y=56, tamano=28)
            d.box(17, 80, 166, 64, menta, 12)
            rotulo(d, '15 min', y=123, tamano=29)
        else:
            for j in range(3):
                x = 38+62*j
                d.dot(x, 76, 28, cielo, marino, 2)
                rotulo(d, '5', x, 84, marino, 24)
            rotulo(d, 'Minutos por juego', y=148)
    elif n == 52:
        a, b, c = (29, 122), (100, 40), (171, 122)
        pase(d, a, c, selva if not i else linea)
        if i:
            marca(d, 100, 122)
        if i == 2:
            pase(d, a, b)
            pase(d, b, c)
            for j in range(2):
                rotulo(d, j+1, 40+120*j, 65, madera)
        discos(d, (a, b, c))
    elif n == 53:
        casillas(d, '567', (1 if i == 2 else 0,), 86, 57)
        if i == 2:
            for x in (43, 100):
                pase(d, (x, 43), (x+57, 43), hueco=4)
            pase(d, (157, 130), (100, 130), hueco=3)
        elif i == 1:
            marca(d, 157, 39)
        else:
            rotulo(d, '3 pasos', y=40)
        d.dot((43, 43, 100)[i], 141 if i != 2 else 158, 10, marino)
    elif i < 2:
        grafico(d, ('Ronda 1', 'Ronda 2'), ((5, 7), (9, 6))[i], (8, 12)[i])
    else:
        for j in range(12):
            x, y = 38+41*(j%4), 33+41*(j//4)
            puesto(d, (x, y), j+1, marino if j < 6 else selva)
        rotulo(d, '6 turnos por ofrecer', y=157)


def equipo10(codigo):
    numero = int(codigo)
    rotulos, pie = titulos[numero]
    ilustrar = (acuerdos, tradicionales, comunidad, futbol, cancha, voley, precision, tactica, feria)[(numero-1)//6]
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


titulos = {1: (['Luz', 'Ada', 'Nico'], 'Tres tareas y una primera combinación'),
 2: (['Registro', 'Cambio', 'Control'], 'Ocho inicios y cuatro voces con influencia'),
 3: (['Consulta', 'Salida', 'Revisión'], 'Apoyo solicitado y decisión conservada'),
 4: (['Pausa', 'Apoyo', 'Reinicio'], 'Del alto al regreso acordado'),
 5: (['Necesidad', 'Alternativa', 'Revisión'], 'La forma identifica sin excluir'),
 6: (['Momento previo', 'Encuentro', 'Elección'], 'La asignación pertenece al inicio común'),
 7: (['Antes', 'Parada', 'Meta'], 'Una parada que cambia la ruta'),
 8: (['Base', 'Centro', 'Punta'], 'Una reconstrucción que avanza por filas'),
 9: (['Salida', 'Opción A', 'Opción B'], 'Elegir por el segundo trayecto'),
 10: (['Inicio', 'Regreso', 'Control'], 'Dar la vuelta sin cambiar el gesto'),
 11: (['Inicio', 'Horario', 'Antihorario'], 'Dos sentidos conducen a la misma meta'),
 12: (['C sale', 'B avanza', 'A recibe'], 'Para recibir una tarjeta hay que liberar el destino'),
 13: (['Paso', 'Área verde', 'Sector B'], 'Dos referencias sin ocupar el paso común'),
 14: (['Cambio', 'Pausa', 'Adaptación'], 'Una ruta que también se juega bajo techo'),
 15: (['Ensayo', 'Corrección', 'Llegada'], 'El destino y la dirección inicial son distintos'),
 16: (['Parte alta', 'Parte media', 'Cierre'], 'Ocho fichas con una meta común'),
 17: (['Curva', 'Vertical', 'Agrupación'], 'Mirar, orientar y comprobar sin acercarse'),
 18: (['Inicio', 'Cierre', 'Llegada'], 'Una ruta diagonal en dos movimientos'),
 19: (['Arco', 'Aislado', 'Continuidad'], 'Una salida necesita dos conexiones'),
 20: (['Dos opciones', 'Avance cerrado', 'Pase cerrado'], 'Una marca no cubre dos rutas separadas'),
 21: (['Inicio', 'Acuerdo', 'Encuentro'], 'La entrega coincide con la posición final'),
 22: (['Esquina', 'Apoyo', 'Centro'], 'Un paso atrás abre la ruta interior'),
 23: (['A avisa', 'B protege', 'C respalda'], 'Después del cambio cada zona necesita respuesta'),
 24: (['Diferencia', 'Puerta corta', 'Puerta larga'], 'Primero el marcador, después la ruta'),
 25: (['Posesión', 'Lectura', 'Enlace'], 'Llegar a un destino libre por un enlace'),
 26: (['Lejos', 'Juntos', 'Ajuste'], 'La distancia se elige por su utilidad'),
 27: (['Recuperar', 'Apoyar', 'Respaldar'], 'Tres tareas tras un intento al aro'),
 28: (['Tres calles', 'Dos cierres', 'Enlace'], 'Una meta cerrada no anula todos los pases'),
 29: (['Izquierda', 'Centro', 'Derecha'], 'Tres retornos compatibles'),
 30: (['Límite', 'Dos filas', 'Inversión'], 'Cuatro puestos en una mesa más angosta'),
 31: (['Recepción', 'Recuperación', 'Continuidad'], 'Dos puntos consecutivos y un solo giro'),
 32: (['Zona', 'Cesión', 'Respuesta'], 'Una frontera con responsable y apoyo'),
 33: (['Antes', 'Ajuste', 'Después'], 'Seis casillas y una repetición que oculta un hueco'),
 34: (['Duplicación', 'Escalón', 'Respuesta'], 'Dos franjas y dos responsabilidades'),
 35: (['Origen', 'Centro', 'Izquierda'], 'El origen decide solo las caídas centrales'),
 36: (['Primero', 'Revisión', 'Segundo'], 'No siempre hace falta agotar el máximo'),
 37: (['Antes', 'Cambio', 'Después'], 'Una nueva distancia cambia el límite'),
 38: (['Aviso', 'Duda', 'Acuerdo'], 'Escuchar, confirmar y recién actuar'),
 39: (['Lados', 'Señal', 'Profundidad'], 'La pareja cambia según el problema'),
 40: (['Acción', 'Salida', 'Entrada'], 'El orden correcto también necesita sitio'),
 41: (['Salida', 'Contacto', 'Retorno'], 'Dos diagonales con el mismo avance lateral'),
 42: (['Estación A', 'Estación B', 'Conjunto'], 'Una señal común con respuestas distintas'),
 43: (['Centro', 'Lateral', 'Pausa'], 'Una decisión por vuelta'),
 44: (['Pase corto', 'Cambio de lado', 'Comparación'], 'Misma meta y distinto número de pruebas'),
 45: (['Salida', 'Primer turno', 'Segundo turno'], 'Conservar el enlace al avanzar'),
 46: (['Dos recorridos', 'Pausa de B', 'Nuevo pase'], 'Una salida sin depender de B'),
 47: (['Sol', 'Luna', 'Mínimos'], 'Dos cierres posibles y un solo turno'),
 48: (['Dentro', 'En la línea', 'Fuera'], 'La marca central decide el punto'),
 49: (['Ronda 1', 'Ronda 2', 'Ronda 3'], 'Seis cruces sin repetir rivales'),
 50: (['Croquis', 'Corrección', 'Turnos'], 'Organizar el salón y mantener libre el paso'),
 51: (['Reservas', 'Disponibles', 'Reparto'], 'De veintiocho minutos a tres juegos'),
 52: (['Situación', 'Dificultad', 'Solución'], 'La jugada se explica con puestos ficticios'),
 53: (['Inicio', 'Versión A', 'Versión B'], 'Dos reglas para el mismo turno'),
 54: (['Logros', 'Decisiones', 'Ajuste'], 'Resultados y oportunidades en dos rondas')}
