"""Edición de problemas peruanos por grado con una figura de resolución y tres preguntas separadas."""
from series import *
def cantidad(g,stem,fname):
 items=[];block=''
 for n,row in enumerate(Path(fname).read_text().splitlines()):
  if not row or row.startswith('#'):continue
  if row.startswith('@'):
   block=row[1:];continue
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

