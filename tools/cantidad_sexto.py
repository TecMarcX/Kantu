"""Modelos de valor posicional, repartos, divisibilidad, potencias y medidas para sexto."""
from figures import SVG, ink, blue, mint, gold, violet, red, gray, white, A, B
from fractions import Fraction
from math import gcd, isqrt

def numero(n):
 return format(n,',').replace(',',' ')

def centimos(n):
 return f'{numero(n//100)},{n%100:02}'

def etiqueta(t):
 return t.replace('_',' ')

def cantidad6(figura):
 _,tipo,*datos=figura.split()
 s=SVG(0)
 def recuadro(x,y,a,b,t,grande,color):
  s.box(x,y,a,b,white,16)
  s.text(x+a/2,y+b*.34,t,25,color,w=a-20)
  s.text(x+a/2,y+b*.78,grande,37,ink,w=a-20)
 if tipo=='pasos':
  assert len(datos)==7
  for i in range(3):
   recuadro(25+235*i,49,198,156,etiqueta(datos[2*i]),etiqueta(datos[2*i+1]),A[i])
   if i<2:s.arrow(224+235*i,130,252+235*i,130,gray,5)
  s.cap(etiqueta(datos[-1]))
 elif tipo=='cuenta':
  assert len(datos)==7
  for i in range(3):
   s.box(35,24+78*i,650,68,white,16)
   s.box(35,24+78*i,209,68,A[i],16)
   s.text(140,67+78*i,etiqueta(datos[2*i]),26,white,w=187)
   s.text(460,69+78*i,etiqueta(datos[2*i+1]),33,ink,w=390)
  s.cap(etiqueta(datos[-1]))
 elif tipo=='tabla':
  n,clave=map(int,datos)
  assert 0<=n<1000000 and 0<=clave<6
  for i,(cifra,titulo) in enumerate(zip(f'{n:06}',('UM','C','D','U','d','c'))):
   x=80+i*110+(12 if i>3 else 0)
   s.box(x-47,28,94,144,violet if i==clave else white,13)
   s.text(x,74,titulo,30,white if i==clave else mint)
   s.text(x,147,cifra,62,white if i==clave else ink)
   s.text(x,218,centimos(int(cifra)*10**(5-i)),24,ink,w=103)
  s.text(465,151,',',57,red)
  s.cap(f'{centimos(n)}     ·     d = décimos     c = centésimos')
 elif tipo=='cien':
  n=int(datos[0]);assert 0<=n<=100
  for i in range(100):
   color=(blue if i//10<(n//10) else mint) if i<n else white
   s.box(49+22*(i%10),28+22*(i//10),20,20,color,3)
  a=Fraction(n,100)
  for i,v in enumerate((f'{n} de 100',f'{a.numerator}/{a.denominator}',centimos(n))):
   s.box(310,25+77*i,352,64,white,13)
   s.text(486,69+77*i,v,36,A[i])
  s.cap(f'{n} % del cuadrado está pintado')
 elif tipo=='criba':
  n=int(datos[0]);assert n==30
  for i in range(1,n+1):
   x=31+66*((i-1)%10)
   y=32+71*((i-1)//10)
   primo=i>1 and all(i%d!=0 for d in range(2,isqrt(i)+1))
   s.box(x,y,58,57,mint if primo else white,10)
   s.text(x+29,y+38,i,27,white if primo else gray)
   if not primo and i>1:s.line(x+5,y+50,x+53,y+7,red,3)
  s.cap('En verde, los primos del 2 al 30')
 elif tipo=='divisores':
  n=int(datos[0]);pares=[(j,n//j) for j in range(1,isqrt(n)+1) if n%j==0]
  assert len(pares)<=6 and n>1
  s.text(360,53,f'Pares de factores de {n}',32)
  ancho=640/len(pares)
  for i,(a,b) in enumerate(pares):
   x=40+ancho*(i+.5)
   s.box(x-ancho*.44,78,ancho*.88,156,white,15)
   s.text(x,124,a,39,blue)
   s.text(x,165,'×',33,gray)
   s.text(x,212,b,39,mint)
  s.cap('Sus divisores son '+', '.join(str(i) for i in sorted({x for p in pares for x in p})))
 elif tipo=='factores':
  n=int(datos[0]);resto=n;divisor=2;factores=[]
  while resto>1:
   if resto%divisor==0:factores.append(divisor);resto//=divisor
   else:divisor+=1
  assert 1<=len(factores)<=6
  s.text(360,48,'Separa un factor primo en cada paso',27)
  ancho=640/(len(factores)+1)
  for i,f in enumerate(factores+[1]):
   x=40+(i+.5)*ancho
   s.dot(x,126,ancho*.33,mint if n==1 else blue)
   s.text(x,137,n,36,white,w=ancho*.6)
   if i!=len(factores):
    s.arrow(x+ancho*.36,126,x+ancho*.63,126,gray,4)
    s.text(x+ancho*.5,219,f'÷ {f}',30,violet)
   n//=f
  s.cap(datos[0]+' = '+' × '.join(map(str,factores)))
 elif tipo=='potencia':
  lado,exponente=map(int,datos)
  assert 1<=lado<=10 and exponente in [2,3]
  distancia=183/lado
  def mosaico(x,y,c):
   for i in range(lado):
    for j in range(lado):
     s.box(x+distancia*i,y+distancia*j,distancia-2,distancia-2,c,3)
  if exponente==3:
   x,y=50,80
   for i in range(lado-1,-1,-1):
    z=45*i/(lado-1)
    s.box(x+z-2,y-z-2,186,186,white,3)
    mosaico(x+z,y-z,A[i%3])
  else:mosaico(64,44,blue)
  recuadro(323,28,355,98,'En cada capa',f'{lado} × {lado} = {lado**2}',blue)
  recuadro(323,138,355,98,'Cantidad de capas',str(lado**(exponente-2)),mint)
  s.cap(f'{lado}'+('²' if exponente==2 else '³')+' = '+' × '.join([str(lado)]*exponente)+f' = {lado**exponente}')
 elif tipo=='barras':
  assert len(datos)==7
  todo=max(1,*[(int(datos[i])+int(datos[i+1])-1)//int(datos[i+1]) for i in (0,3)])
  for j in range(2):
   a,b=map(int,datos[j*3:j*3+2])
   assert 0<=a<=b*todo and b*todo<=45
   ancho=436/todo
   for k in range(todo):
    for l in range(b):
     x=33+k*ancho+l*(ancho-10)/b
     s.box(x,45+j*112,(ancho-10)/b-2,69,A[j] if k*b+l<a else white,3)
    s.box(32+k*ancho,43+j*112,ancho-10,73,'none',4,ink,2)
   s.text(575,92+j*112,etiqueta(datos[j*3+2]),31,A[j],w=203)
  s.cap(etiqueta(datos[-1]))
 elif tipo=='partir':
  a,b,c,d=map(int,datos)
  assert 1<=a<=b and 1<=c<=d and max(b,d)<=16
  for i in range(b):
   for j in range(d):
    s.box(34+318*i/b,27+215*j/d,318/b-2,215/d-2,
     mint if i<a and j<c else B[2] if i<a else white,3,'#bac5e6',1)
  recuadro(375,28,311,96,'Del total',f'{a}/{b}',violet)
  recuadro(375,140,311,95,'De esa parte',f'{c}/{d}',mint)
  x=Fraction(a*c,b*d)
  s.cap(f'{c}/{d} × {a}/{b} = {a*c}/{b*d}'+(f' = {x}' if x.denominator!=b*d else ''))
 elif tipo=='recta':
  a,b,p=map(int,datos[:3])
  assert a<=p<=b and (b-a)%2==0
  s.line(67,148,653,148,ink,5)
  for i in range(11):
   x=67+58.6*i
   s.line(x,133 if not i%5 else 143,x,177 if not i%5 else 161,ink,4)
   if not i%5:s.text(x,214,centimos(a+i*(b-a)//10),25,ink,w=121)
  x=67+(p-a)*586/(b-a)
  s.text(x,57,centimos(p),30,violet,w=118)
  s.arrow(x,70,x,125,violet)
  s.dot(x,148,10,violet)
  s.cap(etiqueta(datos[3]))
 elif tipo=='termometro':
  a,b=map(int,datos[:2])
  assert max(a,b)<=4000 and min(a,b)>=0
  for i,n in enumerate((a,b)):
   y=64+118*i
   s.box(33,y-12,507,24,white,9)
   s.box(45,y-8,max(3,n*490/4000),16,A[i],8)
   s.dot(44,y,18,A[i])
   for j in range(9):
    x=45+490*j/8
    s.line(x,y-18,x,y-13,ink,3)
    if j%2==0:s.text(x,y+51,5*j,22,gray)
   s.text(622,y+10,centimos(n)+' °C',29,A[i],w=135)
  s.cap(etiqueta(datos[2]))
 elif tipo=='tiempo':
  assert len(datos)==5
  a,b,c=map(int,datos[:3])
  assert a<b<c
  def hora(n):return f'{(n//60)%24:02}:{n%60:02}'
  s.line(84,126,631,126,blue,6)
  m=84+(b-a)*547/(c-a)
  for j,(k,x) in enumerate(((a,84),(b,m),(c,631))):
   s.dot(x,126,12,A[j])
   s.text(x,83,hora(k),30,A[j])
  for x,y,tinta,t in ((84,m,blue,b-a),(m,631,violet,c-b)):
   s.arrow(x+10,164,y-8,164,tinta,4)
   s.text((x+y)/2,213,f'{t} min',28,tinta,w=y-x-2)
  s.cap(f'{b-a} + {c-b} = {c-a} min   ·   '+etiqueta(datos[3])+' '+etiqueta(datos[4]))
 else:raise ValueError(figura)
 return s.out()
