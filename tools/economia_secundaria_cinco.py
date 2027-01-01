"""Gráficos didácticos de economía para quinto de secundaria."""
from functools import lru_cache
import json
from pathlib import Path

from figures import A, B, SVG, gray, ink, white

PANEL = '#F6F9FC'
BORDE = '#CBD9E5'
TONOS = (A[0], A[2], A[1])

@lru_cache(maxsize=1)
def fichas():
    archivo = Path(__file__).resolve().parents[1] / 'content/peru/series/g11hse.json'
    return {ficha['id'][-2:]: ficha for ficha in json.loads(archivo.read_text())}

def paneles(dibujo, partes):
    for i, elemento in enumerate(partes):
        x = 36 + 219 * i
        tono = TONOS[i]
        dibujo.box(x, 37, 211, 190, PANEL, 13, BORDE, 1)
        dibujo.box(x, 37, 211, 48, tono, 13)
        dibujo.lines(x + 105.5, 59, elemento['label'], 194, 43, 22, white, True, 2)
        dibujo.lines(x + 105.5, 151, elemento['detail'], 184, 108, 23, ink, True, 4)

def filas(dibujo, partes):
    for i, elemento in enumerate(partes):
        y = 30 + 70 * i
        tono = TONOS[i]
        dibujo.box(34, y, 652, 62, PANEL, 9, BORDE, 1)
        dibujo.box(34, y, 204, 62, tono, 9)
        dibujo.lines(136, y + 28, elemento['label'], 189, 48, 22, white, True, 2)
        dibujo.lines(465, y + 28, elemento['detail'], 430, 52, 22, ink, True, 2)

def barras(dibujo, datos, maximo, unidad, limite=None):
    x, largo = 241, 321
    for i, (nombre, valor, mostrado) in enumerate(datos):
        y = 68 + 61 * i
        tono = TONOS[i]
        dibujo.text(42, y + 7, nombre, 23, ink, w=182, align='start')
        dibujo.box(x, y - 14, largo, 28, PANEL, 8, BORDE, 1)
        dibujo.box(x, y - 14, largo * valor / maximo, 28, tono, 8)
        dibujo.text(628, y + 8, mostrado, 21, tono, w=116)
    if limite is not None:
        cantidad, rotulo = limite
        posicion = x + largo * cantidad / maximo
        hasta = 68 + 61 * (len(datos) - 1) + 24
        dibujo.line(posicion, 41, posicion, hasta, A[3], 1.8)
        dibujo.text(posicion, 35, rotulo, 15, A[3], w=210)
    dibujo.text(x, 234, '0', 15, gray, w=30)
    dibujo.text(x + largo, 234, unidad, 16, gray, w=128)

def rutas(dibujo):
    barras(dibujo, (('Ruta A', 4, '4 días'), ('Ruta B', 1, '1 día')), 4, '4 días', (2, 'Máximo de 2 días'))
    dibujo.text(405, 193, 'Mismo arancel en el caso simulado', 22, gray, w=360)

def cadena(dibujo):
    etiquetas = ('Cooperativa', 'Taller peruano', 'Envase')
    valores = (40, 40, 20)
    principio, ancho = 54, 612
    dibujo.text(360, 51, 'Valor bruto de exportación: S/ 100', 25, ink, w=634)
    x = principio
    for i, (nombre, valor) in enumerate(zip(etiquetas, valores, strict=True)):
        bloque = ancho * valor / 100
        dibujo.box(x, 80, bloque, 84, TONOS[i], 0)
        dibujo.text(x + bloque/2, 115, nombre, 22, white, w=bloque-14)
        dibujo.text(x + bloque/2, 145, f'S/ {valor}', 22, white, w=bloque-14)
        x += bloque
    extremo = principio + ancho * .8
    dibujo.path(f'M{principio} 176 V 194 H {extremo} V176', 'none', gray, 2)
    dibujo.text((principio+extremo)/2, 226, 'Valor agregado en el Perú: S/ 80', 22, ink, w=490)

def equilibrio(dibujo):
    barras(dibujo, (
        ('450 piezas', 1800, 'S/ 1 800'), ('600 piezas', 2400, 'S/ 2 400'),
        ('700 piezas', 2800, 'S/ 2 800'),
    ), 3000, 'S/ 3 000', (2400, 'Costo fijo de S/ 2 400'))

def saldo(dibujo):
    dibujo.line(145, 84, 573, 84, gray, 3)
    for i, (x, dia, det1, det2) in enumerate((
        (156, 'Día 10', 'Pago: S/ 7 800', 'Faltan S/ 300 en ese día.'),
        (562, 'Día 25', 'Cobro: S/ 13 650', 'Neto del periodo: S/ 5 850.'),
    )):
        tono = TONOS[i]
        dibujo.dot(x, 84, 10, tono)
        dibujo.text(x, 55, dia, 24, tono, w=176)
        dibujo.box(x - 124, 112, 248, 112, PANEL, 13, BORDE, 1)
        dibujo.text(x, 150, det1, 23, tono, w=226)
        dibujo.lines(x, 193, det2, 218, 54, 21, ink, True, 2)

def intercambio(dibujo):
    barras(dibujo, (
        ('Exportación', 110, '110'), ('Importación', 125, '125'), ('Relación', 88, '88'),
    ), 130, 'Índice 130', (100, 'Base 100'))

def contribuciones(dibujo):
    barras(dibujo, (
        ('Alimentos', 1.6, '1,6 p. p.'), ('Otros rubros', 1.6, '1,6 p. p.'),
        ('Total simulado', 3.2, '3,2 %'),
    ), 3.2, '3,2')

def margen(dibujo):
    barras(dibujo, (
        ('Margen anual', 6, 'S/ 6 mill.'), ('A · Compromiso', 18, 'S/ 18 mill.'),
        ('B · Mantenimiento', 2, 'S/ 2 mill.'),
    ), 18, 'S/ 18 mill.', (6, 'Límite recurrente'))

def cuotas(dibujo):
    xs = [96, 379, 494, 609]
    for x, nombre in zip(xs, ('En soles', 'Mes 1', 'Mes 2', 'Mes 3'), strict=True):
        dibujo.text(x, 56, nombre, 20, ink, w=123)
    for i, fila in enumerate((('Tope', '315', '315', '390'), ('Cuota A', '320', '320', '320'),
                               ('Cuota B', '300', '300', '378'))):
        y = 100 + 55 * i
        dibujo.box(39, y - 23, 642, 44, PANEL, 9, BORDE, 1)
        for j, (x, dato) in enumerate(zip(xs, fila, strict=True)):
            fuera = i == 1 and j in (1, 2)
            if fuera:
                dibujo.box(x - 39, y - 18, 78, 34, B[3], 7)
            dibujo.text(x, y + 6, dato, 22, A[3] if fuera else ink, w=119)

def crecimiento(dibujo):
    x0 = 236
    for texto, y, antes, despues, tono in (
        ('Puestos', 87, 55, 80, TONOS[0]), ('Trabajadores', 158, 50, 62.5, TONOS[1]),
    ):
        inicio = x0 + 4 * antes
        fin = x0 + 4 * despues
        dibujo.text(42, y + 6, texto, 21, ink, w=179, align='start')
        dibujo.line(x0, y, x0 + 400, y, BORDE, 2)
        dibujo.arrow(inicio, y, fin, y, tono, 3)
        dibujo.dot(inicio, y, 5, tono)
        dibujo.text(inicio, y - 17, f'{antes:.0f} %', 18, tono, w=78)
        etiqueta = f'{despues:g}'.replace('.', ',')
        dibujo.text(fin + 10, y + 29, etiqueta+' %', 18, tono, w=88)
    dibujo.text(360, 228, 'Dos medidas sobre poblaciones distintas', 22, gray, w=645)

def costos(dibujo):
    x0, escala = 143, 490/11400
    for y, modelo, privado, comunidad, suma in (
        (91, 'A', 9600, 1800, '11 400'),
        (163, 'B', 10320, 400, '10 720'),
    ):
        dibujo.text(67, y + 12, modelo, 24, ink)
        dibujo.box(x0, y - 15, privado * escala, 39, TONOS[0], 0)
        dibujo.box(x0 + privado * escala, y - 15, comunidad * escala, 39, TONOS[1], 0)
        dibujo.text(x0 + privado * escala / 2, y + 12, f'S/ {privado:,}'.replace(',', ' '), 20, white)
        dibujo.text(x0 + (privado+comunidad)*escala - 2, y - 26, f'Total S/ {suma}', 18, ink, w=170, align='end')
    for x, tono, nombre in ((237, TONOS[0], 'Precio privado'), (462, TONOS[1], 'Costo comunitario')):
        dibujo.dot(x - 58, 224, 7, tono)
        dibujo.text(x + 31, 230, nombre, 17, tono, w=195)

def prevision(dibujo):
    barras(dibujo, (('Ingreso futuro', 960, 'S/ 960'), ('Canasta futura', 924, 'S/ 924')),
           960, 'S/ 960')
    dibujo.text(408, 191, 'Margen: S/ 36 futuros', 22, A[1], w=391)

ESPECIALES = {
    '02': rutas, '03': cadena, '04': equilibrio, '05': saldo,
    '06': intercambio, '07': contribuciones, '08': margen, '10': cuotas,
    '13': crecimiento, '14': costos, '16': prevision,
}

def economia11(codigo):
    """Dibuja los datos y relaciones del ejercicio indicado."""
    numero = f'{int(codigo):02}'
    tema = fichas()[numero]
    dibujo = SVG((int(numero) - 1) // 4)
    dibujo.box(20, 14, 680, 239, white, 20)
    diagrama = tema['diagram']
    if numero in ESPECIALES:
        ESPECIALES[numero](dibujo)
    elif MODOS[numero] in {'criterios', 'flujo'}:
        paneles(dibujo, diagrama['items'])
    else:
        filas(dibujo, diagrama['items'])
    dibujo.cap(diagrama['title'])
    return dibujo.out()


MODOS = {'01': 'criterios', '02': 'flujo', '03': 'cascada', '04': 'comparar', '05': 'cascada', '06': 'indices', '07': 'comparar', '08': 'criterios', '09': 'flujo', '10': 'comparar', '11': 'cascada', '12': 'criterios', '13': 'comparar', '14': 'comparar', '15': 'cascada', '16': 'indices'}
