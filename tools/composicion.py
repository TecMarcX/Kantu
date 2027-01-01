"""Reconstruye la consulta local del INS desde el ejemplar autorizado que incluye la app.

Fuente: Instituto Nacional de Salud, Tablas peruanas de composición de alimentos 2023.
11.ª edición digital, marzo de 2025. ISBN 978-612-310-178-7. Ver pp. 2, 5–12 y 185.
Para regenerar: python tools/composicion.py. Requiere pdftotext y PyMuPDF.
"""
from pathlib import Path
from collections import Counter
import hashlib, json, re, subprocess
import pymupdf

RAIZ = Path(__file__).resolve().parents[1]
CARPETA = RAIZ / 'content/peru'
META = json.loads((CARPETA / 'obras/alimentos_universidad.json').read_text())[0]
TABLAS = RAIZ / 'out/assets' / META['pdf']
CANTIDADES = dict(zip('ABCDEFGHJKLQTU', (198,133,170,49,103,134,38,32,16,8,51,18,88,87)))
PREPARACIONES = {'SE':144, 'SS':377, 'SR':20, 'SB':9, 'SP':17}


def fila(codigo, pagina, nombre, estrato, valores):
    assert len(valores) == 22 and nombre and 16 <= pagina <= 185
    def convertir(x):
        if x == '•':
            # Según la p. 12, dato no reportado o desconocido. Debe diferenciarse de 0.
            return None
        assert re.fullmatch(r'\d+(?:\.\d+)?', x), (pagina, codigo, x)
        return int(x) if x.isdecimal() else float(x)
    return [codigo, pagina, nombre, estrato, *map(convertir, valores)]


def alimentos(paginas):
    """El código de los extremos izquierdo y derecho identifica la misma fila."""
    anterior = Counter()
    for pagina in range(16, 105):
        texto = paginas[pagina-1]
        grupo = texto.split(' - ')[0].split()[-1]
        cuerpo = ' '.join(texto.split()).split('mg mg mg mg µg')[-1].strip()
        patron = re.compile(r'\b'+grupo+r'\s*(\d+)\s+(.+?)\s+'+grupo+r'\s*\1\b')
        for coincidencia in patron.finditer(cuerpo):
            numero, contenido = coincidencia.groups()
            anterior[grupo] += 1
            assert int(numero) == anterior[grupo]
            datos = contenido.split()
            yield fila(grupo+numero, pagina, ' '.join(datos[:-22]), '', datos[-22:])
        resto = patron.sub('', cuerpo).strip()
        assert not resto or resto.lstrip('* ').startswith('Imputado'), (pagina, resto)
    assert anterior == CANTIDADES


def preparaciones(paginas, documento):
    """Un código puede ocupar de una a cinco filas, cada una de un estrato diferente.

    Los códigos se ubican al centro de su bloque. Las calorías identifican la
    ordenada de cada fila. Se comprueba también que coincidan los 21 valores
    consecutivos en la extracción independiente de Poppler.
    """
    for pagina in range(106, 186):
        texto = ' '.join(paginas[pagina-1].split())
        limite = 190 if pagina == 185 else 523
        palabras = [(x,y,w) for x,y,_,_,w,*_ in documento[pagina-1].get_text('words')
                    if 137 < y < limite]
        codigos = sorted((y,w) for x,y,w in palabras if x >= 842 and w.startswith('S'))
        numeros = sorted((y,w) for x,y,w in palabras if x >= 842 and w.isdecimal())
        assert len(codigos) == len(numeros) > 0
        alturas = sorted(y for x,y,w in palabras if 198 < x < 223 and w.isdecimal())
        inicio = 0
        for (y,grupo),(yc,numero) in zip(codigos, numeros):
            assert abs(y-yc) < 5
            fin = min(range(inicio,len(alturas)), key=lambda j: abs((alturas[inicio]+alturas[j])/2-y))
            assert abs((alturas[inicio]+alturas[fin])/2-y) < 5 and fin-inicio < 5
            for h in alturas[inicio:fin+1]:
                nombre = ' '.join(w for x,b,w in palabras if 85.3 <= x < 198 and abs(h-b)<13.6)
                valores = [w for x,b,w in sorted(palabras) if 198 <= x < 842 and abs(h-b)<5]
                estrato = valores.pop()
                assert estrato in 'ABCDE•' and len(valores) == 21
                assert ' '.join(valores) in texto, (pagina, grupo, numero, valores)
                if grupo+numero == 'SS277':
                    nombre = nombre.replace('menestra. sarsa', 'menestra, sarsa')
                # La tabla S omite la columna β caroteno. Conservar el orden de la tabla principal.
                valores.insert(15, '•')
                yield fila(grupo+numero, pagina, nombre, estrato.replace('•',''), valores)
            inicio = fin+1
        assert inicio == len(alturas)


def generar():
    assert hashlib.sha256(TABLAS.read_bytes()).hexdigest() == META['sha256']
    paginas = subprocess.check_output(['pdftotext', '-raw', str(TABLAS), '-']).decode().split('\f')
    with pymupdf.open(TABLAS) as pdf:
        tabla = list(alimentos(paginas)) + list(preparaciones(paginas, pdf))
    esperados = {g+str(i) for g,n in {**CANTIDADES, **PREPARACIONES}.items() for i in range(1,n+1)}
    assert esperados == {r[0] for r in tabla}
    assert len({(r[0],r[3]) for r in tabla}) == len(tabla) == 2228
    assert len({(r[0],r[2]) for r in tabla}) == 1692
    return tabla


if __name__ == '__main__':
    tabla = generar()
    destino = CARPETA / 'composicion.json'
    destino.write_text('[\n'+',\n'.join(json.dumps(v,ensure_ascii=False,separators=(',',':')) for v in tabla)+'\n]\n')
    print('Filas verificadas',len(tabla),'·',destino.stat().st_size,'bytes')
