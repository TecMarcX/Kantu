"""Representaciones de cantidad para quinto y sexto de primaria."""
from figures import SVG,ink,mint,blue,gold,white,gray,A,B,red,violet
from fractions import Fraction
from math import gcd
def espacio(numero):
 return format(numero,',').replace(',',' ')
def decimal(decimos):
 return str(decimos//10)+','+str(decimos%10)
def cantidad5(figura):
 _,tipo,*texto=figura.split()
 valores=list(map(int,texto))
 s=SVG(0)
 if tipo=='posicion':
  numero,clave=valores
  assert 0<=numero<=999999 and clave in range(6)
  for i,(rotulo,cifra) in enumerate(zip(('CM','DM','UM','C','D','U'),f'{numero:06}')):
   x=85+i*110
   tinta=violet if clave==5-i else blue if i<3 else mint
   s.box(x-50,38,100,169,tinta if 5-i==clave else white,15)
   s.text(x,86,rotulo,30,white if clave==5-i else tinta)
   s.text(x,174,cifra,65,white if 5-i==clave else ink)
   s.text(x,243,espacio(int(cifra)*10**(5-i)),22,tinta,w=97)
  n=numero//10**clave%10
  s.cap(f'{n} × {espacio(10**clave)} = {espacio(n*10**clave)}')
 elif tipo=='recta':
  inicio,fin,punto=valores
  assert inicio<=punto<=fin and fin>inicio
  s.line(67,155,652,155,ink,6)
  for i in range(11):
   x=67+58.5*i
   s.line(x,132 if i%5==0 else 144,x,179 if i%5==0 else 166,ink,4)
   if i%5==0:s.text(x,216,espacio(inicio+(fin-inicio)*i//10),26,w=120)
  centro=67+(punto-inicio)*585/(fin-inicio)
  s.arrow(centro,86,centro,130,violet)
  s.dot(centro,155,10,violet)
  s.text(max(100,min(620,centro)),67,espacio(punto),36,violet)
  s.cap(f'Distancias a los extremos    {espacio(punto-inicio)} y {espacio(fin-punto)}')
 elif tipo=='decimos':
  a,b=valores;assert 0<=a<=30 and 0<=b<=30
  for i,n in enumerate((a,b)):
   y=26+i*119
   s.box(22,y,104,94,white,17)
   s.text(74,y+60,decimal(n),35,A[i],w=94)
   for j in range(30):
    x=145+18*j+(j//10)*6
    s.box(x,y,16,94,A[i] if j<n else white,3,A[i],1.3)
  signo='<' if a<b else '=' if a==b else '>'
  s.cap(f'{decimal(a)}   {signo}   {decimal(b)}     ·     10 décimos = 1 unidad')
 elif tipo=='lotes':
  total,num,den=valores
  assert total%den==0 and 1<=num<=den<=9 and total//den<=12
  ancho=656/den;cant=total//den
  for k in range(den):
   izq=32+k*ancho
   s.box(izq,26,ancho-5,207,mint if k<num else white,13)
   for j in range(cant):
    columnas=2 if cant>5 else 1
    filas=(cant+columnas-1)//columnas
    s.dot(izq+(ancho-5)*(j%columnas+.5)/columnas,26+207*(j//columnas+.5)/filas,min(14,ancho/columnas/3,72/filas),white if k<num else blue)
  s.cap(f'{num}/{den} de {total}     ·     {num} grupos de {cant} = {num*cant}')
 elif tipo=='producto':
  a,b,c,d=valores;assert 0<a<=b and 0<c<=d
  for i in range(b):
   for j in range(d):
    x=136+538*i/b;y=26+216*j/d
    s.box(x,y,538/b-3,216/d-3,violet if i<a and j<c else '#a8d5f8' if i<a else '#8ae0bc' if j<c else white,5)
  s.text(74,135,f'{c}/{d}',33,mint,w=90)
  s.line(114,30,114,26+216*c/d-5,mint,8)
  s.line(140,12,136+538*a/b-5,12,blue,8)
  s.cap(f'{a}/{b} × {c}/{d} = {a*c}/{b*d}     ·     Cruce en morado')
 elif tipo=='salto':
  base,veces=valores;assert 2<=veces<=10
  ancho=576/veces
  s.line(48,172,681,172,ink,5)
  for i in range(veces+1):
   x=72+i*ancho
   if i<veces:
    s.path(f'M{x} 155 Q{x+ancho/2} 14 {x+ancho} 155','none',blue if i%2==0 else mint,5)
    s.text(x+ancho/2,64,'+'+str(base),25,ink,w=ancho-3)
   s.dot(x,172,9,ink)
   s.text(x,223,espacio(i*base),26,ink,w=min(120,ancho-2))
  s.cap(f'{veces} saltos de {base}     ·     {veces} × {base} = {base*veces}')
 elif tipo=='repartir':
  cantidad,tamano=valores
  cociente,resto=divmod(cantidad,tamano)
  assert 1<=cociente<=8 and 0<=resto<tamano
  ancho=628/cantidad
  for i in range(cociente):
   x=44+i*tamano*ancho
   s.box(x,77,tamano*ancho-5,109,A[i%2],9)
   s.text(x+tamano*ancho/2-3,144,espacio(tamano),37,white,w=tamano*ancho-10)
  if resto:
   s.box(44+cociente*tamano*ancho,77,resto*ancho,109,gold,5)
   s.text(665,51,f'Sobran {resto}',26,ink,align='end')
  s.text(360,236,f'{cociente} grupos completos',29)
  s.cap(f'{espacio(cantidad)} = {espacio(tamano)} × {cociente} + {resto}')
 else:raise ValueError(figura)
 return s.out()
