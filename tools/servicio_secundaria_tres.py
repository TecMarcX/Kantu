"""Esquemas didácticos de discernimiento y servicio para tercero de secundaria."""
from math import pi, cos, sin
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, rojo, verde, oro, violeta, gris, cielo, agua,
    menta, arena, rosa, lila, madera, oscuro, linea, naranja, texto,
)

papel = '#fff7e4'
marino = '#164565'
terracota = '#af4725'
selva = '#126354'
ocre = '#d69731'
lavanda = '#7253ab'
claro = '#e7edf4'
tonos = [azul, selva, madera, lavanda]


def leyenda(d, valor, y=165, x=100, color=tinta, tamano=18, ancho=182):
    texto(d, x, y, valor, ancho, color, tamano)


def visto(d, x, y, color=selva, r=10):
    d.path(f'M{x-r} {y} l{.7*r} {.7*r} l{1.45*r} {-1.6*r}', 'none', color, max(3, r*.38))


def persona(d, x, y, color=marino, r=13):
    d.dot(x, y-r, r*.78, color)
    d.path(f'M{x-1.3*r} {y+1.6*r} Q{x-r*1.28} {y} {x} {y} T{x+1.3*r} {y+1.6*r} Z', color)


def dialogo(d, palabra, x=100, y=65, w=156, color=cielo, letra=tinta, tamano=21):
    d.path(f'M{x-w*.36} {y+19} l-4 23 l28 -24 Z', color)
    d.box(x-w/2, y-28, w, 55, color, 16)
    leyenda(d, palabra, y+7, x, letra, tamano, w-9)


def personas(d, n, colores=None, y=100, paso=40, r=12):
    for j in range(n):
        persona(d, 100+paso*(j-(n-1)/2), y, colores[j] if colores else tonos[j%4], r)


def serie(d, n, activos, columnas=4, color=selva, extra=0, ancho=155, alto=103, centro=79):
    filas = (n+columnas-1)//columnas
    paso = min(ancho/(columnas-.12), alto/(filas-.12))
    for j in range(n):
        x = 100+(j%columnas-(columnas-1)/2)*paso
        y = centro+(j//columnas-(filas-1)/2)*paso
        c = color if j < activos else (ocre if j < activos+extra else claro)
        d.box(x-paso*.4, y-paso*.4, paso*.8, paso*.8, c, paso*.19)


def ficha(d, numero, mensaje, color=marino, tamano=40):
    d.box(24, 17, 152, 115, papel, 10, color, 3)
    d.box(24, 17, 152, 29, color, 8)
    for x in [52, 148]:
        d.line(x, 11, x, 28, gris, 7)
    leyenda(d, numero, 103, 100, color, tamano, 138)
    leyenda(d, mensaje)


def libro(d, x=100, y=73, cruz=False, ancho=150, alto=81):
    a, b = ancho/2, alto/2
    for s in [-1, 1]:
        d.path(f'M{x} {y-b+9} Q{x+s*a*.6} {y-b-8} {x+s*a} {y-b} v{alto} Q{x+s*a*.6} {y+b-7} {x} {y+b+9} Z', papel, madera, 3)
        for j in range(3):
            if cruz and s < 0:
                continue
            yy = y-b*.47+j*b*.5
            d.line(x+s*a*.22, yy+4, x+s*a*.78, yy, marino, 3)
    if cruz:
        d.line(x-a*.46, y-b*.5, x-a*.46, y+b*.55, terracota, 5)
        d.line(x-a*.68, y-b*.18, x-a*.24, y-b*.18, terracota, 5)


def barras(d, valores, etiquetas, maximo, colores=tonos):
    paso = 177/len(valores)
    for j, (xv, nombre) in enumerate(zip(valores, etiquetas)):
        color = colores[j%len(colores)]
        x = 11.5+paso*(j+.5)
        y = 134-94*xv/maximo
        d.box(x-paso*.32, y, paso*.64, 134-y, color, 5)
        leyenda(d, xv, y-8, x, color, 21)
        leyenda(d, nombre, 160, x, tinta, 16, paso-4)
    d.line(12, 134, 188, 134, linea, 3)


def tiempo(d, cifras, total, etiquetas, colores=tonos, y=90):
    x = 14
    for j, v in enumerate(cifras):
        ancho = 172*v/total
        d.box(x, y-21, ancho-1, 42, colores[j], 4)
        leyenda(d, etiquetas[j], y+7, x+ancho/2, blanco, 20, ancho-4)
        x += ancho


def camino(d, n, activo, y=85, fondo=selva):
    d.line(25, y, 175, y, linea, 4)
    for k in range(n):
        x = 25+150*k/(n-1)
        d.dot(x, y, 12, fondo if k < activo else claro, fondo, 2)
        if k < activo:
            visto(d, x, y, blanco, 6)


def proyecto(d, n, i):
    if n == 1:
        if not i:
            dialogo(d, '¿Para quién?')
            personas(d, 3, y=137)
        elif i == 1:
            for x in [24, 80]:
                d.box(x, 27, 43, 61, papel, 4, madera, 2)
                for y in [44, 57, 70]:
                    d.line(x+7, y, x+36, y, madera, 3)
            dialogo(d, 'Voz', 145, 105, 71, menta)
        else:
            for j, x in enumerate([42, 100, 158]):
                persona(d, x, 111, tonos[j], 16)
                visto(d, x, 44, tonos[j], 14)
    elif n == 2:
        if not i:
            serie(d, 4, 4, 4)
            leyenda(d, '4 de 4')
        else:
            barras(d, [6, 0, 0] if i == 1 else [1, 1, 1], 'ABC', 6 if i == 1 else 2)
    elif n == 3:
        serie(d, [12, 6, 5][i], [12, 6, 3][i], [4, 3, 5][i], marino if i != 1 else ocre, 2)
        leyenda(d, ['3 × 4 = 12', '2 × 3 = 6', '3 + 2 = 5'][i])
    elif n == 4:
        leyenda(d, ['Reserva', 'Dos tareas', 'Con apoyo'][i], 36)
        if not i:
            tiempo(d, [70], 85, ['70'])
        elif i == 1:
            tiempo(d, [40, 45], 85, ['40', '45'])
        else:
            tiempo(d, [40, 30, 15], 85, ['40', '30', '15'])
        leyenda(d, ['70 min', '85 min', '70 min + 15 min'][i], 150)
    elif n == 5:
        dialogo(d, ['¿Qué busco?', '¿Qué pruebo?', '¿Qué aprendí?'][i], y=46, color=[cielo, menta, arena][i])
        if i != 1:
            persona(d, 100, 126, tonos[i], 20)
        else:
            libro(d, 61, 122, False, 77, 51)
            d.box(125, 102, 53, 46, marino, 6)
            visto(d, 151, 125, blanco, 10)
    elif not i:
        personas(d, 3, y=113, r=17, paso=53)
        dialogo(d, 'Tres listas', y=38)
    else:
        barras(d, [18, 6, 6] if i == 1 else [10, 10, 10], 'ABC', 18)


def discernir(d, n, i):
    if n == 7:
        if i < 2:
            barras(d, [8, 1] if not i else [1, 0], 'AB', 8 if not i else 1)
        else:
            d.dot(100, 81, 58, menta)
            leyenda(d, 'B', 101, color=selva, tamano=56)
            leyenda(d, 'Primer taller', 169)
    elif n == 8:
        leyenda(d, ('Preparación', 'Con revisión', 'Si se añadiera')[i], 40)
        cifras = [[20], [20, 10], [20, 10, 15]][i]
        tiempo(d, cifras, 45, cifras)
        x = 14+172*30/45
        d.line(x, 58, x, 122, terracota, 3)
        leyenda(d, ('20 de 30 min', '30 de 30 min', '45 de 30 min')[i])
    elif n == 9:
        if not i:
            ficha(d, '2', 'turnos', selva)
        elif i == 1:
            leyenda(d, 'Martes', 40, color=terracota, tamano=22)
            d.line(59, 32, 141, 32, terracota, 3)
            d.arrow(100, 60, 100, 100, selva, 4)
            leyenda(d, 'Miércoles', 145, color=selva, tamano=23)
        else:
            dialogo(d, '¿Quién elige?', y=44)
            persona(d, 100, 125, marino, 19)
    elif n == 10:
        if not i:
            serie(d, 10, 4, 5)
            leyenda(d, '4 presentes')
        else:
            serie(d, 6, 5, 3, ocre, 0)
            if i == 2:
                leyenda(d, '?', 113, 154, terracota, 24)
            leyenda(d, ['','5 avisos tardíos', '1 por aclarar'][i])
    elif n == 11:
        if not i:
            ficha(d, '40', 'asistentes al inicio')
        else:
            serie(d, 8, [0, 3, 5][i], 4)
            leyenda(d, ['','3 de 8', '5 de 8'][i])
    else:
        if not i:
            serie(d, 3, 2, 3)
            leyenda(d, '2 listas de 3')
        elif i == 1:
            dialogo(d, '3.ª lámina', y=45)
            personas(d, 3, y=126)
        else:
            dialogo(d, '¿Te serviría?', y=45, color=menta)
            persona(d, 100, 125, selva, 20)


def familia(d, n, i):
    if n == 13:
        if i == 2:
            ficha(d, '6:00', 'Pueden participar', selva)
        else:
            leyenda(d, '5:45', 31, 35)
            leyenda(d, '6:00', 31, 100)
            leyenda(d, '6:15', 31, 165)
            for j in [0, 1]:
                x = 35 if i or not j else 100
                y = 61+j*46
                d.box(x, y, 65, 34, tonos[j], 5)
                leyenda(d, '15', y+23, x+32, blanco)
            d.line(100, 38, 100, 153, terracota, 2)
    elif n == 14:
        ficha(d, ['17:00', '16:00', '15:00'][i], ['Propuesta', 'Cierre', '1 h de margen'][i], [marino, terracota, selva][i])
    elif n == 15:
        if i < 2:
            dialogo(d, ['2008', '2010'][i], y=44, color=[cielo, menta][i])
            persona(d, 100, 125, tonos[i], 19)
        else:
            libro(d, 100, 58)
            leyenda(d, 'Préstamo', 133)
            leyenda(d, '2010', 163, color=selva, tamano=25)
    elif n == 16:
        if i == 1:
            dialogo(d, '¿Cómo seguir?', y=43)
            personas(d, 2, y=125, r=16, paso=65)
        else:
            for j in range(4):
                x = 37+42*j
                d.box(x-16, 30, 32, 42, cielo if not i or j%2 == 0 else menta, 4)
                leyenda(d, j+1, 57, x)
                persona(d, x, 111, marino if not i or j%2 == 0 else selva)
            leyenda(d, ['4 de un hermano', '', '2 y 2'][i])
    elif n == 17:
        if not i:
            dialogo(d, '¿Pasos 4 y 5?', y=45)
            persona(d, 99, 125, marino, 19)
        elif i == 1:
            for j in range(6):
                y = 22+j*26
                d.box(24, y-10, 151, 23, arena if j in [3, 4] else claro, 5)
                leyenda(d, j+1, y+7, 43, tinta, 15)
                d.line(71, y+1, 155, y+1, madera if j in [3, 4] else gris, 3)
        else:
            dialogo(d, '¿Así te sirve?', y=43, color=menta)
            personas(d, 2, y=125, r=18, paso=70)
    else:
        if i < 2:
            serie(d, 8, [6, 8][i], 4, tonos[i])
            leyenda(d, ['6 de 8', '8 de 8'][i])
        else:
            barras(d, [6, 8], ['Semana 1', 'Semana 2'], 8)
            y = 134-94*7/8
            d.line(12, y, 33, y, terracota, 3)
            d.line(79, y, 188, y, terracota, 3)
            leyenda(d, '7', y-5, 100, terracota, 17)


def escuela(d, n, i):
    if n == 19:
        d.box(31, 20, 139, 46, cielo, 10)
        leyenda(d, 'Útiles', 49)
        if i == 0:
            d.box(25, 82, 150, 30, rosa, 6)
            leyenda(d, 'Constancia', 103, color=terracota)
            d.arrow(100, 154, 100, 117, terracota, 4)
        elif i == 1:
            d.arrow(100, 139, 100, 75, selva)
            leyenda(d, 'Patio')
        else:
            leyenda(d, 'Oración', 116)
            leyenda(d, 'voluntaria', 140, color=selva)
    elif n == 20:
        if not i:
            dialogo(d, '¿Qué prefieres?', y=47)
            personas(d, 2, y=128, r=16, paso=65)
        elif i == 1:
            d.box(18, 21, 162, 107, papel, 5, madera, 3)
            d.path('M34 50 L93 50 V98 H151', 'none', azul, 4)
            d.dot(34, 50, 9, marino)
            d.star(151, 98, 15)
            leyenda(d, 'Dos lugares')
        else:
            libro(d, 100, 63, True)
            leyenda(d, 'Interpretar', 150)
    elif n == 21:
        cantidad = [4, 3, 3][i]
        for j in range(10):
            x, y = 32+34*(j%5), 49+42*(j//5)
            activo = j in [range(4), range(4, 7), range(7, 10)][i]
            d.box(x-14, y-16, 28, 32, tonos[i] if activo else claro, 4)
        leyenda(d, f'{cantidad} de 10', 146, color=tonos[i], tamano=24)
    elif n == 22:
        k = [8, 6, 4][i]
        for j in range(10):
            x, y = 32+34*(j%5), 40+55*(j//5)
            c = tonos[i] if j < k else linea
            d.box(x-12, y-17, 24, 24, c, 4)
            d.line(x-11, y+7, x-11, y+19, c, 3)
            d.line(x+11, y+7, x+11, y+19, c, 3)
        leyenda(d, ['8 por aporte', '6 por acceso', '4 restantes'][i])
    elif n == 23:
        d.line(100, 155, 100, 91, azul, 8)
        for j in [0, 1]:
            x = 43+114*j
            d.line(100, 91, x, 37, selva if i == 2 and j else linea, 7)
            d.box(x-24, 12, 48, 23, menta if j else claro, 4)
        if not i:
            d.dot(100, 154, 13, marino)
        if i == 1:
            leyenda(d, '?', 57, color=terracota, tamano=33)
        if i == 2:
            d.arrow(112, 120, 171, 61, selva, 4)
    else:
        ficha(d, ['Mar', 'Mié', 'Jue'][i], ['Prueba', 'Corrección', 'Impresión'][i], tonos[i])


def servicio(d, n, i):
    if n == 25:
        ficha(d, ['S/ 900', 'S/ 740', 'S/ 160'][i], ['Fondo inicial', 'Remuneración', 'Saldo libre'][i], tonos[i])
    elif n == 26:
        dialogo(d, ['Bienvenida', 'Tus datos', '¿Qué sugieres?'][i], 100, 42, 166, [cielo, menta, arena][i])
        personas(d, i+2, y=115, r=14)
        leyenda(d, ['Orientación', 'Reserva', 'Voz y decisión'][i])
    elif n == 27:
        if i == 1:
            d.box(15, 42, 82, 80, papel, 7, madera, 3)
            for a in [63, 80, 97]:
                d.line(30, a, 82, a, madera, 4)
            d.box(112, 25, 65, 112, claro, 11, marino, 5)
            d.dot(145, 123, 5, marino)
            leyenda(d, 'Aa', 88, 144, marino, 30)
            leyenda(d, 'Dos formatos')
        else:
            serie(d, 20, 6-2*i, 5, terracota)
            leyenda(d, f'{6-2*i} con dificultad')
    elif n == 28:
        if not i:
            libro(d, 63, 54, False, 100, 43)
            libro(d, 135, 101, False, 100, 53)
            leyenda(d, 'Dos duraciones')
        elif i == 1:
            for j, palabra in enumerate(['Leer', 'Escuchar', 'Parar']):
                d.box(28, 18+j*50, 144, 40, (cielo, menta, arena)[j], 9)
                leyenda(d, palabra, 45+j*50)
        else:
            persona(d, 100, 81, marino, 24)
            d.dot(100, 79, 61, 'none', selva, 5)
            leyenda(d, 'Vida privada')
    elif n == 29:
        serie(d, 5, [5, 2, 2][i], 5, [marino, selva, selva][i], 3 if i == 2 else 0)
        leyenda(d, ['5 días en total', '2 cubiertos', '3 por gestionar'][i])
    else:
        inicio, fin = [(0, 30), (0, 25), (15, 40)][i]
        color = [marino, selva, terracota][i]
        d.line(19, 96, 181, 96, linea, 3)
        d.box(19+4*inicio, 70, (fin-inicio)*4, 24, color, 5)
        d.line(139, 42, 139, 111, marino, 3)
        leyenda(d, '16:15', 34, 139, marino, 18)
        leyenda(d, ['15:45', '15:45', '16:00'][i], 133, 39+inicio*3, gris, 16)
        leyenda(d, ['16:15', '16:10', '16:25'][i], 161, min(19+fin*4, 167), color, 19)


def flor(d, x, y, color):
    d.line(x, y, x, y+52, selva, 4)
    for j in range(6):
        a = j*pi/3
        d.dot(x+13*cos(a), y+13*sin(a), 9, color)
    d.dot(x, y, 9, madera)


def creacion(d, n, i):
    if n == 31:
        d.path('M9 113 L36 43 L58 66 L90 17 L131 76 L149 55 L192 114 V137 H9 Z', menta)
        d.path('M90 35 Q52 69 102 74 T73 104 Q39 112 113 134', 'none', azul, 8)
        for j in range(4-2*i):
            persona(d, [33, 66, 125, 157][j+i], 64+i*26, marino, 9)
        if i == 2:
            leyenda(d, '?', 121, 131, terracota, 36)
        leyenda(d, ['4 invitaciones', '2 invitaciones', 'Sin invitación'][i])
    elif n == 32:
        if i < 2:
            d.box(15, 129, 170, 10, menta)
            for j in range(3):
                flor(d, 40+60*j, 78+6*(j%2), [oro, rosa, lila][j])
            if i:
                for x in [57, 153]:
                    d.dot(x-6, 20, 9, agua)
                    d.dot(x+6, 20, 9, agua)
                    d.oval(x, 33, 16, 9, oro)
                    d.line(x-5, 26, x-5, 40, marino, 3)
                    d.line(x+4, 26, x+4, 40, marino, 3)
        else:
            libro(d)
        leyenda(d, ['Cuidado local', 'Polinización', 'Relato ilustrado'][i])
    elif n == 33:
        if not i:
            d.path('M104 55 Q67 19 37 46 Q63 75 104 55 L125 14', selva, selva, 4)
            d.path('M104 55 C51 76 81 130 103 143 C139 115 148 71 104 55 Z', oro, madera, 3)
            for s in [-1, 1]:
                d.path(f'M104 55 Q{104+25*s} 88 103 143', 'none', madera, 3)
            leyenda(d, 'Cacao')
        elif i == 1:
            libro(d)
            leyenda(d, 'Reserva Yanesha')
        else:
            ficha(d, '100', 'En 9 regiones')
    elif n == 34:
        serie(d, 20, [12, 5, 3][i], 5, tonos[i])
        leyenda(d, ['12 de 20', '5 de 20', '3 de 20'][i])
    elif n == 35:
        for j in range(12):
            x, y = 34+j%4*44, 41+(j//4)*43
            c = selva if j < (12 if i == 0 else 8) else (linea if i == 1 else ocre)
            r = 7 if i == 2 and j >= 8 else 13
            d.line(x, y+13, x, y+3, madera if c != linea else linea, 4)
            d.dot(x, y+6-r, r, c)
        leyenda(d, ['12 con sombra', '8 conservados', '4 por crecer'][i])
    else:
        if i == 2:
            d.path('M100 15 C75 55 51 73 61 109 Q100 168 139 109 C149 73 125 55 100 15 Z', agua, azul, 4)
            leyenda(d, 'Agua', 98, 100, marino, 20)
            leyenda(d, 'Tratamiento')
        else:
            ficha(d, ['Podría', 'Al año'][i], ['Posibilidad', 'Aproximación'][i], tonos[i], 32)


def comunidad(d, n, i):
    if n == 37:
        if not i:
            d.path('M13 59 L100 16 L187 59 Z', marino)
            for a in [35, 78, 122, 165]:
                d.box(a-10, 63, 20, 66, cielo, 2, marino, 2)
            d.box(15, 130, 170, 9, marino, 2)
        elif i == 1:
            libro(d)
        else:
            personas(d, 4, y=90, r=15)
        leyenda(d, ['Sala pública', 'Lectura', 'Acceso libre'][i])
    elif n == 38:
        serie(d, 60, [60, 42, 35][i], 10, tonos[i], ancho=179)
        leyenda(d, ['60 invitaciones', '42 inicios', '35 al cierre'][i])
    elif n == 39:
        d.dot(65, 86, 55, cielo, azul, 3)
        d.dot(135, 86, 55, arena, madera, 3)
        d.path('M100 43.57 A55 55 0 0 0 100 128.43 A55 55 0 0 0 100 43.57 Z', menta, selva, 2)
        for j, valor in enumerate([13, 5, 9]):
            leyenda(d, valor, 94, [47, 100, 153][j], tinta if i == j else gris, 25 if i == j else 17)
        leyenda(d, 'A', 24, 54, marino)
        leyenda(d, 'B', 24, 146, madera)
        leyenda(d, ['13 solo en A', '5 en común', '9 solo en B'][i])
    elif n == 40:
        if i < 2:
            personas(d, 3, [selva, selva, selva] if not i else [selva, linea, linea], y=94, paso=51, r=17)
            leyenda(d, ['3 grupos', '1 grupo'][i])
        else:
            dialogo(d, 'Los tres', y=39, w=133)
            dialogo(d, 'Solo uno', x=120, y=112, w=128, color=arena)
    elif n == 41:
        if not i:
            d.dot(100, 74, 57, rosa)
            for x in [83, 117]:
                d.box(x-9, 46, 18, 56, terracota, 3)
        else:
            serie(d, 3, 2, 3, selva, i-1)
        leyenda(d, ['En pausa', '2 revisiones', '1 pendiente'][i])
    else:
        if i < 2:
            dialogo(d, ['Cercanía', 'Iniciativa'][i], y=56, color=[cielo, menta][i])
            persona(d, 68, 122, tonos[i], 12)
            leyenda(d, ['Institución', 'Aula'][i])
        else:
            ficha(d, '?', 'Sin constancia', terracota)


def evaluar(d, n, i):
    if n == 43:
        if not i:
            d.path('M42 133 Q136 92 74 78 T144 19', 'none', arena, 22)
            personas(d, 2, y=81, r=15)
        elif i == 1:
            d.oval(100, 93, 88, 44, madera)
            d.oval(100, 87, 71, 32, papel)
            for x in [75, 126]:
                d.oval(x, 79, 21, 16, oro)
                d.line(x, 69, x-6, 76, blanco, 3)
        else:
            d.arrow(40, 47, 153, 47, selva, 5)
            personas(d, 4, y=106)
        leyenda(d, ['Conversar', 'Partir el pan', 'Jerusalén'][i])
    elif n == 44:
        d.box(33, 15, 134, 122, papel, 6, marino, 2)
        for j in range(3):
            y = 46+31*j
            if i == 1:
                d.box(50, y-6, 51, 12, marino, 3)
            elif i == 0:
                visto(d, 59, y, r=7)
            else:
                d.box(51, y-7, 31*(j+1), 14, tonos[j], 4)
            if i < 2:
                d.line(107 if i else 79, y, 147, y, linea, 4)
        leyenda(d, ['Tareas', 'Sin nombres', 'Resumen'][i])
    elif n == 45:
        personas(d, 2, [azul, selva], y=104, paso=80, r=21)
        for j in range(2):
            if j*2 == i or i == 1:
                visto(d, 60+j*80, 35, tonos[j])
        leyenda(d, ['Explica Alba', 'Dos voces', 'Otra persona'][i])
    elif n == 46:
        for j in range(3):
            c = rosa if i == 0 else (menta if j < 2 else arena)
            d.box(27, 13+j*47, 146, 38, c, 6)
            leyenda(d, ['Corte', 'Turno devuelto', '¿Se devolvió?'][0 if not i else (1 if j < 2 else 2)], 39+j*47, tamano=16, ancho=138)
        leyenda(d, ['3 interrupciones', '2 reparadas', '1 pendiente'][i])
    elif n == 47:
        if i < 2:
            serie(d, 30, [30, 22][i], 6, tonos[i])
            leyenda(d, ['30 en total', '22 completas'][i])
        else:
            barras(d, [5, 3], ['Derivadas', 'Sin revisar'], 5, [madera, lavanda])
    else:
        if not i:
            personas(d, 3, y=111)
            dialogo(d, 'Comunicar', y=45)
            leyenda(d, 'Servicio')
        elif i == 1:
            serie(d, 8, 4, 4, selva, 4)
            leyenda(d, '2 formatos de 4')
        else:
            for j in range(2):
                tiempo(d, [12, 8], 20, ['12', '8'], y=46+58*j)
            leyenda(d, '40 min en total')


def servicio9(codigo):
    numero = int(codigo)
    rotulos, pie = titulos[numero]
    ilustrar = (proyecto, discernir, familia, escuela, servicio, creacion, comunidad, evaluar)[(numero-1)//6]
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


titulos = {1: (['Propósito', 'Medios', 'Comprobación'], 'Un propósito, dos medios y tres secciones'),
 2: (['Modelo', 'Decisiones', 'Nueva versión'], 'Resultado del trabajo y aprendizaje personal'),
 3: (['Libros', 'Rótulos', 'Turnos'], 'Cinco aportes sin compras'),
 4: (['Disponible', 'Necesario', 'Reparto'], 'El tiempo que falta debe acordarse'),
 5: (['Escucha', 'Exploración', 'Decisión'], 'Acompañar una elección sin adelantarla'),
 6: (['Encargo', 'Borrador', 'Revisión'], 'Una cartelera para tres propuestas'),
 7: (['Mensajes', 'Acceso previo', 'Prioridad'], 'Quién pide y quién aún espera'),
 8: (['Preparar', 'Verificar', 'Decidir'], 'Treinta minutos para cumplir la promesa'),
 9: (['Confirmar', 'Corregir', 'Descartar'], 'Tres afirmaciones, tres tratamientos'),
 10: (['Registro', 'Dato nuevo', 'Pregunta'], 'La segunda nota modifica la primera lectura'),
 11: (['Convocatoria', 'Comienzo', 'Al mes'], 'Tres datos sobre una misma experiencia'),
 12: (['Pendiente', 'Acuerdo', 'Apoyo'], 'Una entrega con fecha y un cuidado sin presión'),
 13: (['En serie', 'En paralelo', 'Encuentro'], 'Preparar juntos para poder estar'),
 14: (['Propuesta', 'Dato', 'Cambio'], 'Una observación revisa el horario'),
 15: (['Recuerdo A', 'Recuerdo B', 'Documento'], 'Dos fechas y una práctica que continúa'),
 16: (['Trabajo previo', 'Regreso', 'Acuerdo'], 'Acoger y reconocer a la vez'),
 17: (['Pista', 'Respuesta', 'Revisión'], 'De una petición concreta a un apoyo'),
 18: (['Semana 1', 'Semana 2', 'Revisión'], 'Crecer con un criterio y un límite'),
 19: (['Barrera', 'Cambio', 'Elección'], 'La ayuda tiene su propia puerta'),
 20: (['Invitación', 'Alternativa', 'Criterio'], 'La misma pregunta en dos formatos'),
 21: (['Comprensión', 'Razones', 'Alternativa'], 'Diez puntos para un análisis'),
 22: (['Reserva inicial', 'Necesidad', 'Resto'], 'Diez lugares cerca del escenario'),
 23: (['Entrada', 'Patio', 'Mesa'], 'Una indicación antes de elegir el pasillo'),
 24: (['Martes', 'Miércoles', 'Jueves'], 'Una capacidad que llega a tiempo'),
 25: (['Fondo', 'Pago debido', 'Disponible'], 'Un presupuesto con obligaciones previas'),
 26: (['Acoger', 'Proteger', 'Taller común'], 'Del ingreso a una decisión compartida'),
 27: (['Primera ayuda', 'Prevención', 'Seguimiento'], 'Dos niveles de respuesta educativa'),
 28: (['Ofrecer', 'Elegir', 'Cuidar'], 'Un diseño de aula con límites claros'),
 29: (['Necesidad', 'Apoyo', 'Gestión'], 'Cinco días de necesidad y dos de apoyo'),
 30: (['Límite', 'Opción viable', 'Opción tardía'], '¿El horario deja margen para volver?'),
 31: (['Sector alto', 'Sector medio', 'Sector bajo'], 'Una cuenca con una voz pendiente'),
 32: (['Hábitat', 'Regreso', 'Alcance'], 'Una escena que invita a mirar más'),
 33: (['Atlas', 'Libro', 'Noticia'], 'Planta, territorio y alcance de la noticia'),
 34: (['En uso', 'Pendientes', 'Residuos'], 'Tres estados en un inventario de papel'),
 35: (['Situación', 'Diseño', 'Futuro'], 'Lo inmediato y lo que necesita tiempo'),
 36: (['Certeza', 'Periodo', 'Concepto'], 'Una estimación requiere tres precisiones'),
 37: (['Municipio', 'Cooperación', 'Comunidad'], 'Responsabilidades propias y una tarea común'),
 38: (['Invitación', 'Inicio', 'Cierre'], 'Etapas distintas del voluntariado simulado'),
 39: (['Solo A', 'En ambos', 'Solo B'], 'El cruce evita contar dos veces'),
 40: (['Acuerdo', 'Oración', 'Texto'], 'Dos acciones con alcances distintos'),
 41: (['Decisión', 'En papel', 'Pendiente'], 'Qué puede seguir y qué debe esperar'),
 42: (['Mensaje', 'Propuesta', 'Registro'], 'Distinguir gesto, propósito y cumplimiento'),
 43: (['Camino', 'Mesa', 'Regreso'], 'Volver a la comunidad con una pregunta nueva'),
 44: (['Rendir cuentas', 'Proteger', 'Integrar'], 'Informar sin exponer a las personas'),
 45: (['Demostración', 'Práctica', 'Relevo'], 'Tres encuentros para un relevo real'),
 46: (['Registro', 'Reparación', 'Pendiente'], 'Qué se puede observar en una reunión'),
 47: (['Recibidas', 'Resueltas', 'Por cerrar'], 'Del lema a un seguimiento verificable'),
 48: (['Convicción', 'Promesa', 'Acción'], 'Lo que Lucía cree, dice y hace')}
