"""Tableros originales para decisiones de juego en segundo de secundaria."""
from math import sin, cos, pi

from tecnologia_quinto import (
    SVG, tinta, azul, verde, violeta, rojo, naranja, oro, gris, blanco,
    oscuro, madera, linea, cielo, agua, menta, lila, rosa, arena, texto,
)
from fisica_secundaria_uno import tarjeta


def pieza(d, x, y, valor, color=azul, radio=19):
    d.dot(x, y, radio, color)
    texto(d, x, y+7, valor, radio*1.76, blanco, min(23, radio+3))


def triangulo(d, x, y, color=verde, tamano=18):
    d.path(f'M{x-tamano} {y+tamano*.75} L{x} {y-tamano} L{x+tamano} {y+tamano*.75} Z', color)


def hoja(d, x, y):
    d.path(f'M{x-15} {y+14} q-10 -35 31 -30 q2 32 -31 30Z', verde)
    d.line(x-17, y+16, x+7, y-8, oscuro, 2)


def simbolo(d, x, y, forma):
    if forma == 'sol':
        for i in range(8):
            a = i * pi / 4
            d.line(x+cos(a)*14, y+sin(a)*14, x+cos(a)*20, y+sin(a)*20, naranja, 3)
        d.dot(x, y, 11, oro)
    elif forma == 'ola':
        d.path(f'M{x-21} {y+3} q7 -12 14 0 t14 0 t14 0', 'none', azul, 5)
    elif forma == 'hoja':
        hoja(d, x, y)
    elif forma == 'círculo':
        d.dot(x, y, 17, azul)
    elif forma == 'triángulo':
        triangulo(d, x, y)
    elif forma == 'cuadrado':
        d.box(x-15, y-15, 30, 30, violeta, 3)
    else:
        d.star(x, y, 19)


def cuadricula(d, x, y, lado):
    def centro(letra, numero):
        return x + (ord(letra) - ord('A') + .5) * lado, y + (4.5 - numero)*lado
    for i in range(4):
        for j in range(4):
            d.box(x+i*lado, y+j*lado, lado, lado, [blanco, '#edf4f8'][(i+j)%2], 0, linea, 1.4)
        texto(d, x+(i+.5)*lado, y-7, 'ABCD'[i], lado-5, gris, 17)
        texto(d, x-18, y+(i+.5)*lado+6, 4-i, 28, gris, 17)
    return centro


def hilera(d, x, y, cantidad, marca, color=azul, ancho=280):
    paso = min(48, ancho/cantidad)
    for i in range(cantidad):
        d.dot(x + (i-(cantidad-1)/2)*paso, y, min(14, paso*.34),
              color if i < marca else blanco, color, 2)


def interaccion8(codigo):
    n = int(codigo)
    etiquetas, pie = titulos[n]
    d = SVG(n % 5)
    d.box(18, 12, 684, 240, blanco, 18)
    par = [191, 529]
    trio = [135, 360, 585]

    def rotular(nombres=None, centros=trio, y=235):
        for x, nombre in zip(centros, nombres or etiquetas):
            texto(d, x, y, nombre, 632 / len(centros), tinta, 21)

    def banda(x, y, ancho, frase, fondo=cielo, color=tinta, alto=43):
        tarjeta(d, x, y, ancho, alto, frase, fondo, color)

    def pasos(nombres, centros=trio, y=130, ancho=170):
        for i, (x, nombre) in enumerate(zip(centros, nombres)):
            banda(x, y, ancho, nombre, [cielo, menta, arena, lila][i], tinta)
            if i:
                d.arrow(centros[i-1]+ancho/2+11, y, x-ancho/2-11, y, gris, 3)

    if n == 1:
        for i, x in enumerate(trio):
            d.box(x-97, 28, 194, 128, '#f5f8fc', 12)
            texto(d, x-44, 61, 'Río', 72, azul, 21)
            texto(d, x+44, 61, 'Valle', 74, verde, 21)
            pieza(d, x-44, 107, [2, 5, 6][i], azul, 30)
            pieza(d, x+44, 107, 5, verde, 30)
            hilera(d, x, 184, 4, [0, 3, 4][i], azul, 166)
        rotular(['Inicio', 'Con 3 aciertos', 'Con 4 aciertos'])

    elif n == 2:
        def escala(medida):
            return 59 + 39*(medida-4)
        d.box(escala(12), 34, escala(19)-escala(12), 154, menta, 0)
        d.line(escala(12), 34, escala(12), 188, verde, 5)
        d.dot(escala(11), 113, 78, '#f9d675')
        d.line(escala(12), 52, escala(12), 174, verde, 4)
        d.line(escala(9), 113, escala(13), 113, madera, 2)
        for m in (9, 11, 13):
            d.dot(escala(m), 113, 6, tinta)
        texto(d, escala(10.7), 94, 'Centro', 100, tinta, 20)
        texto(d, escala(16.3), 62, 'Meta', 124, oscuro, 21)
        d.line(escala(4), 193, escala(19), 193, gris, 3)
        for i in range(4, 20):
            d.line(escala(i), 189, escala(i), 198, gris, 2)
            texto(d, escala(i), 221, i, 53, tinta, 19)
        texto(d, 677, 221, 'cm', 50, gris, 16)

    elif n == 3:
        centros = [112, 275, 445, 608]
        for i, (x, accion) in enumerate(zip(centros, ['Mano', 'Círculo', 'Esquina', 'Cierre'])):
            d.box(x-71, 34, 142, 110, menta if i<2 else arena, 10)
            pieza(d, x, 73, i+1, verde if i<2 else madera)
            texto(d, x, 125, accion, 127, tinta, 20)
        d.line(43, 163, 342, 163, verde, 4)
        d.line(378, 163, 677, 163, madera, 4)
        texto(d, 194, 210, 'Ya coordinados', 274, oscuro, 21)
        d.box(389, 180, 49, 44, blanco, 1, madera, 3)
        d.arrow(451, 202, 484, 202, gris, 3)
        d.dot(512, 202, 15, verde)
        texto(d, 605, 209, 'Retomar', 120, tinta, 20)

    elif n == 4:
        for i, letra in enumerate('SLLSSL'):
            x = 90 + i*108
            texto(d, x, 50, i+1, 50, gris, 19)
            pieza(d, x, 88, letra, azul if letra=='S' else verde, 24)
            if i==4:
                d.dot(x, 88, 33, 'none', rojo, 4)
        texto(d, 360, 152, 'S representa a Sol y L representa a Luna', 600, gris, 20)
        pasos(['Tablero 4 a 3', 'Quitar la copia', 'Final 3 a 3'], y=207, ancho=172)

    elif n == 5:
        for i, valor in enumerate([26, 25, 27]):
            y = 67 + i*58
            pieza(d, 68, y, i+1, oscuro, 17)
            d.box(110, y-21, 530, 42, '#f2f5fa', 4)
            d.box(220, y-21, 184, 42, menta, 0, verde, 1)
            d.arrow(129, y, 220+(valor-20)*46-28, y, gris, 3)
            pieza(d, 220+(valor-20)*46, y, valor, madera, 19)
        for x, v in [(220, 20), (404, 24)]:
            texto(d, x, 38, v, 60, oscuro, 17)
        texto(d, 313, 238, 'Meta entre 20 y 24', 331, tinta, 22)

    elif n == 6:
        for i, x in enumerate([68, 224, 380, 536]):
            if i < 3:
                d.line(x, 64, x+156, 64, rojo, 5)
            d.dot(x, 64, 8, tinta)
        d.line(301, 30, 301, 90, oscuro, 11)
        d.line(287, 48, 316, 76, rojo, 5)
        d.line(287, 76, 316, 48, rojo, 5)
        texto(d, 613, 72, 'Ocupado', 129, madera, 20)
        for i in range(6):
            x = 68 + i*93.6
            if i:
                d.line(x-93.6, 127, x, 127, gris, 3)
            d.dot(x, 127, 8, gris)
        texto(d, 613, 134, 'Sin revisar', 132, gris, 19)
        for i, forma in enumerate(['sol', 'ola', 'hoja', 'cuadrado']):
            x = 120 + i*117
            d.box(x-46, 175, 92, 52, menta, 6)
            simbolo(d, x, 201, forma)
        texto(d, 610, 208, 'En mesa', 135, tinta, 21)

    elif n == 7:
        for i, (y, orden) in enumerate([(78, 'AABB'), (179, 'ABCD')]):
            banda(132, y, 178, 'Antes' if not i else 'Acuerdo nuevo', arena if not i else menta)
            for j, letra in enumerate(orden):
                x = 284 + 112*j
                pieza(d, x, y, letra, [azul, verde, violeta, madera]['ABCD'.index(letra)], 26)
                if not i:
                    texto(d, x, 39, f'Turno {j+1}', 100, tinta, 16)
        texto(d, 360, 237, 'Cada letra identifica una pareja interesada', 592, gris, 20)

    elif n == 8:
        for i, largo in enumerate([50, 30]):
            y = 53 + 108*i
            d.box(65, y, 11*largo, 37, cielo, 2, azul, 2)
            d.box(65+8.8*largo, y, 2.2*largo, 37, verde, 0)
            d.arrow(89, y+19, 65+8.8*largo-25, y+19, azul, 4)
            texto(d, 65+9.9*largo, y+26, f'{largo//5} cm', 2.2*largo-6, blanco, 19)
            for x, v in [(65, 0), (65+8.8*largo, 4*largo//5), (65+11*largo, largo)]:
                texto(d, x, y+61, v, 59, tinta, 19)
        banda(542, 180, 207, 'Medidas en cm', menta)

    elif n == 9:
        for i, nombre in enumerate(['Visual', 'Se oye', 'Corrección']):
            texto(d, 129, 65+72*i, nombre, 170, tinta, 20)
        for i, x in enumerate([284, 438, 592]):
            simbolo(d, x, 56, 'triángulo' if i==1 else 'círculo')
            banda(x, 127, 129, 'Abre', rosa if i==1 else cielo)
            banda(x, 200, 129, 'Lado' if i==1 else 'Abre', menta)
        d.arrow(437, 152, 437, 175, verde, 3)

    elif n == 10:
        for i, (dato, accion, fondo) in enumerate([('Una duda', 'Mostrar la jugada', cielo),
                                                    ('Una burla', 'Parar y pedir apoyo', rosa)]):
            y = 79 + 100*i
            banda(130, y, 174, dato, fondo, tinta, 64)
            d.arrow(235, y, 266, y, gris, 4)
            banda(402, y, 244, accion, fondo, tinta, 64)
        d.line(536, 79, 562, 79, verde, 3)
        d.line(536, 179, 562, 179, verde, 3)
        d.line(562, 79, 562, 179, verde, 3)
        d.box(576, 71, 105, 117, menta, 10)
        d.lines(628, 128, 'Puede volver a elegir', 91, 104, 19, tinta, True, 4)

    elif n == 11:
        centro = cuadricula(d, 114, 49, 46)
        d.arrow(*centro('B', 2), *centro('B', 4), verde, 5)
        d.arrow(*centro('B', 2), *centro('D', 2), rojo, 4)
        pieza(d, *centro('B', 2), 'B2', azul, 20)
        for i, (letra, tono) in enumerate([('B2 · Inicio', cielo), ('B4 · Pedido', menta),
                                           ('D2 · Desvío', rosa)]):
            banda(486, 63+i*72, 246, letra, tono)

    elif n == 12:
        for i, forma in enumerate(('sol', 'ola', 'hoja')):
            y = 66 + 63*i
            d.box(59, y-27, 101, 54, cielo if i==1 else blanco, 8, azul if i==1 else linea, 2)
            simbolo(d, 109, y, forma)
            d.box(539, y-27, 107, 54, menta if i==1 else blanco, 8, verde if i==1 else linea, 2)
            simbolo(d, 592, y, forma)
        d.dot(297, 129, 22, naranja, madera, 2)
        d.arrow(172, 129, 262, 129, azul, 4)
        d.arrow(332, 129, 527, 129, verde, 4)
        texto(d, 346, 76, 'Se anuncia la ola', 295, tinta, 21)
        texto(d, 347, 189, 'La pareja ajusta el envío', 324, tinta, 20)

    elif n == 13:
        for x, reserva in [(191, 3), (529, 2)]:
            for fila, opciones in enumerate([[1], [2, 3], [4], [5, 6]]):
                for j, numero in enumerate(opciones):
                    a = x + (j-(len(opciones)-1)/2)*77
                    y = 182 - 46*fila
                    color = rosa if numero==reserva else (cielo if numero==6 else menta)
                    d.box(a-36, y-21, 72, 42, color, 3, linea, 1)
                    texto(d, a, y+7, numero, 44, tinta)
                    if numero==reserva:
                        d.line(a-25, y+14, a+25, y-14, rojo, 4)
            d.arrow(x+115, 180 if reserva==3 else 44, x+115, 44 if reserva==3 else 180, azul, 4)
        rotular(['Ida · 1, 2, 4 y 5', 'Vuelta · 5, 4, 3 y 1'], par)

    elif n == 14:
        x, y = 223, 133
        d.dot(x, y, 109, cielo, azul, 2)
        for i in range(8):
            angulo = i*pi/4 - pi/2
            limite = angulo - pi/8
            d.line(x, y, x + 108*cos(limite), y + 108*sin(limite), azul, 2)
            pieza(d, x + 81*cos(angulo), y + 81*sin(angulo), i+1,
                  {6:violeta, 0:verde, 2:madera}.get(i, gris), 17)
        d.arrow(x, y, x-55, y, violeta, 4)
        d.dot(x, y, 6, tinta)
        for j, (frase, fondo) in enumerate([('Inicio en 7', lila), ('7 a 8 y luego a 1', menta), ('1 a 2 y luego a 3', arena)]):
            banda(510, 63+70*j, 253, frase, fondo)

    elif n == 15:
        for i, v in enumerate(['P', 'M', 'D', 'P', 'M', 'D', 'P', 'M', 'D', 'D']):
            x = 70 + 64*i
            texto(d, x, 59, i+1, 38, gris, 20)
            d.box(x-28, 73, 56, 57, (cielo if i<3 else menta if i<6 else arena), 3)
            texto(d, x, 110, v, 50, tinta, 23)
        for x, ancho, nombre in [(42, 184, 'Ciclo 1'), (234, 184, 'Ciclo 2'), (426, 248, 'Ciclo nuevo')]:
            d.line(x, 143, x+ancho, 143, gris, 3)
            texto(d, x+ancho/2, 172, nombre, ancho-5, tinta, 18)
        texto(d, 360, 223, 'P · palma      M · mesa      D · descanso', 614, oscuro, 22)

    elif n == 16:
        for j, nombre in enumerate(['Persona A', 'Persona B', 'Decisión']):
            texto(d, 117, 78+65*j, nombre, 165, tinta, 21)
        for i in range(5):
            x = 243 + 95*i
            texto(d, x, 41, i+1, 80, tinta, 17)
            for j, avanza in enumerate([i in (0,1,3), i in (0,3)]):
                banda(x, 72+65*j, 82, 'Va' if avanza else 'Pausa', menta if avanza else arena)
            if i in (0,3):
                d.arrow(x-23, 202, x+23, 202, verde, 4)
            else:
                texto(d, x, 210, 'Espera', 86, madera, 18)

    elif n == 17:
        for j in range(5):
            y = 68+38*j
            texto(d, 123, y+6, f'Ronda {j+1}', 139, tinta, 18)
            for i, letra in enumerate('ABCDE'):
                x = 256+i*87
                if j==0:
                    texto(d, x, 40, letra, 60, tinta, 18)
                activa = (i-j)%5 < 3
                d.box(x-37, y-15, 74, 30, verde if activa else '#edf2f7', 4)
                if activa:
                    texto(d, x, y+6, letra, 58, blanco, 17)
        d.box(203, 201, 454, 38, 'none', 6, madera, 2)

    elif n == 18:
        for i, equipo in enumerate(['Mesa 1', 'Mesa 2']):
            texto(d, (260, 536)[i], 48, equipo, 240, tinta, 20)
        nombres = ('Nube', 'Lago', 'Sol', 'Río')
        for i, orden in enumerate([(0,1,2,3),(0,2,1,3),(0,3,1,2)]):
            y = 86+60*i
            pieza(d, 82, y, i+1, oscuro, 19)
            for j, indice in enumerate(orden):
                banda([202,318,478,594][j], y, 103, nombres[indice], [cielo,menta,arena,lila][indice])
            d.line(398, y-21, 398, y+21, linea, 2)

    elif n == 19:
        for i, x in enumerate(trio):
            d.box(x-98, 31, 196, 168, '#f2f6fa', 8)
            d.box(x-42, 85, 84, 69, menta, 6, verde, 2)
            hoja(d, x, 117)
            d.dot(x-73, 176, 7, tinta)
            d.dot(x+73, 55, 7, tinta)
            if i==0:
                d.line(x-73, 176, x+73, 55, rojo, 5)
            elif i==1:
                d.path(f'M{x-73} 176 V55 H{x+73}', 'none', azul, 5)
                for a, y in [(x-73, 113), (x, 55)]:
                    d.dot(a, y, 12, blanco, azul, 3)
                    d.line(a-3, y-4, a-3, y+4, azul, 2)
                    d.line(a+3, y-4, a+3, y+4, azul, 2)
            else:
                d.path(f'M{x-73} 176 H{x+73} V55', 'none', madera, 4)
                for y in (92, 103, 114):
                    d.line(x+58, y, x+88, y, madera, 5)
        rotular(['A · Cantero', 'B · Dos pausas', 'C · Escalón'])

    elif n == 20:
        d.box(42, 34, 369, 189, cielo, 11)
        d.dot(328, 78, 22, oro)
        d.path('M42 168 Q165 56 235 141 T411 132 V223 H42Z', menta)
        d.path('M42 170 Q154 126 236 175 T411 168 V223 H42Z', agua)
        for x in (73,105,146,168):
            d.line(x, 165, x+6, 104+8*(x%4), verde, 4)
            d.oval(x+6, 104+8*(x%4), 6, 13, madera)
        for x, y in [(162,73), (215,91)]:
            d.path(f'M{x-14} {y-5} q12 -4 14 8 q2 -12 14 -8', 'none', oscuro, 3)
        for i, (x, y, palabra) in enumerate([(129,137,'Vegetación'),(342,201,'Agua'),(253,65,'Aves dibujadas')]):
            pieza(d, x, y, i+1, violeta, 16)
            pieza(d, 468, 64+65*i, i+1, violeta, 17)
            texto(d, 582, 71+65*i, palabra, 174, tinta, 19)

    elif n == 21:
        centro = cuadricula(d, 110, 49, 46)
        d.arrow(*centro('B',2), *centro('C',2), azul, 3.5)
        d.arrow(*centro('C',2), *centro('C',3), verde, 3.5)
        d.dot(*centro('B',2), 7, tinta)
        d.arrow(53, 121, 53, 69, gris, 3)
        texto(d, 53, 54, 'N', 31, tinta, 18)
        for j, (frase, color) in enumerate([('B2 · mira al norte', arena), ('C2 · mira al este', cielo),
                                              ('C3 · mira al norte', menta)]):
            banda(498, 62+70*j, 281, frase, color)

    elif n == 22:
        lista = ['Plano', 'Señales', 'Lista']
        for i, x in enumerate([235, 410, 585]):
            texto(d, x, 48, 'Equipo '+'ABC'[i], 161, tinta, 21)
        for j in range(3):
            y = 86+61*j
            texto(d, 94, y+7, f'Bloque {j+1}', 115, gris, 18)
            for i, x in enumerate([235,410,585]):
                k = (i+j)%3
                banda(x, y, 153, lista[k], [cielo, menta, arena][k])

    elif n == 23:
        for i in range(18):
            x = 69 + i%9*72
            y = 69 + i//9*70
            d.box(x-25, y-25, 50, 51, [menta, cielo, arena][(i>=13)+(i>=16)], 4)
            texto(d, x, y+8, i+1, 41, tinta, 22)
        for x, frase, fondo in zip(trio, ['13 en la caja','3 en la mesa','2 por verificar'], [menta,cielo,arena]):
            banda(x, 207, 191, frase, fondo)

    elif n == 24:
        for i, (t, tono) in enumerate([(0,azul), (5,verde), (10,violeta)]):
            x = 59+43*t
            y = 31+i*38
            d.box(x, y, 172, 47, tono, 5)
            texto(d, x+86, y+31, 'Equipo '+'ABC'[i], 152, blanco, 20)
            if t<10:
                d.box(x+172, y, 43, 47+38, arena, 1)
                texto(d, x+193.5, y+51, '1', 31, madera, 20)
        d.line(59, 163, 661, 163, gris, 2)
        for t in range(15):
            x = 59+43*t
            d.line(x, 157, x, 169, gris, 2)
            if t in (0,4,5,9,10,14):
                texto(d, x, 188+19*(t in (5,10)), f'9:{t:02}', 58, tinta, 17)
        texto(d, 360, 239, 'Cada franja amarilla reserva un minuto para el cambio', 620, madera, 20)

    elif n == 25:
        for i, x in enumerate(par):
            d.box(x-141, 41, 282, 148, '#f3f7fa', 9, linea, 2)
            d.box(x-141, 41, 282, 30, menta, 2)
            d.dot(x-109, 150, 12, azul)
            if i:
                d.arrow(x-94, 141, x-5, 57, azul, 4)
                pieza(d, x-75, 78, '1', azul, 15)
            else:
                d.arrow(x-94, 147, x, 119, azul, 4)
                pieza(d, x-57, 163, '1', azul, 15)
                d.arrow(x, 119, x, 57, madera, 4)
                pieza(d, x+22, 105, '2', madera, 15)
            d.arrow(x+5, 56, x+100, 56, verde, 4)
            pieza(d, x+87, 95, 3-i, verde, 15)
            d.box(x+110, 43, 16, 26, verde, 2)
        rotular(['Tres acciones', 'Dos acciones'], par)

    elif n == 26:
        for j, (y, fichas) in enumerate([(78, 'ABA'), (186, 'ABC')]):
            texto(d, 96, y+7, ['Inicial', 'Ajuste'][j], 116, tinta, 20)
            for i, letra in enumerate(fichas):
                x = 195+135*i
                pieza(d, x, y, letra, [azul,verde,violeta]['ABC'.index(letra)], 25)
                d.arrow(x+34, y, x+93, y, gris, 4)
            banda(625, y, 103, 'Meta', arena)
        d.line(55, 131, 665, 131, linea, 2)

    elif n == 27:
        banda(135, 115, 182, '11 a 13', lila, tinta, 75)
        for i, (y, puntos, aciertos, resultado) in enumerate([(73,2,7,'13 a 13'),(174,3,4,'14 a 13')]):
            d.arrow(238, 114, 281, y, verde if i else azul, 3)
            texto(d, 397, y-7, f'+ {puntos} puntos', 193, tinta, 22)
            hilera(d, 397, y+21, 10, aciertos, verde if i else azul, 210)
            banda(603, y, 135, resultado, menta if i else cielo)
        texto(d, 360, 235, 'Puntos llenos = aciertos en diez ensayos', 580, gris, 19)

    elif n == 28:
        for j, x in enumerate(par):
            d.box(x-142, 28, 284, 85, cielo, 7)
            d.box(x+24, 28, 118, 85, menta, 4)
            d.line(x+24, 27, x+24, 114, verde, 3)
            d.dot(x+10+70*j, 70, 27, oro, madera, 3)
            for i, tarea in enumerate(['Entrega','Meta']):
                y = 142+43*i
                letra = 'AB'[(i+j)%2]
                pieza(d, x-59, y, letra, azul if letra=='A' else violeta, 17)
                texto(d, x+33, y+7, tarea, 129, tinta, 20)
        rotular(['Entrada parcial', 'Entrada completa'], par)

    elif n == 29:
        for i, x in enumerate(trio):
            d.box(x-99, 33, 198, 144, [cielo, rosa, menta][i], 9)
            if i==2:
                pieza(d, x, 82, '1', verde, 28)
            else:
                for j in range(1+i*2):
                    a = x + (j-i)*49
                    d.line(a-10, 72, a+10, 92, rojo, 6)
                    d.line(a-10, 92, a+10, 72, rojo, 6)
            texto(d, x, 148, ['Un error', 'Tres fallos', 'Consulta libre'][i], 174, tinta, 20)
        rotular(['Bloque 1', 'Consulta en 2', 'Saldo táctico'], y=209)
        texto(d, 360, 239, 'Las pausas de cuidado se mantienen siempre', 583, oscuro, 17)

    elif n == 30:
        for i, x in enumerate(par):
            simbolo(d, x, 46, ['triángulo', 'círculo'][i])
            for j, letra in enumerate('AB'):
                y = 99+86*j
                color = linea if i==j else verde
                d.arrow(x-97, 142, x-25, y, color, 3)
                d.arrow(x+24, y, x+94, 142, color, 3)
                pieza(d, x, y, letra, gris if i==j else verde, 20)
                if i==j:
                    d.line(x-69, 109+i*44, x-48, 130+i*44, rojo, 4)
                    d.line(x-69, 130+i*44, x-48, 109+i*44, rojo, 4)
            pieza(d, x-124, 142, 'S', azul, 20)
            pieza(d, x+124, 142, 'M', madera, 20)
        rotular(['S, B y M', 'S, A y M'], par)

    elif n == 31:
        for i, x in enumerate(par):
            d.box(x-142, 53, 284, 124, menta, 1, verde, 3)
            d.line(x, 53, x, 177, verde, 3)
            for j, lado in enumerate((-1, 1)):
                a = x+lado*73
                indice = (i+j)%2
                texto(d, a, 93, ['Río','Lago'][indice], 115, tinta, 21)
                pieza(d, a, 133, [12, 9][indice], [azul, verde][indice], 23)
        rotular(['Antes de corregir', 'Posiciones corregidas'], par)

    elif n == 32:
        for i, (a,b) in enumerate([(14,14),(15,14),(15,15),(16,15),(17,15)]):
            x = 104+128*i
            d.box(x-56, 30, 112, 147, menta if i==4 else cielo, 7)
            texto(d, x, 63, ['Inicio','Sol','Mar','Sol','Sol'][i], 92, tinta, 19)
            texto(d, x, 111, f'{a} a {b}', 103, tinta, 24)
            texto(d, x, 155, 'Cierre' if i==4 else 'Sigue', 99, verde if i==4 else gris, 19)
        texto(d, 360, 226, 'Tercer parcial · al menos 15 y dos de ventaja', 617, tinta, 22)

    elif n == 33:
        pasos(['Recibir', 'Preparar', 'Enviar'], y=75)
        d.path('M50 111 V127 H444 V111', 'none', violeta, 3)
        d.line(247,127,247,146,violeta,3)
        banda(247, 171, 397, 'Recibir y orientar en un contacto', lila)
        d.arrow(464, 171, 492, 171, verde, 3)
        banda(585, 171, 157, 'Enviar', arena)
        texto(d, 247, 229, 'Persona A', 292, tinta, 20)
        texto(d, 585, 229, 'Persona B', 188, tinta, 20)

    elif n == 34:
        for i, letra in enumerate('AB'):
            y = 104+86*i
            pieza(d, 82, y, letra, oscuro, 20)
            for j in range(3):
                x = 194 + 135*j
                gana = i+j<2
                banda(x, y, 119, '+2' if gana else '+1', menta if gana else arena, tinta, 48)
                if not i:
                    texto(d, x, 53, f'Partido {j+1}', 117, gris, 18)
            pieza(d, 618, y, 5-i, azul, 26)
        texto(d, 618, 53, 'Serie', 112, gris, 18)

    elif n == 35:
        for y, palabra, destino, color in [(83, 'Predicción', 602, azul), (180, 'Regresa', 247, verde)]:
            texto(d, 112, y+7, palabra, 157, tinta, 20)
            for i, x in enumerate([247,425,602]):
                d.box(x-66, y-31, 132, 62, cielo if x==destino else '#eef3f7', 6)
                if y==83:
                    texto(d, x, 43, ['Izquierda','Centro','Derecha'][i], 147, tinta, 18)
            d.dot(425, y, 11, tinta)
            d.arrow(425+(20 if destino==602 else -20), y, destino, y, color, 4)
        d.line(246, 83, 402, 83, gris, 3)
        d.dot(246, 83, 6, gris)

    elif n == 36:
        for y, rotulo, distancias, color in [(80, 'Azul', [2,5,9], azul), (145, 'Rojo', [6,8,10], rojo)]:
            texto(d, 83, y+7, rotulo, 94, tinta, 20)
            d.line(151, y, 641, y, linea, 3)
            for a in distancias:
                pieza(d, 151+49*a, y, a, color, 18)
        d.box(151, 41, 271, 141, 'none', 3, verde, 2)
        d.line(445, 42, 445, 121, verde, 3)
        d.line(445, 169, 445, 193, verde, 3)
        texto(d, 296, 215, 'Menos de 6 cm', 260, verde, 19)
        texto(d, 548, 215, 'Límite rival · 6 cm', 242, tinta, 19)

    elif n == 37:
        for i in range(10):
            x = 72+64*i
            indice = 0 if i<6 else 1 if i<9 else 2
            d.box(x-26, 44, 52, 72, [verde, azul, madera][indice], 5)
            texto(d, x, 87, i+1, 45, blanco, 20)
        for i, frase in enumerate(['Seis correctas', 'Tres cierres', 'Un exceso']):
            banda(trio[i], 166, 194, frase, [verde,azul,madera][i], blanco)
        rotular(['Logro', 'Elección', 'Control'], y=228)

    elif n == 38:
        for i, (nombre, total, aciertos) in enumerate([('Señal única',15,9),('Confirmación',10,7)]):
            y = 80+100*i
            texto(d, 128, y+6, nombre, 179, tinta, 20)
            d.box(234, y-25, 344, 50, '#eef2f5', 0)
            d.box(234, y-25, 344*aciertos/total, 50, (azul,verde)[i], 0)
            for j in range(1,total):
                x = 234+344*j/total
                d.line(x, y-25, x, y+25, blanco, 2)
            texto(d, 632, y+7, f'{60+i*10} %', 98, tinta, 21)
            texto(d, 406, y+52, f'{aciertos} de {total} entregas', 262, tinta, 18)

    elif n == 39:
        for j, pareja in enumerate(['Nube','Valle']):
            y = 90+63*j
            texto(d, 117, y+7, pareja, 122, tinta, 21)
            for i, x in enumerate([303,545]):
                indice = (i+j)%2
                banda(x, y, 211, f'Código {"AB"[indice]} · {3+i} de 5', (cielo,menta)[indice])
                if not j:
                    texto(d, x, 47, ['Primera serie', 'Segunda serie'][i], 200, tinta, 20)
        texto(d, 360, 222, 'Código A · 7 de 10       Código B · 7 de 10', 611, oscuro, 20)

    elif n == 40:
        for i in range(10):
            x = 71+i*64
            color = verde if i<6 else (violeta if i<8 else blanco)
            d.box(x-24, 46, 48, 80, color, 5, gris, 2)
            if i<8:
                texto(d, x, 94, 'C' if i<6 else 'F', 34, blanco, 23)
        for i, frase in enumerate(['C · Conservar', 'F · Otro final', 'Sin respuesta']):
            banda(trio[i], 171, 188, frase, (menta,lila,'#eef3f8')[i])
            texto(d, trio[i], 228, [6,2,2][i], 68, tinta, 24)

    elif n == 41:
        for i, x in enumerate(par):
            d.box(x-135, 34, 270, 119, '#e8eef4', 7)
            d.line(x-111, 113, x+111, 113, linea, 6)
            triangulo(d, x-9, 111 if not i else 65, verde, 23)
            d.dot(x+6, 113, 26, oro, madera, 2)
            hilera(d, x, 183, 6, [4,1][i], madera)
        rotular(['4 de 6 bloqueos', '1 de 6 bloqueos'], par)

    elif n == 42:
        for i, letra in enumerate('ABCD'):
            x = 243+119*i
            pieza(d, x, 53, letra, oscuro, 18)
            for j in range(2):
                y = 119+72*j
                mundo = (i<2) != (j==1)
                banda(x, y, 106, 'Mundo' if mundo else 'Pases', arena if mundo else cielo)
                if not i:
                    texto(d, 111, y+7, f'Bloque {j+1}', 139, tinta, 20)
    else:
        raise ValueError('Reto sociomotor desconocido')
    d.cap(pie, tinta)
    return d.out()

titulos = {1: (['Inicio', 'Empate', 'Ventaja'], 'Cuatro intentos para el equipo Río'),
 2: (['Extremos', 'Centro', 'Meta'], 'Cuando se evalúa el centro de la ficha'),
 3: (['Validados', 'Retomar', 'Terminar'], 'Punto de reinicio de una secuencia'),
 4: (['Registro', 'Tablero inicial', 'Corrección'], 'Seis intercambios y una anotación repetida'),
 5: (['Zona válida', 'Resultados', 'Ajuste'], 'La tarjeta pasa de largo en los tres intentos'),
 6: (['Atajo', 'Alternativa', 'Mesa'], 'La decisión de hoy se resuelve en papel'),
 7: (['Antes', 'Acuerdo', 'Después'], 'Cuatro oportunidades para cuatro parejas'),
 8: (['Pista larga', 'Pista corta', 'Prueba'], 'Metas finales de una quinta parte'),
 9: (['Tarjetas', 'Código', 'Revisión'], 'Una diferencia en la palabra central'),
 10: (['Duda', 'Burla', 'Participación'], 'Dos situaciones que piden respuestas diferentes'),
 11: (['Origen', 'Confirmada', 'Por corregir'], 'Qué ruta se pidió y cuál se ejecutó'),
 12: (['Elección', 'Ajuste', 'Resultado'], 'Una decisión fija el objetivo de la otra'),
 13: (['Ida', 'Cambio', 'Vuelta'], 'Mundo con una reserva distinta en la vuelta'),
 14: (['Comienzo', 'Primer turno', 'Segundo turno'], 'Giros por sectores en una rueda de ocho'),
 15: (['Inicio', 'Cambio', 'Cierre'], 'Dos ciclos cortos y un cierre diferente'),
 16: (['Avanzan', 'Se detienen', 'Esperan juntos'], 'Coincidencias y avances en cinco decisiones'),
 17: (['Total', 'Reparto', 'Última terna'], 'Cinco ternas y cinco participantes'),
 18: (['Bloque uno', 'Bloque dos', 'Bloque tres'], 'Dos mesas para seis encuentros'),
 19: (['Ruta A', 'Ruta B', 'Ruta C'], 'Tres rutas para un mismo patio'),
 20: (['Observar', 'Indicar', 'Comprobar'], 'Las pistas se buscan en una imagen'),
 21: (['Salida', 'Primer avance', 'Llegada'], 'Dos giros desde B2 en el plano'),
 22: (['Material uno', 'Material dos', 'Material tres'], 'Las tareas viajan entre tres equipos'),
 23: (['Caja', 'Mesa', 'Por verificar'], 'Dieciocho tarjetas al cierre de la estación'),
 24: (['Equipo A', 'Equipo B', 'Equipo C'], 'Tres equipos comparten una estación'),
 25: (['Plan inicial', 'Plan ajustado', 'Límite'], 'Dos maneras de llegar al mismo borde'),
 26: (['Antes', 'Cambio', 'Después'], 'Tres envíos con tres responsables distintos'),
 27: (['Zona de dos', 'Zona de tres', 'Decisión'], 'Un intento con el marcador 11 a 13'),
 28: (['Antes', 'Señal', 'Después'], 'El cambio depende de una entrada completa'),
 29: (['Bloque uno', 'Bloque dos', 'Saldo'], 'Dos consultas para tres bloques'),
 30: (['Triángulo', 'Respuesta', 'Círculo'], 'Plan de salida según la tarjeta rival'),
 31: (['Señal omitida', 'Interrupción', 'Corrección'], 'Cambiar el lado y conservar la cuenta'),
 32: (['Primer tanto', 'Dos tantos más', 'Último tanto'], 'Cuatro intercambios después del empate a catorce'),
 33: (['Plan largo', 'Contacto uno', 'Contacto dos'], 'Cuando solo hay dos contactos disponibles'),
 34: (['Victoria', 'Derrota', 'Inasistencia'], 'Los puntos que aporta cada encuentro'),
 35: (['Primer tramo', 'Predicción', 'Nueva orden'], 'Una predicción que cambia con la consigna'),
 36: (['Azules', 'Rojas', 'Puntos'], 'Dos fichas azules aventajan a la roja más cercana'),
 37: (['Logradas', 'Elección', 'Control'], 'Diez entregas clasificadas por su primera dificultad'),
 38: (['Tarjeta única', 'Confirmación', 'Comparación'], 'Dos planes con oportunidades diferentes'),
 39: (['Nube', 'Valle', 'Conjunto'], 'Dos parejas prueban los códigos en distinto orden'),
 40: (['Conservar', 'Cambiar el final', 'Sin respuesta'], 'Diez invitaciones a opinar sobre la actividad'),
 41: (['Primera prueba', 'Ajuste', 'Segunda prueba'], 'La señal pasa a un lugar visible'),
 42: (['Primer bloque', 'Segundo bloque', 'Cierre'], 'Dos bloques para cuatro equipos')}
