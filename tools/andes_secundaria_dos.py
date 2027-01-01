"""Esquemas para trabajar fuentes andinas de segundo de secundaria.

Las rutas y las reconstrucciones de formas son ilustrativas. Las líneas de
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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08hsa.json"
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
    p.line(108, 107, 603, 107, gris, 4)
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
    for anio in range(inicio, fin + 1, 5 if fin - inicio >= 20 else 1):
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


def _red(p):
    for sentido in (-1, 1):
        for altura in (-1, 1):
            x = 175 + sentido * 94
            y = 106 + altura * 51
            p.line(175, 106, x, y, azul, 8)
            for incremento in (-25, 25):
                p.line(x, y, x + sentido * 42, y + incremento, verde, 4)
                p.dot(x + sentido * 42, y + incremento, 7, verde)
            p.dot(x, y, 9, blanco, azul, 5)
    p.box(127, 87, 96, 38, crema, 12, pardo, 2)
    p.text(175, 114, "Cusco", 22, pardo)
    p.text(175, 217, "Esquema de conexiones", 19)
    p.text(175, 238, "Sin orientación geográfica", 17, gris, False)


def _perfil(p):
    p.path(
        "M36 134 L93 111 L151 95 L195 114 L267 96 L360 73 L403 95 L441 104 L498 146 L542 136 L620 169 H682 V182 H36 Z",
        menta,
    )
    p.path(
        "M36 134 L93 111 L151 95 L195 114 L267 96 L360 73 L403 95 L441 104 L498 146 L542 136 L620 169 H682",
        "none",
        verde,
        4,
    )
    for x, y, t, sub in [
        (93, 111, "Hatun Xauxa", "Sierra central"),
        (360, 73, "Pariacaca", "Paso a unos 4800 m"),
        (620, 169, "Pachacamac", "Hacia 50 m"),
    ]:
        centro = 114 if x == 93 else 582 if x == 620 else 360
        base = 111 if x == 620 else 62 if x == 93 else 50
        p.line(x, base + 10, x, y, gris, 2)
        p.dot(x, y, 9, rojo, blanco, 3)
        p.text(centro, base - 18, t, 20, tinta, True, 178)
        p.text(centro, base + 4, sub, 18, gris, False, 186)
    _pie(p, "223 km de ruta · Perfil ilustrativo sin escala")


def _puestos(p):
    for i, s in enumerate("ABCD"):
        x = 78 + i * 188
        if i:
            p.arrow(x - 155, 92, x - 33, 92, colores[i - 1], 5)
            _simbolo(p, x - 94, 55, "🏃", 42)
            p.text(x - 94, 123, "Tramo " + str(i), 19, colores[i - 1])
        p.dot(x, 92, 28, tinta)
        p.text(x, 101, s, 26, blanco)
        p.text(x, 165, ["Salida", "Relevo", "Relevo", "Llegada"][i], 21)
    _pie(p, "Un mensaje · Tres mensajeros · Dos relevos")


def _puente(p):
    p.path("M35 153 Q104 117 173 146 T330 146 V178 H35Z", agua)
    p.path("M35 69 L82 69 L128 178 H35Z", pardo)
    p.path("M330 69 L282 69 L235 178 H330Z", pardo)
    for x in range(58, 312, 9):
        y = 54 + 50 * (1 - ((x - 183) / 128) ** 2)
        p.line(x, y, x, y + 22, oro, 4)
    p.path("M54 77 Q183 176 312 77", "none", pardo, 8)
    p.path("M54 54 Q183 154 312 54", "none", pardo, 4)
    p.text(182, 207, "Río Apurímac", 20, azul)
    p.text(182, 232, "Puente de fibras vegetales", 17, gris, False)


def _canales(p):
    p.path("M40 98 L183 31 L328 98", "none", pardo, 11)
    for x in (54, 280):
        p.box(x, 98, 33, 50, pardo, 2)
    p.box(53, 147, 260, 12, tinta, 2)
    for x in (54, 142, 230):
        p.box(x, 159, 82 if x == 230 else 49, 24, gris, 2)
    for x in (122, 211):
        p.box(x - 18, 159, 36, 24, celeste, 1)
        p.line(x, 171, x, 196, azul, 2)
        p.line(x, 196, 167, 207, azul, 2)
    p.text(168, 229, "Conductos bajo el piso", 19, azul)
    p.text(184, 133, "Corte esquemático", 18, gris, False)


def _cantidad(p):
    for i in range(2):
        x = 37 + i * 189
        p.box(x, 41, 176, 109, celeste, 15)
        for j in range(10):
            p.dot(x + 22 + 33 * (j % 5), 75 + 40 * (j // 5), 13, azul)
        p.text(x + 88, 175, "10", 22, azul)
    p.box(416, 41, 132, 109, menta, 15)
    for j in range(3):
        p.dot(445 + 37 * j, 94, 13, verde)
    p.text(483, 175, "3", 22, verde)
    p.text(615, 107, "= 23", 37)
    _pie(p, "Modelo decimal · Falta identificar lo contado")


def _terrazas(p):
    p.path("M42 189 L282 41 H332 V189Z", crema, pardo, 3)
    for i in range(4):
        x = 42 + 60 * i
        y = 152 - i * 37
        p.box(x, y, 290 - 60 * i, 37, "#cc9c63", 2, pardo, 2)
        p.line(x, y, x + 59, y, verde, 7)
    p.line(43, 188, 282, 40, gris, 4)
    p.text(178, 219, "Pendiente y terrazas", 21)


def _piedras(p):
    p.box(41, 26, 309, 124, crema, 12)
    for poligono in (
        "46 31 L119 31 L144 63 L86 96 L46 77",
        "46 83 L84 100 L105 144 H46",
        "92 99 L145 68 L182 105 L150 144 H111",
        "125 31 H227 L202 78 L183 100 L150 64",
        "158 144 L186 106 L210 82 L251 105 L277 144",
        "235 31 H288 L306 72 L255 101 L210 77",
        "295 31 H344 V85 L312 71",
        "260 105 L313 77 L344 91 V144 H284",
    ):
        p.path("M" + poligono + "Z", pardo)
    p.box(370, 26, 309, 124, celeste, 12)
    for i, limites in enumerate(([374, 451, 562, 675], [374, 484, 592, 675], [374, 461, 532, 675])):
        for x, z in zip(limites, limites[1:]):
            p.box(x, 31 + i * 40, z - x - 4, 35, azul, 4)
    p.text(195, 176, "Aparejo rústico", 21, pardo)
    p.text(523, 176, "Aparejo sedimentario", 21, azul)
    _pie(p, "Esquema · Compara los contornos y las hiladas")


def _vasija(p):
    p.path("M112 142 C49 120 70 208 126 186 M250 142 C313 120 292 208 236 186", "none", pardo, 12)
    p.path(
        "M136 32 H226 Q197 44 198 86 C268 99 291 175 181 220 C71 175 94 99 164 86 Q165 44 136 32 Z",
        crema,
        pardo,
        4,
    )
    p.oval(181, 32, 44, 6, pardo)
    for x, y, x2, y2, t in (
        (198, 67, 256, 67, "Cuello"),
        (98, 179, 49, 195, "Asa"),
        (182, 219, 264, 219, "Punta"),
    ):
        p.line(x, y, x2, y2, gris, 2)
        p.dot(x, y, 4, gris)
        p.text(x2, y2 - 7, t, 17)
    p.text(181, 151, "Urpu", 20, pardo)


def _dos_series(p):
    p.line(75, 147, 643, 147, gris, 4)
    for anio in range(1524, 1533):
        x = 75 + (anio - 1524) * 71
        p.line(x, 137, x, 157, gris, 3)
        p.text(x, 180, anio, 16)
    for i, (primero, ultimo, titulo) in enumerate(
        ((1524, 1525, "Propuesta temprana"), (1527, 1528, "Propuesta tardía"), (1532, 1532, "Cajamarca"))
    ):
        x = 75 + (primero - 1524) * 71
        x2 = 75 + (ultimo - 1524) * 71
        p.line(x, 121, x2, 121, colores[i], 11)
        p.line((x + x2) / 2, 121, (x + x2) / 2, 89, colores[i], 3)
        p.lines((x + x2) / 2, 59, titulo, 162, 58, 21, colores[i], True, 2)
    _pie(p, "Fallecimiento de Huayna Cápac y un hecho posterior")


def _barras(p, n):
    datos = [("Tasa", 20), ("Recibo", 26)] if n == 43 else [("Inicial", 120), ("Posterior", 90)]
    escala = 420 / max(v for _, v in datos)
    p.line(176, 31, 176, 166, gris, 2)
    for i, (t, v) in enumerate(datos):
        y = 48 + 72 * i
        p.text(156, y + 22, t, 21, tinta, True, 119, "end")
        p.box(176, y, escala * v, 32, colores[i], 1)
        p.text(193 + v * escala, y + 23, v, 23, colores[i], True, 65, "start")
    p.text(176, 181, "0", 16, gris)
    _pie(
        p, "La diferencia es de 6 unidades" if n == 43 else "30 tributarios menos · Disminución del 25 %"
    )


def _gobierno(p):
    p.box(245, 24, 230, 67, crema, 14)
    _simbolo(p, 292, 58, "👑", 52)
    p.text(391, 66, "Corona", 25, pardo)
    p.path("M360 91 V111 H188 V132 M360 111 H532 V132", "none", gris, 4)
    for i, (nombre, accion) in enumerate(
        [("Virrey", "Gobierno en nombre del rey"), ("Audiencia", "Justicia y gobierno")]
    ):
        x = 188 + 344 * i
        p.box(x - 149, 131, 298, 96, fondos[i], 14)
        p.text(x, 171, nombre, 24, colores[i])
        p.text(x, 202, accion, 19, tinta, True, 271)


def andes8(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in (1, 4, 9, 26, 31, 37, 39, 40):
        _contrastar(p, partes, simbolos)
    elif n in (32, 33, 35, 36):
        _orden(p, partes, simbolos)
    elif n in (41, 46, 48):
        _cronologia(p, partes)
    elif n in (13, 16, 17, 19, 23):
        {13: _red, 16: _puente, 17: _canales, 19: _terrazas, 23: _vasija}[n](p)
        _columnas(p, partes, simbolos)
    elif n in (14, 15, 18, 20, 25, 45):
        {14: _perfil, 15: _puestos, 18: _cantidad, 20: _piedras, 25: _dos_series, 45: _gobierno}[n](p)
    elif n in (43, 47):
        _barras(p, n)
    else:
        _tres(p, partes, simbolos, n in (2, 5, 6, 7, 8, 10, 11, 21, 22, 27, 28, 30, 34, 42, 44))
    p.cap(ficha["diagram"]["title"])
    return p.out()
