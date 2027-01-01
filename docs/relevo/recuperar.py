"""Restaura el relevo de quinto y verifica los materiales contra el inventario."""

import argparse
import hashlib
from pathlib import Path, PurePosixPath
import stat
import sys
from zipfile import ZipFile

RAIZ = Path(__file__).resolve().parents[2]
DESCARGAS = RAIZ / "docs/relevo/descargas"
BORRADORES = "Kantu-Borradores-5to.zip"

sys.path.insert(0, str(RAIZ / "tools"))
from materiales import BASE_QUINTO, verificar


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


def principal():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("materiales_originales", type=Path)
    args = cli.parse_args()
    sumas = {}
    for linea in (DESCARGAS / "SHA256SUMS.txt").read_text().splitlines():
        sha, nombre = linea.split()
        sumas[nombre] = sha
    comprobar_huella(args.materiales_originales, BASE_QUINTO)
    comprobar_huella(DESCARGAS / BORRADORES, sumas[BORRADORES])
    restaurar_borradores(DESCARGAS / BORRADORES)
    verificar(args.materiales_originales)


if __name__ == "__main__":
    principal()
