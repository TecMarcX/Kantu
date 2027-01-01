"""Guías visuales para la escucha crítica y el diálogo de segundo de secundaria."""
from functools import lru_cache as conservar
from json import loads as leer
from pathlib import Path as Ruta
from figures import SVG as Lienzo, ink as tinta, blue as azul, mint as verde, violet as morado, white as blanco

colores = (azul, morado, verde)
fondos = ('#e7f1fd', '#f1eafd', '#e1f6f0')
preguntas = (
    '¿Se contaron personas o ingresos?',
    '¿Qué seguía abierto a las cinco y media?',
    '¿Algún local podría figurar en las dos listas?',
    '¿Qué se observó y en qué fecha?',
    '¿Qué evidencia probaría que ya funcionan?',
    '¿Coinciden el periodo y la fecha de difusión?',
    '¿Con qué meta se está comparando el resultado?',
    '¿Se comprobó lo que la pregunta da por hecho?',
    '¿Qué otro cambio podría explicar el aumento?',
    '¿Qué condición desapareció al cortar la frase?',
    '¿Qué se puede afirmar de cada persona?',
    '¿Qué información le falta a quien solo escucha?',
    '¿Qué motivo explica la nueva firma?',
    '¿Qué ocurrió antes de la espera en el andén?',
    '¿Qué verbo permite imaginar el movimiento?',
    '¿Quién barre las hojas en realidad?',
    '¿Qué pistas anticipan la maqueta?',
    '¿Qué decisión se mantiene en las dos versiones?',
    '¿Cómo dialogan el pasado y el presente?',
    '¿Podría orientarse quien llega por primera vez?',
    '¿Quiénes pueden ir al conversatorio?',
    '¿El caso explica el tema o solo comparte el lugar?',
    '¿Qué parte del argumento se acepta?',
    '¿Qué información falta si se retira el afiche?',
    '¿Cómo corregir la fecha sin acusar a nadie?',
    '¿Se pueden seguir los turnos desde cada lugar?',
    '¿En qué momento cambia el ritmo del ave?',
    '¿Qué sabe quien escucha antes de ver la pluma?',
    '¿Se busca información o se expresa una duda?',
    '¿Qué acción añade cada frase?',
    '¿Caben las tres actividades en diez minutos?',
    '¿Qué propuesta falta confirmar en el plenario?',
    '¿Qué opción se había dejado fuera?',
    '¿Hasta dónde se sostiene la analogía?',
    '¿Se busca trasladar una reunión o cerrar el club?',
    '¿Qué se acordó y qué queda por elegir?',
    '¿Cuántas pruebas independientes hay?',
    '¿Las fuentes se refieren a la misma situación?',
    '¿Se contaron solicitudes o libros publicados?',
    '¿Qué prioridades se pueden proponer?',
    '¿La invitación ofrece motivos o genera culpa?',
    '¿Qué prueba mostrará si se entiende la secuencia?'
)


@conservar(maxsize=1)
def _esquemas():
    ruta = Ruta(__file__).resolve().parents[1] / 'content/peru/series/g08coo.json'
    return {int(ficha['id'][-2:]): ficha['diagram'] for ficha in leer(ruta.read_text(encoding='utf-8'))}


def _voces(lienzo, datos):
    for i, fila in enumerate(datos):
        x, y = (127 + i*233, 160)
        lienzo.box(x-110, 82, 220, 158, blanco, 19)
        lado = 1 if i == 1 else -1
        lienzo.path(f'M{x+lado*40} 236 L{x+lado*80} 236 L{x+lado*77} 255 Z', blanco)
        lienzo.lines(x, y-40, fila['label'], 194, 57, 23, colores[i], True, 2)
        lienzo.lines(x, y+27, fila['detail'], 197, 80, 21, tinta, False, 3)


def _contraste(lienzo, datos):
    for i, fila in enumerate(datos[:2]):
        x = 181 + i*358
        lienzo.box(x-163, 77, 326, 98, blanco, 16)
        lienzo.text(x, 107, fila['label'], 23, colores[i], w=298)
        lienzo.lines(x, 141, fila['detail'], 298, 53, 21, tinta, False, 2)
        lienzo.line(x, 173, x, 193, colores[i], 4)
    lienzo.box(66, 190, 588, 69, blanco, 18)
    lienzo.text(188, 233, datos[2]['label'], 22, verde, w=214)
    lienzo.line(303, 202, 303, 247, verde, 3)
    lienzo.lines(475, 224, datos[2]['detail'], 316, 59, 21, tinta, False, 2)


def _trama(lienzo, datos):
    for i, fila in enumerate(datos):
        x = 126 + 234*i
        lienzo.box(x-109, 83, 218, 166, blanco, 16)
        if i:
            lienzo.arrow(x-127, 112, x-97, 112, tinta, 3)
        lienzo.dot(x, 108, 19, colores[i])
        lienzo.text(x, 115, i+1, 22, blanco)
        lienzo.text(x, 154, fila['label'], 22, colores[i], w=198)
        lienzo.lines(x, 199, fila['detail'], 196, 81, 21, tinta, False, 3)


def _lista(lienzo, datos, grupo):
    for i, fila in enumerate(datos):
        y = 102 + 62*i
        lienzo.box(26, y-28, 668, 56, blanco, 16)
        if grupo == 4:
            # Marcas de voz esquemáticas, sin representar una grabación.
            for j, alto in enumerate((5, 12, 17, 9, 5)):
                lienzo.line(44+j*7, y-alto, 44+j*7, y+alto, colores[i], 4)
        elif grupo == 6:
            lienzo.dot(51, y-3, 12, fondos[i], colores[i], 3)
            lienzo.line(60, y+7, 70, y+17, colores[i], 4)
        else:
            lienzo.dot(57, y, 17, colores[i])
            lienzo.text(57, y+7, i+1, 21, blanco)
        lienzo.text(189, y+8, fila['label'], 23, colores[i], w=205)
        lienzo.lines(492, y, fila['detail'], 374, 52, 22, tinta, False, 2)


def oralidad_dos(clave):
    numero = int(clave)
    esquema = _esquemas()[numero]
    grupo = (numero-1)//6
    lienzo = Lienzo((0, 2, 4, 1, 3, 0, 1)[grupo])
    titulo = 'Orden de los hechos en la historia de Julia' if numero == 14 else esquema['title']
    lienzo.text(360, 48, titulo, 29, tinta, w=654)
    datos = esquema['items']
    if grupo == 2:
        orden = [datos[1], datos[0], datos[2]] if numero == 14 else datos
        _trama(lienzo, orden)
    elif numero in (7, 9, 11, 21, 23, 31, 33, 34, 35, 38, 39, 41):
        _contraste(lienzo, datos)
    elif numero in (8, 10, 12, 19, 20, 24, 26, 32, 36, 40):
        _voces(lienzo, datos)
    else:
        _lista(lienzo, datos, grupo)
    lienzo.cap(preguntas[numero-1])
    return lienzo.out()
