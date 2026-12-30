"""Edición de problemas peruanos por grado con una figura de resolución y tres preguntas separadas."""
from series import *

def referencias_secundaria(g,clave):
 pagina=151 if g in (7,8) else 153
 base='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-secundaria.pdf#page='
 enlaces=[dict(name=f'MINEDU · Cantidad en {grado(g)}, pp. {pagina} y {pagina+1}',url=base+str(pagina))]
 apoyos={
  'orden':('PhET · Ubica enteros en la recta','number-line-integers'),
  'calculo':('PhET · Práctica de operaciones','arithmetic'),
  'saltos':('PhET · Operaciones en la recta numérica','number-line-operations'),
  'distancia':('PhET · Distancias en la recta numérica','number-line-distance'),
  'equivalencia':('PhET · Compara fracciones y busca equivalencias','fractions-equality'),
  'mixtos':('PhET · De fracciones a números mixtos','fractions-mixed-numbers'),
  'razones':('PhET · Razones y proporciones','ratio-and-proportion'),
  'medida':('INACAL · Metrología y unidades de medida','https://www.inacal.gob.pe/metrologia'),
  'temperatura':('SENAMHI · Estaciones de observación del Perú','https://observatorio.senamhi.gob.pe/investigadores/red-estaciones'),
 }
 if g==7:
  if clave in ('calculo','orden','mixtos'):enlaces.append(dict(name='MINEDU · Catálogo de Matemática 1, texto escolar de secundaria rural',url='https://repositorio.minedu.gob.pe/browse?type=title&starts_with=Matem'))
  else:enlaces.append(dict(name='MINEDU · Resolvamos problemas 1, ficha en ALICIA de Concytec',url='https://alicia.concytec.gob.pe/vufind/Record/MIIN_b84edf79f7a0b97fede126fe4f36e78f'))
 for valor in clave.split(','):
  nombre,enlace=apoyos[valor]
  enlaces.append(dict(name=nombre,url=enlace if enlace.startswith('https://') else 'https://phet.colorado.edu/es/simulations/'+enlace))
 return enlaces

def cantidad(g,stem,fname):
 items=[];block=''
 for n,row in enumerate(Path(fname).read_text().splitlines()):
  if not row or row.startswith('#'):continue
  if row.startswith('@'):
   if g>=7:block,clave=row[1:].split('|')
   else:block=row[1:]
   continue
  cols=row.split('|')
  assert len(cols)==10,(n,len(cols),cols[0])
  title,theory,problem,sol,viz,labels,q1,q2,q3,challenge=cols
  id=stem+f'{len(items)+1:02}'
  intro,guide,check=theory.split('~')
  *steps,answer=sol.split('~')
  assert len(steps)>=2
  def question(q,idx):
   text,answers,expl=q.split('~')
   if idx!=1:
    qq=test(id+'_'+str(idx),text,answers,expl)
    qq['type']='choice'
   else:qq=fill(text,answers,expl,guide)
   return qq
  sections=[dict(title='Cómo lo resuelvo',text=guide),dict(title='Fíjate bien',text=check)]
  src='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page='+str({3:240,4:241,5:243,6:243}.get(g,240))
  d=unit(id,g,23,block,title,intro,problem,steps,answer,question(q1,0),challenge,[question(q2,1),question(q3,2)],sections,viz,[dict(name='MINEDU · Desempeños de Matemática, '+grado(g),url=src),dict(name='PhET en español · Práctica de aritmética',url='https://phet.colorado.edu/es/simulations/arithmetic')])
  if g>=7:
   d['sources']=fuente(g,23)+referencias_secundaria(g,clave)
   d['prompt']=f'Quiero practicar {title.lower()} en {grado(g)} en Perú. Plantea otro caso de {block.lower()} con números distintos y pide que identifique los datos, la unidad y la pregunta. Espera mi planteamiento antes de calcular. Si mi razonamiento falla, muestra un contraejemplo breve y pídeme que lo corrija. Al final verifica conmigo el resultado por una segunda vía.'
  if g in (5,6):
   d['sources'].insert(-1,dict(name='MINEDU · Cantidades, operaciones y fracciones del ciclo V',url=src.split('#')[0]+'#page=242'))
   if 'fracci' in (block+' '+title).lower():
    d['sources'][-1]=dict(name='PhET en español · Fracciones e igualdades',url='https://phet.colorado.edu/es/simulations/fractions-equality')
  marks=[l.split('~') for l in labels.split(';')]
  assert len(marks)==3 and all(len(m)==2 for m in marks),marks
  d['diagram']=dict(title=title,items=[dict(label=a,detail=b) for a,b in marks])
  items.append(d)
 save('series/'+stem+'.json',items)
if __name__=='__main__':
 g=int(sys.argv[1]);stem=f'g{g:02}maq'
 cantidad(g,stem,root/'peru'/'cantidad'/(stem+'.txt'))

