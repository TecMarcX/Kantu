"""Cuenta el catálogo de la misma aplicación que se instala en Android."""
from collections import Counter
from pathlib import Path
from indice_inicial import desplegar
from plan import areas
import argparse
import json
import zipfile
import unicodedata

RAIZ=Path(__file__).resolve().parents[1]

def orden_alfabetico(fila):
    nombre=unicodedata.normalize('NFD',fila[0].casefold())
    return ''.join(c for c in nombre if not unicodedata.combining(c))

def contar_en(archivo,primaria=False,hasta_segundo=False):
    with zipfile.ZipFile(archivo) as zip_apk:
        texto=zip_apk.read('assets/data.js').decode()
        catalogo=desplegar(json.loads(texto.split('window.KD=',1)[1].rstrip(';\n ')))
        archivos=[x for x in zip_apk.namelist() if x.startswith('assets/') and not x.endswith('/')]
    salida=['# Material disponible en Kantu Perú','',
        'El recuento sale del catálogo que lleva el APK. Un tema es una ficha con una lección, un ejemplo desarrollado y preguntas. Los cursos opcionales también figuran en las tablas.','']
    etapas=[('Primaria',1,6,'ma co ct ps ar ef er tr in cs')]
    grados={t['grade'] for t in catalogo['school']}
    if hasta_segundo:
        assert grados==set(range(1,9)),sorted(grados)
    limite=8 if hasta_segundo else max(grados)
    if not primaria and limite>6:etapas.append(('Secundaria',7,limite,'ma co ct hs dp et ar ef er tr in cs'))
    for etapa,a,b,siglas in etapas:
        fichas=[d for d in catalogo['school'] if a<=d['grade']<=b]
        resumen=Counter((t['subject'],t['grade']) for t in fichas)
        total=Counter(t['grade'] for t in fichas)
        ejercicios=Counter()
        for t in fichas:ejercicios[t['grade']]+=len(t['_tests'])
        columnas=range(a,b+1)
        salida.extend(['## '+etapa,'','| Curso | '+' | '.join(str(g-a+1)+'.º' for g in columnas)+' | Total |',
                       '| :--- | '+' ---: |'*(len(columnas)+1)])
        def fila(titulo,datos):
            return '| '+titulo+' | '+' | '.join(map(str,datos))+' | '+str(sum(datos))+' |'
        for clave in siglas.split():
            nombre=areas[clave]
            salida.append(fila(nombre,[resumen[nombre,g] for g in columnas]))
        assert sum(resumen.values())==sum(resumen[areas[clave],g] for clave in siglas.split() for g in columnas)
        salida.extend([fila('**Temas**',[total[g] for g in columnas]),fila('**Preguntas**',[ejercicios[g] for g in columnas]),''])
    def total(clave):return str(len(catalogo[clave]))
    impresos=catalogo['printed']
    salida+=['## Biblioteca y recursos','',
        f"- {total('glosario')} términos del glosario con ejemplos para marcar y completar en castellano.",
        f"- {total('photos')} imágenes del atlas con procedencia y actividad de observación.",
        f"- {len(impresos)} entradas de láminas e ilustraciones en publicaciones existentes. En {sum(1 for f in impresos if f.get('front') and f.get('back'))} se indica frente y reverso. Varios materiales pertenecen a una misma obra.",
        f"- {total('videos')} videos locales, con texto en pantalla y opción de lectura con la voz compatible de Android.",
        f"- {total('books')} libros universitarios en español, {total('guides')} cuadernos y {total('readings')} lecturas.",
        f"- {total('shelf')} referencias del estante peruano. Hay {sum('pdf' in f for f in catalogo['shelf'])} PDF de este estante incluidos y los demás se solicitan a la fuente al abrirlos.",
        f"- {sum(v.endswith('.pdf') for v in archivos)} archivos PDF integrados, incluidas las fichas de estudio.",
        '','## Admisión','',
        f"- {total('schools')} instituciones o perfiles de admisión y {total('exams')} referencias de exámenes y orientación.",
        f"- {total('bank')} preguntas de práctica en {len(set(v['subject'] for v in catalogo['bank']))} áreas. El banco de práctica y los documentos oficiales se identifican por separado.",
        '', '| Materia | Preguntas |','| :--- | ---: |']
    materias=Counter(v['subject'] for v in catalogo['bank'])
    salida.extend(f'| {nombre} | {n} |' for nombre,n in sorted(materias.items(),key=orden_alfabetico))
    salida.extend([f"| **Total** | **{sum(materias.values())}** |",'','## Universidad',''])
    cursos=Counter(t['subject'] for t in catalogo['college'])
    evaluaciones=Counter()
    for t in catalogo['college']:
        evaluaciones[t['subject']]+=len(t['_tests'])
    salida.extend([
        f"Las {total('majors')} rutas orientativas comparten {len(cursos)} cursos. Cada tema se cuenta una sola vez, aunque se estudie en varias carreras.",
        '', '| Curso | Temas | Ejercicios |','| :--- | ---: | ---: |'])
    salida.extend(f'| {nombre} | {n} | {evaluaciones[nombre]} |' for nombre,n in sorted(cursos.items(),key=orden_alfabetico))
    salida+=[f"| **Total** | **{sum(cursos.values())}** | **{sum(evaluaciones.values())}** |",
        '','La distribución por tema es una adaptación educativa independiente. Las competencias y desempeños de referencia se consultan en los programas curriculares del MINEDU enlazados en las fichas.']
    return '\n'.join(salida)+'\n'

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archivo',type=Path,nargs='?',default=RAIZ/'dist/Kantu.apk')
    alcance=parser.add_mutually_exclusive_group()
    alcance.add_argument('--primaria',action='store_true')
    alcance.add_argument('--hasta-segundo',action='store_true')
    argumentos=parser.parse_args()
    print(contar_en(argumentos.archivo,argumentos.primaria,argumentos.hasta_segundo),end='')
