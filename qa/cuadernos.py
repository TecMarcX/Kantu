"""Comprueba índice de la app, alzado del PDF, impresión y registro de tarjetas."""
from pathlib import Path
import json,pymupdf
from PIL import Image
root=Path(__file__).resolve().parents[1]
for meta in (root/'content/peru/talleres').glob('*.json'):
 d=json.loads(meta.read_text())
 pages=pymupdf.open(root/'out/assets'/d['path'])
 assert d['pages']==len(pages)
 assert pages.get_toc()==d['toc'],(d['id'], 'toc')
 assert [v[2] for v in d['toc']]==list(range(1,len(pages)+1))
 if d['id']=='solucsur2023' or d['id'].startswith('soladm'):
  nombre=d['id'][3:]
  carpeta=root/'content/peru/claves'
  filas=(carpeta/(nombre+'.txt')).read_text().splitlines()
  datos=json.loads((carpeta/'notas.json').read_text())['pub_'+nombre]
  assert len(filas)==100
  def unido(texto):return ''.join(texto.split())
  def pagina(n):
   parte,pos=divmod(int(n)-1,50)
   return 2+17*parte+pos//3
  for fila in filas:
   n,letra,titulo,explicacion=fila.split('|')
   hoja=pages[pagina(n)]
   cuerpo=unido(hoja.get_text())
   assert unido(titulo) in cuerpo and unido(explicacion) in cuerpo,(d['id'],n)
   assert all(ref['url'] in {l.get('uri') for l in hoja.get_links()} for ref in datos['referencias'].get(n,[]))
  assert [l['page'] for l in pages[-1].get_links()]==[pagina(n) for n in datos['observaciones']]
 sw=240
 overview=Image.new('RGB',(4*(sw+4),((len(pages)+3)//4)*345),(234,237,235))
 for i,page in enumerate(pages):
  assert page.get_text().strip()
  for w in page.get_text('words'):
   assert w[0]>=14 and w[1]>=10 and w[2]<=page.rect.width-14 and w[3]<=page.rect.height-10,(d['id'],i,w)
  if d['id']=='papel3' and i in [2,4,6]:
   for j in 'ABCDEF':
    token=f'{i+1} · {j}'
    a=page.search_for(token)[0]
    b=pages[i+1].search_for(token)[0]
    assert abs(a.y0-b.y0)<1 and abs(abs(a.x0-b.x0)-(page.rect.width-72)/2)<.5,(token,a,b)
  px=page.get_pixmap(matrix=pymupdf.Matrix(sw/page.rect.width,sw/page.rect.width))
  overview.paste(Image.frombytes('RGB',(px.width,px.height),px.samples),(i%4*244,i//4*345))
 print(d['title'],len(pages),'páginas verificadas')
 overview.save(root/'tmp'/(d['id']+'-check.png'))

