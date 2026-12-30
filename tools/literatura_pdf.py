"""Maqueta y exporta la colección peruana sin conexión, un PDF navegable por obra."""
from pathlib import Path
from functools import lru_cache
from urllib.parse import urlparse
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as tipos
from reportlab.pdfbase.ttfonts import TTFont
from catalog import ROOT, PERU, DEST, rd, savej
from ediciones import catalogo
import hashlib
import json
import re
import sys

ANCHO, ALTO = 438, 631
BORDE, FONDO = 39, 565
UTIL = ANCHO - BORDE * 2
TINTA, SUAVE = '#172f3b', '#485e67'
PAPEL, LINEA = '#fcf9f1', '#d6dedb'
PALETA = [('#075950','#dfeddf'),('#274f7b','#e1eafa'),('#933f2a','#f7e3d5'),
          ('#583e71','#f0e5f8'),('#675020','#f9ecc8'),('#254e50','#d7eae9')]
CARPETA = DEST / 'literatura'
ARCHIVO = PERU / 'indices_lectura.json'
FUENTES = ROOT / 'web/fonts'
TIPOGRAFIAS = [('Serif','lora'),('Texto','dmsans'),('Titular','plusjakartasans')]
for tipo,nombre in TIPOGRAFIAS:
 tipos.registerFont(TTFont(tipo,str(FUENTES/(nombre+'.ttf')),asciiReadable=False))

@lru_cache(100000)
def ancho(texto,fuente,tam):
 return tipos.stringWidth(texto,fuente,tam)

def parrafo(texto,fuente,tam,tope=UTIL):
 renglones=[]
 espacio=ancho(' ',fuente,tam)
 actual=''
 total=0
 for palabra in texto.split():
  medida=ancho(palabra,fuente,tam)
  if actual and total+espacio+medida>tope:
   renglones.append(actual)
   actual=''
   total=0
  if medida>tope:
   for letra in palabra:
    if ancho(actual+letra,fuente,tam)>tope:
     renglones.append(actual)
     actual=''
    actual+=letra
   total=ancho(actual,fuente,tam)
  else:
   if actual:
    actual+=' '
    total+=espacio
   actual+=palabra
   total+=medida
 if actual:renglones.append(actual)
 return renglones

def capitulos(d):
 encabezados=[]
 for n,(titulo,contenido) in enumerate(d['secciones']):
  if titulo.strip():encabezados.append(titulo.strip())
  if not contenido.strip():continue
  leyenda=' · '.join(encabezados)
  yield leyenda,contenido,d['referencias'][n] if d.get('referencias') else None
  encabezados.clear()
 assert not encabezados,d['id']

def maquetar(d):
 """Conserva párrafos y versos. Agrupa las estrofas cortas y evita líneas huérfanas."""
 hojas=[]
 entradas=[]
 poema=d['genero'] in ('Poesía','Fábula')
 tam,inter=13.25,20
 for nombre,contenido,url in capitulos(d):
  primera=len(hojas)
  entradas.append((nombre or 'Inicio del texto',primera))
  lineas=[]
  y=73
  def avanzar():
   nonlocal y,lineas
   assert lineas
   hojas.append((nombre,lineas,url))
   lineas=[]
   y=72
  if nombre:
   for linea in parrafo(nombre,'Titular',18):
    lineas.append((BORDE,y,linea,'Titular',18,True))
    y+=25
   y+=10
  for bloque in re.split(r'\n[ \t]*\n+',contenido.strip()):
   filas=[]
   for renglon in bloque.splitlines():
    sangria=16 if poema else 0
    for j,frase in enumerate(parrafo(renglon,'Serif',tam,UTIL-sangria)):
     filas.append((sangria if j else 0,frase))
   if not filas:continue
   if poema and len(filas)<=14 and y+inter*(len(filas)-1)>FONDO:avanzar()
   pos=0
   while pos<len(filas):
    caben=int((FONDO-y)//inter)+1
    faltan=len(filas)-pos
    if caben<=0 or (caben==1 and faltan>1):
     avanzar()
     continue
    tomar=min(caben,faltan)
    if tomar==faltan-1 and tomar>2:tomar-=1
    for desplazamiento,frase in filas[pos:pos+tomar]:
     lineas.append((BORDE+desplazamiento,y,frase,'Serif',tam,False))
     y+=inter
    pos+=tomar
    if pos<len(filas):avanzar()
   y+=8
  if lineas:avanzar()
 return hojas,entradas

def indice(entradas):
 paginas=[]
 if len(entradas)<=1:return []
 filas=[]
 y=105
 for k,(nombre,pagina) in enumerate(entradas):
  textos=parrafo(nombre,'Texto',12.2,UTIL-48)
  if y+(len(textos)-1)*17>FONDO:
   paginas.append(filas)
   filas=[]
   y=105
  filas.append((k,textos,y,pagina))
  y+=len(textos)*17+10
 paginas.append(filas)
 return paginas

class Volumen:
 def __init__(self,d,ruta):
  self.d=d
  self.pdf=Canvas(str(ruta),pagesize=(ANCHO,ALTO),invariant=1,pageCompression=1)
  self.pdf.setTitle(d['title'])
  self.pdf.setAuthor(d['author'])
  self.pdf.setCreator('Kantu Perú · Biblioteca de literatura')
  self.pdf.setSubject(d['genero']+' · Literatura peruana')
  self.color,self.claro=PALETA[sum(map(ord,d['author']))%len(PALETA)]
  self.marcadores=[]

 def trazo(self,x,y,an,al,color):
  self.pdf.setFillColor(HexColor(color))
  self.pdf.rect(x,ALTO-y-al,an,al,fill=1,stroke=0)

 def letra(self,x,y,texto,fuente='Texto',tam=12.5,color=TINTA,tope=None):
  if tope:tam=min(tam,tam*tope/max(1,ancho(texto,fuente,tam)))
  assert 0<=x<=ANCHO and x+ancho(texto,fuente,tam)<ANCHO-BORDE+0.1 and 0<y<ALTO,(self.d['id'],x,y,texto)
  self.pdf.setFont(fuente,tam)
  self.pdf.setFillColor(HexColor(color))
  self.pdf.drawString(x,ALTO-y,texto)

 def bloque(self,y,texto,fuente='Texto',tam=12.5,color=TINTA,salto=18):
  for linea in parrafo(texto,fuente,tam):
   self.letra(BORDE,y,linea,fuente,tam,color)
   y+=salto
  return y

 def marcador(self,nombre,clave):
  self.pdf.bookmarkPage(clave)
  self.pdf.addOutlineEntry(nombre,clave,level=0)
  self.marcadores.append([1,nombre,self.pdf.getPageNumber()])

 def enlace(self,x,y,an,al,clave=None,url=None):
  zona=(x,ALTO-y-al,x+an,ALTO-y)
  if url:
   assert urlparse(url).scheme=='https'
   self.pdf.linkURL(url,zona,relative=0,thickness=0)
  else:self.pdf.linkRect('',clave,zona,relative=0,thickness=0)

 def encabezado(self,subtitulo='',url=None):
  d=self.d
  self.letra(BORDE,32,d['title'],'Titular',11,self.color,209)
  self.letra(266,32,d['author'],'Texto',10.3,SUAVE,133)
  self.trazo(BORDE,44,UTIL,.75,LINEA)
  self.trazo(BORDE,585,UTIL,.75,LINEA)
  if self.paginas_indice:
   self.letra(BORDE,604,'Índice','Titular',10.5,self.color)
   self.enlace(BORDE,588,44,23,'indice')
  else:
   self.letra(BORDE,604,'Portada','Titular',10.5,self.color)
   self.enlace(BORDE,588,46,23,'portada')
  if url:
   self.letra(100,604,'Fuente de esta sección','Texto',10.5,self.color)
   self.enlace(97,588,151,23,url=url)
  else:
   self.letra(100,604,subtitulo or 'Kantu Perú   /   Literatura','Texto',10.5,SUAVE,214)
  numero=str(self.pdf.getPageNumber())+'  /  '+str(self.total)
  self.letra(ANCHO-BORDE-ancho(numero,'Texto',10.5),604,numero,'Texto',10.5,SUAVE)

 def portada(self):
  d=self.d
  self.marcador('Portada','portada')
  self.trazo(0,0,ANCHO,ALTO,PAPEL)
  self.trazo(0,0,ANCHO,9,self.color)
  self.letra(BORDE,48,'KANTU     /     BIBLIOTECA PERUANA','Titular',11.5,self.color)
  self.trazo(BORDE,66,UTIL,1,self.color)
  # Franja geométrica que evoca una hilera de hojas abiertas.
  for j in range(9):
   x=BORDE+40*j
   for i,tono in enumerate([self.color,self.claro] if j%2==0 else [self.claro,self.color]):
    self.pdf.setFillColor(HexColor(tono))
    p=self.pdf.beginPath()
    a=x+20*i
    p.moveTo(a,ALTO-102)
    p.lineTo(a+20,ALTO-117)
    p.lineTo(a+20,ALTO-158)
    p.lineTo(a,ALTO-143)
    p.close()
    self.pdf.drawPath(p,fill=1,stroke=0)
  self.letra(BORDE,207,d['genero'].upper(),'Titular',11.5,self.color)
  y=self.bloque(250,d['title'],'Serif',28.8,TINTA,36)
  self.letra(BORDE,y+6,d['author'],'Titular',17,self.color)
  y=max(y+57,406)
  self.trazo(BORDE,y-18,43,3,self.color)
  fin=self.bloque(y+14,d['intro'],'Texto',13.1,SUAVE,19)
  assert fin<=555,(d['id'],fin)
  self.trazo(BORDE,562,UTIL,.8,self.color)
  self.letra(BORDE,589,'Empezar a leer','Titular',12,self.color)
  self.enlace(BORDE,566,124,39,'parte0')
  if self.paginas_indice:
   self.letra(195,589,'Índice','Titular',12,self.color)
   self.enlace(189,566,65,39,'indice')
  self.letra(294,589,'Guía y fuente','Titular',12,self.color)
  self.enlace(282,566,111,39,'guia')
  self.pdf.showPage()


 def contenido(self):
  if self.paginas_indice:self.marcador('Índice','indice')
  for numero,pagina in enumerate(self.paginas_indice):
   self.encabezado()
   self.letra(BORDE,72,'Índice','Serif',20,self.color)
   for k,lineas,y,posicion in pagina:
    for j,t in enumerate(lineas):
     self.letra(BORDE,y+j*17,t,'Texto',12.2)
    fin=y+(len(lineas)-1)*17
    self.letra(362,y,str(posicion+2+len(self.paginas_indice)),'Titular',12,self.color)
    self.trazo(BORDE,fin+7,UTIL,.5,LINEA)
    self.enlace(BORDE,y-15,UTIL,22+17*(len(lineas)-1),'parte'+str(k))
   self.pdf.showPage()

 def guia(self):
  d=self.d
  self.marcador('Guía de lectura y fuente','guia')
  self.encabezado()
  self.letra(BORDE,81,'Después de leer','Serif',23.4,self.color)
  y=self.bloque(117,d['challenge'],'Texto',13.5,TINTA,19)
  self.letra(BORDE,y+19,'Pistas para conversar','Titular',13,self.color)
  y=self.bloque(y+45,d['guide'],'Texto',12.5,TINTA,17)
  self.trazo(BORDE,y+10,UTIL,1,LINEA)
  self.letra(BORDE,y+39,'Acerca de esta edición','Titular',13,self.color)
  creditos=d['credits'].split(' • https://')[0]
  y=self.bloque(y+62,creditos,'Texto',11.5,SUAVE,16)
  y=self.bloque(y+10,'Kantu Perú preparó la guía y la diagramación para la lectura escolar. Se conserva la escritura de la transcripción consultada.','Texto',11.5,SUAVE,16)
  assert y<524,(d['id'],y)
  self.letra(BORDE,540,'Consultar la edición de origen','Titular',11.8,self.color)
  self.enlace(BORDE,521,UTIL,25,url=d['url'])
  if d.get('licencia'):
   self.letra(BORDE,566,'Licencia de la transcripción · CC BY-SA 4.0','Titular',11.5,self.color)
   self.enlace(BORDE,546,UTIL,28,url=d['licencia'])
  self.pdf.showPage()

 def crear(self):
  paginas,entradas=maquetar(self.d)
  self.paginas_indice=indice(entradas)
  self.total=2+len(self.paginas_indice)+len(paginas)
  self.portada()
  self.contenido()
  inicios={n:(j,nombre)for j,(nombre,n) in enumerate(entradas)}
  for n,(titulo,datos,url) in enumerate(paginas):
   if n in inicios:
    k,nombre=inicios[n]
    self.marcador(nombre,'parte'+str(k))
   self.encabezado(titulo,url)
   for x,y,renglon,fuente,tam,es_subtitulo in datos:
    self.letra(x,y,renglon,fuente,tam,self.color if es_subtitulo else TINTA)
   self.pdf.showPage()
  self.guia()
  assert self.pdf.getPageNumber()-1==self.total
  self.pdf.save()
  assert len(json.dumps(self.marcadores))<175000,self.d['id']
  return dict(pdf='literatura/'+self.d['id']+'.pdf',toc=self.marcadores,paginasLibro=self.total)

def exportar(seleccion=None):
 CARPETA.mkdir(exist_ok=True,parents=True)
 sello=hashlib.sha256(Path(__file__).read_bytes())
 for _,nombre in TIPOGRAFIAS:sello.update((FUENTES/(nombre+'.ttf')).read_bytes())
 existentes=rd(ARCHIVO,{})
 lista={}
 nuevos=0
 for d in catalogo():
  clave=d['id']
  if seleccion and clave not in seleccion:continue
  ruta=CARPETA/(clave+'.pdf')
  huella=hashlib.sha256(sello.digest()+json.dumps(d,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
  previa=existentes.get(clave,{})
  if huella==previa.get('origen') and ruta.is_file() and hashlib.sha256(ruta.read_bytes()).hexdigest()==previa.get('suma'):
   lista[clave]=previa
   continue
  temporal=ruta.with_suffix('.part')
  meta=Volumen(d,temporal).crear()
  temporal.replace(ruta)
  lista[clave]=dict(meta,origen=huella,suma=hashlib.sha256(ruta.read_bytes()).hexdigest())
  nuevos+=1
  if seleccion or nuevos%20==0 or meta['paginasLibro']>400:
   print(clave,meta['paginasLibro'],'páginas',flush=True)
 if not seleccion:savej(ARCHIVO,lista)
 print(len(lista),'PDF de literatura,',sum(d['paginasLibro'] for d in lista.values()),'páginas,',nuevos,'generados')

if __name__=='__main__':exportar(sys.argv[1:])

