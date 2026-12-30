"""Esquemas de geometría y medida de tercer grado con el lienzo de Kantu."""
from math import cos, pi, sin

from figures import (B, SVG, blue, gold, gray, ink, mint, red, violet, white)


def _polygon(s, vertices, fill, edge=ink, points=True):
    xy = " L ".join(f"{x:.1f} {y:.1f}" for x, y in vertices)
    s.path(f"M{xy} Z", fill, edge, 4)
    if points:
        for x, y in vertices:
            s.dot(x, y, 7, gold, ink, 2)


def _grid(s, x, y, columns, rows, unit):
    s.box(x, y, unit * columns, unit * rows, white, 0)
    for i in range(columns + 1):
        s.line(x + i * unit, y, x + i * unit, y + rows * unit, "#acc5d9", 1.8)
    for j in range(rows + 1):
        s.line(x, y + j * unit, x + columns * unit, y + j * unit, "#acc5d9", 1.8)


def _dash(s, x1, y1, x2, y2, color=red):
    s.elem("line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=color,
           stroke_width=4, stroke_dasharray="9 6")


def _cylinder(s, x, y, width, height):
    radius = width / 2
    s.oval(x, y + height, radius, 16, "#189a92")
    s.box(x - radius, y, width, height, "#189a92", 0)
    s.box(x - radius + 12, y + 7, 12, height - 8, "#5ed6bf", 5)
    s.oval(x, y, radius, 16, "#9be8db")


def _cone(s, x, y, width, height):
    s.oval(x, y + height, width / 2, 16, "#ed7b46")
    s.path(f"M{x - width/2} {y + height} L{x} {y} L{x + width/2} {y + height} Z",
           "#ed7b46")
    s.path(f"M{x - width/2+10} {y+height-2} L{x} {y+12} L{x-width/2+29} {y+height+5} Z",
           "#ffb05d")


def _tiles(s, x, y, rows, side, color):
    for j, row in enumerate(rows):
        for i, value in enumerate(row):
            if value:
                s.box(x+i*side, y+j*side, side, side, color if value == 1 else gold, 0, ink, 2)


def geo3(code):
    """Devuelve un SVG para el problema resuelto identificado por su número."""
    n = int(code)
    s = SVG(0)
    s.box(20, 14, 680, 237, white, 20)
    box, line, tx, circle, cap = s.box, s.line, s.text, s.dot, s.cap
    if n == 1:
        _polygon(s, [(65, 92), (144, 34), (223, 92), (195, 182), (93, 182)], B[1])
        s.path("M314 182 L283 92 L360 34 L437 92 L414 160", "none", violet, 5)
        s.path("M506 178 L506 96 Q580 -22 654 96 L654 178 Z", B[3], red, 5)
        for x, title in [(144, "A · Cerrado"), (360, "B · Abierto"), (580, "C · Con curva")]:
            tx(x, 228, title, 24, w=195)
        cap("Solo A se cierra con lados rectos")
    elif n == 2:
        reg = [(197+86*cos(i*pi/3), 117+86*sin(i*pi/3)) for i in range(6)]
        _polygon(s, reg, B[0], blue)
        _polygon(s, [(404, 83), (495, 34), (609, 65), (644, 137), (542, 192), (435, 170)], B[1], mint)
        tx(197, 127, "6", 37)
        tx(524, 125, "6", 37)
        tx(197, 230, "Regular", 26)
        tx(524, 230, "Irregular", 26)
        cap("Dos hexágonos, seis vértices en cada uno")
    elif n == 3:
        _polygon(s, [(65, 114), (161, 42), (257, 114)], B[3], red)
        _polygon(s, [(65, 141), (257, 141), (257, 224), (65, 224)], B[1], mint)
        s.arrow(298, 132, 396, 132)
        _polygon(s, [(446, 114), (542, 42), (638, 114), (638, 197), (446, 197)], B[1])
        s.path("M449 114 L542 46 L635 114 Z", B[3])
        _dash(s, 448, 114, 636, 114, gray)
        cap("La unión queda dentro · 5 lados exteriores")
    elif n == 4:
        for k, (x, label) in enumerate(((97, "Corte vertical"), (425, "Corte horizontal"))):
            cells = ([[1, 1, 0, 0, 0]]*2 + [[1, 1, 2, 2, 2]]*2 if k == 0
                     else [[2, 2, 0, 0, 0]]*2 + [[1, 1, 1, 1, 1]]*2)
            _tiles(s, x, 36, cells, 39, "#81d8c4")
            _dash(s, x+78, 114, x if k else x+78, 114 if k else 192)
            tx(x+97, 229, label, 24)
        cap("La misma forma · Dos maneras de separarla")
    elif n == 5:
        _cylinder(s, 150, 55, 128, 119)
        _cone(s, 361, 31, 145, 144)
        circle(570, 113, 77, blue)
        s.oval(546, 85, 22, 17, "#a1d6ff")
        for x, label in [(150, "Cilindro · 2"), (361, "Cono · 1"), (570, "Esfera · 0")]:
            tx(x, 230, label, 24)
        cap("Contamos las bases planas circulares")
    elif n == 6:
        _cone(s, 121, 57, 122, 98)
        tx(223, 148, "+", 40)
        _cylinder(s, 324, 77, 122, 103)
        s.arrow(419, 132, 479, 132)
        _cylinder(s, 580, 118, 122, 103)
        _cone(s, 580, 20, 122, 98)
        circle(581, 172, 23, B[0], ink, 3)
        cap("Dos bases en contacto quedan ocultas")
    elif n == 7:
        circle(184, 126, 83, blue)
        s.oval(157, 98, 23, 16, "#a1d6ff")
        _dash(s, 101, 126, 267, 126, white)
        s.arrow(316, 126, 399, 126)
        for sy, color, flip in [(89, violet, 1), (161, mint, -1)]:
            s.path(f"M436 {sy} C436 {sy-86*flip} 602 {sy-86*flip} 602 {sy} Z", color)
            s.oval(519, sy, 83, 16, B[2 if flip == 1 else 1])
            s.elem("ellipse", cx=519, cy=sy, rx=83, ry=16, fill="none", stroke=color, stroke_width=3)
        cap("Dos mitades iguales de una esfera")
    elif n in (8, 9):
        _grid(s, 180, 24, 10, 6, 36)
        if n == 8:
            pts = [(216, 60), (324, 96), (288, 204)]
            reflected = [(720-x, y) for x, y in pts]
            _dash(s, 360, 19, 360, 245)
            for (x, y), (xx, yy) in zip(pts, reflected):
                _dash(s, x, y, xx, yy, gray)
            cap("Igual distancia a la izquierda y a la derecha")
        else:
            pts = [(252, 60), (468, 60), (468, 96), (252, 96)]
            reflected = [(x, 264-y) for x, y in pts]
            _dash(s, 162, 132, 558, 132)
            for (x, y), (xx, yy) in zip(pts[:2], reflected[:2]):
                _dash(s, x, y, xx, yy, gray)
            cap("El reflejo queda al otro lado del eje horizontal")
        _polygon(s, pts, B[0], blue)
        _polygon(s, reflected, B[1], mint)
    elif n == 10:
        for i, (x, w, h) in enumerate([(199, 224, 130), (525, 154, 154)]):
            y = 115
            box(x-w/2, y-h/2, w, h, B[i], 0, [blue, mint][i], 4)
            _dash(s, x-w/2-11, y, x+w/2+11, y)
            _dash(s, x, y-h/2-10, x, y+h/2+10)
            if i:
                _dash(s, 448, 38, 602, 192)
                _dash(s, 448, 192, 602, 38)
            tx(x, 233, ["2 ejes", "4 ejes"][i], 26)
        cap("Cada eje permite doblar y hacer coincidir")
    elif 11 <= n <= 15:
        # En el croquis las letras identifican columnas y los números identifican filas.
        c = lambda i: 67 + 52 * i
        r = lambda j: 276 - 52 * j
        _grid(s, c(0), r(5), 7, 4, 52)
        for i, label in enumerate("ABCDEFG"):
            tx(c(i+.5), 245, label, 19)
        for j in range(1, 5):
            tx(47, r(j+.5)+7, 5-j, 19)
        plans = {
            11: ([(1, 2, "Escuela"), (4, 2, "Plaza"), (4, 0, "Posta")], [], "Plaza en E3 · Posta en E1"),
            12: ([(1, 1, "Mercado"), (5, 3, "Parque"), (5, 1, "Teatro")], [],
                 "Fila del mercado y columna del parque"),
            13: ([(0, 3, "Inicio"), (3, 1, "Museo"), (5, 1, "Biblioteca")],
                 [(0, 3), (3, 3), (3, 1), (5, 1)], "3 a la derecha, 2 arriba y 2 a la derecha"),
            14: ([(0, 3, "Escuela"), (3, 0, "Fuente"), (6, 3, "Cancha")],
                 [(0, 3), (0, 0), (3, 0), (6, 0), (6, 3)], "Por la fuente se recorren 12 pasos"),
            15: ([(1, 3, "Aula"), (5, 3, "Jardín"), (5, 0, "Salón")],
                 [(1, 3), (5, 3), (5, 0)], "7 tramos de 10 metros = 70 metros"),
        }
        marks, route, caption = plans[n]
        def pos(i, j):
            return c(i+.5), r(4.5-j)
        if n in (11, 12):
            for i in (0, 1):
                _dash(s, *pos(*marks[i][:2]), *pos(*marks[1 if n==11 and i==0 else 2][:2]), gray)
        for a, b in zip(route, route[1:]):
            x, y = pos(*a)
            xx, yy = pos(*b)
            dx, dy = (xx-x)/max(1,abs(xx-x)), (yy-y)/max(1,abs(yy-y))
            s.arrow(x+11*dx, y+11*dy, xx-22*dx, yy-22*dy, blue, 5)
        if n == 14:
            _dash(s, *pos(0, 3), *pos(6, 3), gray)
        for i, (col, row, label) in enumerate(marks):
            for x, y in (pos(col, row), (477, 62 + i*69)):
                if i == 0:
                    circle(x, y, 13, red, ink, 2)
                elif i == 1:
                    box(x-12, y-12, 24, 24, mint, 0, ink, 2)
                else:
                    s.star(x, y, 17)
            tx(507, 70+i*69, label, 26, ink, True, 166, "start")
        cap(caption)
    elif n == 16:
        box(64, 118, 592, 104, "#fff0c8", 9, "#a66a11", 3)
        for i in range(13):
            x = 84 + 46*i
            line(x, 120, x, 157, ink, 3)
            tx(x, 198, i, 24)
            if i != 12:
                line(x+23, 120, x+23, 137, ink, 2)
        box(222, 56, 368, 32, mint, 3)
        for x in (222, 590):
            _dash(s, x, 49, x, 151)
        cap("De 3 cm a 11 cm hay 8 cm")
    elif n == 17:
        for j, count in enumerate((4,2)):
            for k in range(count):
                width = 560/count
                x, y = 80+k*width, 48+95*j
                box(x, y, width, 65, B[j], 0, [blue, mint][j], 3)
                tx(x+width/2, y+42, f"{40//count} cm", 24)
        cap("4 tramos de 10 cm o 2 tramos de 20 cm")
    elif n == 18:
        for i in range(3):
            x = 66+i*196
            box(x, 70, 196, 96, B[i], 0, ink, 3)
            tx(x+98, 129, "1 m", 33, [blue,mint,violet][i])
            line(x, 181, x, 211, ink, 3)
        line(654, 181, 654, 211, ink, 3)
        line(66, 196, 654, 196, ink, 3)
        cap("Tres referencias de un metro en fila")
    elif n == 19:
        _polygon(s, [(160,197), (360,47), (560,197)], B[1], mint)
        tx(225, 102, "5 cm", 28)
        tx(492, 102, "? cm", 28)
        tx(360, 236, "8 cm", 28)
        cap("Contorno de 18 cm · Busco el lado que falta")
    elif n == 20:
        for j in range(2):
            box(198+162*j, 39, 162, 162, B[j], 0)
            tx(279+162*j, 236, "3 cm", 25)
        box(198,39,324,162,"none",0,blue,5)
        _dash(s,360,39,360,201)
        tx(138,130,"3 cm",25)
        tx(582,130,"3 cm",25)
        cap("La línea interior no pertenece al borde")
    elif n == 21:
        for x, width, label, color in [(106,4,"A · 12", "#9abff7"), (417,5,"B · 15", "#71d5bd")]:
            _tiles(s, x, 39, [[1]*width]*3, 49, color)
            tx(x+width*24.5, 228, label, 27)
        cap("B ocupa tres baldosas más que A")
    elif n == 22:
        _tiles(s, 71, 68, [[1,1,1,2]]*3, 45, "#81d8c4")
        s.arrow(280,134,350,134)
        _tiles(s, 384, 68, [[1,1,1,2,2,2], [1,1,1], [1,1,1]], 45, "#81d8c4")
        cap("Muevo 3 piezas · Siguen siendo 12 en total")
    elif n == 23:
        for k, (x, w, h, count) in enumerate([(100,72,170,4),(381,162,110,6)]):
            y = 205-h
            s.path(f"M{x} {y} v{h} h{w} v-{h}", "#9de2f8", blue, 4)
            line(x, y, x+w, y, mint, 3)
            for i in range(count):
                xx,yy = x+w+35+39*(i%3),86+58*(i//3)
                s.path(f"M{xx} {yy} l5 31 h19 l5 -31 Z", "#9de2f8", blue, 3)
            tx(x+w+81, 211, f"{count} vasos", 23)
        cap("Comparamos con el mismo vaso lleno")
    elif n == 24:
        for x, n_units, color in [(161,5,blue), (443,2,mint), (586,3,mint)]:
            h = n_units*31
            box(x-54, 214-h, 108, h, B[1 if color == mint else 0], 0)
            for j in range(n_units):
                line(x-54, 214-31*j, x+54, 214-31*j,color,2)
            line(x-54, 214-h, x+54, 214-h,color,3)
            s.path(f"M{x-54} 41 V214 H{x+54} V41","none",ink,4)
            circle(x, 214-h/2, 20, white)
            tx(x, 223-h/2, n_units, 27, ink)
        s.arrow(262,130,345,130)
        cap("Sin derramar · 5 vasos = 2 vasos + 3 vasos")
    else:
        raise ValueError(f"No existe el esquema de geometría {code}")
    return s.out()
