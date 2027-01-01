"""Edición digital de la colección de literatura peruana, con sus fuentes."""
from catalog import PERU, rd
import re

def dividir(texto,limite):
 """Agrupa párrafos sin cortar las estrofas breves. Los párrafos extensos se cortan por oración."""
 tramo=''
 for parrafo in texto.strip().split('\n\n'):
  if not parrafo.strip():continue
  if tramo and len(tramo)+len(parrafo)>limite:
   yield tramo
   tramo=''
  while len(parrafo)>limite:
   corte=max(parrafo.rfind(marca,0,limite)for marca in ('. ','? ','! ','\n'))
   if corte<limite//2:corte=parrafo.rfind(' ',0,limite)
   if corte<0:corte=limite-1
   yield parrafo[:corte+1].rstrip()
   parrafo=parrafo[corte+1:].lstrip()
  tramo+=('\n\n' if tramo else '')+parrafo
 if tramo:yield tramo

def catalogo():
 anteriores=rd(PERU/'lecturas.json')
 for d in anteriores:
  d['orientacion']='En familia' if d['id'] in ('lecpaco','lecvaldelomar') else 'Secundaria'
  d['genero']='Discurso' if d['id']=='lecpra' else 'Cuento' if d['id'] in ('lecpaco','lecvaldelomar') else 'Tradición'
  d['secciones']=[['',d.pop('text')]]
  if 'es.wikisource.org' in d['url']:d['licencia']='https://creativecommons.org/licenses/by-sa/4.0/deed.es'
 lecturas=anteriores[:3]
 extras=[]
 for fila in (PERU/'guia_lecturas.txt').read_text().splitlines():
  if not fila:continue
  if fila[0]=='@':
   autor=fila[1:];continue
  clave,titulo,genero,orientacion,descripcion,pregunta,guia=fila.split('|')
  fuente=rd(PERU/'literatura'/(clave+'.json'))
  assert fuente and fuente['url'].startswith('https://') and fuente['credits'],clave
  assert all(u.startswith('https://') for u in fuente.get('referencias',[]))
  d=dict(id='lec'+clave,title=titulo,author=autor,genero=genero,orientacion=orientacion,
         intro=descripcion,challenge=pregunta,guide=guia,**fuente)
  extras.append(d)
 assert set(d['id'][3:] for d in extras)=={r.stem for r in (PERU/'literatura').glob('*.json')}
 lecturas+=extras+anteriores[3:]
 assert len({d['id']for d in lecturas})==len(lecturas)
 for d in lecturas:
  assert all(d.get(k)for k in ('url','credits','title','author','challenge','guide','secciones')),d['id']
  assert re.fullmatch('[a-z0-9]+',d['id'])
  d['palabras']=sum(len(p.split())for t,p in d['secciones'])
  assert d['palabras']>35,d['id']
 return lecturas

def componer(d):
 hojas=[];indice=[];pendientes=[]
 for titulo,cuerpo in d.pop('secciones'):
  if titulo:pendientes.append(titulo)
  if not cuerpo.strip():continue
  nombre=' · '.join(pendientes)
  pendientes.clear()
  indice.append([len(hojas),nombre or ('Inicio' if not hojas else d['title'])])
  for pieza in dividir(cuerpo,5000 if not nombre else 3650):
   hojas.append(pieza)
 assert not pendientes and hojas,(d['id'],pendientes)
 d['hojas']=hojas
 d['indiceLibro']=indice
 d['partesLibro']=len(hojas)
 return d

def lectores():
 obras=[componer(d) for d in catalogo()]
 indice=rd(PERU/'indices_lectura.json',{})
 for d in obras:
  if d['id'] in indice:
   edicion=indice[d['id']]
   d.update({k:edicion[k] for k in ('pdf','paginasLibro','toc')})
 return obras

def comprobar_obras(temas,lecturas):
 disponibles={d['id']:d for d in lecturas}
 por_tema={d['id']:d for d in temas}
 for tema in temas:
  if 'readingId' in tema:assert tema['readingId'] in disponibles,(tema['id'],tema['readingId'])
 for t in (PERU/'partes_lectura.tsv').read_text().splitlines():
  if not t.strip():continue
  identificador,clave,parte=t.split()
  tema=por_tema[identificador]
  assert clave==tema.get('readingId') or clave in tema.get('seeAlso',[]),t
  assert 1<=int(parte)<=disponibles[clave]['partesLibro'],t
  saltos=tema.setdefault('partesLectura',{})
  assert clave not in saltos,t
  saltos[clave]=int(parte)

if __name__=='__main__':
 lista=lectores()
 print(len(lista),'lecturas',len({d['author']for d in lista}),'autores',
       sum(d['partesLibro'] for d in lista),'partes',sum(d['palabras']for d in lista),'palabras')
