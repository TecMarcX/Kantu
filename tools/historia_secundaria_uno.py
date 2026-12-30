"""Perfiles de hallazgos, mapas esquemáticos y cronologías de historia mundial."""
from figures import SVG, ink, blue, mint, gold, violet, red, gray, white, A, B
from cantidad_secundaria import cantidad7
from tecnologia_secundaria_uno import tec7

def mundo7(figura):
 _,tipo,*datos=figura.split()
 if tipo in ('ruta','pasos'):return cantidad7(figura).replace('a, C,','a. C.').replace('d, C,','d. C.')
 if tipo=='barras':return tec7(figura)
 def texto(t):return t.replace('_',' ')
 pie=texto(datos.pop())
 s=SVG(4 if tipo in ('estratos','aldea','casas','tablilla','moneda','centros','acueducto','polis') else 0)
 ocre='#985530'; barro='#cb8143'; dorado='#e8bc6e'; pardo='#673b28'; mar='#b4ddf1'
 def banda(x,y,w,t,c):
  s.box(x,y,w,43,c,10)
  s.text(x+w/2,y+30,t,25,white,w=w-21)
 def hoja(x,y,alto,ancho):
  s.box(x,y,ancho,alto,dorado,9,ocre,3)
  s.box(x+9,y+9,ancho-18,alto-18,'#ffe0aa',5)
 def casa(x,y,d,c=barro):
  s.box(x-d/2,y-d*.45,d,d*.63,white,2,c,3)
  s.path(f'M{x-d*.65} {y-d*.4} l{d*.65} {-d*.49} l{d*.65} {d*.49} Z',c)
  s.box(x-d*.115,y-d*.22,d*.23,d*.4,c,0)
 def etiqueta(x,y,n,c):
  s.dot(x,y,29,c)
  s.text(x,y+10,n,28,white,w=52)
 if tipo=='pareja':
  for i in (0,1):
   x=24+347*i
   s.box(x,32,325,197,white,21)
   s.box(x+18,50,289,56,A[i],15)
   s.text(x+162.5,88,texto(datos[i*2]),29,white,w=262)
   s.lines(x+162.5,168,texto(datos[i*2+1]),w=283,h=94,sz=33,c=ink,n=2)
 elif tipo=='estratos':
  for i,l in enumerate(datos):
   y=24+i*74
   s.box(41,y,456,73,[dorado,barro,ocre][i],3)
   for k in range(7):
    x=82+57*k
    s.oval(x,y+22+17*((k+i)%2),11+k%3*5,6+2*(k%3),[barro,pardo,dorado][i])
   etiqueta(535,y+35,l,A[i])
   s.text(618,y+44,['Arriba','Medio','Fondo'][i],24,ink,w=105)
 elif tipo=='tiempo':
  s.arrow(38,132,685,132,ink,5)
  for i,hito in enumerate(datos):
   x=98+172*i
   s.dot(x,132,13,A[i],white,3)
   s.line(x,148 if i%2 else 116,x,174 if i%2 else 90,A[i],4)
   banda(x-75,176 if i%2 else 45,150,texto(hito),A[i] if i!=3 else ocre)
 elif tipo=='intervalos':
  inicio,fin,a,b=map(int,datos)
  def coord(n):return 56+608*(inicio-n)/(inicio-fin)
  assert inicio>a>b>fin
  s.box(coord(a),37,coord(b)-coord(a),197,'#c6deea',12)
  for i,(ant,rec)in enumerate(((inicio,fin),(a,b))):
   x=coord(ant);y=72+i*84;an=coord(rec)-x
   s.box(x,y,an,46,A[i],11)
   s.text(x+an/2,y+32,'Tramo '+str(1+i),26,white,w=an-18)
   s.text(x,y-13 if not i else y+79,str(ant),25)
   s.text(x+an,y-13 if not i else y+79,str(rec),25)
 elif tipo=='arbol':
  s.line(215,50,215,187,ink,6)
  s.line(108,186,215,186,ink,6)
  s.line(215,50,560,50,ink,6)
  s.line(215,186,382,186,ink,6)
  s.line(382,140,382,222,ink,6)
  for i,(n,y)in enumerate(zip(datos,(50,140,222))):
   if i:s.line(382,y,560,y,ink,6)
   etiqueta(560,y,n,A[i])
  for x,y in ((215,186),(382,186)):s.dot(x,y,10,mint)
  s.text(112,231,'Origen común',22)
  s.text(509,103,'Separación más reciente',21,violet,w=371)
 elif tipo=='huellas':
  for i in range(int(datos[0])):
   x=113+95*i;y=80+95*(i%2);c=blue if i%2 else mint
   s.oval(x-20,y,18,14,c)
   s.oval(x,y,20,24,c)
   for j in range(5):
    s.dot(x+19+(2-abs(2-j))*3,y-23+j*11,4+(j==4*(1-i%2))*2,c)
  s.arrow(56,128,667,128,gray,4)
 elif tipo=='aldea':
  s.path('M 76 148 Q 185 72 297 158 T 655 151',l=blue,lw=21)
  s.oval(112,139,77,51,mar)
  s.oval(112,139,46,24,blue)
  for i in range(3):casa(255+92*i,85,60)
  hoja(549,57,60,103)
  for i,(x,y,w) in enumerate(((29,198,165),(256,199,190),(529,198,164))):
   banda(x,y,w,datos[i],A[i])
 elif tipo=='casas':
  columnas,filas=map(int,datos)
  for j in range(filas):
   for i in range(columnas):
    x=42+i*122;y=30+j*107
    s.box(x,y,120,105,'#f9d699',0,ocre,4)
    s.box(x+16,y+15,37,30,pardo,1)
    s.box(x+45,y+63,55,27,dorado,7)
  s.box(482,42,42,34,pardo,2)
  s.text(568,114,'Abertura',26)
  s.box(482,139,42,34,dorado,2)
  s.text(568,210,'Zona del techo',25)
 elif tipo=='reparto':
  colores=(blue,mint,violet,ocre)
  nums=list(map(int,datos))
  x=43
  for i,n in enumerate(nums):
   w=634*n/sum(nums)
   s.box(x,29,w-1,65,colores[i],3)
   s.text(x+w/2-1,72,n,28,white,w=w-9)
   x+=w
  for i,et in enumerate(['Consumo','Siembra','Emergencia','Por decidir']):
   y=121+(i//2)*65;x=66+(i%2)*327
   s.dot(x,y+21,12,colores[i]);s.text(x+127,y+30,et,27)
 elif tipo=='rio':
  s.box(25,20,670,224,B[4],21)
  s.path('M 157 30 Q 80 82 182 126 T 235 232',l=blue,lw=15)
  s.path('M 575 30 Q 459 99 574 143 T 490 232',l=blue,lw=15)
  banda(222,28,165,'Éufrates',blue);banda(391,182,130,'Tigris',blue)
  s.text(363,139,datos[-1],32,ocre)
 elif tipo=='centros':
  for i,n in enumerate(datos):
   x=193+334*i;c=blue if not i else mint
   s.oval(x,132,155,109,white)
   for q in range(3):
    s.box(x-70+q*16,102-q*17,140-q*32,18,barro,2,pardo,2)
   s.text(x,153,n,30,c)
   for j in [-1,1]:casa(x+71*j,194,35,c)
 elif tipo=='tablilla':
  rotulos=['Inicio','Entrada','Salida','Saldo']
  for i,(nombre,num)in enumerate(zip(rotulos,datos)):
   x=27+169*i
   hoja(x,43,176,155)
   s.text(x+77.5,102,nombre,26,pardo)
   s.line(x+22,127,x+133,127,ocre,2)
   s.text(x+77.5,184,str(num),45,pardo)
 elif tipo=='nilo':
  s.box(25,18,670,225,B[4],19)
  s.box(25,18,670,48,mar,15)
  s.text(183,50,'Mar Mediterráneo',25,ink,w=268)
  s.path('M 331 233 Q 403 188 349 149 Q 328 124 379 100',l=blue,lw=12)
  for x in (320,370,429):s.line(379,100,x,52,blue,8)
  s.text(526,105,'Bajo Egipto',26)
  s.text(519,208,'Alto Egipto',26)
  s.arrow(139,206,139,126,mint,7)
  s.text(139,111,'Norte',26,ink)
 elif tipo=='cuadros':
  cols,filas,n=map(int,datos)
  u=69
  for j in range(cols*filas):
   s.box(34+j%cols*u,132-filas*u/2+(j//cols)*u,u-7,u-7,mint if j<n else white,7)
  s.text(534,117,f'{n} de {cols*filas}',41,ink,w=228)
  s.text(534,174,'coinciden',28,mint)
 elif tipo=='polis':
  s.path('M 34 118 L 168 28 L 280 118 Z',dorado,ocre,2)
  s.box(108,41,120,40,white,0,ocre,2)
  s.path('M 96 42 L 163 13 L 243 42 Z',barro)
  s.box(301,41,175,78,white,6,barro,5)
  for k in range(5):
   s.line(521+k*29,125,537+k*29,33,barro,10)
  for i,(x,w) in enumerate(((39,232),(302,173),(517,157))):
   banda(x,174,w,datos[i],A[i])
 elif tipo=='puertos':
  s.box(25,19,670,222,mar,24)
  s.path('M 46 19 L 218 19 L 158 83 L 201 117 L 105 152 L 25 128 L 25 44 Z',B[4])
  s.path('M 513 241 L 528 164 L 657 120 L 695 159 L 695 213 L 679 241 Z',B[4])
  s.oval(362,77,87,53,B[4])
  pts=[(171,111),(356,117),(532,172)]
  s.line(*pts[0],*pts[1],blue,4);s.line(*pts[1],*pts[2],blue,4)
  for i,(x,y)in enumerate(pts):
   s.dot(x,y,12,mint)
   s.text(x+26 if i==2 else x-16,y-40 if i<2 else y+44,texto(datos[i]),25)
 elif tipo=='grupos':
  p,h,a=map(int,datos)
  for i in range(p):
   s.box(73+20*(i%10),32+20*(i//10),17,17,blue if i<a else gold if i<h else white,3)
  for i,(t,n) in enumerate(zip(['Habitantes','Habilitados','Asistentes'],[p,h,a])):
   y=51+73*i
   s.box(342,y-17,30,30,[white,gold,blue][i],5)
   s.text(529,y+8,str(n)+' '+t.lower(),28,w=297)
 elif tipo=='moneda':
  for i,n in enumerate(datos):
   x=188+346*i
   s.dot(x,108,89,dorado,ocre,5);s.dot(x,108,77,'none',pardo,2)
   if not i:s.star(x,109,49,ocre)
   else:
    for u in (0,1,2):s.box(x-51+u*10,128-u*24,102-20*u,19,ocre,2)
   s.text(x,240,n,27,pardo)
 elif tipo=='acueducto':
  s.path('M 98 76 L 622 142 L 622 231 L 98 231 Z',barro)
  for i in range(6):
   x=112+85*i; y=106+i*11
   s.path(f'M{x} 233 V{y+37} Q{x} {y} {x+33} {y} T{x+66} {y+37} V233 Z',B[4])
  s.arrow(94,64,626,131,blue,7)
  s.text(107,43,datos[0]+' m',28);s.text(614,102,datos[1]+' m',28)
 else:raise ValueError(figura)
 s.cap(pie)
 return s.out()
