"""Esquemas de deliberación, garantías y evaluación de servicios de 5.º."""
from functools import lru_cache
import json
from pathlib import Path

from figures import A, B, SVG, gray, ink, white

FONDO = '#F7FAFD'
BORDE = '#CCD9E5'
TONOS = (A[0], A[2], A[1])

@lru_cache(maxsize=1)
def temas():
    base = Path(__file__).resolve().parents[1]
    return {t['id'][-2:]: t for t in json.loads((base / 'content/peru/series/g11dpp.json').read_text())}

def paneles(d, partes):
    for i, parte in enumerate(partes):
        x = 38 + 218 * i
        tono = TONOS[i]
        d.box(x, 38, 207, 195, FONDO, 14, BORDE, 1)
        d.box(x, 38, 207, 51, tono, 14)
        d.lines(x + 103.5, 62, parte['label'], 188, 46, 22, white, True, 2)
        d.lines(x + 103.5, 157, parte['detail'].rstrip('.'), 188, 105, 21, ink, True, 4)

def filas(d, partes):
    for i, parte in enumerate(partes):
        y = 29 + 71 * i
        tono = TONOS[i]
        d.box(33, y, 654, 62, FONDO, 9, BORDE, 1)
        d.box(33, y, 206, 62, tono, 9)
        d.lines(136, y + 29, parte['label'], 188, 50, 21, white, True, 2)
        d.lines(465, y + 28, parte['detail'], 425, 52, 21, ink, True, 2)

def secuencia(d, partes):
    for i, parte in enumerate(partes):
        x = 35 + 220 * i
        tono = TONOS[i]
        if i:
            d.arrow(x - 58, 51, x + 70, 51, gray, 2)
        d.dot(x + 103, 51, 23, tono)
        d.text(x + 103, 60, i + 1, 23, white, w=40)
        d.box(x, 84, 207, 148, FONDO, 13, BORDE, 1)
        d.lines(x + 103, 112, parte['label'], 183, 50, 21, tono, True, 2)
        d.line(x + 49, 144, x + 159, 144, tono, 1.5)
        d.lines(x + 103, 184, parte['detail'], 183, 76, 20, ink, True, 3)

def barras(d, filas_barra, maximo, nota, umbral=None):
    x0, ancho = 248, 307
    if umbral is not None:
        d.text(x0 + ancho * umbral / maximo, 39, 'Meta mínima', 17, A[3], w=160)
    for i, (etiqueta, dato, leyenda) in enumerate(filas_barra):
        y = 81 + 54 * i
        tono = TONOS[i]
        d.text(42, y + 6, etiqueta, 22, ink, w=183, align='start')
        d.box(x0, y - 12, ancho, 26, FONDO, 8, BORDE, 1)
        d.box(x0, y - 12, ancho * dato / maximo, 26, tono, 8)
        d.text(632, y + 6, leyenda, 20, tono, w=129)
    if umbral is not None:
        x = x0 + ancho * umbral / maximo
        d.line(x, 47, x, 218 if len(filas_barra) == 3 else 156, A[3], 1.8)
    d.text(360, 233, nota, 18, gray, w=630)

def transitos(d):
    barras(d, (('Zona 1', 3, '3 por 100'), ('Zona 2', 4, '4 por 100')), 4,
           'Frecuencias relativas de los tránsitos observados')

def canales(d):
    barras(d, (('Digital', 9, '9 de 10'), ('Presencial', 6, '6 de 10')), 10,
           'Se comparan respuestas recibidas antes de decidir', 8)

def tabla(d, encabezados, cuerpo, señal=None):
    xs = (126, 352, 549)
    for x, encabezado in zip(xs, encabezados, strict=True):
        d.lines(x, 49, encabezado, 181, 44, 19, ink, True, 2)
    for i, fila in enumerate(cuerpo):
        y = 99 + i * 54
        d.box(33, y - 22, 654, 44, FONDO, 10, BORDE, 1)
        for j, (x, texto) in enumerate(zip(xs, fila, strict=True)):
            logro = señal == (i, j)
            if logro:
                d.box(x - 81, y - 16, 162, 34, B[1], 8)
            d.text(x, y + 7, texto, 21, A[1] if logro else ink, w=180)

def zona(d):
    tabla(d, ('Plan', 'Bolsas menos en total', 'Menos en zona priorizada'),
          (('A', '20', '7'), ('B', '17', '15'), ('Metas mínimas', '10', '12')), (1, 2))

def cronologia(d):
    x0, escala = 61, 7.47
    datos = (
        ('Orientar', 0, 10, A[0]), ('Revisar', 10, 20, A[2]),
        ('Espera', 20, 70, A[3]), ('Responder', 70, 80, A[1]),
    )
    for titulo, principio, fin, tono in datos:
        x = x0 + escala * principio
        largo = escala * (fin - principio)
        d.box(x, 103, largo, 51, tono, 0)
        d.text(x + largo/2, 135, f'{fin - principio} min', 22, white, w=largo-10)
        d.text(x + largo/2, 76, titulo, 17, tono, w=largo-4)
    for minuto, hora in ((0, '9:00'), (10, '9:10'), (20, '9:20'), (70, '10:10'), (80, '10:20')):
        x = x0 + escala * minuto
        d.line(x, 161, x, 174, gray, 1.3)
        d.text(x, 198, hora, 19, gray, w=67)

def recorridos(d):
    x0, ancho = 55, 610
    inicio = x0
    for i, (datos, titulo) in enumerate(((24, 'A tiempo'), (6, 'Tarde'), (10, 'Sin cierre'))):
        ancho_segmento = ancho * datos / 40
        d.box(inicio, 78, ancho_segmento, 68, TONOS[i], 0)
        centro = inicio + ancho_segmento/2
        d.text(centro, 108, titulo, 21, white, w=ancho_segmento-10)
        d.text(centro, 134, datos, 19, white, w=ancho_segmento-10)
        inicio += ancho_segmento
    d.text(360, 47, '40 recorridos de prueba', 25, ink)
    d.text(360, 191, '24/30 = 80 % entre concluidos', 23, A[2], w=600)
    d.text(360, 223, '24/40 = 60 % de todos los intentos', 23, A[0], w=600)

def condiciones(d):
    tabla(d, ('Tipo de trámite', 'Antes', 'Después'),
          (('Con adjunto', '10/20 · 50 %', '6/12 · 50 %'),
           ('Simple', '9/10 · 90 %', '18/20 · 90 %'),
           ('Total agrupado', '19/30 · ≈ 63 %', '24/32 · 75 %')))

def objetivo(d):
    barras(d, (('Algún mensaje', 15, '15 de 18'), ('Respuesta útil', 7, '7 de 18'),
               ('Meta útil', 15, '15 de 18')), 18,
           'La meta exige ocho respuestas útiles adicionales', 15)

ESPECIALES = {
    '04': transitos, '07': canales, '08': zona, '13': cronologia,
    '14': recorridos, '15': condiciones, '16': objetivo,
}

def participa11(codigo):
    """Devuelve un esquema que conserva el criterio de cada ficha."""
    numero = f'{int(codigo):02}'
    d = SVG((int(numero)-1)//4)
    d.box(20, 14, 680, 239, white, 20)
    diagrama = temas()[numero]['diagram']
    if numero in ESPECIALES:
        ESPECIALES[numero](d)
    elif numero in {'06', '09'}:
        secuencia(d, diagrama['items'])
    elif MODOS[numero] in {'mapa', 'flujo'}:
        paneles(d, diagrama['items'])
    else:
        filas(d, diagrama['items'])
    d.cap(diagrama['title'])
    return d.out()


MODOS = {'01': 'mapa', '02': 'comparar', '03': 'acuerdo', '04': 'criterios', '05': 'criterios', '06': 'flujo', '07': 'comparar', '08': 'comparar', '09': 'flujo', '10': 'mapa', '11': 'flujo', '12': 'mapa', '13': 'tiempo', '14': 'comparar', '15': 'comparar', '16': 'acuerdo'}
