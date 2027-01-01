"""Esquemas para escuchar y conversar en castellano como segunda lengua de primero de secundaria."""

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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g07cso.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def oralcs7(clave):
    numero = int(clave)
    datos = _diagramas()[numero]
    grupo = (numero - 1) // 6
    plano = SVG([0, 4, 1, 3, 2, 0][grupo])
    rojo = "#B44142"
    cobre = "#9E5229"
    arena = "#F4D79D"
    marfil = "#FFF4DE"
    cielo = "#DAEDFC"
    menta = "#CAECE0"
    azulino = "#82B0DC"
    paleta = [azul, verde, violeta, cobre, rojo, azul][grupo]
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
        cuadro(x - 32, y - 39, 64, 78, marfil, tono, 3, 5)
        for i in range(3):
            linea(x - 19, y + 3 + i * 11, x + (11 if i == 2 else 19), y + 3 + i * 11, gris, 3)
        rotulo(x, y - 13, marca, tono, 56, 18)

    def unir(a, b, c, invertido=False):
        for x in (103, 251):
            if invertido:
                flecha(177, 112, x, 154, verde, 4)
            else:
                flecha(x, 97, 177, 139, verde, 4)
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

    if numero == 1:
        for x, n, et in [(104, 4, "Bolsa"), (254, 2, "Caja")]:
            cuadro(x - 62, 61, 124, 113, marfil, cobre)
            rotulo(x, 46, et, tinta, 120)
            for i in range(n):
                punto(x - 27 + 54 * (i % 2), 90 + (i // 2) * 54 if n == 4 else 118, 19, blanco, verde, 6)
        rotulo(177, 214, "Un aro por pareja")
    elif numero == 2:
        for i in range(18):
            x = 67 + 44 * (i % 6)
            y = 76 + 41 * (i // 6)
            punto(x, y, 15, azul if i < 2 else verde if i < 17 else blanco, gris, 2)
            if i >= 17:
                rotulo(x, y + 6, "?", tinta, 21)
        rotulo(177, 42, "Dieciocho lugares")
        rotulo(100, 215, "2 narradores", azul, 132)
        rotulo(245, 215, "15 oyentes", verde, 122)
    elif numero == 3:
        cuadro(41, 47, 134, 128, arena, cobre)
        cuadro(54, 60, 108, 99, marfil, cobre)
        linea(54, 114, 161, 114, cobre, 3)
        for i, c in enumerate([azul, verde, violeta]):
            cuadro(68 + 27 * i, 69, 24, 43, c)
        cuadro(192, 47, 123, 126, verde, tinta)
        linea(226, 146, 264, 109, blanco, 8)
        rotulo(103, 211, "Carpetas", cobre, 141)
        rotulo(252, 211, "Tizas", verde, 108)
    elif numero == 4:
        parejas("Clara", "Coordina", "Nilo", "Colabora")
    elif numero == 5:
        tres("Bibliotecaria", "Mara", "Víctor")
    elif numero == 6:
        unir("Contar", "Viñetas", "Indicar la fuente")
    elif numero == 7:
        for j, (u, t) in enumerate([(73, "Guardar"), (176, "Foto"), (279, "Mostrar")]):
            rotulo(u, 49, t, tinta, 98)
            cuadro(u - 43, 70, 86, 94, cielo, azul)
            if j == 0:
                plano.path(f"M{u-30} 126h60v27h-60Z", arena, cobre, 2)
            for i in range(2):
                if j == 0 and i == 1:
                    continue
                if j == 1 and i == 0:
                    continue
                x = u if j < 2 else u - 19 + 38 * i
                punto(x, 102 if j == 0 else 119, 15, violeta if i else verde)
                rotulo(x, 108 if j == 0 else 125, str(i + 1), blanco, 26, 18)
            if j == 0:
                flecha(u, 120, u, 145, tinta, 3)
        rotulo(177, 212, "Modelos 1 y 2 en el tiempo")
    elif numero == 8:
        linea(51, 131, 303, 131, tinta, 4)
        for i, (t, accion) in enumerate(
            [("9 h 50", "Llega"), ("10 h 05", "Entran"), ("10 h 20", "Reloj")]
        ):
            x = 64 + 113 * i
            rotulo(x, 84, t, tinta, 85)
            punto(x, 131, 11, azul if i == 1 else verde)
            rotulo(x, 172, accion, tinta, 83)
        rotulo(177, 216, "Dos tramos de 15 minutos", verde)
    elif numero == 9:
        libro_abierto(176, 96, 87)
        rotulo(177, 51, "Nora lo encuentra", azul)
        rotulo(177, 204, "Lucas entiende el título", verde)
    elif numero == 10:
        for j, (x, et, c) in enumerate([(102, "Visitantes", azul), (252, "Hojas libres", verde)]):
            rotulo(x, 51, et, c, 142)
            flecha(x, 173 if j == 0 else 83, x, 83 if j == 0 else 173, c, 11)
            rotulo(x, 212, ["Más", "Menos"][j], c, 136, 20)
    elif numero == 11:
        pliego(86, 112, "Aviso")
        flecha(132, 113, 168, 113, verde, 5)
        cuadro(188, 45, 122, 134, cielo, azul)
        rotulo(249, 106, "Aviso", tinta, 113, 31)
        for y in [125, 148]:
            linea(202, y, 294, y, azul, 4)
        rotulo(177, 221, "Una letra más grande")
    elif numero == 12:
        plano.path("M40 162Q97 31 151 137L171 162Z", verde)
        for y in [75, 86, 97]:
            linea(49, y, 150, y, azulino, 7)
        for i in range(2):
            x = 214 + i * 64
            linea(x, 148, x, 98, cobre, 8)
            punto(x, 88, 32, verde)
        plano.path("M184 164Q223 131 264 164Q280 172 314 159", "none", azul, 12)
        rotulo(106, 210, "Lachay", tinta, 124)
        rotulo(254, 210, "Tumbes", tinta, 126)
    elif numero == 13:
        pliego(102, 106, "Título")
        pliego(250, 106, "Autor", verde)
        punto(175, 116, 35, "none", tinta, 6)
        linea(153, 144, 121, 179, tinta, 12)
        rotulo(177, 216, "Revisar dos indicios")
    elif numero == 14:
        linea(44, 185, 308, 92, verde, 16)
        for i in range(3):
            x = 124 + i * 30
            y = 158 - i * 10
            plano.path(f"M{x} {y-46}q38 42 0 59", "none", cobre, 9)
        rotulo(177, 52, "Dedos sobre el tallo")
        rotulo(250, 207, "Apoyo", verde, 102)
    elif numero == 15:
        plano.path("M43 133Q87 160 181 108Q133 177 59 162Z", arena, cobre, 3)
        plano.path("M227 169Q260 123 245 45Q299 121 253 182Z", arena, cobre, 3)
        flecha(97, 87, 173, 87, verde, 5)
        flecha(295, 127, 295, 56, verde, 5)
        rotulo(113, 207, "Al avanzar", tinta, 130)
        rotulo(251, 207, "En la arena", tinta, 138)
    elif numero == 16:
        cuadro(103, 51, 148, 130, marfil, cobre, 4)
        for i in range(3):
            for j in range(2):
                plano.flower(129 + i * 48, 87 + j * 57, 17)
        for x in [47, 257]:
            cuadro(x, 57, 47, 118, cielo, cobre)
            for y in [87, 144]:
                plano.flower(x + 23, y, 15)
        for x in [99, 254]:
            for y in [76, 157]:
                cuadro(x - 9, y, 18, 8, tinta)
        rotulo(177, 219, "Dos puertas y un centro")
    elif numero == 17:
        cuadro(179, 51, 119, 133, arena, cobre, 3)
        cuadro(203, 84, 69, 100, marfil, cobre, 2)
        rotulo(239, 75, "Museo", tinta, 97)
        for x in [68, 113]:
            punto(x, 147, 14, azul)
        flecha(134, 147, 218, 147, verde, 5)
        rotulo(91, 218, "Afuera", azul, 105)
        rotulo(251, 218, "Interior", cobre, 124)
    elif numero == 18:
        cuadro(40, 131, 271, 87, cielo)
        paleta_ave(177, 98, 1.4)
        linea(64, 115, 288, 115, cobre, 9)
        paleta_ave(177, 143, -1.2, azulino)
        for y in [151, 174, 191]:
            plano.path(f"M52 {y}q32 -8 63 0t63 0t63 0t58 0", "none", azul, 3)
        rotulo(177, 46, "Figura y reflejo")
    elif numero == 19:
        globo(118, 76, "Personaje A", 149)
        globo(236, 176, "Personaje B", 148, verde, menta, False)
        rotulo(257, 81, "Pausa", cobre, 80)
        for x in [248, 266]:
            linea(x, 103, x, 127, cobre, 9)
    elif numero == 20:
        parejas("Patio", "Salón", "Narración", "Sigue")
    elif numero == 21:
        unir("Mostrar", "Comentar", "Dos posibilidades", True)
    elif numero == 22:
        parejas("¿Dónde?", "Distrito", "¿Quiénes?", "Comunidad")
    elif numero == 23:
        for i, (a, b, c) in enumerate(
            [
                ("Miércoles", "Vigente", verde),
                ("Viernes", "Revisión", azul),
                ("Sábado", "Propuesta", cobre),
            ]
        ):
            y = 68 + i * 65
            rotulo(94, y + 7, a, tinta, 130, 19)
            tarjeta(248, y, b, 136, blanco, c, 19)
    elif numero == 24:
        tres("Doce capítulos", "Tiempo limitado", "Escoger una parte")
    elif numero == 25:
        conversacion("¿Me ayudas?", "¿Podría orientarme?")
    elif numero == 26:
        unir("Julia", "Iván", "Repartir los libros")
    elif numero == 27:
        plano.path("M52 172H109V137H164V102H219V67H278", "none", verde, 9)
        linea(54, 149, 235, 34, azul, 5)
        rotulo(83, 59, "Ladera", azul, 100)
        rotulo(245, 163, "Terrazas", verde, 130)
        flecha(244, 142, 244, 81, verde, 4)
        rotulo(177, 221, "Dos orientaciones")
    elif numero == 28:
        conversacion("Te sigo, José.", "Quiero conocer más.")
    elif numero == 29:
        for i, n in enumerate([13, 30]):
            x = 105 + 144 * i
            for j in range(3):
                k = min(10, max(0, n - 10 * j))
                if k:
                    barra(x - 48, 66 + 37 * j, k, [azul, verde][i])
            rotulo(x, 196, str(n), [azul, verde][i], 116, 24)
        rotulo(177, 231, "Una fila completa vale diez")
    elif numero == 30:
        for i, b in enumerate([azul, verde]):
            y = 86 + 90 * i
            rotulo(108, y + 5, ["Consulta", "Anuncio"][i], b, 135, 19)
            flecha(180, y, 300, y + (31 if i else -31), b, 6)
        rotulo(177, 40, "Entonación posible")
    elif numero == 31:
        cuadro(46, 51, 262, 123, marfil, cobre, 2)
        for x in [85, 165, 245]:
            for i, c in enumerate([azul, verde, violeta, rojo, amarillo]):
                cuadro(x, 57 + i * 23, 24, 20, c, radio=1)
        rotulo(177, 218, "Ruta propuesta por Inés")
    elif numero == 32:
        unir("Lo que veo", "Lo que imagino", "Una calle", True)
    elif numero == 33:
        punto(177, 127, 85, arena, cobre, 4)
        for j in (64, 44):
            punto(177, 127, j, "none", cobre, 2)
        plano.flower(177, 127, 32)
        rotulo(177, 236, "Una superficie curva")
    elif numero == 34:
        rotulo(177, 53, "Vicuñas registradas")
        tarjeta(177, 101, "Más de 40 000", 213, menta, verde, 23)
        for i in range(7):
            punto(69 + i * 36, 159, 12, violeta)
        rotulo(177, 211, "Siete áreas protegidas")
    elif numero == 35:
        parejas("Escuchar", "Acciones", "Leer", "Diálogos")
    elif numero == 36:
        unir("Cusco", "Lima", "Acceso a libros")
    return plano.out()
