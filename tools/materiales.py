"""Inventaría materiales y permite reponerlos con la edición correspondiente de Kantu.

También admite un ZIP de solo materiales. La fuente de verdad es el índice del
repositorio. Nunca se ejecuta código ni se instalan APK al recuperar materiales.
"""
from __future__ import annotations
from pathlib import Path
import argparse
import contextlib
import hashlib
import json
import os
import re
import tempfile
import zipfile

RAIZ = Path(__file__).resolve().parents[1]
DESTINO = RAIZ / 'out/assets'
INDICE = RAIZ / 'content/materiales.json'
# El paquete histórico es inmutable. Los dos suplementos del repositorio
# conservan por separado las pistas y videoclases añadidas durante quinto.
BASE_QUINTO = '01fc07f3c0c592d9a2e7a7a96e9035fb70d23763facf8cc10c8625cfdcc0f498'
SUPLEMENTOS = ('Kantu-Materiales-Nuevos.zip', 'Kantu-Materiales-Cierre-5to.zip')
CARPETAS = {
    'archivo': {'.pdf'}, 'atlas': {'.jpg', '.jpeg', '.png', '.webp'},
    'cuadernos': {'.pdf'}, 'libros': {'.pdf'}, 'laminas': {'.pdf', '.png', '.jpg'},
    'videos': {'.mp4'}, 'voces': {'.ogg'}, 'escucha': {'.ogg'}, 'media': {'.png', '.webp', '.jpg'}
}

def comprobar_nombre(nombre):
    if not re.fullmatch(r'[a-z]+/[a-zA-Z0-9_.-]+', nombre):
        raise ValueError(f'Ruta no permitida en el inventario de materiales: {nombre}')
    grupo, archivo = nombre.split('/')
    if archivo.startswith('.') or Path(archivo).suffix not in CARPETAS.get(grupo, set()):
        raise ValueError(f'Tipo no permitido: {nombre}')
    ruta = DESTINO / nombre
    if ruta.is_symlink() or ruta.parent.is_symlink() or not ruta.resolve().is_relative_to(DESTINO.resolve()):
        raise ValueError(f'Destino no válido: {nombre}')
    return ruta

def huella(ruta):
    with ruta.open('rb') as flujo:
        return hashlib.file_digest(flujo, 'sha256').hexdigest()

def inventariar():
    indice = {}
    for grupo, extensiones in CARPETAS.items():
        archivos = sorted(p for p in (DESTINO / grupo).iterdir() if p.suffix.lower() in extensiones)
        if not archivos:
            raise ValueError(f'Falta el contenido de {grupo}')
        for ruta in archivos:
            nombre = ruta.relative_to(DESTINO).as_posix()
            comprobar_nombre(nombre)
            if not ruta.is_file() or not ruta.stat().st_size:
                raise ValueError(f'Archivo vacío o pendiente: {nombre}')
            indice[nombre] = [ruta.stat().st_size, huella(ruta)]
    temporal = INDICE.with_suffix('.part')
    temporal.write_text(json.dumps(indice, indent=1, ensure_ascii=False, sort_keys=True) + '\n')
    temporal.replace(INDICE)

def leer_indice():
    indice = json.loads(INDICE.read_text(encoding='utf-8'))
    grupos = set()
    for nombre, (tamano, suma) in indice.items():
        comprobar_nombre(nombre)
        grupos.add(nombre.split('/')[0])
        if not 0 < tamano < 2**31 or not re.fullmatch('[a-f0-9]{64}', suma):
            raise ValueError(f'Índice no válido para {nombre}')
    if grupos != CARPETAS.keys():
        raise ValueError('El inventario de materiales está incompleto.')
    return indice

def reponer(archivo, ruta, nombre, tamano, suma):
    entrada = archivo.getinfo('assets/' + nombre)
    if entrada.file_size != tamano:
        raise ValueError(f'El tamaño de {nombre} corresponde a otra edición.')
    ruta.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.NamedTemporaryFile(dir=ruta.parent, delete=False) as temporal:
        destino = Path(temporal.name)
    try:
        resumen = hashlib.sha256()
        pendiente = tamano
        with archivo.open(entrada) as original, destino.open('wb') as salida:
            while bloque := original.read(1024 * 1024):
                pendiente -= len(bloque)
                if pendiente < 0:
                    raise ValueError(f'El archivo {nombre} supera el tamaño previsto.')
                resumen.update(bloque)
                salida.write(bloque)
        if pendiente or resumen.hexdigest() != suma:
            raise ValueError(f'El archivo {nombre} no coincide con el inventario de esta edición.')
        os.replace(destino, ruta)
    finally:
        destino.unlink(missing_ok=True)

def origenes(archivo, indice, pila):
    inicial = pila.enter_context(zipfile.ZipFile(archivo))
    esperadas = {'assets/' + nombre for nombre in indice}
    presentes = {f.filename for f in inicial.infolist() if not f.is_dir()}
    if esperadas <= presentes:
        # Un APK completo también incluye la interfaz, fichas y otros archivos.
        return dict.fromkeys(esperadas, inicial)
    if huella(Path(archivo)) != BASE_QUINTO:
        raise ValueError('El paquete está incompleto y no corresponde al respaldo de avance-5to.')
    if 'content/materiales.json' in presentes:
        previo = json.loads(inicial.read('content/materiales.json'))
        presentes.remove('content/materiales.json')
        if presentes != {'assets/' + nombre for nombre in previo} or any(
            indice.get(nombre) != datos for nombre, datos in previo.items()
        ):
            raise ValueError('El inventario de avance-5to no coincide con los recursos reutilizados.')
    fuentes = dict.fromkeys(presentes, inicial)
    carpeta = RAIZ / 'docs/relevo/descargas'
    sumas = {nombre: sha for sha, nombre in (
        fila.split() for fila in (carpeta / 'SHA256SUMS.txt').read_text().splitlines()
    )}
    for nombre in SUPLEMENTOS:
        ruta = carpeta / nombre
        if huella(ruta) != sumas[nombre]:
            raise ValueError(f'La suma SHA-256 del suplemento {nombre} no coincide.')
        suplemento = pila.enter_context(zipfile.ZipFile(ruta))
        for entrada in suplemento.infolist():
            if entrada.is_dir():
                continue
            if entrada.filename in fuentes:
                raise ValueError(f'Material duplicado en los respaldos: {entrada.filename}')
            fuentes[entrada.filename] = suplemento
    if fuentes.keys() != esperadas:
        raise ValueError('La base y los suplementos no cubren exactamente el inventario actual.')
    return fuentes

def verificar(archivo=None):
    indice = leer_indice()
    faltan = []
    with contextlib.ExitStack() as pila:
        fuentes = origenes(archivo, indice, pila) if archivo else None
        for nombre, (tamano, suma) in indice.items():
            ruta = comprobar_nombre(nombre)
            if ruta.is_file() and ruta.stat().st_size == tamano and huella(ruta) == suma:
                continue
            if fuentes is None:
                faltan.append(nombre)
            else:
                reponer(fuentes['assets/' + nombre], ruta, nombre, tamano, suma)
    if faltan:
        raise SystemExit(f'Hay {len(faltan)} materiales pendientes. El primero es {faltan[0]}.\n'
                         'Ejecuta python tools/materiales.py --desde /ruta/al/archivo.apk')
    total = sum(fila[0] for fila in indice.values())
    print(f'{len(indice)} materiales verificados ({total / 1e6:.1f} MB).')
    return indice

def principal():
    parser = argparse.ArgumentParser(description=__doc__)
    accion = parser.add_mutually_exclusive_group()
    accion.add_argument('--desde', type=Path, help='APK o ZIP completo de esta edición, o ZIP base de avance-5to con los suplementos del repositorio')
    accion.add_argument('--inventariar', action='store_true', help='Solo para preparar una edición nueva')
    accion.add_argument('--paquete', type=Path, help='Exportar una copia ZIP de los materiales inventariados')
    args = parser.parse_args()
    if args.inventariar:
        inventariar()
    indice = verificar(args.desde)
    if args.paquete:
        with zipfile.ZipFile(args.paquete, 'x', compression=zipfile.ZIP_STORED) as paquete:
            for nombre in indice:
                paquete.write(DESTINO/nombre, 'assets/'+nombre)

if __name__ == '__main__':
    principal()
