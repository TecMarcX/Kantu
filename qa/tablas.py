"""Verifica que cada celda y la leyenda de los cuadros aparezcan en la ficha A4."""
import re,sys,unicodedata,pymupdf as fitz
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from catalog import datas,DEST
def compacto(t):
 return re.sub(r'\s+', '', unicodedata.normalize('NFKC',str(t))).replace('\ufe0f','')
total=0
celdas=0
for tema in datas():
 tabla=tema.get('table')
 if not tabla:continue
 with fitz.open(DEST/'fichas'/(tema['id']+'.pdf'))as doc:
  assert len(doc)==5,tema['id']
  pagina=doc[1]
  texto=compacto(pagina.get_text())
  titulo=compacto(tabla.get('caption') or 'Datos de la actividad')
  assert titulo in texto,(tema['id'],titulo)
  filas=[tabla['headers']]+tabla['rows']
  for fila in filas:
   assert len(fila)==len(tabla['headers']),tema['id']
   for celda in fila:
    assert compacto(celda) in texto,(tema['id'],celda)
    celdas+=1
  for palabra in pagina.get_text('words'):
   assert 0<palabra[0]<palabra[2]<pagina.rect.width and 0<palabra[1]<palabra[3]<pagina.rect.height,(tema['id'],palabra)
  total+=1
assert total
print('Revisadas',total,'tablas con',celdas,'celdas en las fichas PDF')
