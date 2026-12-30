"""Verificación de PDF peruanos y catálogos para el lector nativo de Kantu."""
from pathlib import Path
from urllib.parse import urlsplit
import json,hashlib,re,shutil
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'content/peru'
CACHE=ROOT/'tmp/colecciones'
BUNDLES=SRC/'obras';BUNDLES.mkdir(exist_ok=True)
DEST=ROOT/'out/assets/archivo'
DEST.mkdir(exist_ok=True,parents=True)
def sha(path):
 with path.open('rb')as h:return hashlib.file_digest(h,'sha256').hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=1)+'\n')
def index(txt):
 return [[1,x.split(' ',1)[1],int(x.split(' ',1)[0])] for x in txt.split('|')]
def register():
 import pymupdf as fitz
 data={p.stem:read(p) for p in sorted(CACHE.glob('*.json'))}
 catalog={row.split('|',1)[0]:row.split('|')[1:] for row in (SRC/'catalogo_pdfs.txt').read_text().strip().splitlines() if row.strip()}
 toc={
 'minp0':'8 Contenido|10 Presentación|12 Retos y perfil de egreso|20 Enfoques transversales|30 Competencias y capacidades|38 Estándares de aprendizaje',
 'minp1':'8 Contenido|10 El programa curricular|13 El nivel de primaria|73 Personal Social|111 Educación Física|131 Arte y Cultura|146 Comunicación|180 Castellano como segunda lengua|206 Inglés|232 Matemática|273 Ciencia y Tecnología|304 Educación Religiosa|322 Competencias transversales|344 Glosario|361 Bibliografía',
 'minp7':'3 Áreas curriculares|31 Desarrollo Personal, Ciudadanía y Cívica|43 Ciencias Sociales|61 Educación Física|78 Arte y Cultura|90 Comunicación|109 Castellano como segunda lengua|128 Inglés|147 Matemática|177 Ciencia y Tecnología|195 Educación para el Trabajo|202 Educación Religiosa|214 Competencias transversales|222 Aprendizaje autónomo|227 Glosario',
 'pac1':'6 El museo|10 Representaciones escultóricas|21 Spondylus|25 Qero',
 'pac3':'6 Índice y presentación|7 Introducción|11 Actividades textiles|13 Telar de cintura|16 Técnicas textiles|21 Quipu inca|22 Taller de quipu|28 Diseños|36 Dibujo lineal|37 Acsu|41 Tatuajes|46 Bibliografía',
 'pac8':'6 Artistas|10 Representaciones de animales|16 Cántaro|19 Botellas escultóricas|28 Plato de estilo inca|34 El ídolo|36 Mandala',
 }
 unis={e['url']:i for i,e in enumerate(read(ROOT/'content/admision/exams.json'))}
 order={'Patrimonio y creación':1,'Historia y diversidad':2,'Currículo y orientación':3,'Exámenes y claves':4,'Datos del Perú':5,'Educación inclusiva':6}
 output=[]
 for k,x in data.items():
  if k not in catalog and not k.startswith(('adm','educ')):continue
  path=CACHE/(k+'.pdf')
  assert path.stat().st_size==x['size'] and sha(path)==x['sha256'],k
  assert x['url'].startswith('https://') and x['source'].startswith('https://'),k
  if k in catalog:
   title,intro,subjects=catalog[k]
   x.update(name=title,intro=intro,subjects=subjects.split('~') if subjects else [])
  elif k.startswith('educ'):
   x['name']=x['name'].replace(' - Guía','').replace(': ',' · ').replace('(CEBE)- Guía','(CEBE)').strip()
   if k=='educ34':x['name']='Citas y referencias'
   x['intro']='Material para la formación en Educación. Revisa sus orientaciones y plantea cómo adaptar una actividad para que participe todo el grupo.' if k!='educ34' else 'Identifica autoría, fecha, título y procedencia en los ejemplos. Aplica la guía a las fuentes de un trabajo de investigación.'
   x['subjects']=['Educación']
  if k.startswith('pac'):
   x['group']='Patrimonio y creación'
  if k.startswith('inter') and k not in ['inter96','inter123']:x['grades']=list(range(7,12))
  with fitz.open(path) as doc:
   assert len(doc)==x['pages'] and not doc.needs_pass,k
   if k in toc:x['toc']=index(toc[k])
   elif k.startswith('adm'):x['toc']=[r for r in x.get('toc',[]) if 1<=r[2]<=len(doc) and re.search('[a-zA-Záéíóú]{4}',r[1]) and len(r[1])<=96]
   else:x['toc']=[]
   if k.startswith(('inei','educ','inter')):
    seen=set()
    for i in range(min(len(doc),13)):
     lines=doc[i].get_text().splitlines()
     if 'índice' not in seen and any(re.fullmatch(r'(?i)índice(?: general)?|contenido(?:s)?|tabla de contenido',line.strip()) for line in lines):x['toc'].append([1,'Índice',i+1]);seen.add('índice')
     if 'presenta' not in seen and any(re.fullmatch(r'(?i)presentación|introducción',line.strip()) for line in lines):x['toc'].append([1,'Presentación del estudio',i+1]);seen.add('presenta')
    if k.startswith('inei'):
     x['org']='Instituto Nacional de Estadística e Informática'
     full=' '.join(' '.join(doc[i].get_text()for i in range(min(8,len(doc)))).split())
     m=re.search(r'(?i)La información contenida en este documento puede ser reproducida total o parcialmente.{0,136}?Instituto Nacional de Estadística e Informática[.]?',full)
     if m:
      x['permission']=m.group()
      x['pdf']='archivo/'+path.name
      if not (DEST/path.name).exists():shutil.copyfile(path,DEST/path.name)
     x['toc'].sort(key=lambda r:r[2])
   if not x['toc']:x['toc']=[[1,'Inicio',1]]
   assert all(1<=r[2]<=len(doc) for r in x['toc']),k
  x['id']='pub_'+k;x['title']=x.pop('name');x['size']=int(x['size'])
  x['ref']='estante/'+k+'.pdf'
  x['file']='estante-'+k+'-'+x['sha256'][:10]+'.pdf'
  output.append(x)
 output.sort(key=lambda x:(order.get(x['group'],100),unis.get(x['url'],500),x['id']))
 assert len({v['sha256']for v in output})==len(output)
 write(BUNDLES/'peru.json',output)
 print('Publicaciones peruanas',len(output),'páginas',sum(d['pages']for d in output),'MB',round(sum(d['size'] for d in output)/1e6,2),'incluidas',sum('pdf'in d for d in output))
def attach(data,out):
 shelf=[d for f in sorted(BUNDLES.glob('*.json')) for d in read(f)]
 from edicion_peru import edicion_en_castellano
 shelf=edicion_en_castellano(shelf)
 data['shelf']=shelf
 entries=data['downloads']
 native={k:dict(v) for k,v in entries.items()}
 for d in shelf:
  if 'pdf' in d:continue
  ref=d['ref'];assert ref not in native
  native[ref]={k:d[k] for k in ['size','sha256','file','url']}
  if d.get('browser'):native[ref]['browser']=d['browser']
 for k,d in native.items():
  assert d['file']==Path(d['file']).name and k.endswith('.pdf') and d['size']>0 and re.fullmatch('[0-9a-f]{64}',d['sha256'])
  assert d['url'].startswith('https://') and not urlsplit(d['url']).username
 assert len({d['file']for d in native.values()})==len(native)
 write(out/'descargas.json',native)
if __name__=='__main__':register()
