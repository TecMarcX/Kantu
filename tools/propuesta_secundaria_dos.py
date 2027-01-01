"""Educación para el Trabajo, segundo de secundaria.

Cada dibujo utiliza las cifras del caso ficticio indicado en su ficha.
El gráfico de la ficha 19 representa datos del INEI para 2024.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08etc.json"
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


def _columnas(p):
    p.text(360, 42, "Devoluciones por minuto", 22)
    for i, cantidad in enumerate([4, 0, 1, 2]):
        x = 138 + i * 148
        for j in range(cantidad):
            p.box(x - 37, 128 - j * 17, 74, 15, azul, 3)
        p.text(x, 133 - 17 * cantidad, cantidad, 20, azul)
        p.text(x, 171, f"Minuto {i+1}", 20, tinta)
        p.box(x - 52, 189, 104, 45, fondos[1 if cantidad else 3], 10)
        p.text(x, 219, "Sí" if cantidad else "No", 21, verde if cantidad else rojo)
    p.line(70, 146, 650, 146, gris, 2)
    p.text(50, 216, "¿Hay?", 17, gris, True, 54)


def _esperas(p):
    # Escala común de las 9:48 a las 10:05.
    for i in range(18):
        x = 125 + i * 30
        p.line(x, 64, x, 165, "#e2e8ee", 2)
    for i, hora in ((0, "9:48"), (7, "9:55"), (12, "10:00"), (17, "10:05")):
        p.text(125 + i * 30, 49, hora, 21, gris)
    for nombre, y, desde, hasta, c, tiempo in [
        ("A", 85, 0, 7, azul, "7 minutos"),
        ("B", 141, 8, 17, verde, "Al menos 9 minutos"),
    ]:
        x = 125 + desde * 30
        p.text(72, y + 8, nombre, 23, tinta)
        p.line(x, y, 125 + hasta * 30, y, c, 10)
        p.dot(x, y, 10, c)
        p.dot(125 + hasta * 30, y, 10, c)
        p.text(475 if nombre == "A" else 205, y + 7, tiempo, 22, c)
    p.arrow(635, 141, 675, 141, verde, 4)
    _pie(p, "Líneas cada minuto · B sigue esperando al cierre")


def _barras(p, n):
    encabezado, datos, detalle = {
        3: (
            "Recorridos con consultas",
            [("Biblioteca", 30, "30 %"), ("Información", 20, "20 %")],
            "La diferencia es de 10 puntos porcentuales",
        ),
        19: (
            "Empresas con cada recurso · INEI",
            [("Internet", 93.9, "93,9 %"), ("Página web", 23.4, "23,4 %")],
            "Brecha de 70,5 puntos porcentuales",
        ),
        38: (
            "Masa acumulada con una avería y repuesto",
            [("Entero", 240, "240 g"), ("Modular", 165, "165 g")],
            "El modular requiere 75 g menos en este escenario",
        ),
    }[n]
    p.text(360, 42, encabezado, 23)
    maximo = 240 if n == 38 else 100
    for i, (nombre, valor, cifra) in enumerate(datos):
        y = 82 + 52 * i
        p.text(183, y + 7, nombre, 21, tinta, True, 147, "end")
        p.box(198, y - 14, 348, 28, "#e6ebf0", 3)
        p.box(198, y - 14, 348 * valor / maximo, 28, colores[i], 3)
        p.text(665, y + 8, cifra, 22, colores[i], True, 100, "end")
    p.text(198, 173, "0", 16, gris)
    p.text(546, 173, "240 g" if n == 38 else "100 %", 16, gris)
    _pie(p, detalle)


def _rutas(p):
    p.text(360, 44, "Cada flecha resaltada indica un regreso de B a A", 21, tinta)
    for fila, ruta in enumerate(("ABC", "ABABC", "ABABABC")):
        y = 82 + 62 * fila
        p.text(43, y + 8, "Ruta " + str(fila + 1), 20, tinta, True, 90, "start")
        for i, letra in enumerate(ruta):
            x = 159 + 69 * i
            if i:
                es_retorno = ruta[i - 1 : i + 1] == "BA"
                p.arrow(x - 49, y, x - 21, y, rojo if es_retorno else "#99aab8", 5 if es_retorno else 2)
            p.dot(x, y, 19, fondos[ord(letra) - 65])
            p.text(x, y + 8, letra, 22, tinta)
        p.box(609, y - 21, 59, 42, fondos[3], 8)
        p.text(639, y + 7, str(fila), 22, rojo)


def _puntos(p, n):
    titulo, grupos, leyendas, base = {
        5: (
            "Uso de una tarjeta en 20 escenas",
            [(11, 1, "S"), (4, 4, "?"), (5, 3, "N")],
            ["11 sí", "4 sin visibilidad", "5 no"],
            "Mínimo 11 y máximo 15 escenas con consulta",
        ),
        11: (
            "Aclaraciones solicitadas en 8 intentos",
            [(3, 0, "0"), (2, 1, "1"), (3, 2, "2+")],
            ["3 sin ayuda", "2 con una", "3 con dos o más"],
            "Mínimo de aclaraciones · 2 × 1 + 3 × 2 = 8",
        ),
        18: (
            "Ocho mesas del taller ficticio",
            [(7, 0, "C"), (1, 1, "V")],
            ["7 con modelo cubierto", "1 con modelo visible"],
            "El caso distinto permite plantear otra hipótesis",
        ),
        29: (
            "Motivo para dejar el libro",
            [(6, 0, "I"), (1, 1, "D"), (1, 2, "R")],
            ["6 por ilustraciones", "1 por duración", "1 por repetición"],
            "Antes de elegir el diseño hay que revisar la necesidad",
        ),
    }[n]
    total = sum(cantidad for cantidad, color, marca in grupos)
    p.text(360, 47, titulo, 23)
    paso = 612 / total
    j = 0
    for cantidad, color, marca in grupos:
        for _ in range(cantidad):
            x = 54 + paso * (j + 0.5)
            p.box(x - paso * 0.44, 71, paso * 0.88, 49, colores[color], 7)
            p.text(x, 103, marca, 23, blanco, True, paso * 0.79)
            j += 1
    paso = 634 / len(grupos)
    for i, (_, color, _) in enumerate(grupos):
        p.text(43 + (i + 0.5) * paso, 159, leyendas[i], 20, colores[color], True, paso - 7)
    _pie(p, base)


def _cuadricula(p, n):
    cabeza, filas, final = {
        6: (
            ("Turno", "Patio", "Corredor", "Diferencia"),
            (("Mañana", "8", "6", "+2"), ("Tarde", "5", "3", "+2")),
            "Una misma ventaja dentro de cada turno",
        ),
        23: (
            ("Medio", "Número", "Llamado", "Pinza"),
            (("Panel", "Sí", "Sí", "Sí"), ("Baraja", "Sí", "Sí", "No")),
            "5 combinaciones posibles · La pinza requiere el panel",
        ),
        30: (
            ("Anterior", "Acierto nuevo", "Error nuevo"),
            (("Acierto", "4 estables", "2 pérdidas"), ("Error", "2 mejoras", "0 estables")),
            "4 cambian de resultado · 2 mejoran y 2 pierden el acierto",
        ),
        34: (
            ("Tarea", "Versión 1", "Versión 2", "Mínimo"),
            (("Medida", "6", "9", "8"), ("Sala", "9", "6", "8")),
            "Los dos diseños cumplen solo una de las dos metas",
        ),
        41: (
            ("Prioridad", "Puente", "Patio", "Gana"),
            (("Acceso × 2", "9", "8", "Puente"), ("Material × 2", "7", "9", "Patio")),
            "Niveles fijos · La decisión depende de la prioridad",
        ),
    }[n]
    paso = 642 / len(cabeza)
    for i, fila in enumerate([cabeza, *filas]):
        y = 25 + i * 52
        for j, valor in enumerate(fila):
            x = 39 + paso * j
            c = (
                0
                if j == 0
                else (
                    1
                    if n == 23
                    and valor == "Sí"
                    or n == 30
                    and valor == "2 mejoras"
                    or n == 34
                    and valor.isdigit()
                    and int(valor) > 8
                    else (
                        3
                        if valor in ("No", "2 pérdidas")
                        or n == 34
                        and valor.isdigit()
                        and int(valor) < 8
                        else 2
                    )
                )
            )
            p.box(x + 2, y, paso - 5, 47, tinta if i == 0 else fondos[c], 7)
            p.text(x + paso / 2, y + 31, valor, 21, blanco if i == 0 else colores[c], True, paso - 14)
    _pie(p, final)


def _pedidos(p):
    p.text(150, 45, "Solicitud", 21)
    p.text(360, 45, "Entrega anotada", 21)
    p.text(577, 45, "Revisión", 21)
    for i, (letra, copia, nota) in enumerate(
        [("A", "A   A", "Duplicada"), ("B", "—", "Ausente"), ("C", "C", "Coincide")]
    ):
        y = 84 + i * 62
        for x, valor, c in ((150, letra, 0), (360, copia, 2), (577, nota, 1 if i == 2 else 3)):
            p.box(x - 85, y - 23, 170, 46, fondos[c], 10)
            p.text(x, y + 8, valor, 23, colores[c])
        p.arrow(243, y, 266, y, gris, 3)
        p.arrow(453, y, 481, y, gris, 3)


def _filtro(p):
    p.box(180, 26, 360, 54, tinta, 13)
    p.text(360, 62, "¿Abriste la guía?", 25, blanco)
    for i, (cuenta, etiqueta, accion) in enumerate(
        ((7, "Sí", "Uso de la guía"), (4, "No", "Motivo de no uso"), (1, "Omisión", "Cierre común"))
    ):
        x = 147 + i * 213
        p.path(f"M360 80 V98 H{x} V110", "none", gris, 3)
        p.box(x - 99, 110, 198, 119, fondos[i], 14)
        p.text(x, 142, etiqueta, 21, colores[i])
        p.text(x, 181, cuenta, 33, tinta)
        p.text(x, 212, accion, 19, tinta, True, 180)


def _interseccion(p, n):
    izquierda, derecha, solo_a, comun, solo_b, resumen = (
        ("Al inicio", "En la lista", 1, 3, 3, "7 mencionan la dificultad y 3 de 10 no la mencionan")
        if n == 12
        else ("Guía", "Señales", 8, 2, 6, "10 + 8 − 2 = 16 casos distintos · Conjunto de S/ 60")
    )
    for i, (x, t) in enumerate(((272, izquierda), (448, derecha))):
        p.text(x + (i * 2 - 1) * 54, 45, t, 22, colores[i])
        p.oval(x, 117, 147, 58, fondos[i])
    # Se vuelven a trazar los dos contornos para conservar el cruce.
    for i, x in enumerate([272, 448]):
        p.elem("ellipse", cx=x, cy=117, rx=147, ry=58, fill="none", stroke=colores[i], stroke_width=3)
    for i, (x, valor) in enumerate([(217, solo_a), (360, comun), (503, solo_b)]):
        p.text(x, 118, valor, 32, tinta)
        p.text(x, 146, "Cruce" if i == 1 else "Solo aquí", 17, tinta, False)
    _pie(p, resumen)


def _longitudes(p):
    for i, (medida, enlace, detalle) in enumerate(
        [
            ("Largo 150 cm", "Serie Lago", "Elegir la medida"),
            ("Largo 180 cm", "Serie Sur", "Devolver a la serie"),
        ]
    ):
        x = 203 + 314 * i
        p.box(x - 150, 29, 300, 132, fondos[i], 15)
        p.dot(x - 115, 92, 11, blanco, colores[i], 3)
        p.line(x - 93, 49, x - 93, 141, colores[i], 2)
        p.text(x + 25, 85, medida, 25, tinta, True, 203)
        p.text(x + 25, 127, enlace, 21, colores[i])
        p.text(x, 199, detalle, 21, colores[i], True, 275)
    p.text(360, 233, "Ejemplos de etiqueta y tareas de prueba", 17, gris, False)


def _formulario(p, n):
    if n == 32:
        izquierda = ("Versión inicial", "Describe tu taller", "Más")
        derecha = ("Versión revisada", "Describe tu taller", "Ver un ejemplo")
        resumen = "Probar dos caminos · Avanzar o consultar ayuda"
    elif n == 27:
        izquierda = ("Mesa de obras", "Deja tu obra", "Por validar")
        derecha = ("Constancias", "Recoge tu constancia", "Por validar")
        resumen = "La traducción se reserva para revisión especializada"
    else:
        izquierda = ("Hoja inicial", "Miércoles · Sala Norte", "16:00")
        derecha = ("Guion inicial", "Miércoles · Sala Norte", "Falta la hora")
        resumen = "La nueva hora debe coincidir en los dos canales"
    for i, lista in enumerate((izquierda, derecha)):
        x = 201 + i * 318
        p.box(x - 150, 24, 300, 155, fondos[i], 13)
        p.text(x, 57, lista[0], 23, colores[i], True, 273)
        p.text(x, 99, lista[1], 21, tinta, True, 270)
        p.box(x - 116, 115, 232, 48, blanco, 9)
        p.text(x, 148, lista[2], 23, colores[i], True, 217)
    _pie(p, resumen)


def _comparacion(p):
    cabeceras = ("Diseño", "Logros de 10", "Soles", "Hojas")
    for i, fila in enumerate([cabeceras, ("Río", 8, 32, 12), ("Sol", 8, 28, 10), ("Valle", 9, 35, 9)]):
        for j, t in enumerate(fila):
            x = 40 + 160 * j
            y = 25 + 54 * i
            p.box(x, y, 155, 48, tinta if i == 0 else fondos[{1: 0, 2: 1, 3: 2}[i]], 7)
            p.text(x + 77, y + 32, t, 22, blanco if i == 0 else tinta, True, 144)


def _limites(p):
    for i, (medida, cantidad, limite, t) in enumerate(
        [
            ("Lectura", 5, 5, "5 de 5"),
            ("Escucha", 4, 5, "4 de 5"),
            ("Hojas", 12, 12, "12 de 12"),
            ("Soles", 38, 40, "38 de 40"),
        ]
    ):
        y = 50 + 52 * i
        p.text(159, y + 8, medida, 22, tinta, True, 109, "end")
        p.box(184, y - 12, 329, 24, "#ecedf4", 4)
        p.box(184, y - 12, 329 * cantidad / limite, 24, colores[i], 4)
        p.text(545, y + 9, t, 22, colores[i], True, 124, "start")
        if i < 2:
            x = 184 + 329 * 4 / 5
            p.line(x, y - 17, x, y + 17, tinta, 3)
    p.text(360, 237, "La marca señala el mínimo de 4 aciertos por grupo", 17, gris, False)


def propuesta8(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in (1, 2, 4, 7, 9, 22, 40, 42):
        {
            1: _columnas,
            2: _esperas,
            4: _rutas,
            7: _pedidos,
            9: _filtro,
            22: _longitudes,
            40: _comparacion,
            42: _limites,
        }[n](p)
    elif n in (3, 19, 38):
        _barras(p, n)
    elif n in (5, 11, 18, 29):
        _puntos(p, n)
    elif n in (6, 23, 30, 34, 41):
        _cuadricula(p, n)
    elif n in (12, 39):
        _interseccion(p, n)
    elif n in (25, 27, 32):
        _formulario(p, n)
    elif n in (10, 13, 15, 24, 36):
        _contrastar(p, partes, simbolos)
    elif n in (17, 20, 26, 35, 37):
        _panel(p, partes, simbolos)
    else:
        _tres(p, partes, simbolos, n != 14)
    p.cap(ficha["diagram"]["title"])
    return p.out()
