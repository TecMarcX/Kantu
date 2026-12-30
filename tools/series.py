"""Series de actividades de refuerzo y profundización escolar de Kantu Perú."""
from pathlib import Path
import json, re, random, sys
root=Path(__file__).resolve().parents[1]/'content'
meta={t['id']:t for t in json.loads((root/'colegio/competencias.json').read_text())}
programas={d['grade']:d['sources'][0] for d in json.loads((root/'colegio/lessons.json').read_text())}
def grado(g):return str(g if g<=6 else g-6)+'.º de '+('primaria' if g<=6 else 'secundaria')
def fuente(g,n):
 base=[programas.get(1 if g<=6 else 7)]
 if n<=29:base.append(dict(name='Currículo Nacional · Referencia de aprendizaje '+str(n),url='https://www.minedu.gob.pe/curriculo/pdf/curriculo-nacional-de-la-educacion-basica.pdf#page='+str(meta[n]['page'])))
 return base
def test(id,q,opts,ex):
 a=opts.split(';') if isinstance(opts,str) else [str(x) for x in opts]
 assert len(set(a))==len(a) and len(a)>=2 and all(a),(q,a)
 ok=a[0];random.Random(id).shuffle(a)
 return dict(q=q,options=a,correct=a.index(ok),explanation=ex)
def fill(q,ans,why,hint=''):
 ans=str(ans).split('^')
 typ='number' if re.fullmatch(r'[−+-]?\d+(?:[,.]\d+)?(?:/\d+)?',ans[0]) else 'word'
 return dict(type=typ,q=q,answers=ans,explanation=why,hint=hint)
def unit(id,g,num,block,title,concept,problem,steps,answer,quiz,task,extras=None,sections=None,illus=None,urls=None):
 sub=meta[num]['primary' if g<=6 else 'secondary'];assert sub
 if not sections:sections=[dict(title='Cómo empezar',text=steps[0]),dict(title='Comprueba tu idea',text=' '.join(steps[1:]))]
 d=dict(id=id,subject=sub,grade=g,competency=meta[num]['competency'],unit=block,title=title,intro=concept,sections=sections,problem=problem,steps=steps,answer=answer,quiz=quiz,extras=extras or [],research=task,
     diagram=dict(title=block,items=[dict(label='Pregunta',detail=problem),dict(label='Pista',detail=steps[0]),dict(label='Explicación',detail=' '.join(steps[1:]))]),
     sources=fuente(g,num)+(urls or []),
     prompt=f'Enséñame «{title}» para {grado(g)} en Perú. Usa un ejemplo distinto a este caso. {problem} Haz una pregunta por vez y espera mi intento. Si me equivoco, da una pista antes de explicar con un dibujo o una tabla. Termina con un reto sobre {block.lower()}.')
 if illus:d['fig']=illus
 return d
def series(folder):
 out=[]
 for txt in sorted(folder.glob('*.txt')):
  serial=0;urls=[]
  for i,row in enumerate(txt.read_text().splitlines()):
   if not row or row.startswith('#'):continue
   if row.startswith('@'):
    data,block=row[1:].split('|');g,num=map(int,data.split());continue
   if row.startswith('+'):
    name,url=row[1:].split('|');urls.append(dict(name=name,url=url));continue
   if row=='-':urls=[];continue
   serial+=1
   args=row.split('|')
   if len(args)<9:raise ValueError((txt,i+1,row))
   title,idea,problem,meth,ans,q,opts,why,doing,*ext=args
   id=txt.stem+f'{serial:03d}'
   steps=meth.split('~')
   assert len(steps)>=2,(i,title)
   extras=[];fig=None
   for more in ext:
    if more.startswith('!'):fig=more[1:]
    elif more:extras.append(fill(*more.split('~')))
   parts=idea.split('~');concept=parts[0]
   sect=[dict(title='Observa este caso',text=problem),dict(title='Una forma de resolverlo',text=' '.join(steps)+' '+ans)] if len(parts)==1 else [dict(title='La idea clave',text=parts[1]),dict(title='Para pensarlo',text=problem)]
   out.append(unit(id,g,num,block,title,concept,problem,steps,ans,test(id,q,opts,why),doing,extras,sect,fig,urls.copy()))
 return out
def save(file,items):
 assert len({d['id'] for d in items})==len(items)
 standards={v['competency']:int(k)for k,v in meta.items()}
 for d in items:
  for src in d.get('sources',[]):
   n=re.search(r'Currículo Nacional, competencia ([0-9]+) ',src['name'])
   if n:assert standards[d['competency']]==int(n[1]),(d['id'],src['name'])
 dst=root/'peru'/file
 dst.with_suffix('.part').write_text(json.dumps(items,ensure_ascii=False,indent=1))
 dst.with_suffix('.part').replace(dst)
 print(file,len(items),'temas',sum(1+len(d['extras']) for d in items),'ejercicios')
if __name__=='__main__':
 items=series(root/'peru/series')
 for f in sorted((root/'peru/series').glob('*.json')): items+=json.loads(f.read_text())
 save('ampliacion.json',items)
