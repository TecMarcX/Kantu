"""Esquemas para trabajar fuentes republicanas de cuarto de secundaria.

Los documentos y los espacios se muestran como modelos. Las líneas de
tiempo marcadas en años y las barras numéricas conservan las proporciones.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
oro, hierba, agua = "#f9b529", "#87cb61", "#9ed8ec"
celeste, menta, lavanda, coral, crema = fondos
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10hsa.json"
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


def _orden(p, partes, simbolos):
    p.line(140, 107, 580, 107, gris, 4)
    for i, parte in enumerate(partes):
        x = 140 + i * 220
        p.box(x - 104, 29, 208, 57, fondos[i], 17)
        p.lines(x, 57, parte["label"], 192, 51, 23, colores[i], True, 2)
        p.dot(x, 107, 11, blanco, colores[i], 5)
        p.lines(x, 155, parte["detail"], 197, 58, 21, tinta, True, 2)
    _pie(p, "Orden de los hechos · Intervalos sin escala")


def _cronologia(p, partes):
    anios = [int(parte["label"]) for parte in partes]
    inicio, fin = anios[0], anios[-1]
    escala = 462 / (fin - inicio)
    p.line(129, 117, 591, 117, gris, 5)
    for anio in range(inicio, fin + 1, 10 if fin - inicio > 60 else 5 if fin - inicio >= 20 else 1):
        x = 129 + escala * (anio - inicio)
        p.line(x, 111, x, 123, gris, 3)
    for i, (anio, parte) in enumerate(zip(anios, partes)):
        x = 129 + escala * (anio - inicio)
        y = 164 if i == 1 else 65
        p.box(x - 96, y - 39, 192, 78, fondos[i], 14)
        p.text(x, y - 7, anio, 25, colores[i])
        p.lines(x, y + 14, parte["detail"], 186, 40, 17, tinta, True, 2)
        p.dot(x, 117, 9, colores[i], blanco, 2)
    intervalo = anios[1] - inicio
    tiempo = "1 año" if intervalo == 1 else f"{intervalo} años"
    p.text(
        360,
        233,
        f"{tiempo} hasta el segundo hito y {fin-anios[1]} más hasta el último",
        20,
        tinta,
        True,
        616,
    )


def _columnas(p, partes, simbolos, ancho=321):
    for i, parte in enumerate(partes):
        x = 692 - ancho
        y = 27 + 71 * i
        p.box(x, y, ancho, 64, fondos[i], 12)
        _simbolo(p, x + 33, y + 32, simbolos[i], 40)
        p.text(x + 63, y + 25, parte["label"], 21, colores[i], True, ancho - 78, "start")
        p.text(x + 63, y + 49, parte["detail"], 19, tinta, False, ancho - 78, "start")


def _registro(p, partes, simbolos, n):
    # Un documento ilustrativo diferencia el género y el dato por comprobar.
    p.box(59, 32, 245, 184, "#ebdbbc", 8)
    p.box(50, 24, 245, 184, "#fff5df", 8, pardo, 2)
    p.line(65, 32, 65, 200, "#d6b194", 1)

    fecha, asunto, detalle = {
        1: ("Primera República", "Proclama", "Legitimidad"),
        9: ("Confederación", "Moneda", "Inscripción"),
        10: ("1839", "Constitución", "Artículo 8"),
        12: ("1835", "Carta familiar", "Archivo"),
        13: ("Campaña civil", "El Progreso", "Propuestas"),
        26: ("Asamblea", "Actas", "Votación"),
        35: ("Matrícula", "Expediente", "Estudios"),
        40: ("1880", "Registro", "Participación"),
        47: ("1889", "Contrato Grace", "Ferrocarril"),
        48: ("1888", "Politeama", "Discurso"),
        50: ("Reforma", "Sufragio", "Alfabetización"),
        59: ("Desde 1909", "Pro Indígena", "Petición"),
        67: ("1911", "Ley 1378", "Trabajo"),
        68: ("1918", "Ley 2851", "Cobertura"),
    }[n]
    p.text(178, 53, fecha, 18, pardo, True, 201)
    p.text(178, 85, asunto, 22, tinta, True, 203)
    for i, ancho in enumerate([189, 150, 174, 128]):
        p.line(79, 103 + 13 * i, 79 + ancho, 103 + 13 * i, "#b8986e", 3)
    p.text(78, 183, detalle, 18, tinta, True, 163, "start")
    p.dot(263, 173, 17, rojo)
    p.dot(263, 173, 11, "none", blanco, 1)
    p.text(176, 235, "Modelo de lectura", 19, gris)
    _columnas(p, partes, simbolos, 337)


def _archivo(p, partes, simbolos):
    for i, parte in enumerate(partes):
        x = 50 + i * 214
        p.box(x, 41, 99, 48, fondos[i], 12)
        p.box(x, 68, 192, 157, fondos[i], 12)
        _simbolo(p, x + 151, 54, simbolos[i], 50)
        p.lines(x + 96, 104, parte["label"], 179, 56, 21, colores[i], True, 2)
        p.box(x + 7, 137, 178, 78, blanco, 10)
        p.lines(x + 96, 176, parte["detail"], 170, 66, 19, tinta, False, 3)


_barras = {
    3: (
        [("Primer padrón", 80), ("Con anexo", 100), ("Área inicial", 82)],
        "Personas inscritas · Ejemplo de cobertura",
    ),
    5: (
        [("Provincia A", 6000), ("Provincia B", 12000), ("Provincia C", 30000)],
        "Misma representación · 2 asientos en cada caso",
    ),
    14: ([("Carga A", 800), ("Carga B", 500)], "Ingreso neto simulado · 100 toneladas por carga"),
    16: (
        [("Compra", 40), ("Pago reconocido", 100), ("Diferencia", 60)],
        "Derecho de cobro · Pesos simulados",
    ),
    23: (
        [("Insumo", 40), ("Producto inicial", 70), ("Con arancel", 84)],
        "Ejemplo de un arancel sobre el bien terminado",
    ),
    28: ([("Primera", 9.6), ("Cuarta", 4.8), ("Sexta", 2.4)], "Cuota por clase · Soles de 1866"),
    30: ([("Previsto", 40), ("Observado", 15)], "Saldo simulado tras destinar 60 al pago fijo"),
    31: (
        [("Por camino", 12), ("Valle cercano", 7), ("Valle alejado", 13)],
        "Ejemplo de dos recorridos · Incluye el acceso",
    ),
    34: ([("Hombres", 720), ("Mujeres", 603)], "Residentes chilenos registrados · Total de 1 323"),
    39: ([("Antes", 10), ("Después", 6)], "Canastas que se pueden comprar con 60 soles"),
    45: (
        [("Solicitados", 10), ("Prometidos", 8), ("Recibidos", 6)],
        "Títulos en tres etapas · Ejemplo de archivo",
    ),
    51: ([("Estimación A", 79), ("Estimación B", 104)], "Miles de hectáreas · Diferencia de 25 mil"),
    52: ([("Empresa A", 15), ("Empresa B", 60)], "Porcentaje de las compras en la región"),
    60: (
        [("Mínimo", 20), ("Pago efectivo", 15), ("Faltante", 5)],
        "Centavos por jornada · Planilla simulada",
    ),
    63: (
        [("Solicitudes", 55), ("Vacantes", 40), ("Sin plaza", 15)],
        "Capacidad de atención · Ejemplo simulado",
    ),
    71: ([("Precio de 10", 6), ("Precio de 12", 5)], "Canastas completas · Simulación de precios"),
}


def _medidas(p, n):
    filas, pie = _barras[n]
    mayor = max(valor for nombre, valor in filas)
    p.line(248, 29, 248, 179, gris, 2)
    for i, (nombre, valor) in enumerate(filas):
        y = (55 + 51 * i) if len(filas) == 3 else 69 + 65 * i
        longitud = 327 * valor / mayor
        p.text(227, y + 7, nombre, 21, tinta, True, 188, "end")
        p.box(248, y - 16, longitud, 32, colores[i], 0)
        numero = f"{valor:.2f}".replace(".", ",") if n == 28 else f"{valor:,}".replace(",", " ")
        p.text(260 + longitud, y + 7, numero, 21, colores[i], True, 92, "start")
    _pie(p, pie)


def _asientos(p, partes):
    for i, parte in enumerate(partes):
        x = 142 + i * 218
        p.text(x, 57, parte["label"], 22, colores[i], True, 188)
        for asiento in range(5):
            cx = x + (asiento - 1) * 53 if asiento < 3 else x + (asiento - 3.5) * 53
            y = 91 if asiento < 3 else 143
            p.box(cx - 20, y - 19, 40, 32, colores[i], 7)
            p.box(cx - 22, y + 3, 44, 13, fondos[i], 3, colores[i], 2)
            for lado in [-1, 1]:
                p.line(cx + lado * 16, y + 17, cx + lado * 16, y + 24, colores[i], 3)
    _pie(p, "Proyecto de 1837 · Tres grupos de cinco senadores")


def _proporciones(p, n):
    segmentos, pie = {
        15: (
            [("Adelanto", 300), ("Cierre", 600), ("Gasto", 100)],
            "Venta de 1 000 · El adelanto ya se recibió",
        ),
        22: (
            [("Cinco titulares", 10), ("Un titular", 30)],
            "Superficie simulada · Cada división equivale a 1 ha",
        ),
        61: ([("Varones", 9), ("Mujeres", 3)], "12 notas simuladas · Se cuenta a quién se destaca"),
    }[n]
    total = sum(v for _, v in segmentos)
    x = 60
    for i, (rotulo, valor) in enumerate(segmentos):
        longitud = 600 * valor / total
        p.text(x + longitud / 2, 62, rotulo, 21, colores[i], True, longitud + 8)
        p.box(x, 82, longitud, 50, colores[i], 0)
        unidades = valor // 100 if n == 15 else valor
        for k in range(1, unidades):
            extremo = x + longitud * k / unidades
            p.line(extremo, 82, extremo, 132, blanco, 2)
        p.text(x + longitud / 2, 163, str(valor) + (" ha" if n == 22 else ""), 24, colores[i])
        x += longitud
    _pie(p, pie)


def _tributos(p):
    for i, (anio, indigena, otros) in enumerate([(1850, 18, 4), (1854, 11, 1)]):
        y = 52 + 58 * i
        p.text(99, y + 7, anio, 23, tinta)
        p.box(160, y - 18, indigena * 19, 36, azul, 0)
        p.box(160 + indigena * 19, y - 18, otros * 19, 36, verde, 0)
        p.text(164 + 9 * indigena, y + 7, indigena, 21, blanco)
        p.text(160 + 19 * indigena + 9.5 * otros, y + 6, otros, 18, blanco)
        p.text(178 + 19 * (indigena + otros), y + 7, f"{indigena+otros} %", 21, tinta, True, 80, "start")
    p.text(213, 166, "Contribución indígena", 21, azul)
    p.text(513, 166, "Otras directas", 21, verde)
    _pie(p, "Porcentaje de ingresos del Estado · Escala común")


def _edad(p):
    for i, grupo in enumerate(("Mujeres", "Varones")):
        y = 91 + 56 * i
        p.text(123, y + 8, grupo, 22, colores[i], True, 155)
        for edad in range(6, 15):
            x = 240 + (edad - 6) * 49
            if i == 0:
                p.text(x, 50, edad, 19, tinta)
            p.box(x - 21, y - 18, 42, 36, colores[i] if edad <= 12 + 2 * i else "#eeeeee", 4)
    _pie(p, "Edades con gratuidad según el artículo 1 de la Ley 162")


def _cuencas(p):
    p.box(38, 28, 644, 146, menta, 18)
    for x, nombre in ((159, "Ucayali"), (560, "Madre de Dios")):
        p.path(f"M{x+19} 35 q-55 26 7 62 t-3 70", "none", azul, 19)
        p.box(x - 87, 33, 174, 37, blanco, 10)
        p.text(x, 58, nombre, 20, tinta, True, 168)
    p.box(260, 68, 201, 69, crema, 13)
    p.text(360, 97, "Istmo", 22, pardo)
    p.text(360, 120, "Paso terrestre", 18, tinta)
    p.line(192, 105, 258, 105, pardo, 4)
    p.line(461, 105, 553, 105, pardo, 4)
    _pie(p, "Esquema de conexión entre cuencas · Sin escala")


def _libros(p):
    nombres = ["Sagrario", "San Marcelo", "San Lázaro", "Santa Ana", "S. Sebastián", "Huérfanos"]
    for i, v in enumerate([36, 8, 20, 45, 19, 22]):
        x = 95 + i * 106
        p.box(x - 25, 145 - 2 * v, 50, 2 * v, colores[i % 5], 0)
        p.text(x, 137 - 2 * v, v, 19, tinta)
        p.text(x, 169, nombres[i], 17, tinta, False, 103)
    _pie(p, "150 registros del grupo estudiado · Seis parroquias")


def andes10(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in _barras:
        _medidas(p, n)
    elif n in (1, 9, 10, 12, 13, 26, 35, 40, 47, 48, 50, 59, 67, 68):
        _registro(p, partes, simbolos, n)
    elif n in (4, 11, 25, 27, 36, 41, 49, 54, 66):
        _cronologia(p, partes)
    elif n == 8:
        _asientos(p, partes)
    elif n in (15, 22, 61):
        _proporciones(p, n)
    elif n == 17:
        _tributos(p)
    elif n == 42:
        _libros(p)
    elif n == 56:
        _cuencas(p)
    elif n == 65:
        _edad(p)
    elif n in (2, 7, 24, 29, 37, 38, 44, 46):
        _contrastar(p, partes, simbolos)
    elif n in (6, 18, 20, 53, 64, 70, 72):
        _orden(p, partes, simbolos)
    elif n in (19, 32, 43, 55, 69):
        _archivo(p, partes, simbolos)
    else:
        _tres(p, partes, simbolos, n in (21, 33, 57, 58))
    p.cap(ficha["diagram"]["title"])
    return p.out()
