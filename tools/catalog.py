from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
CONTENT=ROOT/'content'
DEST=ROOT/'out/assets'
PERU=CONTENT/'peru'
def rd(f,ifmissing=None):
 if not Path(f).exists():return [] if ifmissing is None else ifmissing
 return json.loads(Path(f).read_text())
def savej(file,collection,small=False):
 tmp=file.with_suffix('.part')
 tmp.write_text(json.dumps(collection,ensure_ascii=False,indent=None if small else 1,separators=(',',':') if small else (',',': ')))
 tmp.replace(file)
def merge_school(school):
 by={x['id']:x for x in school}
 assert len(by)==len(school)
 for f in sorted((PERU/'refuerzo').glob('*.json')):
  for id,t in rd(f).items():
   if id in by:by[id].setdefault('extras',[]).extend(t if isinstance(t,list) else [t])
 for f in sorted((PERU/'aportes').glob('*.json')):
  for id,t in rd(f).items():
   if id in by:by[id].update(t)
 titles={'c0101':'Cálculo y problemas','c0102':'Cálculo y problemas','c0103':'Patrones y equivalencias','c0104':'Espacio y formas','c0105':'Datos y azar'}
 for d in school:
  if d['id'] in titles:d['unit']=titles[d['id']]
  if d['id']=='c0103':d['problem']=d['problem'].replace('La cenefa sigue esta regla,','La cenefa repite el grupo')
  if d['id']=='c0105':d['research']=d['research'].replace('Pregunta, «','Pregunta «')
  if d['id'].startswith(('g01ine','g01inv')) or d['id'] in ['matp038','matp041','matp045']:d['plus']=True
  d['prompt']=d.get('prompt','').replace('.°','.º')
  d.setdefault('extras',[])
 blocks=['Conteo y números','Cálculo y problemas','Patrones y equivalencias','Espacio y formas','Medida y tiempo','Datos y azar']
 school.sort(key=lambda d:(d['grade'],blocks.index(d['unit']) if d['grade']==1 and d.get('unit') in blocks else 10))
 from edicion_peru import ajustar_referencias
 return ajustar_referencias(school)
def datas():
 school=merge_school(rd(CONTENT/'colegio/lessons.json')+rd(PERU/'ampliacion.json')+rd(PERU/'matematica.json'))
 from edicion_peru import referencias_en_espanol
 college=referencias_en_espanol(rd(CONTENT/'universidad/lessons.json'))
 for d in school:d['zone']='C'
 for d in college:d['zone']='U'
 return school+college
def guides():
 result=[]
 for f in sorted((PERU/'talleres').glob('*.json')):
  v=rd(f);result.extend(v if type(v)==list else [v])
 return result
