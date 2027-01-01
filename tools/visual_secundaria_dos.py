"""Estudios originales para los talleres de creación visual de segundo de secundaria."""
from math import cos, sin, pi

from tecnologia_quinto import (
    SVG, blanco, tinta, azul, rojo, verde, oro, violeta, gris, cielo, agua,
    menta, arena, rosa, lila, madera, oscuro, linea, naranja, texto,
)
from fisica_secundaria_uno import tarjeta


def poligono(d, vertices, color, borde='none', grosor=0):
    puntos = ' L'.join(f'{x:.3f} {y:.3f}' for x, y in vertices)
    d.path('M' + puntos + ' Z', color, borde, grosor)


def barca(d, x, y, escala=1):
    proa = [(-40, -6), (48, -6), (30, 10), (-32, 10)]
    poligono(d, [(x + a * escala, y + b * escala) for a, b in proa], naranja, madera, 2)
    d.line(x - 10 * escala, y - 7 * escala, x - 10 * escala, y - 42 * escala, tinta, 3)
    poligono(d, [(x - 6 * escala, y - 42 * escala), (x + 26 * escala, y - 12 * escala),
                 (x - 6 * escala, y - 12 * escala)], oro, madera, 1.6)


def pajaro(d, x, y, derecha=1, vuelo=False, alza=0):
    d.oval(x, y, 32, 23, verde)
    d.oval(x - derecha * 7, y - 9 - 19 * vuelo, 22, 11 + 15 * vuelo, oscuro)
    centro = x + derecha * (19 - alza * 6)
    nivel = y - 21 - 6 * alza
    d.dot(centro, nivel, 18, verde)
    d.dot(centro + derecha * 6, nivel - 4, 4, blanco)
    d.dot(centro + derecha * 7, nivel - 5 - alza, 2.5, tinta)
    poligono(d, [(centro + derecha * 14, nivel - 3), (centro + derecha * 32, nivel - 15 * alza),
                 (centro + derecha * 14, nivel + 8)], naranja)
    for lado in (-8, 8):
        d.line(x + lado, y + 21, x + lado + 5 * vuelo, y + 30, madera, 3)


def ojo(d, x, y):
    d.path(f'M{x - 24} {y} q24 -33 48 0 q-24 33 -48 0Z', blanco, oscuro, 3)
    d.dot(x + 6, y, 10, azul)
    d.dot(x + 9, y, 5, tinta)


def visual8(codigo):
    n = int(codigo)
    rotulos, pie = titulos[n]
    d = SVG(n % 5)
    d.box(18, 12, 684, 240, blanco, 18)
    trio = (132, 360, 588)
    par = (193, 527)

    def leyendas(lista=None, centros=trio):
        for x, nombre in zip(centros, lista or rotulos):
            texto(d, x, 235, nombre, 640 / len(centros), tinta, 21)

    def ventana(x, color=cielo, ancho=200):
        d.box(x - ancho / 2, 32, ancho, 170, color, 9)

    if n == 1:
        for lado, tono in [(-1, arena), (1, menta)]:
            extremo = 360 + lado * 280
            poligono(d, [(extremo, 24), (360, 82), (extremo, 222)], tono)
            for altura in (24, 222):
                d.line(extremo, altura, 360, 82, madera if lado == -1 else verde, 3)
            for escala in (.35, .6, .86):
                x = 360 + lado * 280 * escala
                d.line(x, 82 - 58 * escala, x, 82 + 140 * escala, gris, 2)
        d.box(304, 70.4, 112, 39.6, lila, 0, gris, 2)
        d.box(319, 83, 17, 27, violeta, 1)
        d.line(54, 82, 666, 82, azul, 2)
        d.dot(360, 82, 6, rojo)
        texto(d, 360, 54, 'Fuga en el horizonte', 260, tinta, 19)
        texto(d, 360, 231, 'Entrada del pasaje', 310)

    elif n == 2:
        def baldosa(i, j):
            divisor = 1 + j / 2
            return 360 + (128 * i - 256) / divisor, 42 + 168 / divisor
        d.line(66, 42, 654, 42, linea, 2)
        for i in range(5):
            d.line(360, 42, *baldosa(i, 4), linea, 2)
        for i in range(4):
            for j in range(4):
                poligono(d, [baldosa(i, j), baldosa(i + 1, j), baldosa(i + 1, j + 1),
                             baldosa(i, j + 1)], (cielo, menta)[(i+j) % 2], azul, 2)
        d.line(*baldosa(0, 0), *baldosa(4, 4), rojo, 3)
        for i in range(1, 4):
            d.dot(*baldosa(i, i), 5, rojo)
        d.dot(360, 42, 5, tinta)
        texto(d, 360, 238, 'Tres cruces en la diagonal y cuatro filas', 630, tinta, 22)

    elif n == 3:
        d.line(45, 103, 675, 103, linea, 2)
        for lado, color in [(-1, cielo), (1, arena)]:
            fuga = 360 + 298 * lado

            def punto(ancho, nivel):
                return 360 + ancho * lado, nivel + (103 - nivel) * ancho / 298
            for h in (47, 216, 85):
                d.line(360, h, fuga, 103, linea, 2)
            d.dot(fuga, 103, 6, rojo)
            poligono(d, [punto(0, 47), punto(137, 47), punto(137, 216),
                         punto(0, 216)], color, oscuro, 3)
            poligono(d, [punto(32, 85), punto(108, 85), punto(108, 154),
                         punto(32, 154)], blanco, azul, 3)
            d.line(*punto(70, 85), *punto(70, 154), azul, 3)
            d.line(*punto(32, 85), fuga, 103, azul, 2)
            texto(d, 360 + 248 * lado, 72, 'Fuga ' + ('A' if lado == -1 else 'B'), 148, tinta, 19)
        texto(d, 360, 240, 'Los dinteles siguen la fuga de su fachada', 590, tinta, 20)

    elif n == 4:
        ojo(d, 60, 113)
        for x, semiancho, alto, distancia, color in [(580, 50, 8, 40, verde), (330, 25, 4, 20, violeta)]:
            for s in (-1, 1):
                d.line(80, 113, x, 113 + s * semiancho, linea, 3)
            d.line(x, 113 - semiancho, x, 113 + semiancho, color, 9)
            texto(d, x + 64, 120, f'{alto} cm', 80, color, 21)
            y = 184 if x == 330 else 224
            d.line(80, y, x, y, color, 2)
            for a in (80, x):
                d.line(a, y - 6, a, y + 6, color, 2)
            tarjeta(d, (80 + x)/2, y, 95, 31, f'{distancia} cm', blanco, color)
        texto(d, 222, 52, 'Vista desde arriba', 310, tinta, 22)

    elif n == 5:
        for i, x in enumerate(par):
            ventana(x, cielo, 300)
            angulo = 12 * pi * i / 180

            def giro(a, b):
                return x + a * cos(angulo) - b * sin(angulo), 160 + a * sin(angulo) + b * cos(angulo)
            poligono(d, [giro(-33, 0), giro(33, 0), giro(33, -85), giro(-33, -85)], arena, madera, 3)
            poligono(d, [giro(-42, -85), giro(0, -116), giro(42, -85)], rojo, madera, 2)
            d.dot(*giro(0, -57), 12, blanco, madera, 3)
            d.line(*giro(-130, 0), *giro(130, 0), verde, 5)
            d.line(*giro(33, -15), *giro(48, -15), tinta, 2)
            d.line(*giro(48, 0), *giro(48, -15), tinta, 2)
        leyendas(['Vista inicial', 'Giro horario de 12°'], par)

    elif n == 6:
        for i, etapa in enumerate(('Llegada', 'Armado', 'Intercambio', 'Cierre')):
            x = 120 + i * 144
            d.box(x - 72, 65, 144, 116, (cielo, menta)[i % 2], 0, linea, 2)
            if i in (1, 2):
                for lado in [-1, 1]:
                    d.line(x + lado * 44, 111, x + lado * 44, 165, madera, 5)
                poligono(d, [(x - 59, 113), (x, 77), (x + 59, 113)], rojo)
                if i == 2:
                    for u in range(3):
                        d.dot(x - 23 + u * 23, 149, 10, (naranja, oro, verde)[u])
            else:
                d.box(x - 32, 120, 64, 38, madera, 4)
                d.line(x - 25, 134, x + 25, 134, arena, 4)
                d.arrow(x - 40, 90, x + 40, 90, azul, 4)
            d.line(x - 47, 162, x + 47, 162, oscuro, 5)
            texto(d, x, 49, '6 cm', 120, tinta, 20)
            texto(d, x, 216, etapa, 132, tinta, 19)
        d.box(624, 65, 48, 116, arena, 0, madera, 2)
        for y in range(75, 169, 18):
            d.line(631, y + 9, 665, y - 4, madera, 2)
        texto(d, 648, 49, '2 cm', 55, madera, 18)
        texto(d, 648, 216, 'Unión', 80, madera, 17)

    elif n == 7:
        for i, x in enumerate(par):
            fondo, pez = ((blanco, azul), (azul, blanco))[i]
            d.box(x - 144, 34, 288, 168, fondo, 4, azul, 4)
            poligono(d, [(x - 105, 74), (x - 46, 118), (x - 105, 162)], pez)
            d.oval(x + 16, 118, 83, 50, pez)
            d.dot(x + 66, 107, 6, fondo)
        leyendas(['Se entinta el pez', 'Se entinta el fondo'], par)

    elif n == 8:
        for i, x in enumerate(trio):
            ventana(x, (cielo, arena, menta)[i])
            sentido = [1, -1, 1][i]
            poligono(d, [(x + sentido * a, 116 + b) for a, b in
                         [(-44, -58), (44, -58), (44, -36), (-17, -36),
                          (-17, -8), (27, -8), (27, 14), (-17, 14), (-17, 60), (-44, 60)]],
                     (azul, madera, azul)[i])
        leyendas()

    elif n == 9:
        for i, x in enumerate(trio):
            ventana(x, '#f2f6fc')
            d.path(f'M{x-68} 140 q17 14 34 0 t34 0 t34 0 t34 0', 'none', azul, 7)
            for nivel in (58, 172):
                d.line(x - 72, nivel, x - 48, nivel, azul, 6)
                d.line(x - 60, nivel - 12, x - 60, nivel + 12, azul, 6)
                if i:
                    a, b = (x - 40, nivel + 10) if i == 1 else (x - 60, nivel)
                    d.line(a - 10, b, a + 10, b, oro, 3)
                    d.line(a, b - 10, a, b + 10, oro, 3)
            if i:
                barca(d, x + (20 if i == 1 else 0), 130 + (10 if i == 1 else 0), 1.15)
        leyendas(['Capa fija', 'Desplazamiento', 'Cruces alineadas'])

    elif n == 10:
        for i, x in enumerate(trio):
            ventana(x, '#f3f6ff')
            for j in range(13):
                a = x - 50 + j % 4 * 40 + (j % 3) * 2
                b = 55 + j // 4 * 35 + j % 2 * 19
                d.line(a, b, a - 18, b + 22, (tinta, azul, '#a4bcdc')[i], 8 - 1.4 * i)
        leyendas()

    elif n == 11:
        d.dot(360, 130, 88, blanco, linea, 2)
        d.dot(360, 130, 8, oscuro)
        for i in range(6):
            angulo = i * pi / 3

            def orientar(a, b):
                return 360 + a * cos(angulo) - b * sin(angulo), 130 + a * sin(angulo) + b * cos(angulo)
            poligono(d, [orientar(20, -7), orientar(83, 9), orientar(45, 25)], azul if i else verde)
            d.dot(*orientar(62, -11), 8, oro)
            texto(d, *orientar(113, 4), f'{i * 60}°', 56, tinta, 19)
        tarjeta(d, 130, 128, 156, 46, '360° ÷ 6', menta)
        tarjeta(d, 588, 128, 150, 46, 'Paso de 60°', arena)

    elif n == 12:
        for j in range(6):
            x = 188 + j * 66
            d.box(x - 27, 54, 54, 174, azul, 1)
            texto(d, x, 43, j+1, 58, tinta, 20)
        for i in range(3):
            y = 69 + i * 52
            d.box(129, y, 446, 40, oro, 1)
            for j in range(6):
                if (i + j) % 2:
                    d.box(161 + j * 66, y - 3, 54, 46, azul, 0)
            texto(d, 78, y + 7, f'Fila {i+1}', 93, tinta, 20)
            texto(d, 635, y + 7, ('1, 3, 5', '2, 4, 6')[i % 2], 105, madera, 20)

    elif n == 13:
        for i, x in enumerate(trio):
            ventana(x, ('#171717', '#f4f4f4', '#bcbcbc')[i])
            for a in ([x] if i < 2 else [x - 35, x + 35]):
                d.box(a - 35, 82, 70, 70, '#858585', 0)
        leyendas()

    elif n == 14:
        for i, x in enumerate(par):
            ventana(x, ('#efa035', '#1c61a8')[i], 300)
            d.dot(x, 119, 55, '#f57b18')
            d.line(x, 71, x + 3, 51, oscuro, 6)
            d.path(f'M{x+3} 58 q17 -30 51 -14 q-11 32 -51 14Z', verde)
        leyendas(['Fondo afín', 'Fondo opuesto'], par)

    elif n == 15:
        for i, x in enumerate(par):
            ventana(x, (cielo, tinta)[i], 300)
            d.dot(x + 55, 69, 20, (oro, blanco)[i])
            if i:
                d.dot(x + 63, 64, 15, tinta)
            poligono(d, [(x-150, 150), (x-97, 54), (x-38, 136),
                         (x-10, 94), (x+30, 128), (x+90, 86), (x+150, 151), (x+150, 192),
                         (x-150, 192)], (madera, '#345b9c')[i])
            d.path(f'M{x-150} 127 q74 26 143 5 q91 -29 157 -4 v73 h-300 Z', ('#b67231', '#132f4c')[i])
            d.path(f'M{x-5} 131 q70 4 31 26 q-67 18 -46 44 h-41 q-11 -32 78 -51 q37 -10 -22 -19Z',
                   ('#ffdf51', '#b9d6eb')[i])
        leyendas(['Día', 'Noche'], par)

    elif n == 16:
        for i, x in enumerate(par):
            for j in range(25):
                a, b = j % 5, j // 5
                color = azul if (a * 3 + b) % 5 < 2 + i else oro
                d.dot(x + 35 * (a-2), 116 + 35 * (b-2), 14, color)
        leyendas(['10 azules y 15 amarillos', '15 azules y 10 amarillos'], par)

    elif n == 17:
        for i, x in enumerate(par):
            ventana(x, '#dedede', 300)
            d.oval(x - 11, 129, 87, 60, '#868686')
            d.dot(x + 48, 92, 45, '#868686')
            d.oval(x + 37, 143, 29, 32, '#eaeaea')
            d.dot(x + 67, 84, 6, '#242424')
            poligono(d, [(x + 90, 82), (x + 124, 94), (x + 90, 100)], '#242424')
            d.path(f'M{x+9} 128 Q{x+2} 72 {x-81} 101 Q{x-96} 156 {x-18} 163 Q{x+5} 151 {x+9} 128Z',
                   ('#868686', '#242424')[i])
        leyendas(['3 y 5 en el grupo medio', '3 oscuro y 5 intermedio'], par)

    elif n == 18:
        for j, x in enumerate(par):
            ventana(x, '#f6f7fa', 305)
            for i, color in enumerate([rojo, verde, violeta]):
                tono = gris if j else color
                y = 65 + i * 52
                paso = (245, 30, 14)[i]
                for a in range(0, 238, paso):
                    d.line(x - 119 + a, y, min(x + 119, x - 119 + a + (238, 15, 1)[i]), y, tono, 6)
                for a in (x - 77, x + 72):
                    if i == 0:
                        d.dot(a, y, 12, blanco, tono, 5)
                    elif i == 1:
                        d.box(a - 12, y - 12, 24, 24, blanco, 1, tono, 5)
                    else:
                        poligono(d, [(a - 14, y + 12), (a, y - 14), (a + 14, y + 12)], blanco, tono, 5)
        leyendas(['Original en color', 'Copia en gris'], par)

    elif n == 19:
        for i, x in enumerate(par):
            ventana(x, arena, 300)
            d.box(x - 91, 44, 221, 77, cielo, 1, madera, 4)
            d.line(x+18, 44, x+18, 120, madera, 3)
            d.line(x-100, 121, x+140, 121, madera, 6)
            d.box(x - 120, 174, 213, 15, naranja, 6, madera, 2)
            for j in range(4):
                a, y = x - 89 + j * 49 + i * 36, 175 - 58 * i
                d.line(a, y-17, a, y-46, verde, 3)
                d.oval(a - 8, y - 36, 10, 5, verde)
                d.oval(a + 10, y - 44, 11, 7, verde)
                poligono(d, [(a-19, y-28), (a+19, y-28), (a+14, y), (a-14, y)], azul)
                if j == 1:
                    d.line(a-10, y-5, a+10, y-22, blanco, 5)
        leyendas(['En la bandeja', 'Junto a la ventana'], par)

    elif n == 20:
        for i, (x, ancho) in enumerate([(60, 5), (210, 12), (535, 5)]):
            centro = x + ancho * 12.5
            ventana(centro, cielo, ancho * 25)
            d.line(x + 11, 160, x + ancho*25 - 11, 160, madera, 7)
            pajaro(d, centro, 101 + 29 * (i == 1), 1, i != 1)
            if i == 0:
                d.arrow(x+14, 45, x+30, 76, azul, 3)
            if i == 2:
                d.arrow(x+80, 149, x+112, 120, azul, 3)
            texto(d, centro, 235, f'{ancho} cm', ancho*25, tinta, 21)
        for x in (197.5, 522.5):
            texto(d, x, 235, '1 cm', 48, gris, 18)

    elif n == 21:
        d.box(49, 24, 622, 215, cielo, 7)
        d.line(82, 213, 635, 213, madera, 7)
        pajaro(d, 180, 183)
        pajaro(d, 525, 183, -1)
        for x, y, ancho, frase, a in [(226, 66, 280, '¿Ya llegó el mapa?', 219), (491, 101, 182, 'Aquí está', 472)]:
            d.oval(x, y, ancho/2, 32, blanco)
            poligono(d, [(x - 27, y + 22), (x + 14, y + 22), (a, 146 if x == 226 else 150)], blanco)
            texto(d, x, y+7, frase, ancho - 28, tinta, 22)
        d.box(309, 160, 99, 48, arena, 3, madera, 2)
        d.path('M319 197 Q320 169 351 183 T395 170', 'none', azul, 4)
        d.dot(319, 197, 4, rojo)
        d.dot(395, 170, 4, rojo)

    elif n == 22:
        d.box(60, 40, 600, 143, arena, 0, madera, 2)
        d.line(360, 29, 360, 195, madera, 3)
        for x in [80, 400]:
            d.box(x, 40, 240, 143, blanco, 0, gris, 2)
            for i in range(6):
                d.line(x + 22, 64 + i * 18, x + (144 if i in (2, 5) else 210), 64 + i * 18, azul, 6)
        for x, v in [(69, '1'), (200, '12'), (340, '2'), (380, '2'), (520, '12'), (650, '1')]:
            texto(d, x, 217, v, 38, tinta, 20)
        texto(d, 360, 242, 'Anchos en centímetros', 460, tinta, 18)

    elif n == 23:
        for i, y in enumerate([49, 150]):
            x = 70
            for j, letra in enumerate('VALLE'):
                d.box(x, y, 55, 70, cielo, 4)
                texto(d, x+27.5, y+55, letra, 53, tinta, 57)
                if j < 4:
                    ancho = 9 if i and not j else 18
                    d.line(x + 56, y - 5, x + 54 + ancho, y - 5, rojo, 4)
                    x += 55 + ancho
            tarjeta(d, 559, y+35, 200, 53, '3 + 6 + 6 + 6 mm' if i else '4 × 6 mm', arena)

    elif n == 24:
        for i in range(6):
            x = 48 + 104 * i
            d.box(x, 40, 104, 145, (cielo, '#e7f6ff')[i % 2], 0)
            d.box(x, 143, 104, 42, (azul, '#397cc3')[i % 2], 0)
            poligono(d, [(x, 101), (x+57, 64+10*(i%3)), (x+104, 101)], verde)
            barca(d, x + 41 + 3*i, 140, .83)
            if i == 2:
                d.box(x + 8.67, 50, 86.66, 32, blanco, 3)
                texto(d, x+52, 73, 'Laguna', 78, tinta, 18)
            if i:
                for y in range(34, 193, 13):
                    d.line(x, y, x, y + 5, madera, 2.5)
        for i in range(7):
            texto(d, 48+104*i, 216, 6*i, 49, tinta, 20)
        texto(d, 360, 242, 'Medidas en centímetros', 320, tinta, 18)

    elif n == 25:
        ojo(d, 58, 121)
        for s in (-1, 1):
            d.line(82, 121, 442, 121+s*36, linea, 2.4)
        for x, mitad, lado, distancia, medida, color in [(322, 24, -1, 30, 6, verde), (442, 36, 1, 45, 9, azul)]:
            d.line(x, 121-mitad, x, 121+mitad, color, 8)
            texto(d, x, 121-mitad-18, f'{medida} cm', 105, color, 19)
            y = 181 if lado == -1 else 220
            d.line(82, y, x, y, color, 2)
            tarjeta(d, (82+x)/2, y, 88, 36, f'{distancia} cm', blanco, color)
        for s, color in [(1, verde), (0, azul)]:
            d.path(f'M587 57 A64 64 0 0 {s} 587 185Z', color)
        texto(d, 587, 229, 'Vista frontal', 196, tinta, 19)

    elif n == 26:
        for i, x in enumerate(trio):
            ventana(x, (cielo, '#e8edf1', '#d3dce5')[i])
            if i != 2:
                for j in range(3):
                    a = x - 60 + 60*j
                    y = (105, 87, 115)[j]
                    d.box(a - 26, y, 52, 77, (arena, '#eae7de')[i], 0, (madera, '#acb4bd')[i], 2)
                    poligono(d, [(a - 30, y), (a, y-29), (a+30, y)], (rojo, '#ceb9b5')[i])
                    d.box(a-11, y+18, 22, 22, (azul, '#a4b2bd')[i], 1)
            tarjeta(d, x, 178, 149, 35, 'Neblina', blanco)
        leyendas()

    elif n == 27:
        d.line(85, 97, 628, 97, gris, 6)
        d.line(320, 35, 320, 97, oscuro, 3)
        d.dot(320, 97, 9, oro, madera, 2)
        for x, radio, tono, distancia, peso in [(160, 43, azul, 4, 12), (560, 35, verde, 6, 8)]:
            d.line(x, 97, x, 141, tono, 3)
            d.dot(x, 177, radio, tono)
            texto(d, x, 184, f'{peso} g', 2*radio-6, blanco, 22)
            d.line(x, 73, 320, 73, tono, 2.5)
            d.line(x, 67, x, 80, tono, 2.5)
            texto(d, (320+x)/2, 59, f'{distancia} cm', 100, tono, 20)
        tarjeta(d, 337, 172, 217, 44, '12 × 4 = 8 × 6', arena)
        texto(d, 337, 223, 'Modelo ideal', 190, gris, 19)

    elif n == 28:
        for i in range(10):
            d.line(205 + i*22, 62, 205 + i*22, 194, linea, 1)
        for i in range(7):
            d.line(205, 62 + i*22, 403, 62 + i*22, linea, 1)
        d.line(85, 194, 632, 194, madera, 4)
        d.line(205, 194, 403, 194, tinta, 9)
        d.line(205, 194, 205, 62, azul, 12)
        d.line(166, 36, 403, 194, naranja, 4)
        for i in range(1, 4):
            d.dot(205 + i*66, 62 + i*44, 5, madera)
        d.flower(403, 194, 22)
        texto(d, 146, 139, '6 cm', 96, azul)
        texto(d, 302, 229, '9 cm', 105)
        tarjeta(d, 539, 66, 238, 40, 'Avanza 3 cm', arena)
        tarjeta(d, 539, 119, 238, 40, 'Desciende 2 cm', cielo)

    elif n == 29:
        d.line(43, 197, 673, 197, madera, 3)
        d.box(78, 37, 103, 160, arena, 1, madera, 3)
        d.dot(162, 119, 5, tinta)
        for x, alto in [(360, 64), (588, 128)]:
            ancho = alto * .53
            d.box(x-ancho/2, 197-alto, ancho*.15, alto, azul, 1)
            d.box(x-ancho/2, 197-alto*.5, ancho, alto*.1, verde, 1)
            d.box(x+ancho*.35, 197-alto*.5, ancho*.15, alto*.5, azul, 1)
        leyendas(['Puerta de 10 cm', 'A escala · 4 cm', 'Exagerada · 8 cm'])

    elif n == 30:
        for x, fondo in zip(trio, [arena, lila, menta]):
            d.box(x-87, 26, 174, 137, fondo, 8)
        d.path('M87 139 Q73 50 180 44 Q186 138 87 139Z', verde)
        d.line(82, 144, 158, 66, menta, 3)
        for i, color in enumerate([verde, oro, azul, violeta]):
            d.dot(330 + (i % 2) * 60, 65 + (i // 2) * 58, 24, color)
        d.box(535, 42, 107, 104, blanco, 5)
        for i, color in enumerate([verde, oro, azul, violeta]):
            d.line(550, 65+20*i, 624, 65+20*i, color, 14)
        for x in (227, 455):
            d.arrow(x, 95, x+37, 95, verde, 4)
        for x, nombre in zip(trio, rotulos):
            texto(d, x, 190, nombre, 180, tinta, 21)
        for x in range(154, 581, 20):
            d.line(x, 220, x+10, 220, azul, 3)
        d.arrow(154, 220, 127, 220, azul, 3)
        tarjeta(d, 360, 220, 198, 30, 'Regreso opcional', blanco, azul)

    elif n == 31:
        for i, x in enumerate(trio):
            ventana(x, cielo)
            d.line(x - 92, 181, x + 92, 181, oscuro, 4)
            a = x + (49, 41, 1)[i]
            b = 30 + 10 * i
            poligono(d, [(a, 181-1.25*b), (a+b*1.3, 181-1.25*b),
                         (a+b*1.1, 180), (a+.2*b, 180)], arena, madera, 3)
            d.line(a+4, 181-b*.73, a+b*1.3-4, 181-b*.73, madera, 3)
            radio = (13, 20, 30)[i]
            d.dot(x+(-69, -29, -40)[i], 179-radio, radio, rojo)
            texto(d, x, 67, '2 s', 74, tinta, 22)
            if i < 2:
                d.arrow(x-70, 102, x+10, 102, azul, 4)
        leyendas()

    elif n == 32:
        d.box(34, 34, 300, 161, cielo, 9)
        d.arrow(54, 78, 311, 78, azul, 5)
        texto(d, 183, 60, 'Eje del recorrido', 228, tinta, 18)
        for j, x in enumerate([107, 244]):
            poligono(d, [(x, 148), (x-40, 82), (x+40, 82)], menta)
            d.box(x-29, 146, 58, 36, oscuro, 5)
            texto(d, x, 172, j+1, 40, blanco, 20)
        for i, x in enumerate([435, 601]):
            d.box(x-75, 34, 150, 161, cielo, 9)
            d.box(x-75, 144, 150, 51, agua, 0)
            barca(d, x, 140, 1+.45*i)
            d.arrow(x-48, 60, x+45, 60, azul, 3.5)
        leyendas(['Cámaras del mismo lado', 'Dos vistas hacia la derecha'], [184, 518])

    elif n == 33:
        for i, x in enumerate(trio):
            ventana(x, cielo)
            if i == 1:
                d.path(f'M{x} 119 q-14 21 6 37 t-5 34', 'none', gris, 2)
                poligono(d, [(x-42, 70), (x, 42), (x+42, 70), (x, 122)], rojo, madera, 2)
                poligono(d, [(x-42, 70), (x, 42), (x, 122)], oro)
                d.line(x-42, 70, x+42, 70, madera, 2)
            else:
                d.line(x-90, 177, x+90, 177, madera, 8)
                pajaro(d, x - 30, 147, 1, False, 1 if i == 0 else 1.6)
                if i == 0:
                    d.arrow(x+17, 96, x+73, 54, azul, 3)
        leyendas()

    elif n == 34:
        for j, x in enumerate([217, 521]):
            d.box(x-144, 27, 288, 192, cielo if not j else menta, 0, linea, 2)
            d.line(x-144, 147, x+144, 147, madera if j else azul, 3)
            d.box(x-144, 149, 288, 70, gris if j else agua, 0)
            a = x-24
            if j:
                d.dot(a, 99, 43, 'none', tinta, 10)
                for i in range(10):
                    d.line(a, 99, a+40*cos(i*pi/5), 99+40*sin(i*pi/5), gris, 2.5)
                d.dot(a, 99, 8, tinta)
                d.line(a, 99, a+94, 37, rojo, 7)
            else:
                d.dot(a, 99, 48, oro)
            d.line(x-144, 99, a-48, 99, gris, 1)
            d.line(a, 27, a, 51, gris, 1)
            texto(d, x, 198, 'Rueda' if j else 'Sol', 170, blanco if j else tinta, 22)
        texto(d, 360, 244, 'Marcos de 12 × 8 cm y diámetros de 4 cm', 555, tinta, 20)

    elif n == 35:
        for i, x in enumerate(trio):
            ventana(x, (arena, lila, arena)[i])
            d.path(f'M{x-28} 104 h56 q-12 16 2 38 q24 38 -6 46 h-48 q-30 -8 -6 -46 q14 -22 2 -38 Z',
                   azul, tinta, 2)
            poligono(d, [(x-25, 162), (x-5, 162), (x-15, 142)], blanco)
            for a, y in [(-40, 79), (34, 69), (0, 52)][:2+(i>0)]:
                d.line(x+a*.25, 107, x+a, y, verde, 4)
                d.flower(x+a, y, 15)
            if i == 1:
                d.arrow(x, 72, x, 97, verde, 3)
        leyendas(['A · dos flores', 'B · se añade una', 'C · tres flores'])

    elif n == 36:
        for i in range(8):
            x = 47 + 160 * (i % 4)
            y = 29 + 105 * (i//4)
            d.box(x, y, 144, 82, cielo if i < 4 else menta, 2, linea, 2)
            d.line(x + 4, y + 64, x + 140, y + 64, gris, 2)
            d.dot(x + 16*(i+1), y + 51, 12, naranja, madera, 1)
            texto(d, x+72, y+24, f'{i+1} cm', 100, tinta, 19)
        texto(d, 360, 240, 'Distancia del centro al borde izquierdo', 526, tinta, 18)

    elif n == 37:
        d.box(53, 31, 339, 200, cielo, 6)
        d.box(164, 54, 162, 177, madera, 0)
        d.box(217, 125, 92, 106, '#ab632e', 2)
        d.dot(194, 164, 13, oro)
        d.path('M53 162 L131 162 L157 143 L177 143 Q187 143 177 153 L170 159 L201 159 Q215 159 206 170 L184 190 L152 190 L123 183 L53 183Z',
               '#e9aa7f', madera, 2)
        d.box(51, 157, 75, 35, verde, 4)
        tarjeta(d, 222, 71, 298, 45, '[Suena el timbre]', tinta, blanco)
        tarjeta(d, 536, 65, 227, 46, '2 segundos', cielo)
        tarjeta(d, 536, 131, 227, 46, '17 caracteres', menta)
        tarjeta(d, 536, 196, 227, 46, 'Máximo de 20', arena)

    elif n == 38:
        for i, x in enumerate(trio):
            ventana(x, '#f3f6fc')
            d.box(x-19, 65, 102, 102, c='none', r=8, l=azul, lw=3)
            a = (x-63, x-19, x+32)[i]
            d.dot(a, 116, 25, oro, madera, 2)
            if i == 1:
                d.arrow(x+13, 116, x+56, 116, verde, 4)
        leyendas(['A la izquierda', 'Entra en el marco', 'En el centro'])

    elif n == 39:
        for i, x in enumerate(par):
            d.box(x-146, 35, 292, 110, oscuro, 6)
            texto(d, x, 101+11*i, 'SALA', 268, blanco, 37 * (1+i))
            for j in range(6):
                d.dot(x-105+j*42, 177, 12, verde if j < 3 + i * 2 else blanco, oscuro, 2)
        leyendas(['3 cm · 3 de 6 aciertos', '6 cm · 5 de 6 aciertos'], par)

    elif n == 40:
        d.box(40, 30, 280, 201, arena, 7)
        for j, (a, b, frase, tono) in enumerate([(146, 72, 'Mi voz', azul), (221, 129, 'Tu voz', verde),
                                                  (138, 183, 'Escuchemos', violeta)]):
            d.oval(a, b, 84, 29, tono)
            poligono(d, [(a-14, b+20), (a+14, b+20), (a-20 if j != 1 else a+20, b+40)], tono)
            texto(d, a, b+7, frase, 142, blanco, 19)
        d.box(341, 30, 338, 201, blanco, 7, linea, 2)
        texto(d, 510, 66, 'Voces del aula', 307, tinta, 25)
        for j, frase in enumerate(['Idea compartida · Aula 2', 'Dibujo · Equipo Río', 'Montaje · Equipo Valle']):
            texto(d, 510, 104+36*j, frase, 309, oscuro, 20)
        texto(d, 510, 211, 'Referencia · Ministerio de Cultura', 313, gris, 17)

    elif n == 41:
        for i, x in enumerate(par):
            d.box(x-140, 28, 280, 139, cielo, 8)
            d.box(x+6, 42, 117, 112, madera, 2)
            d.box(x+15, 51, 99, 93, arena, 1)
            for j, color in enumerate((azul, verde, oro)):
                d.box(x+23+25*j, 69+j%2*10, 20, 75-j%2*10, color, 1)
            d.box(x-121, 62, 46, 81, rojo, 3)
            d.line(x-110, 64, x-110, 140, rosa, 3)
            if i:
                d.arrow(x-64, 104, x+6, 104, azul, 5)
                d.box(x+96, 65, 14, 79, 'none', 2, rojo, 3)
            for j in range(8):
                d.dot(x-105+j*30, 191, 10, verde if j < 2+i*3 else blanco, oscuro, 2)
        leyendas(['Inicio · 2 de 8', 'Revisión · 5 de 8'], par)

    elif n == 42:
        for i in range(4):
            x = 45 + 162 * i
            d.box(x, 33, 144, 161, arena, 0)
            d.box(x, 33, 39, 161, rosa, 0)
            d.path(f'M{x} 194 l39 -47 h105 v47 Z', menta)
            if i > 1:
                d.box(x+46, 68, 91, 80, madera, 2)
                d.box(x+53, 76, 77, 65, blanco, 0)
                for j, color in enumerate([verde, rojo, azul, violeta, oro][:2+3*(i==3)]):
                    d.box(x+57+14*j, 100-12*(j % 2), 12, 41+12*(j % 2), color, 1)
            a = x + (48 if i < 2 else (14 if i == 2 else 63))
            y = 134 if i < 2 else 153
            d.box(a, y, 65, 33, oro, 1, madera, 2)
            d.line(a+22, y+12, a+44, y+12, madera, 3)
            if i in (1, 2):
                poligono(d, [(a,y),(a-10,y-17),(a+52,y-17),(a+65,y)], oro, madera, 2)
            texto(d, x+72, 229, ['Cerrada', 'Abierta', 'Dos libros', 'Rincón listo'][i], 147, tinta, 20)
    else:
        raise ValueError('Taller visual desconocido')
    d.cap(pie, tinta)
    return d.out()

titulos = {1: (['Horizonte', 'Fuga', 'Control'], 'Un pasaje visto de frente'),
 2: (['Frente', 'Diagonal', 'Fondo'], 'Cuadrícula de cuatro por cuatro'),
 3: (['Izquierda', 'Esquina', 'Derecha'], 'La esquina de un pabellón'),
 4: (['Silueta pequeña', 'Silueta grande', 'Relación'], 'Distancias para un ancho aparente igual'),
 5: (['Vista inicial', 'Giro común', 'Lectura'], 'Giro del conjunto dentro de un marco'),
 6: (['Largo total', 'Escenas', 'Pestaña'], 'Una banda de papel que cierra el relato'),
 7: (['Primera huella', 'Reserva', 'Segunda huella'], 'Una figura en dos estampas'),
 8: (['Diseño final', 'Cara de la matriz', 'Huella'], 'La F se prepara en espejo'),
 9: (['Capa fija', 'Error', 'Ajuste'], 'Registro de dos colores'),
 10: (['Superficie inicial', 'Primer contacto', 'Segundo contacto'], 'Trazos de lluvia por transferencia'),
 11: (['Inicio', 'Paso', 'Cierre'], 'Seis posiciones alrededor de un centro'),
 12: (['Fila uno', 'Fila dos', 'Fila tres'], 'Un damero de tiras cruzadas'),
 13: (['Fondo oscuro', 'Fondo claro', 'Control'], 'Dos centros del mismo gris'),
 14: (['Figura fija', 'Fondo afín', 'Fondo opuesto'], 'Un motivo naranja en dos contextos'),
 15: (['Perfil', 'Vista diurna', 'Vista nocturna'], 'Un valle visto en dos momentos'),
 16: (['Primera trama', 'Segunda trama', 'Prueba'], 'Dos repartos de veinticinco puntos'),
 17: (['Ala', 'Cuerpo', 'Pecho'], 'Cambiar el límite entre dos grupos'),
 18: (['Ruta uno', 'Ruta dos', 'Ruta tres'], 'Tres recorridos con pistas redundantes'),
 19: (['Inicio', 'Intervalo', 'Después'], 'Una acción que se puede inferir'),
 20: (['Llegada', 'Espera', 'Salida'], 'El espacio de una pausa'),
 21: (['Pregunta', 'Respuesta', 'Puntas'], 'Un intercambio de dos voces'),
 22: (['Exterior', 'Centro', 'Texto'], 'Zona útil en una doble página'),
 23: (['Primera versión', 'Ajuste', 'Resultado'], 'La distancia entre V y A'),
 24: (['Tira', 'Pliegues', 'Lectura'], 'Seis paneles para una laguna'),
 25: (['Plano próximo', 'Plano lejano', 'Vista elegida'], 'Un círculo en dos planos'),
 26: (['Sin capa', 'Velo translúcido', 'Cartulina opaca'], 'Casas detrás de la neblina'),
 27: (['Lado izquierdo', 'Centro', 'Lado derecho'], 'Escultura móvil en un plano de papel'),
 28: (['Panel', 'Dirección', 'Sombra'], 'Una proyección dibujada de perfil'),
 29: (['Puerta', 'Silla a escala', 'Exageración'], 'Una puerta y dos versiones de silla'),
 30: (['Panel C', 'Panel B', 'Panel A'], 'Visita según el proceso de creación'),
 31: (['Entrada', 'Trayecto', 'Final'], 'Guion gráfico de una escena de seis segundos'),
 32: (['Recorrido', 'Cámaras', 'Pantalla'], 'El viaje de ida conserva su dirección'),
 33: (['Mirada', 'Vista', 'Reacción'], 'De la mirada al descubrimiento'),
 34: (['Sol', 'Enlace', 'Rueda'], 'Corte entre dos círculos coincidentes'),
 35: (['Plano A', 'Plano B', 'Plano C'], 'Registro del jarrón en orden narrativo'),
 36: (['Duración', 'Posiciones', 'Intervalos'], 'Dos segundos a cuatro fotogramas por segundo'),
 37: (['Sonido', 'Subtítulo', 'Ubicación'], 'Un aviso de dos segundos'),
 38: (['Inicio', 'Acción', 'Llegada'], 'Dos pausas para explicar un cambio'),
 39: (['Altura de 3 cm', 'Altura de 6 cm', 'Decisión'], 'Ensayo de lectura a tres metros'),
 40: (['Idea', 'Dibujos', 'Montaje'], 'Cartela de una obra colectiva'),
 41: (['Versión inicial', 'Revisión', 'Segundo ensayo'], '¿Se reconoce la acción de devolver el libro?'),
 42: (['Formato', 'Continuidad', 'Cambio'], 'Una caja amarilla enlaza cuatro escenas')}
