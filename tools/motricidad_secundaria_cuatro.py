"""Relaciones de espacio, tiempo y movimiento en Educación Física de cuarto de secundaria."""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10efm.json"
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
    p.dot(110, 207, 24, blanco)
    _simbolo(p, 110, 207, simbolos[-1], 34)
    p.text(389, 216, partes[-1]["label"] + " · " + partes[-1]["detail"], 24, blanco, True, 494)


def _etiquetas(p, *textos):
    ancho = 646 / len(textos)
    for i, s in enumerate(textos):
        x = 37 + ancho * i
        p.box(x, 190, ancho - 6, 48, fondos[i], 10)
        p.text(x + ancho / 2 - 3, 221, s, 21, colores[i], True, ancho - 20)


def _recta(p, n):
    inicio, fin, seleccion, pie = {
        1: (2, 10, {5: 1, 6: 1, 7: 1}, "Margen de una casilla alrededor de la referencia 6"),
        3: (1, 9, {3: 0, 4: 2, 7: 1}, "Aviso en 3 · Cambia en 4 · Se detiene en 7"),
        7: (7, 13, {10: 1}, "A coincide tres veces en 12 · B llega a 8, 10 y 12"),
        17: (1, 9, {2: 0, 4: 2, 5: 1, 8: 0}, "Dos destinos en azul · Bases posibles en 4 y 5"),
    }[n]

    def x(z):
        return 68 + (z - inicio) * 584 / (fin - inicio)

    for z in range(inicio, fin + 1):
        i = seleccion.get(z)
        p.box(x(z) - 32, 93, 64, 52, fondos[i] if i != None else "#edf1f4", 7)
        p.text(x(z), 129, z, 27, colores[i] if i != None else gris)
    if n == 1:
        p.arrow(x(6), 37, x(6), 82, verde)
        for a in [4, 5, 7, 8]:
            p.marker(x(a), 164, 12, verde if 5 <= a <= 7 else rojo)
        p.text(x(6), 169, "Finales", 17, tinta)
    elif n == 3:
        for a, b, c in [(3, 4, azul), (4, 7, lila)]:
            p.arrow(x(a), 61, x(b) - 7, 61, c)
            p.text((x(a) + x(b)) / 2, 46, str(b - a), 19, c)
    elif n == 7:
        p.text(67, 69, "A", 22, azul)
        p.text(67, 173, "B", 22, lila)
        for n in (8, 10, 12):
            p.marker(x(n), 162, 12, lila)
        p.dot(x(12), 56, 24, azul)
        p.text(x(12), 64, "3", 22, blanco)
    else:
        for a in [2, 8]:
            p.arrow(x(5), 57, x(a), 57, verde)
            p.text((x(5) + x(a)) / 2, 46, "3", 19, verde)
    _pie(p, pie)


def _listas(p, n):
    rotulos, datos, pie = {
        5: (
            ("Continuo", "Con pausa"),
            (("4 dentro", "5 fuera", "6 fuera"), ("6 dentro", "5 dentro", "7 dentro")),
            "Se verifican lugar y tiempo en el mismo intento",
        ),
        12: (
            ("Elige libre", "Elige ocupada"),
            (("3 libres", "1 ocupada"), ("1 libre", "0 ocupadas")),
            "Columnas de llegada · Zona libre y zona ocupada",
        ),
        18: (
            ("Fase", "Cuenta"),
            (("Interviene", "Se retira", "Zona libre"), ("2", "3 a 5", "Desde 6")),
            "Esperar que termine el retiro antes de volver a entrar",
        ),
        22: (
            ("Indicio", "Destino"),
            (("Izq.", "Izq.", "Izq.", "Izq."), ("Izq.", "Der.", "Izq.", "Der.")),
            "La orientación inicial y el destino pueden diferir",
        ),
        36: (
            ("Tránsito", "Persona"),
            (("Trazo", "Trazo", "Trazo", "Pausa"), ("Espera", "Espera", "Espera", "Observa")),
            "Dos planos por turnos · Una versión en mesa",
        ),
        49: (
            ("Recorrido A", "Recorrido B"),
            (("Ida", "Ida", "Vuelta", "Vuelta"), ("Ida", "Ida", "Ida", "Vuelta")),
            "Dos cierres en la cuarta cuenta",
        ),
        55: (
            ("Río", "Camino"),
            (("0", "·", "2", "·", "4", "·", "6"), ("0", "·", "·", "3", "·", "·", "6")),
            "Desde el inicio común hasta el primer reencuentro",
        ),
        56: (
            ("Vista", "Palabra"),
            (("Aviso", "Gesto", "·"), ("·", "Aviso", "Gesto")),
            "Los avisos difieren en una cuenta",
        ),
        59: (
            ("Completa", "Breve"),
            (("Aislarse", "Invitar", "Respuesta", "Repetir"), ("Aislarse", "Invitar", "Respuesta", "·")),
            "Cada bloque activo dura seis cuentas",
        ),
    }[n]
    ancho = 472 / len(datos[0])
    for i, fila in enumerate(datos):
        y = 55 + i * 65
        p.text(115, y + 33, rotulos[i], 22, tinta, True, 154)
        for j, t in enumerate(fila):
            x = 202 + ancho * j
            if i == 0 and n in (49, 55, 56):
                p.text(x + ancho / 2, 45, str(j + {49: 1, 55: 0, 56: 3}[n]), 19, gris)
            c = (
                1
                if n == 49 and t == "Vuelta"
                else 0 if n == 49 or n == 56 and t == "Aviso" else 1 if n == 56 else i
            )
            p.box(x, y, ancho - 5, 50, "#edf1f4" if t == "·" else fondos[c], 9)
            if n == 55 and t != "·":
                p.dot(x + ancho / 2 - 2, y + 25, 13, colores[c])
            else:
                p.text(
                    x + ancho / 2 - 2, y + 33, t, 23, gris if t == "·" else colores[c], True, ancho - 15
                )
    _pie(p, pie)


def _barras(p, n):
    etiquetas, datos, pie = {
        8: (
            ("Sesión 1", "Sesión 2"),
            [(6, 8), (8, 12)],
            "Segmentos coloreados · Aciertos de cada sesión",
        ),
        9: (("Vistos", "Ocultos"), [(4, 6), (0, 2)], "4 logrados · 2 pendientes · 2 sin dato"),
        13: (
            ("Marca A", "Marca B", "Marca C"),
            [(4, 9), (6, 9), (9, 9)],
            "Recorridos ficticios sobre nueve cuadros",
        ),
        23: (
            ("Serie A", "Serie B"),
            [(10, 10, 10), (8, 9, 13)],
            "Duración de los tres sectores · Escala en segundos",
        ),
    }[n]
    for i, fila in enumerate(datos):
        y = 61 + i * 69 if len(datos) == 2 else 53 + i * 53
        p.text(112, y + 7, etiquetas[i], 22, tinta, True, 153)
        if n == 23:
            x = 194
            for j, u in enumerate(fila):
                p.box(x, y - 24, u * 16 - 3, 48, fondos[j], 6)
                p.text(x + u * 8, y + 8, str(u), 23, colores[j])
                x += u * 16
        else:
            a, b = fila
            ancho = 410 / (6 if n == 9 else b)
            for j in range(b):
                color = (
                    verde
                    if n == 9 and j < a
                    else rojo if n == 9 and i == 0 else colores[i] if n != 9 and j < a else "#d9e2e8"
                )
                p.box(190 + ancho * j, y - 17, ancho - 4, 34, color, 5)
            t = f"{a}/{b}" if n == 8 else str(a) if n == 13 else ("4 y 2" if i == 0 else "2")
            p.text(645, y + 8, t, 21, tinta, True, 68)
    _pie(p, pie)


def _puerta(p, n):
    if n == 2:
        for i, (x, nombre) in enumerate([(190, "Izquierda"), (360, "Centro"), (530, "Derecha")]):
            p.arrow(360, 165, x, 72, colores[i], 6)
            p.text(x, 52, nombre, 23, colores[i])
        p.dot(360, 165, 13, tinta)
        _pie(p, "Tres direcciones desde un origen cómodo")
    elif n == 4:
        p.box(52, 49, 330, 172, fondos[0], 10, azul, 3)
        p.dot(218, 133, 40, blanco, azul, 3)
        p.box(174, 34, 88, 32, tinta, 5)
        p.text(218, 57, "Puerta", 19, blanco)
        p.arrow(218, 132, 372, 132, verde, 6)
        p.text(218, 207, "Círculo central", 20, tinta)
        p.box(402, 87, 38, 92, pardo, 8)
        p.text(537, 139, "Banca", 26, pardo)
        p.text(536, 69, "Puerta al norte", 20, tinta)
        p.text(536, 205, "Banca al este", 20, tinta)
    elif n == 15:
        for i, x in enumerate([153, 360, 567]):
            p.box(x - 64, 41, 128, 128, "#edf1f4", 0, gris, 3)
            p.add(f'<g transform="rotate({i*45} {x} 105)">')
            p.box(x - 64, 73, 128, 64, fondos[i], 0, colores[i], 4)
            p.add("</g>")
            p.dot(x, 105, 6, tinta)
        _etiquetas(p, "Inicio", "Durante el giro", "Final")
    elif n == 16:
        p.line(114, 49, 606, 49, tinta, 7)
        p.text(360, 35, "Pared · 5", 20, tinta)
        p.arrow(234, 175, 360, 49, azul, 5)
        p.arrow(360, 49, 486, 175, verde, 5)
        for x in (234, 486):
            p.line(x, 53, x, 167, "#a7b5c2", 2)
        p.text(171, 175, "2", 23, azul)
        p.text(557, 175, "8", 23, verde)
        _pie(p, "Modelo en planta · Dos tramos simétricos")
    elif n == 20:
        p.box(120, 48, 520, 122, "#f9e6b2", 7)
        p.line(120, 41, 120, 177, tinta, 6)
        p.text(123, 34, "Línea", 18, tinta)
        for i, (m, c) in enumerate([(405, rojo), (420, azul), (425, verde)]):
            x = 120 + m * 1.02
            y = 70 + 40 * i
            p.line(124, y, x, y, c, 3)
            p.oval(x, y, 14, 8, c)
            p.text(x + 56, y + 7, str(m), 20, c)
        _pie(p, "Medida perpendicular a la línea · Centímetros")
    elif n == 21:
        for x in (180, 360, 540):
            p.line(x, 44, x, 173, "#dce4eb", 2)
        for i, valores in enumerate([(2, 5, 7), (8, 5, 3)]):
            puntos = [(180 + j * 180, 195 - 19 * v) for j, v in enumerate(valores)]
            for a, b in zip(puntos, puntos[1:]):
                p.line(*a, *b, colores[i], 5)
            for j, (x, y) in enumerate(puntos):
                p.marker(x, y, 9, colores[i])
                if not (i and j == 1):
                    p.text(
                        x - 25 if j == 0 else x + 25 if j == 2 else x,
                        y - 17 if j == 1 else y + 6,
                        valores[j],
                        21,
                        tinta,
                    )
            p.text(110, puntos[0][1] + 7, ("X", "Y")[i], 25, colores[i])
        _etiquetas(p, "Inicio", "Medio", "Final")
    elif n == 24:
        for i, (x, d) in enumerate([(202, 1), (521, 6)]):
            p.box(x - 120, 45, 240, 120, fondos[i], 4)
            for v in [x - 120, x + 120]:
                p.line(v, 41, v, 169, tinta, 6)
            z = x - 120 + d * 20
            p.dot(z, 105, 40, blanco, rojo if i == 0 else verde, 4)
            p.dot(z, 105, 6, tinta)
            p.text(x, 31, "12 cm de abertura", 17, tinta)
        _etiquetas(p, "Centro a 1 cm del borde", "Centro a 6 cm del borde")


def _escena(p, n):
    if n == 26:
        for i, x in enumerate((151, 360, 569)):
            d = [74, 45, 17][i]
            for lado in (-1, 1):
                a = x + lado * d
                p.line(a, 55, a, 156, colores[i], 16)
            if i < 2:
                p.arrow(x + 90, 105, x + 119, 105, gris, 3)
        _etiquetas(p, "Abertura", "Se reduce", "Casi cerrada")
    elif n == 27:
        p.dot(360, 60, 21, azul)
        for lado in [-1, 1]:
            p.arrow(360, 82, 360 + lado * 153, 156, verde, 6)
        p.dot(193, 161, 13, verde)
        p.dot(527, 161, 13, verde)
        _pie(p, "Dos recorridos desde un mismo origen")
    elif n == 31:
        p.box(82, 35, 555, 140, fondos[0], 5)
        p.box(133, 28, 102, 22, azul, 4)
        p.box(599, 35, 31, 140, pardo, 4)
        p.arrow(182, 61, 350, 117, azul)
        p.arrow(368, 117, 579, 80, verde)
        for x, y in [(178, 60), (360, 120), (585, 79)]:
            p.dot(x, y, 11, tinta)
        _etiquetas(p, "Puerta", "Centro del patio", "Pared")
    elif n == 32:
        for i, x in enumerate((147, 360, 573)):
            p.box(x - 83, 34, 166, 132, fondos[i], 9, colores[i], 3)
            r = [10, 20, 40][i]
            p.dot(x, 101, r, colores[i])
        _etiquetas(p, "Lejos", "Se acerca", "Reconocimiento")
    elif n == 38:
        for i in range(3):
            for j in range(3):
                x = 132 + i * 221 + (j - 1) * 55
                y = 137 if j != i else 66
                p.dot(x, y, 16, colores[i] if j == i else "#8c9eae")
                p.line(x, y + 20, x, 163, colores[i] if j == i else "#8c9eae", 11)
        _etiquetas(p, "Inicia A", "Destaca B", "Cierra C")
    elif n == 39:
        for i, activos in enumerate([[1, 4], [1, 3, 4], [1, 2, 3, 4]]):
            y = 36 + i * 72
            p.text(115, y + 33, ["Extremos", "Entra 3", "Entra 2"][i], 22, tinta, True, 140)
            for j in range(4):
                activo = j + 1 in activos
                x = 212 + 114 * j
                p.box(x, y, 109, 51, colores[i] if activo else "#e6edf2", 8)
                p.text(x + 55, y + 34, str(j + 1), 22, blanco if activo else gris)
    elif n == 48:
        for i, x in enumerate((200, 520)):
            for j in (-1, 1):
                d = (j if i == 0 else -1) * 36
                p.arrow(
                    x + j * 68 - 49, 108 - d, x + j * 68 + 49, 108 + d, azul if j == -1 else verde, 7
                )
        _etiquetas(p, "Inclinaciones distintas", "Direcciones paralelas")
    elif n == 57:
        p.text(360, 47, "Público frente al sur", 21, lila)
        p.arrow(360, 58, 360, 89, lila, 4)
        p.text(93, 119, "Puerta", 22, azul)
        p.text(616, 119, "Árbol", 22, verde)
        p.arrow(155, 112, 550, 112, tinta, 5)
        p.arrow(360, 167, 360, 137, azul, 4)
        _pie(p, "Público frente al norte")


def _ronda(p, n):
    import math as calculo

    if n == 50:
        for k in range(6):
            a = k * calculo.pi / 3
            x = 197 + 86 * calculo.sin(a)
            y = 130 - 86 * calculo.cos(a)
            c = azul if k == 2 else verde if k in (3, 4) else gris
            p.dot(x, y, 23, c)
            p.text(x, y + 8, k + 1, 23, blanco)
        for i, (c, t) in enumerate(
            [(azul, "Aviso en 3"), (verde, "Inicio en 4 o 5"), (gris, "Observar")]
        ):
            p.dot(408, 69 + i * 63, 10, c)
            p.text(440, 76 + i * 63, t, 23, c, True, 228, "start")
    elif n in (45, 51):
        puntos = [(104, 65), (314, 65), (314, 201), (104, 201)]
        for i, (x, y) in enumerate(puntos):
            a, b = puntos[(i + 1) % 4]
            dx = a - x
            dy = b - y
            longitud = (dx**2 + dy**2) ** 0.5
            c = verde if i == 3 else azul
            p.arrow(
                x + dx * 30 / longitud,
                y + dy * 30 / longitud,
                a - dx * 34 / longitud,
                b - dy * 34 / longitud,
                c,
                5,
            )
            p.dot(x, y, 25, c)
            p.text(x, y + 8, "ABCD"[i] if n == 45 else i + 1, 24, blanco)
        if n == 45:
            p.lines(525, 96, "El último enlace cierra la ronda", 269, 100, 26, tinta, True, 3)
            p.text(525, 192, "D regresa a A", 25, verde)
        else:
            for i, v in enumerate(["Invitar", "Recibir", "Transformar", "Devolver"]):
                p.text(460, 65 + 46 * i, str(i + 1) + " · " + v, 24, colores[i], True, 218, "start")
    elif n == 53:
        p.oval(360, 135, 285, 109, "#eff5f9")
        p.box(239, 73, 242, 125, fondos[0], 8, azul, 3)
        for i, (x, y) in enumerate(((239, 73), (481, 73), (481, 198), (239, 198))):
            p.dot(x, y, 10, colores[i])
            d = 1 if i in (1, 2) else -1
            h = 1 if i >= 2 else -1
            for j in range(2):
                a, b = ((x + 41 * d, y + 35 * h), (x + 128 * d, y + 2 * h))[1 - j if i % 2 == 0 else j]
                p.line(x, y, a, b, colores[i], 4)
                p.dot(a, b, 21, colores[i])
                p.text(a, b + 7, "ABCDEFGH"[2 * i + j], 21, blanco)
        p.text(360, 144, "4 esquinas", 24, tinta)
    elif n == 54:
        p.dot(151, 105, 48, verde)
        p.path("M360 51 L416 151 H304 Z", rojo)
        p.box(523, 60, 90, 90, azul, 4)
        _etiquetas(p, "Abrir", "Trazar", "Invertir una vez")


def motriz10(clave):
    numero = int(clave)
    ficha = _fichas()[numero]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((numero - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if numero in (1, 3, 7, 17):
        _recta(p, numero)
    elif numero in (5, 12, 18, 22, 36, 49, 55, 56, 59):
        _listas(p, numero)
    elif numero in (8, 9, 13, 23):
        _barras(p, numero)
    elif numero in (2, 4, 15, 16, 20, 21, 24):
        _puerta(p, numero)
    elif numero in (26, 27, 31, 32, 38, 39, 48, 57):
        _escena(p, numero)
    elif numero in (45, 50, 51, 53, 54):
        _ronda(p, numero)
    elif numero in (6, 10, 40, 43):
        _bifurcar(p, partes, simbolos)
    elif numero in (30, 46, 58):
        _globos(p, partes, simbolos)
    elif numero in (19, 28, 42, 47):
        _ficha(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, True)
    p.cap(ficha["diagram"]["title"])
    return p.out()
