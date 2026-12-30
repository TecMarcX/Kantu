"""Esquemas y diálogos originales para propuestas de valor, 1.º de secundaria.

Cada escena es ficticia. Los diagramas representan los datos de los ejercicios.
"""

from figures import SVG, drawicon as icono, ink as tinta, white as blanco, gray as gris, B as fondos

colores = ("#185595", "#087360", "#604099", "#a33923", "#844813")
escenas = {
    1: ("u|3 atenciones|5 preguntas|Consultas en una feria ficticia", "🔍 🔎 🧾 🗂️"),
    2: ("r|Entrada|Paisajes|Sala lateral|Un recorrido posible en el plano de práctica", "👁️ 🖼️ ↩️ 💭"),
    3: ("b|Mañana~6|Tarde~4|Pedidos por cada 10 minutos|Promedios por sesión ficticia", "🕒 ⏱️ 🛍️ 📊"),
    4: ("tiempo|2|6|1|Cuatro minutos de espera dentro de la consulta", "🚏 🗺️ 🎟️ 🕒"),
    5: ("puntos|9|4|2|Quince intentos de llegada · Caso ficticio", "🎟️ 🚪 👥 🗂️"),
    6: ("pares|11010|10110|Dos secuencias con el mismo total", "📝 👁️ 📋 🤝"),
    7: (
        "d|Equipo~Puedes omitir una pregunta o terminar.|Visitante~Me costó distinguir el día de la hora.|Entrevista simulada sobre un horario",
        "🗨️ 📝 ✋ 🔒",
    ),
    8: (
        "p|Sugiere una respuesta~¿Verdad que es más claro?|Explora el uso~¿Cómo ubicaste la hora?|Dos preguntas y evidencias distintas",
        "💬 👂 💬 🚩",
    ),
    9: (
        "t|Miró el estante|Pidió el dominó|Supo que estaba prestado|Una historia deja abierta otra pregunta",
        "🎲 👀 🎲 💬",
    ),
    10: (
        "d|Participante~Se me hizo pesado el ejercicio.|Entrevistadora~¿Qué quieres decir con «pesado»?|La aclaración puede cambiar el diseño",
        "💬 💬 🎒 📄",
    ),
    11: (
        "p|Encontrar~Vi la lista de grupos.|Interpretar~No supe quién seguía.|Cada tarea necesita su propia pregunta",
        "🎭 📢 📝 🔍",
    ),
    12: (
        "b|Ubicación~4|Horario~3|Cantidad de tarjetas agrupadas|Los códigos permiten contar también personajes",
        "🗂️ 🧾 🧩 🗂️",
    ),
    13: (
        "t|Llegar al auditorio|Buscar fotografía|Probar una referencia al patio|Diseñar para una tarea y un lugar precisos",
        "🧭 👥 🗺️ 🎯",
    ),
    14: (
        "panel|En revisión~18~23~31|Listo~04~15~26|Panel simulado de entrega de dibujos",
        "💡 🧩 🔄 🎟️",
    ),
    15: ("matriz|Panel|Tarjeta|Dos soportes y tres formas de indicar el orden", "🧩 📄 🔔 🎯"),
    16: ("turnos|8|2|8|2|8|Tres consultas y dos traslados entre aulas", "🔄 🧭 🗂️ 🏫"),
    17: (
        "p|Contexto cultural~Relatos de la zona|Condición de uso~Acceso sin internet|Dos aportes distintos de GotagantsiApp",
        "📚 🌎 📖 📶",
    ),
    18: (
        "d|Visitante de la función~Quisiera ubicar dónde pedir ayuda.|Equipo del plano~¿Qué referencia pondrías para encontrar ese lugar?|Una necesidad puede orientar el siguiente boceto",
        "🎭 🖊️ 👥 🎟️",
    ),
    19: ("plano|48 cm × 32 cm|12 cm × 8 cm|La misma forma a escala de 1 a 4", "📐 📏 🖼️ 🔍"),
    20: ("cambio|Arte|Ajedrez|Dos tarjetas intercambian sus posiciones", "🗓️ 🧩 📝 🔁"),
    21: ("pantallas|10 h|11 h|La revisión permite volver a elegir", "🖥️ 📄 🔘 🎟️"),
    22: (
        "t|Pedir un círculo|Ver la bandeja vacía|Consultar otra mesa|Una escena pendiente puede revelar otra necesidad",
        "🎞️ 🧑\u200d🎨 📦 🗺️",
    ),
    23: (
        "t|Elegir un tema|Comparar con el catálogo|Mostrar una respuesta|Ensayo manual de un servicio de consulta",
        "📻 🎙️ 📋 📻",
    ),
    24: (
        "senales|Hay lugares|Sala completa|La forma y el texto se conservan en blanco y negro",
        "🔳 🟢 🔺 📝",
    ),
    25: (
        "p|Meta de la visita~Reunirse con el grupo|Dato para observar~Primer lugar señalado|La tarea deja abierto el camino",
        "🎯 🧭 🗺️ 👁️",
    ),
    26: (
        "b|Tarjeta A~5|Tarjeta B~7|Lecturas correctas en grupos de ocho|Comparación de los dos diseños completos",
        "🔬 🅰️ 🔎 🅱️",
    ),
    27: ("orden|Pestañas|Índice|Cuatro personajes en cada orden de prueba", "🔁 🔢 🅰️ 🅱️"),
    28: ("ayuda|7|3|2|Doce consultas con tres resultados diferentes", "🧭 👁️ 💬 ✅"),
    29: (
        "preferencias|Sol~7~6|Mar~3~9|Los votos y los aciertos responden a preguntas distintas",
        "🎫 ❤️ 🎟️ 🔎",
    ),
    30: (
        "p|Explicación oral~Nombre, sala y referencia|Versión escrita~Los mismos datos de ubicación|Dos vías para encontrar una misma pieza",
        "🎧 👂 📝 👥",
    ),
    31: (
        "p|Condición acordada~Sin listas públicas de personas|Alternativa~Ficha con figura y número|Antes de votar se revisan los requisitos",
        "🔐 📋 🔒 🎫",
    ),
    32: ("carpetas|12|8|Carpetas con tapa de segundo uso dentro de una muestra de 20", "♻️ 🗂️ 🔍 📣"),
    33: (
        "b|Ligero~12|Firme~8|Costo total para ocho usos, en soles|Montos de práctica según la duración prevista",
        "💰 📆 🗂️ ♻️",
    ),
    34: ("salas|6|6|12|Dos salas con doce visitantes cada una", "👐 ⚖️ 📄 👥"),
    35: (
        "b|Carpeta~50|Mural~56|Costo completo de cada opción, en soles|Aporte simulado de S/ 60 o S/ 52",
        "🧾 💰 ➖ 📊",
    ),
    36: (
        "decision|Puente~3~2|Valle~2~3|Desempate entre las opciones admitidas con S/ 45",
        "⚖️ 🔒 🌱 💰",
    ),
}


def _simbolo(lienzo, x, y, signo, tamano):
    if not icono(lienzo, x, y, signo, tamano):
        raise ValueError(f"El símbolo {signo} no está disponible en el material local")


def _personaje(lienzo, x, y, turno, tono):
    """Miradas enfrentadas y expresiones acordes a la situación."""
    piel = (("#f5c39f", "#f0ac76"), ("#d69c76", "#a96144"), ("#98603e", "#77452e"))[tono % 3]
    cabello = ("#3d3033", "#53372f", "#2e2e39")[(tono + 1) % 3]
    lienzo.dot(x, y, 44, fondos[turno])
    lienzo.path(f"M{x-34} {y+36} q 34 -40 68 0 q -34 16 -68 0 Z", colores[turno])
    lienzo.box(x - 9, y + 8, 18, 19, piel[1], 4)
    lienzo.oval(x, y - 7, 27, 29, cabello)
    lienzo.oval(x, y - 3, 24, 25, piel[0])
    lienzo.path(f"M{x-24} {y-9} q 0 -25 24 -23 q 25 0 25 24 q -16 -1 -20 -13 q -11 13 -29 12 Z", cabello)
    if tono % 2 == 0:
        for j, h in enumerate([3, 0, 3, 0, 4]):
            lienzo.dot(x - 19 + 9.5 * j, y - 28 + h, 7.8, cabello)
    for desplazamiento in (-10, 10):
        lienzo.dot(x + desplazamiento + (2 if turno == 0 else -2), y - 1, 2.6, "#362e2b")
    curva = 2 if turno else 1
    lienzo.path(f"M{x-6} {y+10} q6 {curva} 12 0", "none", "#532820", 2)


def _conversacion(lienzo, numero, parlamentos):
    for j, linea in enumerate(parlamentos):
        nombre, frase = linea.split("~")
        x = 81 if j == 0 else 639
        centro = 394 if j == 0 else 326
        inicio = centro - 247
        y = 72 + 119 * j
        _personaje(lienzo, x, y, j, numero + j)
        fondo = fondos[j]
        lienzo.box(inicio, y - 51, 494, 102, fondo, 21)
        lienzo.path(("M151 62 L127 79 L160 83Z" if not j else "M567 177 L593 194 L565 204Z"), fondo)
        lienzo.text(inicio + 24, y - 20, nombre, 20, colores[j], True, 434, "start")
        lienzo.lines(centro, y + 14, frase, 444, 58, 22, tinta, True, 2)


def _comparacion(lienzo, numero, partes, simbolos):
    eleccion = {8: (2, 0), 11: (1, 2), 30: (0, 1)}
    pareja = eleccion.get(numero, (0, 2))
    for j, cadena in enumerate(partes):
        titulo, desc = cadena.split("~")
        x = 192 + 336 * j
        indice = (j + numero % 3) % 3
        lienzo.box(x - 156, 21, 312, 220, fondos[indice], 16)
        lienzo.dot(x, 76, 41, blanco)
        _simbolo(lienzo, x, 76, simbolos[pareja[j]], 59)
        if numero == 17 and j == 1:
            lienzo.line(x - 30, 106, x + 30, 46, blanco, 9)
            lienzo.line(x - 30, 106, x + 30, 46, colores[3], 5)
        lienzo.text(x, 150, titulo, 24, colores[indice], True, 288)
        lienzo.lines(x, 194, desc, 277, 76, 22, tinta, False, 3)


def _secuencia(lienzo, numero, pasos, simbolos):
    if max(map(len, pasos)) > 24:
        for j, (paso, dibujo) in enumerate(zip(pasos, simbolos)):
            y = 56 + j * 76
            if j < 2:
                lienzo.line(66, y, 66, y + 76, "#bacfdb", 5)
            lienzo.box(106, y - 32, 573, 64, fondos[j], 11)
            lienzo.dot(66, y, 22, colores[j])
            lienzo.text(66, y + 7, j + 1, 22, blanco)
            _simbolo(lienzo, 144, y, dibujo, 44)
            lienzo.text(185, y + 8, paso, 23, tinta, True, 473, "start")
    else:
        for j, (paso, dibujo) in enumerate(zip(pasos, simbolos)):
            x = 137 + j * 223
            lienzo.dot(x, 83, 53, fondos[j])
            if numero == 9 and j == 1:
                # Ficha de dominó con tres y cuatro puntos.
                lienzo.box(x - 20, 45, 40, 76, blanco, 6, tinta, 3)
                lienzo.line(x - 18, 83, x + 18, 83, tinta, 2)
                for desplazamiento, altura in (
                    (-9, 55),
                    (0, 64),
                    (9, 73),
                    (-9, 93),
                    (9, 93),
                    (-9, 111),
                    (9, 111),
                ):
                    lienzo.dot(x + desplazamiento, altura, 3.5, tinta)
            else:
                _simbolo(lienzo, x, 82, dibujo, 68)
            if j:
                lienzo.arrow(x - 153, 84, x - 70, 84, gris, 4)
            lienzo.lines(x, 188, paso, 196, 91, 23, colores[j], True, 3)


def _barras(lienzo, numero, datos):
    titulo = datos[-1]
    pares = [(rotulo, int(valor)) for rotulo, valor in (item.split("~") for item in datos[:2])]
    tope = {3: 6, 12: 4, 26: 8, 33: 12, 35: 60}[numero]
    intervalo = {3: 1, 12: 1, 26: 1, 33: 2, 35: 10}[numero]
    escala = 405 / tope
    lienzo.text(360, 42, titulo, 23)
    for valor in range(0, tope + 1, intervalo):
        x = 199 + escala * valor
        lienzo.line(x, 63, x, 199, gris if not valor else "#cfdee7", 2)
        lienzo.text(x, 229, valor, 19, gris)
    for j, (nombre, valor) in enumerate(pares):
        y = 97 + 68 * j
        lienzo.text(179, y + 8, nombre, 22, colores[j], True, 149, "end")
        lienzo.box(199, y - 20, escala * valor, 40, colores[j], 1)
        lienzo.text(229 + escala * valor, y + 8, valor, 22, colores[j])


def _etiqueta(lienzo, x, y, ancho, rotulo, indice=0, alto=56):
    lienzo.box(x - ancho / 2, y - alto / 2, ancho, alto, fondos[indice], 10)
    lienzo.text(x, y + 7, rotulo, 23, colores[indice], True, ancho - 16)


def _conteos(lienzo, tipo, datos):
    if tipo == "u":
        for n, asuntos in enumerate((("Hora", "Lugar"), ("Hora",), ("Materiales", "Hora"))):
            x = 148 + n * 212
            lienzo.box(x - 98, 25, 196, 154, fondos[n], 16)
            lienzo.text(x, 56, "Visita " + str(n + 1), 23, colores[n])
            for k, asunto in enumerate(asuntos):
                y = 89 + k * 49
                lienzo.box(x - 76, y - 18, 152, 36, blanco, 12)
                lienzo.text(x, y + 7, asunto, 21, tinta)
        for n, resumen in enumerate(datos):
            lienzo.text(213 + n * 294, 224, resumen, 26, colores[n])
    elif tipo == "r":
        for k, (x, y) in enumerate([(177, 132), (542, 60), (542, 202)]):
            _etiqueta(lienzo, x, y, 208, datos[k], k, 91)
        for k, (x1, y1, x2, y2) in enumerate(
            [(276, 92, 437, 43), (438, 91, 286, 130), (284, 170, 438, 208)]
        ):
            lienzo.arrow(x1, y1, x2, y2, colores[k], 4)
            lienzo.dot(360, (y1 + y2) / 2, 19, colores[k])
            lienzo.text(360, (y1 + y2) / 2 + 7, k + 1, 21, blanco)
    elif tipo == "tiempo":
        # Celdas de un minuto. La espera se agrupa solo para ilustrar su duración.
        x = 55
        for k, (nombre, valor) in enumerate(zip(("Elegir", "Consultar", "Confirmar"), datos)):
            ancho = int(valor) * 68
            lienzo.text(x + ancho / 2, 55, nombre, 23, colores[k], True, max(103, ancho - 3))
            lienzo.line(x + 3, 68, x + ancho - 5, 68, colores[k], 3)
            for j in range(int(valor)):
                espera = k == 1 and j in (1, 2, 3, 4)
                lienzo.box(x + j * 68, 84, 63, 71, colores[4] if espera else fondos[k], 5)
                lienzo.text(x + j * 68 + 31.5, 129, "1", 26, blanco if espera else colores[k])
            x += ancho
        lienzo.text(186, 211, "Una casilla = 1 minuto", 22, tinta)
        lienzo.box(375, 186, 38, 36, colores[4], 5)
        lienzo.text(534, 211, "Espera acumulada", 22, colores[4])
    elif tipo in ("puntos", "ayuda"):
        nombres = (
            ("A tiempo", "Tarde", "Retiro")
            if tipo == "puntos"
            else ("Sin ayuda", "Con ayuda", "Sin completar")
        )
        for k, (nombre, valor) in enumerate(zip(nombres, datos)):
            y = 59 + k * 72
            lienzo.text(191, y + 7, nombre, 23, colores[k], True, 150, "end")
            for j in range(int(valor)):
                x = 235 + j * 43
                lienzo.dot(x, y, 16, fondos[k], colores[k], 2)
                lienzo.text(x, y + 6, j + 1, 18, colores[k])
            lienzo.text(643, y + 8, valor, 25, colores[k])
    elif tipo == "pares":
        lienzo.text(127, 55, "Ficha", 23, tinta)
        for k, nombre in enumerate(("Registro A", "Registro B")):
            lienzo.text(127, 119 + 71 * k, nombre, 23, colores[k])
        for j, (a, b) in enumerate(zip(*datos)):
            x = 253 + j * 94
            lienzo.text(x, 55, j + 1, 23, tinta)
            borde = colores[1] if a == b else colores[3]
            lienzo.box(x - 40, 72, 80, 154, blanco, 12, borde, 3)
            for k, valor in enumerate((a, b)):
                _etiqueta(lienzo, x, 113 + k * 71, 68, "Sí" if valor == "1" else "No", k)


def _prototipos(lienzo, tipo, datos):
    if tipo == "panel":
        for j, grupo in enumerate(datos):
            nombre, *codigos = grupo.split("~")
            x = 193 + j * 334
            lienzo.box(x - 151, 30, 302, 202, fondos[j], 13)
            lienzo.text(x, 83, nombre, 27, colores[j])
            for i, codigo in enumerate(codigos):
                centro = x - 92 + i * 92
                lienzo.box(centro - 38, 107, 76, 85, blanco, 10)
                lienzo.text(centro, 159, codigo, 28, colores[j])
    elif tipo == "matriz":
        for j, nombre in enumerate(("Flecha", "Número", "Nombre")):
            x = 271 + j * 161
            lienzo.text(x, 50, nombre, 23, colores[j])
            for i, soporte in enumerate(datos):
                y = 106 + 88 * i
                if not j:
                    lienzo.text(108, y + 7, soporte, 23, tinta)
                lienzo.box(x - 72, y - 37, 144, 74, fondos[j], 8)
                lienzo.box(
                    x - 58 + i * 13, y - 26 + i * 4, 116 - i * 26, 52 - i * 8, blanco, 6, colores[j], 2
                )
                if not j:
                    lienzo.arrow(x - 24, y, x + 23, y, colores[j], 4)
                else:
                    lienzo.text(x, y + 7, ("2" if j == 1 else "Rimas"), 22, colores[j], True, 84)
    elif tipo == "turnos":
        x = 52
        lienzo.text(360, 52, "Duración en minutos", 25)
        for k, valor in enumerate(datos):
            ancho = int(valor) * 22
            lienzo.box(x, 75, ancho - 3, 86, colores[1 if k % 2 else 0], 4)
            lienzo.text(x + ancho / 2 - 2, 127, valor, 25, blanco)
            if k % 2 == 0:
                lienzo.text(x + ancho / 2, 199, ("Aula A", "Aula B", "Aula C")[k // 2], 23, tinta)
            x += ancho
        lienzo.text(360, 232, "Los dos tramos breves corresponden a los traslados.", 18, colores[1])
    elif tipo == "plano":
        # Anchos y altos proporcionales a la escala. Una cuarta parte del alto se destina al título.
        for j, (x, escala) in enumerate(((237, 1), (577, 0.25))):
            ancho = 270 * escala
            alto = 180 * escala
            lienzo.box(x - ancho / 2, 115 - alto / 2, ancho, alto, fondos[0], 0, colores[0], 2)
            lienzo.box(x - ancho / 2, 115 - alto / 2, ancho, alto / 4, colores[0], 0)
            if j == 0:
                lienzo.text(x, 56, "Título", 24, blanco)
                lienzo.text(x, 145, "Croquis y avisos", 23, colores[0])
            else:
                lienzo.text(x, 66, "Boceto", 23, colores[0])
            lienzo.text(x, 235, datos[j], 23)
        lienzo.arrow(401, 114, 508, 114, colores[1], 4)
        lienzo.text(451, 97, "÷ 4", 25, colores[1])
    elif tipo == "cambio":
        for j, nombre in enumerate(("Patio · 9 h", "Sala · 10 h")):
            y = 111 + j * 86
            lienzo.text(130, y + 7, nombre, 23, tinta, True, 174)
            for k, etiqueta in enumerate(("Antes", "Después")):
                x = 305 + k * 261
                if not j:
                    lienzo.text(x, 49, etiqueta, 23, tinta)
                _etiqueta(lienzo, x, y, 167, datos[k ^ j], k ^ j)
            lienzo.arrow(398, y, 473, 308 - y, colores[j], 4)
    elif tipo == "pantallas":
        for k, titulo in enumerate(("Elegir", "Revisar", "Confirmado")):
            x = 138 + k * 222
            lienzo.box(x - 94, 34, 188, 188, blanco, 15, colores[k], 3)
            lienzo.text(x, 72, titulo, 24, colores[k])
            if k == 0:
                lienzo.arrow(x + 97, 101, x + 122, 101, tinta, 3)
            if k == 1:
                lienzo.arrow(x + 97, 185, x + 122, 185, tinta, 3)
        for j, valor in enumerate(datos):
            _etiqueta(lienzo, 138, 117 + j * 64, 145, valor, 0, 44)
        lienzo.text(360, 109, datos[1], 24)
        for j, texto in enumerate(("Cambiar hora", "Confirmar turno")):
            _etiqueta(lienzo, 360, 141 + 45 * j, 163, texto, 1, 37)
        lienzo.arrow(266, 142, 234, 142, colores[1], 3)
        lienzo.text(582, 134, datos[1], 34, colores[2])
        lienzo.path("M560 173 l14 13 27 -29", "none", colores[2], 6)
    elif tipo == "senales":
        for j, frase in enumerate(datos):
            x = 193 + j * 334
            lienzo.box(x - 146, 29, 292, 201, blanco, 12, "#292929", 4)
            if j:
                lienzo.path(f"M{x} 54 l-51 87 h102 Z", "#191919")
            else:
                lienzo.dot(x, 99, 45, "#191919")
            lienzo.text(x, 196, frase, 27, "#191919")


def _elecciones(lienzo, tipo, datos):
    if tipo == "orden":
        for j, nombre in enumerate(("Grupo 1", "Grupo 2")):
            y = 81 + 104 * j
            lienzo.text(120, y - 19, nombre, 23, tinta)
            for k in range(4):
                lienzo.dot(72 + 32 * k, y + 17, 12, colores[j])
            for k in range(2):
                x = 303 + k * 273
                _etiqueta(lienzo, x, y, 177, datos[j ^ k], j ^ k, 65)
            lienzo.arrow(407, y, 471, y, tinta, 4)
    elif tipo == "preferencias":
        for j, titulo in enumerate(("Votos", "Aciertos")):
            lienzo.box(199 + j * 193, 30, 26, 24, colores[j], 4)
            lienzo.text(283 + j * 203, 50, titulo, 22, colores[j])
        for j, grupo in enumerate(datos):
            nombre, *valores = grupo.split("~")
            y = 91 + 83 * j
            lienzo.text(97, y + 24, nombre, 25, tinta)
            for k, valor in enumerate(valores):
                for h in range(10):
                    lienzo.box(
                        170 + 45 * h,
                        y + 32 * k - 13,
                        39,
                        25,
                        colores[k] if h < int(valor) else "#e3ebef",
                        2,
                    )
                lienzo.text(652, y + 32 * k + 7, valor, 21, colores[k])
    elif tipo == "carpetas":
        con_tapa, total = int(datos[0]), sum(map(int, datos))
        for k in range(total):
            x = 58 + 61 * (k % 10)
            y = 35 + 66 * (k // 10)
            relleno = colores[1] if k < con_tapa else "#eeeeee"
            lienzo.path(f"M{x} {y} h20 l8 8 h20 v39 h-48 Z", relleno, gris, 1.5)
            lienzo.text(x + 24, y + 33, k + 1, 17, blanco if k < con_tapa else tinta)
        for k, rotulo in enumerate(
            (datos[0] + " con tapa reutilizada", datos[1] + " sin tapa reutilizada")
        ):
            _etiqueta(lienzo, 190 + 338 * k, 199, 309, rotulo, 1 if not k else 0)
    elif tipo == "salas":
        for j, sala in enumerate(("Río", "Bosque")):
            y = 66 + 78 * j
            lienzo.text(107, y + 7, sala, 24, tinta)
            cantidad = int(datos[2] if j else datos[0])
            for k in range(int(datos[2])):
                if k < cantidad:
                    lienzo.box(190 + 40 * k, y - 15, 28, 30, colores[0], 4)
                else:
                    lienzo.dot(204 + 40 * k, y, 15, colores[1])
        lienzo.box(65, 197, 27, 30, colores[0], 5)
        lienzo.text(225, 220, "Guía individual", 23, colores[0])
        lienzo.dot(403, 212, 15, colores[1])
        lienzo.text(544, 220, "Consulta común", 23, colores[1])
    elif tipo == "decision":
        for k, nombre in enumerate(("Acceso", "Papel", "Puntos")):
            lienzo.text(273 + 155 * k, 54, nombre, 23, colores[k])
        for j, grupo in enumerate(datos):
            nombre, acceso, papel = grupo.split("~")
            y = 106 + 87 * j
            lienzo.text(112, y + 8, nombre, 25, tinta)
            for k, valor in enumerate((acceso, papel, int(acceso) + int(papel))):
                _etiqueta(lienzo, 273 + 155 * k, y, 91, valor, k, 67)
            lienzo.text(349, y + 8, "+", 28)
            lienzo.text(505, y + 8, "=", 28)
    else:
        raise ValueError("Tipo de esquema sin definir")


def propuesta7(clave):
    """Dibuja el caso de Educación para el Trabajo solicitado por su número de ficha."""
    numero = int(clave)
    contenido, simbolos = escenas[numero]
    tipo, *datos, pie = contenido.split("|")
    lienzo = SVG((numero - 1) // 6 % 5)
    lienzo.box(18, 10, 684, 241, blanco, 16)
    iconos = simbolos.split()[1:]
    if tipo == "d":
        _conversacion(lienzo, numero, datos)
    elif tipo == "p":
        _comparacion(lienzo, numero, datos, iconos)
    elif tipo == "t":
        _secuencia(lienzo, numero, datos, iconos)
    elif tipo == "b":
        _barras(lienzo, numero, datos)
    elif tipo in ("u", "r", "tiempo", "puntos", "ayuda", "pares"):
        _conteos(lienzo, tipo, datos)
    elif tipo in ("panel", "matriz", "turnos", "plano", "cambio", "pantallas", "senales"):
        _prototipos(lienzo, tipo, datos)
    else:
        _elecciones(lienzo, tipo, datos)
    lienzo.cap(pie)
    return lienzo.out()
