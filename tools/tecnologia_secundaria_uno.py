"""Esquemas originales de los proyectos tecnológicos del primer año de secundaria."""
from figures import SVG, ink, blue, mint, gold, violet, red, gray, white, A, B
from cantidad_secundaria import cantidad7

def tec7(figura):
 _,tipo,*datos=figura.split()
 if tipo in ('pasos','ruta'):return cantidad7(figura)
 def texto(v):return v.replace('_',' ')
 pie=texto(datos.pop())
 s=SVG(1 if tipo in ('fruta','perfil','cruz','escala','paquetes','tiempo','cuadros') else 0)
 def tarjeta(x,y,w,h,nombre,valor,c=blue):
  s.box(x,y,w,h,white,16)
  s.text(x+w/2,y+h*.39,nombre,25,c,w=w-23)
  s.text(x+w/2,y+h*.8,valor,33,ink,w=w-22)
 def rotulo(x,y,w,v,c):
  s.box(x-w/2,y-27,w,39,c,11)
  s.text(x,y,v,24,white,w=w-20)
 if tipo=='ventana':
  n,asa=map(int,datos)
  s.box(58,14,604,235,white,14)
  for i in range(5):
   y=47+i*42
   if i+1==n:
    s.box(80,y-28,560,44,B[1],7,mint,3)
    s.text(360,y+3,'Volvemos a esta línea del relato.',28,ink,w=466)
    s.arrow(23,y-6,67,y-6,mint,6)
   else:
    for x,w in ((120,143),(281,62),(362,125),(508,83-i*8)):
     s.box(x,y-12,w,12,'#c4d6e4',5)
  if asa:
   s.box(80,23,32,219,violet,5);s.box(608,23,32,219,violet,5)
   rotulo(183,53,127,f'{asa} mm',violet);rotulo(537,53,127,f'{asa} mm',violet)
   rotulo(360,227,211,'124 mm útiles',mint)
 elif tipo=='senales':
  for i,n in enumerate(map(int,datos)):
   x=185+350*i;s.box(x-152,22,304,218,white,18)
   if not i:s.dot(x,82,28,'#ffe88d')
   else:s.arrow(x-70,51,x-70,107,ink,9);s.text(x+35,97,'Baja',43,ink)
   for j in range(6):s.dot(x-104+j*41.6,151,13,mint if j<n else '#d3deea')
   s.text(x,215,str(n)+' de 6 aciertos',29,ink,w=278)
 elif tipo=='regla':
  a,b,c,meta=map(int,datos)
  s.box(35,16,650,231,white,20)
  s.text(360,53,f'Referencia de {meta} '+('mm' if meta==7 else 'fichas'),30)
  for i,n in enumerate((a,b,c)):
   x=158+202*i
   s.line(x,80,x,158,gray,3)
   s.line(x-60,80,x+60,80,ink,6)
   y=148+8*(n-meta)
   s.line(x-60,y,x+60,y,A[i],7)
   s.dot(x,y,9,A[i])
   s.text(x,221,str(n)+(' mm' if meta==7 else ' fichas'),31,A[i])
 elif tipo=='orden':
  for i in range(2):
   y=27+i*116
   s.box(29,y,662,94,white,18)
   s.text(145,y+57,f'Grupo {i+1}',29)
   for j in range(2):
    k=(i+j)%2; x=336+j*230
    s.box(x-64,y+12,128,70,A[k],18)
    s.text(x,y+61,datos[k],39,white)
   s.arrow(417,y+47,484,y+47,gray,5)
 elif tipo=='fruta':
  d,h=map(int,datos);u=26
  lado=u*(d+2*h)
  s.box(63,27,lado,lado,white,4,ink,4)
  s.dot(63+lado/2,27+lado/2,d*u/2,gold,'#b46411',3)
  s.line(63+u*h,27+lado/2,63+u*(h+d),27+lado/2,ink,4)
  s.text(63+lado/2,27+lado/2-12,f'{d} cm',26)
  tarjeta(314,26,346,95,'Margen por lado',f'{h} cm',violet)
  tarjeta(314,141,346,95,'Interior de la caja',f'{d+h*2} cm',mint)
 elif tipo=='cruz':
  b,a=map(int,datos);u=16
  x=78+u*a;y=20+u*a
  s.box(x,y,u*b,u*b,white,2)
  for n in (-1,1):
   s.box(x,y+(-u*a if n==-1 else u*b),u*b,u*a,blue,2)
   s.box(x+(-u*a if n==-1 else u*b),y,u*a,u*b,mint,2)
  s.text(x+u*b/2,141,f'{b} × {b}',30)
  tarjeta(344,23,324,98,'Base cuadrada',f'{b*b} cm²')
  tarjeta(344,142,324,98,'Cada ala',f'{b} × {a} cm',mint)
 elif tipo=='barras':
  unidad=datos.pop()
  maximo=max(int(n) for n in datos[1::2])
  s.box(25,15,670,231,white,20)
  for i,(etiqueta,n) in enumerate(zip(datos[::2],datos[1::2])):
   y=37+69*i
   s.text(111,y+32,texto(etiqueta),26,ink,w=143)
   s.box(206,y,int(n)*311/maximo,48,A[i],6)
   s.text(601,y+33,n+' '+unidad,26,ink,w=147)
 elif tipo=='tiempo':
  total=sum(int(n) for n in datos[1::2]);p=0
  s.text(360,53,'Minutos por tarea',29)
  for i,(etiqueta,n) in enumerate(zip(datos[::2],datos[1::2])):
   x=45+630*p/total;w=630*int(n)/total
   s.box(x,81,w-2,98,A[i] if i!=3 else '#983d2c',10)
   s.text(x+w/2,120,etiqueta,24,white,w=w-13)
   s.text(x+w/2,161,n,32,white)
   s.text(x,226,p,27)
   p+=int(n)
  s.text(675,226,p,27)
 elif tipo=='paquetes':
  bolsas,tiras,usadas=map(int,datos)
  for i in range(bolsas):
   x=38+221*i
   s.box(x,27,199,207,white,15)
   s.text(x+99,69,f'Bolsa {i+1}',28)
   for j in range(tiras):
    uso=i*tiras+j<usadas;s.box(x+20,87+j*33,158,21,mint if uso else gold,5)
 elif tipo=='canal':
  ent,a,b,c=datos
  for i,y in enumerate([68,194]):
   s.line(218,131,336,131,blue,10);s.line(336,131,386,y,blue,10)
   s.arrow(386,y,456,y,blue,10)
   tarjeta(474,y-50,207,101,'Salida '+('A' if not i else 'B'),[a,b][i],mint)
  tarjeta(30,79,188,101,'Entran',ent)
  rotulo(296,48,241,'Dentro al final',violet)
  s.dot(321,131,32,violet);s.text(321,142,c,31,white)
 elif tipo=='escala':
  pasos,valor,k=map(int,datos)
  s.box(31,83,658,89,white,8,ink,3)
  for i in range(pasos+1):
   x=65+590*i/pasos
   s.line(x,86,x,136 if i!=k else 159,ink if i!=k else mint,6)
   s.text(x,219,valor*i,32,ink if i!=k else mint)
   if i==k:s.arrow(x,20,x,67,mint,6)
 elif tipo=='ciclo':
  grupos,*piezas=datos
  for i in range(int(grupos)):
   x=39+i*109
   s.box(x,20,98,221,white,16)
   for j,v in enumerate(piezas):
    s.dot(x+49,59+70*j,28,blue if v=='A' else mint)
    s.text(x+49,68+70*j,v,28,white)
 elif tipo=='cuadros':
  ancho,alto,n=map(int,datos)
  for j in range(ancho*alto):
   s.box(47+j%ancho*55,23+(j//ancho)*55,51,51,blue if j<n else white,6)
  tarjeta(365,32,312,91,'Con sombra',f'{n} de {ancho*alto}')
  tarjeta(365,142,312,91,'Sin cubrir',str(ancho*alto-n),mint)
 elif tipo=='plano':
  w,h,k=map(int,datos)
  s.box(61,15,24*w,24*h,white,3,blue,4)
  for i in range(1,w):s.line(61+24*i,18,61+24*i,204,B[0],2)
  for i in range(1,h):s.line(64,15+24*i,346,15+24*i,B[0],2)
  s.text(205,127,str(h)+' cm de alto',25);s.text(205,241,str(w)+' cm de ancho',24)
  tarjeta(385,22,290,97,'Escala','1 a '+str(k))
  tarjeta(385,140,290,97,'En el patio',f'{w*k//100} m × {h*k//100} m',mint)
 elif tipo=='perfil':
  h,a,b=map(int,datos)
  x=157;y=194;u=40
  s.line(53,y,666,y,gray,5)
  s.line(x,y,x,y-h*u,ink,10)
  s.text(89,122,f'{h} cm',26)
  for i,l in enumerate((a,b)):
   s.line(x,y-h*u,x+u*l,y,A[i],5)
   s.dot(x+u*l,y,9,A[i])
   s.text(x+u*l,238,f'{"AB"[i]} · {l} cm',25,A[i])
  rotulo(531,60,245,'Rayos alternos',violet)
 elif tipo=='mapa':
  for i,fila in enumerate(datos):
   for j,signo in enumerate(fila):
    x=59+73*j;y=23+73*i
    s.box(x,y,68,68,white if signo=='.' else {'P':mint,'E':violet,'M':blue}[signo],6)
    if signo!='.':s.text(x+34,y+46,signo,33,white)
  tarjeta(377,34,290,88,'Con letra','4 casillas')
  tarjeta(377,142,290,88,'Sin letra','8 casillas',mint)
 elif tipo=='traslado':
  for i in range(2):
   x=35+373*i
   s.text(x+138,58,'Antes' if not i else 'Después',31)
   for k in range(4):
    v=f'B{k+1}'
    llena=v in datos[2*i:2*i+2]
    s.box(x+69*k,98,66,91,A[i] if llena else white,7)
    s.text(x+69*k+33,153,v,29,white if llena else gray)
  s.arrow(326,143,393,143,violet,6)
 elif tipo=='fichero':
  x=35
  for i,(v,nombre) in enumerate(zip(map(int,datos),('Tarjetas','Divisores','Libre'))):
   w=650*v/34
   s.box(x,81,w-3,140,A[i],5)
   if i==1:
    s.text(x+w/2-1,41,'Separadores',28,ink,w=215)
    s.arrow(x+w/2-1,53,x+w/2-1,104,ink,4)
   else:s.text(x+w/2-1,132,nombre,29,white,w=w-13)
   s.text(x+w/2-1,186,str(v)+' mm',30,white,w=w-11)
   x+=w
 elif tipo=='letras':
  for i,grupo in enumerate(datos[:-1]):
   x=36+164*i
   s.box(x,35,155,78,A[i] if i<3 else violet,14)
   s.text(x+77,85,grupo,33,white)
  s.box(36,100,647,138,white,12)
  s.text(264,187,'Vallejo, César',39,ink)
  s.arrow(604,175,604,119,violet,5)
  s.text(604,219,datos[-1],39,violet)
 elif tipo=='paralelo':
  a,b,d=map(int,datos);u=460/(max(a,b)+d);x=200
  for i,(nombre,inicio,duracion) in enumerate([('Rotular',0,a),('Separar',0,b),('Armar',max(a,b),d)]):
   y=21+i*61
   s.text(104,y+33,nombre,25)
   s.box(x+inicio*u,y,duracion*u,48,A[i],7)
   s.text(x+(inicio+duracion/2)*u,y+34,str(duracion)+' min',28,white,w=duracion*u-12)
  s.line(x,207,660,207,gray,3)
  for t in (0,min(a,b),max(a,b),max(a,b)+d):
   s.line(x+u*t,202,x+u*t,213,ink,3)
   s.text(x+u*t,244,t,26)
 elif tipo=='reserva':
  ancho,alto,n=map(int,datos)
  for j in range(ancho*alto):
   s.box(47+j%ancho*55,23+(j//ancho)*55,51,51,mint if j<n else white,6)
  tarjeta(365,32,312,91,'Recuperadas',f'{n} de {ancho*alto}')
  tarjeta(365,142,312,91,'Nuevas',str(ancho*alto-n),mint)
 else:raise ValueError(figura)
 s.cap(pie)
 return s.out()
