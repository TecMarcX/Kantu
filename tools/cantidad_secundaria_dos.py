"""Representaciones de cantidad del ciclo VI, con las escalas explícitas."""
from fractions import Fraction
from figures import SVG, A, B, gray, white, ink, red, blue, mint, gold, violet

def literal(s):
 return str(s).replace('_',' ').replace('-','−')

def dec(n):
 if isinstance(n,Fraction)and n.denominator not in (1,2,4,5,8,10,16,20,25,32,40,50,64,80,100):
  return literal(n)
 return literal(f'{float(n):.8f}'.rstrip('0').rstrip('.').replace('.',','))

def numero(x):
 return Fraction(x.replace(',','.').replace('−','-'))

def cantidad8(fig):
 _,tipo,*datos=fig.split()
 pie=literal(datos.pop())
 plano=SVG(['pasos','recta','franjas','cambios','potencias','cuadros','pares','tramos','tabla','orden'].index(tipo)%5)
 def recuadro(x,y,w,h,a,b,i=0):
  plano.box(x,y,w,h,white,19)
  plano.text(x+w/2,y+44,literal(a),24,A[i],w=w-24)
  plano.line(x+22,y+64,x+w-22,y+64,B[i],5)
  plano.text(x+w/2,y+h*.74,literal(b),34,ink,w=w-24)
 if tipo=='pasos':
  assert len(datos)==6,fig
  for i in range(3):
   x=22+i*239
   recuadro(x,32,199,191,*datos[i*2:i*2+2],i)
   if i:plano.arrow(x-34,126,x-8,126,A[i],4)
 elif tipo=='pares':
  assert len(datos)==4
  recuadro(31,32,318,192,*datos[:2],0)
  recuadro(371,32,318,192,*datos[2:],1)
 elif tipo=='recta':
  inicio,fin=map(numero,datos[:2])
  n=int(datos[2]); assert 1<=n<=24
  a,x,b,y=datos[3:]
  paso=(fin-inicio)/n
  def sitio(v):return 65+590*float((v-inicio)/(fin-inicio))
  plano.line(55,146,665,146,ink,4)
  for i in range(n+1):
   v=inicio+paso*i
   s=sitio(v);grande=v==0 or i in (0,n)
   h=17 if grande else 9
   plano.line(s,146-h,s,146+h,ink,4)
   if grande or n<=6:plano.text(s,198,dec(v),23,ink,w=99 if n<=6 else 90)
  for v,l,pos,c in [(numero(a),x,48,blue),(numero(b),y,89,mint)]:
   assert inicio<=v<=fin,(v,inicio,fin)
   px=sitio(v);centro=max(115,min(605,px))
   plano.line(px,pos+12,px,136,c,3)
   plano.box(centro-100,pos-27,200,38,white,11)
   plano.text(centro,pos,literal(l),25,c,w=182)
   plano.dot(px,146,9,c,white,2)
 elif tipo in ('franjas','tramos'):
  for i in range(2):
   etiqueta,a,b=datos[3*i:3*i+3]
   a,b=int(a),int(b)
   y=40+111*i
   assert 0<=a<=b and 1<=b<=40
   plano.text(112,y+51,literal(etiqueta),28,A[i],w=163)
   for j in range(b):
    w=475/b
    color=A[i]if j<a else (A[2]if tipo=='tramos' and i else white)
    plano.box(207+j*w,y,w-2.2,81,color,min(7,w/7),A[i],1.3)
 elif tipo=='cambios':
  a,b,c,primero,segundo=datos
  cantidades=list(map(numero,(a,b,c)))
  assert min(cantidades)>=0 and max(cantidades)>0
  for i,(num,etiqueta) in enumerate(zip(cantidades,['Inicio',primero,segundo])):
   x=143+i*217
   h=118*float(num/max(cantidades))
   plano.box(x-67,186-h,134,max(h,1),A[i],7)
   plano.text(x,176-h,dec(num),30,A[i],w=189)
   plano.text(x,231,literal(etiqueta),23,ink,w=188)
  plano.line(38,188,682,188,gray,3)
 elif tipo=='potencias':
  base=numero(datos[0]);exponente=int(datos[1]);assert 0<base and 1<base<=100
  for i in range(4):
   x=32+i*166
   elevado=exponente-i;v=base**elevado
   plano.box(x,31,158,132,white,14)
   plano.text(x+73,84,dec(base),36,A[i],w=75)
   plano.text(x+108,63,literal(elevado),22,A[i],w=50)
   plano.text(x+79,135,literal(v)if base!=10 else literal(f"{float(v):.8f}".rstrip("0").rstrip(".").replace(".",",")),27,ink,w=140)
   if i:
    plano.arrow(x-81,196,x+66,196,ink,3)
    plano.text(x-8,237,'÷ '+dec(base),25,A[i],w=125)
 elif tipo=='cuadros':
  n,m,x,y=map(int,datos[:4])
  assert 0<=x<=n<=20 and 0<=y<=m<=16 and n>0 and m>0
  lado=min(373/n,213/m)
  for j in range(m):
   for i in range(n):
    color=violet if i<x and j<y else B[0]if i<x else B[1]if j<y else white
    plano.box(213-lado*n/2+i*lado,131-lado*m/2+j*lado,lado-1.5,lado-1.5,color,2,ink,1)
  plano.text(551,70,literal(datos[4]),27,ink,w=253)
  plano.text(551,142,f'{x} × {y}',40,violet,w=233)
  plano.text(551,208,literal(datos[5]),27,ink,w=241)
 elif tipo=='tabla':
  assert len(datos)==9
  for i in range(3):
   for j in range(3):
    x=31+220*j;y=25+73*i
    plano.box(x,y,216,69,A[j] if not i else white,10)
    plano.text(x+108,y+44,literal(datos[3*i+j]),26 if i else 23,white if not i else ink,w=194)
 elif tipo=='orden':
  assert len(datos)==7
  for i,digito in enumerate(datos):
   x=36+i*93
   plano.box(x,36,89,159,white,10)
   plano.text(x+44.5,90,'10',30,blue if i<4 else violet)
   plano.text(x+71,69,literal(3-i),18,ink,w=29)
   plano.text(x+44.5,163,digito,41,ink)
  plano.text(360,234,'Parte entera        ,        Parte decimal',24,gray)
  plano.line(406,29,406,196,red,4)
 plano.cap(pie)
 # En algunos visores la fuente Helvetica omite el signo menos del exponente.
 for i,nodo in enumerate(plano.it):
  if nodo.startswith('<text') and any(c in nodo for c in '⁰⁴⁵⁶⁷⁸⁹⁻⁺ⁿ√∛'):
   plano.it[i]=nodo.replace('Helvetica, Arial, sans-serif','DejaVu Sans, Arial, sans-serif')
 return plano.out()
