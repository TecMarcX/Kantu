"""Educación para el Trabajo de cuarto de secundaria.

Gráficos de propuestas y comparaciones simuladas. Los datos originales de
las instituciones peruanas llevan su propia atribución en las fichas.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10etc.json"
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


def _recuentos(p, n):
    grupos, aclaracion = {
        5: (
            [("Llegan a la lista", 9, 12), ("Eligen en lista", 9, 9)],
            "La base cambia del inicio a la elección en la lista.",
        ),
        16: (
            [("Mesa A", 3, 4), ("Mesa B", 3, 12)],
            "Dificultad en la lectura de etiquetas · 75 % y 25 %",
        ),
        18: (
            [("Envasado", 8, 8), ("Origen del fruto", 3, 8)],
            "Lugar señalado en la etiqueta · Cada casilla es una etiqueta.",
        ),
        42: (
            [("Por título", 8, 8), ("Por descripción", 1, 4)],
            "Aciertos en cada tipo de búsqueda · Total de 9 sobre 12",
        ),
        43: (
            [("Reconocen", 5, 5), ("Ubican", 3, 5)],
            "Reconocer el símbolo es solo una parte de la tarea.",
        ),
        48: (
            [("Guía inicial", 8, 8), ("Guía nueva", 5, 8)],
            "Tareas en las que se revisan las condiciones al elegir",
        ),
        56: (
            [("Regla inicial", 4, 8), ("Regla ajustada", 1, 8)],
            "Pares de casos que reciben un orden diferente",
        ),
    }[n]
    paso = 391 / max(total for _, cuenta, total in grupos)
    for i, (rotulo, cuenta, total) in enumerate(grupos):
        y = 65 + 73 * i
        p.text(189, y + 7, rotulo, 21, tinta, True, 158, "end")
        for j in range(total):
            p.box(207 + j * paso, y - 19, paso - 3, 38, colores[i] if j < cuenta else "#e5e9ef", 2)
        p.text(646, y + 7, f"{cuenta}/{total}", 21, colores[i], True, 70)
    _pie(p, aclaracion)


def _barras(p, n):
    grupos, nota = {
        2: (
            [("En taller", 12), ("En puesto", 8), ("Lectura correcta", 6)],
            "Ancho de la tela · Seguimiento de doce fichas",
        ),
        3: (
            [
                ("Falta de interés", 50.5),
                ("Falta de tiempo", 24.6),
                ("Falta de información oportuna", 3.8),
            ],
            "Selección de motivos · Ministerio de Cultura, Perú, 2024",
        ),
        11: (
            [("Espacio", 8), ("Lectura", 5), ("Ya tenían el dato", 3), ("Otros", 2)],
            "Motivo para no guardar la tarjeta · Dieciocho respuestas",
        ),
        22: (
            [("Inician", 30), ("Terminan", 24), ("Responden", 20)],
            "Experiencias sin consulta de salida · 6 + 4 = 10",
        ),
        33: (
            [("Entrada", 24), ("Tarjeta", 21), ("Salida", 18)],
            "Ancho en centímetros · ¿Pasa por ambas aberturas?",
        ),
        40: (
            [("Primera ronda", 10), ("Regresan", 8), ("Sin demostración", 6)],
            "Seis de ocho al regresar · Seis de diez del grupo inicial",
        ),
        45: (
            [("Con código", 6), ("Sin código", 5), ("Código parcial", 0)],
            "Logros al buscar · 6, 6 y 4 intentos, respectivamente",
        ),
        52: (
            [("Anterior", 500), ("Sin refuerzo", 400), ("Con refuerzo", 440)],
            "Gramos de papel para diez paquetes en cada escenario",
        ),
        53: (
            [("Obligatoria", 120), ("Lista y extras", 38.8)],
            "Megabytes en diez consultas · Tres abren la galería opcional",
        ),
        58: (
            [("Entregados", 40), ("Retornados", 30), ("Reutilizados", 24)],
            "Estuches · 10 sin retorno y 6 sin otro uso tras volver",
        ),
    }[n]
    escala = 345 / (60 if n == 3 else max(v for _, v in grupos))
    for i, (texto, v) in enumerate(grupos):
        y = 27 + (i + 0.5) * 152 / len(grupos)
        p.lines(128, y, texto, 199, 48, 21, tinta, True, 2)
        if v:
            p.box(241, y - 11, v * escala, 22, colores[i], 2)
        else:
            p.line(241, y - 10, 241, y + 10, gris, 3)
        etiqueta = str(v).replace(".", ",") + (" %" if n == 3 else "")
        p.text(244 + v * escala + 9, y + 7, etiqueta, 21, colores[i], True, 80, "start")
    _pie(p, nota)


def _composicion(p, n):
    casos, nota = {
        13: (
            [("Coinciden", 7), ("Sin contexto", 2), ("Cruce de reglas", 1)],
            "Diez comentarios clasificados con el mismo glosario",
        ),
        24: (
            [("Llegan a destino", 3), ("Aún se detienen", 2)],
            "Cinco recorridos antes detenidos · Nueva versión",
        ),
        26: (
            [("Uso actual", 7), ("Condicionado", 9), ("Solo agrado", 8)],
            "Cada recuadro representa una de las 24 tarjetas.",
        ),
        34: (
            [("Solo recibidas", 3), ("En revisión", 2), ("Disponibles", 2)],
            "Las siete solicitudes se cuentan por su estado al cierre.",
        ),
        38: (
            [("Ruta directa", 7), ("Se recuperan", 4), ("Sin resolver", 1)],
            "Primer paso acertado en 7 de 12 · Llegan al final 11 de 12",
        ),
        51: (
            [("Solo el asa", 7), ("Cubierta", 3), ("Otros", 2)],
            "Doce casos simulados de bolsos retirados del uso",
        ),
    }[n]
    cantidad = sum(valor for _, valor in casos)
    ancho = 614 / cantidad
    x = 53
    for i, (caso, valor) in enumerate(casos):
        for _ in range(valor):
            p.box(x + 2, 42, ancho - 4, 43, colores[i], 4)
            x += ancho
        tramo = 640 / len(casos)
        centro = 40 + (i + 0.5) * tramo
        p.text(centro, 129, valor, 36, colores[i], True, 140)
        p.text(centro, 167, caso, 21, colores[i], True, tramo - 18)
    _pie(p, nota)


def _rejilla(p, n, ficha):
    rotulos, nota, destacar = {
        14: (
            ["Consulta", "Campo vacío", "Dato completo"],
            "Cruce de dos registros por pedido · 8 pedidos en total",
            (1, 1),
        ),
        20: (
            ["Mesa", "Sencillos", "Complejos", "Total"],
            "Comparar dentro de cada clase de tarea antes de juntar.",
            None,
        ),
        37: (
            ["Perfil", "Buscar", "Versión", "Condiciones"],
            "Queda una tarea pendiente para el perfil nuevo.",
            (1, 2),
        ),
        41: (
            ["Aviso", "Contraste", "Interpretan la fecha"],
            "El contraste y la claridad del mensaje se evalúan por separado.",
            None,
        ),
        46: (
            ["Divisiones", "Rótulo inicial", "Rótulo grande"],
            "Ocho intentos por versión · Los cambios se afectan entre sí.",
            (2, 2),
        ),
        54: (
            ["Alternativa", "Atiende de 20", "Hojas", "Teléfono"],
            "Sin teléfono · Al menos 18 atenciones y hasta 25 hojas",
            (3, 0),
        ),
        59: (
            ["Marca ficticia", "Café", "Cacao"],
            "Dos marcas mixtas y dos de un producto · Seis combinaciones",
            None,
        ),
        60: (
            ["Formato", "Aciertos de 10", "Hojas", "Teléfono"],
            "Requisitos · Sin teléfono, al menos 9 aciertos y hasta 30 hojas",
            (3, 0),
        ),
    }[n]
    if n == 59:
        filas = [["A", "Sí", "Sí"], ["B", "Sí", "Sí"], ["C", "Sí", "—"], ["D", "—", "Sí"]]
    else:
        filas = ficha["table"]["rows"]
    paso = 644 / len(rotulos)
    alto = 159 / (len(filas) + 1)
    for i, fila in enumerate([rotulos] + filas):
        for j, valor in enumerate(fila):
            marcado = (i, j) == destacar
            fondo = (
                azul if not i else verde if marcado and n in (54, 60) else rojo if marcado else fondos[j]
            )
            x = 38 + j * paso
            y = 23 + i * alto
            p.box(x + 1, y, paso - 2, alto - 2, fondo, 5)
            p.text(
                x + paso / 2,
                y + alto / 2 + 6,
                valor,
                20,
                blanco if not i or marcado else tinta,
                True,
                paso - 14,
            )
    _pie(p, nota)


def _franjas(p, n):
    segmentos, marcas, tope, nota = {
        21: (
            [("Espera previa", 0, 8), ("Desde el pedido", 8, 11)],
            [(0, "10 h 02"), (8, "10 h 10"), (11, "10 h 13")],
            11,
            "Transcurren ocho minutos antes de solicitar apoyo.",
        ),
        28: (
            [("4 fichas", 0, 2), ("3 fichas", 1, 3)],
            [(0, "9 h"), (1, "9 h 30"), (2, "10 h"), (3, "10 h 30")],
            3,
            "Entre las 9 h 30 y las 10 h se necesitan siete fichas.",
        ),
        31: (
            [("Hasta el encuentro", 0, 9), ("Hasta recibir", 9, 14)],
            [(0, "3 de marzo"), (9, "12 de marzo"), (14, "17 de marzo")],
            14,
            "Solicitud, encuentro y recepción prevista · 14 días en total",
        ),
    }[n]
    paso = 538 / tope
    for valor, rotulo in marcas:
        x = 91 + valor * paso
        p.line(x, 45, x, 135, gris, 2)
        p.text(x, 166, rotulo, 19, tinta, True, 119)
    for i, (rotulo, inicio, fin) in enumerate(segmentos):
        x = 91 + inicio * paso
        ancho = paso * (fin - inicio)
        p.box(x, 36 + 53 * i, ancho, 44, colores[i], 8)
        p.text(x + ancho / 2, 65 + 53 * i, rotulo, 21, blanco, True, ancho - 12)
    _pie(p, nota)


def _lineas(p, n):
    grupos, marcas, nota = {
        23: (
            [("Busca nombres", [4, 8]), ("Lee símbolos", [6, 7])],
            ["Inicial", "Nueva"],
            "Aciertos de diez intentos por tarea y por ronda",
        ),
        47: (
            [("Reconoce título", [4, 6, 8]), ("Elige horario", [2, 2, 2])],
            ["Inicial", "Intermedia", "Reciente"],
            "Aciertos de ocho intentos por tarea y por versión",
        ),
    }[n]
    for i, (nombre, valores) in enumerate(grupos):
        p.box(51, 68 + i * 46, 23, 23, colores[i], 3)
        p.text(86, 87 + i * 46, nombre, 21, tinta, True, 169, "start")
        for j, v in enumerate(valores):
            x = 317 + 267 * j / (len(valores) - 1)
            y = 165 - v * (14 if n == 47 else 15)
            if j:
                p.line(
                    x - 267 / (len(valores) - 1),
                    165 - valores[j - 1] * (14 if n == 47 else 15),
                    x,
                    y,
                    colores[i],
                    4,
                )
            p.dot(x, y, 7, colores[i])
            desplazar = -11 if (n == 47 and i == 0) or (n == 23 and j != i) else 24
            p.text(x, y + desplazar, v, 20, colores[i])
            if not i:
                p.text(x, 179, marcas[j], 18, tinta, True, 127)
    _pie(p, nota)


def _menu(p):
    for i, nombre in enumerate(("Inicio", "Colecciones", "Ayuda")):
        x = 47 + i * 214
        p.box(x, 26, 198, 58, azul if i == 1 else fondos[0], 13)
        p.text(x + 99, 62, nombre, 23, blanco if i == 1 else tinta, True, 179)
    p.box(260, 111, 200, 60, verde, 10)
    p.text(360, 149, "Relatos", 23, blanco, True, 175)
    p.path("M271 54 H208 V140 H245", "none", azul, 4)
    p.arrow(219, 140, 257, 140, azul, 4)
    p.text(116, 146, "Abrir", 22, azul, True, 140)
    p.path("M460 140 H512 V54 H477", "none", verde, 4)
    p.arrow(499, 54, 462, 54, verde, 4)
    p.text(595, 146, "Cerrar", 22, verde, True, 145)
    _pie(p, "Al cerrar, el foco vuelve al control que abrió el menú.")


def propuesta10(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in (5, 16, 18, 42, 43, 48, 56):
        _recuentos(p, n)
    elif n in (2, 3, 11, 22, 33, 40, 45, 52, 53, 58):
        _barras(p, n)
    elif n in (13, 24, 26, 34, 38, 51):
        _composicion(p, n)
    elif n in (14, 20, 37, 41, 46, 54, 59, 60):
        _rejilla(p, n, ficha)
    elif n in (21, 28, 31):
        _franjas(p, n)
    elif n in (23, 47):
        _lineas(p, n)
    elif n == 35:
        _menu(p)
    elif n in (1, 6, 10, 15, 17, 19, 27, 29, 39, 57):
        _contrastar(p, partes, simbolos)
    elif n in (7, 30, 32, 36, 49, 50, 55):
        _panel(p, partes, simbolos)
    else:
        _tres(p, partes, simbolos, True)
    p.cap(ficha["diagram"]["title"])
    return p.out()
