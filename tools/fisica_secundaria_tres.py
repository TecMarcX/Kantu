"""Modelos físicos y químicos de tercero de secundaria. Datos de los casos escolares."""
from math import cos, sin, pi
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, verde, violeta, gris, cielo, agua, menta, arena, rosa, lila, madera, linea
from fisica_secundaria_uno import rotulo, tarjeta, grafica


class Esquema(SVG):
    """La tipografía de las fórmulas incluye subíndices y superíndices."""

    def text(self, x, y, valor, tamano=28, color=tinta, negrita=True, ancho=654, alineacion='middle', **opciones):
        ancho = opciones.get('w', ancho)
        especial = any(c in str(valor) for c in '₀₁₂₃₄₅₆₇₈₉⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹Δρ')
        super().text(x, y, valor, tamano, color, negrita, ancho * (.83 if especial else 1), alineacion)
        if especial:
            self.it[-1] = self.it[-1].replace('Helvetica, Arial, sans-serif', 'DejaVu Sans, sans-serif')


def fisica9(codigo):
    numero = int(codigo)
    d = Esquema(numero % 5)
    d.box(18, 12, 684, 243, blanco, 18)
    grupos = [enlaces, cambios, materiales, electricidad, magnetismo, nuclear, particulas, gases, liquidos, ambiente]
    titulo = grupos[(numero - 1) // 6](d, numero)
    assert titulo
    d.cap(titulo, tinta)
    return d.out()


def circulo(d, x, y, letra, color=azul, radio=22):
    d.dot(x, y, radio, color)
    rotulo(d, x, y + 7, letra, radio * 1.65, blanco, 23)


def filas(d, datos, unidad, inicio=203, fin=658):
    mayor = max(v for _, v, _ in datos)
    for i, (nombre, valor, tono) in enumerate(datos):
        y = 132 + (i - (len(datos) - 1) / 2) * 70
        ancho = (fin - inicio) * valor / mayor
        rotulo(d, (inicio + 25) / 2, y + 7, nombre, inicio - 45)
        d.box(inicio, y - 23, ancho, 46, tono, 5)
        dentro = ancho > 104
        rotulo(d, inicio + (ancho / 2 if dentro else ancho + 58), y + 7,
               str(valor).replace('.', ',') + ' ' + unidad, ancho - 8 if dentro else 108, blanco if dentro else tinta)


def dividir(d, y, grupos, x=53, ancho=614, alto=54):
    total = sum(n for n, _, _ in grupos)
    for n, titulo, color in grupos:
        medida = ancho * n / total
        d.box(x, y - alto / 2, medida, alto, color, 0)
        if titulo:
            rotulo(d, x + medida / 2, y + 7, titulo, medida - 7, blanco)
        x += medida


def etiquetas(d, titulos, valores, extras):
    for i, (titulo, valor, extra) in enumerate(zip(titulos, valores, extras)):
        x = 144 + i * 216
        d.box(x - 99, 32, 198, 202, (cielo, lila, menta)[i], 12)
        d.lines(x, 68, titulo, 184, 58, 21, tinta, True, 2)
        d.box(x - 89, 103, 178, 58, (azul, violeta, verde)[i], 9)
        rotulo(d, x, 140, valor, 165, blanco, 25)
        d.lines(x, 196, extra, 180, 60, 21, tinta, True, 2)


def enlaces(d, n):
    if n == 1:
        for x, s in [(250, -1), (470, 1)]:
            d.dot(x, 112, 54, cielo)
            rotulo(d, x, 129, 'O', 76, azul, 53)
            for j in (-1, 1):
                for k in (-1, 1):
                    d.dot(x + s * 68 + k * 11, 112 + j * 30, 7, violeta)
        for y in [99, 125]:
            d.line(301, y, 419, y, verde, 9)
        tarjeta(d, 194, 213, 270, 41, '4 pares libres en total', lila)
        tarjeta(d, 520, 213, 339, 41, '2 pares compartidos', menta)
        return 'Oxígeno · Cada raya equivale a dos electrones'
    if n == 2:
        for x in (179, 527):
            d.box(x - 155, 27, 310, 213, cielo if x < 300 else menta, 14)
        circulo(d, 179, 123, 'C', tinta, 26)
        for s in [-1, 1]:
            circulo(d, 179 + s * 110, 123, 'O', rojo, 26)
            d.arrow(179 + s * 33, 123, 179 + s * 76, 123, azul, 4)
            circulo(d, 527 + s * 100, 157, 'H', azul, 24)
            d.arrow(527 + s * 75, 137, 527 + s * 29, 102, azul, 4)
        circulo(d, 527, 80, 'O', rojo, 26)
        rotulo(d, 179, 64, '180°', 110)
        rotulo(d, 527, 159, '104,5°', 97)
        rotulo(d, 179, 218, 'CO₂ · Se anulan', 279)
        rotulo(d, 527, 218, 'H₂O · Queda un efecto', 280)
        return 'Polaridad de cada enlace hacia el oxígeno'
    if n == 3:
        d.box(374, 32, 291, 158, agua, 13)
        for j in range(8):
            positivo = (j % 4 + j // 4) % 2 == 0
            signo = 'Na+' if positivo else 'Cl−'
            tono = rojo if positivo else azul
            circulo(d, 78 + 58 * (j % 4), 83 + 56 * (j // 4), signo, tono, 26)
            x, y = [(417, 120), (622, 68), (547, 83), (500, 151), (408, 62), (605, 145), (478, 66), (552, 153)][j]
            circulo(d, x, y, signo, tono, 25)
        d.arrow(296, 112, 352, 112, verde)
        rotulo(d, 167, 226, 'Red cristalina', 281)
        rotulo(d, 520, 226, 'Iones en el agua', 291)
        return '4 iones positivos y 4 negativos a cada lado'
    if n == 4:
        rotulo(d, 360, 55, 'Una unidad de fórmula de CaCO₃', 603)
        dividir(d, 114, [(40, 'Ca · 40 u', azul), (12, '12 u', violeta), (48, 'O · 48 u', verde)], alto=65)
        d.line(335, 148, 335, 168, violeta, 3)
        rotulo(d, 335, 192, 'C · 12 u', 146, violeta)
        rotulo(d, 360, 232, '75 g × 40/100 = 30 g de calcio', 535)
        return 'Aportes de masa · 40 + 12 + 48 = 100 u'
    if n == 5:
        tarjeta(d, 182, 66, 253, 56, 'Ca²⁺ + 2 HCO₃⁻', cielo)
        tarjeta(d, 522, 66, 311, 56, 'CaCO₃ + CO₂ + H₂O', menta)
        d.arrow(319, 66, 352, 66, verde, 4)
        for i, (letra, cuenta) in enumerate([('Ca', 1), ('H', 2), ('C', 2), ('O', 6)]):
            x = 121 + 158 * i
            d.box(x - 65, 116, 130, 110, (cielo, lila, arena, menta)[i], 11)
            rotulo(d, x, 154, letra, 100, tinta, 26)
            rotulo(d, x, 201, f'{cuenta} = {cuenta}', 105)
        return 'Átomos conservados · Carga neta cero'
    if n == 6:
        for i, (titulo, a, b, der) in enumerate([('Entrada', 12, 6, 'H₂O'), ('Afiche', 6, 6, 'O₂'), ('Corrección', 6, 12, 'O₂')]):
            y = 63 + 69 * i
            rotulo(d, 105, y + 7, titulo, 145)
            dividir(d, y, [(a, f'{a} en ' + ('CO₂' if i == 0 else 'glucosa'), azul), (b, f'{b} en {der}', verde)], 200, (a + b) * 25, 49)
        return 'Átomos de oxígeno · Faltaban 6 en la salida'


def cambios(d, n):
    if n == 7:
        rotulo(d, 360, 45, 'Total con recipiente y tapa · 430 g', 600)
        dividir(d, 89, [(250, 'Tara · 250 g', gris), (180, 'Contenido · 180 g', azul)])
        for a, b in [(410, 53), (667, 667)]:
            d.line(a, 119, b, 160, linea, 3)
        dividir(d, 189, [(123, 'Sólido · 123 g', azul), (42, 'Líquido · 42 g', verde), (15, '15', violeta)])
        rotulo(d, 614, 241, 'Gas · 15 g', 161, violeta, 19)
        return 'Desglose del contenido sin contar la tara'
    if n == 8:
        tarjeta(d, 169, 128, 250, 74, '250 kg de CaCO₃')
        d.arrow(300, 106, 385, 69, azul)
        d.arrow(300, 150, 385, 188, verde)
        tarjeta(d, 534, 70, 257, 69, '140 kg de CaO', cielo)
        tarjeta(d, 534, 188, 257, 69, '110 kg de CO₂', menta)
        return 'El gas y el sólido completan los 250 kg'
    if n == 9:
        rotulo(d, 360, 46, 'Siete grupos completos de dos A y un B', 625)
        for j in range(7):
            x = 91 + 89 * j
            d.box(x - 41, 59, 82, 92, cielo, 10)
            circulo(d, x - 19, 85, 'A', azul, 17)
            circulo(d, x + 19, 85, 'A', azul, 17)
            circulo(d, x, 125, 'B', violeta, 17)
        rotulo(d, 253, 208, 'Quedan sin usar', 240)
        for j in range(3):
            circulo(d, 427 + 55 * j, 201, 'B', violeta)
        return 'Inventario · 14 fichas A y 10 fichas B'
    if n == 10:
        for i, (titulo, a, b, tono) in enumerate([('Separar', 180, 220, violeta), ('Formar', 260, 260, verde)]):
            y = 62 + 70 * i
            rotulo(d, 111, y + 7, titulo, 127)
            dividir(d, y, [(a, f'{a} kJ', tono), (b, f'{b} kJ', tono)], 186, (a + b) * .92, 48)
            d.line(186 + a * .92, y - 22, 186 + a * .92, y + 22, blanco, 3)
        tarjeta(d, 360, 209, 528, 54, 'Balance del sistema · 400 − 520 = −120 kJ', arena)
        return 'Costo de ruptura y liberación al formar enlaces'
    if n == 11:
        for x, y, nombre in [(135, 105, 'A · 0 kJ'), (360, 46, 'B · +35 kJ'), (585, 198, 'C · −55 kJ')]:
            d.line(x - 71, y, x + 71, y, azul, 5)
            rotulo(d, x, y + 30, nombre, 164)
        d.arrow(211, 105, 283, 46, violeta, 5)
        d.arrow(437, 46, 510, 198, verde, 5)
        rotulo(d, 219, 55, '+35 kJ', 105, violeta)
        rotulo(d, 552, 110, '−90 kJ', 120, verde)
        d.arrow(139, 158, 139, 198, gris, 4)
        d.line(139, 198, 480, 198, gris, 2)
        rotulo(d, 320, 230, 'Cambio global · −55 kJ', 313)
        return 'Entalpía relativa de tres estados'
    if n == 12:
        for y, valor in [(52, 90), (115, 55), (178, 20), (205, 5)]:
            d.line(126, y, 615, y, linea, 2)
            rotulo(d, 81, y + 6, f'{valor} kJ', 81, tinta, 18)
        for y, tono in [(52, violeta), (115, verde)]:
            d.path(f'M130 178 H196 C253 178 252 {y} 345 {y} C441 {y} 451 205 534 205 H610', 'none', tono, 5)
        rotulo(d, 469, 43, 'Sin catalizador', 215, violeta, 20)
        rotulo(d, 348, 145, 'Alternativa', 143, verde, 19)
        rotulo(d, 187, 235, 'Reactivos', 172)
        rotulo(d, 561, 235, 'Productos', 180)
        return 'Distinta barrera · El cambio sigue en −15 kJ'


def materiales(d, n):
    if n == 13:
        rotulo(d, 360, 51, '100 g de hierro en la pieza original', 600)
        dividir(d, 88, [(94, '94 g sin transformar', azul), (6, '6', violeta)], alto=46)
        d.line(648, 115, 490, 147, violeta, 3)
        rotulo(d, 160, 168, 'Capa de 8 g', 194)
        dividir(d, 162, [(6, '6 g de hierro', violeta), (2, '2 g', verde)], 264, 400, 43)
        rotulo(d, 532, 221, '2 g del ambiente', 250, verde)
        return 'Capa ampliada · El total final es de 102 g'
    if n == 14:
        filas(d, [('A · 120 mg', 1, azul), ('B · 180 mg', .5, verde)], 'mg/(cm²·día)', 204)
        rotulo(d, 360, 48, 'Pérdida media por superficie y día', 595)
        rotulo(d, 360, 234, 'A · 30 cm² y 4 días      B · 60 cm² y 6 días', 602)
        return 'La mayor pérdida total no implica mayor tasa'
    if n == 15:
        for i, (nombre, a, b) in enumerate([('Seco', 2, 3), ('Húmedo con sales', 12, 6)]):
            y = 81 + i * 109
            d.lines(116, y, nombre, 151, 72, 21, tinta, True, 2)
            for j, v in enumerate([a, b]):
                yy = y - 40 + j * 45
                d.box(248, yy, v * 29, 36, [azul, violeta][j], 3)
                rotulo(d, 219, yy + 25, 'AB'[j], 30)
                rotulo(d, 290 + v * 29, yy + 25, f'{v} mg', 75, tinta, 19)
        return 'Pérdida de metal con igual área y duración'
    if n == 16:
        grafica(d, [0, 2, 4, 6], [0, 25, 50, 75, 100], [([(0, 100), (2, 88), (6, 80)], azul, '')], 'Semanas', 'Masa seca en g')
        rotulo(d, 270, 108, '88 g', 80, azul)
        return 'Primer tramo · 6 g/semana. Segundo · 2 g/semana'
    if n == 17:
        for j in range(5):
            x = 95 + j * 63
            d.box(x - 22, 54, 44, 62, azul, 6)
            rotulo(d, x, 91, '6 g', 39, blanco, 19)
        for j in range(20):
            d.dot(432 + 46 * (j % 5), 38 + (j // 5) * 34, 12, violeta)
        rotulo(d, 222, 176, '5 piezas de 6 g', 301)
        rotulo(d, 525, 176, '20 piezas de 0,5 g', 277)
        dividir(d, 214, [(30, '30 g incluidos', azul), (10, '10 g fuera', violeta)], alto=41)
        return 'Un registro que solo incluye piezas desde 1 g'
    if n == 18:
        for i, (nombre, valores, unidad) in enumerate([('Concentración', [30, 20], 'mg/L'), ('Masa por día', [60, 80], 'g')]):
            x = 47 + i * 323
            d.box(x, 27, 302, 212, (cielo, menta)[i], 14)
            rotulo(d, x + 151, 63, nombre, 280)
            for j, valor in enumerate(valores):
                y = 91 + 68 * j
                rotulo(d, x + 32, y + 29, 'AB'[j], 37)
                ancho = 224 * valor / max(valores)
                d.box(x + 58, y, ancho, 44, (azul, violeta)[j], 4)
                rotulo(d, x + 58 + ancho / 2, y + 29, f'{valor} {unidad}', ancho - 12, blanco)
        return 'A concentra más sal y B transporta más masa'


def electricidad(d, n):
    if n == 19:
        for i, (inicio, fin) in enumerate([('+2e', '−e'), ('−5e', '−2e')]):
            x = 158 + 404 * i
            tarjeta(d, x, 63, 192, 58, 'AB'[i] + '   ' + inicio, cielo)
            tarjeta(d, x, 201, 192, 58, 'AB'[i] + '   ' + fin, menta)
            d.arrow(x, 104, x, 157, gris, 4)
        d.arrow(455, 98, 268, 98, violeta, 5)
        for i in range(3):
            circulo(d, 304 + i * 56, 59, '−', violeta, 19)
        rotulo(d, 360, 145, '3 electrones', 247, violeta)
        rotulo(d, 360, 208, 'Total · −3e', 192)
        return 'La carga del conjunto no cambia'
    if n == 20:
        circulo(d, 249, 130, '−', azul, 35)
        for j in range(8):
            a = j * pi / 4
            d.arrow(249 + 103 * cos(a), 130 + 103 * sin(a), 249 + 47 * cos(a), 130 + 47 * sin(a), azul, 4)
        circulo(d, 537, 130, '−', violeta, 24)
        d.arrow(528, 84, 409, 84, azul, 5)
        d.arrow(549, 174, 657, 174, violeta, 5)
        rotulo(d, 461, 60, 'Campo', 149, azul)
        rotulo(d, 603, 211, 'Fuerza', 143, violeta)
        rotulo(d, 449, 137, 'Electrón', 115)
        return 'Fuente negativa · La fuerza sobre un electrón'
    if n == 21:
        d.arrow(220, 43, 495, 43, verde, 5)
        rotulo(d, 596, 50, 'E = 9 N/C', 151, verde)
        for j, (nombre, valor) in enumerate([('+2 mC', 18), ('−3 mC', -27)]):
            y = 104 + j * 92
            color = [rojo, azul][j]
            x = 380 + valor * 8
            tarjeta(d, 380, y, 110, 48, nombre, (rosa, cielo)[j])
            d.arrow(380 + (60 if valor > 0 else -60), y, x, y, color, 5)
            rotulo(d, x + (75 if valor > 0 else -64), y + 7, f'{abs(valor)} mN', 98, color)
        return 'La carga negativa invierte el sentido de la fuerza'
    if n == 22:
        filas(d, [('A 2 cm', 72, azul), ('A 4 cm', 18, violeta), ('A 6 cm', 8, verde)], 'N/C', 181)
        return 'Campo puntual · El doble de distancia da 1/4'
    if n == 23:
        for i in range(2):
            y = 77 + i * 112
            circulo(d, 88, y, '+', rojo, 31)
            circulo(d, 622, y, '−' if i else '+', azul if i else rojo, 31)
            d.arrow(347, y - 18, 466, y - 18, rojo, 5)
            d.arrow(347, y + 18, 466 if i else 228, y + 18, azul if i else violeta, 5)
            d.dot(347, y, 5, tinta)
            rotulo(d, 314, y + 6, 'M', 34, tinta, 19)
            rotulo(d, 525, y + 6, '24 N/C' if i else '0 N/C', 102)
        return 'Suma en M · Cada flecha representa 12 N/C'
    if n == 24:
        circulo(d, 119, 132, '+', rojo, 44)
        d.dot(409, 129, 99, cielo, linea, 3)
        for j in range(4):
            y = 72 + j * 38
            circulo(d, 360, y, '−', azul, 16)
            circulo(d, 458, y, '+', rojo, 16)
        d.arrow(311, 129, 185, 129, azul, 5)
        d.arrow(510, 129, 566, 129, rojo, 5)
        rotulo(d, 244, 104, '9', 57, azul, 26)
        rotulo(d, 539, 104, '4', 57, rojo, 26)
        rotulo(d, 122, 212, 'Fuente', 156)
        rotulo(d, 616, 50, 'Esfera', 117)
        rotulo(d, 616, 78, 'neutra', 117)
        return 'Atracción neta de 5 unidades de fuerza'


def magnetismo(d, n):
    if n == 25:
        d.box(60, 31, 582, 148, cielo, 22)
        d.line(352, 32, 352, 178, tinta, 4)
        d.arrow(573, 71, 159, 71, azul, 6)
        d.arrow(286, 136, 424, 136, violeta, 6)
        rotulo(d, 101, 78, '9 mC', 84, azul)
        rotulo(d, 484, 143, '3 mC', 97, violeta)
        d.arrow(367, 215, 594, 215, verde, 5)
        rotulo(d, 204, 222, 'Corriente · 3 mA', 290)
        return 'Carga negativa que cruza en 2 segundos'
    if n == 26:
        for x, sale, nombre in [(181, True, 'Saliente'), (534, False, 'Entrante')]:
            d.dot(x, 116, 78, 'none', linea, 3)
            d.dot(x, 116, 25, cielo, azul, 3)
            if sale:
                d.dot(x, 116, 8, azul)
            else:
                for s in [-1, 1]:
                    d.line(x - 10, 116 - 10 * s, x + 10, 116 + 10 * s, azul, 5)
            for i in range(4):
                a = i * pi / 2
                u, v = x + 78 * cos(a), 116 + 78 * sin(a)
                dx, dy = (1 if sale else -1) * 26 * sin(a), (-1 if sale else 1) * 26 * cos(a)
                d.arrow(u - dx, v - dy, u + dx, v + dy, verde, 4)
            rotulo(d, x, 235, nombre, 244)
        return 'Corriente perpendicular al plano del dibujo'
    if n == 27:
        filas(d, [('2 A a 5 cm', 8, azul), ('6 A a 5 cm', 24, violeta), ('6 A a 10 cm', 12, verde)], 'µT')
        return 'Campo de corriente recta · Razón I/r'
    if n == 28:
        grafica(d, [1, 2, 3], [0, 10, 20, 30], [([(1, 26), (3, 26)], gris, ''), ([(1, 26), (2, 29), (3, 24)], azul, '')], 'Registro', 'Componente en µT')
        for x, valor in [(96, 26), (358, 29), (620, 24)]:
            rotulo(d, x + (42 if x == 96 else 0), 244 - valor * 4.92, '+' + str(valor), 66, azul, 19)
        return 'Variación desde el fondo de +26 µT'
    if n == 29:
        grafica(d, [0, 1, 2, 3, 4, 5, 6], [0, 2, 4, 6, 8], [([(0, 2), (3, 8), (5, 8), (6, 2)], violeta, '')], 'Tiempo en s', 'Flujo en mWb')
        for x, y, valor in [(252, 157, 2), (443, 96, 0), (599, 76, 6)]:
            rotulo(d, x, y, f'{valor} mV', 88, verde, 20)
        return 'Magnitud de la señal media por tramo'
    if n == 30:
        grafica(d, [0, 1, 2, 3, 4, 5], [0, 10, 20, 30], [([(0, 30), (2, 30), (2, 18), (5, 18)], azul, '')], 'Tiempo en h', 'Potencia en kW', True)
        rotulo(d, 198, 128, '60 kWh', 155)
        rotulo(d, 461, 169, '54 kWh', 170)
        return 'El área bajo la gráfica suma 114 kWh'


def nuclear(d, n):
    if n == 31:
        for i, (titulo, neutrones, electrones) in enumerate([('Carbono 12', 6, 6), ('Carbono 13', 7, 6), ('Carbono 12 (+1)', 6, 5)]):
            x = 143 + 217 * i
            d.box(x - 98, 26, 196, 211, cielo, 12)
            rotulo(d, x, 60, titulo, 178)
            for j in range(6 + neutrones):
                d.dot(x - 39 + (j % 4) * 26, 90 + (j // 4) * 21, 9, rojo if j < 6 else gris)
            rotulo(d, x, 179, f'6 p y {neutrones} n', 160, tinta, 19)
            rotulo(d, x, 216, f'{electrones} electrones', 173, azul)
        return 'Protones en rojo y neutrones en gris'
    if n == 32:
        rotulo(d, 360, 50, 'División · 200 fichas en total', 520)
        dividir(d, 92, [(84, 'Grupo de 84', azul), (114, 'Grupo de 114', verde), (2, '', violeta)])
        d.line(664, 121, 631, 144, violeta, 3)
        rotulo(d, 526, 151, '2 fichas sueltas', 191, violeta)
        for i in range(7):
            d.dot(75 + i * 41, 198, 17, azul if i < 3 else verde)
        d.arrow(372, 198, 436, 198, gris, 5)
        tarjeta(d, 555, 198, 188, 49, '3 + 4 = 7', menta)
        return 'Dos modelos de recuento de nucleones'
    if n == 33:
        filas(d, [('1 × 10⁻¹⁵ kg', 90, azul), ('2 × 10⁻¹⁵ kg', 180, verde), ('3 × 10⁻¹⁵ kg', 270, violeta)], 'J', 240)
        return 'Energía equivalente a cada diferencia de masa'
    if n == 34:
        rotulo(d, 360, 46, '300 MW de entrada térmica', 557)
        dividir(d, 89, [(195, '195 MW a otras formas', gris), (105, '105 MW brutos', azul)])
        d.line(452, 120, 53, 164, linea, 3)
        d.line(667, 120, 667, 164, linea, 3)
        dividir(d, 188, [(96, '96 MW eléctricos netos', verde), (9, '9', violeta)], alto=46)
        rotulo(d, 549, 240, 'Uso interno · 9 MW', 269, violeta, 19)
        return 'El suministro neto es el 32 % de la entrada'
    if n == 35:
        etiquetas(d, ['Fuente', 'Magnitud', 'Uso descrito'], ['IPEN', '10 MW', 'Investigación'], ['Huarangal, 2026', 'Potencia térmica', 'Análisis de materiales'])
        return 'La potencia térmica no acredita entrega eléctrica'
    if n == 36:
        for i, extra in enumerate([100, 40]):
            y = 90 + i * 92
            rotulo(d, 84, y + 7, 'Plan ' + 'AB'[i], 92)
            dividir(d, y, [(500, '500 MWh de referencia', azul), (extra, str(extra), verde)], 154, (500 + extra) * .85)
        rotulo(d, 401, 43, 'Márgenes estimados en verde, en MWh', 555)
        return 'Un total mensual no muestra las interrupciones'


def caja_gas(d, x, ancho, cantidad, titulo, valor, tono=azul):
    rotulo(d, x, 50, titulo, 278)
    d.box(x - ancho / 2, 70, ancho, 119, cielo, 2, gris, 3)
    columnas = cantidad // 2
    for i in range(cantidad):
        px = x - ancho / 2 + (i % columnas + .5) * ancho / columnas
        py = 98 + 59 * (i // columnas) + (i % 3 - 1) * 9
        d.dot(px, py, 8, tono)
    rotulo(d, x, 227, valor, 282)


def particulas(d, n):
    if n == 37:
        for i, (superficie, fuerza, ancho) in enumerate([('0,03 m²', '12 N', 150), ('0,05 m²', '20 N', 250)]):
            x = 180 + i * 335
            rotulo(d, x, 44, fuerza, 161)
            d.box(x - ancho / 2, 126, ancho, 61, [cielo, menta][i], 4, gris, 2)
            for j in range(ancho // 50):
                xx = x - ancho / 2 + 25 + j * 50
                d.arrow(xx, 59, xx, 115, [azul, verde][i], 4)
            rotulo(d, x, 165, superficie, 136)
            rotulo(d, x, 227, '400 Pa', 190)
        return 'Igual presión en superficies de distinta área'
    if n == 38:
        filas(d, [('Inicio · 10 °C', 283, azul), ('Final · 20 °C', 293, violeta), ('Doble de 283 K', 566, verde)], 'K', 243)
        return 'El factor térmico se calcula en kelvin'
    if n == 39:
        for i, (masa, rapidez) in enumerate([('m', 600), ('4m', 300)]):
            y = 77 + i * 112
            x = 181 + rapidez * .56
            circulo(d, 103, y, masa, [azul, violeta][i], 30 if i == 0 else 41)
            d.arrow(181, y, x, y, [azul, violeta][i], 7)
            rotulo(d, x + 76, y + 8, f'{rapidez} m/s', 123)
        return 'Rapidez cuadrática media a igual temperatura'
    if n == 40:
        puntos = [(3 + i / 20, 480 / (3 + i / 20)) for i in range(61)]
        grafica(d, [3, 4, 5, 6], [0, 40, 80, 120, 160], [], 'Volumen en L', 'Presión en kPa')
        d.path('M' + ' L'.join(f'{96 + 524 * (x - 3) / 3} {200 - 148 * y / 160}' for x, y in puntos), 'none', azul, 5)
        for x, y in [(3, 160), (4, 120), (6, 80)]:
            d.dot(96 + 524 * (x - 3) / 3, 200 - 148 * y / 160, 7, violeta)
        return 'Boyle · La presión disminuye al aumentar V'
    if n in [41, 42]:
        if n == 41:
            caja_gas(d, 188, 225, 10, '300 K', '2,5 L')
            caja_gas(d, 521, 270, 10, '360 K', '3 L', violeta)
            return 'Presión fija · El volumen aumenta un 20 %'
        caja_gas(d, 188, 242, 10, '288 K', '96 kPa')
        caja_gas(d, 521, 242, 10, '324 K', '108 kPa', violeta)
        return 'Volumen fijo · El cambio térmico eleva la presión'


def gases(d, n):
    if n == 43:
        caja_gas(d, 181, 180, 8, '4 L a 300 K', '100 kPa')
        caja_gas(d, 521, 270, 8, '6 L a 360 K', '80 kPa', violeta)
        return 'La expansión supera al aumento térmico'
    if n == 44:
        for j, (cantidad, volumen, presion) in enumerate([(8, 4, 60), (12, 4, 90), (12, 6, 60)]):
            caja_gas(d, 131 + 222 * j, volumen * 34, cantidad, f'{volumen} L', f'{presion} kPa', [azul, violeta, verde][j])
        return 'Temperatura fija · Dos opciones con 12 puntos'
    if n == 45:
        for i in range(100):
            color = azul if i < 70 else verde if i < 95 else violeta
            d.dot(75 + (i % 10) * 21, 35 + (i // 10) * 22, 8, color)
        for i, (cantidad, aporte, tono) in enumerate([(70, 56, azul), (25, 20, verde), (5, 4, violeta)]):
            y = 64 + i * 69
            d.box(323, y - 23, 338, 46, tono, 8)
            rotulo(d, 492, y + 7, f'{cantidad} puntos aportan {aporte} kPa', 317, blanco)
        return 'Mezcla ideal · Presión total de 80 kPa'
    if n == 46:
        for j, (a, b) in enumerate([(18, 6), (12, 12)]):
            x = 49 + j * 357
            d.box(x, 57, 265, 134, cielo, 4, gris, 2)
            d.line(x + 132.5, 57, x + 132.5, 191, linea, 2)
            for k, cantidad in enumerate([a, b]):
                for i in range(cantidad):
                    d.dot(x + 26 + k * 132.5 + (i % 3) * 39, 124 + (i // 3 - (cantidad // 3 - 1) / 2) * 20, 8, azul)
            rotulo(d, x + 132, 224, f'{a} y {b} puntos', 246)
            rotulo(d, x + 132, 42, ('Antes', 'Después')[j], 206)
        d.arrow(333, 124, 387, 124, verde, 5)
        return 'Difusión · Seis cruces netos hacia la derecha'
    if n == 47:
        filas(d, [('Costa', 101, azul), ('En altura', 68, violeta)], 'kPa')
        rotulo(d, 360, 49, 'Presiones atmosféricas locales simuladas', 610)
        rotulo(d, 360, 236, '1 kPa equivale a 10 hPa', 408)
        return 'Comparar las lecturas del barómetro'
    if n == 48:
        for i, (valor, tono) in enumerate([(1, azul), (10, violeta)]):
            y = 71 + i * 113
            rotulo(d, 97, y + 8, 'Caso ' + 'AB'[i], 117)
            d.box(182, y - 21, valor * 43, 42, tono, 1)
            rotulo(d, 227 + valor * 43, y + 7, f'{valor} %', 78, tono)
        d.line(311, 45, 311, 215, rojo, 4)
        rotulo(d, 407, 122, 'Límite · 3 %', 175, rojo)
        return 'Desviación porcentual respecto al modelo'


def nivel(d, y, primero, ultimo):
    for x in range(primero, ultimo, 18):
        d.line(x, y, min(x + 8, ultimo), y, gris, 2)


def liquidos(d, n):
    if n == 49:
        d.path('M42 56 H675 V235 H401 L42 56 Z', agua)
        d.path('M42 56 L401 235 H675', 'none', madera, 5)
        d.line(42, 56, 675, 56, azul, 3)
        rotulo(d, 361, 40, 'Superficie común', 320)
        for x, y, letra in [(244, 120, 'A'), (496, 120, 'B'), (496, 216, 'C')]:
            d.dot(x, y, 8, azul)
            rotulo(d, x - 26, y + 7, letra, 36)
        for y, texto in [(120, '2 m'), (216, '5 m')]:
            nivel(d, y, 507, 597)
            rotulo(d, 630, y + 6, texto, 64)
        nivel(d, 120, 255, 456)
        return 'La profundidad se mide en dirección vertical'
    if n == 50:
        d.box(49, 34, 284, 59, cielo, 2)
        d.box(49, 93, 284, 136, agua, 2)
        d.line(49, 93, 333, 93, azul, 3)
        rotulo(d, 191, 72, 'Aire · 80 kPa', 241)
        d.arrow(102, 99, 102, 191, azul, 4)
        d.dot(220, 191, 8, violeta)
        rotulo(d, 168, 155, '3,5 m', 97)
        tarjeta(d, 518, 79, 312, 64, 'Manométrica · 35 kPa', cielo)
        tarjeta(d, 518, 182, 312, 64, 'Absoluta · 115 kPa', lila)
        return 'La presión del aire se suma al aporte del agua'
    if n == 51:
        d.path('M110 110 H184 V182 H425 V38 H499 V216 H110 Z', agua)
        d.box(110, 20, 74, 90, arena, 0)
        d.path('M110 17 V216 H499 V23 M184 17 V182 H425 V23', 'none', gris, 4)
        nivel(d, 110, 56, 646)
        rotulo(d, 72, 71, '15 cm', 66, tinta, 18)
        rotulo(d, 558, 80, '12 cm', 87, tinta, 18)
        rotulo(d, 299, 56, 'Líquido de 800 kg/m³', 214)
        rotulo(d, 301, 150, 'Igual presión', 198)
        rotulo(d, 590, 161, 'Agua', 130)
        return 'Dos alturas para igualar la presión'
    if n == 52:
        d.path('M99 110 H197 V185 H372 V110 H568 V224 H99 Z', agua)
        d.path('M99 49 V224 H568 V49 M197 49 V185 H372 V49', 'none', gris, 4)
        for x, ancho in [(148, 98), (470, 196)]:
            d.box(x - ancho / 2, 99, ancho, 15, tinta, 1)
        d.arrow(148, 31, 148, 91, violeta, 5)
        d.arrow(470, 91, 470, 31, verde, 5)
        rotulo(d, 85, 39, '15 N', 85, violeta)
        rotulo(d, 539, 39, '60 N', 94, verde)
        rotulo(d, 148, 153, '5 cm²', 89)
        rotulo(d, 470, 153, '20 cm²', 165)
        rotulo(d, 283, 72, 'Baja 8 cm', 135, violeta, 20)
        rotulo(d, 632, 78, 'Sube 2 cm', 107, verde, 19)
        return 'Pistones del modelo · El dibujo no está a escala'
    if n == 53:
        d.box(47, 72, 626, 168, agua, 3)
        d.line(47, 72, 673, 72, azul, 3)
        d.box(238, 110, 244, 76, arena, 6, madera, 2)
        rotulo(d, 413, 156, '3 L', 84)
        d.arrow(278, 148, 278, 58, verde, 6)
        d.arrow(330, 58, 330, 22, violeta, 5)
        d.line(330, 59, 330, 110, gris, 2)
        d.arrow(370, 100, 370, 226, rojo, 6)
        rotulo(d, 165, 51, 'Empuje · 30 N', 191, verde)
        rotulo(d, 471, 43, 'Soporte · 12 N', 216, violeta)
        rotulo(d, 474, 221, 'Peso · 42 N', 164, rojo)
        return 'El bloque queda en equilibrio vertical'
    if n == 54:
        d.box(52, 90, 442, 147, agua, 0)
        d.box(162, 50, 216, 160, arena, 1, madera, 3)
        d.box(164, 90, 212, 118, menta, 0)
        d.line(52, 90, 494, 90, azul, 3)
        rotulo(d, 270, 77, '3 L fuera', 176)
        rotulo(d, 270, 143, '9 L dentro', 188)
        rotulo(d, 270, 178, '75 %', 140)
        for y, leyenda in [(69, '5 cm'), (154, '15 cm')]:
            rotulo(d, 432, y + 7, leyenda, 101)
        d.line(513, 50, 513, 210, gris, 3)
        for y in [50, 90, 210]:
            d.line(504, y, 522, y, gris, 3)
        rotulo(d, 594, 138, '20 cm', 133)
        return 'La caja desplaza 9 L de agua para flotar'


def ambiente(d, n):
    if n == 55:
        for j, (sal, cantidad) in enumerate([('CaCO₃', 3), ('CaSO₄', 4)]):
            y = 78 + j * 112
            rotulo(d, 129, y + 8, sal, 156, tinta, 26)
            for k in range(6):
                x = 222 + k * 60
                d.box(x - 23, y - 43, 46, 86, cielo, 6)
                for i in range(cantidad):
                    d.dot(x, y + (i - (cantidad - 1) / 2) * 20, 8, azul)
            rotulo(d, 608, y + 8, str(cantidad * 6), 83)
        return 'Cada punto representa un átomo de oxígeno'
    if n == 56:
        filas(d, [('Registro A', 250, azul), ('Registro B', 375, verde)], 'µS/cm')
        rotulo(d, 357, 46, 'Misma temperatura de referencia', 553)
        rotulo(d, 357, 231, 'Diferencia · 125 µS/cm', 494)
        return 'El indicador no identifica una sal concreta'
    if n == 57:
        for i, v in enumerate([2, 6]):
            y = 96 + i * 85
            rotulo(d, 92, y + 6, 'Zona ' + 'AB'[i], 110)
            dividir(d, y, [(15, '15 kg iniciales', azul), (v, f'{v} kg', verde)], 157, 24 * (15 + v), 52)
        rotulo(d, 376, 45, 'En verde, la acumulación neta de sales', 587)
        return 'Inventario final · 17 kg en A y 21 kg en B'
    if n == 58:
        grafica(d, [0, 6, 12, 18, 24], [0, 4, 8, 12], [([(0, 12), (6, 12), (6, 4), (24, 4)], azul, '')], 'Tiempo en h', 'Concentración en µg/m³', True)
        nivel(d, 126, 96, 620)
        rotulo(d, 480, 107, 'Media de 6 µg/m³', 240)
        return 'Una concentración distinta para cada intervalo'
    if n == 59:
        for i, (titulo, total) in enumerate([('Solo la fracción mineral · 80 kg', 80), ('Masa total · 200 kg', 200)]):
            rotulo(d, 361, 45 + 117 * i, titulo, 580)
            dividir(d, 89 + 117 * i, [(20, '25 %' if i == 0 else '10 %', verde), (total - 20, f'{total - 20} kg restantes', azul)], alto=48)
        return 'En verde · Los mismos 20 kg de vidrio'
    if n == 60:
        rotulo(d, 357, 46, '500 kg de aparatos recolectados', 596)
        dividir(d, 90, [(440, '440 kg de otros materiales', gris), (60, '60 kg', azul)])
        d.line(593, 120, 53, 162, linea, 3)
        d.line(667, 120, 667, 162, linea, 3)
        dividir(d, 186, [(48, '48 kg de metal recuperado', verde), (12, '12 kg', violeta)], alto=47)
        rotulo(d, 544, 238, '12 kg en otras fracciones', 285, violeta, 19)
        return 'El 80 % se refiere al metal contenido'
