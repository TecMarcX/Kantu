from catalog import *
from collections import defaultdict
areas=dict(zip('ma co ct ps hs in ar dp ef et er cs tr'.split(), ['Matemática','Comunicación','Ciencia y Tecnología','Personal Social','Ciencias Sociales','Inglés','Arte y Cultura','Desarrollo Personal, Ciudadanía y Cívica','Educación Física','Educación para el Trabajo','Educación Religiosa','Castellano como segunda lengua','Competencias transversales']))
def plan(g,key):
 area=areas[key]
 rows=rd(CONTENT/'colegio/lessons.json')[:]
 for f in (PERU/'series').glob(f'g{g:02}{key}*.json'):rows+=rd(f)
 items=[d for d in rows if d['subject']==area and d['grade']==g]
 st='primary' if g<7 else 'secondary'
 print('Grado interno',g,'·',g if g<7 else g-6,'de','primaria' if g<7 else 'secundaria','·',area)
 for x in rd(CONTENT/'colegio/competencias.json'):
  if x[st]==area:print(x['id'],x['competency'])
 print('Temas previos o en curso',len(items))
 for d in items:print(d['id'],d['title'])
 if items:
  for r in items[0]['sources']:print(r['name'],r['url'])
if __name__=='__main__':
 import sys
 plan(int(sys.argv[1]),sys.argv[2])

