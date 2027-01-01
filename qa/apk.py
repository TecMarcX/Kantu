"""Verificación del material realmente empaquetado y sus referencias internas."""
from pathlib import Path
import sys,hashlib,json,zipfile,re
from collections import Counter
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'tools'))
from indice_inicial import desplegar
path=Path(sys.argv[1]) if len(sys.argv)>1 else base/'dist/Kantu.apk'
strict='--final' in sys.argv
limite=11 if strict else 8 if '--hasta-segundo' in sys.argv else 6 if '--primaria' in sys.argv else 0
def check(url):
 assert re.fullmatch(r'(?:(?:http|https)://)\S+',url),url
def qacheck(q):
 assert q['q'].strip() and (q.get('explanation') or q.get('steps')),(q['q'],list(q))
 if q.get('type','choice')=='choice':
  # Las opciones se barajan al redactar una práctica. La solución debe explicar el dato.
  assert not re.search(r'\b(?:primera|segunda|tercera|última) (?:opción|alternativa)\b',q.get('explanation',''),re.I),(q['q'],q['explanation'])
  assert 0<=q['correct']<len(q['options']) and len(set(q['options']))==len(q['options']),q
 else:assert q['answers'][0].strip(),q
with zipfile.ZipFile(path) as z:
 files={x.filename:x for x in z.infolist() if not x.is_dir()}
 assert 'classes.dex' in files and 'AndroidManifest.xml' in files
 def asset(name):
  s='assets/'+name
  assert s in files and files[s].file_size>0,name
  if name.endswith(('.pdf','.mp4','.ogg')):assert not files[s].compress_type
  return s
 for name in ('index.html','app.js','app.css','data.js','art/portadas.png','art/kantu.svg'):asset(name)
 raw=z.read(asset('data.js')).decode()
 data=json.loads(raw.split('window.KD=',1)[1].rstrip(';\n '))
 data=desplegar(data)
 from locuciones import clave,entradas
 audios=data['locuciones']
 if strict:assert set(audios)==set(entradas(data)),'Faltan audios del curso de Inglés'
 assert len(audios)==len(set(audios.values()))
 assert set('assets/voces/'+k+'.ogg'for k in audios.values())=={n for n in files if n.startswith('assets/voces/')}
 for frase,codigo in audios.items():
  assert codigo==clave(frase),frase
  sonido=asset('voces/'+codigo+'.ogg')
  with z.open(sonido) as fuente:
   cabecera=fuente.read(65)
   assert cabecera.startswith(b'OggS') and b'vorbis' in cabecera,sonido
 print('Expresiones y frases con audio local de Inglés',len(audios))
 for i in data.get('indices',[]):assert json.loads(z.read(asset(i)))
 mapped={}
 manifests=json.loads(z.read(asset('descargas.json')))
 for i in data.get('fragments',[]):
  block=json.loads(z.read(asset(i)).decode())
  for kind,ids in block.items():
   if kind not in mapped:mapped[kind]={e['id']:e for e in data[kind]}
   for key,props in ids.items():mapped[kind][key].update(props)
 from voz_castellana import armar
 indice_voz,textos_voz=armar(data['school'])
 presentes=set()
 codigos=set()
 for tema in data['school']:
  if 'escuchaLocal' in tema or 'dictadoLocal' in tema:
   clave_tema=tema['id']
   pistas=indice_voz[clave_tema]
   assert tema['escuchaLocal']==pistas['escucha'] and tema['dictadoLocal']==pistas['dictado'],clave_tema
   presentes.add(clave_tema)
   codigos.update(pistas['escucha']+pistas['dictado'])
 if strict:
  assert presentes==set(indice_voz),'Faltan lecturas o dictados en castellano'
  assert codigos==set(textos_voz),'Faltan archivos de voz en castellano'
 assert {'assets/escucha/'+h+'.ogg' for h in codigos}=={n for n in files if n.startswith('assets/escucha/')}
 for h in codigos:
  sonido=asset('escucha/'+h+'.ogg')
  with z.open(sonido) as fuente:
   cabecera=fuente.read(65)
   assert cabecera.startswith(b'OggS') and b'vorbis' in cabecera,sonido
 print('Lecturas y pistas de voz en castellano',len(presentes),len(codigos))
 print('Revisión',path.name,'archivos',len(files),'tamaño',round(path.stat().st_size/1e6,2),'MB')
 ids=set()
 for kind in ('school','college','bank','majors','schools','books','readings','photos','peru','videos','exams','resources','guides','experiments','printed','shelf'):
  for d in data[kind]:
   assert d.get('id') and d['id'] not in ids,(kind,d.get('id'))
   ids.add(d['id'])
   for p in ('image','path','poster','pdf'):
    if p in d:asset(d[p])
   if kind in ('readings','peru','exams','resources','schools'):check(d['url'])
   if kind in ('college','school','bank'):
    for a in d.get('sources',[]):check(a['url'])
   if kind in ('college','school'):
    if kind=='school' or limite>=8:assert len(d['extras'])>=2,d['id']
    for q in [d['quiz']]+d.get('extras',[]):qacheck(q)
    asset('fichas/'+d['id']+'.pdf')
    asset(d['artInfo']['path'] if 'artInfo' in d else data['map'][d['id']]['path'])
    assert len(d['pdfInfo'] if 'pdfInfo' in d else data['pdfindex'][d['id']])==5,d['id']
   if kind=='bank':qacheck(d)
   if kind=='guides':
    assert all(1<=r[2]<=d['pages'] and 1<=r[0]<=6 for r in d['toc']),d['id']
    assert list(dict.fromkeys(t[2] for t in d['toc']))==list(range(1,d['pages']+1)),d['id']
   if kind=='videos':
    voice=json.loads(z.read(asset(d['path']+'.json')))
    assert len(voice)==len(d['steps']) and all(v.strip() for v in voice),d['id']
   if kind=='books':asset('libros/'+d['id']+'.pdf')
   if kind=='shelf':
    check(d['url']);check(d['source'])
    if 'pdf' in d:
     assert d.get('permission') and hashlib.sha256(z.read(asset(d['pdf']))).hexdigest()==d['sha256'],d['id']
    else:assert manifests[d['ref']]['sha256']==d['sha256']
   if kind=='photos':assert hashlib.sha256(z.read(asset(d['image']))).hexdigest()==d['sha256']
 for form in data['forms']:
  item=next(x for x in data['shelf']if x['id']==form['doc'])
  assert form['fingerprint']==item['sha256']
  assert form['last']<=item['pages'] and len(form['key'])==len(form['points'])==form['length']
  assert all(v in form['options']for v in form['key'])
  assert all(0<=p[2]<=p[0]<=form['last'] and 0<=p[1]<1000 for p in form['points'])
 for v in data['vocab']:
  for w in v['items']:asset(w['image'])
 # Esta parte valida el inventario publicado desde el archivo terminado.
 if limite:
  from materiales import leer_indice
  materiales=leer_indice()
  for nombre,(cantidad,suma) in materiales.items():
   clave=asset(nombre)
   assert files[clave].file_size==cantidad,(clave,'tamaño')
   with z.open(clave) as entrada:
    assert hashlib.file_digest(entrada,'sha256').hexdigest()==suma,(clave,'huella')
  print(len(materiales),'materiales del inventario comprobados en el APK')
  assert len(data['glosario'])>=168
  imagenes={d['id']for d in data['photos']}
  for t in data['glosario']:
   assert t['ejemplo'].count('_')==1 and t['palabra'] and t['definicion'],t
   if 'imagen' in t:assert t['imagen'] in imagenes,t['clave']
  if limite>=8:
   assert {d['grade']for d in data['school']}==set(range(1,limite+1)),('Grados inesperados en la edición',limite)
   assert all('pdf' in lectura for lectura in data['readings']) and len(data['readings'])>=101
   portales=[url for grupo in data['bibliotecas']for _,_,url in grupo['portales']]
   assert len(set(portales))>=15
   for url in portales:check(url)
   assert all('solutions' in m and len(m['solutions'])==m['length']for m in data['forms'])
   assert len(data['photos'])>=530
   assert len(data['majors'])>=31 and len(set(d['subject']for d in data['college']))>=52
   assert len(data['college'])>=259
   if strict:
    # El catálogo final debe cubrir todos los cursos, incluso si alguno no
    # aparece en la primera carrera de la aplicación.
    por_curso=Counter(d['subject'] for d in data['college'])
    por_materia=Counter(d['subject'] for d in data['bank'])
    pendientes={k:n for k,n in por_curso.items() if n<20}
    assert not pendientes,('Cursos con menos de 20 temas',pendientes)
    assert len(por_materia)>=19 and min(por_materia.values())>=150,por_materia
    assert por_materia['Inglés']>=150 and len(data['schools'])>=105
    assert len({d['q'].strip() for d in data['bank']})==len(data['bank']),'Enunciados repetidos en Admisión'
    vistas=set()
    for tema in data['college']:
     preguntas=[tema['quiz'],*tema['extras']]
     assert len(tema['sources'])>=2 and len(tema['steps'])>=2,tema['id']
     assert len(tema['_tests'])==len(preguntas),tema['id']
     assert any(p.get('type','choice')=='choice' for p in preguntas),tema['id']
     assert any(p.get('type','choice')!='choice' for p in preguntas),tema['id']
     for pregunta in preguntas:
      enunciado=pregunta['q'].strip()
      assert enunciado not in vistas,('Enunciado universitario repetido',tema['id'],enunciado)
      vistas.add(enunciado)
    print('Cobertura final comprobada en Universidad y Admisión.',len(vistas),'ejercicios universitarios distintos.')
   for clave in ['intro','problem','research','prompt']:
    repetidos=[t[:70]for t,n in Counter(d[clave].strip() for d in data['school']).items() if n>1]
    assert not repetidos,(clave,repetidos[:3])
  for g in range(1,limite+1):
   t=[d for d in data['school'] if d['grade']==g]
   por_competencia=Counter(d['competency']for d in t)
   eje='primary' if g<7 else 'secondary'
   definiciones={f['competency']:f[eje]for f in data['standards']if f.get(eje)}
   assert set(por_competencia)==set(definiciones),(g,'competencias',set(definiciones)^set(por_competencia))
   for d in t:
    assert definiciones[d['competency']]==d['subject'],(d['id'],d['subject'])
    assert len(d['steps'])>=2 and len(d['sections'])>=2 and len(d['sources'])>=2,d['id']
    assert len(d['_tests'])==1+len(d['extras']),d['id']
   assert len({(d['subject'],d['title'])for d in t})==len(t),(g,'tema duplicado en curso')
  primaria=[t for t in data['school']if t['grade']<=6]
  for atributo in ['title','intro','problem','research','prompt']:
   unicos=Counter(t[atributo].strip() for t in primaria)
   repetidos=[k[:110] for k,n in unicos.items() if n>1]
   assert not repetidos,(atributo,repetidos[:3])
  print('Primaria',len(primaria),'temas,',sum(len(d['_tests']) for d in primaria),'preguntas,',len({(d['grade'],d['subject'])for d in primaria}),'combinaciones de curso y grado')
  assert all(not f.startswith(('tmp/','.secrets/')) and not f.endswith(('.jks','.p12','.pass','.pem','.keystore','.part','.tmp.mp4')) for f in files)

 totals={}
 for g in range(1,12):
  a=[d for d in data['school'] if d['grade']==g]
  c=Counter(d['subject'] for d in a)
  if not a and g>limite:continue
  totals[g]=dict(c)
  if g<=limite:assert c and min(c.values())>=20 and len(c)>=(10 if g<=6 else 12),(g,c)
  print(g,len(a),sum(1+len(d['extras']) for d in a),dict(c))
 if limite>=8:
  for m in data['majors']:assert not set(m['courses'])-set(v['subject'] for v in data['college']),m['name']
 print('Unidades',len(data['college']),'en',len({d['subject'] for d in data['college']}),'cursos de carrera. Banco',len(data['bank']),'en',len({q['subject'] for q in data['bank']}),'materias.')
 print('Videos',len(data['videos']),'láminas',len(data['printed']),'fotos',len(data['photos']),'lecturas',len(data['readings']),'estudios',len(data['peru']))
 print('PDF',sum(x.endswith('.pdf') for x in files))
 assert z.testzip()==None
 with path.open('rb') as file:digest=hashlib.file_digest(file,'sha256').hexdigest()
 path.with_suffix('.sha256').write_text(digest+'  '+path.name+'\n')
 print('Archivo y referencias verificados.')
