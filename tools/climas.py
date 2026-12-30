"""Modelos solares y de territorio para cuarto grado. Dibujos esquemáticos."""
from figures import *
def clima4(k):
 s=SVG(0);k=int(k)
 text,dot,line,box,cap=s.text,s.dot,s.line,s.box,s.cap
 def cloud(x,y,a=1,c=white):
  for dx,dy,r in ((-41,0,21),(-17,-12,29),(17,-9,26),(42,0,21)):dot(x+dx*a,y+dy*a,r*a,c)
  box(x-40*a,y,80*a,21*a,c,9)
 def sun(x,y,r):
  for j in range(12):
   t=pi*j/6;line(x+r*cos(t),y+r*sin(t),x+r*1.26*cos(t),y+r*1.26*sin(t),orange,5)
  dot(x,y,r,gold)
 def tree(x,y):
  line(x,y,x,y-44,'#795435',7)
  s.path(f'M{x-17} {y-12}L{x} {y-59}L{x+17} {y-12}Z',mint)
 def mountain():
  s.path('M24 246L211 205L338 42L442 178L529 214L687 231L687 246Z','#9fb2b0')
  s.path('M24 246L213 205L338 42L314 156L363 246Z','#85979e')
  s.path('M279 118L338 42L396 118L356 99L328 120L315 100Z',white)
 if k==13:
  for i,n in enumerate([3,6]):
   center=196+i*329;box(center-150,13,300,235,white,15);text(center,52,str(n)+' casillas',27,ink)
   for j in range(n):
    x=center-129+86*(j%3);y=72+j//3*70
    box(x,y,82,65,B[i],8)
    for b in range(12//n):
     dot(x+25+31*(b%2),y+(20+26*(b//2) if n==3 else 33),10,A[i])
   text(center,232,str(12//n)+' puntos por casilla',22,A[i],w=275)
  cap('En ambos casos se reparten 12 puntos')
 elif k==14:
  sun(79,131,47)
  dot(485,135,115,blue)
  for i,y in enumerate([30,55,108,133,158,211,236]):
   w=(115**2-(135-y)**2)**.5
   s.arrow(157,y,485-w-6,y,orange if i in (2,3,4) else '#95631c',4)
  line(374,135,598,135,white,3)
  text(484,124,'Ecuador',22,white)
  text(482,58,'Norte',19,white);text(482,226,'Sur',19,white)
  cap('Rayos paralelos y una superficie curva')
 elif k==15:
  dot(218,134,116,'#2075ac')
  for j,(width,c) in enumerate([(90,'#16816f'),(45,'#faba42')]):
   b=width;z=(116**2-b*b)**.5
   s.path(f'M{218-z} {134-b} H{218+z} A116 116 0 0 1 {218+z} {134+b} H{218-z} A116 116 0 0 1 {218-z} {134-b}Z',c)
  line(102,134,334,134,ink,3);text(218,122,'Ecuador',21)
  for i,(name,c,num) in enumerate([('Intertropical',gold,1),('Templadas','#16816f',2),('Polares','#2075ac',2)]):
   y=53+i*80;box(365,y-27,301,59,white,14);dot(399,y+2,16,c);text(441,y+11,str(num),26);text(548,y+10,name,25,w=177)
  cap('Cinco franjas · Modelo simplificado')
 elif k==16:
  sun(96,134,54)
  for i in range(4):s.arrow(195,51+i*54,319,51+i*54,orange,4)
  dot(470,134,113,'#172f50')
  s.path('M470 21 A113 113 0 0 0 470 247Z','#2b8f9c')
  text(416,141,'Día',27,white);text(521,141,'Noche',25,white,w=88)
  for x in [402,538]:dot(x,177,9,gold,white,3)
  for x,y,r in [(503,88,4),(543,68,3),(517,205,3),(570,122,3)]:dot(x,y,r,white)
  cap('Dos lugares en un mismo momento')
 elif k==17:
  sun(360,120,47)
  for i,x in enumerate([168,552]):
   dot(x,120,74,blue)
   line(x-37,205,x+37,35,ink,5)
   line(x-68,90,x+68,150,white,3)
   text(x+51,38,'N',22)
   text(x-55,211,'S',22)
   text(x-10,244,['Junio','Diciembre'][i],25)
   for j in range(3):s.arrow(287+i*146,85+j*35,250+i*220,85+j*35,orange,4)
  cap('El eje conserva su inclinación durante el año')
 elif k==18:
  mountain()
  for x in (539,579,661):tree(x,232)
  cloud(462,107,.78);cloud(527,122,.72)
  for j in range(7):
   x=453+j*16;line(x,143,x-6,158,blue,4)
  s.arrow(654,158,595,124,blue,5);s.arrow(583,94,522,52,blue,5)
  text(569,33,'Aire húmedo del este',23,ink,w=254)
  text(130,104,'Oeste',24,gray)
  s.arrow(255,79,189,80,gray,4)
  cap('Al subir, el aire húmedo puede formar nubes')
 elif k==19:
  mountain()
  s.path('M28 168 Q64 148 101 168T174 168L260 230L257 246H28Z',blue)
  text(124,223,'Mar frío',25,white)
  for j in range(3):cloud(87+j*77,111+12*(j%2),.68)
  text(147,49,'Neblina',25)
  text(561,132,'Costa',24);s.arrow(536,153,506,192,mint,4)
  cap('El mar frío enfría el aire en contacto con él')
 elif k==21:
  box(19,15,682,231,white,18)
  for j,(name,val) in enumerate([('Aramango',1832),('Jazán',1102)]):
   y=74+j*70;text(162,y+7,name,23,ink,w=130,align='end')
   w=val*430/2000;box(178,y-24,w,46,A[j],6);text(178+w+9,y+8,f'{val:,}'.replace(',',' '),22,ink,align='start')
  line(178,38,178,188,ink,3);line(178,188,608,188,ink,3)
  for j in range(5):
   x=178+107.5*j;line(x,187,x,196,ink,3);text(x,223,j*500,19)
  cap('Lluvia anual en milímetros · SENAMHI')
 else:raise ValueError(k)
 return s.out()
