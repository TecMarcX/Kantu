"""Estrategias de oralidad en castellano de cuarto de secundaria."""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10cso.json"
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


def _doble(p, series, resumen):
    for i, (titulo, texto) in enumerate(series):
        x = 200 + i * 320
        p.box(x - 150, 28, 300, 149, fondos[i], 15)
        p.text(x, 72, titulo, 27, colores[i], True, 271)
        p.lines(x, 126, texto, 266, 72, 24, tinta, True, 3)
    _pie(p, resumen)


def _recuento(p, filas, nota):
    for i, (nombre, valor, total) in enumerate(filas):
        y = 66 + 78 * i
        p.text(116, y + 8, nombre, 24, tinta, True, 157)
        paso = 414 / total
        for n in range(total):
            p.dot(
                217 + n * paso + paso / 2,
                y,
                min(15, paso * 0.42),
                colores[i] if n < valor else "#d7dfe7",
            )
        p.text(659, y + 8, valor, 23, colores[i], True, 50)
    _pie(p, nota)


def _segmentos(p, ramas, nota):
    total = sum(n for v, n in ramas)
    x = 46
    for i, (v, n) in enumerate(ramas):
        ancho = 628 * n / total
        p.box(x, 32, ancho - 5, 131, fondos[i], 11)
        p.text(x + ancho / 2 - 2, 75, v, 22, colores[i], True, ancho - 9)
        p.text(x + ancho / 2 - 2, 138, n, 29, tinta, True, ancho - 12)
        x += ancho
    _pie(p, nota)


def _senales(p):
    p.line(154, 42, 154, 165, gris, 10)
    for i in range(3):
        y = 29 + 49 * i
        p.path(f"M74 {y} h149 l21 19 -21 19 H74Z", colores[i])
        p.arrow(139, y + 19, 210, y + 19, blanco, 3)
    p.line(352, 100, 442, 100, tinta, 5)
    for i in range(3):
        y = 42 + i * 57
        p.path(f"M442 100 L506 {y} H{559+i*37}", "none", colores[i], 4)
        p.dot(559 + i * 37, y, 9, colores[i])
    _pie(p, "Una misma dirección inicial admite distintos recorridos.")


def _pared(p):
    for i in range(5):
        x = 45 + i * 47
        p.box(x, 40, 44, 36, fondos[i % 2], 4)
    for i in range(3):
        for j in (0, 4):
            p.box(45 + 47 * j, 80 + i * 33, 44, 30, fondos[i % 2], 4)
    p.box(94, 80, 137, 96, "#19354c", 2)
    p.text(162, 137, "Vano", 25, blanco)
    p.text(469, 70, "Marco de piedra", 25, tinta)
    p.arrow(361, 61, 287, 61, gris, 4)
    p.text(477, 140, "Espacio de paso", 25, azul)
    p.arrow(361, 131, 240, 131, azul, 4)
    _pie(p, "La guía nombra la abertura y luego lo que la rodea.")


def _agua(p):
    for i in range(5):
        x = 105 + 127 * i
        p.box(x - 52, 36, 104, 122, fondos[0], 12)
        p.text(x, 78, str(i + 1) + " s", 25, azul)
        p.text(x, 134, "12 m³", 24, tinta)
    _pie(p, "A 12 m³ por segundo · En cinco segundos pasan 60 m³.")


def _sala(p):
    p.box(53, 26, 350, 149, fondos[0], 12)
    for x in (69, 318):
        for y in (40, 110):
            p.box(x, y, 65, 48, azul, 6)
    p.dot(226, 101, 69, blanco, verde, 3)
    p.line(157, 101, 295, 101, verde, 4)
    p.text(227, 87, "1,50 m", 22, verde)
    p.text(545, 75, "Espacio de giro", 25, tinta, True, 233)
    p.text(545, 124, "Diámetro libre", 23, verde)
    _pie(p, "Esquema de la sala · También se revisa el acceso.")


def _tapa(p):
    for i, (nombre, masa, parte) in enumerate([("Tapa", 20, 50), ("Caja", 100, 10)]):
        y = 35 + i * 74
        p.text(128, y + 31, nombre + " · " + str(masa) + " g", 23, tinta, True, 178)
        p.box(231, y, 345, 48, fondos[i], 4)
        p.box(231, y, 345 * parte / 100, 48, colores[i], 4)
        p.text(631, y + 31, str(parte) + " %", 24, colores[i])
    _pie(p, "Los mismos 10 gramos se comparan con dos totales.")


def _barras(p):
    for i, (nombre, valor) in enumerate([("Interés", 50.5), ("Tiempo", 24.6)]):
        y = 31 + i * 72
        p.text(127, y + 35, "Falta de " + nombre.lower(), 20, tinta, True, 177)
        p.box(231, y, 335, 50, "#e9eef4", 3)
        p.box(231, y, 335 * valor / 100, 50, colores[i], 3)
        p.text(624, y + 34, str(valor).replace(".", ",") + " %", 23, colores[i], True, 106)
    p.text(231, 178, "0 %", 17, gris)
    p.text(566, 178, "100 %", 17, gris)
    _pie(p, "Teatro · Razones de no asistencia en el Perú en 2024")


def _carteles(p):
    for i, (x, tono) in enumerate([(202, "#c1c5ca"), (518, tinta)]):
        p.box(x - 140, 29, 280, 137, blanco, 13, gris, 2)
        p.text(x, 87, "FERIA", 45, tono)
        p.text(x, 135, "Lunes a las cinco", 24, tono)
    _pie(p, "Letras del mismo tamaño · Cambia el contraste.")


def _resultado(p):
    for i, (v, a, b) in enumerate([("Pedidos", 8, 12), ("Pagos", 8, 6)]):
        x = 178 + i * 345
        for j, c in enumerate([a, b]):
            x1 = x - 80 + j * 85
            p.box(x1, 139 - 7 * c, 73, 7 * c, colores[j], 4)
            p.text(x1 + 37, 129 - 7 * c, c, 21, colores[j])
        p.text(x, 170, v, 23, tinta)
    _pie(p, "Ejemplo · A la izquierda, jornada previa. A la derecha, actual.")


def oralap10(clave):
    """Presenta la relación entre voces, datos e interpretaciones en el caso solicitado."""
    n = int(clave)
    ficha = _fichas()[n]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    especiales = {
        7: _senales,
        13: _pared,
        16: _agua,
        37: _sala,
        39: _tapa,
        40: _barras,
        42: _carteles,
        52: _resultado,
    }
    dobles = {
        2: (
            [("Mañana", "La función pasa al auditorio."), ("Tarde", "La función sigue en el teatro.")],
            "Se conservan las horas del programa.",
        ),
        10: (
            [
                ("Elena", "Quitaría una parada para escuchar a la guía."),
                ("Ricardo", "Quiero conservar la visita a la Casa de Fierro."),
            ],
            "Ambos desean mantener esa visita.",
        ),
        14: (
            [
                ("Cestería", "Fibras de junco que se cruzan."),
                ("Narración", "Sucesos del cuento que se enlazan."),
            ],
            "Una misma palabra · Dos usos de trama",
        ),
        18: (
            [("Dividir", "Separar con una cortina."), ("Reservar", "Separar para el miércoles.")],
            "La mención del calendario aclara el pedido.",
        ),
        22: (
            [
                ("Mesa de atención", "¿Sería posible pasar al turno de la tarde?"),
                ("Entre amigas", "Todavía espero que me confirmen."),
            ],
            "Dos registros · Sigue pendiente el cambio de turno.",
        ),
        25: (
            [
                ("Fotografía", "Un tranvía tirado por animales."),
                ("Libro municipal", "La estación eléctrica abrió en 1904."),
            ],
            "Un mismo parque en dos etapas del transporte.",
        ),
        27: (
            [
                ("Sara · 1895", "Gobierno de Nicolás de Piérola."),
                ("Pedro · 1899", "Gobierno de Eduardo López de Romaña."),
            ],
            "Cada propuesta elige un hecho de referencia.",
        ),
        29: (
            [
                ("Boletín", "Noviembre de 2026 en la costa norte."),
                ("Anuncio por revisar", "El próximo noviembre en todo el Perú."),
            ],
            "Se alteraron el periodo y el territorio.",
        ),
        31: (
            [
                ("Con imagen", "La invitada señala un pasillo."),
                ("Solo por radio", "El público escucha «por allá»."),
            ],
            "Para orientar al público, falta nombrar la referencia.",
        ),
        35: (
            [
                ("Primer ensayo", "Alarga una palabra y mueve los ojos."),
                ("Segundo ensayo", "Mira al grupo y ofrece tiempo para hablar."),
            ],
            "La misma pregunta puede recibirse de modo distinto.",
        ),
        49: (
            [
                ("Registro", "Más de doscientas aves en noviembre."),
                ("Versión discutida", "Exactamente doscientas durante todo el año."),
            ],
            "La segunda frase añade cantidad exacta y permanencia.",
        ),
        53: (
            [
                ("Fotografía", "Permite comparar formas y colores."),
                ("Registro de origen", "Podría indicar la procedencia de cada pieza."),
            ],
            "Una pregunta distinta exige otra clase de evidencia.",
        ),
    }
    if n in especiales:
        especiales[n](p)
    elif n in dobles:
        _doble(p, *dobles[n])
    elif n == 3:
        _recuento(
            p,
            [("Presentes", 9, 15), ("Cuórum", 10, 15)],
            "Se requieren 10 de 15 presentes para abrir esta sesión.",
        )
    elif n == 48:
        _recuento(
            p,
            [("Mercado", 18, 20), ("Terminal", 10, 20)],
            "Votos a favor · Cada visita requiere al menos 11 de 20.",
        )
    elif n == 4:
        _segmentos(
            p,
            [("Sala", 10), ("Muestra", 6), ("Préstamo", 24)],
            "Distribución de los 40 libros de Huaraz.",
        )
    elif n == 43:
        _segmentos(
            p,
            [("Entregas", 2), ("Compras", 2), ("Preguntas", 3)],
            "Duración de los bloques en minutos · Siete en total",
        )
    elif n in (6, 11, 12, 15, 19, 24, 26, 30, 33, 38, 41, 46):
        _bifurcar(p, partes, simbolos)
    elif n in (9, 20, 21, 32, 34, 44, 47):
        _globos(p, partes, simbolos)
    elif n in (8, 17, 23, 28, 45, 50, 51):
        _ficha(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, True)
    p.cap(ficha["diagram"]["title"])
    return p.out()
