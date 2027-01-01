"""Esquemas para escuchar y conversar en castellano como segunda lengua de segundo de secundaria."""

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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08cso.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def oralapoyo8(clave):
    numero = int(clave)
    datos = _diagramas()[numero]
    grupo = (numero - 1) // 6
    plano = SVG([0, 4, 1, 3, 2, 0, 1][grupo])
    rojo = "#B44142"
    cobre = "#9E5229"
    arena = "#F4D79D"
    marfil = "#FFF4DE"
    cielo = "#DAEDFC"
    menta = "#CAECE0"
    azulino = "#82B0DC"
    paleta = [azul, verde, violeta, cobre, rojo, azul, verde][grupo]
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

    def pliego(x, y, marca, tono=azul):
        cuadro(x - 39, y - 39, 78, 78, marfil, tono, 3, 5)
        for i in range(3):
            linea(x - 19, y + 3 + i * 11, x + (11 if i == 2 else 19), y + 3 + i * 11, gris, 3)
        rotulo(x, y - 13, marca, tono, 71, 18)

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

    def globo(x, y, texto, ancho, tono=azul, fondo=cielo, izquierda=True):
        inicio = x - ancho / 2
        extremo = inicio + 32 if izquierda else inicio + ancho - 32
        cuadro(inicio, y - 24, ancho, 48, fondo, tono, 2, 13)
        sig = -1 if izquierda else 1
        plano.path(f"M{extremo-9} {y+24}l{9+sig*8} 13L{extremo+9} {y+24}", fondo, tono, 2)
        rotulo(x, y + 7, texto, tinta, ancho - 15, 20)

    def conversacion(uno, dos):
        globo(157, 74, uno, 234)
        globo(197, 169, dos, 234, verde, menta, False)

    def libro_abierto(x, y, ancho=78):
        plano.path(f"M{x} {y}q{ancho*.5} -19 {ancho} 0v55q-{ancho*.5} -19 -{ancho} 0Z", marfil, cobre, 2)
        plano.path(f"M{x} {y}q-{ancho*.5} -19 -{ancho} 0v55q{ancho*.5} -19 {ancho} 0Z", marfil, cobre, 2)
        for j in [-1, 1]:
            for i in range(3):
                linea(x + j * 12, y + 9 + i * 13, x + j * (ancho - 11), y + 9 + i * 13, gris, 2)

    def paleta_ave(x, y, escala, color=tinta):
        plano.path(
            f"M{x-54*escala} {y-21*escala} Q{x-20*escala} {y-27*escala} {x} {y}Q{x+20*escala} {y-27*escala} {x+54*escala} {y-21*escala}",
            "none",
            color,
            8,
        )

    def barra(x, y, n, color):
        for j in range(n):
            cuadro(x + j * 10, y, 8, 20, color, radio=1)

    def persona(x, y, color=verde, r=13):
        punto(x, y, r, arena, cobre, 2)
        cuadro(x - r * 1.3, y + r + 4, r * 2.6, r * 1.9, color, radio=7)

    def ondas(x, y, color=verde):
        for n in [22, 35, 48]:
            plano.path(f"M{x+n*.68} {y-n*.65}Q{x+n*1.28} {y} {x+n*.68} {y+n*.65}", "none", color, 4)

    def calendario(x, y, dia, actividad, tono):
        cuadro(x - 46, y - 46, 92, 92, blanco, tono, 3)
        cuadro(x - 46, y - 46, 92, 33, tono, radio=3)
        rotulo(x, y - 23, dia, blanco, 86, 17)
        rotulo(x, y + 23, actividad, tinta, 80, 17)

    def reloj(x, y, minutos, hora, tono):
        from math import sin as seno, cos as coseno, pi

        punto(x, y, 35, blanco, tono, 4)
        for i in range(12):
            punto(x + 29 * seno(i * pi / 6), y - 29 * coseno(i * pi / 6), 1.4, gris)
        for a, r, c in [(minutos * pi / 30, 26, tono), ((hora + minutos / 60) * pi / 6, 18, tinta)]:
            linea(x, y, x + r * seno(a), y - r * coseno(a), c, 4)
        punto(x, y, 4, tinta)

    def cronologia(pares, origen=78):
        linea(58, 124, 296, 124, gris, 4)
        for i, (arriba, abajo) in enumerate(pares):
            x = origen + i * (354 - 2 * origen) / max(1, len(pares) - 1)
            color = [azul, violeta, verde][i]
            punto(x, 124, 13, color)
            rotulo(x, 88, arriba, color, 95, 19)
            rotulo(x, 172, abajo, tinta, 99, 18)

    def arbol(x, y):
        linea(x, y - 30, x, y + 38, cobre, 10)
        for dx, dy, tono in [(-19, -18, verde), (16, -17, verde), (0, -38, "#73AE34")]:
            punto(x + dx, y + dy, 26, tono)

    def banco(x, y):
        for i in [-32, 32]:
            linea(x + i, y - 24, x + i, y + 26, cobre, 6)
        for i in [-30, -12, 6]:
            cuadro(x - 43, y + i, 86, 12, arena, cobre, 2, 2)

    if numero == 1:
        plano.path("M36 121L93 44 157 121Z", cielo, azul, 3)
        plano.path("M78 65L93 44 113 69 99 65 91 72Z", blanco, azul, 2)
        plano.path("M186 119 Q212 32 252 66 Q290 19 317 119Z", arena, cobre, 2)
        plano.oval(249, 113, 51, 13, azul)
        rotulo(95, 155, "Misti", azul)
        rotulo(249, 155, "Huacachina", cobre, 137)
        tarjeta(95, 202, "Celia", 115)
        tarjeta(249, 202, "Mar", 115, menta, verde)
    elif numero == 2:
        for i in range(12):
            x = 52 + i % 4 * 67
            y = 38 + i // 4 * 48
            tono = azul if i < 4 else violeta if i < 7 else verde
            cuadro(x, y, 46, 35, blanco, tono, 3, 3)
            linea(x + 2, y + 12, x + 44, y + 12, tono, 2)
            if i < 7:
                flecha(x + 12, y + 24, x + 34, y + 24, tono, 2)
        rotulo(177, 217, "Retiros y saldo")
    elif numero == 3:
        reloj(96, 98, 0, 9, azul)
        reloj(258, 98, 0, 11, verde)
        flecha(148, 98, 207, 98, gris, 4)
        rotulo(96, 162, "9 a. m.", azul)
        rotulo(258, 162, "11 a. m.", verde)
        rotulo(177, 212, "Ambas horas incluidas")
    elif numero == 4:
        rotulo(177, 51, "Día de emisión y plan")
        for i, (dia, t) in enumerate(
            [("Lunes", "Recado"), ("Martes", "Voces"), ("Miércoles", "Vestuario")]
        ):
            calendario(76 + 101 * i, 135, dia, t, [azul, verde, violeta][i])
    elif numero == 5:
        cuadro(41, 64, 118, 83, marfil, cobre, 3)
        plano.path("M45 68L100 111 155 68", "none", cobre, 4)
        cuadro(190, 45, 118, 126, blanco, azul, 3)
        cuadro(200, 56, 98, 88, cielo)
        punto(275, 79, 12, amarillo)
        plano.path("M203 137L232 82 251 117 267 98 296 137Z", verde)
        rotulo(102, 207, "Carta", cobre)
        rotulo(247, 207, "Foto", azul)
    elif numero == 6:
        for i in range(3):
            pliego(79 + 98 * i, 73, "Diploma", [azul, verde, violeta][i])
        for x in [138, 216]:
            punto(x, 159, 16, blanco, cobre, 4)
        plano.path("M138 142H216Q212 186 177 186Q142 186 138 142Z", amarillo, cobre, 3)
        linea(177, 185, 177, 214, cobre, 7)
        linea(149, 215, 205, 215, cobre, 7)
    elif numero == 7:
        parejas("Patio", "Seguir", "Sala", "Cambiar")
    elif numero == 8:
        rotulo(177, 49, "Hora de la tarde")
        for i, (m, accion) in enumerate([(0, "Ensayo"), (10, "Llega"), (15, "Telón")]):
            x = 75 + i * 102
            reloj(x, 114, m, 2, [azul, verde, violeta][i])
            rotulo(x, 181, f"2:{m:02d}", tinta, 85)
            rotulo(x, 214, accion, tinta, 95, 17)
    elif numero == 9:
        tres("Reflejo en el vidrio", "Cambio de lugar", "¿Mejor visibilidad?")
    elif numero == 10:
        globo(177, 52, "¿Aviso de cambio?", 243)
        for i, (condicion, lugar) in enumerate([("No", "Patio"), ("Sí", "Salón")]):
            x = 102 + 150 * i
            flecha(177, 96, x, 145, [azul, verde][i], 4)
            rotulo(x, 108, condicion, tinta, 61)
            tarjeta(x, 193, lugar, 125, [cielo, menta][i], [azul, verde][i])
    elif numero == 11:
        for i in [0, 1]:
            x = 103 + i * 148
            color = [azul, verde][i]
            rotulo(x, 52, ["Huallamarca", "Pachacámac"][i], color, 136)
            paleta_ave(x, 112, 1, color)
            flecha(x, 132, 162 if x < 177 else 192, 169, gris, 3)
        tarjeta(177, 207, "Aves en botellas", 219, marfil, cobre)
    elif numero == 12:
        libro_abierto(138, 69)
        ondas(225, 96, azul)
        rotulo(131, 166, "Leer y escuchar")
        rotulo(177, 208, "Se puede volver al texto", verde)
    elif numero == 13:
        plano.path("M135 111Q177 8 219 111", "none", cobre, 9)
        plano.path("M72 108H282L247 191H107Z", marfil, cobre, 4)
        for i in range(7):
            x = 93 + i * 28
            linea(x, 111, 120 + i * 19, 189, cobre, 3)
        for j in range(3):
            linea(86 + j * 9, 132 + j * 19, 268 - j * 9, 132 + j * 19, cobre, 4)
        cuadro(64, 97, 226, 15, arena, cobre, 3, 7)
        rotulo(177, 223, "Tiras entrelazadas")
    elif numero == 14:
        conversacion("¿Qué preguntan?", "Si pueden llevar cuentos")
    elif numero == 15:
        for i in range(26):
            if i < 20:
                cuadro(44 + i % 5 * 33, 60 + i // 5 * 34, 23, 22, cielo, azul, 2)
            else:
                punto(245 + i % 2 * 41, 87 + (i - 20) // 2 * 33, 12, cobre)
        linea(215, 46, 215, 199, gris, 2)
        rotulo(122, 219, "20 con asiento", azul, 172)
        rotulo(270, 219, "6 esperan", cobre, 108)
    elif numero == 16:
        cuadro(102, 30, 150, 160, marfil, cobre, 4)
        for x in [102, 252]:
            for j in range(9):
                punto(x, 45 + j * 17, 4, blanco)
        for y in [30, 190]:
            for i in range(8):
                punto(117 + i * 17, y, 4, blanco)
        rotulo(177, 62, "PERÚ", cobre, 110)
        punto(187, 86, 11, azul)
        plano.path(
            "M185 103L167 131L192 141L210 170 M184 104L202 121L220 108 M184 104L157 100L142 119 M167 131L148 157H127",
            "none",
            azul,
            8,
        )
        rotulo(177, 226, "Borde y figura")
    elif numero == 17:
        plano.path("M89 48L145 81Q177 68 209 81L265 48 248 140 177 193 106 140Z", arena, cobre, 4)
        plano.path("M100 60L137 86 112 116Z M254 60L217 86 242 116Z", cobre)
        punto(143, 118, 7, tinta)
        punto(211, 118, 7, tinta)
        plano.path("M159 163H195L177 180Z", tinta)
        rotulo(177, 223, "Orejas levantadas")
    elif numero == 18:
        cuadro(51, 50, 251, 119, cielo)
        plano.path("M51 71H146L137 169H51Z M189 71H302V169H203Z", verde)
        for i in [0, 1, 2]:
            linea(155 + i * 13, 71, 155 + i * 14, 163, azul, 6)
        for i in range(6):
            punto(89 + i * 30, 92 - 9 * (i % 2), 24, blanco)
        ondas(242, 130, blanco)
        rotulo(177, 213, "El sonido continúa")
    elif numero == 19:
        parejas("Dibujo", "Sala", "Cerámica", "Patio")
    elif numero == 20:
        unir("Permiso", "Visibilidad", "¿Se puede?", True)
    elif numero == 21:
        calendario(100, 106, "Viernes", "Ocupada", rojo)
        calendario(254, 106, "Lunes", "Posible", verde)
        flecha(158, 106, 195, 106, gris, 4)
        rotulo(177, 204, "Falta confirmar el lunes")
    elif numero == 22:
        parejas("Ronda", "Programa", "Invitada", "Comentario")
    elif numero == 23:
        parejas("Pasillo", "Pausa", "Sala", "Permanecer")
    elif numero == 24:
        calendario(100, 102, "Sábado", "Sin lugar", rojo)
        calendario(254, 102, "Domingo", "Hay lugar", verde)
        tarjeta(177, 203, "Consultar al grupo", 229, marfil, cobre)
    elif numero == 25:
        globo(164, 62, "¿Hojas rayadas?", 209)
        globo(190, 149, "Hojas cuadriculadas", 239, verde, menta, False)
        linea(151, 164, 280, 164, verde, 4)
        rotulo(177, 222, "Precisar la característica")
    elif numero == 26:
        tarjeta(177, 51, "Fibras", 185)
        rotulo(177, 101, "Algodón y lana")
        for x in [167, 181]:
            cuadro(x, 114, 7, 23, gris, radio=2)
        tarjeta(177, 169, "Telas", 185, menta, verde)
        rotulo(177, 219, "Muestras y lupa")
    elif numero == 27:
        persona(84, 91, azul, 21)
        ondas(124, 99, azul)
        for i in range(2):
            persona(243 + i * 42, 102, verde, 12)
        flecha(260, 172, 164, 172, verde, 4)
        rotulo(177, 219, "Acercarse y comprobar")
    elif numero == 28:
        persona(111, 104, azul, 16)
        persona(242, 104, verde, 16)
        for i, t in enumerate(["Rosa", "Mateo"]):
            rotulo(111 + i * 131, 193, t, [azul, verde][i])
            tarjeta(
                111 + i * 131, 53, ["Primero", "Después"][i], 114, [cielo, menta][i], [azul, verde][i]
            )
    elif numero == 29:
        for i in range(5, 0, -1):
            plano.oval(169, 118, 26 * i, 15 * i, [cielo, menta, arena, menta, arena][i - 1])
        punto(169, 118, 9, azul)
        flecha(176, 114, 280, 53, azul, 5)
        rotulo(177, 230, "Del centro hacia afuera")
    elif numero == 30:
        conversacion("¿A qué hora el jueves?", "A las tres de la tarde")
    elif numero == 31:
        unir("Caral", "Supe hoy", "Algodón nativo")
    elif numero == 32:
        parejas("Agosto", "Invitación", "Noviembre", "Balance")
    elif numero == 33:
        cuadro(42, 46, 267, 120, cielo)
        plano.path(
            "M52 100Q70 62 150 73L168 65 181 78Q224 93 245 85L269 68Q243 64 231 45Q267 38 279 53Q289 42 303 51L286 73Q263 114 223 115Q100 148 59 114Z",
            azul,
        )
        plano.path("M146 114Q169 150 225 151Q202 130 184 112Z", blanco, azul, 3)
        punto(117, 97, 4, blanco)
        plano.path("M60 104Q87 95 104 104", "none", cielo, 3)
        rotulo(177, 207, "Cría de ballena jorobada")
    elif numero == 34:
        rotulo(177, 51, "San José de Sisa")
        calendario(94, 126, "Setiembre", "1999", azul)
        calendario(260, 126, "Setiembre", "2024", verde)
        flecha(154, 128, 202, 128, gris, 4)
        rotulo(177, 217, "El mismo mes")
    elif numero == 35:
        unir("Guía", "Noticia", "¿Qué verificamos?")
    elif numero == 36:
        arbol(103, 119)
        plano.path("M234 53Q294 126 265 152Q234 178 203 152Q174 126 234 53Z", azul)
        punto(221, 134, 7, blanco)
        rotulo(177, 213, "Del bosque al agua")
    elif numero == 37:
        arbol(225, 129)
        punto(98, 89, 19, blanco, cobre, 8)
        linea(98, 109, 98, 162, cobre, 8)
        for y in [139, 158]:
            linea(98, y, 114, y, cobre, 6)
        rotulo(177, 216, "La llave y el árbol")
    elif numero == 38:
        cronologia([("Inicio", "Entrar"), ("Descanso", "Pausa"), ("Salida", "Terminar")])
    elif numero == 39:
        for i in range(13):
            x, y = 60 + i % 4 * 28, 71 + i // 4 * 29
            plano.oval(x, y, 12, 10, amarillo)
            linea(x - 5, y + 3, x + 4, y + 3, cobre, 2)
        cuadro(192, 64, 106, 99, menta, verde, 4)
        linea(192, 113, 298, 113, verde, 3)
        for y in [88, 138]:
            linea(192, y, 298, y, verde, 2)
        for x in [185, 305]:
            punto(x, 113, 4, verde)
        rotulo(177, 215, "Dos sentidos de «cancha»")
    elif numero == 40:
        banco(104, 138)
        linea(259, 71, 259, 173, cobre, 7)
        cuadro(201, 63, 116, 52, cielo, azul, 3)
        rotulo(259, 95, "Parque", azul, 97)
        rotulo(105, 212, "Asiento", cobre, 122)
        rotulo(258, 212, "Nombre", azul, 122)
    elif numero == 41:
        tres("Berta y el personaje", "Volver a su explicación", "Mario y la portada")
    elif numero == 42:
        for j, (nombre, tarea) in enumerate(
            [("Valeria", "Preguntas"), ("Pablo", "Conducir"), ("Coordinadora", "Sala")]
        ):
            y = 61 + 67 * j
            rotulo(103, y + 6, nombre, tinta, 146, 18)
            tarjeta(251, y, tarea, 135, [cielo, menta, marfil][j], [azul, verde, cobre][j])
    return plano.out()
