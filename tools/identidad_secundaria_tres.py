"""Desarrollo Personal de tercero. Escenas escolares y comparación de datos.

Las diferencias entre porcentajes se expresan en puntos porcentuales.
Los dos gráficos con datos nacionales distinguen sus fuentes de las situaciones ficticias.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09dpi.json"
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
            "Milagros",
            "Antes escuchaba a mi tía en el mercado.",
            "Milagros",
            "Hoy preparo entrevistas para el periódico.",
            "Una práctica familiar puede adquirir otro sentido.",
        ),
        3: (
            "Joel",
            "Medí bien. Todavía me cuesta el trazado final.",
            "Docente",
            "Revisemos en qué punto cambia la línea.",
            "Evaluar una tarea sin descalificar a la persona.",
        ),
        5: (
            "Estudiante",
            "Quiero presentar mi idea en lengua de señas.",
            "Comisión",
            "Acordemos el apoyo para tu presentación.",
            "Un acceso diferente y el mismo reto de explicar.",
        ),
        6: (
            "Bruno",
            "Yo prepararé la agenda. ¿La revisamos?",
            "Docente",
            "Sí. Yo me encargo de los permisos.",
            "Decisiones propias y protección adulta.",
        ),
        11: (
            "Mariela",
            "Estoy faltando a clases y duermo menos.",
            "Tutora",
            "Busquemos un apoyo adulto para el cuidado.",
            "Revisar el acuerdo cuando cambian los efectos.",
        ),
        19: (
            "Fabiana",
            "Dije que me daba igual. Sentía vergüenza.",
            "Amiga",
            "¿Quieres que conversemos en privado?",
            "Escuchar antes de atribuir intenciones.",
        ),
        20: (
            "Isabel",
            "Déjenme terminar de explicar los montos.",
            "Equipo",
            "De acuerdo. Luego revisamos la cifra.",
            "Un pedido claro mantiene abierta la revisión.",
        ),
        23: (
            "Diego",
            "Lo siento. Te contesté con brusquedad.",
            "Diego",
            "¿Podemos retomar la pregunta?",
            "Reconocer el efecto y reparar el trato.",
        ),
        32: (
            "Compañera",
            "Los gustos no revelan la orientación sexual.",
            "Equipo",
            "Repartamos las tareas por interés.",
            "Frenar la exclusión y proteger la privacidad.",
        ),
        37: (
            "Estudiante",
            "Puedo actuar. No quiero que me graben.",
            "Docente",
            "Acordemos una presentación sin grabación.",
            "Aceptar una actividad no autoriza todas las demás.",
        ),
        38: (
            "Participante",
            "Prefiero detener el ensayo un momento.",
            "Compañero",
            "Está bien. Podemos cambiar el paso.",
            "Detenerse ante la duda sin insistir.",
        ),
        39: (
            "Darío",
            "Me importas y hoy necesito descansar.",
            "Darío",
            "Mañana puedo acompañarte a tutoría.",
            "Cuidar incluye respetar los límites de ambos.",
        ),
        40: (
            "Marcela",
            "¿Te gustaría ir a la actividad del colegio?",
            "Marcela",
            "Puedes pensarlo y también decir que no.",
            "Una invitación no define una relación.",
        ),
        41: (
            "Autora",
            "Gracias por corregir el crédito.",
            "Autora",
            "Prefiero trabajar en otro equipo esta vez.",
            "Reparar no obliga a retomar la cercanía.",
        ),
        42: (
            "Samuel",
            "Quiero decidir si acepto la plaza.",
            "Pareja",
            "Voy a aclarar que respondí sin consultarte.",
            "El apoyo respeta las decisiones de cada persona.",
        ),
        49: (
            "Estudiante",
            "¿Qué se mantiene en reserva en la consulta?",
            "Profesional",
            "Te explicaré la privacidad y sus límites.",
            "La orientación debe ser clara y respetuosa.",
        ),
        53: (
            "Amistad",
            "Te creo. No es tu culpa.",
            "Amistad",
            "Busquemos ayuda segura ahora.",
            "Protección y atención de salud sin demora.",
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


def _recuentos(p, n):
    # Una casilla por persona o sección. Cada fila empieza en cero.
    grupos, aclaracion = {
        4: (
            [("Primera guía", 4, 10), ("Nueva guía", 9, 10)],
            "Secciones ubicadas de 10 · Caso ficticio",
        ),
        10: (
            [("Opinaron", 3, 24), ("Sin opinión expresa", 21, 24)],
            "El silencio de 21 personas no indica aprobación.",
        ),
        25: ([("Alumnas", 3, 12), ("Alumnos", 3, 6)], "Vocería por grupo · 25 % y 50 % de postulantes"),
        30: (
            [("Delegadas", 4, 8), ("Delegados", 4, 8)],
            "Tener presencia y poder influir son cosas distintas.",
        ),
        31: (
            [("Técnica por varones", 6, 6), ("Cuidado por mujeres", 3, 6)],
            "Escenas del guion ficticio · No son grupos excluyentes",
        ),
        54: ([("Antes", 18, 30), ("Después", 24, 30)], "Respuestas seguras de 30 · Simulación escolar"),
    }[n]
    paso = 391 / max(total for _, cuenta, total in grupos)
    for i, (rotulo, cuenta, total) in enumerate(grupos):
        y = 65 + 73 * i
        p.text(189, y + 7, rotulo, 21, tinta, True, 158, "end")
        for j in range(total):
            p.box(207 + j * paso, y - 19, paso - 3, 38, colores[i] if j < cuenta else "#e5e9ef", 2)
        p.text(646, y + 7, f"{cuenta}/{total}", 21, colores[i], True, 70)
    _pie(p, aclaracion)


def _porcentajes(p, n):
    titulo, valores, tope = {
        26: (
            "INEI · Mujeres a cargo de unidades agropecuarias",
            [("2015", 29.4), ("2024", 31.5), ("2025", 31.2)],
            40,
        ),
        29: (
            "INEI · Sin ingresos propios en 2025 desde los 14 años",
            [("Mujeres", 26.6), ("Hombres", 11.7)],
            30,
        ),
    }[n]
    ancho = 413
    for j in range(0, tope + 1, 10):
        x = 152 + j * ancho / tope
        p.line(x, 28, x, 149, "#c8d3d9", 2)
        p.text(x, 174, str(j) + " %", 17, gris)
    for j, (rotulo, valor) in enumerate(valores):
        y = (48 + 41 * j) if n == 26 else (61 + 62 * j)
        color = azul if n == 26 else colores[j]
        p.text(136, y + 6, rotulo, 21, tinta, True, 103, "end")
        p.box(152, y - 14, valor * ancho / tope, 28, color, 1)
        p.text(
            162 + valor * ancho / tope,
            y + 6,
            str(valor).replace(".", ",") + " %",
            19,
            color,
            True,
            82,
            "start",
        )
    _pie(p, titulo)


def _aviso(p):
    p.text(105, 54, "Origen", 23, tinta)
    p.text(438, 54, "Reenvíos", 23, tinta)
    p.line(130, 106, 217, 106, gris, 4)
    p.dot(106, 106, 35, fondos[0])
    _simbolo(p, 106, 106, "📨", 46)
    for i in range(5):
        x = 250 + i * 93
        p.line(217, 106, x, 106, gris, 4)
    for i in range(5):
        x = 250 + i * 93
        p.dot(x, 106, 32, fondos[1], verde, 1)
        _simbolo(p, x, 106, "✉️", 40)
    p.text(105, 167, "Un aviso", 20, azul)
    p.text(438, 167, "Cinco copias del mismo mensaje", 20, verde)
    _pie(p, "Aumenta la circulación, no el número de fuentes.")


def _horario(p):
    p.line(130, 111, 590, 111, tinta, 5)
    for i, (hora, hito) in enumerate(
        [("4 de la tarde", "Sale la movilidad"), ("5 de la tarde", "Cierra el taller")]
    ):
        x = 130 + i * 460
        p.dot(x, 111, 14, colores[i])
        p.text(x, 73, hora, 24, colores[i], True, 185)
        p.text(x, 156, hito, 20, tinta, True, 191)
    p.box(250, 85, 220, 51, fondos[2], 13)
    p.text(360, 118, "60 minutos", 24, lila)
    _pie(p, "Consultar un horario compatible y autorizado.")


def _registro(p):
    for i, datos in enumerate(
        [("Ensayo mental", 2, "Escucha incompleta"), ("Palabras clave", 3, "Escucha completa")]
    ):
        estrategia, puntos, resultado = datos
        x = 202 + i * 316
        p.box(x - 149, 27, 298, 152, fondos[i], 14)
        p.text(x, 62, estrategia, 23, colores[i])
        for j in range(1, 6):
            u = x + (j - 3) * 49
            p.dot(u, 102, 20, colores[i] if j == puntos else blanco)
            p.text(u, 109, j, 19, blanco if j == puntos else tinta)
        p.text(x, 158, resultado, 21, tinta)
    _pie(p, "Intensidad final de nervios en dos ensayos ficticios")


def identidad9(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in (1, 3, 5, 6, 11, 19, 20, 23, 32, 37, 38, 39, 40, 41, 42, 49, 53):
        _conversar(p, n)
    elif n in (4, 10, 25, 30, 31, 54):
        _recuentos(p, n)
    elif n in (26, 29):
        _porcentajes(p, n)
    elif n == 8:
        _horario(p)
    elif n == 22:
        _aviso(p)
    elif n == 24:
        _registro(p)
    elif n in (2, 9, 13, 14, 17, 18, 21, 33, 34, 35):
        _contrastar(p, partes, simbolos)
    elif n in (12, 28, 36, 43, 44, 45, 46, 47, 48, 50, 52):
        _panel(p, partes, simbolos)
    else:
        _tres(p, partes, simbolos, n in (7, 27))
    p.cap(ficha["diagram"]["title"])
    return p.out()
