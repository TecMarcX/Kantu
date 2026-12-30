"""Generador editorial de esquemas, guías, prácticas y solucionarios A4."""
from pathlib import Path
from catalog import *
from figures import schoolart, emofile
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as PM
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics import renderPDF
from svglib.svglib import svg2rlg
from fontTools.ttLib import TTFont as OpenType
from fontTools.varLib.instancer import instantiateVariableFont
import io,sys,os,hashlib,json,re,argparse,time
TMP=ROOT/'tmp/pdf';TMP.mkdir(exist_ok=True,parents=True)
for sub in ['fichas','graficos','cuadernos']:(DEST/sub).mkdir(exist_ok=True,parents=True)
for name,file,weight in [('K','dmsans',410),('B','plusjakartasans',790)]:
 origen=ROOT/('web/fonts/'+file+'.ttf')
 args={'wght':weight}
 if name=='K':args['opsz']=16
 # La fecha de compilación no debe alterar la fuente incrustada en cada PDF.
 sello=hashlib.sha256(origen.read_bytes()+repr(args).encode()).hexdigest()[:16]
 f=TMP/(name+'-'+sello+'.ttf')
 if not f.exists():
  font=OpenType(origen,recalcTimestamp=False)
  inst=instantiateVariableFont(font,args,inplace=False)
  inst.recalcTimestamp=False
  inst.save(f)
 PM.registerFont(TTFont(name,str(f),asciiReadable=False))
PM.registerFont(TTFont('M','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',asciiReadable=False))
PM.registerFont(TTFont('S','/usr/share/fonts/truetype/dejavu/DejaVuMathTeXGyre.ttf',asciiReadable=False))
pal=[('#245cad','#e9f1ff'),('#0b7464','#e1f6f0'),('#b64324','#ffede3'),('#6043a1','#f1ebfe'),('#8c4a19','#fff1d4')]
W,H=A4;X=38;U=W-2*X
ink='#142e3c';muted='#415765';white='#ffffff';line='#d7e3ea';bg='#f1f5f7'
def palindex(d):
 text=d.get('subject','')
 if re.search('Matemática|Física|Cálculo|Álgebra|Geometría',text):return 0
 if 'Inglés' in text or d.get('zone')=='U':return 3
 if 'Comunicación' in text or 'Lengua' in text or d.get('zone')=='A':return 2
 if re.search('Social|Historia|Arte',text):return 4
 return 1
missing=set()
def parts(txt,font):
 last=font;word=''
 for char in str(txt):
  actual=next((i for i in [font,'K','M','S'] if ord(char) in PM.getFont(i).face.charWidths),None)
  if char=='\ufe0f':continue
  if not actual and emofile(char):
   if word:yield last,word;word=''
   yield 'pic',char
   continue
  if not actual:
   missing.add(char);actual='K'
  if actual!=last and word:
   yield last,word;word=''
  last=actual;word+=char
 if word:yield last,word
from functools import lru_cache
@lru_cache(maxsize=50000)
def width(v,f,sz):
 if not v:return 0
 return sum((sz*1.16 if font=='pic' else PM.stringWidth(t,font,sz)) for font,t in parts(v,f))
def lines(text,f,s,w):
 rows=[]
 for para in str(text).splitlines():
  row='';used=0;space=width(' ',f,s)
  for t in para.split():
   tw=width(t,f,s)
   if row and used+space+tw>w-.4:
    rows.append(row);row='';used=0
   while tw>w:
    i=max(1,int(len(t)*w/tw))
    while i>1 and width(t[:i],f,s)>w:i-=1
    rows.append(t[:i]);t=t[i:];tw=width(t,f,s)
   used+=tw+(space if row else 0);row+=(' ' if row else '')+t
  rows.append(row)
 return rows or ['']
def grade(d):
 g=d.get('grade',1)
 if d.get('zone')=='U':return f'Ciclo sugerido {g}'
 if d.get('zone')=='A':return 'Admisión'
 return f'{g if g<=6 else g-6}.º de '+('primaria' if g<=6 else 'secundaria')
def diags(d):
 if 'diagram' in d:return d['diagram']
 ls=[]
 for t in d['sections'][:4]:
  txt=re.split(r'(?<=[.!?])\s+',t['text'])[0]
  ls.append(dict(label=t['title'],detail=txt))
 return dict(title='Conceptos clave',items=ls)
class Book:
 def __init__(self,path,title,d):
  self.c=Canvas(str(path),pagesize=A4,pageCompression=1,invariant=True)
  self.c.setTitle(title);self.c.setAuthor('Kantu Perú');self.c.setCreator('Kantu Perú · Material educativo independiente')
  self.d=d;self.co,self.light=pal[palindex(d)];self.toc=[];self.n=0;self.sizes=[]
 def box(self,x,y,w,h,c,r=10):
  self.c.setFillColor(HexColor(c));self.c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
 def stroke(self,x,y,x2,y2,c=line,lw=1):
  self.c.setStrokeColor(HexColor(c));self.c.setLineWidth(lw);self.c.line(x,H-y,x2,H-y2)
 def text(self,x,y,text,sz=13,f='K',color=ink,w=U,align=0):
  text=str(text).replace('\n',' ')
  tw=width(text,f,sz)
  if tw>w:sz*=w/tw;tw=w
  x-=tw*align;self.c.setFillColor(HexColor(color))
  for font,t in parts(text,f):
   if font=='pic':
    picture=svg2rlg(str(emofile(t)));self.c.saveState();self.c.translate(x,H-y-sz*1.08)
    self.c.scale(sz*1.05/picture.width,sz*1.05/picture.height)
    renderPDF.draw(picture,self.c,0,0);self.c.restoreState();x+=sz*1.16;continue
   self.c.setFont(font,sz);self.c.setFillColor(HexColor(color));self.c.drawString(x,H-y-sz,t);x+=PM.stringWidth(t,font,sz)
 def paragraph(self,x,y,text,sz=14,f='K',color=ink,w=U,lh=1.32):
  for row in lines(text,f,sz,w):
   self.text(x,y,row,sz,f,color,w);y+=sz*lh
  return y
 def header(self,label,add=True):
  self.n+=1
  if add:
   self.toc.append([1,label,self.n]);mark=f'k{self.n}';self.c.bookmarkPage(mark);self.c.addOutlineEntry(label,mark,0,False)
  self.box(X,25,27,27,self.co,8);self.text(X+13.5,27,'K',16,'B',white,24,.5)
  self.text(X+36,28,'Kantu Perú',14.7,'B',ink,140)
  self.text(W-X,29,label,12,'B',self.co,U-165,1)
  self.stroke(X,64,W-X,64)
  self.stroke(X,H-48,W-X,H-48)
  if self.n==1 and (self.d.get('iconos') or self.d.get('id') in ['c0106','c0107','c0108']):
   self.text(W-X-31,H-38,'Twemoji © Twitter · CC BY 4.0',8.5,'K',muted,115,1)
   self.c.linkURL('https://github.com/jdecked/twemoji/blob/main/LICENSE-GRAPHICS',(W-X-150,24,W-X-28,44),relative=0,thickness=0)
  self.text(X,H-38,self.d['subject']+'   /   '+grade(self.d),10,'K',muted,U-82)
  self.text(W-X,H-39,f'{self.n:02d}',11,'B',self.co,62,1)
 def end(self):
  self.c.showPage()
 def save(self):self.c.save()
 def tabla(self,datos,tamano,y=None):
  """Mide y, al proporcionar la posición, dibuja el cuadro usado en la actividad."""
  cabeceras=datos['headers']
  filas=[[str(x) for x in fila] for fila in [cabeceras]+datos['rows']]
  assert cabeceras and all(len(fila)==len(cabeceras) for fila in filas),self.d['id']
  titulo=datos.get('caption') or 'Datos de la actividad'
  tamano=min(13.4,tamano*.89)
  margen=tamano*.62
  # Repartir el espacio con preferencia a las columnas de texto largo.
  pesos=[]
  for col in range(len(cabeceras)):
   ancho=max(width(fila[col],'B' if i==0 else 'K',tamano) for i,fila in enumerate(filas))
   pesos.append(max(50,ancho)**.72)
  anchos=[peso*U/sum(pesos) for peso in pesos]
  alto=len(lines(titulo,'B',tamano*1.06,U))*tamano*1.06*1.32+margen
  if y is not None:self.paragraph(X,y,titulo,tamano*1.06,'B',self.co)
  for i,fila in enumerate(filas):
   fuente='B' if not i else 'K'
   partes=[lines(celda,fuente,tamano,a-2*margen) for a,celda in zip(anchos,fila)]
   h=max(map(len,partes))*tamano*1.23+1.35*margen
   if y is not None:
    pos=y+alto
    self.box(X,pos,U,h,self.co if i==0 else self.light if i%2==0 else white,0)
    x=X
    for j,(a,filasTexto) in enumerate(zip(anchos,partes)):
     if j and i:self.stroke(x,pos,x,pos+h,line,.65)
     for n,t in enumerate(filasTexto):
      self.text(x+margen,pos+.54*margen+n*tamano*1.23,t,tamano,fuente,white if i==0 else ink,a-2*margen)
     x+=a
    if i:self.stroke(X,pos+h,W-X,pos+h,line,.7)
   alto+=h
  return alto
 def layout(self,y,bottom,blocks,maxsize=15):
  def measure(b,size):
   tag=b[0]
   if tag=='blank':return b[1]*size/15
   if tag=='source':return 1.8*size
   if tag=='tabla':return self.tabla(b[1],size)
   if tag=='options':return (sum(len(lines(a,'K',size*.93,U-31)) for a in b[1])*1.21+.26*len(b[1]))*size
   size2=size*(1.18 if tag=='head' else 1)
   margin={'step':43,'high':34,'subtitle':0,'tip':34,'question':35}.get(tag,0)
   font='B' if tag in ('head','question','subtitle') else 'K'
   n=len(lines(b[1],font,size2,U-margin))
   return n*size2*1.32+({'tip':22,'step':9,'high':22,'head':5,'question':4}.get(tag,0))
  size=maxsize
  while sum(measure(b,size) for b in blocks)>bottom-y and size>8:size-=.25
  if size<9:print('LETRA',self.d['id'],self.n,size)
  self.sizes.append(size)
  assert sum(measure(b,size) for b in blocks)<=bottom-y+.1,(self.d['id'],self.n,size,'overflow')
  for b in blocks:
   tag,val=b[:2];h=measure(b,size)
   if tag=='head':self.paragraph(X,y,val,size*1.18,'B',self.co)
   elif tag=='tabla':self.tabla(val,size,y)
   elif tag=='subtitle':self.paragraph(X,y,val,size,'B')
   elif tag=='text':self.paragraph(X,y,val,size)
   elif tag in ('tip','high'):
    self.box(X,y,U,h,self.light if tag=='high' else bg,11)
    self.paragraph(X+17,y+10,val,size,'K',ink,U-34)
   elif tag in ('step','question'):
    side=min(29,size*1.62);self.box(X,y,side,side,self.co if tag=='step' else self.light,side/2)
    self.text(X+side/2,y+size*.13,b[2],size*.87,'B',white if tag=='step' else self.co,side-2,.5)
    self.paragraph(X+(43 if tag=='step' else 35),y,val,size,'B' if tag=='question' else 'K',ink,U-(43 if tag=='step' else 35))
   elif tag=='options':
    yy=y
    for i,opt in enumerate(val):
     self.text(X+3,yy,chr(65+i)+'.',size*.89,'B',self.co,25)
     yy=self.paragraph(X+31,yy,opt,size*.93,'K',ink,U-31,1.21/.93)+size*.26
   elif tag=='source':
    fs=size*.85;self.text(X,y,val,fs,'B',self.co,U-6);self.stroke(X,y+fs*1.25,W-X,y+fs*1.25)
    self.c.linkURL(b[2],(X,H-y-h,W-X,H-y+2),relative=0,thickness=0)
   y+=h
  return y
 def title(self,title,sz=24,y=79):
  while len(lines(title,'B',sz,U))>2:sz-=1
  return self.paragraph(X,y,title,sz,'B',ink,U,1.23)+14
 def poster(self,svg):
  d=self.d;diagram=diags(d)
  self.header('Esquema de estudio')
  self.text(X,76,grade(d).upper()+'    /    '+d['subject'].upper(),11.8,'B',self.co)
  y=self.title(d['title'],27,95)
  drawing=svg2rlg(io.BytesIO(svg.encode('utf8')))
  def setFace(item):
   if hasattr(item,'fontName') and hasattr(item,'text'):
    item.fontName='B' if 'Bold' in item.fontName else 'K'
    if any(ord(c) not in PM.getFont(item.fontName).face.charWidths for c in item.text):item.fontName='M'
   for child in getattr(item,'contents',[]):setFace(child)
  setFace(drawing)
  scale=U/drawing.width
  self.c.saveState();self.c.translate(X,H-y-drawing.height*scale)
  self.c.scale(scale,scale);renderPDF.draw(drawing,self.c,0,0);self.c.restoreState()
  y+=drawing.height*scale+12
  blocks=[('head',diagram['title']),('blank',6)]
  for i,e in enumerate(diagram['items']):blocks+= [('step',e['label']+'. '+e['detail'],i+1),('blank',4)]
  blocks.extend([('blank',4),('high',d.get('takeaway') or d['intro'])])
  self.layout(y,H-62,blocks,17 if d.get('grade',5)<4 else 15.6);self.end()
 def learn(self):
  d=self.d;self.header('Estudio')
  y=self.title(d['title'],25);blocks=[('high',d['intro']),('blank',19)]
  if d.get('audioText'):blocks+=[('head','Para leer en voz alta'),('text',d['audioText']),('blank',14)]
  for part in d['sections']:blocks+=[('head',part['title']),('text',part['text']),('blank',19)]
  if d.get('table'):blocks+=[('tabla',d['table']),('blank',17)]
  blocks+=[('head','Investiga en tu entorno'),('tip',d['research']),('blank',13)]
  y=self.layout(y,H-66,blocks,17 if d.get('grade',5)<=3 else 15.5)
  if y<H-149:
   self.text(X,y+4,'Mi explicación o dibujo',11.2,'B',muted)
   for j in range(1,int((H-y-71)//23)+1):self.stroke(X,y+17+j*23,W-X,y+17+j*23)
  self.end()
 def problem(self):
  d=self.d;self.header('Ejemplo resuelto')
  y=self.title('Paso a paso',27)
  blocks=[('high',d['problem']),('blank',20)]
  for i,t in enumerate(d['steps']):blocks.extend([('step',t,i+1),('blank',7)])
  blocks.extend([('head','Respuesta'),('high',d['answer']),('blank',27),('head','Para estudiar con IA'),('text',d['prompt']),('blank',7),('text',('Con ayuda de un adulto, ' if d.get('zone')=='C' and d.get('grade',7)<=6 else 'En un asistente externo, ')+'usa esta consigna sin datos personales. Comprueba los resultados con tus fuentes.')])
  self.layout(y,H-63,blocks,16.8 if d.get('grade',5)<4 else 15.2);self.end()
 def quiz(self):
  d=self.d;self.header('Práctica')
  y=self.title('Resuelve y explica',25)
  blocks=[]
  for i,a in enumerate([d['quiz']]+d.get('extras',[])):
   blocks+=[('question',a['q'],i+1),('blank',6)]
   if a.get('options'):blocks+=[('options',a['options'])]
   else:blocks+=[('text','Respuesta  _____________________________________________')]
   blocks+=[('blank',18)]
  y=self.layout(y,H-100,blocks,17 if d.get('grade',5)<=3 else 15.6)
  if y<H-168:
   self.text(X,y,'Dibuja o escribe cómo lo pensaste',12,'B',muted)
   for j in range(1,int((H-y-78)//24)+1):self.stroke(X,y+17+j*24,W-X,y+17+j*24)
  self.end()
 def solutions(self):
  d=self.d;self.header('Claves y fuentes')
  y=self.title('Comprueba tus respuestas',24)
  blocks=[]
  for i,a in enumerate([d['quiz']]+d.get('extras',[])):
   answer=chr(65+a['correct'])+'. '+a['options'][a['correct']] if a.get('options') else ' / '.join(a['answers'])
   blocks+=[('question',answer,i+1),('blank',5),('text',a['explanation']),('blank',17)]
  if d.get('competency'):blocks+=[('tip',d['competency']),('blank',18)]
  blocks+=[('head','Referencias'),('text','Toca un título para consultar la fuente en línea.'),('blank',8)]
  for t in d['sources']:blocks.append(('source',t['name'],t['url']))
  blocks+=[('blank',15),('text','Material educativo independiente de Kantu Perú. Actividades de práctica original.')];self.layout(y,H-62,blocks,15.2)
  self.end()
def single(d,force=False):
 id=d['id'];p=DEST/'fichas'/(id+'.pdf');s=DEST/'graficos'/(id+'.svg');h=TMP/(id+'.json')
 svg=schoolart(d)
 sig=hashlib.sha256((json.dumps(d,sort_keys=True,ensure_ascii=False)+svg+PDFHASH).encode()).hexdigest()
 if not force and s.is_file() and p.is_file() and h.exists() and rd(h)['sig']==sig:return rd(h)
 s.write_text(svg)
 alt=d['title']+'. '+diags(d)['title']+'. '+(d.get('takeaway') or d['intro'])
 doc=Book(p,d['title'],d)
 doc.poster(svg);doc.learn();doc.problem();doc.quiz();doc.solutions();doc.save()
 data={'sig':sig,'toc':doc.toc,'img':{'path':'graficos/'+s.name,'alt':alt},'size':min(doc.sizes),'pages':doc.n};savej(h,data,True)
 return data
PDFHASH=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('--grade',type=int);ap.add_argument('--subject');ap.add_argument('--ids',nargs='+');ap.add_argument('--force',action='store_true')
 args=ap.parse_args()
 arr=datas()
 if args.grade:arr=[d for d in arr if d['zone']=='C' and d['grade']==args.grade]
 if args.subject:arr=[d for d in arr if d['subject']==args.subject]
 if args.ids:arr=[d for d in arr if d['id'] in args.ids]
 index=rd(PERU/'pdfindex.json',{});v=rd(PERU/'ilustraciones.json',{})
 sizes=[];n=0;ts=time.time()
 for i,d in enumerate(arr):
  out=single(d,args.force)
  sizes.append(out['size']);n+=out['pages'];index[d['id']]=out['toc'];v[d['id']]=out['img']
  if i%150==149:print(i+1,round(time.time()-ts,1),flush=True)
 savej(PERU/'pdfindex.json',index,True);savej(PERU/'ilustraciones.json',v,True)
 print('Procesados',len(arr),'ficheros',n,'páginas, letra mín.',min(sizes,default=0),'tiempo',round(time.time()-ts,2),'s. Faltan signos',repr(missing))
