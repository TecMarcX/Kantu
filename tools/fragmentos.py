"""Empaqueta las lecturas en grupos pequeños sin descargar datos externos."""
import re,unicodedata,json
from itertools import groupby
from pathlib import Path
from collections import defaultdict
def mini(value):
 return json.dumps(value,ensure_ascii=False,separators=(',',':'))
def norm(value):
 return ''.join(c for c in unicodedata.normalize('NFD',value.lower()) if not unicodedata.combining(c))
def words(lesson):
 parts=[lesson.get(k,'') for k in ('intro','problem','competency','unit','answer','takeaway','audioText')]
 parts.extend(s['title']+' '+s['text'] for s in lesson.get('sections',[]))
 words=re.findall(r"[^\W_]+",norm(' '.join(parts)))
 return ' '.join(dict.fromkeys(k for k in words if len(k)>2 or any(c.isdigit() for c in k)))
def write_packs(data,out):
 folder=out/'packs';folder.mkdir(exist_ok=True)
 keep={'photos':'id title author intro area image location keys','videos':'id title zone grade subjects keys intro duration poster path lessons','school':'id grade subject title unit plus','college':'id grade subject title unit','bank':'id subject topic q level','readings':'id title intro author url subjects grade area zone genero orientacion palabras partesLibro pruebaLiteraria','shelf':'id title zone type org date subjects group ref size pages url grades pdf'}
 inventory=[];search=[];keys={};index=defaultdict(dict)
 def put(obj):
  rel='packs/p%04d.json'%len(inventory)
  path=out/rel
  block=mini(obj)
  path.write_text(block)
  assert path.stat().st_size<=700000,(path,path.stat().st_size)
  inventory.append(rel)
  return len(inventory)-1
 for kind in keep:
  lessons=kind in ('school','college')
  collection=data[kind];fields=set(keep[kind].split())
  strips=set();parts=defaultdict(list)
  for d in collection:
   if kind=='readings':
    # Los títulos de los capítulos se consultan sin abrir el contenido del libro.
    indice_obra=' '.join(dict.fromkeys(n for _,n in d['indiceLibro'] if n))
    index['lecturas'][d['id']]=norm(' '.join((d['intro'],d['genero'],indice_obra)))
   if lessons:
    index[d['grade']][d['id']]=words(d)
    d['_tests']=[e.get('type','choice') for e in [d['quiz']]+d.get('extras',[])]
    fields.add('_tests')
   grupo=d['id'] if kind=='shelf' and d.get('composicion') else d.get('subject')
   parts[(d.get('grade'),grupo)].append(d)
  for g,rows in parts.items():
   # La tabla del INS viaja sola para no cargar 2228 filas al abrir otros PDF.
   stride=25 if lessons else (1 if kind=='readings' or rows[0].get('composicion') else 90)
   for i in range(0,len(rows),stride):
    piece=rows[i:i+stride]
    record={}
    for d in piece:
     if kind=='readings':
      # Cada lectura lleva índice propio. Se pueden abrir libros de miles de páginas
      # sin cargar en el teléfono el texto entero ni enviarlo por el puente de una vez.
      paginas=d.pop('hojas')
      segmentos=[];grupo=[];tamano=0
      for j,pagina in enumerate(paginas):
       medida=len(mini(pagina).encode())+1
       if grupo and tamano+medida>225000:
        segmentos.append([j-len(grupo),put({'readings':{d['id']:{'hojas':grupo}}})])
        grupo=[];tamano=0
       grupo.append(pagina);tamano+=medida
      if segmentos:
       segmentos.append([len(paginas)-len(grupo),put({'readings':{d['id']:{'hojas':grupo}}})])
       d['segmentos']=segmentos
      else:d['hojas']=grupo
     omit=set(d)-fields
     strips.update(omit)
     record[d['id']]={k:d.pop(k) for k in sorted(omit)}
     if lessons:
      record[d['id']]['artInfo']=data['map'].pop(d['id'])
      record[d['id']]['pdfInfo']=data['pdfindex'].pop(d['id'])
    number=put({kind:record})
    for d in piece:d['_pack']=number
  if lessons: strips.update(('artInfo','pdfInfo'))
  keys[kind]=sorted(strips)
 for g,items in index.items():
  seq=list(items.items())
  for n in range(0,len(seq),360):
   part=dict(seq[n:n+360])
   search.append('packs/s%04d.json'%len(search));(out/search[-1]).write_text(mini(part))
 assert not data['map'] and not data['pdfindex']
 data.update(detailFields=keys,fragments=inventory,indices=search)
 files=set(inventory+search)
 for file in folder.glob('*.json'):
  if file.relative_to(out).as_posix() not in files:file.unlink()
 return len(files)
