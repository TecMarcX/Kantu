"""Serie editorial. Bloques de una sola materia con ejemplos y esquemas independientes."""
from series import *
from pathlib import Path
refs={
 'sol':('NASA Space Place · El Sol','https://spaceplace.nasa.gov/menu/sun/sp/'),
 'earth':('NASA Space Place · La Tierra','https://spaceplace.nasa.gov/all-about-earth/sp/'),
 'moon':('NASA Space Place · La Luna','https://spaceplace.nasa.gov/moon-phases/sp/'),
 'clima':('SENAMHI · Tiempo y pronósticos para el Perú','https://www.gob.pe/senamhi'),
 'ambiente':('Ministerio del Ambiente · SINIA','https://sinia.minam.gob.pe/'),
 'agua':('NASA · El ciclo del agua ilustrado','https://gpm.nasa.gov/education/water-cycle'),
 'planetas':('NASA Space Place · Sistema solar','https://spaceplace.nasa.gov/menu/solar-system/sp/')
}
class Pack:
 def __init__(self,grade,prefix,title):
  self.grade=grade;self.prefix=prefix;self.title=title;self.data=[]
 def add(self,cc,name,raw):
  for row in raw.strip().split('\n'):
   if not row.strip() or row.startswith('#'):continue
   cols=row.split('|');assert len(cols)==10,(len(cols),row)
   ix=len(self.data)+1;id=self.prefix+f'{ix:02d}'
   title,concept,presentation,situation,process,practice,fillin,third,task,sources=cols
   pic=[];diag=[]
   for entry in presentation.split(';'):
    ic,lab,det=entry.split('~');pic.append(ic);diag.append(dict(label=lab,detail=det))
   process=process.split('~');answer=process.pop()
   def quiz(encoded,suffix):
    prompt,opts,expl=encoded.split('~')
    q=test(id+suffix,prompt,opts,expl)
    q['type']='choice';return q
   q1=quiz(practice,'a');q2=fill(*fillin.split('~'));q3=quiz(third,'b')
   text=concept.split('~')
   assert len(text)==2,title
   secondary=[dict(title='Para entenderlo',text=text[1]),dict(title='Piensa en este caso',text=situation)]
   urls=[dict(name=refs[k][0],url=refs[k][1]) for k in sources.split()]
   d=unit(id,self.grade,cc,name,title,text[0],situation,process,answer,q1,task,[q2,q3],secondary,None,urls)
   d['iconos']=pic;d['diagram']=dict(title=name,items=diag)
   self.data.append(d)
  return self
 def done(self):save('series/'+self.title+'.json',self.data)
