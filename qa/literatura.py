"""Coteja el contenido, los índices y las referencias de cada PDF literario."""
from pathlib import Path
import hashlib
import sys
import re
import pymupdf as fitz

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from catalog import DEST, PERU, rd
from ediciones import catalogo, componer
from literatura_pdf import ARCHIVO, CARPETA, capitulos, FONDO

def compacto(texto):
 return re.sub(r'\s+', '', texto)

def verificar():
 indice=rd(ARCHIVO,{})
 coleccion=catalogo()
 assert {d['id'] for d in coleccion}==set(indice)=={p.stem for p in CARPETA.glob('*.pdf')}
 paginas=enlaces=partes=0
 for d in coleccion:
  clave=d['id']
  meta=indice[clave]
  archivo=DEST/meta['pdf']
  assert meta['pdf']=='literatura/'+clave+'.pdf'
  assert meta['suma']==hashlib.sha256(archivo.read_bytes()).hexdigest()
  obra=componer(d.copy())
  if clave=='lecflorida':
   grupos=[]
   for _,titulo in obra['indiceLibro']:
    if titulo.startswith('LIBRO '):grupos.append([])
    if titulo.startswith('Capítulo '):
     grupos[-1].append(titulo.split('. ',1)[0][len('Capítulo '):])
   assert [len(g) for g in grupos]==[15,30,25,39,16,8,15,22]
   for grupo in grupos:
    for n,numero in enumerate(grupo,1):
     assert numero=='X'*(n//10)+('','I','II','III','IV','V','VI','VII','VIII','IX')[n%10],(n,numero)
  inicio=1+int(len(obra['indiceLibro'])>1)
  caps=meta['toc'][inicio:-1]
  assert len(caps)==len(obra['indiceLibro'])
  assert [t[1].replace('Inicio del texto','Inicio')for t in caps]==[nombre for _,nombre in obra['indiceLibro']]
  with fitz.open(archivo) as pdf:
   assert not pdf.is_repaired and pdf.get_toc()==meta['toc'],clave
   assert len(pdf)==meta['paginasLibro']
   assert pdf.metadata['title']==d['title'] and pdf.metadata['author']==d['author']
   assert all(1<=item[2]<=len(pdf) for item in pdf.get_toc())
   assert len(set(item[2] for item in caps))==len(caps)
   destinos=set()
   vinculos=set()
   cuerpo=[]
   for p in pdf:
    paginas+=1
    for a in p.get_links():
     enlaces+=1
     if 'uri' in a:
      assert a['uri'].startswith('https://'),(clave,a)
      vinculos.add(a['uri'])
     else:
      assert 0<=a['page']<len(pdf),(clave,a)
      destinos.add(a['page']+1)
    lineas=p.get_text('blocks')
    assert lineas,(clave,p.number)
    for b in lineas:
     assert b[0]>=0 and b[1]>0 and b[2]<=p.rect.width and b[3]<p.rect.height,(clave,p.number,b[:4])
     assert '\ufffd' not in b[4] and '\x00' not in b[4],(clave,p.number)
    if caps[0][2]-1<=p.number<len(pdf)-1:
     cuerpo.append(''.join(t[4] for t in lineas if 46<t[1]<FONDO+3))
   assert {t[2]for t in caps}.issubset(destinos),clave
   assert d['url'] in vinculos and (not d.get('licencia') or d['licencia'] in vinculos),(clave,vinculos)
   assert not set(d.get('referencias',[]))-vinculos,clave
   referencia=compacto(''.join(t+p for t,p,_ in capitulos(d)))
   real=compacto(''.join(cuerpo))
   if referencia!=real:
    n=next((n for n,(x,y) in enumerate(zip(referencia,real))if x!=y),min(len(referencia),len(real)))
    raise AssertionError((clave,n,referencia[max(n-24,0):n+45],real[max(n-24,0):n+45]))
   partes+=len(caps)
 print(len(indice),'PDF y transcripciones cotejadas,',paginas,'páginas,',partes,'entradas de lectura y',enlaces,'enlaces.')

if __name__=='__main__':verificar()

