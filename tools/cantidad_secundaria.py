"""Rectas, repartos, potencias y cantidades con signo para el ciclo VI."""
from figures import SVG, ink, blue, mint, gold, violet, red, gray, white, A, B
from fractions import Fraction
from math import sqrt, floor

def limpio(texto):
 return str(texto).replace('_',' ').replace('-','−').replace('.',',')

def numero(dato):
 return limpio(format(dato,',').replace(',',' '))

def cantidad7(figura):
 _,tipo,*datos=figura.split()
 trazo=SVG(0)
 pie=limpio(datos.pop())
 def caja(x,y,ancho,alto,titulo,valor,color):
  trazo.box(x,y,ancho,alto,white,16)
  trazo.text(x+ancho/2,y+alto*.34,limpio(titulo),26,color,w=ancho-20)
  trazo.text(x+ancho/2,y+alto*.78,limpio(valor),37,ink,w=ancho-20)
 if tipo=='cifras':
  valor,lugar=map(int,datos)
  cadena=str(valor)
  assert 0<valor<10**8 and 0<=lugar<len(cadena)
  ancho=652/len(cadena)
  for i,cifra in enumerate(cadena):
   orden=len(cadena)-1-i
   pos=34+ancho*i
   color=violet if orden==lugar else white
   trazo.box(pos,35,ancho-6,143,color,13)
   trazo.text(pos+ancho/2-3,80,'10'+'⁰¹²³⁴⁵⁶⁷'[orden],26,white if lugar==orden else mint,w=ancho-16)
   trazo.text(pos+ancho/2-3,151,cifra,54,white if lugar==orden else ink)
  digito=int(cadena[-1-lugar])
  trazo.text(360,231,f'{digito} × {numero(10**lugar)} = {numero(digito*10**lugar)}',32,violet)
 elif tipo=='ruta':
  assert len(datos)==6
  for i in range(3):
   caja(27+235*i,47,196,158,datos[2*i],datos[2*i+1],A[i])
   if i<2:trazo.arrow(226+235*i,125,255+235*i,125,gray,5)
 elif tipo=='pasos':
  assert len(datos)==6
  for i in range(3):
   trazo.box(32,19+79*i,656,69,white,15)
   trazo.box(32,19+79*i,182,69,A[i],15)
   trazo.text(123,63+79*i,limpio(datos[2*i]),25,white,w=163)
   trazo.text(449,64+79*i,limpio(datos[2*i+1]),33,ink,w=421)
 elif tipo in ('recta','saltos','marcas'):
  menor,mayor,paso,*puntos=map(int,datos)
  assert menor<mayor and paso>=1 and (mayor-menor)%paso==0 and (mayor-menor)//paso<=14
  def ubicar(n):
   assert menor<=n<=mayor
   return 61+598*(n-menor)/(mayor-menor)
  trazo.arrow(31,173,690,173,gray,4)
  for valor in range(menor,mayor+1,paso):
   pos=ubicar(valor)
   trazo.line(pos,159 if valor==0 else 164,pos,187 if valor==0 else 182,ink,4)
   trazo.text(pos,223,limpio(valor),26,violet if valor==0 else ink,w=min(79,573*paso/(mayor-menor)))
  for i,valor in enumerate(puntos):
   pos=ubicar(valor)
   if tipo=='marcas':
    altura=124-52*(i%2)
    trazo.line(pos,altura+10,pos,155,A[i],3)
    trazo.text(pos,altura,numero(valor),31,A[i])
   elif i:
    anterior=ubicar(puntos[i-1])
    altura=126-54*(i-1)
    regular=valor-puntos[i-1]
    tinta=mint if regular>0 else red
    trazo.line(anterior,altura,anterior,151,tinta,3)
    trazo.line(pos,altura,pos,151,tinta,3)
    trazo.arrow(anterior,altura,pos,altura,tinta,5)
    trazo.text((anterior+pos)/2,altura-16,limpio(f'{regular:+}'),30,tinta)
   trazo.dot(pos,173,11,A[i],white,2)
 elif tipo=='factores':
  n,*factores=map(int,datos)
  assert 2<=len(factores)<=6
  ancho=600/len(factores)
  for i,factor in enumerate(factores):
   assert n%factor==0
   x=60+ancho*i
   trazo.box(x-36,44,72,63,white,14)
   trazo.text(x,87,n,31,ink,w=61)
   trazo.arrow(x,120,x+ancho-8,120,mint,4)
   trazo.dot(x+ancho/2,182,32,A[i%3])
   trazo.text(x+ancho/2,192,'÷'+str(factor),27,white,w=52)
   n//=factor
  assert n==1
  trazo.box(624,44,72,63,white,14)
  trazo.text(660,87,1,31,ink)
 elif tipo in ('barras','pares'):
  assert len(datos)%3==0 and 3<=len(datos)<=9
  n=len(datos)//3
  alto=min(75,195/n)
  for i in range(n):
   rotulo=limpio(datos[3*i])
   a,b=map(int,datos[3*i+1:3*i+3])
   assert 0<=a<=b and b<=48
   y=127-(n-1)*(alto+12)/2+(alto+12)*i
   trazo.text(98,y+10,rotulo,28,A[i],w=142)
   for j in range(b):
    ancho=508/b
    trazo.box(181+j*ancho,y-alto/2,ancho-2,alto,A[i] if j<a else white, min(9,ancho/5))
 elif tipo=='unidad':
  den,fin,*puntos=map(int,datos)
  assert fin%den==0 and fin<=18
  trazo.arrow(40,141,686,141,ink,5)
  for i in range(fin+1):
   x=64+590*i/fin
   entero=i%den==0
   trazo.line(x,124 if entero else 131,x,157 if entero else 151,ink,5 if entero else 3)
   if entero:trazo.text(x,199,i//den,31,ink)
   if i in puntos:
    trazo.dot(x,141,10,violet)
    trazo.text(x,83,f'{i}/{den}',29,violet)
    trazo.arrow(x,94,x,120,violet,4)
  trazo.text(360,240,f'Cada unidad se divide en {den} partes iguales',25,gray)
 elif tipo=='cuadricula':
  base,resto=map(int,datos[:2])
  assert 0<=base<=100 and 0<=resto<=100-base
  for j in range(100):
   color=blue if j<base else violet if j<base+resto else white
   trazo.box(68+j%10*22,19+j//10*22,19,19,color,4)
  for i,(titulo,cifra,tinta) in enumerate(zip(datos[2:],[base,resto,100-base-resto],[blue,violet,gray])):
   trazo.dot(345,60+i*70,12,tinta)
   trazo.text(375,70+i*70,limpio(titulo),26,ink,w=187,align='start')
   trazo.text(616,70+i*70,f'{cifra} %',30,tinta,w=112)
 elif tipo=='cuadrados':
  n=int(datos[0])
  assert 1<=n<=15
  lado=193/n
  for fila in range(n):
   for columna in range(n):
    borde=columna==0 or fila==0
    trazo.box(72+columna*lado,32+fila*lado,lado-1.8,lado-1.8,mint if borde else blue,min(6,lado/5))
  caja(319,53,345,158,datos[1],datos[2],violet)
 elif tipo=='tiempo':
  horas=[int(s) for s in datos]
  assert len(horas)==3 and horas[0]<horas[1]<horas[2]
  for i,m in enumerate(horas):
   x=76+568*(m-horas[0])/(horas[2]-horas[0])
   trazo.text(x,95,f'{m//60%24:02d}:{m%60:02d}',32,ink)
   trazo.dot(x,144,13,A[i])
   if i:
    trazo.arrow(ultimo+16,144,x-20,144,A[i-1],6)
    trazo.text((x+ultimo)/2,206,f'{m-horas[i-1]} min',30,A[i-1],w=x-ultimo-10)
   ultimo=x
 else:
  raise ValueError(figura)
 trazo.cap(pie)
 return trazo.out()
