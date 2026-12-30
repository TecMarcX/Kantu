"""Repite las comprobaciones de cada curso sin volver a generar la aplicación."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
import sys,os,subprocess,hashlib,json,argparse
RAIZ=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(RAIZ/'tools'))
from catalog import datas

def principal():
    argumentos=argparse.ArgumentParser(description=__doc__)
    argumentos.add_argument('grados',type=int,nargs='+')
    argumentos.add_argument('--procesos',type=int,default=2)
    argumentos.add_argument('--repetir',action='store_true')
    parametros=argumentos.parse_args()
    destino=RAIZ/'tmp/informes'
    destino.mkdir(exist_ok=True,parents=True)
    temas=defaultdict(list)
    for ficha in datas():
        if ficha['zone']=='C' and ficha['grade'] in parametros.grados:
            temas[ficha['grade'],ficha['subject']].append(ficha)
    for grado in parametros.grados:
        assert any(g==grado for g,t in temas),f'No se encontró el grado {grado}.'
    version=hashlib.sha256()
    for archivo in ['out/assets/app.js','out/assets/app.css','qa/curso.py','qa/screens.py']:
        version.update((RAIZ/archivo).read_bytes())
    def probar(clave):
        grado,materia=clave
        ruta=destino/f'{grado}-{materia}.txt'
        previo=ruta.with_suffix('.sha256')
        huella=version.copy()
        huella.update(json.dumps(temas[clave],ensure_ascii=False,sort_keys=True).encode())
        for ficha in temas[clave]:
            for extension,grupo in [('.svg','graficos'),('.pdf','fichas')]:
                huella.update((RAIZ/'out/assets'/grupo/(ficha['id']+extension)).read_bytes())
        if not parametros.repetir and ruta.is_file() and previo.is_file() and previo.read_text()==huella.hexdigest():
            print(grado,materia,'sin cambios',flush=True)
            return True
        resultado=subprocess.run([sys.executable,'qa/curso.py',str(grado),materia],cwd=RAIZ,
            env={**os.environ,'KANTU_LOTE':'1'},capture_output=True,text=True)
        if resultado.returncode or "Flujo verificado {'errors': [], 'n':" not in resultado.stdout:
            print('Error',clave,(resultado.stdout+resultado.stderr)[-750:],flush=True)
            return False
        ruta.write_text(resultado.stdout)
        previo.write_text(huella.hexdigest())
        print(grado,materia,len(temas[clave]),'temas verificados',flush=True)
        return True
    with ThreadPoolExecutor(max_workers=parametros.procesos)as grupo:
        resultados=list(grupo.map(probar,sorted(temas)))
    if not all(resultados):raise SystemExit('Hay cursos pendientes de revisión.')
    print(f'{len(temas)} cursos y {sum(map(len,temas.values()))} fichas revisados en los grados {parametros.grados}.')
if __name__=='__main__':principal()
