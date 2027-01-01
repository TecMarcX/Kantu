"""Diagramas de competencias digitales para segundo de secundaria."""

from math import sin as seno, cos as coseno, pi
from functools import lru_cache
from json import loads as cargar
from pathlib import Path as Ruta
from figures import (
    SVG,
    ink as tinta,
    gray as gris,
    blue as azul,
    white as blanco,
    mint as verde,
    gold as amarillo,
    violet as violeta,
)


@lru_cache(maxsize=1)
def _diagramas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08trd.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def digital8(clave):
    numero = int(clave)
    datos = _diagramas()[numero]
    grupo = (numero - 1) // 6
    plano = SVG([0, 4, 1, 3, 2, 0, 1, 4][grupo])
    rojo = "#B44142"
    cobre = "#9E5229"
    arena = "#F4D79D"
    marfil = "#FFF4DE"
    cielo = "#DAEDFC"
    menta = "#CAECE0"
    azulino = "#82B0DC"
    paleta = [azul, verde, violeta, cobre, rojo, azul, verde, violeta][grupo]
    plano.box(18, 14, 318, 235, blanco, 17)
    for orden, apartado in enumerate(datos["items"]):
        alto = 16 + 79 * orden
        plano.box(349, alto, 352, 74, blanco, 15)
        plano.box(
            362,
            alto + 15,
            6,
            44,
            [paleta, verde if paleta != verde else azul, violeta if paleta != violeta else cobre][orden],
            3,
        )
        plano.text(382, alto + 30, apartado["label"], 23, tinta, True, 301, "start")
        plano.text(382, alto + 55, apartado["detail"], 19, gris, False, 302, "start")
    plano.cap("Esquema · " + datos["title"])
    linea = plano.line
    punto = plano.dot
    flecha = plano.arrow

    def cuadro(x, y, ancho, alto, color, borde="none", grosor=2, radio=6):
        plano.box(x, y, ancho, alto, color, radio, borde, grosor)

    def rotulo(x, y, mensaje, color=tinta, ancho=265, tamano=18):
        plano.text(x, y, mensaje, tamano, color, True, ancho)

    def tarjeta(x, y, mensaje, ancho=128, color=cielo, borde=azul, tamano=18):
        cuadro(x - ancho / 2, y - 19, ancho, 38, color, borde, 2, 10)
        rotulo(x, y + 6, mensaje, tinta, ancho - 10, tamano)

    def unir(a, b, c, invertido=False):
        for x in (103, 251):
            if invertido:
                flecha(177, 112, x, 154, verde, 4)
            else:
                flecha(x, 97, 162 if x < 177 else 192, 139, verde, 4)
        y = 185 if invertido else 65
        tarjeta(103, y, a, 137)
        tarjeta(251, y, b, 137, menta, verde)
        tarjeta(177, 70 if invertido else 183, c, 218, marfil, cobre, 22)

    def parejas(a, b, c, d):
        for j, (u, v) in enumerate([(a, b), (c, d)]):
            y = 83 + 94 * j
            tarjeta(96, y, u, 116)
            flecha(162, y, 191, y, tinta, 4)
            tarjeta(258, y, v, 116, menta, verde)

    def tres(a, b, c):
        for i, (t, color, borde) in enumerate([(a, cielo, azul), (b, menta, verde), (c, marfil, cobre)]):
            y = 56 + i * 75
            if i:
                flecha(177, y - 48, 177, y - 25, tinta, 4)
            tarjeta(177, y, t, 235, color, borde, 20)

    def tabla(filas, anchos, nota=""):
        alto = min(49, (161 if nota else 197) / len(filas))
        inicial = 130 - alto * len(filas) / 2 - (16 if nota else 0)
        for fila, valores in enumerate(filas):
            x = 177 - sum(anchos) / 2
            y = inicial + fila * alto
            for texto, ancho in zip(valores, anchos):
                fondo = cielo if fila == 0 else (marfil if x < 70 else menta if fila % 2 else blanco)
                cuadro(x, y, ancho, alto, fondo, gris, 1, 0)
                rotulo(x + ancho / 2, y + alto / 2 + 6, texto, tinta, ancho - 6, 19)
                x += ancho
        if nota:
            rotulo(177, 229, nota, azul)

    def ejes(maximo, ordenadas, titulo):
        rotulo(178, 41, titulo, azul)
        for valor in ordenadas:
            y = 197 - 132 * valor / maximo
            linea(73, y, 301, y, azulino if valor else gris, 1.6)
            rotulo(50, y + 5, valor, tinta, 35, 15)
        linea(73, 60, 73, 197, gris, 2)

    def tiempo(maximo, tramos, marcas, etiqueta):
        # Los dos ejes comparten el segundo inicial y el ancho de cada intervalo.
        paso = 245 / maximo
        for inicio, fin, y, nombre, color in tramos:
            x = 55 + paso * inicio
            ancho = paso * (fin - inicio)
            cuadro(x, y, ancho, 39, color, radio=4)
            rotulo(x + ancho / 2, y + 26, nombre, blanco, ancho - 6, 18)
        for valor in marcas:
            x = 55 + paso * valor
            linea(x, 166, x, 179, gris, 2)
            rotulo(x, 198, valor, tinta, 34, 16)
        linea(55, 172, 300, 172, tinta, 2)
        rotulo(177, 229, etiqueta, azul, 276)

    def prisma(x, y, ancho, alto, proyeccion, leyenda):
        fondo = proyeccion * 0.66
        cuadro(x, y - alto, ancho, alto, cielo, azul, 2, 0)
        plano.path(
            f"M{x} {y-alto}l{proyeccion} -{fondo}h{ancho}l-{proyeccion} {fondo}Z", menta, verde, 2
        )
        plano.path(
            f"M{x+ancho} {y}l{proyeccion} -{fondo}v-{alto}l-{proyeccion} {fondo}Z", arena, cobre, 2
        )
        rotulo(x + (ancho + proyeccion) / 2, y + 31, leyenda, tinta, 126, 19)

    def bloques(*acciones):
        for indice, (texto, nivel) in enumerate(acciones):
            x = 40 + nivel * 24
            y = 131 + 42 * (indice - len(acciones) / 2)
            color = [azul, verde, violeta][nivel]
            cuadro(x, y, 313 - x, 39, color, radio=9)
            cuadro(x + 16, y + 32, 29, 12, color, radio=3)
            rotulo((x + 313) / 2, y + 26, texto, blanco, 299 - x, 18)

    if numero == 1:
        cuadro(35, 39, 284, 144, tinta, radio=13)
        cuadro(43, 46, 154, 130, cielo)
        cuadro(201, 46, 110, 130, menta)
        plano.path("M107 70l36 23-36 23Z", azul)
        for i in range(4):
            linea(222, 73 + 14 * i, 290 - 6 * (i == 3), 73 + 14 * i, verde, 4)
        rotulo(120, 154, "560 px")
        rotulo(258, 154, "400 px")
        rotulo(177, 220, "960 px útiles", azul)
    elif numero == 2:
        rotulo(177, 53, "Volver a la evidencia", azul)
        linea(46, 123, 307, 123, tinta, 5)
        for n, (marca, valor) in enumerate([("00:24", 24), ("01:12", 72), ("02:05", 125)]):
            x = 46 + valor * 1.8
            punto(x, 123, 10, [azul, verde, cobre][n])
            rotulo(x, 98, marca, tinta, 79)
            rotulo(x, 164, ["Imagen", "Voz", "Imagen"][n], tinta, 80, 17)
        rotulo(177, 218, "Inicio, motivo y resultado", verde)
    elif numero == 3:
        tres("Texto con estilo", "Pegar sin formato", "Aplicar estilo local")
    elif numero == 4:
        unir("Vínculo, 92", "Copia, 84", "Hoja de 84 a 92", True)
    elif numero == 5:
        for x, y, ancho, alto in [(40, 78, 144, 108), (213, 96, 96, 72)]:
            cuadro(x, y, ancho, alto, cielo, azul, 2, 1)
            for i, color in enumerate((verde, violeta, amarillo)):
                cuadro(
                    x + ancho * 0.08,
                    y + alto * (0.58 + 0.12 * i),
                    ancho * 0.17,
                    alto * 0.09,
                    color,
                    radio=1,
                )
            rotulo(x + ancho / 2, y + alto / 2 - 4, "4 a 3")
        rotulo(112, 56, "1200 × 900", azul)
        rotulo(261, 72, "800 × 600", verde)
        rotulo(177, 220, "La proporción se conserva")
    elif numero == 6:
        for i in range(2):
            x = 53 + i * 142
            cuadro(x, 38, 106, 143, marfil, cobre, 2)
            for j in range(4):
                tarjeta(x + 30 + (j % 2) * 46, 78 + j // 2 * 59, 1 + i * 4 + j, 41)
            rotulo(x + 53, 216, "Página " + str(i + 1), azul)
    elif numero == 7:
        tres("S/ 3 + S/ 2", "S/ 5 por unidad", "12 unidades por S/ 60")
    elif numero == 8:
        tabla(
            [("Fila", "B", "C", "Total"), ("2", "4", "3", "12"), ("3", "6", "2", "12")],
            [62, 63, 63, 85],
            "=B2*C2 cambia a =B3*C3",
        )
    elif numero == 9:
        tabla(
            [
                ("Grupo", "Total", "Parte"),
                ("12", "40", "30 %"),
                ("20", "40", "50 %"),
                ("8", "40", "20 %"),
            ],
            [92, 91, 90],
            "El total queda en $B$5",
        )
    elif numero == 10:
        tabla(
            [
                ("Fila", "A", "B", "C"),
                ("1", "Paquetes", "3", "5"),
                ("2", "4", "12", "20"),
                ("3", "7", "21", "35"),
            ],
            [54, 95, 62, 62],
            "En B2 se usa =$A2*B$1",
        )
    elif numero == 11:
        for i, t in enumerate(("6", "0", "", "9")):
            tarjeta(74 + 69 * i, 80, t, 58, marfil if not t else cielo, cobre if not t else azul)
        rotulo(177, 143, "Tres datos numéricos")
        tarjeta(177, 194, "(6 + 0 + 9) ÷ 3 = 5", 242, menta, verde, 20)
    elif numero == 12:
        tabla(
            [("Unidades", "Con mínimo 8"), (7, "Reponer"), (8, "Suficiente"), (9, "Suficiente")],
            [113, 163],
        )
    elif numero == 13:
        rotulo(177, 49, "Catálogo de ejemplares", azul)
        for i, letra in enumerate("ABC"):
            tarjeta(87 + i * 90, 83, letra, 72)
        rotulo(177, 143, "Registro de salidas", verde)
        for i, letra in enumerate("ABA"):
            tarjeta(87 + i * 90, 177, letra, 72, menta, verde)
        rotulo(177, 229, "3 salidas de 2 ejemplares")
    elif numero == 14:
        tabla(
            [
                ("Código", "Título"),
                ("E01", "Ríos"),
                ("E02", "Ríos"),
                ("E03", "Costa"),
                ("E03", "Puertos"),
            ],
            [104, 155],
            "Revisar el código E03",
        )
    elif numero == 15:
        tabla(
            [("Campo", "Tipo"), ("Código", "Texto"), ("Duración", "Entero"), ("Estreno", "Fecha")],
            [142, 130],
            "La duración se mide en s",
        )
    elif numero == 16:
        tarjeta(94, 132, "E7", 95)
        for i in range(3):
            y = 63 + 69 * i
            flecha(148, 132, 208, y, verde, 3)
            tarjeta(269, y, "Salida " + str(i + 1), 105, menta, verde)
    elif numero == 17:
        unir("Fila con R8", "Otra con R8", "Falta el código R8")
    elif numero == 18:
        tres("Registrar en formulario", "Guardar en tabla", "Resumir en informe")
    elif numero == 19:
        unir("Video", "Subtítulos", "V1 y V3")
    elif numero == 20:
        tabla(
            [("Código", "Salidas", "Total"), ("A", "M1 y M2", 2), ("B", "M3", 1), ("C", "Ninguna", 0)],
            [83, 114, 75],
            "C también debe aparecer",
        )
    elif numero == 21:
        unir("4 + 6 + 3", "3 entregas", "Norte, 13 piezas", True)
    elif numero == 22:
        tabla(
            [
                ("Zona", "Mayo", "Junio", "Total"),
                ("Norte", 10, 5, 15),
                ("Sur", 3, 7, 10),
                ("Total", 13, 12, 25),
            ],
            [77, 67, 68, 64],
            "10 + 5 + 3 + 7 = 25",
        )
    elif numero == 23:
        for x, t, color in [(97, "Lunes", azul), (234, "Martes", verde)]:
            cuadro(x - 44, 30, 15, 15, color, radio=2)
            rotulo(x + 12, 44, t, color, 85, 17)
        for i, (nombre, lunes, martes) in enumerate(
            [("Infantil", 6, 9), ("Juvenil", 8, 5), ("Consulta", 4, 6)]
        ):
            x = 84 + 93 * i
            for valor, inicio, color in [(lunes, x - 28, azul), (martes, x + 3, verde)]:
                alto = 14 * valor
                cuadro(inicio, 203 - alto, 25, alto, color, radio=0)
                rotulo(inicio + 12.5, 196 - alto, valor, tinta, 30, 16)
            rotulo(x, 226, nombre, tinta, 90, 16)
        linea(38, 203, 315, 203, gris, 2)
    elif numero == 24:
        ejes(12, [0, 2, 4, 6, 8, 10, 12], "Posición en unidades")
        for valor in range(7):
            rotulo(73 + 38 * valor, 218, valor, tinta, 25, 15)
        for x, y in [(0, 0), (1, 2), (4, 8), (6, 12)]:
            punto(73 + 38 * x, 197 - 11 * y, 7, cobre if x == 4 else azul, blanco, 1.5)
        rotulo(184, 239, "Tiempo en segundos", azul, 254, 15)
    elif numero == 25:
        for i in range(4):
            for j in range(4):
                cuadro(
                    89 + 44 * i, 31 + 44 * j, 44, 44, cielo if (i + j) % 2 == 0 else blanco, gris, 1.7, 0
                )
        for y in (53, 141):
            cuadro(155, y, 44, 44, "none", rojo, 4, 0)
        rotulo(177, 233, "Lado del terreno, 8 m", azul)
    elif numero == 26:
        rotulo(177, 52, "Base común de 6 m por 4 m", azul)
        prisma(46, 164, 84, 28, 31, "2 m de alto")
        prisma(190, 164, 84, 42, 31, "3 m de alto")
        rotulo(103, 228, "48 m³", verde)
        rotulo(248, 228, "72 m³", verde)
    elif numero == 27:
        plano.path("M75 69v130a60 18 0 0 0 120 0V69Z", cielo, azul, 2)
        plano.elem("ellipse", cx=135, cy=69, rx=60, ry=18, fill=menta, stroke=verde, stroke_width=2)
        linea(135, 69, 195, 69, rojo, 3)
        punto(135, 69, 4, tinta)
        rotulo(135, 41, "Radio de 4 cm")
        linea(222, 69, 222, 199, gris, 2)
        for y in [69, 199]:
            linea(215, y, 229, y, gris, 3)
        rotulo(270, 139, "10 cm", tinta, 86)
    elif numero == 28:
        for x, y, n in [(1, 0, "1"), (1, 1, "2"), (1, 2, "3"), (1, 3, "4"), (0, 2, "A"), (2, 2, "B")]:
            cuadro(
                99 + 52 * x,
                27 + 52 * y,
                52,
                52,
                arena if n == "1" else menta if n == "3" else cielo,
                azul,
                2,
                0,
            )
            rotulo(125 + 52 * x, 59 + 52 * y, n)
    elif numero == 29:
        for i in range(8):
            angulo = i * pi / 4

            def lugar(radio, lado):
                return f"{177+radio*seno(angulo)+lado*coseno(angulo):.2f} {132-radio*coseno(angulo)+lado*seno(angulo):.2f}"

            plano.path(
                f"M{lugar(17,0)} Q{lugar(62,41)} {lugar(102,0)} Q{lugar(62,-41)} {lugar(17,0)}Z",
                arena if i == 0 else menta,
                cobre if i == 0 else verde,
                2,
            )
        punto(177, 132, 15, azul)
        rotulo(177, 138, "O", blanco)
    elif numero == 30:
        rotulo(177, 46, "Factor lineal 2", azul)
        prisma(48, 176, 56, 28, 25, "24 cm³")
        prisma(153, 176, 112, 56, 50, "192 cm³")
    elif numero == 31:
        for i, (texto, color, borde) in enumerate(
            [("Paisaje", menta, verde), ("Banda", marfil, cobre), ("Título", cielo, azul)]
        ):
            y = 174 - 61 * i
            plano.path(f"M50 {y}h188l62 36H112Z", color, borde, 2)
            rotulo(177, y + 24, texto)
    elif numero == 32:
        ejes(140, [0, 20, 80, 140], "Posición horizontal en px")
        linea(73, 197 - 132 / 7, 225, 65, azul, 4)
        linea(225, 65, 301, 65, azul, 4)
        for i, y in [(0, 197 - 132 / 7), (4, 65), (6, 65)]:
            punto(73 + 38 * i, y, 7, cobre)
        for i in range(7):
            rotulo(73 + 38 * i, 218, i, tinta, 24, 15)
        rotulo(177, 239, "Tiempo en segundos", azul, 254, 15)
    elif numero == 33:
        for fila in range(4):
            for i in range(12):
                cuadro(
                    52 + 21 * i,
                    58 + 31 * fila,
                    18,
                    23,
                    cielo if fila * 12 + i < 34 else arena,
                    azul if fila * 12 + i < 34 else cobre,
                    1.3,
                    2,
                )
        rotulo(177, 42, "12 cuadros por segundo", azul)
        rotulo(177, 204, "34 cuadros y 14 al final")
        rotulo(177, 230, "4 segundos en total", cobre)
    elif numero == 34:
        tiempo(
            11,
            [(0, 8, 52, "Mercado", azul), (6, 11, 107, "Puestos", verde)],
            [0, 6, 8, 11],
            "Mezcla entre 6 y 8 s",
        )
    elif numero == 35:
        rotulo(177, 43, "Dos entradas de subtítulo")
        tiempo(
            7, [(2, 3, 61, "1", azul), (4, 7, 111, "2", verde)], [0, 2, 3, 4, 7], "1. Timbre · 2. Frase"
        )
    elif numero == 36:
        unir("Para editar", "Para ver", "Montaje terminado", True)
    elif numero == 37:
        for i, cantidad in enumerate((2, 4, 0)):
            y = 61 + i * 69
            rotulo(93, y + 6, f"Marcar ({cantidad})", azul, 106)
            cuadro(160, y - 22, 145, 44, marfil, cobre, 2)
            for j in range(cantidad):
                plano.star(182 + j * 33, y, 13)
    elif numero == 38:
        rotulo(177, 48, "Cuatro parejas por fila")
        for fila in range(3):
            for i in range(8):
                cuadro(48 + 33 * i, 76 + 36 * fila, 29, 29, azul if i % 2 == 0 else amarillo, radio=2)
        rotulo(177, 219, "3 × 4 × 2 = 24 casillas", azul)
    elif numero == 39:
        for x in range(4):
            for y in range(3):
                cuadro(64 + x * 56, 44 + y * 56, 56, 56, blanco, azulino, 1.5, 0)
        flecha(83, 178, 83, 96, azul, 3)
        flecha(101, 96, 101, 175, verde, 3)
        punto(92, 72, 10, rojo)
        flecha(121, 184, 246, 184, tinta, 4)
        rotulo(92, 233, "(1, 1)", tinta, 82)
        rotulo(260, 233, "(4, 1)", tinta, 82)
        rotulo(92, 37, "(1, 3)", rojo, 77)
    elif numero == 40:
        bloques(
            ("¿Más de diez?", 0),
            ("Sí, revisar exceso", 1),
            ("Si no, ¿son diez?", 1),
            ("Sí, completa", 2),
            ("Si no, faltan", 2),
        )
    elif numero == 41:
        tabla(
            [("Evento", "Puntos"), ("Inicio", 0), ("Acierto", 2), ("Acierto", 4), ("Consulta", 4)],
            [163, 108],
        )
    elif numero == 42:
        bloques(
            ("Al tocar Selva", 0),
            ("Enviar «ver selva»", 1),
            ("Al recibir «ver selva»", 0),
            ("Mostrar título e imagen", 1),
        )
    elif numero == 43:
        tiempo(
            5,
            [(0, 3, 50, "Dibujo", azul), (0, 5, 107, "Título", verde)],
            [0, 1, 2, 3, 4, 5],
            "Tiempo en segundos",
        )
    elif numero == 44:
        tabla(
            [
                ("Turno", "Resultado", "Acción"),
                (1, "Error", "Pista"),
                (2, "Error", "Pista"),
                (3, "Acierto", "Cierre"),
            ],
            [65, 112, 92],
        )
    elif numero == 45:
        bloques(
            ("Al recibir un acierto", 0),
            ("Si falta dar el premio", 1),
            ("Marcar como dado", 2),
            ("Sumar una insignia", 2),
        )
    elif numero == 46:
        for x, y, x2, y2 in [(137, 84, 87, 151), (148, 192, 203, 192), (266, 151, 217, 84)]:
            flecha(x, y, x2, y2, verde, 4)
        for x, y, mensaje in [(177, 56, "3. Vizcacha"), (86, 192, "1. Pingüino"), (267, 192, "2. Oso")]:
            tarjeta(x, y, mensaje, 115)
    elif numero == 47:
        bloques(
            ("Al pedir ayuda", 0),
            ("Si aún no está abierta", 1),
            ("Guardar pantalla", 2),
            ("Mostrar ayuda", 2),
        )
    elif numero == 48:
        tabla(
            [("Dato", "Previsto", "Real"), ("Intentos", 3, 1), ("Insignias", 1, 1)],
            [111, 89, 65],
            "Revisar el contador al volver",
        )
    return plano.out()
