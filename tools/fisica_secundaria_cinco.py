"""Gráficos para los casos de física de quinto de secundaria."""

from math import cos, pi, sin

from figures import SVG, blue, gold, gray, ink, mint, red, white


def base(titulo):
    lienzo = SVG(0)
    lienzo.box(22, 20, 676, 304, white, 22)
    lienzo.text(360, 59, titulo, 28, ink, w=622)
    return lienzo


def trazo(lienzo, puntos, color=blue):
    coordenadas = " L ".join(f"{x:.2f},{y:.2f}" for x, y in puntos)
    lienzo.path("M " + coordenadas, l=color, lw=4)


def viga():
    lienzo = base("Momentos respecto del apoyo izquierdo")
    lienzo.box(92, 155, 536, 19, c=ink, r=3)
    for x in (113, 607):
        lienzo.path(f"M{x},174 l-24,46 h48 Z", c=gold, l=ink, lw=2)
    for x, carga, distancia in ((236, 60, "0,6 m"), (483, 100, "1,8 m")):
        lienzo.arrow(x, 107, x, 153, red, 5)
        lienzo.text(x, 93, f"{carga} N", 24, red)
        lienzo.line(x, 242, x, 254, gray, 2)
        lienzo.text(x, 278, distancia, 21, ink)
    for x, reaccion in ((113, "70 N"), (607, "90 N")):
        lienzo.arrow(x, 151, x, 107, mint, 5)
        lienzo.text(x, 93, reaccion, 24, mint)
    lienzo.line(113, 246, 607, 246, gray, 2)
    lienzo.text(360, 303, "Separación entre apoyos: 2,4 m", 19, ink)
    return lienzo.out()


def trayectoria():
    lienzo = base("Avance uniforme y caída acelerada")
    lienzo.arrow(111, 263, 646, 263, gray, 3)
    lienzo.arrow(111, 263, 111, 85, gray, 3)
    lienzo.text(114, 105, "1,25 m", 19, ink, w=100, align="end")
    lienzo.text(619, 292, "1,2 m", 19, ink, w=95)
    puntos = [(111 + 511 * i / 50, 103 + 160 * (i / 50) ** 2) for i in range(51)]
    trazo(lienzo, puntos)
    for i in range(0, 51, 10):
        lienzo.dot(*puntos[i], 6, mint)
    lienzo.text(390, 305, "Cada punto marca 0,1 s", 21, ink)
    return lienzo.out()


def oscilacion():
    lienzo = base("Una oscilación completa en 1,6 s")
    lienzo.arrow(102, 176, 650, 176, gray, 2)
    lienzo.arrow(102, 249, 102, 91, gray, 2)
    lienzo.text(57, 109, "+A", 18, ink, w=55)
    lienzo.text(57, 245, "−A", 18, ink, w=55)
    puntos = [(102 + 512 * i / 80, 176 - 63 * cos(2 * pi * i / 80)) for i in range(81)]
    trazo(lienzo, puntos)
    for i, etiqueta in enumerate(("0", "0,4", "0,8", "1,2", "1,6")):
        x, y = puntos[i * 20]
        lienzo.dot(x, y, 6, mint)
        lienzo.line(x, 267, x, 276, gray, 2)
        lienzo.text(x, 300, etiqueta, 20, ink)
    lienzo.text(658, 300, "s", 19, ink)
    return lienzo.out()


def onda():
    lienzo = base("La distancia entre crestas es una longitud")
    lienzo.arrow(93, 185, 652, 185, gray, 2)
    puntos = [(123 + 462 * i / 100, 185 - 62 * cos(4 * pi * i / 100)) for i in range(101)]
    trazo(lienzo, puntos)
    for i in (0, 50, 100):
        lienzo.dot(*puntos[i], 6, mint)
    lienzo.line(123, 102, 354, 102, mint, 3)
    lienzo.line(123, 96, 123, 112, mint, 3)
    lienzo.line(354, 96, 354, 112, mint, 3)
    lienzo.text(239, 89, "1,8 m", 21, mint)
    lienzo.text(360, 293, "Periodo de 0,5 s en un punto fijo", 23, ink)
    return lienzo.out()


def flujo():
    lienzo = base("Campo y normal de la superficie")
    lienzo.line(89, 214, 353, 214, gray, 9)
    lienzo.text(217, 257, "Plano de la espira", 21, ink)
    lienzo.arrow(221, 208, 221, 98, ink, 4)
    lienzo.text(190, 94, "Normal", 19, ink, w=120)
    lienzo.arrow(224, 210, 339, 144, blue, 6)
    lienzo.text(352, 133, "Campo B", 20, blue, w=100)
    lienzo.path("M 221,163 A 45,45 0 0,1 260,186", l=mint, lw=3)
    lienzo.text(262, 151, "60°", 18, mint, w=72)
    lienzo.box(407, 100, 254, 168, c="#e2edff", r=16)
    lienzo.text(534, 144, "BA = 8 mWb", 23)
    lienzo.text(534, 186, "cos 60° = 0,5", 23)
    lienzo.text(534, 231, "Flujo = 4 mWb", 23, blue)
    return lienzo.out()


def rectificar():
    lienzo = base("El signo de la señal antes y después")
    for y, titulo in ((128, "Entrada"), (250, "Valor absoluto")):
        lienzo.text(108, y - 2, titulo, 20, ink, w=153)
        lienzo.arrow(195, y, 653, y, gray, 2)
    for centro, modo, color in ((128, lambda y: y, blue), (250, abs, mint)):
        puntos = [
            (205 + 413 * i / 120, centro - 38 * modo(sin(4 * pi * i / 120)))
            for i in range(121)
        ]
        trazo(lienzo, puntos, color)
    lienzo.text(646, 285, "tiempo", 17, ink, w=100)
    return lienzo.out()


def fisica11(clave):
    modos = {
        "viga": viga,
        "trayectoria": trayectoria,
        "oscilacion": oscilacion,
        "onda": onda,
        "flujo": flujo,
        "rectificar": rectificar,
    }
    return modos[clave]()
