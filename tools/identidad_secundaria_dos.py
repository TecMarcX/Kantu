"""Desarrollo Personal de segundo. Escenas escolares y comparación de datos.

Las diferencias entre porcentajes se expresan en puntos porcentuales.
El problema de cada ficha especifica si se trata de una simulación o de cifras del INEI.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08dpi.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf-8"))}


def _simbolo(p, x, y, s, t=70):
    if not icono(p, x, y, s, t):
        p.text(x, y + 9, s, 31, azul, True, t + 34)


def _pie(p, s):
    p.box(34, 191, 652, 47, tinta, 12)
    p.text(360, 222, s, 21, blanco, True, 625)


def _tres(p, partes, simbolos, vincular):
    for i, (parte, simbolo) in enumerate(zip(partes, simbolos)):
        x = 138 + 222 * i
        p.box(x - 99, 25, 198, 212, fondos[i], 15)
        p.dot(x, 80, 44, blanco)
        _simbolo(p, x, 80, simbolo, 62)
        p.lines(x, 152, parte["label"], 185, 46, 21, colores[i], True, 2)
        p.lines(x, 201, parte["detail"], 178, 52, 20, tinta, False, 2)
        if i and vincular:
            p.arrow(x - 125, 82, x - 97, 82, gris, 4)


def _contrastar(p, partes, simbolos):
    for i, parte in enumerate(partes[:2]):
        x = 196 + i * 328
        p.box(x - 155, 26, 310, 125, fondos[i], 15)
        _simbolo(p, x - 105, 88, simbolos[i], 64)
        p.lines(x + 37, 61, parte["label"], 208, 54, 24, colores[i], True, 2)
        p.lines(x + 37, 110, parte["detail"], 208, 48, 20, tinta, False, 2)
        p.path(f"M{x} 151 V163 H360 V181", "none", gris, 4)
    p.box(86, 177, 548, 61, tinta, 15)
    _simbolo(p, 127, 207, simbolos[-1], 39)
    p.text(397, 216, partes[-1]["label"] + " · " + partes[-1]["detail"], 24, blanco, True, 459)


def _panel(p, partes, simbolos):
    for i, parte in enumerate(partes):
        y = 59 + i * 74
        p.box(41, y - 31, 638, 62, fondos[i], 14)
        _simbolo(p, 81, y, simbolos[i], 44)
        p.text(123, y + 8, parte["label"], 23, colores[i], True, 179, "start")
        p.line(318, y - 19, 318, y + 19, blanco, 4)
        p.text(344, y + 8, parte["detail"], 23, tinta, True, 309, "start")


def _conversar(p, n):
    mensajes = {
        1: (
            "Salón",
            "En las reuniones suelo escuchar.",
            "Taller",
            "Yo propuse los dos finales.",
            "Un solo momento no define a Rocío.",
        ),
        6: (
            "Dani",
            "Hay un cruce de horarios.",
            "Familia",
            "Coordinaremos tu salida con el colegio.",
            "Dani avisa y los adultos confirman.",
        ),
        14: (
            "Omar",
            "¡Al fin terminamos la obra!",
            "Omar",
            "Voy a extrañar los ensayos.",
            "Alegría por el logro y nostalgia por la despedida.",
        ),
        15: (
            "Mateo",
            "Mi nombre no aparece en la hoja.",
            "Docente",
            "Hay una segunda lista de equipos.",
            "Una evidencia nueva cambia la interpretación.",
        ),
        17: (
            "Leandro",
            "Yo también quería leer mi crónica.",
            "Docente",
            "¿Revisamos juntos el desenlace?",
            "Distinguir el deseo y la oportunidad de mejorar.",
        ),
        20: (
            "Ari",
            "¿Cuándo sabremos el horario?",
            "Esther",
            "Necesito un momento antes de hablar.",
            "Pueden necesitar formas distintas de apoyo.",
        ),
        21: (
            "Primo",
            "Echo de menos conversar.",
            "Nuria",
            "¿Conversamos al acabar el capítulo?",
            "Acompañarse con libertad de elegir.",
        ),
        29: (
            "Tania",
            "Puedo revisar tu párrafo.",
            "Saúl",
            "Puedo dibujar una escena.",
            "El apoyo se acuerda y se puede revisar.",
        ),
        33: (
            "Amiga",
            "Me equivoqué al contar lo que me dijiste.",
            "Celeste",
            "Prefiero que no se vuelva a mencionar.",
            "Reparar sin repetir la confidencia.",
        ),
        41: (
            "Joven",
            "No quiero. Necesito que respeten mi decisión.",
            "Amiga",
            "Voy contigo a buscar apoyo.",
            "La negativa no necesita una justificación.",
        ),
    }
    a, b, c, d, e = mensajes[n]
    for i, (voz, texto) in enumerate(((a, b), (c, d))):
        x = 46 + i * 55
        y = 28 + i * 80
        p.box(x, y, 575, 65, fondos[i], 18)
        p.dot(x + 17 + 541 * i, y + 59, 8, fondos[i])
        p.dot(x + 8 + 559 * i, y + 70, 5, fondos[i])
        p.text(x + 70, y + 8 + 32, voz, 22, colores[i], True, 112)
        p.lines(x + 353, y + 32, texto, 403, 57, 21, tinta, False, 2)
    _pie(p, e)


def _carteles(p):
    p.text(360, 50, "Diez carteles del taller de Pichari", 23)
    for i in range(10):
        x = 71 + i * 64
        c = verde if i < 7 else pardo if i < 9 else lila
        p.box(x - 23, 73, 46, 58, c, 6)
        p.text(x, 110, i + 1, 22, blanco)
    for x, inicio, fin, texto, c in (
        (263, 48, 478, "7 terminados", verde),
        (550, 496, 606, "2 sin témpera", pardo),
        (647, 624, 670, "1 tarde", lila),
    ):
        p.path(f"M{inicio} 143 V152 H{fin} V143", "none", c, 3)
        p.lines(x, 188, texto, 120 if x == 550 else 70 if x == 647 else 285, 53, 21, c, True, 2)
    p.text(360, 230, "Registro ficticio", 17, gris, False)


def _reloj(p):
    p.line(101, 94, 613, 94, gris, 3)
    for i in range(19):
        x = 101 + i * 512 / 18
        p.line(x, 88, x, 101, gris, 2)
    for inicio, duracion, c in ((0, 5, pardo), (5, 13, verde)):
        p.line(101 + inicio * 512 / 18, 78, 101 + (inicio + duracion) * 512 / 18, 78, c, 7)
    for i, valor in enumerate([0, 5, 18]):
        x = 101 + valor * 512 / 18
        p.dot(x, 94, 8, tinta)
        p.text(x, 60, f"10:{12+valor}", 22, tinta)
    p.text(172, 141, "5 minutos", 21, pardo)
    p.text(172, 169, "Pausa", 21, pardo)
    p.text(432, 141, "13 minutos", 21, verde)
    p.text(432, 169, "Ensayo por turnos", 21, verde)
    _pie(p, "18 minutos en total · Una marca por minuto")


def _barras(p, n):
    if n == 22:
        datos = [("Mujeres", 90.6), ("Hombres", 87.8), ("Mujeres", 46.0), ("Hombres", 55.4)]
        p.text(360, 37, "Porcentaje de personas que usaron internet", 20)
        for i, (texto, valor) in enumerate(datos):
            y = 59 + 32 * i + (i // 2) * 17
            if i % 2 == 0:
                p.text(95, y + 21, "12 a 18 años" if i == 0 else "60 años a más", 17, tinta, True, 126)
            p.text(236, y + 6, texto, 17, colores[i % 2], True, 76, "end")
            p.box(248, y - 9, 334, 18, "#e6e9ef", 2)
            p.box(248, y - 9, 334 * valor / 100, 18, colores[i % 2], 2)
            p.text(674, y + 6, f"{valor:.1f} %".replace(".", ","), 18, colores[i % 2], True, 82, "end")
        p.line(39, 115, 682, 115, "#d6dbe1", 2)
        p.text(360, 226, "Cada barra completa representa el 100 % · INEI", 18, gris)
    elif n == 23:
        p.text(360, 50, "Porcentaje del total de cargos directivos · INEI", 22)
        for i, valor in enumerate((35.7, 38.8)):
            y = 89 + i * 57
            p.text(95, y + 7, 2024 + i, 21)
            p.box(145, y - 13, 421, 26, "#e6e9ef", 3)
            p.box(145, y - 13, 421 * valor / 100, 26, colores[i], 3)
            p.text(621, y + 7, str(valor).replace(".", ",") + " %", 22, colores[i])
        p.text(145, 184, "0 %", 15, gris)
        p.text(566, 184, "100 %", 15, gris)
        _pie(p, "Aumento de 3,1 puntos porcentuales")
    else:
        p.text(360, 51, "Respuestas correctas entre veinte · Simulación", 22)
        for i, cantidad in enumerate((9, 16)):
            y = 92 + 54 * i
            p.text(89, y + 7, ["Antes", "Después"][i], 20)
            for j in range(20):
                p.dot(159 + 23 * j, y, 9, colores[i] if j < cantidad else "#d6dbe1")
            p.text(648, y + 7, cantidad, 22, colores[i])
        _pie(p, "7 aciertos adicionales después de leer el cartel")


def _agenda(p):
    for i, (dia, actividad, color, simbolo) in enumerate(
        (
            ("Lunes", "Ensayo de Flavio", 0, "🎭"),
            ("Martes", "Taller de Ángela", 1, "📚"),
            ("Miércoles", "Encuentro posible", 2, "💬"),
            ("Jueves", "Taller de Ángela", 1, "📚"),
            ("Viernes", "Descanso libre", 4, "🌳"),
        )
    ):
        x = 100 + 130 * i
        p.box(x - 60, 30, 120, 154, fondos[color], 14)
        p.text(x, 56, dia, 19, colores[color], True, 108)
        _simbolo(p, x, 99, simbolo, 49)
        p.lines(x, 154, actividad, 102, 49, 18, tinta, True, 2)
    _pie(p, "Un acuerdo posible que ambos pueden cambiar")


def _presupuesto(p):
    p.text(360, 50, "20 soles disponibles", 24)
    for i in range(20):
        x = 51 + i * 31
        p.box(x, 78, 26, 39, azul if i < 16 else verde, 3)
    p.text(296, 150, "16 para materiales", 22, azul)
    p.text(606, 150, "4 de saldo", 20, verde)
    p.text(360, 179, "Cada casilla representa un sol", 17, gris, False)
    _pie(p, "Un regalo de 18 soles superaría el saldo en 14")


def _proteccion(p, n):
    items = {
        35: [
            ("Señal", "Retención de documentos"),
            ("Riesgo", "Impedimento para trabajar"),
            ("Apoyo", "Persona adulta y Línea 100"),
        ],
        36: [
            ("Accidente", "Puede repararse con apoyo"),
            ("Maltrato", "No se justifica por el error"),
            ("Protección", "Buscar a otra persona adulta segura"),
        ],
        37: [
            ("Silencio", "No significa aceptación"),
            ("Seguridad", "Alejarse sin confrontar"),
            ("Peligro inmediato", "Auxilio policial al 105"),
        ],
        38: [
            ("Amenaza", "No es culpa de quien la recibe"),
            ("Protección", "No enviar ni reenviar material"),
            ("Ayuda", "Adulto de confianza y orientación"),
        ],
        39: [
            ("105", "Peligro inmediato · Policía"),
            ("Línea 100", "Violencia familiar o contra la mujer"),
            ("113 Salud", "Orientación en salud"),
        ],
        44: [
            ("Seguridad", "Proteger y acompañar"),
            ("Salud", "Atención médica sin demora"),
            ("Privacidad", "Sin exposición ante el salón"),
        ],
    }
    for i, (r, t) in enumerate(items[n]):
        y = 27 + i * 72
        p.box(37, y, 646, 63, fondos[(i + 2) % 5], 14)
        p.box(37, y, 205, 63, tinta, 14)
        p.text(139, y + 40, r, 24, blanco, True, 182)
        p.text(456, y + 39, t, 22, tinta, True, 409)


def identidad8(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in (1, 6, 14, 15, 17, 20, 21, 29, 33, 41):
        _conversar(p, n)
    elif n in (2, 7, 10, 13, 24, 26, 28, 31, 34, 40, 42):
        _contrastar(p, partes, simbolos)
    elif n in (4, 16, 30, 32):
        {4: _carteles, 16: _reloj, 30: _presupuesto, 32: _agenda}[n](p)
    elif n in (22, 23, 45):
        _barras(p, n)
    elif n in (3, 9, 12, 25, 43):
        _panel(p, partes, simbolos)
    elif n in (35, 36, 37, 38, 39, 44):
        _proteccion(p, n)
    else:
        _tres(p, partes, simbolos, n in (5, 8, 11, 18, 19, 27))
    p.cap(ficha["diagram"]["title"])
    return p.out()
