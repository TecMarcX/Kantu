"""Alcance de idioma. Se preservan las referencias de investigación de cada autor."""
# Se conservan en el catálogo de trabajo, aparte del APK, las traducciones y los
# materiales cuyo propósito principal es enseñar lenguas distintas al castellano.
OTRAS_EDICIONES={'pub_'+clave for clave in (
 'len01 len02 len03 len05 len10 len11 div08 doc05 pac4 litb3529 litb3530'.split()+
 ['litb35'+str(numero) for numero in range(67,85)])}
def edicion_en_castellano(filas):
 return [fila for fila in filas if fila['id'] not in OTRAS_EDICIONES]
def ajustar_referencias(temas):
 for tema in temas:
  if tema.get('document') in OTRAS_EDICIONES:
   tema.pop('document',None)
   tema.pop('docPage',None)
  if 'seeAlso' in tema:
   tema['seeAlso']=[clave for clave in tema['seeAlso'] if clave not in OTRAS_EDICIONES]
 return referencias_en_espanol(temas)

from pathlib import Path
from urllib.parse import urlsplit,unquote,quote
import json,re
apoyos=json.loads((Path(__file__).resolve().parents[1]/'content/peru/apoyos_castellano.json').read_text())
# Las referencias originales de cada autor quedan en los documentos de trabajo.
# En la aplicación se ofrecen lecturas en castellano pertinentes para el tema.
def lectura_castellana(fuente):
 enlace=urlsplit(fuente["url"])
 servidor=enlace.hostname
 if re.search('inglés|english',fuente.get('name',''),re.I):return False
 if servidor in {'www.scratchfoundation.org','www.scratchjr.org','www.postgresql.org','en.scratch-wiki.info','manual.audacityteam.org','ocw.mit.edu','en.wikipedia.org'}:return False
 if servidor=='www.w3.org' and '/Understanding/'in enlace.path:return False
 if servidor=='openstax.org' and '/books/' in enlace.path:
  obra=unquote(enlace.path.split('/books/',1)[1].split('/')[0])
  return obra.startswith(('química','física-universitaria','precálculo','cálculo-','introducción-estadística','estadística-empresarial'))
 return True
def referencias_en_espanol(temas):
 for tema in temas:
  # Android y los lectores de PDF tienen que interpretar la misma URI.
  # Respeta los componentes y secuencias %HH que ya trae cada enlace.
  for fuente in tema.get('sources',[]):
   fuente['url']=quote(fuente['url'].strip(),safe=":/?#[]@!$&'()*+,;=%")
  if tema['subject']=='Inglés':continue
  originales=tema.get('sources',[])
  if not originales:continue
  elegidas=[f for f in originales if lectura_castellana(f)]
  if len(elegidas)==len(originales):continue
  enlaces={f['url'] for f in elegidas}
  for clave in apoyos['temas'].get(tema['id'],[]):
   nueva=apoyos['fuentes'][clave]
   if nueva['url'] not in enlaces:
    elegidas.append(nueva.copy());enlaces.add(nueva['url'])
  assert elegidas,tema['id']
  tema['sources']=elegidas
 return temas
