"""Dibujos didácticos compartidos por las fichas PDF y la interfaz de Kantu."""
from math import sin,cos,pi
from html import escape
from pathlib import Path
import re,unicodedata,hashlib,textwrap
from reportlab.pdfbase.pdfmetrics import stringWidth
root=Path(__file__).resolve().parents[1]
blue='#2867b5';ink='#16334a';gray='#466071';mint='#118374';red='#da5146';gold='#ffbd41';white='#ffffff';green='#76b83a';violet='#7251b8';orange='#f78b3b'
A=[blue,mint,violet,red,'#9c5617']
B=['#e2edff','#d8f5ed','#f0eaff','#ffe9e0','#fff0c8']
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def wrap(txt,size,width,font='Helvetica-Bold'):
 def wid(s):return stringWidth(s,font,size)*1.08
 out=[];line=''
 for word in str(txt).split():
  if line and wid(line+' '+word)>width:out.append(line);line=''
  while wid(word)>width:
   j=1
   while j<len(word) and wid(word[:j+1])<=width:j+=1
   out.append(word[:j]);word=word[j:]
  line=(line+' '+word).strip()
 if line:out.append(line)
 return out
def fmt(v):return str(round(v,2)) if type(v)==float else str(v)
class SVG:
 def __init__(self,key=0):
  self.it=[];self.key=key
  self.box(0,0,720,344,B[key],28)
 def add(self,s):self.it.append(s)
 def elem(self,tag,inner='',**kwargs):
  return self.add('<'+tag+' '+' '.join(f'{k.replace("_","-")}="{fmt(v)}"' for k,v in kwargs.items())+'>'+inner+'</'+tag+'>')
 def box(self,x,y,w,h,c=white,r=12,l='none',lw=0):
  self.elem('rect',x=x,y=y,width=w,height=h,fill=c,rx=r,ry=r,stroke=l,stroke_width=lw)
 def dot(self,x,y,r,c=blue,l='none',lw=0):self.elem('circle',cx=x,cy=y,r=r,fill=c,stroke=l,stroke_width=lw)
 def oval(self,x,y,rx,ry,c):self.elem('ellipse',cx=x,cy=y,rx=rx,ry=ry,fill=c)
 def path(self,d,c='none',l='none',lw=4):self.elem('path',d=d,fill=c,stroke=l,stroke_width=lw,stroke_linejoin='round',stroke_linecap='round')
 def line(self,x1,y1,x2,y2,l=gray,lw=4):self.elem('line',x1=x1,y1=y1,x2=x2,y2=y2,stroke=l,stroke_width=lw,stroke_linecap='round')
 def text(self,x,y,v,size=28,c=ink,bold=True,w=654,align='middle'):
  v=str(v)
  size=min(size,round(size*w/max(1,stringWidth(v,'Helvetica-Bold' if bold else 'Helvetica',size)*1.08),2))
  self.elem('text',escape(v),x=x,y=y,fill=c,font_family='Helvetica, Arial, sans-serif',font_size=size,font_weight='bold' if bold else 'normal',text_anchor=align)
 def lines(self,x,y,v,w=560,h=100,sz=29,c=ink,bold=True,n=4):
  font='Helvetica-Bold' if bold else 'Helvetica'
  while sz>13:
   lines=wrap(v,sz,w,font)
   if len(lines)<=n and len(lines)*sz*1.22<=h:break
   sz-=1
  lines=wrap(v,sz,w,font)
  if len(lines)>n:lines=lines[:n];lines[-1]=lines[-1].rstrip('.,')+'…'
  for i,line in enumerate(lines):self.text(x,y+(i-(len(lines)-1)/2)*sz*1.23+sizeoffset(sz),line,sz,c,bold,w)
 def cap(self,value,c=ink):
  self.box(25,263,670,62,white,20)
  self.text(360,304,value,30,c,w=628)
 def arrow(self,x,y,x2,y2,c=mint,lw=6):
  self.line(x,y,x2,y2,c,lw)
  dx=x2-x;dy=y2-y;n=(dx**2+dy**2)**.5 or 1;dx/=n;dy/=n
  for s in [-1,1]:self.line(x2,y2,x2-15*dx-s*11*dy,y2-15*dy+s*11*dx,c,lw)
 def marker(self,x,y,r,c=red):
  self.dot(x,y+2,r,c);self.dot(x-r*.28,y-r*.28,r*.22,white)
 def star(self,x,y,r,c=gold):
  points=[]
  for j in range(10):
   u=pi*j/5-pi/2;t=r if j%2==0 else r*.48
   points.append(str(round(x+t*cos(u),1))+' '+str(round(y+t*sin(u),1)))
  self.path('M'+' L'.join(points)+'Z',c,'#ba6720',1.6)
 def flower(self,x,y,r):
  for j in range(6):
   t=pi*j/3;self.dot(x+r*.55*cos(t),y+r*.55*sin(t),r*.38,red)
  self.dot(x,y,.43*r,gold)
 def fruit(self,x,y,r,c):
  self.oval(x,y,r*.85,r,c);self.oval(x+r*.25,y-r*.91,r*.48,r*.2,mint)
  for xx,yy in [(-.35,.15),(.15,-.25),(.25,.35),(-.3,-.45)]:self.dot(x+r*xx,y+r*yy,2,'#914627')
 def out(self):return '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="344" viewBox="0 0 720 344">'+''.join(self.it)+'</svg>'
def sizeoffset(sz):return sz*.33
def math1(d,fig):
 if fig.startswith('evalua11 '):
  from evaluacion_secundaria_cinco import evaluacion_cinco
  return evaluacion_cinco(fig.split()[1])
 if fig.startswith('taller11 '):
  from procesos_secundaria_cinco import taller11
  return taller11(fig.split()[1])
 if fig.startswith('participa11 '):
  from participacion_secundaria_cinco import participa11
  return participa11(fig.split()[1])
 if fig.startswith('convive11 '):
  from convivencia_secundaria_cinco import convivencia_cinco
  return convivencia_cinco(fig.split()[1])
 if fig.startswith('espacio11 '):
  from espacio_secundaria_cinco import espacio_cinco
  return espacio_cinco(fig.split()[1])
 if fig.startswith('economia11 '):
  from economia_secundaria_cinco import economia11
  return economia11(fig.split()[1])
 if fig.startswith('indagacion11 '):
  from indagacion_secundaria_cinco import indagacion11
  return indagacion11(fig.split()[1])
 if fig.startswith('fisica11 '):
  from fisica_secundaria_cinco import fisica11
  return fisica11(fig.split()[1])
 if fig.startswith('vida11 '):
  from vida_secundaria_cinco import vida_cinco
  return vida_cinco(fig.split()[1])
 if fig.startswith('tec11 '):
  from tecnologia_secundaria_cinco import tecnologia11
  return tecnologia11(fig.split()[1])
 if fig.startswith('oralidad11 '):
  from oralidad_secundaria_cinco import oralidad11
  return oralidad11(fig.split()[1])
 if fig.startswith('lectura11 '):
  from lectura_secundaria_cinco import lectura_cinco
  return lectura_cinco(fig.split()[1])
 if fig.startswith('redacta11 '):
  from redaccion_secundaria_cinco import redacta11
  return redacta11(fig.split()[1])
 if fig.startswith('geo11 '):
  from geometria_secundaria_cinco import geo11
  return geo11(fig.split()[1])
 if fig.startswith('datos11 '):
  from datos_secundaria_cinco import datos_cinco
  return datos_cinco(fig.split()[1])
 if fig.startswith('comunidades10 '):
  from comunidades_secundaria_cuatro import comunidades10
  return comunidades10(d)
 if fig.startswith('autonomia10 '):
  from autonomia_secundaria_cuatro import autonomia10
  return autonomia10(fig.split()[1])
 if fig.startswith('regularidad11 '):
  from regularidad_secundaria_cinco import regularidad11
  return regularidad11(fig.split()[1])
 if fig.startswith('digital10 '):
  from digital_secundaria_cuatro import digital10
  return digital10(d)
 if fig.startswith('cantidad11 '):
  from cantidad_secundaria_cinco import cantidad11
  return cantidad11(fig.split()[1])
 if fig.startswith('oralap10 '):
  from oral_apoyo_secundaria_cuatro import oralap10
  return oralap10(fig.split()[1])
 if fig.startswith('apoyo10 '):
  from lectura_apoyo_secundaria_cuatro import lectura_apoyo_cuatro
  return lectura_apoyo_cuatro(fig.split()[1])
 if fig.startswith('escrituraapoyo10 '):
  from escritura_apoyo_secundaria_cuatro import apoyo10
  return apoyo10(fig.split()[1])
 if fig.startswith('biblia10 '):
  from biblia_secundaria_cuatro import biblia10
  return biblia10(fig.split()[1])
 if fig.startswith('dialogo10 '):
  from dialogo_secundaria_cuatro import dialogo_cuatro
  return dialogo_cuatro(fig.split()[1])
 if fig.startswith('servicio10 '):
  from servicio_secundaria_cuatro import servicio10
  return servicio10(fig.split()[1])
 if fig.startswith('motriz10 '):
  from motricidad_secundaria_cuatro import motriz10
  return motriz10(fig.split()[1])
 if fig.startswith('salud10 '):
  from salud_secundaria_cuatro import salud_cuatro
  return salud_cuatro(fig.split()[1])
 if fig.startswith('equipo10 '):
  from interaccion_secundaria_cuatro import equipo10
  return equipo10(fig.split()[1])
 if fig.startswith('aprecia10 '):
  from apreciacion_secundaria_cuatro import aprecia10
  return aprecia10(fig.split()[1])
 if fig.startswith('visual10 '):
  from visual_secundaria_cuatro import visual10
  return visual10(fig.split()[1])
 if fig.startswith('escena10 '):
  from escena_secundaria_cuatro import escena_cuatro
  return escena_cuatro(fig.split()[1])
 if fig.startswith('oralin10 '):
  from oral_ingles_secundaria_cuatro import oralin10
  return oralin10(fig.split()[1])
 if fig.startswith('leer10 '):
  from lectura_ingles_secundaria_cuatro import lectura_ingles_cuatro
  return lectura_ingles_cuatro(fig.split()[1])
 if fig.startswith('escribe10 '):
  from escritura_ingles_secundaria_cuatro import escribe10
  return escribe10(fig.split()[1])
 if fig.startswith('propuesta10 '):
  from propuesta_secundaria_cuatro import propuesta10
  return propuesta10(fig.split()[1])
 if fig.startswith('tecnica10 '):
  from tecnica_secundaria_cuatro import tecnica_cuatro
  return tecnica_cuatro(fig.split()[1])
 if fig.startswith('indicador10 '):
  from indicadores_secundaria_cuatro import indicador10
  return indicador10(fig.split()[1])
 if fig.startswith('caja10 '):
  from caja_secundaria_cuatro import caja10
  return caja10(fig)
 if fig.startswith('identidad10 '):
  from identidad_secundaria_cuatro import identidad10
  return identidad10(fig.split()[1])
 if fig.startswith('convive10 '):
  from convivencia_secundaria_cuatro import convivencia_cuatro
  return convivencia_cuatro(fig.split()[1])
 if fig.startswith('participa10 '):
  from participacion_secundaria_cuatro import participa10
  return participa10(fig.split()[1])
 if fig.startswith('etica10 '):
  from etica_secundaria_cuatro import etica10
  return etica10(fig)
 if fig.startswith('andes10 '):
  from andes_secundaria_cuatro import andes10
  return andes10(fig.split()[1])
 if fig.startswith('mapa10 '):
  from geografia_secundaria_cuatro import geografia_cuatro
  return geografia_cuatro(fig.split()[1])
 if fig.startswith('eco10 '):
  from economia_secundaria_cuatro import eco10
  return eco10(fig.split()[1])
 if fig.startswith('mundo10 '):
  from mundo_secundaria_cuatro import mundo10
  return mundo10(fig)
 if fig.startswith('indaga10 '):
  from indagacion_secundaria_cuatro import indagacion_cuatro
  return indagacion_cuatro(fig.split()[1])
 if fig.startswith('vida10 '):
  from vida_secundaria_cuatro import vida10
  return vida10(fig.split()[1])
 if fig.startswith('fisica10 '):
  from fisica_secundaria_cuatro import fisica10
  return fisica10(fig.split()[1])
 if fig.startswith('tec10 '):
  from tecnologia_secundaria_cuatro import tec10
  return tec10(fig)
 if fig.startswith('oralidad10 '):
  from oralidad_secundaria_cuatro import oralidad_cuatro
  return oralidad_cuatro(fig.split()[1])
 if fig.startswith('lectura10 '):
  from lectura_secundaria_cuatro import lectura10
  return lectura10(fig.split()[1])
 if fig.startswith('redaccion10 '):
  from redaccion_secundaria_cuatro import redaccion10
  return redaccion10(fig.split()[1])
 if fig.startswith('datos10 '):
  from datos_secundaria_cuatro import datos10
  return datos10(fig.split()[1])
 if fig.startswith('regularidad10 '):
  from regularidad_secundaria_cuatro import regularidad_cuatro
  return regularidad_cuatro(fig.split()[1])
 if fig.startswith('geo10 '):
  from geometria_secundaria_cuatro import geo10
  return geo10(fig.split()[1])
 if fig.startswith('cantidad10 '):
  from cantidad_secundaria_cuatro import cantidad10
  return cantidad10(fig)
 if fig.startswith('digital9 '):
  from digital_secundaria_tres import digital9
  return digital9(fig.split()[1])
 if fig.startswith('comunidad9 '):
  from comunidades_secundaria_tres import comunidades_tres
  return comunidades_tres(fig.split()[1])
 if fig.startswith('autonomia9 '):
  from autonomia_secundaria_tres import autonomia9
  return autonomia9(fig.split()[1])
 if fig.startswith('oralap9 '):
  from oral_apoyo_secundaria_tres import oralap9
  return oralap9(fig.split()[1])
 if fig.startswith('apoyo9 '):
  from lectura_apoyo_secundaria_tres import lectura_apoyo_tres
  return lectura_apoyo_tres(fig.split()[1])
 if fig.startswith('escrituraapoyo9 '):
  from escritura_apoyo_secundaria_tres import escrituraapoyo9
  return escrituraapoyo9(fig.split()[1])
 if fig.startswith('biblia9 '):
  from biblia_secundaria_tres import biblia9
  return biblia9(fig.split()[1])
 if fig.startswith('dialogo9 '):
  from dialogo_secundaria_tres import dialogo_tres
  return dialogo_tres(fig.split()[1])
 if fig.startswith('servicio9 '):
  from servicio_secundaria_tres import servicio9
  return servicio9(fig.split()[1])
 if fig.startswith('motriz9 '):
  from motricidad_secundaria_tres import motriz9
  return motriz9(fig.split()[1])
 if fig.startswith('salud9 '):
  from salud_secundaria_tres import salud_tres
  return salud_tres(fig.split()[1])
 if fig.startswith('interaccion9 '):
  from interaccion_secundaria_tres import interaccion9
  return interaccion9(fig.split()[1])
 if fig.startswith('aprecia9 '):
  from apreciacion_secundaria_tres import aprecia9
  return aprecia9(fig.split()[1])
 if fig.startswith('visual9 '):
  from visual_secundaria_tres import visual9
  return visual9(fig.split()[1])
 if fig.startswith('escena9 '):
  from escena_secundaria_tres import escena_tres
  return escena_tres(fig.split()[1])
 if fig.startswith('oralin9 '):
  from oral_ingles_secundaria_tres import oralin9
  return oralin9(fig.split()[1])
 if fig.startswith('leer9 '):
  from lectura_ingles_secundaria_tres import lectura_ingles_tres
  return lectura_ingles_tres(fig.split()[1])
 if fig.startswith('escribe9 '):
  from escritura_ingles_secundaria_tres import escribe9
  return escribe9(fig.split()[1])
 if fig.startswith('propuesta9 '):
  from propuesta_secundaria_tres import propuesta9
  return propuesta9(fig.split()[1])
 if fig.startswith('tecnica9 '):
  from tecnica_secundaria_tres import tecnica9
  return tecnica9(fig.split()[1])
 if fig.startswith('indicador9 '):
  from indicadores_secundaria_tres import indicador9
  return indicador9(fig.split()[1])
 if fig.startswith('caja9 '):
  from caja_secundaria_tres import caja9
  return caja9(fig)
 if fig.startswith('identidad9 '):
  from identidad_secundaria_tres import identidad9
  return identidad9(fig.split()[1])
 if fig.startswith('convive9 '):
  from convivencia_secundaria_tres import convivencia_tres
  return convivencia_tres(fig.split()[1])
 if fig.startswith('participa9 '):
  from participacion_secundaria_tres import participa9
  return participa9(fig.split()[1])
 if fig.startswith('etica9 '):
  from etica_secundaria_tres import etica9
  return etica9(fig)
 if fig.startswith('mundo9 '):
  from mundo_secundaria_tres import mundo9
  return mundo9(fig)
 if fig.startswith('eco9 '):
  from economia_secundaria_tres import eco9
  return eco9(fig.split()[1])
 if fig.startswith('mapa9 '):
  from geografia_secundaria_tres import geografia_tres
  return geografia_tres(fig.split()[1])
 if fig.startswith('andes9 '):
  from andes_secundaria_tres import andes9
  return andes9(fig.split()[1])
 if fig.startswith('tec9 '):
  from tecnologia_secundaria_tres import tec9
  return tec9(fig)
 if fig.startswith('indagacion9 '):
  from indagacion_secundaria_tres import indagacion_tres
  return indagacion_tres(fig.split()[1])
 if fig.startswith('fisica9 '):
  from fisica_secundaria_tres import fisica9
  return fisica9(fig.split()[1])
 if fig.startswith('vida9 '):
  from vida_secundaria_tres import vida9
  return vida9(fig.split()[1])
 if fig.startswith('lectura9 '):
  from lectura_secundaria_tres import lectura9
  return lectura9(fig.split()[1])
 if fig.startswith('oralidad9 '):
  from oralidad_secundaria_tres import oralidad_tres
  return oralidad_tres(fig.split()[1])
 if fig.startswith('redaccion9 '):
  from redaccion_secundaria_tres import redaccion9
  return redaccion9(fig.split()[1])
 if fig.startswith('datos9 '):
  from datos_secundaria_tres import datos9
  return datos9(fig.split()[1])
 if fig.startswith('regularidad9 '):
  from regularidad_secundaria_tres import regularidad_tres
  return regularidad_tres(fig.split()[1])
 if fig.startswith('geometria9 '):
  from geometria_secundaria_tres import geometria9
  return geometria9(fig.split()[1])
 if fig.startswith('cantidad9 '):
  from cantidad_secundaria_tres import cantidad9
  return cantidad9(fig)
 if fig.startswith('digital8 '):
  from digital_secundaria_dos import digital8
  return digital8(fig.split()[1])
 if fig.startswith('comunidades8 '):
  from comunidades_secundaria_dos import comunidades_dos
  return comunidades_dos(fig.split()[1])
 if fig.startswith('autonomia8 '):
  from autonomia_secundaria_dos import autonomia8
  return autonomia8(fig.split()[1])
 if fig.startswith('oralapoyo8 '):
  from oral_apoyo_secundaria_dos import oralapoyo8
  return oralapoyo8(fig.split()[1])
 if fig.startswith('apoyo8 '):
  from lectura_apoyo_secundaria_dos import lectura_apoyo_dos
  return lectura_apoyo_dos(fig.split()[1])
 if fig.startswith('escrituraapoyo8 '):
  from escritura_apoyo_secundaria_dos import apoyo8
  return apoyo8(fig.split()[1])
 if fig.startswith('biblia8 '):
  from biblia_secundaria_dos import biblia8
  return biblia8(fig.split()[1])
 if fig.startswith('dialogo8 '):
  from dialogo_secundaria_dos import dialogo_dos
  return dialogo_dos(fig.split()[1])
 if fig.startswith('servicio8 '):
  from servicio_secundaria_dos import servicio8
  return servicio8(fig.split()[1])
 if fig.startswith('motriz8 '):
  from motricidad_secundaria_dos import motriz8
  return motriz8(fig.split()[1])
 if fig.startswith('salud8 '):
  from salud_secundaria_dos import salud_dos
  return salud_dos(fig.split()[1])
 if fig.startswith('interaccion8 '):
  from interaccion_secundaria_dos import interaccion8
  return interaccion8(fig.split()[1])
 if fig.startswith('aprecia8 '):
  from apreciacion_secundaria_dos import aprecia8
  return aprecia8(fig.split()[1])
 if fig.startswith('visual8 '):
  from visual_secundaria_dos import visual8
  return visual8(fig.split()[1])
 if fig.startswith('escena8 '):
  from escena_secundaria_dos import escena_dos
  return escena_dos(fig.split()[1])
 if fig.startswith('oralin8 '):
  from oral_ingles_secundaria_dos import oralin8
  return oralin8(fig.split()[1])
 if fig.startswith('leer8 '):
  from lectura_ingles_secundaria_dos import lectura_ingles_dos
  return lectura_ingles_dos(fig.split()[1])
 if fig.startswith('escribe8 '):
  from escritura_ingles_secundaria_dos import escribe8
  return escribe8(fig.split()[1])
 if fig.startswith('caja8 '):
  from caja_secundaria_dos import caja8
  return caja8(fig)
 if fig.startswith('propuesta8 '):
  from propuesta_secundaria_dos import propuesta8
  return propuesta8(fig.split()[1])
 if fig.startswith('tecnica8 '):
  from tecnica_secundaria_dos import tecnica_dos
  return tecnica_dos(fig.split()[1])
 if fig.startswith('indicador8 '):
  from indicadores_secundaria_dos import indicador8
  return indicador8(fig.split()[1])
 if fig.startswith('identidad8 '):
  from identidad_secundaria_dos import identidad8
  return identidad8(fig.split()[1])
 if fig.startswith('convive8 '):
  from convivencia_secundaria_dos import convivencia_dos
  return convivencia_dos(fig.split()[1])
 if fig.startswith('participa8 '):
  from participacion_secundaria_dos import participa8
  return participa8(fig.split()[1])
 if fig.startswith('etica8 '):
  from etica_secundaria_dos import etica8
  return etica8(fig)
 if fig.startswith('andes8 '):
  from andes_secundaria_dos import andes8
  return andes8(fig.split()[1])
 if fig.startswith('mapa8 '):
  from geografia_secundaria_dos import geografia_dos
  return geografia_dos(fig.split()[1])
 if fig.startswith('eco8 '):
  from economia_secundaria_dos import eco8
  return eco8(fig.split()[1])
 if fig.startswith('mundo8 '):
  from mundo_secundaria_dos import mundo8
  return mundo8(fig)
 if fig.startswith('vida8 '):
  from vida_secundaria_dos import vida8
  return vida8(fig.split()[1])
 if fig.startswith('indaga8 '):
  from indagacion_secundaria_dos import indaga_dos
  return indaga_dos(fig.split()[1])
 if fig.startswith('fisica8 '):
  from fisica_secundaria_dos import fisica8
  return fisica8(fig.split()[1])
 if fig.startswith('tec8 '):
  from tecnologia_secundaria_dos import tec8
  return tec8(fig)
 if fig.startswith('lectura8 '):
  from lectura_secundaria_dos import lectura8
  return lectura8(fig.split()[1])
 if fig.startswith('redaccion8 '):
  from redaccion_secundaria_dos import redaccion8
  return redaccion8(fig.split()[1])
 if fig.startswith('oralidad8 '):
  from oralidad_secundaria_dos import oralidad_dos
  return oralidad_dos(fig.split()[1])
 if fig.startswith('datos8 '):
  from datos_secundaria_dos import datos8
  return datos8(fig.split()[1])
 if fig.startswith('regularidad8 '):
  from regularidad_secundaria_dos import regularidad_dos
  return regularidad_dos(fig.split()[1])
 if fig.startswith('geometria8 '):
  from geometria_secundaria_dos import geometria8
  return geometria8(fig.split()[1])
 if fig.startswith('cantidad8 '):
  from cantidad_secundaria_dos import cantidad8
  return cantidad8(fig)
 if fig.startswith('digital7 '):
  from digital_secundaria_uno import digital7
  return digital7(fig.split()[1])
 if fig.startswith('ciudadania7 '):
  from ciudadania_digital_secundaria_uno import ciudadania_digital_uno
  return ciudadania_digital_uno(fig.split()[1])
 if fig.startswith('autonomia7 '):
  from autonomia_secundaria_uno import autonomia7
  return autonomia7(fig.split()[1])
 if fig.startswith('oralcs7 '):
  from oral_castellano_secundaria_uno import oralcs7
  return oralcs7(fig.split()[1])
 if fig.startswith('lecturacs7 '):
  from lectura_castellano_secundaria_uno import lectura_castellano_uno
  return lectura_castellano_uno(fig.split()[1])
 if fig.startswith('escribir7 '):
  from escritura_castellano_secundaria_uno import escribir7
  return escribir7(fig.split()[1])
 if fig.startswith('relatos7 '):
  from relatos_secundaria_uno import relatos7
  return relatos7(fig.split()[1])
 if fig.startswith('dialogo7 '):
  from dialogo_secundaria_uno import dialogo_uno
  return dialogo_uno(fig.split()[1])
 if fig.startswith('proyecto7 '):
  from proyecto_vida_secundaria_uno import proyecto7
  return proyecto7(fig.split()[1])
 if fig.startswith('motricidad7 '):
  from motricidad_secundaria_uno import motricidad7
  return motricidad7(fig.split()[1])
 if fig.startswith('salud7 '):
  from salud_secundaria_uno import salud_uno
  return salud_uno(fig.split()[1])
 if fig.startswith('interaccion7 '):
  from interaccion_secundaria_uno import interaccion7
  return interaccion7(fig.split()[1])
 if fig.startswith('mirada7 '):
  from apreciacion_secundaria_uno import mirada7
  return mirada7(fig.split()[1])
 if fig.startswith('escena7 '):
  from escena_secundaria_uno import escena_uno
  return escena_uno(fig.split()[1])
 if fig.startswith('creacion7 '):
  from creacion_secundaria_uno import creacion7
  return creacion7(fig.split()[1])
 if fig.startswith('oral7 '):
  from oral_ingles_secundaria_uno import oral7
  return oral7(fig.split()[1])
 if fig.startswith('leer7 '):
  from lectura_ingles_secundaria_uno import lectura_ingles_uno
  return lectura_ingles_uno(fig.split()[1])
 if fig.startswith('escriturain7 '):
  from escritura_ingles_secundaria_uno import escriturain7
  return escriturain7(fig.split()[1])
 if fig.startswith('indicador7 '):
  from indicadores_secundaria_uno import ind7
  return ind7(fig.split()[1])
 if fig.startswith('propuesta7 '):
  from propuestas_secundaria_uno import propuesta7
  return propuesta7(fig.split()[1])
 if fig.startswith('prod7 '):
  from produccion_secundaria_uno import produccion_uno
  return produccion_uno(fig.split()[1])
 if fig.startswith('conv7 '):
  from convivencia_secundaria_uno import convivencia_uno
  return convivencia_uno(fig.split()[1])
 if fig.startswith('identidad7 '):
  from identidad_secundaria_uno import identidad7
  return identidad7(fig.split()[1])
 if fig.startswith('part7 '):
  from participacion_secundaria_uno import part7
  return part7(fig.split()[1])
 if fig.startswith('etica7 '):
  from decisiones_secundaria_uno import etica7
  return etica7(fig)
 if fig.startswith('mapa7 '):
  from geografia_secundaria_uno import geografia_uno
  return geografia_uno(fig.split()[1])
 if fig.startswith('eco7 '):
  from economia_secundaria_uno import eco7
  return eco7(fig.split()[1])
 if fig.startswith('andes7 '):
  from andes_secundaria_uno import andes7
  return andes7(fig.split()[1])
 if fig.startswith('mundo7 '):
  from historia_secundaria_uno import mundo7
  return mundo7(fig)
 if fig.startswith('vida7 '):
  from vida_secundaria_uno import vida7
  return vida7(fig.split()[1])
 if fig.startswith('ind7 '):
  from indagacion_secundaria import indaga7
  return indaga7(fig.split()[1])
 if fig.startswith('fis7 '):
  from fisica_secundaria_uno import fis7
  return fis7(fig.split()[1])
 if fig.startswith('tec7 '):
  from tecnologia_secundaria_uno import tec7
  return tec7(fig)
 if fig.startswith('cant7 '):
  from cantidad_secundaria import cantidad7
  return cantidad7(fig)
 if fig.startswith('reg7 '):
  from regularidad_secundaria import regularidad7
  return regularidad7(fig.split()[1])
 if fig.startswith('datos7 '):
  from datos_secundaria_uno import datos7
  return datos7(fig)
 if fig.startswith('geo7 '):
  from geometria_secundaria_uno import geo7
  return geo7(fig.split()[1])
 if fig.startswith('tic6 '):
  from tic_sexto import tic6
  return tic6(fig.split()[1])
 if fig.startswith('juego6 '):
  from juego_sexto import juego6
  return juego6(fig.split()[1])
 if fig.startswith('mot6 '):
  from movimiento_sexto import mot6
  return mot6(fig.split()[1])
 if fig.startswith('ar6 '):
  from arte_sexto import ar6
  return ar6(fig.split()[1])
 if fig.startswith('esp6 '):
  from espacio_ambiental_sexto import esp6
  return esp6(fig.split()[1])
 if fig.startswith('tierra6 '):
  from tierra_sexto import tierra6
  return tierra6(fig.split()[1])
 if fig.startswith('vida6 '):
  from vida_sexto import vida6
  return vida6(fig.split()[1])
 if fig.startswith('tec6 '):
  from tecnologia_sexto import tec6
  return tec6(fig.split()[1])
 if fig.startswith("cant6 "):
  from cantidad_sexto import cantidad6
  return cantidad6(fig)
 if fig.startswith('reg6 '):
  from regularidad_sexto import regularidad6
  return regularidad6(fig.split()[1])
 if fig.startswith('datos6 '):
  from datos_sexto import datos6
  return datos6(fig)
 if fig.startswith('geo6 '):
  from espacio_sexto import geo6
  return geo6(fig.split()[1])
 if fig.startswith('tic5 '):
  from tic_quinto import tic5
  return tic5(fig.split()[1])
 if fig.startswith('mot5 '):
  from movimiento_quinto import mot5
  return mot5(fig.split()[1])
 if fig.startswith('ar5 '):
  from arte_quinto import ar5
  return ar5(fig.split()[1])
 if fig.startswith('esp5 '):
  from espacio_quinto import esp5
  return esp5(fig.split()[1])
 if fig.startswith('vida5 '):
  from ciencias_quinto import vida5
  return vida5(fig.split()[1])
 if fig.startswith('tec5 '):
  from tecnologia_quinto import tec5
  return tec5(fig.split()[1])
 if fig.startswith("cant5 "):
  from cantidad_quinto import cantidad5
  return cantidad5(fig)
 if fig.startswith('datos5 '):
  from datos_quinto import datos5
  return datos5(fig)
 if fig.startswith('reg5 '):
  from regularidad_primaria import regularidad5
  return regularidad5(fig.split()[1])
 if fig.startswith('geo5 '):
  from geo_quinto import geo5
  return geo5(fig.split()[1])
 if fig.startswith('tic4 '):
  from tic_cuarto import tic4
  return tic4(fig.split()[1])
 if fig.startswith('esp4 '):
  from espacio_primaria import espacio4
  return espacio4(fig.split()[1])
 if fig.startswith('clima4 '):
  from climas import clima4
  return clima4(fig.split()[1])
 if fig.startswith('lect4 '):
  from lectura_cuarto import lect4
  return lect4(fig.split()[1])
 if fig.startswith('data4 '):
  from datos_primaria import datos4
  return datos4(fig)
 if fig.startswith('geo4 '):
  from geo_cuarto import geo4
  return geo4(fig.split()[1])
 if fig.startswith('reg4 '):
  from regularidad_primaria import regularidad4
  return regularidad4(fig.split()[1])
 if fig.startswith('bandas '):
  from barras import bandas
  return bandas(fig)
 if fig.startswith('arte4 '):
  from arte_cuarto import arte4
  return arte4(fig.split()[1])
 if fig.startswith('arte3 '):
  from arte_primaria import arte3
  return arte3(fig.split()[1])
 if fig.startswith('esp3 '):
  from espacio_primaria import espacio3
  return espacio3(fig.split()[1])
 if fig.startswith('geo3 '):
  from geo_primaria import geo3
  return geo3(fig.split()[1])
 if fig.startswith('lect3 '):
  from lectura_primaria import lect3
  return lect3(fig.split()[1])
 s=SVG(0);box,dot,txt,cap,line=s.box,s.dot,s.text,s.cap,s.line
 t,*args=fig.split()
 v=[int(k) if k.isdigit() else k for k in args]
 if t=='numbergrid':
  start,rows,*chosen=v
  for n in range(rows*10):
   x=77+63*(n%10);y=33+205/rows*(n//10+.5);code=n+start
   highlighted=code in chosen
   box(x-30,y-92/rows,60,184/rows,mint if highlighted else white,9)
   txt(x,y+8,code,25 if rows<=5 else 17,white if highlighted else ink)
  cap('Una fila más abajo suma 10' if rows>2 else 'Ordena 20 turnos desde el primero')
 elif t=='order':
  values=sorted(v)
  for i,n in enumerate(values):
   x=143+i*216;box(x-77,54,154,151,white,24)
   txt(x,154,n,68,blue if n!=values[-1] else mint,w=141)
   if i<len(values)-1:txt(x+108,150,'<',44,ink)
  cap('Del menor al mayor')
 elif t=='twoSums':
  a,b,c,e=v
  for i,nums in enumerate(((a,b),(c,e))):
   start=60
   for j,n in enumerate(nums):
    w=600*n/sum(nums);y=33+i*115;box(start,y,w-3,92,[blue,mint][j],15)
    txt(start+w/2,y+60,n,38,white,True,w-8);start+=w
  cap(f'{a} + {b} = {c} + {e}' if a+b==c+e else 'Compara los totales')
 elif t=='bagColors':
  names=['rojas','amarillas','azules'];pals=[red,gold,blue]
  for k,n in enumerate(v):
   x=155+205*k;box(x-90,43,180,147,white,20)
   for j in range(n):s.marker(x+((j%3)-(min(3,n-3*(j//3))-1)*.5)*49,116+(j//3-(int((n-1)//3)/2))*46,20,pals[k])
   txt(x,226,str(n)+' '+names[k],24,ink)
  cap('Solo pueden salir fichas que estén en la bolsa')
 elif t=='barsv':
  n=v[:3];names=v[3:];size=152/max(n)
  colors=[red,blue,mint]
  box(30,12,660,235,white,18)
  for i in range(max(n)+1):
   y=206-size*i;line(98,y,649,y,ink if i==0 else B[0],3 if i==0 else 2)
   txt(71,y+7,i,19,gray)
  for i,j in enumerate(n):
   x=202+169*i
   if j:box(x-43,206-j*size,86,j*size,colors[i],4)
   for k in range(1,j):line(x-43,206-size*k,x+43,206-size*k,white,1.8)
   txt(x,199-size*j,j,22,ink);txt(x,232,names[i],23,ink,True,145)
  cap('Compara las alturas desde el cero')
 elif t=='stars2':
  for i,j in enumerate(v[:3]):
   y=56+i*75;box(25,y-32,670,65,white,13)
   txt(111,y+8,v[i+3],24,ink,True,142)
   for k in range(j):s.star(214+k*54,y,24)
   txt(660,y+9,j*2,28,mint)
  cap('Cada estrella representa dos unidades')
 elif t=='dado':
  n=v[0];box(253,25,214,214,white,30,blue,6)
  for j in ({1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]})[n]:
   dot(304+(j%3)*56,76+(j//3)*56,17,ink)
  cap('Una de las seis caras del dado')
 elif t=='ruleta':
  colors=[red,blue,mint];labels=['Rojo','Azul','Verde'];k=0;n=sum(v)
  for i,num in enumerate(v):
   for j in range(num):
    a=pi*2*k/n;b=pi*2*(k+1)/n
    pts=' '.join(f'L{214+110*sin(a+u*(b-a)/25):.2f} {132-110*cos(a+u*(b-a)/25):.2f}' for u in range(26))
    s.path(f'M214 132 {pts}Z',colors[i],white,4);k+=1
   y=67+67*i;dot(436,y,16,colors[i]);txt(541,y+8,labels[i],27);txt(630,y+8,num,27)
  dot(214,132,11,white);dot(214,132,6,ink);cap(str(n)+' sectores del mismo tamaño')
 elif t=='frames':
  for j,n in enumerate([3,5]):
   x=59+j*276;y=53;z=60
   box(x,y,z*n,z*3,white,0,A[j],6)
   for i in range(1,n):line(x+i*z,y,x+i*z,y+180,A[j],2)
   for i in range(1,3):line(x,y+i*z,x+n*z,y+i*z,A[j],2)
   txt(x+n*30,36,str(n)+' fichas',25,A[j])
   txt(x-25,y+100,'3',25,A[j])
  cap('Dos rectángulos. El de la izquierda es cuadrado.')
 elif t=='semicircle':
  s.path('M162 222 A198 182 0 0 1 558 222',white,mint,10)
  line(162,222,558,222,blue,10)
  dot(162,222,10,ink);dot(558,222,10,ink)
  txt(360,116,'Parte curva',29,mint);txt(360,201,'Tramo recto',27,blue)
  cap('Dos partes completan este marco')
 elif t=='adjacent':
  box(142,28,218,218,B[1],0);box(360,28,218,218,B[2],0)
  line(360,28,360,246,red,4);box(142,28,436,218,'none',0,blue,7)
  for k,(x,y) in enumerate([(142,28),(578,28),(578,246),(142,246)]):
   dot(x,y,12,blue);txt(x+(-32 if x<360 else 32),y+8,k+1,27,blue)
  txt(250,138,'Cuadrado 1',26);txt(465,138,'Cuadrado 2',26)
  cap('Sigue el contorno azul y cuenta sus esquinas')
 elif t=='cubes':
  for i,(u,w) in enumerate([(0,0),(1,0),(2,0),(0,1),(1,1)]):
   x=206+92*u;y=151-92*w
   box(x,y,92,92,[blue,violet][w],0,white,3)
   s.path(f'M{x} {y} l28 -25 h92 l-28 25 z',mint,white,3)
   s.path(f'M{x+92} {y} l28 -25 v92 l-28 25 z',ink,white,3)
   txt(x+46,y+59,i+1,37,white)
  cap('3 cubos abajo y 2 arriba')
 elif t=='gridpath':
  n,block=v;dx=103;x0=360-(n-1)*dx/2
  for i in range(n):
   for k in range(2):
    x=x0+i*dx;y=78+k*dx
    box(x-49,y-49,98,98,white,9)
    if block and k==i==1:line(x-28,y-28,x+28,y+28,red,10);line(x+28,y-28,x-28,y+28,red,10)
  x1=x0+(n-1)*dx
  s.arrow(x0,165,x0,80,blue,8)
  for i in range(n-1):
   x=x0+i*dx
   s.arrow(x+6,78,x+dx-5,78,blue,8)
   if not block:s.arrow(x+8,181,x+dx-10,181,mint,7)
  s.arrow(x1,85,x1,159,blue,8);dot(x0,181,13,ink);s.star(x1,181,19,gold)
  cap('Rodea la casilla con la cruz' if block else 'Compara la ruta azul y la ruta verde')
 elif t=='translate':
  for i in range(4):
   x=147+142*i;box(x-70,80,140,148,white,9)
   if i in (0,3):s.path(f'M{x-49} 203 l49 -96 l49 96 Z',[blue,mint][i//3])
   if i<3:s.arrow(x,47,x+130,47,ink,6)
  cap('Tres pasos a la derecha, sin girar')
 elif t=='turns':
  for i,(dx,dy) in enumerate([(62,0),(0,62),(-62,0)]):
   x=146+214*i;dot(x,105,88,white)
   s.arrow(x-dx,105-dy,x+dx,105+dy,A[i],13)
   txt(x,237,['Inicio','Un cuarto','Dos cuartos'][i],25,A[i])
  cap('Cada giro va en el sentido de las agujas del reloj')
 elif t=='cord':
  for i in range(6):line(144+i*72,42,216+i*72,42,A[i%2],13)
  points=[(302,92),(302,164),(302,236),(374,236),(446,236),(446,164),(446,92)]
  for i in range(6):line(*points[i],*points[i+1],A[i%2],12)
  line(314,92,434,92,red,4);txt(374,130,'2',28,red)
  txt(174,171,'6 tramos',26);txt(564,171,'6 tramos',26)
  cap('La longitud del cordón se conserva')

 elif t in ('digits','calc','equal10'):
  a=int(v[0]);b=0
  if t=='calc':
   a,b,op=v;op='+' if op=='suma' else '−'
   res=a+b if op=='+' else a-b
  count=max(3,len(str(a)),len(str(res)) if t=='calc' else 0)
  heads='Unidades Decenas Centenas Millares DM CM Millones DMillón'.split()[:count][::-1]
  delta=min(610/count,190)
  for k,head in enumerate(heads):
   x=384+delta*(k-(count-1)/2);c=A[k%5]
   box(x-delta*.48,18,delta*.96,230,white,20);txt(x,51,head,24,c,w=delta*.88)
   z=10**(count-k-1)
   if t=='calc':
    for i,n in enumerate([a,b,res]):
     if n>=z or z==1:txt(x,[109,161,229][i],n//z%10,48,ink if i<2 else c)
   else:
    dgt=a//z%10
    txt(x,115,dgt,59,c)
    for n in range(dgt):dot(x+((n%5)-2)*delta*.156,143+(n//5)*26,min(10,delta*.06),c)
    txt(x,225,dgt*z,32,c,w=delta*.86)
  if t=='calc':
   txt(384-delta*count/2-36,156,op,43,ink);line(384-delta*count/2-57,175,384+delta*count/2-10,175,ink,4)
   cap(f'{a} {op} {b} = {res}')
  else:cap(f'{a} = ' + ' + '.join(str(int(m)*10**(len(str(a))-1-j)) for j,m in enumerate(str(a))))
 elif t=='nearest':
  n,m=v;p=n//m*m
  line(70,151,650,151,blue,5)
  for j in range(11):
   x=70+58*j;h=20 if j%5==0 else 9
   line(x,151-h,x,151+h,blue,4)
   if j%5==0:txt(x,218,p+m*j//10,32)
  pos=70+580*(n-p)/m;txt(pos,66,n,35,red)
  s.arrow(pos,80,pos,127,red);dot(pos,151,9,red)
  cap(f'Distancia a {p} = {n-p}      ·      Distancia a {p+m} = {p+m-n}')
 elif t=='scaleKg':
  a,b=v
  for j,n in enumerate([a,b]):
   x=192+336*j
   box(x-137,115,274,129,white,20)
   box(x-110,147,220,72,B[j+1],15);txt(x,195,str(n)+' kg',42,A[j])
   box(x-94,34,188,69,A[j],18)
   line(x-118,106,x+118,106,gray,9)
  txt(360,157,('>' if a>b else '=' if a==b else '<'),48,ink);cap(f'La diferencia es de {abs(a-b)} kg')
 elif t=='duration':
  a,b=v;dist=b-a
  for i in range(dist+1):
   x=80+560*i/dist;h=(a+i-1)%12+1
   if i<dist:s.arrow(x+9,155,x+560/dist-9,155,mint,6)
   dot(x,155,11,blue)
   txt(x,100,f'{h}:00',31,ink,w=490/dist)
   if i>0:txt(x-280/dist,211,'1 h',27,mint,w=450/dist)
  cap('Duración total de '+str(dist)+(' horas' if dist!=1 else ' hora'))

 elif t=='column':
  a,b,op=v;op='+' if op=='suma' else '-';res=a+b if op=='+' else a-b
  for x,head,color in [(342,'Decenas',blue),(509,'Unidades',mint)]:
   box(x-79,16,158,233,white,20)
   txt(x,51,head,24,color)
   for i,n in enumerate([a,b,res]):
    txt(x,[108,160,229][i],n//10 if x==342 else n%10,47,ink if i<2 else color)
  txt(208,158,op,48,ink);line(191,175,567,175,ink,4)
  cap(f'{a} {op} {b} = {res}')
 elif t=='segment':
  total,part=v;parts=[total-part,part];pos=60
  box(60,38,600,75,blue,10);txt(360,89,str(total)+' en total',34,white)
  for i,n in enumerate(parts):
   w=n*600/total;box(pos,128,w-2,80,[mint,violet][i],9)
   txt(pos+w/2,180,n,35,white,True,w-4);pos+=w
  cap(f'{total} - {part} = {total-part}')
 elif t=='run':
  a,b,c=v
  for i,n in enumerate([a,a+b,a+b-c]):
   x=107+251*i;box(x-73,83,146,114,white,19)
   txt(x,155,n,51,A[i])
   if i<2:
    txt(x+125,111,('+'+str(b)) if i==0 else ('-'+str(c)),30,A[i+1])
    s.arrow(x+80,140,x+168,140,A[i+1])
  cap('Inicio        ·        Llegan        ·        Se van')
 elif t=='pago':
  a,b,c=v;rest=c-a-b
  box(51,30,618,68,blue,16)
  txt(360,76,f'Pago con S/ {c}',34,white)
  for i,n in enumerate([a,b,rest]):
   x=157+i*203;box(x-95,109,190,130,white,16)
   txt(x,157,['Cuadernos' if d['grade']>=3 else 'Cuaderno','Colores','Vuelto'][i],26,gray)
   txt(x,208,'S/ '+str(n),38,A[i])
  cap(f'S/ {c} - S/ {a+b} = S/ {rest}')
 elif t=='reloj':
  h,m=v
  x,y=224,134;dot(x,y,112,white,blue,9)
  for j in range(1,13):
   a=pi*j/6;txt(x+87*sin(a),y-87*cos(a)+7,j,21)
  a=pi*m/30;line(x,y,x+72*sin(a),y-72*cos(a),mint,7)
  a=pi*(h+m/60)/6;line(x,y,x+51*sin(a),y-51*cos(a),red,10)
  dot(x,y,9,ink);txt(497,124,f'{h}:{m:02}',62)
  txt(497,167,'Horas y minutos',22,gray)
  cap('Corta = horas     ·     Larga = minutos')
 elif t=='mes':
  first,total,selected=v
  for i,day in enumerate('Lu Ma Mi Ju Vi Sá Do'.split()):
   x=148+i*71;txt(x,37,day,21,gray)
  for j in range(total):
   x=148+(first+j)%7*71;y=65+36*((first+j)//7)
   box(x-30,y-16,60,31,mint if j+1==selected else white,7)
   txt(x,y+7,j+1,21,white if j+1==selected else ink)
  cap('Cada columna corresponde a un día de la semana')
 elif t=='packs':
  count,grams=v;dx=min(612/count,160)
  for i in range(count):
   x=360+(i-(count-1)/2)*dx
   box(x-dx*.43,64,.86*dx,146,white,14,mint,4);box(x-dx*.43,70,.86*dx,26,mint,6)
   txt(x,157,str(grams)+' g',28,blue,True,.78*dx)
  cap(f'{count} grupos de {grams} g = {count*grams} g')
 elif t=='pairs':
  a,b=v[:2];n=max(a,b);dx=min(94,620/n);x0=360-(n-1)*dx/2
  for i in range(n):
   x=x0+i*dx
   if i<min(a,b):box(x-dx*.435,28,dx*.87,209,white,dx*.38);line(x,70,x,196,'#7bbda9',6)
   if i<a:s.marker(x,75,dx*.29,blue)
   if i<b:s.marker(x,180,dx*.29,red)
  if d['id']=='matp020':cap(f'{a+b} en dos grupos iguales de {a}')
  elif d['id']=='matp019':cap(f'{a} + {b} = {a+b}  ·  El doble')
  else:cap(f'{min(a,b)} parejas completas'+(f'  ·  Sin pareja: {abs(a-b)}' if a!=b else '  ·  Cantidades iguales'))
 elif t in ['dots','fruit','compare','coins','bag']:
  a,b=v[:2];special=len(v)>2
  for group,m in enumerate((a,b)):
   x=[184,536][group];box(x-137,25,274,213,white,24)
   color=(red,gold if t in ['fruit','coins'] else mint)[group]
   if t=='bag':color=[blue,mint][group]
   ncol=3 if m<7 else 4 if m<9 else 5;dx=218/ncol
   for i in range(m):
    xx=x+((i%ncol)-(min(ncol,m-ncol*(i//ncol))-1)*.5)*dx;yy=93+65*(i//ncol)-(32 if m>ncol else 0)
    if t=='fruit':s.fruit(xx,yy,26,color)
    elif t=='coins':dot(xx,yy,21,gold,'#ad7322',3);txt(xx,yy+7,'1',21,'#663813')
    else:s.marker(xx,yy,min(dx*.4,26),color)
    if special:line(xx-23,yy+25,xx+23,yy-25,ink,5)
   txt(x,213,('S/ ' if t=='coins' else '')+str(m),39,ink)
  if t=='compare':
   s.path('M376 96 L338 134 L376 172','none',ink,10)
   cap(f'{a} es menor que {b}')
  elif t=='coins':txt(360,151,'+',52);cap('Precio + vuelto = S/ '+str(a+b))
  elif t=='bag':txt(360,151,'+',52);cap(f'{a} azules y {b} verde  ·  Ninguna roja')
  elif special:s.arrow(334,130,385,130);cap(f'Al retirar {a} de {a} no queda ninguna')
  else:txt(360,151,'+',52);cap(f'{a} + {b} = {a+b}')
 elif t=='ten':
  z=v[0];box(92,30,536,209,white,18)
  for j in range(10):
   x=158+101*(j%5);y=85+97*(j//5)
   box(x-43,y-42,86,84,'#eef4fb',12)
   if j<z:s.marker(x,y,32,blue if j<5 else mint)
   else:dot(x,y,29,'none','#a3b5c5',3)
  cap(f'{z} casillas llenas  ·  Faltan {10-z} para diez')
 elif t=='row':
  for i,name in enumerate(v):
   x=88+136*i;box(x-57,28,114,201,white,18)
   s.box(x-43,95,86,61,[blue,mint,red,violet,orange][i%5],28);s.box(x-50,145,100,18,white,0)
   dot(x,85,34,'#613d30');dot(x,94,29,['#e7a76a','#bd784b','#ffc084'][i%3])
   for h in [-9,9]:dot(x+h,92,3,ink)
   s.path(f'M{x-10} 104 q10 10 20 0','none','#863c29',3)
   txt(x,202,name,27,ink,w=102);dot(x,228,20,blue);txt(x,235,i+1,21,white)
  cap('Inicio a la izquierda  ·  Eva es tercera')
 elif t=='line':
  lo,hi,*focus=v;dx=576/(hi-lo)
  box(22,53,676,160,white,29)
  s.arrow(52,126,672,126,ink,4)
  for k in range(lo,hi+1):
   x=67+dx*(k-lo);line(x,114,x,138,gray,3)
   if k in focus:dot(x,125,17,red);s.dot(x,125,6,white)
   txt(x,181,k,min(31,dx*.68),ink if k not in focus else '#b02d25')
  cap({'matp026':'Cada salto avanza dos lugares','matp027':'Al retroceder desde 7 pasas por 6 y 5','matp023':'13  a  10  a  8','matp022':'De 11 a 15 hay 4 saltos','matp008':'7  ·  8  ·  9','matp009':'De menor a mayor: 2, 5 y 8','matp015':'Empieza en 6 y avanza dos pasos'}.get(d['id'],'Recta numérica'))
 elif t=='base':
  n=v[0];a,b=divmod(n,10)
  for x,z,name,c in [(185,a,'decenas',blue),(535,b,'unidades',mint)]:
   box(x-153,21,306,220,white,20)
   for k in range(z):
    if name=='decenas':
     X=x+(k-(z-1)/2)*29
     for j in range(10):box(X-11,37+j*14,22,12,c,2)
    else:box(x+((k%5)-2)*41-17,64+k//5*47,34,34,c,5)
   txt(x,216,str(z)+' '+(name if z!=1 else name[:-1] if name=='decenas' else 'unidad'),26)
  cap(f'{a*10} + {b} = {n}')
 elif t=='balance' or t=='weight':
  eq=t=='balance'
  dot(360,75,26,gold);s.path('M360 75 L330 232 H390 Z','#4c6992')
  line(105,75 if eq else 36,615,75 if eq else 114,ink,9);dot(360,75,12,gold)
  for x,y in [(173,75 if eq else 46),(547,75 if eq else 104)]:
   s.path(f'M{x-97} {y+120} L{x} {y} L{x+97} {y+120}','none',blue,4)
   s.path(f'M{x-108} {y+120} q108 78 216 0 Z',mint)
   if eq:
    for j in range(5):
     box(x-70+28*j,y+93,25,25,blue if x<360 or j<2 else red,4)
   elif x<360:
    box(x-44,y+66,88,52,gold,15)
    for i in range(5):dot(x-30+i*15,y+81+(i%2)*16,5,'#da8527')
   else:s.path(f'M{x-60} {y+116}l14 -35 36 -20 48 18 16 37Z','#746e72')
  cap('5 = 2 + 3' if eq else 'La piedra pesa más')
 elif t=='shelf':
  for j,(n,c) in enumerate(zip(args,[red,blue,mint])):
   y=30+75*j
   box(205,y,310,62,white,16)
   txt(360,y+42,n,32,c);line(145,y+62,575,y+62,'#b47142',8)
  cap('El libro está entre la taza y la pelota')
 elif t=='path':
  x,y=163,211
  for i in range(5):
   for j in range(3):box(125+i*96,22+j*76,78,67,white,13)
  dot(x,y,15,red)
  for char in args[0]:
   X,Y=x+({'R':1,'L':-1}.get(char,0))*96,y+({'U':-1,'D':1}.get(char,0))*76
   s.arrow(x,y,X,Y,blue,7);x,y=X,Y
  s.star(x,y,25);cap('Dos a la derecha y uno hacia arriba')
 elif t=='lines':
  box(31,28,315,206,white,25);box(374,28,315,206,white,25)
  line(79,159,303,64,blue,9);s.path('M409 158 Q457 -23 535 98 T654 77','none',mint,10)
  txt(188,213,'Recta');txt(531,213,'Curva');cap('Sigue cada línea con el dedo')
 elif t=='shapes' or t=='class':
  s.path('M125 37 L43 195 H207 Z',red)
  if t=='shapes':
   box(287,44,149,149,blue,1);dot(595,122,82,mint)
   for x,y in [(125,37),(43,195),(207,195),(287,44),(436,44),(436,193),(287,193)]:dot(x,y,9,gold,ink,2)
   for x,val in [(125,'3 lados'),(363,'4 lados'),(595,'Sin lados rectos')]:txt(x,239,val,24)
   cap('Los puntos marcan los vértices')
  else:dot(304,116,67,red);dot(465,116,67,red);dot(627,116,67,blue);cap('Agrupa por color  ·  3 rojas y 1 azul')
 elif t=='solids':
  dot(118,120,78,blue);s.oval(90,91,25,21,'#95c6ee')
  box(291,73,121,121,red,0);s.path('M291 73l42 -33h121l-42 33Z','#ffad73');s.path('M412 73l42 -33v121l-42 33Z','#b8463f')
  s.oval(594,178,70,22,'#07806c');box(524,65,140,115,'#29aa8a',0);s.oval(594,65,70,24,'#85ddbd')
  for x,l in [(118,'Esfera'),(374,'Cubo'),(594,'Cilindro')]:txt(x,241,l,25)
  cap('Observa las caras planas y las curvas')
 elif t=='split':
  box(72,39,178,178,white,0);line(72,39,250,217,ink,4);s.arrow(285,125,367,125)
  s.path('M411 60 V226 H577Z',blue);s.path('M459 31 H625 V197Z',mint);cap('Un cuadrado  ·  Dos triángulos')
 elif t in ['bars','poll','star']:
  a,b=v[:2];dx=min(72,465/max(a,b))
  for j,k in enumerate([a,b]):
   y=80+103*j;txt(90,y+9,(v[j+2] if len(v)>=4 else str(k)),28,ink,w=139)
   for i in range(k):
    if t=='star':s.star(210+i*dx,y,31,gold if j==0 else orange)
    else:box(183+i*dx,y-28,dx-5,56,blue if j==0 else mint,9)
   if len(v)>=4:txt(185+k*dx+22,y+10,k,30)
  cap('Cada estrella vale un voto' if t=='star' else 'Cuenta desde el mismo inicio')
 elif t=='volume':
  for k,y in [(5,45),(3,148)]:
   for i in range(k):
    x=82+107*i;s.path(f'M{x} {y} l9 72 h55 l9 -72Z',white,blue,3);s.path(f'M{x+6} {y+19}h61l-6 49h-49Z','#49b9d2')
   txt(637,y+49,k,36)
  cap('Una misma unidad para comparar')
 elif t=='week':
  for k,day in enumerate(['Lun','Mar','Mié','Jue','Vie','Sáb','Dom']):
   x=66+k*98;box(x-43,60,86,141,white if k!=3 else mint,20)
   txt(x,115,day,27,ink if k!=3 else white)
   if k in (2,3,4):txt(x,165,['Ayer','Hoy','Mañana'][k-2],19,white if k==3 else red,w=78)
  cap('Una semana tiene siete días')
 elif t=='clock':
  x,y=358,135;dot(x,y,112,white,blue,10)
  for j in range(1,13):a=pi*j/6;txt(x+86*sin(a),y-86*cos(a)+8,j,23)
  line(x,y,x,y-73,mint,8);a=pi*v[0]/6;line(x,y,x+55*sin(a),y-55*cos(a),red,10);dot(x,y,9,ink);cap(f'{v[0]}:00  ·  La aguja larga marca el 12')
 elif t=='pattern':
  for i in range(6):
   x=81+111*i;box(x-48,56,96,128,white,18)
   if i in [0,1,3,4]:s.flower(x,122,44)
   elif i==2:s.path(f'M{x-29} 151q-15 -64 61 -70q7 76 -61 70Z',green);line(x-35,159,x+13,109,mint)
   else:txt(x,141,'?',62,violet)
  for x in [47,380]:s.path(f'M{x} 198v22h291v-22','none',blue,6)
  cap('Encuentra la parte que se repite')
 elif t=='birds':
  for j in range(9):
   x=65+j*73;y=152 if j<5 else 86
   s.path(f'M{x-29} {y-17} q24 -4 29 20q8 -25 30 -24','none',blue if j<5 else red,8)
  line(28,188,401,188,'#905d37',13);s.arrow(442,141,669,141,red);cap('9 aves  ·  4 se van  ·  5 se quedan')
 elif t=='pos':
  for i in range(8):
   x=58+86*i
   dot(x,114,36,blue if i<5 else [mint,violet,red][i-5]);txt(x,124,i+1,31,white)
   if i>=5:txt(x,194,['Sol','Luz','Ana'][i-5],28)
  cap('Cinco personas antes de Sol  ·  Ana va octava')
 elif t=='months':
  for i,m in enumerate(['Junio','Julio']):
   x=195+i*325
   box(x-132,23,264,216,white,20);box(x-132,23,264,57,[red,blue][i],15)
   txt(x,64,m,33,white)
   for j in range(30+i):box(x-108+(j%7)*32,92+28*(j//7),24,20,B[i],5)
  cap('Un mes y otro mes suman dos meses')
 elif t=='two':
  for y,a in [(73,3),(184,5)]:
   box(25,y-46,670,93,white,22)
   for i in range(7):
    if i<a:dot(74+i*73,y,25,white,blue,4)
    else:s.flower(74+i*73,y,30)
   txt(596,y+11,f'{a} + {7-a}',33)
  cap('Las dos filas tienen siete flores')
 elif t=='fish':
  for i in range(6):
   x=80+112*i;r=42 if i in [0,2,3,4] else 24
   if i==3:box(x-55,41,110,150,white,20,red,4)
   s.path(f'M{x-r*.6} 121l{-r*.67} {-r*.6}v{r*1.2}Z',mint)
   s.oval(x,121,r*.88,r*.67,blue);dot(x+r*.44,115,5,white);txt(x,230,i+1,29)
  cap('Repite grande y pequeño  ·  Revisa el cuarto')
 elif t=='edge':
  s.oval(288,145,211,89,mint);s.oval(288,145,201,79,'#9fd8f1')
  for x,y,n,c in [(254,148,'Pez',blue),(499,145,'Rana',mint),(615,145,'Zorro',red)]:dot(x,y,15,c,white,3);txt(x,y-31,n,29,ink)
  cap('Dentro  ·  En el borde  ·  Fuera')
 elif t=='door':
  box(33,38,120,188,ink,6);box(50,50,86,176,gold,3);dot(111,147,8,ink)
  for i,name in enumerate(['Ana','Teo','Luz']):
   x=267+170*i;dot(x,90,37,[blue,mint,red][i]);txt(x,175,name,31)
   s.arrow(x+38,204,x-38,204,gray,6)
  cap('Todos miran hacia la puerta')
 elif t=='always':
  for j,day in enumerate(['Lunes','Martes','Miércoles']):txt(300+j*145,50,day,23,ink,w=142)
  for i,task in enumerate(['Leer','Adivinar','Títeres']):
   y=94+i*62;txt(121,y+9,task,27)
   for j in range(3):
    x=300+j*145;box(x-60,y-25,120,50,white,13)
    if i==0 or i==1 and j!=1:dot(x,y,16,mint)
    else:line(x-11,y,x+11,y,gray,4)
  cap('Cada punto marca un día con esa actividad')
 elif t=='array':
  a,b=v;dx=min(220/a,590/b,57)
  for i in range(a):
   for j in range(b):s.marker(360+(j-(b-1)/2)*dx,135+(i-(a-1)/2)*dx,dx*.34,[blue,mint][i%2])
  cap(f'{a} filas de {b}  ·  {a} × {b} = {a*b}')
 # Datos, ciclo IV. barsh/picth/pictv: escala, tres cantidades de pasos y tres etiquetas.
 # freq: tres frecuencias absolutas y tres etiquetas. Los guiones bajos representan espacios.
 elif t in ('barsh','picth','pictv','freq'):
  key=1 if t=='freq' else v[0]
  n=v[-6:-3];labels=[str(name).replace('_',' ') for name in v[-3:]]
  limit=max(1,max(n))
  if t=='freq':
   box(52,14,616,233,white,18)
   box(52,14,616,50,ink,14)
   txt(210,48,'Dato',27,white);txt(510,48,'Frecuencia',27,white)
   line(360,65,360,245,B[0],3)
   for i,count in enumerate(n):
    y=94+i*60
    if i:line(70,y-30,650,y-30,B[0],3)
    txt(210,y+10,labels[i],29,A[i],True,260);txt(510,y+10,count,30,ink,True,224)
   cap(f'Total   {n[0]} + {n[1]} + {n[2]} = {sum(n)}')
  elif t=='barsh':
   box(18,12,684,236,white,18)
   x0=186;dx=465/limit
   for k in range(limit+1):
    x=x0+k*dx
    line(x,27,x,199,ink if k==0 else '#bcd4ee',2.5)
    txt(x,231,k*key,22,gray,True,min(dx*.9,76))
   line(x0,199,651,199,ink,2.5)
   for i,count in enumerate(n):
    y=55+i*57
    txt(99,y+9,labels[i],24,ink,True,141)
    if count:box(x0,y-17,count*dx,34,A[i],0)
    for k in range(1,count):line(x0+k*dx,y-16,x0+k*dx,y+16,white,1.7)
   cap(f'Escala de {key} en {key}')
  elif t=='picth':
   dx=min(75,475/limit)
   for i,count in enumerate(n):
    y=55+i*77
    box(23,y-34,674,68,white,14)
    txt(105,y+9,labels[i],25,A[i],True,142)
    line(188,y-21,188,y+21,B[0],3)
    for k in range(count):s.star(198+(k+.5)*dx,y,min(26,dx*.43))
   cap(f'Cada estrella representa {key} unidades')
  else:
   dy=min(53,182/limit)
   for i,count in enumerate(n):
    x=138+222*i
    box(x-106,12,212,235,white,16)
    for k in range(count):s.star(x,198-(k+.5)*dy,min(25,dy*.46))
    line(x-87,201,x+87,201,B[0],3)
    txt(x,233,labels[i],24,A[i],True,183)
   cap(f'Cada estrella representa {key} unidades')
 else:return None
 return s.out()
spec={'jm02002':'base 46','jm02003':'base 21','jm02004':'line 35 41 38 40','jm02005':'order 15 41 2','jm02006':'column 45 31 suma','jm02007':'column 28 63 suma','jm02008':'column 81 69 resta','jm02009':'segment 39 13','jm02010':'run 17 9 3','jm02014':'pago 5 6 20','c0101':'fruit 4 3','c0102':'birds','c0103':'pattern','c0104':'shapes','c0105':'star 4 2 Mango Papaya'}
def schoolart(d):
 if d.get('graficoSuperior'):
  from figuras_superior import academico
  return academico(d['graficoSuperior'])
 fig=d.get('fig',spec.get(d['id']))
 if fig:
  raw=math1(d,fig)
  if raw:return raw
 icons=d.get('iconos') or supplement.get(d['id'],'').split()
 if icons and d.get('diagram'):return posterCards(d,icons)
 return summaryart(d)
def summaryart(d):
 s=SVG(1)
 items=d.get('diagram',{}).get('items',[])[:3] or [{'label':e['title'],'detail':e['text']} for e in d['sections'][:3]]
 dx=661/len(items)
 for i,e in enumerate(items):
  x=360+dx*(i-(len(items)-1)/2)
  s.box(x-dx/2+6,57,dx-12,247,white,22)
  s.dot(x,63,35,A[i])
  s.text(x,74,i+1,35,white)
  s.lines(x,158,e['label'],dx-35,90,29,A[i],True,3)
  s.lines(x,244,e['detail'],dx-35,95,21,ink,False,4)
 return s.out()

spec.update({'c0201':'base 35','c0202':'array 2 9','c0203':'twoSums 9 4 7 6','c0204':'solids','c0205':'bagColors 4 1 0','g02max01':'numbergrid 1 2 16','g02max02':'numbergrid 11 5 34 44 45','g02max08':'twoSums 3 27 27 3'})
spec.update({'g02mag02':'frames','g02mag03':'semicircle','g02mag04':'adjacent','g02mag08':'cubes','g02mag10':'gridpath 3 1','g02mag12':'gridpath 4 0','g02mag13':'translate','g02mag14':'turns','g02mag18':'cord','g02mag19':'segment 8 5'})
spec.update({f'k1m0{i}':j for i,j in enumerate(['pos','base 43','months','two','fish','edge','door','always','poll 2 2 Soga Ronda'],1)})

from functools import lru_cache
PICTOS=root/'node_modules/@twemoji/svg'
@lru_cache(maxsize=8192)
def emofile(glyph):
 for xx in [glyph,glyph.replace('\ufe0f','')]:
  filename=PICTOS/('-'.join(f'{ord(c):x}' for c in xx)+'.svg')
  if filename.is_file():return filename
 return None
def drawicon(svg,x,y,pict,size):
 f=emofile(pict)
 if not f:return False
 data=f.read_text()
 assert not any(z in data for z in ('<image','<script','foreignObject','href=','url(')),pict
 svg.add(f'<g transform="translate({x-size/2} {y-size/2}) scale({size/36:.5f})">'+data.split('>',1)[-1].split('</svg>')[0]+'</g>')
 return True
supplement={'c0106':'📖 🔍 🧒','c0107':'🖊️ 💌 📝','c0108':'👂 ✋ 💬'}
def posterCards(d,icons):
 s=SVG(3 if d['subject']=='Inglés' else 2 if d['subject'] in ['Comunicación','Castellano como segunda lengua'] else 1)
 items=d['diagram']['items'][:4];N=len(items);width=684/N
 if N<2:return summaryart(d)
 if d.get('flash'):
  s.box(24,19,672,60,white,21);s.text(360,60,'   '.join(d['flash'].split()),37,ink)
 for i,e in enumerate(items):
  x=360+width*(i-(N-1)/2);color=A[i];start=95 if d.get('flash') else 20
  s.box(x-width/2+7,start,width-14,322-start,white,22)
  size=101 if d.get('flash') else 121
  icon=icons[i%len(icons)]
  if not drawicon(s,x,start+size*.5+17,icon,size):
   drawicon(s,x,start+size*.5+17,['📒','🔍','✏️','📌'][i],size)
  if d.get('flash'):
   s.text(x,251,e['label'],31,ink,True,width-33)
   s.lines(x,286,e['detail'],width-25,52,19,color,False,2)
  else:
   s.lines(x,183,e['label'],width-32,56,25,color,True,2)
   s.lines(x,260,e['detail'],width-34,96,21,ink,False,4)
 return s.out()
