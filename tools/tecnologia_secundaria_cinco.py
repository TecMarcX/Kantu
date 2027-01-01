"""Esquemas acotados, recuentos y flujos para diseño tecnológico de 5.º."""
from functools import lru_cache
import json
from math import cos, radians, sin
from pathlib import Path

from figures import A, B, SVG, gray, ink, white

FONDO = '#F7FAFD'
LINEA = '#CDD8E2'
EJE = '#51697B'
COLORES = (A[0], A[2], A[1])

@lru_cache(maxsize=1)
def temas():
    ruta = Path(__file__).resolve().parents[1] / 'content/peru/series/g11ctt.json'
    return {tema['id'][-2:]: tema for tema in json.loads(ruta.read_text())}

def base(numero):
    d = SVG((int(numero) - 1) // 6)
    d.box(20, 14, 680, 239, white, 20)
    return d

def cota(d, x, y, fin, valor):
    d.line(x, y, fin, y, EJE, 1.3)
    for marca in (x, fin):
        d.line(marca, y - 5, marca, y + 5, EJE, 1.3)
    d.text((x + fin) / 2, y - 6, valor, 16, EJE, True, 170)

def tarjetas(d, items):
    for i, item in enumerate(items):
        x = 31 + i * 224
        tono = COLORES[i]
        d.box(x, 33, 210, 203, FONDO, 14, LINEA, 1)
        d.box(x, 33, 210, 50, tono, 14)
        d.lines(x + 105, 57, item['label'], 185, 46, 22, white, True, 2)
        d.lines(x + 105, 156, item['detail'], 180, 111, 23, ink, True, 4)

def registro(d, items):
    for i, item in enumerate(items):
        y = 26 + i * 72
        d.box(34, y, 652, 64, FONDO, 10, LINEA, 1)
        d.box(34, y, 182, 64, COLORES[i], 10)
        d.lines(125, y + 30, item['label'], 159, 52, 22, white, True, 2)
        d.lines(450, y + 30, item['detail'], 430, 54, 22, ink, True, 2)

def compresion(d):
    for i, (modelo, recorrido, fuerza) in enumerate((('A', 4, 10), ('B', 8, 5))):
        x = 50 + 344 * i
        tono = COLORES[i]
        d.text(x + 138, 49, f'Modelo {modelo} · 0,04 J', 22, tono)
        d.line(x + 35, 177, x + 240, 177, EJE, 3)
        altura = recorrido * 9
        alto = 177 - altura
        puntos = [(x + 77 + k * 20, alto if k % 2 == 0 else 176) for k in range(7)]
        d.path('M'+' L'.join(f'{a} {b}' for a, b in puntos), 'none', tono, 3)
        d.box(x + 72, alto - 10, 130, 9, tono, 3)
        d.line(x + 222, alto, x + 222, 176, EJE, 1.8)
        d.line(x + 216, alto, x + 228, alto, EJE, 1.8)
        d.line(x + 216, 176, x + 228, 176, EJE, 1.8)
        d.text(x + 259, (alto + 177) / 2 + 6, f'{recorrido} mm', 17, EJE, w=77)
        d.text(x + 138, 217, f'{fuerza} N de fuerza media', 20, tono, w=280)

def caja(d):
    d.text(182, 40, 'Superior', 21, A[0])
    d.box(110, 52, 144, 96, B[0], 0, A[0], 2)
    d.box(158, 67, 49, 62, white, 3, A[0], 1)
    d.text(300, 102, '8 cm', 17, EJE)
    d.text(182, 170, 'Frontal', 21, A[0])
    d.box(110, 180, 144, 72, B[0], 0, A[0], 2)
    d.text(182, 219, '12 cm', 20, A[0])
    d.text(300, 219, '6 cm', 17, EJE)
    d.line(362, 30, 362, 231, LINEA, 2)
    d.text(526, 40, 'Detalle de la holgura', 21, A[2], w=275)
    d.box(416, 63, 220, 26, B[2], 5, A[2], 1)
    d.text(526, 82, 'Tapa', 17, A[2])
    d.box(474, 138, 104, 69, B[2], 12, A[2], 2)
    d.text(526, 179, 'Réplica', 18, A[2])
    d.line(605, 89, 605, 138, EJE, 2)
    d.line(598, 89, 612, 89, EJE, 2)
    d.line(598, 138, 612, 138, EJE, 2)
    d.text(625, 122, '2 cm reales', 16, EJE, w=110)

def rueda(d):
    cx, cy, radio = 191, 132, 90
    d.dot(cx, cy, radio, B[1], A[1], 2)
    d.dot(cx, cy, radio * 8 / 9, 'none', A[1], 1)
    for angulo in range(0, 360, 45):
        direccion = radians(angulo)
        c, s = cos(direccion), -sin(direccion)
        d.dot(cx + c * 80, cy + s * 80, 4, A[1])
        d.text(cx + c * 113, cy + s * 106 + 5, f'{angulo}°', 18, A[1], w=54)
    d.dot(cx, cy, 4, ink)
    d.line(cx, cy, cx + 80, cy, EJE, 1.5)
    for y, texto, dato in ((64, 'Diámetro del disco', '9 cm en papel'),
                          (128, 'Radio de la pista', '4 cm en papel'),
                          (192, 'Paso de giro', '45°')):
        d.box(344, y - 26, 326, 54, FONDO, 11, LINEA, 1)
        d.text(363, y + 7, texto, 17, ink, w=164, align='start')
        d.text(653, y + 7, dato, 19, A[1], w=123, align='end')

def intervalos(d, numero):
    escalas = {
        '04': ((-1, 10), (('Permitida', 1, 10, False), ('Inicial', -1, 9, False), ('Tras ajuste', 1, 9, False))),
        '09': ((2, 6), (('Permitida', 3, 5, False), ('Observada', 2, 6, False))),
        '15': ((20, 23), (('Permitida', 20, 23, True), ('21 ± 1 mm', 20, 22, False), ('22 ± 1 mm', 21, 23, False))),
    }
    (menor, mayor), filas = escalas[numero]
    x0, x1 = 258, 649
    medir = lambda valor: x0 + (x1 - x0) * (valor - menor) / (mayor - menor)
    for valor in range(menor, mayor + 1):
        if mayor - menor > 7 and valor not in {-1, 1, 5, 9, 10}:
            continue
        x = medir(valor)
        d.line(x, 43, x, 203, LINEA, 1)
        d.text(x, 229, f'{valor}', 17, EJE, w=45)
    d.text(690, 229, 'mm', 15, EJE, w=35)
    for i, (titulo, inicio, fin, abierto) in enumerate(filas):
        y = 74 + i * (62 if len(filas) == 3 else 80)
        tono = COLORES[i]
        d.text(45, y + 7, titulo, 22, tono, w=185, align='start')
        d.line(medir(inicio), y, medir(fin), y, tono, 5)
        d.dot(medir(inicio), y, 7, tono)
        d.dot(medir(fin), y, 7, white if abierto else tono, tono, 2)

def barras(d, numero):
    datos = {
        '05': (10, [('A · plano', 10), ('A · inclinado', 8), ('B · plano', 9), ('B · inclinado', 9)]),
        '11': (5, [('Horario', 5), ('Antihorario', 2)]),
        '16': (24, [('A primero', 18), ('B segundo', 22), ('B primero', 19), ('A segundo', 21)]),
        '23': (10, [('A · tranquila', 10), ('A · activa', 7), ('B · tranquila', 9), ('B · activa', 8)]),
    }
    total, filas = datos[numero]
    for i, (nombre, cantidad) in enumerate(filas):
        y = 216 / (len(filas) + 1) * (i + 1) + 10
        segundo = nombre.startswith('B') or nombre == 'Antihorario'
        tono = COLORES[int(segundo)]
        d.text(43, y + 6, nombre, 21, ink, w=178, align='start')
        d.box(233, y - 12, 352, 25, FONDO, 8, LINEA, 1)
        d.box(233, y - 12, 352 * cantidad / total, 25, tono, 8)
        d.text(646, y + 6, f'{cantidad}/{total}', 20, tono, w=91)

def paralaje(d):
    d.text(360, 45, 'Lectura con el disco inmóvil', 24, ink)
    for i, (x, lectura) in enumerate(((109, '88°'), (360, '90°'), (611, '92°'))):
        tono = COLORES[i]
        d.dot(x, 78, 13, tono)
        d.line(x, 96, 360, 146, tono, 2)
        if i == 1:
            d.box(x - 68, 112, 136, 27, white, 6)
        d.text(x, 119 if i != 1 else 132, 'Lateral' if i != 1 else 'Perpendicular', 17, tono, w=154)
        d.box(x - 45, 194, 90, 38, tono, 8)
        d.text(x, 220, lectura, 21, white)
    d.dot(360, 148, 6, ink)
    d.line(140, 171, 580, 171, EJE, 2)
    for x in range(160, 561, 40):
        d.line(x, 172, x, 179, EJE, 1.5)

def clasificar(d):
    nodos = (
        (46, '50 entradas', '4 dudosas', '46 planas'),
        (263, 'Abertura menor', '16 angostas', '30 continúan'),
        (480, 'Abertura mayor', '18 medianas', '12 anchas'),
    )
    for i, (x, titulo, primera, segunda) in enumerate(nodos):
        tono = COLORES[i]
        d.box(x, 49, 194, 141, FONDO, 12, LINEA, 1)
        d.text(x + 97, 82, titulo, 20, tono, w=178)
        d.box(x + 16, 94, 162, 35, tono, 9)
        d.text(x + 97, 118, primera, 18, white, w=151)
        d.text(x + 97, 160, segunda, 19, ink, w=171)
        if i < 2:
            d.arrow(x + 198, 154, x + 215, 154, EJE, 1.6)
    d.text(360, 225, '4 + 16 + 18 + 12 = 50 piezas registradas', 22, ink, w=612)

def estados(d):
    nodos = ((134, 'Disponible'), (360, 'Prestado'), (586, 'En revisión'))
    for i, (x, estado) in enumerate(nodos):
        d.box(x - 91, 74, 182, 68, COLORES[i], 13)
        d.text(x, 115, estado, 22, white, w=167)
    d.arrow(228, 107, 263, 107, EJE, 2)
    d.arrow(454, 107, 489, 107, EJE, 2)
    d.text(246, 62, 'Entregar', 16, ink, w=111)
    d.text(472, 62, 'Recibir', 16, ink, w=111)
    d.path('M 586 143 V 207 H 134', 'none', EJE, 2)
    d.arrow(134, 207, 134, 149, EJE, 2)
    d.text(360, 193, 'Verificar las partes y liberar', 22, EJE, w=470)

def tiempos(d):
    x0, paso = 218, 52
    for minuto in (0, 2, 4, 6, 8):
        x = x0 + paso * minuto
        d.line(x, 41, x, 216, A[3] if minuto == 6 else LINEA, 2 if minuto == 6 else 1)
        d.text(x, 238, f'10:0{minuto}', 17, A[3] if minuto == 6 else EJE, w=92)
    d.text(x0 + paso * 6, 34, 'Hora límite', 17, A[3], w=135)
    for y, titulo, inicio, fin, tono in (
        (83, 'A · Kit 1', 0, 4, COLORES[0]), (123, 'A · Kit 2', 4, 8, COLORES[0]),
        (167, 'B · Kit 1', 0, 4, COLORES[2]), (207, 'B · Kit 2', 0, 4, COLORES[2]),
    ):
        d.text(46, y + 5, titulo, 21, ink, w=151, align='start')
        d.box(x0 + paso * inicio, y - 13, paso * (fin - inicio), 24, tono, 7)

def tablero(d):
    x0, escala = 108, 28
    ancho = 18 * escala
    d.box(x0, 98, ancho, 99, FONDO, 8, EJE, 1.5)
    d.text(360, 46, 'Rótulo visible fuera de las fichas', 22, ink, w=610)
    for i in range(3):
        x = x0 + (2 + i * 5) * escala
        d.box(x, 104, 4 * escala, 65, B[i], 5, COLORES[i], 1.5)
        d.text(x + 2 * escala, 145, '4 cm', 23, COLORES[i])
        if i < 2:
            d.text(x + 4.5 * escala, 190, '1', 17, EJE)
    d.text(x0 + escala, 189, '2 cm', 16, EJE, w=54)
    d.text(x0 + ancho - escala, 189, '2 cm', 16, EJE, w=54)
    cota(d, x0, 220, x0 + ancho, '18 cm reales')

ESPECIALES = {
    '02': compresion, '03': caja, '08': rueda, '10': paralaje,
    '14': clasificar, '19': estados, '20': tiempos, '21': tablero,
}

def tecnologia11(codigo):
    """Devuelve el SVG para un código de dos cifras."""
    codigo = f'{int(codigo):02}'
    tema = temas()[codigo]
    modo = MODOS[codigo]
    d = base(codigo)
    if codigo in ESPECIALES:
        ESPECIALES[codigo](d)
    elif modo == 'intervalo':
        intervalos(d, codigo)
    elif modo == 'ensayos':
        barras(d, codigo)
    elif modo in {'recursos', 'medicion'}:
        registro(d, tema['diagram']['items'])
    else:
        tarjetas(d, tema['diagram']['items'])
    d.cap(tema['diagram']['title'])
    return d.out()


MODOS = {'01': 'criterios', '02': 'corte', '03': 'vistas', '04': 'intervalo', '05': 'ensayos', '06': 'recursos', '07': 'criterios', '08': 'rueda', '09': 'intervalo', '10': 'medicion', '11': 'ensayos', '12': 'recursos', '13': 'criterios', '14': 'flujo', '15': 'intervalo', '16': 'ensayos', '17': 'medicion', '18': 'recursos', '19': 'flujo', '20': 'tiempo', '21': 'vistas', '22': 'criterios', '23': 'ensayos', '24': 'recursos'}
