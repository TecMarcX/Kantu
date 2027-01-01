"""Lecturas, relaciones y cronologías de Educación Religiosa de tercero de secundaria."""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09erb.json"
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


def _cronologia(p, n):
    # Las fichas ilustran el orden de los hechos y no una escala temporal.
    datos = {
        40: [
            ("Textos bíblicos", "Juan y Colosenses"),
            ("325", "Concilio de Nicea"),
            ("2025", "Aniversario"),
        ],
        43: [("1541", "Diócesis de Lima"), ("1546", "Arquidiócesis"), ("2026", "Conmemoración")],
        45: [("1610", "Campaña colonial"), ("1649", "Otra campaña"), ("1965", "Libertad religiosa")],
        46: [("1586 a 1617", "Vida de Rosa"), ("1671", "Canonización"), ("2023", "Registro cultural")],
        48: [("2022", "Resolución"), ("2023", "Acto de entrega"), ("2025", "Muestra limeña")],
    }
    p.arrow(52, 106, 666, 106, gris, 4)
    for i, (fecha, hecho) in enumerate(datos[n]):
        x = 147 + 211 * i
        p.dot(x, 106, 16, colores[i])
        p.dot(x, 106, 7, blanco)
        p.box(x - 98, 32, 196, 46, fondos[i], 12)
        p.text(x, 63, fecha, 23, colores[i], True, 179)
        p.text(x, 162, hecho, 22, tinta, True, 197)
    _pie(
        p,
        {
            40: "La reunión se conmemora 1700 años después",
            43: "Cinco años entre las dos decisiones del siglo XVI",
            45: "Dos registros históricos y una valoración posterior",
            46: "La memoria pública continúa después de la vida de Rosa",
            48: "Ayacucho en 2022 y 2023  ·  Lima en 2025",
        }[n],
    )


def _tres_franjas(p, n):
    # Las columnas distinguen tres aspectos; cada pareja de rótulos expresa un vínculo.
    datos = {
        3: [("Obra de arte", "Artista"), ("Creación", "Creador"), ("Analogía", "Inferencia")],
        6: [("Origen", "Por el Hijo"), ("Iglesia", "Cabeza y cuerpo"), ("Paz", "Por la cruz")],
        10: [("David", "Casa de cedro"), ("Arca", "Tienda"), ("Descendencia", "Dinastía")],
        13: [("Herencia", "Bajo tutela"), ("Hijo", "Rescate"), ("Espíritu", "Relación filial")],
        17: [("Santiago y Juan", "Puestos"), ("Grandeza", "Servicio"), ("Redención", "Rescate")],
        20: [
            ("El grupo", "Intenta callarlo"),
            ("Jesús", "Pide llamarlo"),
            ("Bartimeo", "Habla por sí mismo"),
        ],
        25: [("Profecía", "Promesa"), ("Cena", "Entrega"), ("Eucaristía", "Memorial")],
        26: [("Imagen", "Santuario"), ("Transformación", "Conciencia"), ("Mediación", "Alianza nueva")],
        29: [("Pasado", "Distanciamiento"), ("Presente", "Reconciliación"), ("Futuro", "Salvación")],
        35: [
            ("Visita", "Se recibe el don"),
            ("Objeción", "¿Por qué entrar?"),
            ("Defensa", "El mismo Espíritu"),
        ],
        39: [
            ("Reclamo", "Unos se adelantan"),
            ("Fundamento", "Entrega de Jesús"),
            ("Respuesta", "Esperarse"),
        ],
        41: [
            ("Escritura", "Libros sagrados"),
            ("Tradición", "Transmisión viva"),
            ("Magisterio", "Interpretación"),
        ],
        42: [("Oración", "Envío al mundo"), ("Concilio", "Autonomía"), ("Geología", "Mediciones")],
        44: [("Jerusalén", "Escucha"), ("Zaña", "Conmemoración"), ("Lima", "Exposición")],
        47: [("Carta", "Criterio"), ("Pintura", "Representación"), ("Crónica", "Homenaje")],
    }
    for i, (a, b) in enumerate(datos[n]):
        x = 137 + 223 * i
        p.box(x - 104, 24, 208, 68, fondos[i], 14)
        p.text(x, 67, a, 23, colores[i], True, 193)
        p.arrow(x, 97, x, 133, gris, 4)
        p.box(x - 104, 142, 208, 81, fondos[i], 14)
        if " " in b:
            p.lines(x, 183, b, 186, 61, 23, tinta, True, 2)
        else:
            p.text(x, 190, b, 22, tinta, True, 185)


def _doble(p, n):
    a, b, c, d, e = {
        7: (
            "Los hermanos",
            "Intentaron el mal",
            "José habla de Dios",
            "Atribuye un bien",
            "El cuidado de las familias no borra el daño previo",
        ),
        8: (
            "Montaña",
            "Mensaje al pueblo",
            "Campamento",
            "Respuesta colectiva",
            "Moisés lleva el mensaje y comunica la respuesta",
        ),
        11: (
            "Memoria",
            "Compromiso roto",
            "Nueva alianza",
            "Ley en el corazón",
            "La promesa nombra a Israel y a Judá",
        ),
        12: (
            "Lluvia sobre tierra",
            "Semilla y pan",
            "Palabra enviada",
            "Encargo cumplido",
            "Dos recorridos y un fruto en cada uno",
        ),
        14: (
            "Simeón",
            "Discurso conservado",
            "Ana",
            "Mensaje resumido",
            "El narrador distingue las dos intervenciones",
        ),
        15: (
            "Propuesta de Juan",
            "Recibir el bautismo",
            "Lo que sucede",
            "Juan bautiza a Jesús",
            "Después del bautismo se escucha la voz del cielo",
        ),
        16: (
            "Isaías",
            "Anuncio de gracia",
            "Lucas",
            "Cumplimiento hoy",
            "La lectura en Nazaret presenta la misión de Jesús",
        ),
        19: (
            "Trato limitado",
            "Solo a los cercanos",
            "Sol y lluvia",
            "A unos y otros",
            "Jesús cuestiona limitar el bien al propio grupo",
        ),
        22: (
            "Junto al pozo",
            "Pedir y ofrecer agua",
            "En el pueblo",
            "Invitar y escuchar",
            "Una pregunta de la mujer abre otro encuentro",
        ),
        23: (
            "Durante la cena",
            "El Maestro sirve",
            "De vuelta a la mesa",
            "Explica el ejemplo",
            "El servicio no elimina el título de Maestro",
        ),
        28: (
            "Al verlo",
            "Supone que cuida el huerto",
            "Al oír su nombre",
            "Reconoce al Maestro",
            "María pasa de preguntar a transmitir un encargo",
        ),
        31: (
            "En una jornada",
            "Unas 3000 personas",
            "Habitualmente",
            "Enseñanza y oración",
            "La cantidad aproximada no es una asistencia diaria",
        ),
        32: (
            "Acción de Bernabé",
            "Venta de un campo",
            "Otra conversación",
            "Es posible conservarlo",
            "Un ejemplo no equivale a una obligación universal",
        ),
        34: (
            "El funcionario",
            "¿De quién habla?",
            "Felipe",
            "Lo vincula con Jesús",
            "La explicación se resume en la narración",
        ),
        38: (
            "El pie duda",
            "¿Pertenezco?",
            "El ojo afirma",
            "No necesito a la mano",
            "El conjunto necesita funciones diversas",
        ),
    }[n]
    for i, (u, v) in enumerate([(a, b), (c, d)]):
        y = 60 + 80 * i
        p.box(40, y - 32, 256, 64, fondos[i], 12)
        p.text(168, y + 8, u, 23, colores[i], True, 236)
        p.arrow(308, y, 357, y, tinta, 4)
        p.box(371, y - 32, 309, 64, fondos[i], 12)
        p.text(525, y + 8, v, 23, tinta, True, 291)
    _pie(p, e)


def _cantidad(p, n):
    if n == 9:
        for i, cuenta in enumerate([3, 5]):
            x = 197 + 325 * i
            p.path(f"M{x-142} 102 L{x} 22 L{x+142} 102 Z", fondos[i], colores[i], 3)
            p.box(x - 139, 101, 278, 69, fondos[i], 5)
            p.text(x, 82, ["Tienda Azul", "Tienda Verde"][i], 21, colores[i], True, 164)
            for j in range(cuenta):
                p.dot(x + (j - (cuenta - 1) * 0.5) * 45, 136, 15, colores[i])
        _pie(p, "Un punto por persona  ·  3 + 5 = 8 raciones")
    elif n == 21:
        for i, cuenta in enumerate([10, 1]):
            y = 66 + i * 76
            p.text(134, y + 8, [500, 50][i], 26, colores[i])
            for j in range(cuenta):
                p.dot(204 + j * 45, y, 20, colores[i])
                p.text(204 + j * 45, y + 6, 50, 17, blanco)
        _pie(p, "Cada círculo vale 50 denarios  ·  Ambas deudas se perdonan")
    elif n == 24:
        for i, (a, b) in enumerate([(12, 8), (5, 9)]):
            x = 182 + 354 * i
            for j, d in enumerate([a, b]):
                y = 71 + j * 72
                p.text(x - 111, y + 8, ["Río", "Cerro"][j], 19, tinta)
                for k in range(d):
                    p.box(x - 72 + k * 17, y - 14, 14, 28, colores[j], 4)
            p.text(x, 43, ["Antes", "Después"][i], 20, gris)
        p.arrow(316, 110, 399, 110, lila, 4)
        p.text(358, 94, "4 fichas", 19, lila)
        _pie(p, "Las 17 fichas cubren ambas necesidades")
    elif n == 33:
        p.box(41, 47, 137, 100, fondos[0], 13)
        p.text(110, 107, "Los Doce", 23, azul)
        p.text(207, 106, "+", 29, gris)
        for k in range(7):
            x = 260 + 64 * k
            p.box(x - 24, 47, 48, 100, fondos[1], 11)
            p.text(x, 106, k + 1, 24, verde)
        _pie(p, "Una tarjeta colectiva y siete para los elegidos")


def _escenas(p, n):
    if n == 1:
        p.path("M39 174 L159 40 L221 114 L290 66 L405 174Z", fondos[0], azul, 3)
        p.path("M122 81 L159 40 L194 81 L164 72 L153 87Z", blanco, azul, 2)
        for x in [419, 464, 509, 554, 599]:
            p.line(x, 94, x - 10, 126, azul, 4)
        for y, x, r in [(69, 429, 25), (54, 481, 31), (67, 543, 31), (73, 591, 23)]:
            p.dot(x, y, r, fondos[0])
        p.box(421, 64, 177, 29, fondos[0], 10)
        _simbolo(p, 548, 154, "🌱", 46)
        p.line(404, 174, 661, 174, verde, 5)
        _pie(p, "Un aguacero donde no habita gente  ·  Brota la hierba")
    elif n == 2:
        for j, (x, y, simbolo, t) in enumerate(
            [(127, 97, "💧", "Agua"), (367, 97, "🌳", "Árbol"), (588, 97, "🐦", "Ave")]
        ):
            p.dot(x, y, 64, fondos[j])
            _simbolo(p, x, y, simbolo, 81)
            p.text(x, 210, t, 23, colores[j])
        p.arrow(205, 96, 283, 96, azul, 4)
        p.arrow(446, 96, 503, 96, verde, 4)
    elif n == 18:
        _simbolo(p, 100, 88, "🌳", 114)
        _simbolo(p, 627, 88, "🏠", 114)
        p.arrow(188, 54, 538, 54, azul, 5)
        p.text(359, 38, "Zaqueo busca ver", 21, azul)
        p.arrow(538, 124, 188, 124, verde, 5)
        p.text(360, 162, "Jesús busca salvar", 22, verde)
        _pie(p, "Dos iniciativas en el encuentro de Jericó")
    elif n == 27:
        p.box(42, 59, 183, 94, fondos[0], 14)
        p.text(133, 114, "Jerusalén", 25, azul)
        p.box(503, 59, 171, 94, fondos[1], 14)
        p.text(588, 114, "Emaús", 25, verde)
        p.arrow(243, 71, 485, 71, azul, 4)
        p.text(365, 49, "Ida · Escrituras", 22, azul)
        p.arrow(485, 135, 243, 135, verde, 4)
        p.text(365, 172, "Regreso · Anuncio", 22, verde)
        _pie(p, "El reconocimiento ocurre al partir el pan")
    elif n == 30:
        for i in range(3):
            for j in range(3):
                p.box(63 + j * 58 + 22 * (i % 2), 58 + i * 37, 54, 33, fondos[3], 4, rojo, 2)
        p.arrow(274, 115, 408, 115, gris, 5)
        for j in range(4):
            p.box(451 + j * 50, 142, 47, 29, azul, 3)
        for x in (451, 601):
            p.box(x, 85, 47, 54, fondos[0], 4, azul, 2)
        p.path("M433 82 L549 26 L667 82 Z", fondos[1], verde, 4)
        p.text(164, 217, "Muro · Enemistad", 22, rojo)
        p.text(542, 217, "Casa · Pertenencia", 22, verde)
    elif n == 37:
        for x, y, t, c in [
            (125, 55, "Febe", azul),
            (592, 55, "Pablo", verde),
            (125, 150, "Prisca y Áquila", lila),
            (592, 150, "Comunidad", pardo),
        ]:
            p.box(x - 95, y - 27, 190, 54, c, 10)
            p.text(x, y + 7, t, 22, blanco, True, 180)
        for y, t in [(55, "Apoya"), (150, "Acogen en casa")]:
            p.text(360, y - 5, t, 20, tinta)
            p.arrow(233, y + 12, 479, y + 12, gris, 4)
        _pie(p, "Los nombres y los verbos ayudan a reconstruir relaciones")


def biblia9(clave):
    numero = int(clave)
    ficha = _fichas()[numero]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((numero - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if numero in (40, 43, 45, 46, 48):
        _cronologia(p, numero)
    elif numero in (1, 2, 18, 27, 30, 37):
        _escenas(p, numero)
    elif numero in (9, 21, 24, 33):
        _cantidad(p, numero)
    elif numero in (3, 6, 10, 13, 17, 20, 25, 26, 29, 35, 39, 41, 42, 44, 47):
        _tres_franjas(p, numero)
    elif numero in (7, 8, 11, 12, 14, 15, 16, 19, 22, 23, 28, 31, 32, 34, 38):
        _doble(p, numero)
    elif numero == 4:
        _globos(p, partes, simbolos)
    elif numero == 5:
        _ficha(p, partes, simbolos)
    elif numero == 36:
        _tramos(p, partes, simbolos, True)
    else:
        raise ValueError("Esquema bíblico sin registrar")
    p.cap(ficha["diagram"]["title"])
    return p.out()
