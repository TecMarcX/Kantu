"""Educación para el Trabajo de tercero de secundaria.

Esquemas de entrevistas y modelos en papel del servicio.
Las cantidades de la ficha 10 provienen del informe del Ceplan de 2024.
Las restantes escenas representan los casos ficticios de cada actividad.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09etc.json"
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
        11: (
            "Primera ronda",
            "Muy bien. Puedes seguir.",
            "Otra ronda",
            "Revisaremos todo al final de la actividad.",
            "Las señales de aprobación pueden influir en las consultas.",
        ),
        13: (
            "Moderadora",
            "¿Qué hicieron al devolver la última ficha?",
            "Moderadora",
            "¿Cómo supieron si el juego estaba completo?",
            "Mantener las preguntas principales en cada grupo.",
        ),
        15: (
            "Moderadora",
            "Ensayamos historias inventadas. Pueden pasar.",
            "Registro",
            "Solo anotaremos dificultades de devolución.",
            "Los demás escucharán las respuestas de la ronda.",
        ),
        17: (
            "Personaje",
            "Pedí ayuda para terminar.",
            "Moderador",
            "¿Qué paso intentabas completar?",
            "La repregunta se activa al solicitar ayuda.",
        ),
        20: (
            "Voz de sala",
            "Llegué a la mesa roja dos veces porque vi la misma letra.",
            "Hipótesis",
            "¿Una letra repetida pudo confundir la ruta?",
            "Separar las palabras del relato de la explicación por probar.",
        ),
        34: (
            "Lectora",
            "Busco aventuras cortas.",
            "Servicio",
            "Puedes indicar autor o seguir con esta selección.",
            "Conservar la búsqueda aunque se omita un dato opcional.",
        ),
        35: (
            "Aviso único",
            "Elige la verde de la derecha.",
            "Aviso revisado",
            "A, cartulina delgada. B, cartulina gruesa.",
            "Incluir la propiedad que permite decidir sin ver el catálogo.",
        ),
        41: (
            "Sugerencia",
            "Prefiero buscar por lo que quiero hacer.",
            "Prototipo",
            "Crear o reparar. Dos caminos a una misma ficha.",
            "Probar si alguien encuentra dónde renovar una portada.",
        ),
    }
    a, b, c, d, e = mensajes[n]
    for i, (voz, texto) in enumerate(((a, b), (c, d))):
        x = 46 + i * 55
        y = 28 + i * 80
        p.box(x, y, 575, 65, fondos[i], 18)
        p.dot(x + 17 + 541 * i, y + 59, 8, fondos[i])
        p.dot(x + 8 + 559 * i, y + 70, 5, fondos[i])
        p.text(x + 81, y + 40, voz, 22, colores[i], True, 134)
        p.lines(x + 365, y + 32, texto, 391, 57, 21, tinta, False, 2)
    _pie(p, e)


def _recuentos(p, n):
    # Un recuadro por caso. En cada fila se conserva el total de referencia.
    grupos, pie = {
        16: (
            [("Mención inicial", 1, 6), ("Apoyo posterior", 4, 6)],
            "Una mención y un apoyo responden a preguntas distintas.",
        ),
        23: (
            [("Sin leyenda", 5, 6), ("Con leyenda", 1, 6)],
            "Errores en 6 intentos con siglas, según el apoyo disponible.",
        ),
        37: (
            [("Sin ayuda", 6, 8), ("Mínimo previsto", 7, 8)],
            "Falta un acierto autónomo para llegar al mínimo de 7.",
        ),
        42: (
            [("Ejemplos de ajuste", 20, 20), ("Ejemplos nuevos", 6, 10)],
            "Aciertos entre situaciones conocidas y nuevas.",
        ),
        43: (
            [("Marca conservada", 7, 8), ("Elección expresa", 3, 8)],
            "Conservar una marca y solicitar avisos son acciones distintas.",
        ),
        44: (
            [("Ingreso inicial", 8, 8), ("Con pase impreso", 5, 8)],
            "Ingresos sin apoyo externo entre ocho personajes.",
        ),
    }[n]
    paso = 390 / max(total for _, cuenta, total in grupos)
    for i, (rotulo, cuenta, total) in enumerate(grupos):
        y = 65 + 73 * i
        p.text(189, y + 7, rotulo, 21, tinta, True, 158, "end")
        for j in range(total):
            p.box(207 + j * paso, y - 19, paso - 3, 38, colores[i] if j < cuenta else "#e5e9ef", 5)
        p.text(646, y + 7, f"{cuenta}/{total}", 21, colores[i], True, 70)
    _pie(p, pie)


def _grupos(p, n):
    datos, pie = {
        3: (
            [("No ven el aviso", 5), ("No lo leen", 3), ("Eligen con datos", 4)],
            "12 recorridos · 8 sin información suficiente para decidir",
        ),
        12: (
            [("Inicio", 15), ("Horario", 12), ("Confirmación", 8)],
            "Sin reingresos · 3 salidas antes del horario y 4 después",
        ),
        14: (
            [("Principiantes", 6), ("Con experiencia", 4), ("Responsable", 1)],
            "Separar las sesiones y conservar una pregunta común.",
        ),
        24: (
            [("Anexo necesario", 6), ("Dudas de lectura", 3), ("Segunda guía", 1)],
            "Motivos de regreso de 10 personajes",
        ),
        38: (
            [("Diseñaron", 6), ("Vieron la guía", 4), ("Sin explicación", 0)],
            "10 personajes con experiencia previa",
        ),
    }[n]
    paso = min(59, 395 / max(v for k, v in datos))
    for i, (rotulo, total) in enumerate(datos):
        y = 52 + 52 * i
        p.text(193, y + 8, rotulo, 21, tinta, True, 163, "end")
        p.line(217, y - 21, 217, y + 21, gris, 2)
        if total:
            p.box(217, y - 15, paso * total, 30, colores[i], 0)
        p.text(232 + paso * total, y + 8, total, 22, colores[i], True, 51, "start")
    _pie(p, pie)


def _rondas(p):
    for i, texto in enumerate(["Recepción", "Consulta", "Entrega"]):
        y = 54 + i * 51
        p.text(184, y + 8, texto, 23, colores[i], True, 151, "end")
        for j in range(4):
            x = 259 + j * 112
            p.box(x - 47, y - 20, 94, 40, verde if i == 1 else fondos[i], 9)
            p.text(x, y + 8, 3 * j + i + 1, 23, blanco if i == 1 else tinta)
    _pie(p, "Turnos elegidos · 2, 5, 8 y 11 coinciden con la misma tarea.")


def _consumos(p):
    for i, (mes, kg) in enumerate([("Marzo", 42.5), ("Abril", 20), ("Mayo", 10), ("Junio", 5)]):
        y = 45 + i * 40
        p.text(138, y + 7, mes, 21, tinta, True, 101, "end")
        p.box(166, y - 13, kg * 9, 26, azul, 0)
        p.text(181 + kg * 9, y + 7, str(kg).replace(".", ",") + " kg", 21, azul, True, 103, "start")
    _pie(p, "Papel bond · Sede central del Ceplan, marzo a junio de 2024")


def _agenda(p):
    for i, (texto, inicio, ancho) in enumerate(
        [("Apertura", 0, 2), ("Historias", 2, 5), ("Contraste", 7, 3), ("Revisión", 10, 2)]
    ):
        x = 60 + inicio * 50
        p.box(x + 1, 37, ancho * 50 - 2, 91, fondos[i], 8)
        p.text(x + ancho * 25, 72, texto, 20, colores[i], True, ancho * 50 - 12)
        p.text(x + ancho * 25, 107, str(ancho) + " min", 21, tinta)
    for k in range(13):
        x = 60 + k * 50
        p.line(x, 133, x, 140, gris, 2)
        p.text(x, 167, k, 19, gris)
    _pie(p, "Minutos contados desde el inicio de la entrevista")


def _mesa(p):
    for i, (voz, veces) in enumerate(zip("ABCDE", [7, 1, 1, 0, 0])):
        x = 117 + i * 121
        p.box(x - 54, 32, 108, 137, fondos[i], 12)
        p.text(x, 62, "Voz " + voz, 21, colores[i])
        for j in range(veces):
            p.dot(x - 30 + 20 * (j % 4), 88 + 22 * (j // 4), 8, colores[i])
        p.text(x, 150, str(veces), 23, tinta)
    _pie(p, "9 intervenciones de 3 voces · Sin respuesta de D y E")


def _categorias(p):
    p.box(60, 33, 600, 142, blanco, 22, gris, 2)
    p.box(81, 55, 161, 101, fondos[0], 16)
    p.box(248, 55, 142, 101, fondos[2], 16)
    p.box(396, 55, 137, 101, fondos[1], 16)
    for i, (x, fila, valor, largo) in enumerate(
        [
            (162, "Ubicación", 3, 147),
            (319, "Ambos", 2, 127),
            (464, "Cambio", 2, 118),
            (598, "Otros", 1, 104),
        ]
    ):
        p.text(x, 89, fila, 21, tinta, True, largo)
        p.text(x, 135, valor, 31, [azul, lila, verde, gris][i])
    _pie(p, "3 solo de ubicación + 2 compartidas + 2 solo de cambio = 7")


def _encuentros(p, n):
    titulo, casos, pie = {
        22: (
            ["Mesa 1", "Mesa 2", "Mesa 3"],
            [("Requisitos", [5, 0, 0]), ("Duración", [1, 2, 1])],
            "La duración se menciona en las tres mesas.",
        ),
        30: (
            ["Pedidos", "Sugerencias", "Pares"],
            [("Aventuras", [4, 2, 2]), ("Poesía", [2, 4, 2])],
            "Aunque los totales coinciden, solo hay cuatro pares por tema.",
        ),
        45: (
            ["8 sesiones", "12 sesiones", "13 sesiones"],
            [("Guía", [16, 24, 26]), ("Tablero", [20, 24, 25])],
            "Hojas acumuladas · Se igualan tras 12 sesiones.",
        ),
    }[n]
    for i, t in enumerate(titulo):
        x = 257 + i * 158
        p.text(x, 51, t, 21, tinta, True, 144)
        for j, (rotulo, valores) in enumerate(casos):
            y = 90 + j * 55
            if not i:
                p.text(160, y + 9, rotulo, 22, tinta, True, 125, "end")
            p.box(x - 74, y - 24, 148, 48, fondos[j], 10)
            if n == 22:
                for k in range(6):
                    p.dot(x - 55 + k * 15, y, 6, colores[j] if k < valores[i] else blanco)
                p.text(x + 50, y + 8, valores[i], 23, colores[j])
            else:
                p.text(x, y + 9, valores[i], 27, colores[j])
    _pie(p, pie)


def _funda(p):
    # Los bordes se dibujan a la misma escala horizontal que la abertura.
    x = 80
    p.box(x, 68, 560, 83, fondos[0], 0)
    for a in (x, x + 540):
        p.box(a, 68, 20, 83, azul, 0)
    p.line(100, 52, 620, 52, verde, 2)
    for a in (100, 620):
        p.line(a, 46, a, 58, verde, 3)
    p.text(360, 43, "Abertura útil · 104 mm", 21, verde)
    p.box(105, 84, 510, 52, verde, 5)
    p.text(360, 117, "Tarjeta de 102 mm", 23, blanco)
    p.text(360, 179, "4 mm de borde + 104 mm útiles + 4 mm de borde", 21, tinta)
    _pie(p, "La holgura total de 2 mm no llega a los 4 mm exigidos.")


def _estados(p):
    for i, t in enumerate(["Libre", "Apartado", "Confirmado"]):
        x = 137 + i * 222
        p.box(x - 91, 70, 182, 62, fondos[i], 14)
        p.text(x, 109, t, 24, colores[i], True, 165)
        if i:
            p.arrow(x - 130, 101, x - 95, 101, gris, 4)
    p.path("M359 132 V160 H137", "none", rojo, 3)
    p.arrow(137, 160, 137, 135, rojo, 3)
    p.text(358, 47, "Apartar y luego confirmar", 22, tinta)
    p.text(500, 165, "Si se cancela el apartado", 20, rojo, True, 262)
    _pie(p, "Una sola ficha compartida representa un único cupo.")


def _pendientes(p):
    for i, (titulo, valor, color) in enumerate(
        [("Aciertos", 5, verde), ("Fallo", 1, rojo), ("Sin cierre", 2, gris)]
    ):
        x = 38 + i * 217
        p.box(x, 30, 209, 86, fondos[[1, 3, 0][i]], 15)
        p.text(x + 104, 61, titulo, 21, tinta)
        for j in range(valor):
            p.dot(x + 104 + (j - (valor - 1) / 2) * 33, 89, 12, color)
    p.text(360, 160, "5 aciertos + hasta 2 pendientes = máximo de 7", 23, tinta)
    _pie(p, "La meta de 7 aciertos aún no está demostrada.")


def _ramas(p, partes, simbolos):
    p.box(91, 28, 538, 58, tinta, 12)
    _simbolo(p, 136, 57, simbolos[0], 42)
    p.text(387, 65, partes[0]["label"] + " · " + partes[0]["detail"], 23, blanco, True, 424)
    for i in range(2):
        x = 196 + i * 328
        p.path(f"M360 86 V104 H{x} V119", "none", gris, 4)
        p.box(x - 155, 119, 310, 113, fondos[i], 14)
        _simbolo(p, x - 109, 175, simbolos[i + 1], 56)
        p.lines(x + 31, 149, partes[i + 1]["label"], 200, 45, 21, colores[i], True, 2)
        p.lines(x + 31, 197, partes[i + 1]["detail"], 200, 47, 20, tinta, False, 2)


def propuesta9(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in (11, 13, 15, 17, 20, 34, 35, 41):
        _conversar(p, n)
    elif n in (16, 23, 37, 42, 43, 44):
        _recuentos(p, n)
    elif n in (3, 12, 14, 24, 38):
        _grupos(p, n)
    elif n == 8:
        _rondas(p)
    elif n == 10:
        _consumos(p)
    elif n == 18:
        _agenda(p)
    elif n == 19:
        _mesa(p)
    elif n == 21:
        _categorias(p)
    elif n in (22, 30, 45):
        _encuentros(p, n)
    elif n == 32:
        _funda(p)
    elif n == 33:
        _estados(p)
    elif n == 40:
        _pendientes(p)
    elif n in (6, 28):
        _ramas(p, partes, simbolos)
    elif n in (26, 27, 29, 46):
        _contrastar(p, partes, simbolos)
    elif n in (4, 7, 25, 36, 39, 47, 48):
        _panel(p, partes, simbolos)
    else:
        _tres(p, partes, simbolos, n in (1, 2, 9, 31))
    p.cap(ficha["diagram"]["title"])
    return p.out()
