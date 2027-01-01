"""Estrategias de oralidad en castellano de tercero de secundaria."""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09cso.json"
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


def _linea(p, partes, fraccion):
    p.line(119, 110, 601, 110, gris, 6)
    for i, parte in enumerate(partes):
        x = [119, 119 + fraccion * 482, 601][i]
        p.dot(x, 110, 11, colores[i])
        p.box(x - 73, 29, 146, 56, fondos[i], 16)
        p.text(x, 66, parte["label"], 27, colores[i], True, 135)
        p.lines(x, 159, parte["detail"], 188, 59, 23, tinta, True, 2)


def _doble(p, series, resumen):
    for i, (titulo, texto) in enumerate(series):
        x = 200 + i * 320
        p.box(x - 150, 28, 300, 149, fondos[i], 15)
        p.text(x, 72, titulo, 27, colores[i], True, 271)
        p.lines(x, 126, texto, 266, 72, 24, tinta, True, 3)
    _pie(p, resumen)


def _aviso(p):
    for i, (orden, tono) in enumerate(
        [(["Nueva sede", "Pausa", "Dirección"], rojo), (["Nueva sede", "Dirección", "Pausa"], verde)]
    ):
        altura = 61 + i * 80
        p.text(95, altura + 7, ("Ensayo", "Cambio")[i], 21, tono)
        for j, v in enumerate(orden):
            x = 232 + j * 172
            p.box(x - 75, altura - 27, 150, 54, fondos[4] if v == "Pausa" else fondos[0], 13)
            p.text(x, altura + 7, v, 22, pardo if v == "Pausa" else tinta, True, 142)
            if j < 2:
                p.arrow(x + 78, altura, x + 94, altura, tono, 3)
    _pie(p, "El destino se comunica antes de abrir las consultas.")


def _agrupar(p):
    for i in range(15):
        x, y = 81 + 93 * (i % 7), 59 + 76 * (i // 7)
        if i == 14:
            x = 389
        p.box(x - 36, y - 30, 72, 61, fondos[0] if i < 13 else fondos[1 if i == 13 else 4], 11)
        if i < 13:
            p.dot(x - 12, y, 9, azul)
            p.dot(x + 12, y, 9, azul)
        elif i == 13:
            p.dot(x, y, 10, verde)
        else:
            _simbolo(p, x, y, "📁", 42)
    p.text(187, 220, "13 parejas + 1 estudiante", 22, azul, True, 286)
    p.text(557, 220, "Una carpeta libre", 22, pardo, True, 214)


def _conjuntos(p):
    p.oval(253, 108, 179, 76, fondos[0])
    p.oval(467, 108, 179, 76, fondos[1])
    p.elem("ellipse", cx=253, cy=108, rx=179, ry=76, fill="none", stroke=azul, stroke_width=4)
    p.elem("ellipse", cx=467, cy=108, rx=179, ry=76, fill="none", stroke=verde, stroke_width=4)
    for x, n, t, c in [
        (190, 9, "Solo Lucía", azul),
        (360, 3, "Ambas", lila),
        (530, 6, "Solo Omar", verde),
    ]:
        p.text(x, 104, n, 36, c)
        p.text(x, 137, t, 20, tinta, True, 113)
    _pie(p, "9 + 3 + 6 = 18 cajas diferentes")


def _patio(p):
    p.box(44, 26, 632, 207, fondos[0], 18)
    p.box(227, 37, 258, 49, azul, 14)
    p.text(356, 69, "Escenario", 23, blanco)
    p.box(262, 168, 188, 53, verde, 13)
    p.text(356, 202, "Entrada", 23, blanco)
    p.box(473, 168, 170, 53, lila, 13)
    p.text(558, 202, "Módulo", 23, blanco)
    p.arrow(356, 152, 356, 100, azul, 4)
    p.text(256, 132, "frente a", 21, azul)
    p.text(555, 149, "junto a", 21, lila)
    p.text(131, 73, "Patio", 28, gris)
    _simbolo(p, 132, 155, "🗺️", 79)


def _rio(p):
    p.box(38, 25, 644, 157, fondos[1], 14)
    p.path("M63 78 C218 139 292 28 444 75 T657 78", "none", azul, 20)
    p.path("M295 67 C350 68 371 175 528 152", "none", azul, 12)
    p.text(188, 61, "Curso principal", 21, tinta)
    p.text(315, 145, "Brazo", 22, tinta)
    for x in [556, 570]:
        p.line(x, 62, x, 112, pardo, 7)
    p.text(558, 52, "Puente", 20, pardo)
    _pie(p, "Ejemplo posible. El audio no ubica el puente.")


def _escalon(p):
    p.dot(142, 209, 7, azul)
    p.arrow(142, 209, 142, 126, azul, 7)
    p.arrow(142, 126, 516, 126, verde, 7)
    p.arrow(516, 126, 516, 41, lila, 7)
    p.text(81, 170, "1. Sube", 22, azul)
    p.text(329, 106, "2. Gira a la derecha", 23, verde)
    p.text(602, 83, "3. Sube", 22, lila)
    p.text(406, 205, "Hoja vista de frente", 24, tinta)


def _meses(p):
    for i, nombre in enumerate(["Mensual", "Trimestral"]):
        y = 33 + i * 78
        p.text(127, y + 38, nombre, 25, colores[i])
        for m in range(1 + 2 * i):
            x = 228 + m * 143
            p.box(x, y, 132, 58, fondos[i], 12)
            p.text(x + 66, y + 37, "Mes " + str(m + 1), 23, tinta)
    _pie(p, "Feria del sábado · Hace falta el pronóstico local del día.")


def _tiempos(p):
    for i, (l, c) in enumerate([(5, 8), (7, 4)]):
        y = 57 + 72 * i
        p.text(105, y + 28, "Texto " + str(i + 1), 21, tinta)
        for a, n, color, rotulo in [(0, l, azul, "lectura"), (l, c, verde, "diálogo")]:
            p.box(158 + a * 38, y, n * 38, 42, color, 4)
            p.text(
                158 + (a + n / 2) * 38,
                y + 28,
                rotulo.capitalize() + " · " + str(n) + " min",
                21,
                blanco,
                True,
                n * 38 - 6,
            )
    p.line(614, 44, 614, 180, rojo, 5)
    p.text(614, 37, "Límite de 12 min", 19, rojo, True, 150)
    _pie(p, "Tiempo total · 13 minutos frente a 11 minutos")


def _cacao(p):
    for i, elemento in enumerate(["Botón floral", "Floración", "Fructificación", "Maduración"]):
        x = 116 + 163 * i
        p.box(x - 76, 32, 152, 136, fondos[i], 17)
        p.dot(x, 75, 29, colores[i])
        p.text(x, 86, i + 1, 29, blanco)
        p.text(x, 137, elemento, 22, tinta, True, 142)
    _pie(p, "Un nombre de fase puede tener más de una palabra.")


def _reflejo(p):
    p.box(37, 121, 646, 112, fondos[0], 13)
    for i, y in enumerate([112, 130]):
        signo = 1 if i == 0 else -1
        c = azul if i == 0 else "#6d98cb"
        p.path(
            f"M180 {y} q -13 {-43*signo} -85 {-57*signo} q 25 {34*signo} 85 {57*signo} q 28 {-20*signo} 77 {-57*signo} q -43 {6*signo} -77 {57*signo}Z",
            c,
        )
        p.dot(180, y - 12 * signo, 10, c)
    p.line(44, 121, 674, 121, verde, 3)
    p.text(468, 83, "Silueta sobre el agua", 25, tinta)
    p.text(468, 179, "Reflejo invertido", 25, azul)
    p.text(468, 208, "Esquema de un caso posible", 17, gris)


def _pista(p):
    p.box(44, 27, 280, 151, fondos[0], 17)
    p.path("M95 168 L181 103 L272 168Z", azul, "#dc6f28", 9)
    p.text(183, 64, "Detalle de la foto", 22, tinta)
    p.arrow(341, 105, 379, 105, gris, 5)
    _simbolo(p, 530, 77, "🛶", 88)
    p.text(530, 157, "¿Vista desde un bote?", 23, verde, True, 268)
    _pie(p, "La punta azul es un indicio. La ubicación se infiere.")


def _espera(p):
    for i in range(6):
        x = 108 + 100 * i
        p.dot(x, 80, 19, azul)
        p.box(x - 26, 106, 52, 47, azul, 17)
    p.text(360, 44, "Martes · Seis personas en espera", 23, tinta)
    _pie(p, "Otros días · Faltan registros para comparar.")


def oralap9(clave):
    """Representa la pista oral, el contraste o los turnos del caso elegido."""
    n = int(clave)
    ficha = _fichas()[n]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    especiales = {
        2: _conjuntos,
        5: _agrupar,
        6: _patio,
        7: _pista,
        10: _reflejo,
        17: _rio,
        26: _meses,
        31: _aviso,
        32: _cacao,
        35: _escalon,
        38: _tiempos,
        40: _espera,
    }
    if n in especiales:
        especiales[n](p)
    elif n == 1:
        _linea(
            p,
            [
                {"label": h, "detail": d}
                for h, d in [("10:30", "Empezar"), ("10:50", "Recoger"), ("11:00", "Cerrar")]
            ],
            2 / 3,
        )
        _pie(p, "20 minutos de muestra y 10 para recoger")
    elif n in (25, 27):
        _linea(p, partes, 0.5 if n == 25 else 20 / 35)
        _pie(
            p,
            (
                "Distingue el año de la escena del año del cuadro."
                if n == 25
                else "Una proyección estima posibles cambios."
            ),
        )
    elif n == 9:
        _doble(
            p,
            [
                ("Una imagen", "El tren aparece cerca de la laguna."),
                ("Otra toma", "¿Cambió de lugar respecto de la roca?"),
            ],
            "Para inferir movimiento, compara posiciones en el tiempo.",
        )
    elif n == 14:
        _doble(
            p,
            [
                ("Lo visible", "La escena empieza junto al borde."),
                ("Lo que sigue", "El artesano gira la pieza para continuar."),
            ],
            "La superficie curva deja una parte del dibujo oculta.",
        )
    elif n == 34:
        _doble(
            p,
            [
                ("Reproche", "¿Otra vez cerraron la sala?"),
                ("Pregunta abierta", "¿Qué ocurrió para que cerrara más temprano?"),
            ],
            "Pregunta por el hecho sin atribuir una culpa.",
        )
    elif n == 36:
        _doble(
            p,
            [
                ("Presentadora", "Bajó la voz al mencionar una propuesta."),
                ("Asistentes", "Dos personas creyeron que se había retirado."),
            ],
            "La lectura del acta confirma que ambas siguen en discusión.",
        )
    elif n == 44:
        _doble(
            p,
            [
                ("Antes del recreo", "¿Hay alguna mesa libre?"),
                ("Después del recreo", "Todas las mesas están ocupadas."),
            ],
            "La disponibilidad en la otra franja sigue sin confirmarse.",
        )
    elif n in (4, 12, 18, 33, 37, 39, 41, 42, 45):
        _bifurcar(p, partes, simbolos)
    elif n in (16, 19, 20, 21, 43, 47):
        _globos(p, partes, simbolos)
    elif n in (8, 13, 15, 23, 28, 29, 46):
        _ficha(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, n not in (48,))
    p.cap(ficha["diagram"]["title"])
    return p.out()
