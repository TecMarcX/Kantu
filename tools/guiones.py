"""Guiones originales de videoclases, con animaciones y subtítulos en español."""
from catalog import *
import sys
from plan import areas
PRI='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf'
SEC='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-secundaria.pdf'
def audiofree(raw,prefix):
 vids=[]
 for i,block in enumerate(raw.strip().split('\n@')):
  lines=block.lstrip('@').strip().splitlines()
  lvl,area,title,keys,intro,task,answer,cover,src=lines[0].split('|')
  g=int(lvl) if lvl.isdigit() else None;z='C' if g else lvl
  v=dict(id=prefix+f'{i+1:02d}',title=title,subjects=[areas.get(k,k) for k in area.split('~')],keys=keys.split('~'),zone=z,intro=intro,task=task,answer=answer,cover=int(cover),frames=[])
  if g:v['grade']=g
  if src.isdigit() and g:
   v['sources']=[dict(name='MINEDU · Programa de '+('Primaria' if g<=6 else 'Secundaria')+', pág. '+src,url=(PRI if g<=6 else SEC)+'#page='+src)]
  if src.startswith('http'):v['sources']=[dict(name='Material de consulta',url=src)]
  for line in lines[1:]:
   if not line.strip():continue
   if line.startswith('+'):
    nombre,url=line[1:].split('|')
    assert nombre and url.startswith('https://') and ' ' not in url
    v.setdefault('sources',[]).append(dict(name=nombre,url=url))
    continue
   name,say,method,*args=line.split('|')
   if method not in ['cards','label','syll']:args=[int(a) if a.isdigit() else a for a in args]
   assert len(name)<65 and len(say)<=177,(name,len(say))
   v['frames'].append([name,say,method]+args)
  assert 5<=len(v['frames'])<=18 and v['cover']<len(v['frames']),title
  vids.append(v)
 savej(PERU/'guiones'/(prefix+'.json'),vids)
 print(prefix,len(vids),'videoclases')
if __name__=='__main__':
 for file in (PERU/'guiones').glob('*.txt'):audiofree(file.read_text(),file.stem)
