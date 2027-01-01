"""Esquemas de apreciación de Arte y Cultura para cuarto de secundaria.

Los trazos ayudan a discutir relaciones formales. No sustituyen las fotografías,
obras ni registros originales. La gráfica de asistencia cita la ENAPRES 2023 y 2024.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10ara.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf-8"))}


def _simbolo(p, x, y, s, t=70):
    if not icono(p, x, y, s, t):
        p.text(x, y + 9, s, 31, azul, True, t + 34)


def _pie(p, s):
    p.box(34, 191, 652, 47, tinta, 12)
    p.text(360, 222, s, 21, blanco, True, 625)


def _tramos(p, partes, simbolos, conectar):
    for i, (parte, simbolo) in enumerate(zip(partes, simbolos)):
        x = 138 + 222 * i
        p.box(x - 99, 25, 198, 212, fondos[i], 15)
        p.dot(x, 79, 43, blanco)
        _simbolo(p, x, 79, simbolo, 57)
        p.lines(x, 149, parte["label"], 185, 50, 22, colores[i], True, 2)
        p.lines(x, 203, parte["detail"], 178, 55, 21, tinta, False, 2)
        if i and conectar:
            p.arrow(x - 124, 80, x - 98, 80, gris, 4)


def _ficha(p, partes, simbolos):
    for i, parte in enumerate(partes):
        y = 59 + i * 74
        p.box(41, y - 31, 638, 62, fondos[i], 14)
        _simbolo(p, 81, y, simbolos[i], 44)
        p.text(123, y + 8, parte["label"], 24, colores[i], True, 216, "start")
        p.line(353, y - 19, 353, y + 19, blanco, 4)
        p.text(374, y + 8, parte["detail"], 23, tinta, True, 283, "start")


def _globos(p, partes, simbolos):
    for i, parte in enumerate(partes):
        x = 58 if i == 1 else 149
        y = 25 + i * 75
        p.box(x, y, 515, 61, fondos[i], 18)
        if i == 1:
            p.path(f"M{x+502} {y+14} l32 21 -32 11Z", fondos[i])
            _simbolo(p, 635, y + 30, simbolos[i], 51)
        else:
            p.path(f"M{x+10} {y+14} l-33 21 33 11Z", fondos[i])
            _simbolo(p, 83, y + 30, simbolos[i], 51)
        p.text(x + 117, y + 38, parte["label"], 22, colores[i], True, 208)
        p.line(x + 232, y + 14, x + 232, y + 47, blanco, 3)
        p.text(x + 373, y + 38, parte["detail"], 21, tinta, True, 257)


def _bifurcar(p, partes, simbolos):
    for i, parte in enumerate(partes[:2]):
        x = 196 + i * 328
        p.box(x - 155, 26, 310, 125, fondos[i], 15)
        _simbolo(p, x - 105, 88, simbolos[i], 64)
        p.lines(x + 37, 61, parte["label"], 208, 54, 24, colores[i], True, 2)
        p.lines(x + 37, 110, parte["detail"], 208, 48, 20, tinta, False, 2)
        p.path(f"M{x} 151 V163 H360 V181", "none", gris, 4)
    p.box(65, 177, 590, 61, tinta, 15)
    _simbolo(p, 110, 207, simbolos[-1], 39)
    p.text(389, 216, partes[-1]["label"] + " · " + partes[-1]["detail"], 24, blanco, True, 494)


def _etiquetas(p, *textos):
    ancho = 646 / len(textos)
    for i, s in enumerate(textos):
        x = 37 + ancho * i
        p.box(x, 190, ancho - 6, 48, fondos[i], 10)
        p.text(x + ancho / 2 - 3, 221, s, 21, colores[i], True, ancho - 20)


from math import pi, sin, cos

oro = "#efb74a"
terracota = "#be482a"
celeste = "#9abedb"


def _figura(p, x, y, c, b=1, gesto=0):
    p.dot(x, y, 9 * b, c)
    p.line(x, y + 13 * b, x + gesto * 4 * b, y + 39 * b, c, 9 * b)
    for lado in (-1, 1):
        p.line(x, y + 17 * b, x + lado * 19 * b, y + (19 + lado * gesto * 19) * b, c, 6 * b)
    p.path(f"M{x+gesto*4*b} {y+39*b}l{-11*b} {12*b}l{-6*b} {13*b}", "none", c, 6 * b)
    p.path(f"M{x+gesto*4*b} {y+39*b}l{16*b} {(12-21*abs(gesto))*b}l{5*b} {13*b}", "none", c, 6 * b)


def _avance(p):
    for x, y, c, t in [
        (177, 58, terracota, 1.5),
        (490, 68, verde, 1.4),
        (549, 63, azul, 1.15),
        (605, 61, lila, 0.92),
    ]:
        _figura(p, x, y, c, t, 1)
    p.line(356, 37, 356, 171, celeste, 2)
    p.arrow(135, 78, 81, 40, azul, 4)
    p.dot(137, 87, 4, azul)
    p.arrow(603, 169, 411, 169, verde, 5)
    _etiquetas(p, "Gesto que atrae la mirada", "Dirección compartida")


def _proporciones(p):
    p.text(360, 48, "Temas de protesta en las canciones estudiadas", 23, tinta)
    p.box(60, 71, 258, 56, azul, 0)
    p.box(318, 71, 342, 56, verde, 0)
    p.text(189, 107, "43 %", 26, blanco)
    p.text(489, 107, "Resto del grupo", 21, blanco)
    p.text(189, 156, "Con protesta", 20, azul)
    p.text(489, 156, "Sin esa temática", 20, verde)
    _pie(p, "UNSCH · Estudio del carnaval de Ayacucho de 2023")


def _distancia(p):
    for i, (x, d) in enumerate([(190, 32), (528, 88)]):
        c = colores[i]
        for lado in [-1, 1]:
            a = x + lado * d
            p.dot(a, 104, 29, fondos[i], c, 3)
            p.dot(a - lado * 16, 101, 4, c)
            p.line(a, 134, a + lado * 7, 159, c, 12)
        p.oval(x, 49, 55, 7, pardo)
        p.box(x - 25, 30, 50, 20, pardo, 6)
        if i:
            p.arrow(a - 9, 147, x + 7, 62, c, 4)
        else:
            p.path("M107 137 L88 72 L145 61", "none", lila, 4)
    p.line(360, 30, 360, 172, celeste, 2)
    _etiquetas(p, "Rostros próximos", "El sombrero como vínculo")


def _altura(p):
    for i, c in enumerate([azul, verde]):
        x = 93 + 345 * i
        y = 47 if i == 0 else 110
        p.box(x - 37, y + 1, 84, 48, c, 10)
        p.dot(x - 14, y + 20, 6, blanco)
        p.dot(x + 24, y + 20, 6, blanco)
        p.line(x - 3, y + 36, x + 13, y + 36, blanco, 3)
        _figura(p, x + 174, 102, gris, 0.92)
        p.arrow(x + 141, 99, x + 61, y + 22, c, 4)
    p.line(36, 108, 161, 108, tinta, 7)
    for a in range(47, 157, 22):
        p.line(a, 108, a, 169, gris, 3)
    p.line(35, 177, 682, 177, celeste, 3)
    _etiquetas(p, "Aparición desde arriba", "Acción en una misma escena")


def _valores(p):
    for i, c in enumerate([azul, "#f1d6be", oro]):
        x = 146 + i * 215
        p.box(x - 92, 36, 185, 136, blanco, 8, celeste, 2)
        p.box(x, 37, 91, 134, tinta, 4)
        p.dot(x, 104, 51, c)
        if i == 2:
            p.dot(x, 104, 24, "#202529")
    _etiquetas(p, "Azul", "Rosa pálido", "Amarillo y negro")


def _acentos(p):
    for i in range(2):
        x = 60 + i * 325
        c = colores[i]
        p.box(x, 46, 259, 25, c, 5)
        for j in range(5):
            a = x + 210 + j * 10 if not i else x + 26 + j * 52
            y = 127 + (j % 2) * 14
            p.line(a, 70, a, y, c, 4)
            p.dot(a, y + 6, 5 + i * 5, oro, pardo, 2)
    _etiquetas(p, "Énfasis en un extremo", "Acentos repartidos")


def _trama(p):
    for i, paso in enumerate([15, 35]):
        x = 64 + 335 * i
        for k in range(0, 253, paso):
            p.line(x + k, 51, x + k, 161, pardo, 6)
        for h in range(0, 110, paso):
            p.line(x, 53 + h, x + 247, 53 + h, oro, 6)
            for j in range((h // paso) % 2 * paso, 253, paso * 2):
                p.line(x + j, 49 + h, x + j, 57 + h, pardo, 6)
    _etiquetas(p, "Trama cerrada", "Aberturas mayores")


def _fibras(p):
    p.box(104, 38, 173, 23, azul, 5)
    for i in range(25):
        x = 108 + 6.8 * i
        p.line(x, 64, x + 7 * sin(i), 156 + 10 * sin(i * 3), azul if i % 3 else verde, 4)
    p.path("M453 44 L560 39 Q533 120 584 158 L421 166 Q466 98 453 44", fondos[2], lila, 3)
    for i in range(5):
        p.path(f"M{464+i*19} 49Q{476+10*i} 90 {440+i*31} 144", "none", lila, 3)
    _etiquetas(p, "Fibras que caen por separado", "Pliegues sobre un paño")


def _pajaros(p):
    for i, x in enumerate([180, 470, 578]):
        y = 100 if not i else (126 if i == 1 else 65)
        d = 1 if i != 1 else -1
        p.oval(x, y, 48, 27, fondos[i % 2])
        p.dot(x + d * 28, y - 16, 19, colores[i % 2])
        p.dot(x + d * 35, y - 19, 4, blanco)
        p.path(f"M{x+d*46} {y-20} l{d*19} 5 l{-d*19} 5Z", oro)
        p.arrow(x - 16 * d, y + 10, x + 18 * d, y + 10, colores[i % 2], 3)
    p.line(350, 34, 350, 166, celeste, 2)
    _etiquetas(p, "Orientación individual", "Direcciones opuestas")


def _planos(p):
    for x in [185, 529]:
        for h in [91, 62, 35]:
            p.oval(x, 114, h, h / 2, gris)
            p.oval(x, 114, h - 5, h / 2 - 5, blanco)
    p.dot(185, 78, 48, azul)
    p.path("M495 83 C422 51 587 18 539 74 C493 132 620 72 625 143", "none", verde, 9)
    _etiquetas(p, "Una forma tapa a otra", "Curvas que llevan la mirada")


def _direcciones(p):
    p.dot(186, 106, 69, blanco, azul, 5)
    p.box(162, 38, 48, 136, fondos[0], 0)
    for i in range(4):
        y = 42 + i * 33
        p.path(f"M186 {y} l20 14 -20 14 -20 -14Z", azul)
    p.path("M480 111 Q440 131 496 173 H556 Q612 131 572 111 Z", fondos[1], verde, 4)
    for i in range(5):
        p.arrow(502 + 12 * i, 97, 448 + i * 40, 67 - 16 * (2 - abs(i - 2)), verde, 4)
    _etiquetas(p, "Franja central", "Dispersión ascendente")


def _pez(p, x, y, d, c):
    p.oval(x, y, 18, 9, c)
    p.path(f"M{x-14*d} {y}l{-15*d} -10v20Z", c)
    p.dot(x + 8 * d, y - 1, 2.5, blanco)


def _ritmo(p):
    for i, (x, y) in enumerate(
        [(87, 58), (174, 76), (259, 45), (231, 117), (113, 142), (184, 157), (306, 152), (65, 101)]
    ):
        _pez(p, x, y, 1 if i % 3 else -1, azul)
    for j in range(3):
        for i in range(4):
            _pez(p, 412 + 72 * i, 54 + j * 48, 1, verde)
    p.line(359, 38, 359, 162, celeste, 2)
    _etiquetas(p, "Retorno con giros", "Repetición por hileras")


def _radial(p):
    p.box(73, 42, 229, 125, fondos[0], 4, azul, 3)
    for x in [105, 267]:
        for j in range(3):
            p.dot(x, 67 + 37 * j, 10, azul)
    p.dot(186, 104, 46, azul)
    for i in range(12):
        a = i * pi / 6
        p.line(529 + 22 * cos(a), 104 + 22 * sin(a), 529 + 66 * cos(a), 104 + 66 * sin(a), verde, 8)
    p.dot(529, 104, 12, oro)
    _etiquetas(p, "Centralidad por tamaño", "Radios que parten del centro")


def _puertas(p):
    for i, x in enumerate([187, 532]):
        p.path(f"M{x-104} 175V57L{x} 24l104 33V175Z", fondos[i], colores[i], 3)
        if i == 0:
            for a in [-1, 1]:
                for j in range(2):
                    p.flower(x + a * 55, 84 + 54 * j, 25)
        else:
            for j in range(9):
                alfa = (j + 1) * pi / 10
                p.line(
                    x + 22 * cos(alfa),
                    171 - 22 * sin(alfa),
                    x + 90 * cos(alfa),
                    171 - 90 * sin(alfa),
                    rojo if j % 2 else verde,
                    8,
                )
        p.line(x, 32, x, 174, tinta, 3)
    _etiquetas(p, "A ambos lados del eje", "Desde el centro inferior")


def _pisos(p):
    for i, x in enumerate([189, 533]):
        p.box(x - 144, 38, 288, 131, fondos[i], 5, colores[i], 3)
        p.line(x - 140, 107, x + 140, 107, colores[i], 3)
        for j in range(5):
            a = x + 55 * (j - 2)
            p.dot(a, 73, 23, rojo if j == 2 else colores[i])
            if i or j == 2:
                p.text(a, 80, "ABCDE"[j] if i else "?", 22, blanco)
            p.box(a - 14, 122, 28, 28, oro, 4)
    _etiquetas(p, "Centro según dedicación", "Secuencia fija de cinco")


def _reticula(p):
    for i, x in enumerate([185, 524]):
        p.box(x - 121, 30, 242, 141, fondos[i], 7)
        for a in range(4):
            for b in range(2):
                u = x - 84 + a * 56
                y = 65 + b * 69
                if i:
                    p.dot(u, y, 20, oro)
                    p.dot(u - 7, y - 2, 3, tinta)
                    p.dot(u + 7, y - 2, 3, tinta)
                else:
                    p.flower(u, y, 24)
        if i:
            for j in range(6):
                p.line(x - 97 + j * 39, 32, x - 97 + j * 39, 168, tinta, 5)
            for j in range(3):
                p.line(x - 117, 48 + j * 52, x + 117, 48 + j * 52, tinta, 5)
    _etiquetas(p, "Motivos de color intenso", "Retícula ante las figuras")


def _volumen(p):
    for s in (-1, 1):
        x = 190 + s * 97
        p.dot(x - 23 * s, 50, 18, azul)
        p.line(x - 19 * s, 73, x, 163, azul, 17)
        p.line(x - 12 * s, 88, x - 52 * s, 118, azul, 7)
    p.oval(190, 145, 35, 12, oro)
    for i in range(3):
        for j in range(4 - i):
            x = 455 + j * 49 + i * 24.5
            y = 61 + i * 44
            p.dot(x, y, 24, blanco, verde, 3)
            p.dot(x, y, 14, blanco, verde, 2)
            p.dot(x, y, 6, oro)
    _etiquetas(p, "Siluetas hacia el centro", "Trama de curvas finas")


def _formas(p):
    for i, x in enumerate([185, 531]):
        if i == 0:
            p.box(92, 64, 78, 101, azul, 1)
            p.path("M176 165v-123L270 165Z", verde)
            p.box(148, 111, 55, 54, oro, 0)
        else:
            p.box(x - 103, 36, 206, 130, fondos[i], 6, verde, 4)
            for j in (-1, 1):
                p.flower(x + 70 * j, 102, 22)
            p.box(x - 42, 47, 84, 108, blanco, 4)
            _figura(p, x, 69, verde, 1.2)
    _etiquetas(p, "Módulos que se pueden mover", "Escena entre puertas")


def _retorno(p):
    for i, x in enumerate([186, 534]):
        p.box(x - 140, 37, 280, 127, oro if i == 0 else "#635f62", 5)
        p.path(f"M{x-140} 37h280v25l-66 23-66-30-100 22-48-14Z", tinta)
        p.path(f"M{x-140} 164v-30l70-36 33 19 85-28 92 43v32Z", terracota)
    _etiquetas(p, "Día · Modelo de contraste", "Noche · Cambia el entorno")


def _escala(p):
    for i, (titulo, x, alto, ancho) in enumerate(
        [("Cascada", 143, 400, 150), ("Momento II A", 357, 120, 145), ("Momento II B", 575, 140, 145)]
    ):
        p.box(x - ancho * 0.18, 169 - alto * 0.36, ancho * 0.36, alto * 0.36, colores[i], 0)
        p.line(x - 68, 171, x + 68, 171, gris, 2)
        p.text(x, 198, titulo, 20, colores[i])
        p.text(x, 226, f"{alto} × {ancho} cm", 20, tinta)


def _mural(p):
    p.box(64, 38, 592, 129, fondos[1], 8)
    for i in range(17):
        a = 80 + 35 * i
        p.dot(a, 68 + 10 * sin(i), 12, azul)
        p.dot(a, 137 + 10 * sin(i - 1), 12, rojo)
    for x in [243, 465]:
        p.box(x, 38, 26, 130, lila, 1)
        for j in range(5):
            p.path(f"M{x+13} {39+j*26}l11 12 -11 12 -11 -12Z", oro)
    p.arrow(101, 102, 606, 102, tinta, 4)
    _pie(p, "Dos franjas separan sectores · Una mirada puede enlazarlos")


def _via(p):
    p.path("M197 182L322 26H407L547 182Z", tinta)
    p.path("M48 182V26H304L176 182Z", fondos[0])
    p.path("M671 182V26H425L568 182Z", fondos[1])
    for j in range(3):
        for i in range(3):
            y = [50, 91, 146][j]
            w = [20, 36, 63][j]
            x = 365 + (i - 1) * 1.24 * w
            p.box(x - w / 2, y - w * 0.4, w, w * 0.8, [oro, verde, rojo][(i + j) % 3], 4, blanco, 1)
            p.box(x - w * 0.3, y - w * 0.25, w * 0.6, w * 0.25, blanco, 1)
    for j in range(5):
        for s in [-1, 1]:
            p.dot(362 + s * (157 + j * 26), 51 + j * 25, 8 + j * 1.4, azul if s < 0 else verde)
    _pie(p, "Esquema de la vía · Se estrecha hacia el fondo")


def _islas(p):
    p.path("M65 136L109 111 136 60 222 52 244 91 278 98 310 136Z", pardo)
    p.line(40, 140, 331, 140, azul, 4)
    for x in (81, 268):
        p.path(f"M{x} 139h42l-8 11h-26Z", tinta)
        p.path(f"M{x+15} 133v-25l17 25Z", azul)
    for x, y in [(487, 145), (514, 95), (580, 50)]:
        p.oval(x, y, 44, 17, pardo)
    p.line(360, 38, 360, 166, celeste, 2)
    _etiquetas(p, "Perfil ante el horizonte", "Vista superior esquemática")


def _grupos(p):
    for i, x in enumerate([185, 535]):
        p.box(x - 143, 33, 286, 135, fondos[i], 8)
        for j in range(5):
            u = x + (j - 2) * 49
            v = 77 - j * 9 if i and j < 3 else 62 + j * 8 if i else 59 + abs(j - 2) * 8
            p.dot(u, v, 11, colores[i])
            p.line(u, v + 16, u + i * (2 - j) * 10, 132, colores[i], 12)
        p.box(x - 130, 117, 260, 20, oro, 5)
    _etiquetas(p, "Mesa como referencia", "Horizontal e inclinaciones")


def _encuadre(p):
    _figura(p, 177, 62, azul, 1.25)
    p.box(47, 32, 260, 137, "none", 8, azul, 4)
    p.box(425, 32, 228, 137, fondos[2], 8, lila, 4)
    p.oval(539, 87, 39, 48, lila)
    p.path("M452 166Q539 100 626 166Z", lila)
    p.line(477, 61, 601, 61, tinta, 11)
    p.box(495, 31, 87, 31, tinta, 5)
    _etiquetas(p, "Cuerpo y espacio circundante", "Recorte próximo al rostro")


def _gradacion(p):
    niveles = ["#172939", "#354658", "#516474", "#677c89", "#84949f", "#9facb7", "#b9c4cf", "#d6e2ef"]
    for i, c in enumerate(niveles):
        p.box(45 + i * 37, 43, 37, 122, c, 0)
    for i in range(10):
        for j in range(4):
            valor = min(7, max(0, int(0.8 * i) + (((i + j * 3) % 5) - 2)))
            p.box(375 + i * 30, 43 + j * 30, 30, 30, niveles[valor], 0)
    _etiquetas(p, "Transición tonal", "Simulación de pérdida de detalle")


def _portadas(p):
    p.box(112, 27, 136, 151, "#e6e1d8", 3)
    p.line(132, 45, 198, 45, tinta, 6)
    p.oval(180, 91, 22, 30, gris)
    p.box(123, 135, 114, 23, tinta, 2)
    p.box(442, 27, 216, 151, oro, 2)
    for j in range(15):
        p.oval(471 + (j * 44) % 153, 65 + (j * 37) % 85, 28, 25, [rojo, verde, lila, oro][j % 4])
    p.box(460, 57, 147, 17, tinta, 3)
    _etiquetas(p, "Título en zona despejada", "Título sobre campo de color")


def _arcos(p, clave):
    for i, x in enumerate([190, 530]):
        c = colores[i]
        if clave == 45:
            ancho = 158 + 94 * i
            p.box(x - ancho / 2, 80, ancho, 85, fondos[i], 0, c, 3)
            for s in [-1, 1]:
                u = x + s * (ancho / 2 - 17)
                p.box(u - 18, 40, 36, 125, c, 0)
                p.dot(u, 37, 15, c)
                p.box(u - 7, 46, 14, 20, blanco, 6)
            p.path(f"M{x-43} 163V77Q{x} 25 {x+43} 77V163Z", c)
            p.box(x - 15, 113, 30, 51, blanco, 10)
        else:
            cantidad = 4 if i == 0 else 3
            for j in range(cantidad):
                u = x - 120 + j * 240 / cantidad
                w = 240 / cantidad
                p.path(f"M{u} 149V98Q{u+w/2} 40 {u+w} 98V149", "none", c, 6)
            if clave == 46:
                if i == 0:
                    p.box(x - 25, 105, 17, 69, pardo, 4)
                    for a, b in [(-51, 103), (-24, 74), (8, 107), (-13, 105)]:
                        p.dot(x + a, b, 39, verde)
                else:
                    p.oval(x, 163, 61, 12, azul)
                    p.box(x - 10, 92, 20, 70, celeste, 4)
                    p.oval(x, 103, 38, 10, azul)
            else:
                p.line(x - 135, 58, x + 136, 58, c, 10)
                if i == 1:
                    for j in range(4):
                        p.box(x - 130 + j * 80, 65, 20, 88, c, 1)
    if clave == 45:
        _etiquetas(p, "Centro ascendente", "Mayor extensión lateral")
    elif clave == 46:
        _etiquetas(p, "Árbol en primer plano", "Fuente sobre el eje")
    else:
        _etiquetas(p, "Mayor abertura visible", "Apoyos anchos y huecos")


def _reloj(p):
    p.box(100, 77, 520, 90, fondos[0], 0, azul, 4)
    p.box(302, 56, 116, 111, blanco, 1, tinta, 4)
    p.box(335, 113, 50, 57, azul, 13)
    p.dot(360, 60, 30, blanco, tinta, 4)
    p.path("M360 38V60L375 68", "none", tinta, 4)
    for i in range(4):
        for s in [-1, 1]:
            p.box(358 + s * (88 + 46 * i) - 11, 102, 26, 45, azul, 5)
    p.arrow(672, 151, 405, 52, rojo, 4)
    _pie(p, "El reloj y el ingreso marcan un eje común")


def _puentes(p):
    p.line(56, 57, 323, 57, azul, 10)
    for i in range(4):
        x = 56 + 66 * i
        p.path(f"M{x} 57l33 77 33-77", "none", azul, 5)
    p.line(89, 134, 287, 134, azul, 6)
    p.line(390, 57, 655, 57, verde, 13)
    for j in range(3):
        x = 395 + j * 85
        p.path(f"M{x} 141Q{x} 66 {x+42} 66T{x+85} 141", "none", verde, 10)
    p.line(385, 154, 668, 154, celeste, 4)
    _etiquetas(p, "Ritmo de diagonales", "Ritmo de arcos")


def _plan_general(p):
    p.box(61, 45, 257, 102, celeste, 1)
    p.box(160, 20, 58, 127, azul, 2)
    p.line(65, 153, 315, 153, azul, 5)
    p.marker(186, 139, 18, verde)
    p.path("M400 72L529 27 664 76V152L529 121 400 152Z", fondos[1], verde, 4)
    p.path("M400 91L529 51 664 91M529 27V122", "none", verde, 4)
    _etiquetas(p, "Fachada y plaza", "Vista de dos frentes")


def _tension(p):
    p.box(52, 28, 142, 146, tinta, 8)
    p.dot(115, 76, 20, oro)
    p.line(109, 96, 97, 152, oro, 15)
    p.path("M102 109L137 132V101M105 109L152 78V39", "none", oro, 8)
    _figura(p, 305, 88, azul, 1.1, 0.45)
    _figura(p, 389, 43, rojo, 1.2, -0.6)
    _figura(p, 586, 62, verde, 1.45, -1)
    p.line(255, 164, 456, 164, gris, 4)
    p.line(504, 164, 660, 164, gris, 4)
    _etiquetas(p, "Gesto", "Suspensión", "Apertura")


def _luces(p):
    p.box(47, 31, 626, 143, "#14243d", 12)
    p.path("M95 32L256 174H416L124 31Z", "#67542a")
    p.path("M486 31L271 174H481L508 31Z", "#355aae")
    for i, (x, y, c) in enumerate(
        [(188, 103, celeste), (329, 54, oro), (449, 107, celeste), (559, 104, celeste)]
    ):
        _figura(p, x, y, c, 0.94, 0.5 - i * 0.25)
    _pie(p, "Ejemplo de escena · La luz diferencia zonas de atención")


def _asistencia(p):
    for i, (grupo, v1, v2) in enumerate([("Semestral", 21.5, 25.2), ("Mensual", 8.7, 6.5)]):
        for j, valor in enumerate([v1, v2]):
            y = 27 + 82 * i + 34 * j
            p.text(133, y + 19, grupo, 18, tinta, True, 105, "end")
            p.text(193, y + 19, str(2023 + j), 18, colores[j], True, 58)
            p.box(235, y, 319, 24, "#e5eef6", 0)
            p.box(235, y, valor * 319 / 30, 24, colores[j], 0)
            p.text(620, y + 20, str(valor).replace(".", ",") + " %", 20, colores[j], True, 89)
    p.text(235, 197, "0 %", 15, tinta)
    p.text(554, 197, "30 %", 15, tinta)
    p.text(360, 226, "INEI · ENAPRES · Asistentes al teatro de 14 años a más", 18, gris, True, 624)


def _rombo(p):
    p.path("M56 100L182 29 308 100 182 170Z", terracota, tinta, 5)
    p.path("M92 100L182 53 275 100 182 149Z", oro, tinta, 3)
    p.dot(156, 94, 11, tinta)
    p.dot(208, 94, 11, tinta)
    p.line(154, 122, 210, 122, tinta, 7)
    p.path("M405 62L536 26 660 63V164L536 126 405 164Z", "#eac895", pardo, 4)
    p.line(536, 26, 536, 126, pardo, 4)
    for x, y in [(457, 92), (504, 81), (570, 85), (618, 95)]:
        p.path(f"M{x-16} {y}l16 -23 16 23 -16 23Z", "none", pardo, 4)
    _etiquetas(p, "Detalle de un motivo", "Dos caras del muro")


def aprecia10(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    rutas = {
        1: _avance,
        5: _proporciones,
        6: _distancia,
        9: _altura,
        14: _valores,
        15: _acentos,
        16: _trama,
        17: _fibras,
        19: _pajaros,
        20: _planos,
        21: _direcciones,
        22: _ritmo,
        23: _radial,
        25: _puertas,
        26: _pisos,
        27: _reticula,
        29: _volumen,
        30: _formas,
        31: _retorno,
        32: _escala,
        33: _mural,
        34: _via,
        35: _islas,
        37: _grupos,
        39: _encuadre,
        40: _gradacion,
        42: _portadas,
        44: _reloj,
        47: _puentes,
        49: _plan_general,
        50: _tension,
        52: _luces,
        54: _asistencia,
        56: _rombo,
    }
    if n in rutas:
        rutas[n](p)
    elif n in {43, 45, 46}:
        _arcos(p, n)
    elif n in {2, 11, 18, 57}:
        _tramos(p, partes, simbolos, n in {2, 57})
    elif n in {7, 10, 28, 38, 48, 59, 60}:
        _globos(p, partes, simbolos)
    elif n in {4, 8, 12, 13, 24, 41, 55, 58}:
        _bifurcar(p, partes, simbolos)
    else:
        _ficha(p, partes, simbolos)
    p.cap(ficha["diagram"]["title"])
    return p.out()
