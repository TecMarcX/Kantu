"""Cuarenta y ocho estudios originales de creación visual para tercero de secundaria."""
from math import sin, cos, pi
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


def poligono(d, puntos, color, borde='none', grosor=0):
    vertices = ' L'.join(f'{x:.2f} {y:.2f}' for x, y in puntos)
    d.path('M' + vertices + ' Z', color, borde, grosor)


def flor(d, x, y, ancho):
    for i in range(5):
        a = 2 * pi * i / 5
        d.dot(x + .56 * ancho * sin(a), y - .56 * ancho * cos(a), .43 * ancho, terracota)
    d.dot(x, y, .31 * ancho, oro)


def ojo(d, x, y):
    d.path(f'M{x-15} {y} q15 -18 30 0 q-15 18 -30 0 Z', blanco, tinta, 2)
    d.dot(x, y, 5, tinta)


def mesa(d, x, y, ancho=134):
    d.box(x-ancho/2, y, ancho, 10, madera, 3)
    for lado in [-1, 1]:
        d.box(x + lado*(ancho/2-12)-4, y+9, 8, 37, madera, 2)


def caja(d, x, y, abierta=False, carta=False):
    d.box(x-40, y-17, 80, 45, ocre, 3, madera, 2)
    d.box(x-9, y-17, 18, 44, arena, 0)
    if abierta:
        d.path(f'M{x-40} {y-17} l-24 -18 h25 l17 18 M{x+40} {y-17} l24 -18 h-25 l-17 18', arena, madera, 2)
        if carta:
            d.box(x-22, y-43, 44, 25, terracota, 2)
            d.path(f'M{x-20} {y-40} l20 12 l20 -12', 'none', blanco, 2)
    else:
        d.box(x-42, y-22, 84, 10, arena, 2, madera, 2)


def libro(d, x, y, ancho=54, color=blanco):
    for lado in (-1, 1):
        d.path(f'M{x} {y-13} q{lado*22} -15 {lado*ancho} -8 v46 q{-lado*26} -6 {-lado*ancho} 6 Z', color, tinta, 2)
        for v in [2, 10, 18]:
            d.path(f'M{x+lado*8} {y+v} q{lado*13} -7 {lado*(ancho-16)} -5', 'none', linea, 2)


def puente(d, x, y, ancho=106):
    d.path(f'M{x-ancho/2} {y} q{ancho/2} -42 {ancho} 0 v16 q{-ancho/2} -42 {-ancho} 0 Z', madera, terracota, 1)
    for i in range(5):
        d.line(x-ancho/2 + i*ancho/4, y-5-21*(i*(4-i))/4, x-ancho/2+i*ancho/4, y-17-21*(i*(4-i))/4, madera, 3)
    d.path(f'M{x-ancho/2} {y-16} q{ancho/2} -42 {ancho} 0', 'none', madera, 3)


def arbol(d, x, y, tamano=18):
    d.line(x, y, x, y-1.6*tamano, madera, 6)
    d.oval(x, y-2*tamano, tamano, 1.27*tamano, selva)


def marca(d, x, y, si=True):
    d.dot(x, y, 12, selva if si else terracota)
    if si:
        d.path(f'M{x-6} {y} l4 5 l8 -10', 'none', blanco, 3)
    else:
        d.path(f'M{x-4} {y-4} l8 8 M{x+4} {y-4} l-8 8', 'none', blanco, 3)


def referencias(d, n, i):
    if n == 1:
        d.box(24, 20, 152, 142, papel, 7, madera, 6)
        for j in range(2):
            y = 56 + 68*j
            if i != j and i < 2:
                d.box(31, y-28, 138, 55, claro, 4)
                continue
            for k in range(3):
                x = 54 + 45*k
                d.box(x-16, y-20, 32, 41, blanco, 2, linea, 2)
                if j or k < 2:
                    d.star(x, y, 13, oro if not j else terracota)
                else:
                    d.path(f'M{x-9} {y+11} l7 -20 l9 20', 'none', gris, 2)
        d.line(24, 90, 176, 90, madera, 5)
    elif n == 2:
        d.box(16, 31, 168, 112, arena, 0, madera, 2)
        flor(d, 100, 86, 42)
        if i:
            ancho = 56 if i == 1 else 42
            for x in [16, 184-ancho]:
                d.box(x, 31, ancho, 112, oscuro, 0)
                for y in range(40, 139, 14):
                    d.line(x+3, y, x+ancho-3, y, verde, 4)
        texto(d, 100, 171, ('12 cm', '4 cm', '6 cm')[i], 150, marino, 21)
    elif n == 3:
        if i == 0:
            d.box(13, 32, 174, 100, cielo, 12, tinta, 9)
            d.box(20, 104, 160, 21, linea, 0)
            d.line(127, 63, 127, 116, tinta, 4)
            d.box(93, 51, 68, 24, azul, 5)
            texto(d, 127, 68, 'Andén', 58, blanco, 16)
            d.box(34, 92, 35, 66, oscuro, 8)
        elif i == 1:
            d.box(12, 53, 176, 76, azul, 13)
            for x in [22, 63, 104, 145]:
                d.box(x, 62, 32, 37, cielo, 6)
            for x in [45, 155]:
                d.dot(x, 132, 13, tinta)
            d.box(70, 83, 20, 15, oro, 2)
        if i != 1:
            x, y, ancho = (71, 112, 49) if not i else (53, 58, 94)
            d.box(x+ancho*.32, y-12, ancho*.36, 16, blanco, 4, madera, 4)
            d.box(x, y, ancho, ancho*.8, oro, 6, madera, 2)
            for k in [.2, .8]:
                d.box(x+ancho*k-3, y, 6, ancho*.8, madera, 0)
    elif n == 4:
        for k, motivo in enumerate(([0, 1, 2], [2, 3, 4], [0, 1, 2, 3, 4, 5])[i]):
            x = 40 + 60*(k % 3)
            y = (54 + (k//3)*78) if i == 2 else 93
            d.box(x-27, y-31, 54, 62, cielo if motivo != 2 else arena, 6)
            if motivo == 0:
                puente(d, x, y+15, 43)
            elif motivo == 1:
                arbol(d, x, y+23, 14)
            elif motivo == 2:
                for a, b in [(-10, 3), (9, 3), (0, -5)]:
                    d.dot(x+a, y+b, 11, blanco)
            elif motivo == 3:
                d.box(x-14, y-8, 28, 27, ocre, 1)
                poligono(d, [(x-20,y-7),(x,y-22),(x+20,y-7)], terracota)
            elif motivo == 4:
                d.path(f'M{x-9} {y-27} q32 15 7 29 t7 24', 'none', azul, 8)
            else:
                for j in range(5):
                    d.line(x-21, y+5+5*j, x+14, y-26+5*j, gris, 2)
    elif n == 5:
        if i != 1:
            d.box(57, 47, 86, 87, oro, 6, madera, 2)
        if i:
            d.path('M12 24 H40 V78 H95 M23 157 H73 V103 H116 M187 135 H164 V95 H109', 'none', marino, 6)
            for x, y in [(12,24), (23,157), (187,135)]:
                d.dot(x, y, 7, terracota)
    elif n == 6:
        y = 158-11*(3+2*i)
        d.path(f'M78 26 H122 V40 C122 {y-25} 144 {y-26} 144 {y} C144 {y+16} 122 150 122 158 H78 C78 150 56 {y+16} 56 {y} C56 {y-26} 78 {y-25} 78 40 Z', marino)
        d.line(32, y, 168, y, naranja, 3)
        d.line(43, y+1, 43, 158, gris, 2)
        texto(d, 22, (158+y)/2+5, 3+2*i, 29, madera, 18)
        d.line(35, 159, 159, 159, linea, 2)


def superficies(d, n, i):
    if n == 7:
        d.box(21, 28, 158, 124, arena if not i else papel, 6, madera, 2)
        for j in range(5):
            y = 44 + 23*j
            d.path(f'M36 {y} q30 18 62 0 t63 0', 'none', madera if not i else azul, 5)
            if i == 2:
                for k in range(13):
                    x = 38+k*10
                    h = y + 9*sin((x-36)*pi/62)
                    d.line(x-3, h+4, x+3, h-4, marino, 2)
        if i == 1:
            d.path('M40 108 l90 -45 l12 23 l-90 45 l-17 -5 Z', azul, marino, 3)
            d.arrow(70, 63, 109, 44, verde, 3)
    elif n == 8:
        d.box(21, 15, 158, 150, papel if i==2 else oscuro, 7)
        d.dot(100, 90, 64, terracota if i==2 else papel)
        d.dot(100, 90, 36, papel if i==2 else oscuro)
        if i:
            d.line(32, 90, 168, 90, papel if i==2 else oscuro, 14)
        else:
            d.path('M86 89 h28 M100 75 v28', 'none', blanco, 4)
    elif n == 9:
        if not i:
            d.box(20, 121, 160, 11, madera, 2)
            poligono(d, [(35,121),(74,57),(100,89),(124,69),(168,121)], ocre)
        elif i == 1:
            d.box(19, 117, 162, 11, madera, 2)
            d.box(66, 97, 68, 20, ocre, 2)
            d.path('M21 112 H55 L66 91 H134 L145 112 H179', 'none', azul, 4)
            for x in [49, 151]:
                d.arrow(x, 45, x, 98, gris, 4)
        else:
            d.box(24, 28, 152, 127, claro, 7)
            for v, color in [(8, linea), (0, blanco)]:
                poligono(d, [(38+v,130+v),(80+v,66+v),(105+v,96+v),(128+v,77+v),(152+v,130+v)], color)
            d.arrow(31, 26, 63, 48, ocre, 4)
    elif n == 10:
        d.box(15, 28, 170, 126, azul if i else arena, 8)
        for x, y in [(32, 65), (91, 104), (42, 125)]:
            d.path(f'M{x} {y} q33 -29 65 -2', 'none', blanco, 5)
            if i == 2:
                d.dot(x+52, y-6, 4, tinta)
                d.path(f'M{x} {y} l-10 -8 v16 Z', agua, agua, 1)
    elif n == 11:
        for j in range(9):
            d.dot(32+17*j, 90, 7.5, naranja if j==4*i else azul)
        d.arrow(32+68*i, 37, 32+68*i, 73, madera, 3)
    elif n == 12:
        for j, h in enumerate([74, 119, 90, 68]):
            x = 15+42*j
            d.box(x, 145-h, 40, h, '#b7cbd7' if i else marino, 2)
            for k in range(2):
                d.box(x+8+14*k, 158-h, 9, 15, '#e6eef2' if i else arena, 0)
        if i == 2:
            for x in [66, 133]:
                d.dot(x, 131, 24, 'none', tinta, 4)
            d.path('M66 131 L89 98 L100 131 Z M89 98 L123 98 L100 131 M133 131 L119 87 H130 M80 94 H92', 'none', tinta, 4)


def ideas(d, n, i):
    if n == 13:
        if i == 0:
            libro(d, 100, 76, 68)
        else:
            d.path('M20 88 L100 43 L180 88', 'none', madera, 12)
            if i == 2:
                d.path('M18 75 L100 30 L182 75 M18 68 L100 23 L182 68 M100 25 V42', 'none', marino, 3)
            else:
                for x in [39, 161]:
                    d.line(x, 83, x, 146, gris, 6)
            d.box(58, 118, 84, 12, selva, 4)
            for x in [70, 130]:
                d.line(x, 128, x, 149, selva, 5)
    elif n == 14:
        d.line(17, 151, 183, 151, gris, 2)
        if i != 1:
            d.box(29, 90, 45, 60, madera, 3)
            d.dot(63, 126, 3, oro)
        if i:
            x = 135 if i==2 else 100
            poligono(d, [(x-42,30),(x+42,30),(x+28,150),(x-28,150)], agua, marino, 3)
            d.line(x-43, 31, x+43, 31, marino, 7)
        if i < 2:
            texto(d, 134 if not i else 100, 98, '4 cm' if not i else '8 cm', 59, tinta, 21)
    elif n == 15:
        mesa(d, 100, 110)
        if i:
            d.box(87, 33, 77, 66, oscuro, 4, madera, 4)
            for x,y,h in [(99,53,40),(101,69,21),(126,69,9),(109,84,13)]:
                d.line(x,y,x+h,y,menta,3)
        if i == 2:
            d.box(36, 98, 55, 12, rojo, 6)
            d.dot(47, 104, 9, rosa, terracota, 2)
            d.path('M78 146 H120 l25 -12 h-40 Z', arena, madera, 2)
    elif n == 16:
        if i != 1:
            libro(d, 91, 90, 67, papel)
            d.path('M48 84 q15 -26 31 -4 q-21 30 -31 4 M52 80 l18 8', 'none', azul, 2)
        if i:
            x = 99 if i==1 else 142
            d.path(f'M{x-18} 132 Q{x-53} 66 {x+27} 29 Q{x+31} 97 {x-18} 132 Z', verde, selva, 2)
            d.line(x-28, 149, x-18, 130, madera, 3)
            d.line(x-18, 131, x+17, 53, blanco, 3)
            for j in range(4):
                d.line(x-18+8*j, 121-17*j, x-29+8*j, 101-17*j, menta, 2)
        if i == 2:
            d.path('M23 52 q4 -46 60 -19 l10 19 l-28 -3 Z', ocre, madera, 2)
    elif n == 17:
        d.box(19, 18, 162, 145, claro if not i else tinta, 5)
        d.path('M53 22 H147 Q132 34 143 55 L122 78 H135 L130 85 L136 89 L130 95 H137 Q126 114 147 124 Q163 140 145 159 H55 Q37 140 53 124 Q74 114 63 95 H70 L64 89 L70 85 L65 78 H78 L57 55 Q68 34 53 22 Z', azul if not i else blanco)
        if i == 1:
            for x in [43,157]:
                d.dot(x, 56, 4, blanco)
    elif n == 18:
        d.path('M42 144 V78 C42 5 158 5 158 78 V144', 'none', ocre, 18)
        d.line(17, 149, 183, 149, madera, 2)
        if i:
            for j in range(6):
                x=(40+40*(j%4) if i==1 else 116+9*j)
                y=(101+23*(j//4) if i==1 else 122-4*j)
                d.path(f'M{x} {y-16} v18 h18 v13 M{x} {y} v15', 'none', marino, 4)


def espacio(d, n, i):
    if n == 19:
        d.box(21, 35, 158, 113, papel, 5, ocre, 3)
        d.box(23, 37, 76, 109, cielo if i != 1 else menta, 0)
        d.box(101, 37, 76, 109, cielo if i != 2 else arena, 0)
        d.line(100, 40, 100, 142, gris, 2)
        d.dot(100, 93, 17, terracota)
        if i == 1:
            libro(d, 57, 73, 27)
            d.arrow(89, 114, 47, 114, selva, 3)
        elif i == 2:
            poligono(d, [(115,82),(140,45),(172,82)], verde)
            d.arrow(111, 114, 157, 114, madera, 3)
    elif n == 20:
        colores = [madera, ocre, verde, selva]
        for j, tono in enumerate(colores):
            x = 20 + 8*j
            if i == 0:
                d.box(x, 29+15*j, 160-32*j, 125-30*j, tono, 3)
            else:
                y = 137 - 23*j - (18*j if i==2 else 0)
                d.box(x, y, 160-32*j, 21, tono, 2)
                if i == 2 and j:
                    d.line(x + 20, y+23, x+20, y+35, linea, 2)
    elif n == 21:
        for j in range(3):
            x = 17 + j*56
            d.box(x, 28, 54, 128, cielo, 2)
            y = 95 if i==0 and j==1 else 119
            d.box(x, y, 54, 156-y, azul, 1)
            altura = 45 if j==1 and i==2 else 18
            d.path(f'M{x} {y} q27 {-altura*2} 54 0 Z', selva, verde, 1)
            if i == 1:
                d.dot(x+1, y, 5, naranja)
                d.dot(x+53, y, 5, naranja)
    elif n == 22:
        d.box(32, 25, 136, 134, papel, 2, madera, 3)
        if i:
            d.box(62, 65, 76, 70, blanco, 2, madera, 2)
            for j in range(5):
                d.box(55+18*j, 54, 18, 23, terracota if j%2==0 else arena, 3)
            for j in range(4):
                d.dot(76 + j*16, 109, 8, naranja)
            d.box(53, 117, 94, 24, madera, 2)
            if i == 1:
                for x in [33,130]:
                    d.box(x, 26, 37, 132, arena, 0, ocre, 2)
                d.arrow(84, 16, 35, 16, gris, 3)
                d.arrow(116, 16, 165, 16, gris, 3)
        else:
            d.dot(100, 98, 39, naranja)
            d.oval(117, 50, 17, 7, verde)
            d.line(100, 27, 100, 158, madera, 3)
    elif n == 23:
        x = 100 if not i else 30
        d.box(20, 19, 160, 105, cielo, 4)
        d.line(x, 151, 100, 39, terracota if i==1 else selva, 3)
        d.box(20, 79, 62 if i!=2 else 33, 11, madera, 2)
        d.box(118, 79, 62, 11, madera, 2)
        d.dot(100, 39, 16, blanco, azul, 3)
        d.path('M100 30 V39 H110', 'none', azul, 2)
        ojo(d, x, 151)
        marca(d, 163, 149, i!=1)
    elif n == 24:
        d.box(90, 24, 19, 140, madera, 4)
        for j in range(4):
            y = 28 + 35*j
            if i == 0 and j == 3:
                continue
            d.line(21, y, 179, y, madera, 5)
            for k in range(6):
                x = 26 + 25*k + 21*(k//3)
                if j==3 and i==1:
                    d.dot(x, y, 9, blanco, gris, 2)
                else:
                    d.oval(x, y-2, 10, 13, verde if (j+k)%2 else selva)


def camara(d, n, i):
    if n == 25:
        d.line(17, 150, 184, 150, linea, 3)
        d.box(117, 37, 46, 112, ocre, 2, madera, 3)
        d.dot(148, 98, 4, madera)
        y = [25, 93, 143][i]
        ojo(d, 38, y)
        d.arrow(58, y, 112, 93, azul, 4)
    elif n == 26:
        definido = i != 0
        d.box(106, 30, 73, 59, arena, 5, madera if definido else arena, 4)
        if definido:
            d.line(106, 47, 179, 47, madera, 3)
            d.box(138, 43, 10, 17, terracota, 1)
        else:
            d.box(111, 44, 62, 8, '#edc988', 3)
        color = ocre if i != 1 else '#f3dbab'
        d.dot(45, 120, 20, 'none', color, 11)
        d.line(65, 120, 141, 120, color, 12)
        if i != 1:
            d.path('M117 120 v15 M136 120 v19', 'none', ocre, 9)
        if i == 2:
            for x, y in [(22,26), (177,153)]:
                a = 1 if x == 22 else -1
                d.path(f'M{x} {y+20*a} V{y} h{20*a}', 'none', tinta, 3)
    elif n == 27:
        d.box(12, 19, 176, 142, arena, 9)
        d.box(12, 126, 176, 35, agua, 6)
        d.path('M29 117 Q124 139 143 41 Q162 135 54 137 Z', tinta)
        if i:
            x = 137 if i==1 else 169
            d.box(x-7, 45, 14, 96, tinta, 2)
        if i == 2:
            d.line(147, 39, 161, 39, terracota, 3)
    elif n == 28:
        d.box(19, 42, 162, 97, papel, 5, madera, 3)
        if i!=1:
            for j in range(8):
                d.box(27+j%4*20, 57+37*(j//4), 15, 27, (azul,verde,ocre,terracota)[j%4], 2)
        if i:
            d.box(110 if i==2 else 25, 50, 62 if i==2 else 148, 80, 'none', 1, terracota, 3)
    elif n == 29:
        d.path('M98 154 Q98 121 100 92', 'none', selva, 6)
        d.oval(123, 125, 21, 8, verde)
        if i == 2:
            flor(d, 100, 79, 54)
        else:
            d.oval(91, 71, 16, 41, terracota)
            d.oval(109, 71, 16, 41, rojo)
            if i:
                for x in [62,138]:
                    d.oval(x, 87, 27, 16, terracota)
            d.dot(100, 95, 10, oro)
    elif n == 30:
        if i==2:
            d.box(61, 15, 80, 132, cielo, 4)
            d.path('M102 141 Q93 111 100 49', 'none', madera, 9)
            for a in [-1,1]:
                d.path(f'M100 49 q{a*19} -40 {a*36} -6 q{-a*11} -5 {-a*36} 6 M100 49 q{a*22} -1 {a*32} 30 Z', verde, selva, 3)
            texto(d, 100, 170, '31 cm', 132, tinta, 20)
        else:
            for j in range(3):
                x = 17 + j*55
                y = (56 if not i else [105, 65, 29][j])
                d.box(x, y, 49, 48, cielo, 3, azul, 2)
                texto(d, x+24, y+30, '12', 40, marino, 19)
            if i:
                d.line(43, 108, 99, 108, terracota, 6)
                d.line(99, 71, 154, 71, terracota, 9)
                texto(d, 142, 114, '2 cm', 65, terracota, 16)
                texto(d, 56, 73, '3 cm', 61, terracota, 16)
            else:
                texto(d, 100, 145, '3 tiras de 12 cm', 162, tinta, 20)


def montaje(d, n, i):
    if n == 31:
        if i != 1:
            mesa(d, 100, 109)
        if i:
            caja(d, 100, 81 if i==2 else 84, i==2)
            if i == 2:
                d.box(83, 34, 37, 29, cielo, 2, marino, 2)
                d.star(101, 48, 11, terracota)
        if i == 1:
            d.arrow(34, 142, 162, 142, verde, 4)
    elif n == 32:
        if i < 2:
            corte = [8, 6][i]
            d.box(20, 55, 160, 51, claro, 4)
            d.box(20+16*corte, 55, 160-16*corte, 51, azul if not i else verde, 3)
            texto(d, 20+16*corte, 43, f'{corte} s', 62, tinta, 19)
            texto(d, 84 if not i else 68, 87, 'Aula' if not i else 'Interior', 88, tinta, 19)
        else:
            for j, corte in enumerate([8,6]):
                d.box(20, 38+40*j, 160, 30, claro, 3)
                d.box(20+16*corte, 38+40*j, 160-16*corte, 30, azul if not j else verde, 3)
            d.box(116, 33, 32, 81, 'none', 1, terracota, 3)
            texto(d, 132, 146, '2 s', 91, terracota, 21)
    elif n == 33:
        if i == 0:
            arbol(d, 39, 136, 28)
        x = 74 if not i else 18
        d.box(x, 23, 181-x, 130, cielo, 3, marino, 2)
        puente(d, (x+181)/2, 131, 153-x)
        if i:
            d.path('M21 55 L74 75 L91 58', 'none', madera, 5)
            for x,y in [(52,49),(73,56),(89,72),(61,88)]:
                d.oval(x,y,10,6,verde)
            if i==2:
                d.arrow(100, 38, 35, 38, selva, 3)
    elif n == 34:
        if i != 1:
            caja(d, 100, 94, i==2, i==2)
        else:
            d.box(54, 53, 92, 56, terracota, 5)
            d.path('M55 55 l45 29 l45 -29', 'none', blanco, 4)
        ojo(d, 100, 147)
    elif n == 35:
        if i==0:
            d.dot(100, 83, 52, arena, madera, 3)
            for x in [81,119]:
                d.dot(x, 74, 5, tinta)
            d.line(86, 108, 114, 108, tinta, 4)
        else:
            mesa(d, 116, 96, 100)
            if i == 1:
                d.path('M28 58 V141 M28 113 H64 V141', 'none', marino, 7)
    elif n == 36:
        if i!=2:
            d.dot(100, 53, 39, blanco, azul, 3)
            a = (2 if i == 0 else 5)*pi/6
            d.line(100, 53, 100+20*sin(a), 53-20*cos(a), terracota, 5)
            d.line(100, 53, 100, 22, tinta, 4)
            d.dot(100, 53, 4, tinta)
            d.box(42, 108, 116, 50, papel, 3, madera, 2)
            if i:
                for y in [119,130,141,151]:
                    d.line(54, y, 144, y, marino, 2)
        else:
            for j, tono in enumerate([azul, selva]):
                d.box(16+84*j, 51, 83, 42, tono, 4)
                texto(d, 58+84*j, 79, '4 s', 77, blanco, 20)
            texto(d, 100, 127, '8 segundos', 165, tinta, 20)


def produccion(d, n, i):
    if n == 37:
        if not i:
            libro(d, 81, 75, 51, papel)
            d.box(151, 39, 20, 92, oro, 3)
        elif i == 1:
            d.box(72, 26, 52, 133, oro, 5)
            d.star(98, 62, 17, terracota)
            d.path('M101 74 L163 31 L174 47 L110 85 L92 90 Z', azul, marino, 2)
        else:
            d.box(48, 52, 108, 107, azul, 5, marino, 2)
            d.box(73, 23, 25, 38, oro, 2)
            d.star(85, 36, 9, terracota)
            d.line(61, 58, 61, 152, blanco, 2)
    elif n == 38:
        d.box(20, 20, 160, 142, papel, 8, ocre, 2)
        cantidad = 3**i
        for j in range(cantidad):
            x = 100 if not i else 49+51*(j%3)
            y = 91 if i<2 else 46+45*(j//3)
            d.star(x, y, 20, oro)
            d.dot(x, y, 5, [terracota,marino,selva][(j+j//3)%3])
    elif n == 39:
        x = 100 if i != 2 else 164
        d.box(16, 13, 168, 45, agua, 6)
        d.path('M70 35 H130 L118 49 H82 Z', azul)
        d.line(x, 143, 100, 49, selva if i==2 else terracota, 4)
        d.box(93, 81, 14, 29, madera, 4)
        ojo(d, x, 155)
        if i == 1:
            d.arrow(105, 138, 165, 86, gris, 4)
        if i == 2:
            d.arrow(71, 154, 128, 154, gris, 3)
    elif n == 40:
        for j, (inicio, duracion, tono) in enumerate([(0,8,azul), (6,6,selva)]):
            y = 35 + 44*j
            x = 16 + 14*inicio
            d.box(x, y, 14*duracion, 37, tono if j==i or i==2 else claro, 3)
            texto(d, x+7*duracion, y+25, f'{duracion} s', 65, blanco if j==i or i==2 else gris, 19)
        if i==2:
            d.box(100, 29, 28, 93, 'none', 1, terracota, 3)
        texto(d, 100, 151, ['0 a 8 s','6 a 12 s','2 s en común'][i], 180, tinta, 21)
    elif n == 41:
        if i==1:
            for j, valor in enumerate([12,1,1,2]):
                x=31+46*j
                d.box(x-20, 60, 40, 47, terracota if valor==1 else azul, 5)
                texto(d, x, 90, valor, 32, blanco, 20)
            d.path('M67 116 v11 h66 v-11', 'none', terracota, 3)
        else:
            d.dot(100, 89, 64, 'none', linea, 2)
            for k in range(12):
                d.dot(100+64*sin(k*pi/6), 89-64*cos(k*pi/6), 8, terracota if k==0 else azul)
            texto(d, 100, 97, '12' if not i else '2 s', 74, tinta, 24)
    elif n == 42:
        caja(d, 100, 77, i==0)
        texto(d, 79, 145, ['5 s', '3 s', '4 s'][i], 84, tinta, 22)
        marca(d, 129, 138, i==2)


def muestra(d, n, i):
    if n == 43:
        if i < 2:
            d.path('M100 144 V61 M100 110 L56 69 M100 90 L138 53', 'none', madera, 9)
            d.oval(49, 60, 23, 13, verde)
            d.oval(146, 47, 21, 13, selva)
            d.oval(97, 44, 13, 20, selva if i else menta)
            if not i:
                d.arrow(160, 98, 113, 61, marino, 4)
            else:
                d.box(25, 119, 150, 49, azul, 6)
                texto(d, 100, 139, 'Biblioteca', 142, blanco, 18)
                texto(d, 100, 159, 'Viernes 14', 142, blanco, 17)
        else:
            d.box(18, 27, 164, 126, papel, 6, linea, 2)
            for j, valor in enumerate(['3 a 4 p. m.', 'Papel', 'en el taller']):
                texto(d, 100, 64+31*j, valor, 145, marino, 21)
    elif n == 44:
        if i != 2:
            for j,tono in enumerate([arena,menta,cielo,lila]):
                d.box(12+44*j, 48, 44, 82, tono, 0)
            arbol(d, 34, 103, 12)
            d.dot(78, 82, 14, naranja)
            puente(d, 122, 102, 40)
            d.star(166, 87, 19, violeta)
            if i==1:
                d.box(100, 48, 44, 82, 'none', 1, terracota, 4)
        else:
            d.box(20, 25, 160, 130, cielo, 4)
            puente(d, 100, 102, 138)
    elif n == 45:
        color = azul if i==0 else ocre
        for lado in [-1, 1]:
            x = 100 + lado*60
            d.path(f'M100 151 V97 L{x} 43', 'none', color, 6 if i==0 else 14)
            d.dot(x, 43, 13, selva if lado==1 else marino)
            if i:
                for j in range(1,6):
                    x = 100 + lado*j*9
                    y = 97 - j*8
                    d.line(x-4*lado, y-5, x+4*lado, y+5, madera, 2)
        if i:
            for j in range(4):
                d.line(94, 108+11*j, 106, 108+11*j, madera, 2)
        if i==2:
            d.line(53, 24, 147, 24, verde, 3)
            d.dot(100, 96, 9, blanco, selva, 3)
    elif n == 46:
        for k, nombre in enumerate(['Dibujo','Relieve','Proyección']):
            y=26+50*k
            letra = (k-i)%3
            d.box(23, y, 154, 41, claro, 6)
            d.dot(46, y+20, 16, [azul,selva,terracota][letra])
            texto(d, 46, y+27, 'ABC'[letra], 23, blanco, 18)
            texto(d, 118, y+26, nombre, 102, marino, 18)
    elif n == 47:
        d.box(26, 21, 148, 102, cielo, 5, marino, 3)
        poligono(d, [(87,66),(113,66),(147,119),(53,119)], blanco)
        for x in [32,139]:
            d.box(x, 45, 28, 45, ocre, 1)
        if i==0:
            ojo(d, 100, 148)
        elif i==1:
            d.dot(101, 97, 22, 'none', terracota, 3)
            d.arrow(146, 151, 120, 118, madera, 3)
        else:
            d.path('M39 91 H161 V147 H91 l-19 14 V147 H39 Z', blanco, azul, 3)
            for x in [78,100,122]:
                d.dot(x, 120, 6, azul)
    elif n == 48:
        separacion = [16,8,8][i]
        total = 144 + 2*separacion
        d.box(100-total/2, 42, total, 84, claro, 1)
        if i != 1:
            for j, tono in enumerate([azul, selva, terracota]):
                x = 100-total/2+j*(48+separacion)
                d.box(x, 49, 48, 70, tono, 2)
                texto(d, x+24, 91, 'ABC'[j], 41, blanco, 21)
        else:
            d.line(20, 84, 180, 84, gris, 3)
            for x in [20,180]:
                d.line(x, 75, x, 93, gris, 3)
        texto(d, 100, 154, '110 cm' if not i else '100 cm', 143, tinta, 22)


def visual9(codigo):
    numero = int(codigo)
    rotulos, pie = titulos[numero]
    ilustrar = (referencias, superficies, ideas, espacio, camara, montaje, produccion, muestra)[(numero-1)//6]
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


titulos = {1: (['Preparación', 'Exhibición', 'Conjunto'], 'Un objeto compartido relaciona dos zonas'),
 2: (['Base', 'Prueba', 'Ajuste'], 'El ancho de las bandas modifica la abertura'),
 3: (['Desde el bus', 'Desde el andén', 'Enlace'], 'Una llegada cambia según quién observa'),
 4: (['Registro A', 'Registro B', 'Unión'], 'Dos vistas comparten una zona'),
 5: (['Superficie', 'Recorrido', 'Cruce'], 'Una ruta propia combina aplicaciones y líneas'),
 6: (['Bajo', 'Medio', 'Alto'], 'Tres siluetas conservan el ancho máximo'),
 7: (['Relieve', 'Contacto', 'Registro'], 'Una superficie deja su huella en el papel'),
 8: (['Isla', 'Puentes', 'Estampa'], 'Las uniones de papel también diseñan la huella'),
 9: (['Matriz', 'Presión', 'Luz lateral'], 'Una página sin tinta se lee por su relieve'),
 10: (['Línea', 'Aguada', 'Efecto'], 'La cera deja pasar el color de manera desigual'),
 11: (['Izquierda', 'Centro', 'Derecha'], 'Una excepción viaja entre formas iguales'),
 12: (['Base', 'Velo', 'Frente'], 'El orden de tres capas sitúa la bicicleta'),
 13: (['Libro', 'Techo', 'Fusión'], 'Dos formas se reúnen en una metáfora'),
 14: (['Referencia', 'Exageración', 'Lectura'], 'Una puerta estable permite ver el cambio de escala'),
 15: (['Situación', 'Rastro', 'Inferencia'], 'Dos indicios cambian el sentido de una mesa vacía'),
 16: (['Cuaderno', 'Pluma de papel', 'Arreglo'], 'Tres objetos presentan una voz ficticia'),
 17: (['Centro', 'Lados', 'Alternancia'], 'Una curva sirve a dos formas'),
 18: (['Preparación', 'Encuentro', 'Cierre'], 'Un mismo arco en tres momentos'),
 19: (['Punto común', 'Ala izquierda', 'Ala derecha'], 'Dos accesos independientes a un mapa'),
 20: (['Planta', 'Perfil', 'Comprobación'], 'Un desplazamiento modifica dos pendientes'),
 21: (['Desajuste', 'Corrección', 'Juego'], 'Dos variantes coinciden en los bordes'),
 22: (['Cierre', 'Giro', 'Interior'], 'El detalle exterior encuentra su lugar al abrir'),
 23: (['Centro', 'Costado', 'Ajuste'], 'El mismo reloj desde dos lugares'),
 24: (['Inicio', 'Crecimiento', 'Capacidad'], 'La copa debe admitir la participación prevista'),
 25: (['Picado', 'Frontal', 'Contrapicado'], 'Tres direcciones de observación'),
 26: (['Llave', 'Caja', 'Control'], 'La nitidez puede trasladar la atención'),
 27: (['Perfil', 'Cruce', 'Separación'], 'La curva de la proa necesita espacio claro'),
 28: (['Conjunto', 'Detalle', 'Contexto'], 'Una mesa admite recortes con lecturas distintas'),
 29: (['Inicio', 'Selección', 'Final'], 'La hoja permite justificar un instante intermedio'),
 30: (['Fragmentos', 'Encuentros', 'Montaje'], 'Tres vistas comparten dos juntas'),
 31: (['Mesa', 'Pasillo', 'Entrega'], 'Cada regreso aporta un cambio antes del encuentro'),
 32: (['Imagen', 'Ambiente', 'Anticipación'], 'Las dos bandas no cambian al mismo tiempo'),
 33: (['Plan', 'Campo', 'Lectura'], 'El borde indica que la escena continúa'),
 34: (['Reserva', 'Anticipo', 'Revelación'], 'La posición de la revelación cambia la expectativa'),
 35: (['Plano común', 'Versión A', 'Versión B'], 'Una misma cara admite asociaciones diferentes'),
 36: (['Inicio', 'Final', 'Pantalla'], 'Un corte comprime tres horas en ocho segundos'),
 37: (['P1 · 4 s', 'P2 · 4 s', 'P3 · 4 s'], 'Tres decisiones que vuelven visible el cuidado'),
 38: (['Inicio', 'Desarrollo', 'Cierre'], 'Una estrella pasa del boceto a la obra colectiva'),
 39: (['Alineación', 'Giro', 'Traslado'], 'Girar y trasladarse producen vistas distintas'),
 40: (['Toma A', 'Toma B', 'Cruce'], 'Una transición de dos segundos se cuenta una vez'),
 41: (['Rueda', 'Error', 'Ciclo'], 'La última posición prepara el regreso'),
 42: (['P2-T1', 'P2-T2', 'P2-T3'], 'Tres intentos del mismo plano'),
 43: (['Acción', 'Afiche', 'Agenda'], 'Una misma convocatoria se adapta a dos soportes'),
 44: (['Panorama', 'Marca', 'Detalle'], 'El aviso amplía una parte sin perder el conjunto'),
 45: (['Original', 'Copia', 'Revisión'], 'Un recorrido se traduce a una superficie táctil'),
 46: (['Ronda 1', 'Ronda 2', 'Ronda 3'], 'Tres grupos ocupan lugares distintos en cada ronda'),
 47: (['Observar', 'Sustentar', 'Compartir'], 'La conversación comienza con una mirada propia'),
 48: (['Antes', 'Nuevo lugar', 'Ajuste'], 'Tres paneles se adaptan a otro soporte')}
