"""Procesos de producción, tiempos y acuerdos del taller de 5.º."""
from functools import lru_cache
import json
from pathlib import Path

from figures import SVG, white
from participacion_secundaria_cinco import barras, filas, paneles, secuencia, tabla


@lru_cache(maxsize=1)
def temas():
    base = Path(__file__).resolve().parents[1]
    return {t['id'][-2:]: t for t in json.loads((base / 'content/peru/series/g11ett.json').read_text())}

def taller11(codigo):
    numero = f'{int(codigo):02}'
    d = SVG((int(numero)-1)//4)
    d.box(20, 14, 680, 239, white, 20)
    esquema = temas()[numero]['diagram']
    if numero == '12':
        tabla(d, ('Ciclos', 'Uso único', 'Reutilizable'),
              (('4', '32 g', '37 g'), ('5', '40 g', '40 g'), ('6', '48 g', '43 g')), (2, 2))
    elif numero == '14':
        barras(d, (('Ensayo 1', 60, '9 de 15'), ('Ensayo 2', 80, '16 de 20')), 100,
               'Porcentaje de llegadas sin ayuda. Meta del 75 %.', 75)
    elif numero == '15':
        tabla(d, ('Tarea', 'Comienza', 'Termina'),
              (('Aviso', '9:00', '9:10'), ('Preparación', '9:10', '9:13'),
               ('Invitaciones', '9:13', '9:27')), (2, 2))
    else:
        trazar = {'tiempo': secuencia, 'comparar': filas, 'flujo': paneles}
        trazar[MODOS[numero]](d, esquema['items'])
    d.cap(esquema['title'])
    return d.out()


MODOS = {'01': 'tiempo', '02': 'comparar', '03': 'tiempo', '04': 'comparar', '05': 'tiempo', '06': 'comparar', '07': 'tiempo', '08': 'flujo', '09': 'comparar', '10': 'comparar', '11': 'flujo', '12': 'comparar', '13': 'flujo', '14': 'comparar', '15': 'tiempo', '16': 'flujo'}
