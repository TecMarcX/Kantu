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
 'bank':'admision/questions','schools':'admision/universities','exams':'admision/exams','standards':'colegio/competencias',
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
for movie in data['videos']:
    target=out/(movie['path']+'.json');target.parent.mkdir(parents=True,exist_ok=True)
    def spoken(s):
        return s.replace('×',' por ').replace('÷',' entre ').replace('−',' menos ').replace(' + ',' más ').replace(' = ',' igual a ').replace('°C',' grados Celsius').replace('S/ ','soles, ').replace('%',' por ciento')
    target.write_text(js([spoken(step) for step in movie['steps']]))
for form in data['forms']:
    source=Path('content/peru/claves')/(form['doc'].removeprefix('pub_')+'.txt')
    if source.is_file():
        form['solutions']=[]
        for i,row in enumerate(source.read_text().splitlines()):
            n,letter,title,solution=row.split('|')
            assert int(n)==i+1 and letter==form['key'][i] and len(solution)>95,(form['doc'],n)
            form['solutions'].append([title,solution])
data['school']+=data.pop('extra')
data['school']+=data.pop('math')
from catalog import merge_school, guides
data["school"]=merge_school(data["school"])
comprobar_obras(data["school"],data["readings"])
from edicion_peru import referencias_en_espanol
for clave in ("college","bank"):referencias_en_espanol(data[clave])
from idiomas import copywords, audio_examples
data["vocab"]=copywords()
data['phrases']=audio_examples(data['school'])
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
