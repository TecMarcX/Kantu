"""Obtiene solo los cuadernillos públicos que necesita la prueba del lector."""
from pathlib import Path
from urllib.parse import urlsplit
import sys, tempfile, shutil
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

RAIZ=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(RAIZ/'tools'))
from colecciones import sha,read,CACHE,BUNDLES,SRC

def preparar(destino=CACHE):
    destino.mkdir(parents=True,exist_ok=True)
    obras={f['id']:f for p in BUNDLES.glob('*.json') for f in read(p)}
    registros=read(SRC/'planillas.json')
    with requests.Session() as sesion:
        sesion.mount('https://',HTTPAdapter(max_retries=Retry(total=3,backoff_factor=1,
            status_forcelist=[429,502,503,504],allowed_methods=['GET'])))
        for serie in registros:
            obra=obras[serie['doc']]
            identificador=obra['id'].removeprefix('pub_')
            if not identificador.isalnum():raise ValueError(identificador)
            ruta=destino/(identificador+'.pdf')
            if not ruta.is_file():
                origen=urlsplit(obra['url'])
                if origen.scheme!='https' or not origen.hostname.endswith(('.gob.pe','.edu.pe')):
                    raise ValueError('Revisa el enlace institucional de '+identificador)
                with tempfile.TemporaryDirectory(dir=destino)as temporal:
                    copia=Path(temporal)/ruta.name
                    with sesion.get(obra['url'],stream=True,timeout=(10,40))as respuesta:
                        respuesta.raise_for_status()
                        with copia.open('wb')as salida:
                            for trozo in respuesta.iter_content(65536):
                                salida.write(trozo)
                                if salida.tell()>obra['size']:raise ValueError('El PDF de la institución cambió de tamaño.')
                    if copia.stat().st_size!=obra['size'] or sha(copia)!=serie['fingerprint']:
                        raise ValueError('El contenido publicado difiere de la edición de '+identificador)
                    shutil.move(copia,ruta)
            if sha(ruta)!=serie['fingerprint'] or serie['fingerprint']!=obra['sha256']:
                raise ValueError('Revisa la copia local de '+identificador)
            print(serie['name'],'·',serie['length'],'preguntas · archivo verificado')

if __name__=='__main__':preparar()
