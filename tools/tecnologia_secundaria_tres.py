"""Vistas del montaje, mediciones y esquemas de Tecnología de tercero de secundaria."""
from figures import SVG, B, ink, gray, white, blue, mint, red, gold, violet
from cantidad_secundaria_tres import cantidad9


def tec9(figura):
    _, tipo, *datos = figura.split()
    clases = ('canal', 'alero', 'rotor', 'funda', 'senales', 'telar', 'balancita', 'rampa')
    if tipo not in clases:
        return cantidad9(figura)
    modo, nombre1, valor1, nombre2, valor2, pie = (dato.replace('_', ' ') for dato in datos)
    modo = int(modo)
    s = SVG(clases.index(tipo) % 5)
    s.box(20, 16, 380, 231, white, 20)
    for fila, (nombre, valor, color) in enumerate(((nombre1, valor1, blue), (nombre2, valor2, mint))):
        y = 16 + 121 * fila
        s.box(416, y, 284, 110, white, 20)
        s.text(558, y + 39, nombre, 25, color, w=258)
        s.text(558, y + 84, valor, 35, ink, w=254)

    def dimension(inicio, fin, y, etiqueta, color=gray):
        s.line(inicio, y, fin, y, color, 3)
        for x in (inicio, fin):
            s.line(x, y - 6, x, y + 6, color, 3)
        s.text((inicio + fin) / 2, y + 30, etiqueta, 24, color, w=fin-inicio+12)

    def trazo(puntos, color=blue, grosor=5):
        for a, b in zip(puntos, puntos[1:]):
            s.line(*a, *b, color, grosor)

    if tipo == 'canal':
        if modo == 1:
            s.path('M46 40 L160 102 L154 115 L40 53 Z', gold, ink, 3)
            trazo([(128, 123), (128, 140), (265, 153), (265, 129)], mint, 7)
            trazo([(259, 140), (259, 155), (357, 164)], blue, 7)
            s.arrow(153, 106, 237, 119)
            s.arrow(278, 132, 368, 141, blue)
            for x, y, c in [(108, 132, blue), (262, 167, mint)]:
                for t in range(y, 197, 17):
                    s.dot(x, t, 4.5, c)
                s.box(x - 53, 206, 106, 23, B[0] if x == 108 else B[1], 7, c, 3)
            s.text(264, 84, 'Unión', 23, mint)
            s.line(264, 94, 264, 124, mint, 3)
        elif modo == 2:
            s.line(44, 215, 380, 215, ink, 5)
            for x, y, c, rotulo in [(70, 64, blue, '8 cm'), (353, 115, mint, '7 cm')]:
                s.line(x, y, x, 212, c, 10)
                s.text(x + (37 if x < 200 else -37), 174, rotulo, 22, c, w=63)
            s.line(55, 61, 368, 118, ink, 9)
            s.arrow(120, 49, 300, 82, blue)
            dimension(135, 286, 139, 'Avance')
        else:
            trazo([(102, 54), (102, 198), (318, 198), (318, 54)], blue, 11)
            for x in [102, 318]:
                s.line(x, 53, x, 198, mint, 11)
            s.text(209, 131, '6 cm', 25, blue)
            for x in [62, 357]:
                s.text(x, 134, '4 cm', 23, mint, w=60)
            s.arrow(176, 126, 119, 126, blue, 4)
            s.arrow(244, 126, 302, 126, blue, 4)
    elif tipo == 'alero':
        if modo == 1:
            s.box(296, 38, 39, 192, ink, 3)
            s.box(294, 61, 43, 153, B[0], 2, blue, 3)
            s.box(295, 61, 41, 96, B[1], 1)
            s.line(151, 59, 338, 59, blue, 10)
            s.path('M151 61 L295 61 L295 157 Z', B[1])
            s.arrow(105, 32, 293, 157, red, 5)
            s.text(226, 45, '12 cm', 23, blue)
            s.text(359, 121, '8 cm', 22, mint, w=50)
            s.line(298, 62, 298, 157, mint, 5)
            s.dot(74, 77, 21, gold)
            s.arrow(67, 103, 247, 223, gold, 5)
        else:
            s.box(66, 46, 288, 144, B[0], 3, blue, 3)
            s.box(66, 46, 288, 48, B[4], 3, ink, 3)
            s.text(210, 78, 'Pestaña de 2 cm', 23, ink)
            s.text(210, 151, 'Saliente de 4 cm', 25, mint)
            dimension(66, 354, 202, '12 cm', blue)
    elif tipo == 'rotor':
        if modo == 1:
            s.path('M211 131 C134 228 57 112 132 62', 'none', blue, 12)
            s.path('M211 131 C288 34 365 150 290 200', 'none', mint, 12)
            s.dot(211, 131, 13, ink, white, 4)
            for x, largo, c in [(149, 87, blue), (270, 43, mint)]:
                s.arrow(x, 38, x, 38 + largo, c)
            s.text(207, 219, 'Eje', 23, ink)
            s.line(211, 153, 211, 190, ink, 3)
        elif modo == 2:
            for i in range(4):
                x, y = 91 + 120 * (i % 2), 31 + 80 * (i // 2)
                s.box(x, y, 120, 80, B[i % 2], 1, blue, 3)
                s.text(x + 60, y + 50, str(i + 1), 28)
            s.box(91, 191, 240, 40, B[4], 1, ink, 3)
            s.text(211, 219, 'Reserva', 23, ink)
        else:
            s.box(50, 197, 320, 25, ink, 5)
            s.box(80, 47, 120, 125, B[0], 12, blue, 4)
            s.box(221, 47, 120, 134, B[1], 12, mint, 4)
            s.line(210, 35, 210, 196, gray, 9)
            s.box(224, 182, 116, 14, B[3], 3)
            s.text(282, 139, '2 mm', 22, red)
            s.line(281, 148, 281, 189, red, 3)
            s.dot(281, 189, 5, red)
    elif tipo == 'funda':
        if modo == 1:
            for y, h, c, titulo in ((48, 84, blue, '12 mm'), (166, 42, mint, '6 mm')):
                s.box(49, y, 216, h, B[1], 6, c, 3)
                for i in range(4):
                    nivel = y + h * (i + .5) / 4
                    trazo([(59 + j * 20, nivel + (-1)**j * h / 16) for j in range(11)], c, 3)
                s.text(325, y + h/2 + 8, titulo, 23, c, w=94)
        elif modo == 2:
            s.box(49, 78, 103, 96, B[0], 9, blue, 4)
            s.oval(100, 78, 51, 17, blue)
            s.oval(100, 78, 43, 12, white)
            s.oval(100, 173, 51, 13, blue)
            s.arrow(163, 123, 194, 123, violet, 4)
            s.box(211, 82, 148, 90, B[0], 4, blue, 3)
            s.box(344, 82, 15, 90, mint, 2)
            s.text(276, 137, 'Paño', 25, blue)
            s.line(351, 181, 351, 207, mint, 3)
            s.text(290, 217, 'Solapa', 22, mint)
        else:
            s.box(74, 69, 263, 128, B[4], 8, ink, 3)
            s.path('M174 69 L244 69 L244 197 L218 197 Z', B[1], mint, 4)
            s.line(174, 69, 244, 69, blue, 7)
            s.text(209, 54, '16 mm', 25, blue)
            s.text(231, 226, '6 mm', 25, mint)
            s.text(133, 143, 'Cierre', 21, ink, w=95)
    elif tipo == 'senales':
        if modo == 1:
            s.dot(123, 127, 54, B[0], blue, 7)
            s.path('M291 61 L355 178 L227 178 Z', B[1], mint, 8)
            s.text(123, 222, 'Cuentos', 23, blue)
            s.text(291, 222, 'Ciencia', 23, mint)
        elif modo == 2:
            s.box(48, 63, 324, 134, B[4], 8, gray, 3)
            s.box(66, 83, 90, 94, white, 5)
            s.dot(111, 129, 33, B[0], blue, 6)
            s.box(192, 83, 162, 94, white, 5)
            s.text(273, 137, 'Cuentos', 28, ink)
            dimension(66, 156, 200, '5 cm', blue)
            dimension(192, 354, 200, '9 cm', mint)
        else:
            for i, color in enumerate((blue, mint)):
                inicio = 56 + i * 167
                for j in range(12):
                    x, y = inicio + (j % 3) * 49, 67 + (j // 3) * 40
                    s.box(x, y, 41, 31, B[i], 4, color, 2)
                    s.dot(x + 20, y + 15, 7, color)
                s.text(inicio + 68, 52, 'Semana ' + str(i + 1), 24, color)
    elif tipo == 'telar':
        if modo == 1:
            for i in range(8):
                x = 84 + i * 33
                s.box(x, 31, 22, 202, blue, 4)
            for i in range(6):
                y = 47 + 30 * i
                s.box(65, y, 290, 20, mint, 4)
                for j in range(1 - i % 2, 8, 2):
                    s.box(84 + j * 33, y - 5, 22, 30, blue, 0)
        elif modo == 2:
            for i, titulo in enumerate(['Frente', 'Dorso']):
                x = 42 + i * 144
                s.box(x, 74, 144, 88, B[0], 2, blue, 3)
                s.text(x + 72, 127, titulo, 23, blue)
                dimension(x, x + 144, 177, '18 cm')
            s.box(330, 74, 48, 88, B[1], 2, mint, 3)
            s.text(313, 53, 'Solapa', 23, mint)
            s.line(354, 56, 354, 77, mint, 3)
        else:
            s.path('M97 199 L133 66 L287 66 L323 199 Z', B[0], ink, 3)
            for i in range(7):
                s.line(103 + i * 35, 196, 135 + i * 25, 69, blue, 8)
            for j in range(8):
                s.line(130 - j * 4.2, 78 + 16*j, 290 + j * 4.2, 78 + 16*j, mint, 5)
            s.text(211, 51, '103 mm', 23, mint)
            s.text(211, 231, '111 mm', 23, blue)
    elif tipo == 'balancita':
        if modo in (1, 2):
            centro = 210 if modo == 1 else 184
            izq, der = (91, 329) if modo == 1 else (80, 340)
            caida = 25 if modo == 1 else 0
            s.path(f'M{centro} 69 L{centro-39} 209 L{centro+39} 209 Z', B[2], violet, 5)
            s.line(centro - 59, 211, centro + 59, 211, ink, 7)
            s.line(izq, 70 + caida, der, 70 - caida, ink, 7)
            s.dot(centro, 70, 10, white, violet, 5)
            for i, (x, y, c) in enumerate(((izq, 70 + caida, blue), (der, 70 - caida, mint))):
                if modo == 2:
                    masa = 30 if i == 0 else 20
                    s.box(x - 28, y + 96 - masa * 1.4, 56, masa * 1.4, c, 6)
                    s.text(x, y + 132, f'{masa} g', 23, c)
                trazo([(x-42, y+97), (x, y), (x+42, y+97)], c, 3)
                s.line(x-45, y+97, x+45, y+97, c, 9)
        else:
            s.box(49, 90, 320, 44, B[4], 3, ink, 3)
            for i in range(41):
                x = 49 + 8 * i
                s.line(x, 90, x, 107 if i % 5 == 0 else 99, gray, 2)
            for marca, color in [(6, blue), (20, violet), (34, mint)]:
                x = 49 + 8 * marca
                s.line(x, 86, x, 151, color, 5)
                s.text(x, 178, f'{marca} cm', 23, color)
            s.path('M209 80 L194 48 L224 48 Z', violet)
            s.text(209, 222, 'Dos brazos iguales', 23, ink)
    elif tipo == 'rampa':
        if modo == 1:
            for i, (x, h, c) in enumerate(((63, 140, blue), (237, 70, mint))):
                trazo([(x, 200), (x, 200-h), (x+125, 200), (x, 200)], c, 5)
                s.text(x+54, 187, '5 cm' if i else '10 cm', 22, c, w=80)
                s.dot(x+4, 179-h, 14, gold, ink, 2)
        elif modo == 2:
            x, y = 67, 157
            s.path(f'M{x} {y} l0 -63 l280 63 Z', B[0], blue, 5)
            s.text(54, 130, '9', 23, ink)
            s.text(209, 95, '41 cm', 26, blue)
            dimension(x, x+280, y+19, '40 cm', mint)
            s.line(x+280, y, x+308, y, ink, 6)
        else:
            s.box(59, 42, 302, 25, blue, 6)
            s.box(59, 195, 302, 25, blue, 6)
            s.box(151, 84, 52, 94, B[4], 4, ink, 3)
            for y in (84, 178):
                s.oval(177, y, 26, 6, gold)
                s.oval(177, y, 15, 3, white)
            for y in (74, 187):
                s.line(219, y, 281, y, mint, 4)
            s.text(285, 124, 'Espacio', 23, mint)
            s.text(285, 152, 'libre', 23, mint)
            s.arrow(77, 131, 131, 131, blue)
    s.cap(pie)
    return s.out()
