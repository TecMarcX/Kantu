"""Copia solo recursos estáticos y reúne el catálogo offline sin dependencias de red."""
from pathlib import Path
import json, shutil, subprocess, re, os
base=Path(__file__).resolve().parents[1]
os.chdir(base)
out=base/'out/assets';out.mkdir(parents=True,exist_ok=True);Path('tmp').mkdir(exist_ok=True)
def load(f):return json.loads(f.read_text(encoding='utf-8')) if f.is_file() else []
def js(d):return json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('\u2028','\\u2028').replace('\u2029','\\u2029')
content={
 'school':'colegio/lessons','extra':'peru/ampliacion','college':'universidad/lessons','majors':'universidad/careers',
 'bank':'admision/questions','schools':'admision/universities','sunedu':'admision/sunedu','exams':'admision/exams','standards':'colegio/competencias',
 'books':'biblioteca/books','photos':'peru/atlas','readings':'peru/lecturas','peru':'peru/investigaciones','videos':'peru/videos',
 'forms':'peru/planillas','guides':'peru/cuadernos','resources':'peru/recursos','math':'peru/matematica','map':'peru/ilustraciones',
 'paths':'peru/rutas','pdfindex':'peru/pdfindex','experiments':'peru/experimentos','printed':'peru/laminas','downloads':'peru/descargas'
}
data={k:load(Path('content')/(p+'.json')) for k,p in content.items()}
from ediciones import lectores,comprobar_obras
data['readings']=lectores()
data['bibliotecas']=load(base/'content/peru/bibliotecas.json')
from glosario import glosario
data["glosario"]=glosario(data["photos"])
from colecciones import attach
attach(data,out)
# Consulta del INS. Los registros se cargan bajo demanda al abrir el taller o el volumen.
tabla_ins = next(d for d in data['shelf'] if d['id']=='pub_tablas25')
tabla_ins['composicion'] = load(Path('content/peru/composicion.json'))
assert len(tabla_ins['composicion']) == 2228
notas=load(Path('content/peru/claves/notas.json'))
assert set(notas)<={f['doc'] for f in data['forms']}
for form in data['forms']:
    if form['doc'] in notas:
        registro=notas[form['doc']]
        for campo in ('observaciones','referencias'):
            assert all(1<=int(i)<=form['length'] for i in registro[campo])
            form[campo]=registro[campo]
    source=Path('content/peru/claves')/(form['doc'].removeprefix('pub_')+'.txt')
    if source.is_file():
        form['solutions']=[]
        for i,row in enumerate(source.read_text().splitlines()):
            n,letter,title,solution=row.split('|')
            assert int(n)==i+1 and letter==form['key'][i] and len(solution)>95,(form['doc'],n)
            form['solutions'].append([title,solution])
        assert len(form['solutions'])==form['length'],form['doc']
data['school']+=data.pop('extra')
data['school']+=data.pop('math')
from catalog import merge_school, guides
data["school"]=merge_school(data["school"])
clases_por_video={}
for fila in Path('content/peru/temas_videos.tsv').read_text().splitlines():
    if not fila.strip():continue
    clave,*seleccion=fila.split()
    assert clave not in clases_por_video and seleccion and len(set(seleccion))==len(seleccion),fila
    clases_por_video[clave]=seleccion
temas_por_id={d['id']:d for coleccion in ('school','college','bank') for d in data[coleccion]}
assert set(clases_por_video)=={v['id']for v in data['videos']},'Hay videoclases sin vínculo con una práctica o referencias antiguas.'
for movie in data['videos']:
    movie['lessons']=clases_por_video[movie['id']]
    for clave in movie['lessons']:
        t=temas_por_id[clave]
        assert (movie['zone']!='C' or movie['grade']==t['grade']) and t['subject']in movie['subjects'],(clave,movie['title'])

    target=out/(movie['path']+'.json');target.parent.mkdir(parents=True,exist_ok=True)
    def spoken(s):
        return s.replace('×',' por ').replace('÷',' entre ').replace('−',' menos ').replace(' + ',' más ').replace(' = ',' igual a ').replace('°C',' grados Celsius').replace('S/ ','soles, ').replace('%',' por ciento')
    target.write_text(js([spoken(step) for step in movie['steps']]))
comprobar_obras(data["school"]+data["bank"],data["readings"])
por_obra={d['id']:d for d in data['readings']}
for ejercicio in data['bank']:
    for codigo in ejercicio.get('repasar',[]):
        ficha=temas_por_id[codigo]
        assert ficha.get('problem'),ejercicio['id']
        assert (ficha['subject']=='Inglés')==(ejercicio['subject']=='Inglés'),ejercicio['id']
        ficha.setdefault('retosAdmision',[]).append(ejercicio['id'])
    if not ejercicio.get('readingId'):continue
    libro=por_obra[ejercicio['readingId']]
    assert ejercicio['subject']=='Literatura' and 1<=ejercicio['parteObra']<=libro['partesLibro'],ejercicio['id']
    hoja=libro['hojas'][ejercicio['parteObra']-1]
    marca=ejercicio.pop('pasajeObra')
    indices=[n for n,t in enumerate(filter(bool,hoja.split('\n\n'))) if marca in t]
    assert len(indices)==1,(ejercicio['id'],marca,indices)
    ejercicio['parrafoObra']=indices[0]
    libro.setdefault('pruebaLiteraria',[]).append(ejercicio['id'])
    ejercicio['sources'].insert(0,dict(name=libro['author']+' · '+libro['title'],url=libro['url']))
for libro in por_obra.values():
    assert len(libro.get('pruebaLiteraria',[]))==3,libro['id']
from edicion_peru import referencias_en_espanol
for clave in ("college","bank"):referencias_en_espanol(data[clave])
from idiomas import copywords, audio_examples
data["vocab"]=copywords()
data['phrases']=audio_examples(data['school'])
from locuciones import indice as indice_locuciones
data['locuciones']=indice_locuciones(data)
from voz_castellana import adjuntar as adjuntar_narraciones
adjuntar_narraciones(data['school'])
data["guides"]+=guides()
import hashlib
for k in ('exams','resources'):
    for t in data[k]: t.setdefault('id',k[:4]+'_'+hashlib.sha256(t['url'].encode()).hexdigest()[:14])
# Ordenar las secuencias por unidad, manteniendo la identidad de cada recurso.
standards={d['competency']:d for d in data['standards']}
for d in data['school']:
    if d['competency'] in standards:
        st=standards[d['competency']]
        refs=st['grades'].setdefault(str(d['grade']),[])
        if d['id'] not in refs:refs.append(d['id'])
data['licenses']=[[n,Path(p).read_text()] for n,p in [('Lucide','node_modules/lucide-static/LICENSE'),('DM Sans','web/fonts/dmsans-OFL.txt'),('Lora','web/fonts/lora-OFL.txt'),('Plus Jakarta Sans','web/fonts/plusjakartasans-OFL.txt')]]
data['licenses'].append(['Audios del curso de Inglés','Kantu generó las locuciones de práctica con la voz sintética af_heart de Kokoro 82M, modelo de licencia Apache 2.0. Se incluyen solo los audios de los ejemplos y el vocabulario. Modelo y ficha técnica en https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX'])
data['licenses'].append(['Audios de práctica en castellano','Kantu usa la voz sintética ef_dora de Kokoro 82M para las lecturas de escucha y los dictados en castellano. La pronunciación se preparó en español latinoamericano. El modelo se distribuye bajo la licencia Apache 2.0. En la aplicación se incluyen las grabaciones. Más información en https://huggingface.co/hexgrad/Kokoro-82M'])
from fragmentos import write_packs
print('Bloques locales',write_packs(data,out))
from indice_inicial import compactar,desplegar
inicio=compactar(data)
assert desplegar(inicio)==data,'Pérdida de datos en el índice de inicio'
(out/'data.js').write_text('window.KD='+js(inicio)+';')
print('Datos',','.join(f'{k}={len(v)}' for k,v in data.items()),'KB',round((out/'data.js').stat().st_size/1000))
icons={};missing=set()
for n in sorted(set(Path('web/app/icons.txt').read_text().split())):
    path=Path('node_modules/lucide-static/icons')/(n+'.svg')
    if path.exists():icons[n]=re.sub(r'\s+',' ',path.read_text().split('<svg',1)[1].split('>',1)[1].split('</svg>',1)[0].strip())
    else:missing.add(n)
Path('tmp/missing-icons.txt').write_text(' '.join(sorted(missing)))
from xml.etree import ElementTree
version_android=ElementTree.parse('android/AndroidManifest.xml').getroot().attrib['{http://schemas.android.com/apk/res/android}versionName']
prefix="'use strict';const versionKantu="+js(version_android)+";const svgIcons="+js(icons)+";\n"
Path('tmp/bundle.js').write_text(prefix+'\n'.join(f.read_text() for f in sorted(Path('web/app').glob('*.js'))))
subprocess.run(['node_modules/.bin/esbuild','tmp/bundle.js','--outfile=out/assets/app.js','--target=chrome66','--format=iife','--charset=utf8','--legal-comments=none','--log-level=error'],check=True)
(out/'app.css').write_text('\n'.join(f.read_text() for f in sorted(Path('web/styles').glob('*.css'))))
shutil.copy2('web/index.html',out/'index.html')
for folder in ['art','fonts','media']:
    if (base/'web'/folder).is_dir():shutil.copytree('web/'+folder,out/folder,dirs_exist_ok=True)
shutil.copy2('node_modules/lucide-static/LICENSE',out/'fonts/Lucide-LICENSE.txt')
