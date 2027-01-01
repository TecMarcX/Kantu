"""Apoyos para la lectura comparada de segundo de secundaria."""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar

from figures import (
    SVG,
    ink as tinta,
    blue as azul,
    mint as verde,
    gold as oro,
    white as blanco,
    violet as violeta,
    gray as gris,
)


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08col.json"
    return {int(ficha["id"][-2:]): ficha for ficha in json.loads(ruta.read_text(encoding="utf-8"))}


colores = (azul, verde, violeta)
claros = ("#eaf2ff", "#e1f6ed", "#f1eaff")
pardo = "#92511b"


def _recuadro(lienzo, rotulo, explicacion):
    lienzo.box(31, 178, 658, 62, tinta, 14)
    lienzo.lines(159, 209, rotulo, 230, 55, 22, oro, True, 2)
    lienzo.line(284, 191, 284, 227, "#718a9b", 2)
    lienzo.lines(484, 209, explicacion, 380, 56, 22, blanco, True, 2)


def _tiempos(lienzo):
    lienzo.text(360, 47, "Río y Valle · 10 h a 11 h 30", 25)

    lienzo.box(72, 79, 576, 43, "#dae2ef", 4)
    for inicio, fin, sala, color in (
        (0, 40, "Crónicas", azul),
        (40, 50, "", pardo),
        (50, 85, "Preguntas", verde),
    ):
        lienzo.box(72 + inicio * 6.4, 79, (fin - inicio) * 6.4, 43, color, 4)
        if sala:
            lienzo.text(72 + (inicio + fin) * 3.2, 108, sala, 22, blanco)
    for minuto, hora in ((0, "10 h"), (40, "10 h 40"), (50, "10 h 50"), (85, "11 h 25")):
        x = 72 + minuto * 6.4
        lienzo.line(x, 123, x, 134, tinta, 3)
        lienzo.text(
            x + (-16 if minuto == 40 else 16 if minuto == 50 else 0), 156, hora, 17, tinta, True, 84
        )
    _recuadro(lienzo, "Traslado", "10 min entre las dos salas")


def _marcas(lienzo, tabla):
    for i, (titulo, cantidad) in enumerate(tabla["rows"][:3]):
        y = 32 + 47 * i
        lienzo.text(225, y + 22, titulo, 19, tinta, True, 193, "end")
        lienzo.box(240, y, 390, 29, claros[i], 5)
        lienzo.box(240, y, 15 * int(cantidad), 29, colores[i], 5)
        lienzo.text(657, y + 22, cantidad, 22, colores[i])
    _recuadro(lienzo, "40 asistentes", "58 marcas en tres temas")


def _porcentajes(lienzo):
    lienzo.text(360, 43, "Población · Tres regiones hidrográficas", 24)
    for i, (nombre, suma) in enumerate(
        [("Párrafo", "31,6 + 64,9 + 35 = 131,5 %"), ("Figura 4", "31,6 + 64,9 + 3,5 = 100 %")]
    ):
        y = 59 + 56 * i
        lienzo.box(40, y, 640, 46, ["#fef0db", claros[1]][i], 9)
        lienzo.text(130, y + 31, nombre, 22, [pardo, verde][i])
        lienzo.text(438, y + 31, suma, 25, tinta, True, 420)
    _recuadro(lienzo, "Titicaca", "35 % en el párrafo y 3,5 % en la figura")


def _marcadores(lienzo):
    lienzo.text(360, 47, "Trujillo · Puntos del plano y años", 25)
    for i, (lugar, periodo) in enumerate(
        [("Colegio Nacional San Juan", "1916 y 1917"), ("Casa de Macedonio de la Torre", "1917")]
    ):
        y = 85 + 55 * i
        lienzo.dot(77, y, 20, colores[i])
        lienzo.text(77, y + 7, str(i + 10), 21, blanco)
        lienzo.text(114, y + 7, lugar, 21, tinta, True, 360, "start")
        lienzo.box(485, y - 19, 173, 38, claros[i], 9)
        lienzo.text(571, y + 7, periodo, 21, colores[i])
    _recuadro(lienzo, "Coincidencia", "1917 está en ambos registros")


def _doble(lienzo, partes, numero):
    # Las dos páginas muestran evidencias distintas antes de formular un vínculo.
    for i, parte in enumerate(partes[:2]):
        centro = 198 + 324 * i
        x = centro - 157
        lienzo.box(x, 31, 314, 130, colores[i], 10)
        lienzo.box(x + 5, 22, 304, 130, claros[i], 8)
        lienzo.box(x + 25, 43, 22, 8, colores[i], 3)
        lienzo.text(centro + 12, 55, parte["label"], 21, colores[i], True, 231)
        lienzo.line(x + 25, 68, x + 289, 68, colores[i], 1.7)
        lienzo.lines(centro, 108, parte["detail"], 273, 76, 23, tinta, True, 3)
    lienzo.line(360, 46, 360, 146, "#b4c7d9", 3)
    if numero in (7, 9, 10, 11, 16, 37, 38, 39, 41):
        for centro in (198, 522):
            lienzo.line(centro, 160, centro, 177, gris, 3)
    _recuadro(lienzo, partes[2]["label"], partes[2]["detail"])


def _hojas(lienzo, partes, referencia):
    lienzo.box(34, 24, 652, 43, tinta, 10)
    lienzo.text(360, 53, referencia, 22, blanco, True, 622)
    for i, parte in enumerate(partes):
        x = 35 + i * 220
        lienzo.box(x, 80, 210, 157, claros[i], 10)
        lienzo.path(f"M{x+17} 77 h21 v27 l-10.5 -7 l-10.5 7 Z", colores[i])
        lienzo.lines(x + 111, 122, parte["label"], 187, 46, 20, colores[i], True, 2)
        lienzo.line(x + 39, 149, x + 171, 149, colores[i], 1.5)
        lienzo.lines(x + 105, 192, parte["detail"], 189, 78, 21, tinta, True, 3)


def _ruta(lienzo, partes, numero):
    # Tres señales de una secuencia. Los pictogramas indican etapas, lugares o momentos.
    for i, parte in enumerate(partes):
        centro = 139 + 221 * i
        x = centro - 104
        lienzo.box(x, 66, 208, 170, claros[i], 13)
        if i < 2:
            lienzo.arrow(centro + 39, 54, centro + 178, 54, gris, 3)
        if numero == 15:
            if i == 0:
                lienzo.box(centro - 29, 35, 58, 39, blanco, 4, azul, 3)
                lienzo.path(f"M{centro-19} 45 h18 v20 h20", "none", azul, 4)
                lienzo.dot(centro + 19, 65, 4, azul)
            if i == 1:
                lienzo.arrow(centro - 24, 54, centro + 24, 54, verde, 6)
            if i == 2:
                lienzo.box(centro - 27, 30, 54, 54, violeta, 4)
                lienzo.box(centro - 20, 41, 40, 17, blanco, 3)
                lienzo.dot(centro + 15, 70, 4, blanco)
        elif numero in (4, 12, 14):
            lienzo.box(centro - 31, 28, 62, 54, colores[i], 8)
            lienzo.line(centro - 20, 40, centro + 20, 40, blanco, 3)
            lienzo.text(
                centro,
                69,
                (
                    ["17:30", "18:00", "Acta"][i]
                    if numero == 4
                    else ["L", "M", "V"][i] if numero == 12 else ["I", "II", "III"][i]
                ),
                18,
                blanco,
                True,
                53,
            )
        else:
            lienzo.dot(centro, 54, 26, colores[i])
            lienzo.text(centro, 62, str(i + 1), 25, blanco)
        lienzo.lines(centro, 113, parte["label"], 184, 58, 22, colores[i], True, 2)
        lienzo.lines(centro, 182, parte["detail"], 182, 88, 21, tinta, True, 3)


def lectura8(clave):
    numero = int(clave)
    ficha = _fichas()[numero]
    esquema = ficha["diagram"]
    partes = esquema["items"]
    lienzo = SVG((numero - 1) % 5)
    lienzo.box(16, 12, 688, 238, blanco, 17)
    referencias = {
        20: "Llegada a Lima · Detalles de la imagen",
        21: "Y el Perú, ¿qué? · Recorrido por el mural",
        22: "Rutsí · Motivos y tentativa",
        23: "El zorro y el ratón · Dos episodios",
        24: "Abraham Valdelomar · 22 de agosto de 1913",
        25: "Paco Yunque · Págs. 24 a 30",
        26: "El vencedor · Págs. 6 a 8",
        27: "Aves sin nido · Primera parte, capítulos II y III",
        28: "Aves sin nido · Segunda parte",
        29: "A mi hermano Miguel · Pág. 83",
        30: "Trilce XXVIII · Págs. 41 y 42",
        31: "El buque negro · Págs. 13 a 15",
        32: "Un viaje · Págs. 2 y 5 a 7",
        33: "Los secretos · Págs. 134 a 136 y 139 a 140",
        34: "Comentarios reales · Proemio al lector",
        35: "El alacrán de fray Gómez · Págs. 8 a 10",
        36: "Las abejas · Págs. 2 a 5",
        40: "Pisco · De la carta a El buque negro",
    }
    if numero == 13:
        _tiempos(lienzo)
    elif numero == 17:
        _marcas(lienzo, ficha["table"])
    elif numero == 18:
        _porcentajes(lienzo)
    elif numero == 19:
        _marcadores(lienzo)
    elif numero in referencias:
        _hojas(lienzo, partes, referencias[numero])
    elif numero in (1, 5, 6, 7, 8, 9, 10, 11, 16, 37, 38, 39, 41, 42):
        _doble(lienzo, partes, numero)
    else:
        _ruta(lienzo, partes, numero)
    lienzo.cap(esquema["title"])
    return lienzo.out()
