"""Restaura el relevo de quinto y verifica los materiales contra el inventario."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import sys
from zipfile import ZipFile

RAIZ = Path(__file__).resolve().parents[2]
DESCARGAS = RAIZ / "docs/relevo/descargas"
ORIGINAL = "01fc07f3c0c592d9a2e7a7a96e9035fb70d23763facf8cc10c8625cfdcc0f498"
BORRADORES = "Kantu-Borradores-5to.zip"
NUEVOS = "Kantu-Materiales-Nuevos.zip"

sys.path.insert(0, str(RAIZ / "tools"))
from materiales import comprobar_nombre, huella, leer_indice, reponer, verificar


def comprobar_huella(archivo, esperada):
    with archivo.open("rb") as flujo:
        suma = hashlib.file_digest(flujo, "sha256").hexdigest()
    if suma != esperada:
        raise ValueError(f"La suma SHA-256 de {archivo.name} difiere de la del relevo")


def restaurar_borradores(archivo):
    copiados = 0
    diferencias = []
    with ZipFile(archivo) as paquete:
        vistos = set()
        for entrada in paquete.infolist():
            if entrada.is_dir():
                continue
            relativa = PurePosixPath(entrada.filename)
            destino = RAIZ / relativa
            modo = entrada.external_attr >> 16
            if (
                not relativa.parts or relativa.parts[0] != "tmp"
                or ".." in relativa.parts
                or relativa in vistos
                or stat.S_ISLNK(modo)
                or not destino.resolve().is_relative_to(RAIZ / "tmp")
                or destino.is_symlink()
            ):
                raise ValueError(f"Ruta fuera del respaldo de edición: {relativa}")
            vistos.add(relativa)
            datos = paquete.read(entrada)
            if destino.exists():
                if destino.read_bytes() != datos:
                    diferencias.append(str(relativa))
                continue
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(datos)
            if modo & 0o100:
                destino.chmod(0o755)
            copiados += 1
    print(f"{copiados} archivos de autoría recuperados.")
    for ruta in diferencias:
        print(f"Se conservó el archivo local con cambios: {ruta}")


def restaurar_materiales(base, altas):
    indice = leer_indice()
    with ZipFile(base) as inicial, ZipFile(altas) as extras:
        originales = {i.filename for i in inicial.infolist() if not i.is_dir()}
        nuevas = {i.filename for i in extras.infolist() if not i.is_dir()}
        nombre_indice = "content/materiales.json"
        if nombre_indice in originales:
            previo = json.loads(inicial.read(nombre_indice))
            originales.remove(nombre_indice)
            if (
                originales != {"assets/" + nombre for nombre in previo}
                or any(indice.get(nombre) != ficha for nombre, ficha in previo.items())
            ):
                raise ValueError("El inventario original no coincide con los materiales reutilizados")
        esperadas = {"assets/" + nombre for nombre in indice}
        if (originales & nuevas) or (originales | nuevas) != esperadas:
            raise ValueError("Los dos ZIP deben coincidir con el inventario de esta revisión")
        copiados = 0
        for nombre, (tamano, suma) in indice.items():
            destino = comprobar_nombre(nombre)
            if destino.is_file() and destino.stat().st_size == tamano and huella(destino) == suma:
                continue
            origen = inicial if "assets/" + nombre in originales else extras
            reponer(origen, destino, nombre, tamano, suma)
            copiados += 1
    print(f"{copiados} materiales restaurados.")
    verificar()


def principal():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("materiales_originales", type=Path)
    args = cli.parse_args()
    sumas = {}
    for linea in (DESCARGAS / "SHA256SUMS.txt").read_text().splitlines():
        sha, nombre = linea.split()
        sumas[nombre] = sha
    comprobar_huella(args.materiales_originales, ORIGINAL)
    comprobar_huella(DESCARGAS / BORRADORES, sumas[BORRADORES])
    comprobar_huella(DESCARGAS / NUEVOS, sumas[NUEVOS])
    restaurar_borradores(DESCARGAS / BORRADORES)
    restaurar_materiales(args.materiales_originales, DESCARGAS / NUEVOS)


if __name__ == "__main__":
    principal()
