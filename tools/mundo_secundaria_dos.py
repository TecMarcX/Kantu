"""Representaciones esquemáticas para investigar documentos, conexiones y periodos."""
from math import sin,cos,pi
from figures import SVG, A, B, ink, gray, mint, blue, red, violet, gold, white
from historia_secundaria_uno import mundo7
from cantidad_secundaria_dos import cantidad8

def mundo8(figura):
 _,tipo,*datos=figura.split()
 if tipo in ('pareja','tiempo','ruta','pasos'):return mundo7(figura)
 if tipo=='pares':return cantidad8(figura)
 datos=[d.replace('_',' ') for d in datos]
 pie=datos.pop()
 s=SVG(4)
 madera='#9e532c';barro='#c47844';tinta='#503226';roca='#d9a269'
 lino='#fde9bc';mar='#bbe8f5';pastizal='#96c660'
 if tipo=='red':
  s.box(22,14,676,232,white,23)
  puntos=[(360,63),(158,188),(563,188)]
  for i,(x,y) in enumerate(puntos):s.line(x,y,*puntos[i-1],gray,7)
  for i,(x,y) in enumerate(puntos):
   s.box(x-118,y-36,236,72,B[i],26,A[i],3)
   s.text(x,y+9,datos[i],30,A[i],w=205)
 elif tipo=='franja':
  a,b,c=map(int,datos[:3])
  x=90+540*(c-a)/(b-a)
  s.box(22,14,676,232,white,21)
  s.text(360,54,datos[3],31,blue)
  s.box(90,76,540,18,blue,9)
  for t,u in ((a,90),(b,630)):
   s.dot(u,85,13,blue)
   s.text(u,140,t,30,blue)
  s.line(x,85,x,182,red,6)
  s.dot(x,85,13,red,white,3)
  s.box(x-70,123,140,49,B[3],21)
  s.text(x,158,c,30,tinta)
  s.text(x,219,datos[4],29,tinta)
 else:
  s.box(17,14,328,232,white,21)
  for i in (0,1):
   y=14+120*i;s.box(360,y,340,112,white,18)
   s.text(530,y+38,datos[2*i],25,A[i],w=311)
   s.text(530,y+84,datos[2*i+1],32,ink,w=313)
  if tipo=='arco':
   for x in (50,181,312):
    s.box(x-9,142,18,73,roca)
    for y in (134,204):s.box(x-16,y,32,14,madera,4)
   for x in (50,181):
    if datos[0]=='Chartres':
     s.path(f'M{x} 134 Q{x} 71 {x+65.5} 39 Q{x+131} 71 {x+131} 134',l=roca,lw=20)
     s.path(f'M{x+24} 134 Q{x+24} 88 {x+65.5} 66 Q{x+107} 88 {x+107} 134Z',mar,madera,3)
     s.line(x+65.5,69,x+65.5,133,madera,3)
     s.dot(x+65.5,103,18,violet,white,3)
     s.star(x+65.5,103,13)
     continue
    for j in range(13):
     def radio(k,r):
      t=pi*(1+k/13)
      return f'{x+65.5+cos(t)*r} {134+sin(t)*r}'
     s.path('M'+' L'.join((radio(j,54),radio(j,77),radio(j+1,77),radio(j+1,54)))+' Z',madera if j%2 else lino,white,1)
   s.line(36,219,326,219,tinta,5)
  elif tipo=='mosaico':
   s.box(38,28,286,203,tinta,8)
   for fila in range(10):
    for col in range(14):
     x=51+20*col;y=40+20*fila
     dx=abs(col-6.5);dy=abs(fila-4.5)
     tono=gold if dx<2 and dy<2 else mint if dx+dy<4 else lino if dx+dy<6 else barro if fila in (0,9) or col in (0,13) else blue
     s.box(x-9,y-9,18,18,tono,2)
   s.star(181,130,34)
  elif tipo=='folio':
   s.box(67,43,245,186,madera,9)
   s.box(53,30,245,186,lino,9,roca,3)
   s.box(69,44,52,53,barro,7)
   s.text(95,84,'A',35,white)
   for j in range(7):
    x=135 if j<=1 else 70;y=57+22*j
    s.line(x,y,224-(j%3)*9,y,tinta,5)
   s.line(240,44,240,201,red,3)
   for j in range(4):s.line(251,95+14*j,279,95+14*j,blue,3)
  elif tipo=='campos':
   # Seis partes de igual superficie, de treinta hectáreas cada una.
   for i in range(6):
    x=34+i%3*100;y=32+i//3*99
    s.box(x,y,94,92,(gold,pastizal,mar)[0 if i<2 else 1 if i<5 else 2],8)
    if i<5:
     for j in range(4):s.line(x+24+j*18,y+13,x+13+j*18,y+78,madera if i<2 else mint,5)
    else:
     for j in (18,46,74):
      s.line(x+j,y+40,x+j,y+73,madera,6)
      s.oval(x+j,y+34,14,25,mint)
  elif tipo=='barco':
   s.oval(181,201,141,22,mar)
   s.path('M42 138 Q48 191 104 199 L240 199 Q305 187 322 137 Q200 168 42 138Z',barro,tinta,4)
   s.line(181,35,181,151,tinta,8)
   s.line(83,47,279,47,madera,5)
   for j in range(7):
    x=91+j*25
    s.path(f'M{x} 51 h25 q-28 43 -8 83 h-25 q-20 -40 8 -83Z',lino if j%2 else red)
   for x in range(99,270,33):s.dot(x,172,7,gold,tinta,2)
  elif tipo=='tejido':
   s.box(37,43,288,174,lino,3)
   for j in range(13):
    x=40+j*22
    for y in (53,187):s.path(f'M{x} {y+12} l10 -12 l10 12',l=madera if j%2 else mint,lw=5)
   for j in range(4):
    s.path(f'M197 {96+j*14} Q144 {77+j*18} 68 {101+j*16}',l=barro if j%2 else red,lw=6)
   s.star(233,126,49)
   for j in range(8):
    x=233+cos(pi*j/4)*57;y=126+sin(pi*j/4)*49;s.dot(x,y,4,tinta)
  elif tipo=='mercado':
   s.box(54,148,255,71,barro,5)
   for x in (67,296):s.line(x,81,x,216,madera,10)
   for j in range(8):
    x=34+37*j
    s.box(x,43,37,47,red if j%2 else gold,2)
    s.dot(x+18,87,18,red if j%2 else gold)
   for y in (129,151):
    for j in range(7):s.fruit(90+j*30+(y==129)*9,y,14,pastizal if j%2 else red)
   s.box(80,172,204,32,lino,6)
  elif tipo=='archivo':
   for y in (39,131):
    s.box(46,y,270,89,madera,5)
    s.box(57,y+10,248,67,roca,4)
    s.box(115,y+21,132,43,lino,3)
    for j in range(2):s.line(131,y+36+j*13,226-10*j,y+36+j*13,tinta,4)
  elif tipo=='ciudad':
   s.box(41,35,280,191,mar,18)
   s.oval(181,169,128,38,pastizal)
   if 'Lagos' in datos[1]:
    for j in range(4):s.box(94+16*j,152-j*23,174-j*32,25,roca,3,madera,2)
    for x in (133,184):
     s.box(x,51,43,31,lino,2)
     s.box(x-3,42,49,12,red,2)
    for j in range(6):s.box(170,84+j*16,22,16,lino,0,madera,1)
    s.line(181,181,181,222,madera,10)
   else:
    s.path('M115 109 Q121 42 181 42 Q241 42 247 109 Z',barro,madera,4)
    s.box(110,107,142,77,lino,0)
    for j in range(5):s.box(112+j*31,114,13,71,roca,3)
    s.line(106,109,255,109,madera,9)
    for x in (74,251):
     s.box(x,132,38,43,roca,0)
     s.path(f'M{x-6} 132 l25 -26 l25 26Z',red)
  elif tipo=='fuga':
   s.box(36,32,290,198,mar,8)
   s.box(36,116,290,114,lino,0)
   s.line(38,116,324,116,blue,5)
   for x in (40,105,257,322):s.line(181,116,x,229,gray,3)
   for y in (136,159,198):
    radio=(y-116)*1.25
    s.line(181-radio,y,181+radio,y,gray,3)
   s.dot(181,116,11,red,white,3)
  elif tipo=='imprenta':
   for x in (67,258):s.box(x,38,19,175,madera,2)
   s.box(44,55,255,30,barro,4)
   s.box(155,33,34,96,madera,3)
   for y in (89,103,117):s.line(156,y+6,189,y,lino,4)
   s.box(110,128,124,18,gray,3)
   s.box(44,174,256,23,madera,4)
   s.box(97,162,150,12,lino,2)
   s.line(43,214,302,214,tinta,8)
  elif tipo=='carta':
   s.box(36,30,288,201,lino,12)
   s.path('M36 42 Q36 30 48 30 H129 L112 68 L150 109 L117 131 L132 161 L83 190 L107 231 H48 Q36 231 36 219 Z',pastizal,mint,4)
   for x,y in ((111,68),(150,109),(131,161),(83,190)):
    s.line(x,y,232,107,barro,2);s.dot(x,y,6,red)
   s.dot(232,107,49,'none',blue,3)
   for j in range(8):
    t=j*pi/4
    s.line(232,107,232+cos(t)*68,107+sin(t)*(49 if j==6 else 68),blue,2)
   s.star(232,107,25)
   s.text(232,54,'N',19,ink)
  elif tipo=='registro':
   s.line(39,46,167,46,madera,8)
   for i,c in enumerate((red,blue,mint,madera,gold)):
    x=55+24*i
    s.line(x,46,x,201,c,5)
    for j in range((i*3)%5+1):s.oval(x,185-j*17,9,7,c)
   s.box(193,44,126,165,lino,9,roca,3)
   for j in range(8):s.line(209,65+j*17,298-j%3*14,65+j*17,tinta,4)
  else:raise ValueError(figura)
 s.cap(pie)
 return s.out()
