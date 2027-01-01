"""Modelos para el análisis de soluciones tecnológicas en segundo de secundaria."""
from math import sin, cos, pi
from figures import SVG, A, B, ink, blue, mint, violet, gold, red, white, gray
from cantidad_secundaria_dos import cantidad8
from tecnologia_secundaria_uno import tec7

def tec8(figura):
 _,tipo,*datos=figura.split()
 if tipo in ('franjas','pares','pasos','recta','cambios'):return cantidad8(figura)
 if tipo=='barras':return tec7(figura)
 variante,nom1,v1,nom2,v2,pie=[d.replace('_',' ') for d in datos]
 v=int(variante)
 s=SVG(('sonido','niebla','puente','lluvia','senal','sol','atril','rueda').index(tipo)%5)
 s.box(20,15,379,232,white,22)
 for i,(etiqueta,valor,c) in enumerate(((nom1,v1,blue),(nom2,v2,mint))):
  y=15+122*i
  s.box(415,y,285,110,white,22)
  s.text(557,y+38,etiqueta,25,c,w=252)
  s.text(557,y+85,valor,34,ink,w=253)
 def medida(x1,x2,y,nombre,c=ink):
  s.line(x1,y,x2,y,c,3)
  for x in [x1,x2]:s.line(x,y-8,x,y+8,c,3)
  s.text((x1+x2)/2,y+32,nombre,24,c,w=x2-x1+16)
 def trazo(puntos,c=blue,a=5):
  for p,q in zip(puntos,puntos[1:]):s.line(*p,*q,c,a)
 if tipo=='sonido':
  if v==1:
   for x in [165,342]:s.box(x,42,25,178,ink,5)
   s.box(310,42,30,178,B[1],6,mint,3)
   for i in range(6):
    for x in [318,331]:s.dot(x,59+i*28,4,mint)
   s.arrow(48,59,151,126,blue)
   s.arrow(148,132,52,201,red)
   s.arrow(219,69,304,127,blue)
   s.arrow(303,135,260,170,red)
   s.text(241,218,'Tela',23,mint)
  else:
   s.box(91,39,236,177,gold,3,ink,4)
   s.box(120.5,68.5,177,118,B[0] if v==2 else B[1],1,ink,3)
   if v==2:
    medida(120.5,297.5,109,'30 cm')
    s.text(208,169,'× 20 cm',25,blue)
   else:
    for x in [125,289]:
     for y in [36,172]:
      s.box(x-11,y,22,48,violet,9)
      s.line(x,y+12,x,y+30,white,3)
    for y in [101,127,153]:s.line(148,y,270,y,mint,4)
 elif tipo=='niebla':
  x=119 if v==1 else 79
  s.box(x,36,189,126,B[1],1,mint,5)
  for i in range(1,9):s.line(x+i*21,37,x+i*21,160,mint,2)
  for i in range(1,6):s.line(x,36+i*21,x+189,36+i*21,mint,2)
  trazo([(x-14,170),(x+205,190),(x+205,206)],ink,7)
  s.path(f'M{x+176} 205 v28 h62 v-28',B[0],blue,4)
  if v==1:
   for y in [54,96,138]:
    for i in range(2):s.dot(47+i*20,y,6,blue)
    s.arrow(81,y,110,y,blue,4)
   for i in range(4):s.marker(140+42*i,78+i%2*42,9,blue)
  elif v==2:
   s.box(111,70,125,58,white,8)
   s.text(173,108,'18 × 12',27,ink)
   s.arrow(334,103,301,181,blue,6)
  else:
   for i in range(20):s.dot(100+(i%5)*33,54+(i//5)*31,9,blue if i!=19 else red,white,2)
   s.arrow(301,128,281,181,mint,4)
 elif tipo=='puente':
  if v==1:
   for x in [47,334]:s.box(x,125,38,84,A[1],6)
   s.path('M48 116 L85 116 Q210 153 335 116 H373','none',ink,6)
   s.box(182,107,56,23,gold,4)
   s.arrow(210,41,210,98,violet)
   medida(86,334,175,'20 cm')
  elif v==2:
   trazo([(54,64),(364,64)],gray)
   for x in [116,302]:s.line(x,54,x,75,blue,5)
   for x in [85,334]:s.arrow(x,88,x,135,mint,4)
   trazo([(116,115),(116,177),(302,177),(302,115)],blue,8)
   medida(116,302,201,'6 cm')
  else:
   s.box(69,65,280,112,B[4],1,ink,3)
   for x in [116,302]:
    for y in range(69,171,17):s.line(x,y,x,y+9,violet,4)
   for x,t in [(92,'2'),(209,'8'),(325,'2')]:s.text(x,131,t,28,ink)
   medida(69,349,199,'12 cm')
 elif tipo=='lluvia':
  if v==1:
   for x,w in ((55,92),(178,184)):
    s.box(x,139,w,71,B[0],2)
    trazo([(x,67),(x,210),(x+w,210),(x+w,67)],ink,5)
    s.line(x,139,x+w,139,blue,4)
    for i in range(w//46):s.arrow(x+23+46*i,40,x+23+46*i,102,blue,4)
    s.text(x+w/2,184,'6 mm',26,blue,w=w-12)
  elif v==2:
   s.path('M50 49 L170 113 L170 224 H244 V113 L364 49 Z',B[0],ink,5)
   s.box(173,151,68,70,blue,0)
   for i in range(6):
    x=72+54*i;s.line(x,31,x,48,blue,4)
   s.arrow(207,73,207,134,blue)
   for i in range(6):s.line(247,151+i*14,267,151+i*14,ink,3)
   s.text(323,194,'5 mm',26)
  else:
   s.box(62,46,298,151,B[4],8)
   for i in range(21):
    x=87+12*i;long=i%5==0
    s.line(x,56,x,112 if long else 82,ink,3)
    if long:s.text(x,144,i,23)
   for i,c in [(15,mint),(17,red)]:s.arrow(87+i*12,217,87+i*12,166,c,4)
 elif tipo=='senal':
  for i in range(2):
   y=35+i*104
   s.box(40,y,336,86,B[0] if v==1 else ink,13)
   if v==1:
    s.dot(81,y+43,20,gray)
    s.box(126,y+24,171+i*37,13,gray,5)
    s.box(126,y+49,126,12,gray,5)
   else:
    c='#7af3bf' if not i else '#ffe07b'
    if not i:trazo([(64,y+43),(78,y+58),(101,y+29)],c,7)
    else:
     s.dot(82,y+43,23,'none',c,5)
     trazo([(82,y+30),(82,y+43),(94,y+49)],c,5)
    s.text(231,y+54,['Disponible','Prestado'][i],31 if v==2 else 42,white,w=231)
 elif tipo=='sol':
  s.dot(90,75,26,gold)
  for i in range(8):
   x,y=cos(i*pi/4),sin(i*pi/4)
   s.line(90+36*x,75+36*y,90+47*x,75+47*y,A[4],4)
  s.box(224,64,127,157,B[4],7,ink,5)
  s.path('M 41 181 L 225 127 V 175 L 41 229 Z',B[0],ink,4)
  for i in range(3):s.arrow(134+i*25,82,151+i*25,141-i*8,A[4],4)
  s.arrow(54,201,197,159,blue,7)
  for y in [99,142,185]:s.line(245,y,307,y,gray,5)
  if v!=3:
   s.arrow(246,161,321,161,mint,5)
   s.arrow(327,151,327,35,mint,6)
   if v==2:
    for x,y in [(283,41),(365,46),(369,87)]:s.dot(x,y,7,blue)
  else:
   s.text(283,55,'Maqueta',23,violet)
   for x in [225,350]:
    for y in [67,216]:s.dot(x,y,9,violet)
 elif tipo=='atril':
  if v==1:
   s.path('M55 173 L237 48 L351 173 Z',B[1],mint,6)
   s.line(55,173,351,173,ink,7)
   s.arrow(228,94,228,175,violet)
   s.dot(228,94,10,violet)
   medida(228,351,200,'5 cm',violet)
   s.text(102,222,'Apoyo',26,ink)
  elif v==2:
   x=46
   for i,(a,c) in enumerate(zip([12,10,8,2],[B[0],B[1],B[2],gold])):
    s.box(x,70,a*10,101,c,1,ink,2)
    if i==3:s.text(x+10,52,'2',24)
    else:s.text(x+a*5,131,a,29,ink)
    x+=a*10
   medida(46,366,193,'32 cm')
  else:
   s.box(82,35,254,178,white,9,ink,4)
   for i in range(4):s.line(116,68+i*26,282-i%3*24,68+i*26,gray,9)
   s.box(65,165,285,50,mint,6)
   s.text(207,199,'Tope de 6 mm',27,white)
   s.line(107,155,310,155,gold,4)
 elif tipo=='rueda':
  if v==1:
   s.line(61,181,354,181,gray,5)
   s.path('M61 181 C82 -43 324 92 354 181','none',blue,8)
   for x in [61,354]:s.dot(x,181,11,violet)
   s.text(207,151,'Curva',26,blue)
   s.text(207,220,'Recta',26,gray)
  elif v==2:
   s.line(46,208,368,208,ink,5)
   s.dot(148,121,86,B[0],blue,6)
   s.line(62,121,234,121,blue,4)
   s.dot(148,121,6,ink)
   s.text(148,99,'8 cm',25)
   s.dot(148,207,9,red)
   s.arrow(257,120,351,120,mint)
  else:
   s.dot(208,132,96,B[1],mint,6)
   for i in range(8):
    x,y=cos(i*pi/4),sin(i*pi/4)
    s.line(208,132,208+96*x,132+96*y,ink,4)
    u=i*pi/4+pi/8
    s.text(208+67*cos(u),141+67*sin(u),i+1,26,ink)
   for x in [207,217]:s.line(x,25,x,51,red,5)
 else:raise ValueError(figura)
 s.cap(pie)
 return s.out()
