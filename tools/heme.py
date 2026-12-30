"""Importa catálogos con comprobaciones locales antes de incluirlos en la biblioteca."""
from colecciones import *
import pymupdf as fitz
from plan import areas
def compila(s):
 records=[]
 seen={d['sha256'] for f in BUNDLES.glob('*.json') if f.stem!=s for d in read(f)}
 for row in (SRC/'listados'/(s+'.txt')).read_text().splitlines():
  if not row or row.startswith('#'):continue
  k,gs,subjects,name,intro,*extra=row.split('|')
  x=read(CACHE/(k+'.json'));path=CACHE/(k+'.pdf')
  assert x['size']==path.stat().st_size and x['sha256']==sha(path),k
  if x['sha256'] in seen:
   print('La biblioteca ya contiene',k);continue
  seen.add(x['sha256'])
  assert x['source'].startswith('https://') and x['url'].startswith('https://')
  if k=='doc15':x['org']='Defensoría del Pueblo del Perú'
  x['id']='pub_'+k
  x['ref']='estante/'+k+'.pdf';x['file']='estante-'+k+'-'+x['sha256'][:10]+'.pdf'
  x.pop('name',None)
  x.update(title=name,intro=intro,zone='C' if gs[0].isdigit() else gs)
  if x['zone']=='C':
   vals=list(map(int,gs.split('-')))
   x['grades']=list(range(vals[0],vals[-1]+1))
   x['subjects']=[areas[q] for q in subjects.split()]
  else:x['subjects']=subjects.split('~')
  with fitz.open(path) as pdf:
   assert len(pdf)==x['pages'] and not pdf.needs_pass
   toc=[]
   if extra and extra[0]:
    toc=index(extra[0].replace('~','|'))
   elif x.get('toc'):
    for dep,t,n in x.get('toc',[]):
     if len(t)>3 and n>0 and n<=len(pdf) and len(t)<130:toc.append([dep,' '.join(t.split()),n])
   else:
    for i in range(min(len(pdf),15)):
     m=re.search(r'(?im)^\s*(índice(?: general)?|contenidos?|presentación|introducción|prólogo)\s*$',pdf[i].get_text())
     if m and m[1].capitalize() not in [v[1] for v in toc]:toc.append([1,m[1].capitalize(),i+1])
   x['toc']=toc or [[1,'Inicio',1]]
   assert all(1<=u[2]<=len(pdf)for u in x['toc'])
  records.append(x)
 write(BUNDLES/(s+'.json'),records)
 print(s,len(records),'obras',sum(x['pages']for x in records),'páginas',round(sum(x['size']for x in records)/1e6,1),'MB')
if __name__=='__main__':
 import sys
 for s in sys.argv[1:]:compila(s)
