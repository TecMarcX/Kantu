"""Desarrollo Personal de cuarto de secundaria.

Las viñetas presentan situaciones simuladas de cuidado y participación.
Para los datos nacionales se indica la población y el año de referencia.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10dpi.json"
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


conversaciones = {
    1: (
        "Alma",
        "Aprendí a contar historias con pausas.",
        "Alma",
        "Ahora edito las voces de mi equipo.",
        "Una práctica cultural inspira un aporte propio.",
    ),
    3: (
        "Inés",
        "Acércame las muestras, por favor.",
        "Compañero",
        "De acuerdo. Tú indicas cuál prefieres.",
        "El apoyo facilita la decisión de Inés.",
    ),
    5: (
        "Lidia",
        "Puedo contar lo que aprendí en mi familia.",
        "Locutor",
        "Aclaremos que es tu experiencia.",
        "Hablar en nombre del grupo requiere un encargo.",
    ),
    8: (
        "Fátima",
        "Sigue el calor. ¿Podemos variar el plan?",
        "Docente",
        "Revisaré si conviene adaptar o aplazar.",
        "La preparación incluye poder cambiar de plan.",
    ),
    11: (
        "Kevin",
        "El permiso era para estar en el colegio.",
        "Kevin",
        "Me quedo aquí y aviso al docente.",
        "Una frase breve ayuda a sostener un límite.",
    ),
    12: (
        "Radio",
        "Aún no se confirman las rutas.",
        "Radio",
        "Consulten los avisos de la dirección.",
        "Distinguir información confirmada y dudas.",
    ),
    25: (
        "Pamela",
        "Es una oportunidad de mostrar lo logrado.",
        "Omar",
        "Temo que todos recuerden si me equivoco.",
        "La misma invitación admite dos valoraciones.",
    ),
    26: (
        "Dana",
        "Me alegra tener la vacante del sábado.",
        "Dana",
        "También extraño al grupo del jardín.",
        "Dos emociones pueden coexistir.",
    ),
    27: (
        "Sol",
        "Llevo dos horas esperando respuesta.",
        "Sol",
        "¿Pueden confirmar cómo quedó el reparto?",
        "Verificar el dato antes de atribuir intenciones.",
    ),
    30: (
        "Kim",
        "Olvidé cambiar las fechas de la cartelera.",
        "Kim",
        "Voy a corregirlas y avisar al equipo.",
        "Del juicio sobre la persona a una acción concreta.",
    ),
    32: (
        "Vecina",
        "El último carro pasa a las cinco.",
        "Moderador",
        "¿Le preocupa el regreso de los lectores?",
        "Comprobar el sentido antes de cerrar el acta.",
    ),
    33: (
        "Ariel",
        "Me duele haber quedado fuera.",
        "Renata",
        "Te escucho. ¿Revisamos los criterios?",
        "Reconocer el dolor y aclarar lo ocurrido.",
    ),
    36: (
        "Estudiante",
        "Entendí que habrá una entrevista.",
        "Estudiante",
        "¿Quién me explicará el siguiente paso?",
        "Pedir una aclaración con palabras sencillas.",
    ),
    42: (
        "Locutor",
        "Tengo una duda con mi guion.",
        "Compañero",
        "¿Quieres que lo leamos juntos?",
        "Pedir orientación también es una habilidad.",
    ),
    43: (
        "José",
        "Puedo ilustrar una portada sencilla.",
        "Rosa",
        "Veamos el viernes si el reparto funciona.",
        "Revisar el acuerdo según la disponibilidad.",
    ),
    44: (
        "Estudiante",
        "¿Te gustaría celebrar la fecha?",
        "Pareja",
        "Prefiero comentar nuestra historieta.",
        "Conversar sobre los deseos de cada parte.",
    ),
    46: (
        "Estudiante",
        "Hoy prefiero saludar con la mano.",
        "Amistad",
        "De acuerdo. Nos saludamos así.",
        "La decisión de hoy puede ser diferente.",
    ),
    54: (
        "Amistad",
        "Gracias por confiar. No tienes la culpa.",
        "Amistad",
        "Busquemos a un adulto que pueda protegerte.",
        "Acompañar sin exigir que repita el relato.",
    ),
    56: (
        "Testigo",
        "Una pasajera pide ayuda en este sector.",
        "Personal",
        "Vamos a acompañarla y pedir apoyo.",
        "El personal de la ATU activa la atención.",
    ),
}


def _conversar(p, n):
    a, b, c, d, e = conversaciones[n]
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
    grupos, aclaracion = {
        2: (
            [("Grupo pequeño", 3, 4), ("Asamblea", 1, 4)],
            "Cada casilla representa una reunión de Tomás.",
        ),
        22: ([("Antes", 12, 20), ("Después", 17, 20)], "Clasificación de tarjetas · Del 60 % al 85 %"),
        38: ([("Chicas", 8, 20), ("Chicos", 16, 20)], "Uso del programa entre inscritos · 40 % y 80 %"),
    }[n]
    paso = 391 / max(total for _, cuenta, total in grupos)
    for i, (rotulo, cuenta, total) in enumerate(grupos):
        y = 65 + 73 * i
        p.text(189, y + 7, rotulo, 21, tinta, True, 158, "end")
        for j in range(total):
            p.box(207 + j * paso, y - 19, paso - 3, 38, colores[i] if j < cuenta else "#e5e9ef", 2)
        p.text(646, y + 7, f"{cuenta}/{total}", 21, colores[i], True, 70)
    _pie(p, aclaracion)


def _tiempo(p, n):
    turnos, resumen = {
        6: (
            [("Símbolos", 4), ("Referencias", 6), ("Preguntas", 5)],
            "Revisión de un croquis · Total de 15 minutos",
        ),
        31: (
            [("Pausa", 5), ("Coordinar", 10), ("Preparar", 3), ("Margen", 2)],
            "De 9 h 40 a 10 h · El equipo queda listo a las 9 h 58.",
        ),
        34: (
            [("Descanso", 10), ("Práctica", 15), ("Conversación", 5)],
            "Alternativa para los últimos 30 minutos del coro",
        ),
    }[n]
    total = sum(t for nombre, t in turnos)
    x = 54
    for i, (nombre, duracion) in enumerate(turnos):
        ancho = 612 * duracion / total
        centro = 360 + (i - (len(turnos) - 1) / 2) * (636 / len(turnos))
        p.text(centro, 60, nombre, 21, colores[i], True, 146)
        p.text(centro, 91, f"{duracion} min", 25, colores[i])
        p.line(centro, 107, x + ancho / 2, 130, colores[i], 3)
        p.box(x, 130, ancho, 39, colores[i], 0)
        for j in range(1, duracion):
            p.line(x + j * 612 / total, 135, x + j * 612 / total, 164, blanco, 1)
        x += ancho
    _pie(p, resumen)


def _preparacion(p):
    for j in range(6):
        i = 0 if j < 4 else j - 3
        x = 110 + j * 100
        p.dot(x, 85, 43, fondos[i], colores[i], 2)
        p.text(x, 93, ("Sí", "No", "No sé")[i], 23, colores[i])
        p.text(x, 161, ("1 punto", "0 puntos", "0 puntos")[i], 19, tinta)
    _pie(p, "Cuatro medidas confirmadas de seis revisadas")


def _consulta(p):
    for i, (rotulo, cantidad) in enumerate(
        (("Recogidas", 12), ("Presentadas", 9), ("Con respuesta", 6), ("Comunicadas", 2))
    ):
        y = 44 + 46 * i
        p.text(213, y + 7, rotulo, 20, tinta, True, 175, "end")
        for j in range(12):
            p.dot(247 + j * 36, y, 13, colores[i] if j < cantidad else "#e2e7ec")
        p.text(673, y + 7, cantidad, 21, colores[i])
    p.text(360, 233, "Cada círculo con color representa una propuesta.", 20, gris)


def _encuesta(p):
    for j in range(100):
        p.box(59 + j % 10 * 19, 33 + j // 10 * 19, 17, 17, lila if j < 57 else "#e9e7f0", 3)
    p.text(466, 78, "57 %", 45, lila)
    p.lines(
        465,
        137,
        "Reconoció danzas típicas como expresión de diversidad cultural.",
        390,
        84,
        22,
        tinta,
        True,
        3,
    )
    p.lines(
        465,
        208,
        "Muestra adicional quechua y aimara de 18 a 70 años · Publicación de 2018",
        390,
        52,
        18,
        gris,
        False,
        2,
    )


def _intensidad(p):
    for i, (nombre, medidas) in enumerate([("Nela", [4, 3, 1]), ("Abel", [2, 2, 1])]):
        x = 95 + 330 * i
        p.text(x + 116, 43, nombre, 22, colores[i])
        for k in range(5):
            y = 186 - 30 * k
            p.line(x - 8, y, x + 235, y, "#dae2ea", 2)
            p.text(x - 33, y + 6, k, 18, tinta)
        for j, v in enumerate(medidas):
            u = x + 16 + 100 * j
            p.dot(u, 186 - v * 30, 10, colores[i])
            p.text(u, 221, ("Inicio", "10 min", "20 min")[j], 18, tinta)


def _porcentajes(p):
    # Las barras parten de cero y se dibujan sobre un ancho que representa el 100 %.
    for i, (tramo, grupo, valor) in enumerate(
        (
            ("12 a 18 años", "Mujeres", 90.6),
            ("", "Hombres", 87.8),
            ("60 años o más", "Mujeres", 46.0),
            ("", "Hombres", 55.4),
        )
    ):
        y = 47 + i * 40 + (7 if i >= 2 else 0)
        color = colores[i % 2]
        if tramo:
            p.text(106, y + 27, tramo, 20, tinta, True, 149)
        p.text(244, y + 6, grupo, 19, color, True, 95)
        p.box(305, y - 13, 292, 26, "#e8ecf5", 0)
        p.box(305, y - 13, valor * 2.92, 26, color, 0)
        p.text(650, y + 7, str(valor).replace(".", ",") + " %", 19, color, True, 84)
    p.text(360, 228, "INEI · Encuesta Nacional de Hogares · Escala de 0 a 100 %", 19, gris)


def identidad10(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in conversaciones:
        _conversar(p, n)
    elif n in (2, 22, 38):
        _recuentos(p, n)
    elif n in (6, 31, 34):
        _tiempo(p, n)
    elif n == 7:
        _preparacion(p)
    elif n == 18:
        _encuesta(p)
    elif n == 20:
        _consulta(p)
    elif n == 29:
        _intensidad(p)
    elif n == 37:
        _porcentajes(p)
    elif n in (4, 9, 16, 17, 23, 40, 41, 45, 49, 53, 58, 59):
        _contrastar(p, partes, simbolos)
    elif n in (10, 14, 21, 35, 39, 47, 48, 51, 55, 57, 60):
        _panel(p, partes, simbolos)
    else:
        _tres(p, partes, simbolos, n in (15, 19, 24, 28, 50, 52))
    p.cap(ficha["diagram"]["title"])
    return p.out()
