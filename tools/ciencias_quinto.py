"""Modelos sencillos de estructuras y procesos para quinto de primaria."""
from figures import SVG,white,gray,red,blue,ink,mint,gold,violet
def vida5(codigo):
 s=SVG(1)
 def mitocondria(x,y):
  s.oval(x,y,29,14,'#ef7534')
  s.path(f'M{x-19} {y+3} l6 -9 l7 12 l6 -12 l6 12 l9 -8',l=white,lw=2.5)
 def cloroplasto(x,y):
  s.oval(x,y,27,14,'#168451')
  for j in [-1,0,1]:
   for k in [-1,0,1]:s.line(x+j*14-4,y+k*5,x+j*14+4,y+k*5,'#b7f26f',2.5)
 def nucleo(x,y):
  s.dot(x,y,34,'#ddd0fc',violet,4);s.dot(x+6,y-5,10,violet)
  s.path(f'M{x-20} {y-7} q 10 29 20 16 t 18 4',l=violet,lw=3)
 def vegetal(x,y):
  s.box(x-139,y-88,278,176,'#bbdf91',28,'#38823e',7)
  s.box(x-130,y-79,260,158,'#ebfad5',21,blue,3)
  s.box(x-57,y-37,160,87,'#b6e3f8',22,'#409cca',3)
  nucleo(x-87,y+4)
  cloroplasto(x-35,y-57);cloroplasto(x+45,y-57);cloroplasto(x+64,y+64)
  mitocondria(x-22,y+63)
 def animal(x,y):
  s.oval(x,y,137,89,blue)
  s.oval(x,y,132,84,'#f9dfcb')
  nucleo(x-42,y)
  mitocondria(x+57,y-30);mitocondria(x+29,y+46)
  for i,j in [(7,-45),(63,9),(-79,-42),(-83,35)]:s.dot(x+i,y+j,7,'#dfab6e')
 def rotulo(x,y,etiqueta,x2,y2):
  s.line(x,y,x2-19,y2-9,ink,2)
  s.dot(x,y,4,ink);s.text(x2,y2,etiqueta,24,ink,w=210,align='start')
 if codigo=='par':
  animal(186,114);vegetal(534,114)
  s.text(186,241,'A · Animal',28,violet);s.text(534,241,'B · Vegetal de una hoja',25,mint)
  s.cap('Modelos ampliados de dos células')
 elif codigo in ('animal','membrana','interior','nucleo','energia'):
  animal(213,140)
  puntos={'Membrana':(326,90),'Núcleo':(175,138),'Mitocondria':(245,185)}
  explicacion={'animal':'Ejemplo de célula animal','membrana':'La membrana rodea la célula','nucleo':'El núcleo contiene la mayor parte del ADN','interior':'El citoplasma rodea los orgánulos','energia':'La mitocondria participa en la respiración celular'}
  if codigo=='interior':puntos={'Membrana':(322,88),'Citoplasma':(214,132),'Mitocondria':(245,185)}
  for j,(t,punto) in enumerate(puntos.items()):
   rotulo(*punto,t,461,66+84*j)
  s.cap(explicacion[codigo])
 elif codigo in ('planta','pared','vacuola','verde'):
  vegetal(212,137)
  puntos={'Pared celular':(294,49),'Cloroplasto':(257,79),'Vacuola':(227,132)}
  if codigo=='pared':puntos={'Pared celular':(294,49),'Membrana':(341,122),'Vacuola':(269,160)}
  if codigo=='verde':puntos={'Cloroplasto':(257,79),'Vacuola':(254,139),'Mitocondria':(191,200)}
  for j,(t,punto) in enumerate(puntos.items()):rotulo(*punto,t,450,60+83*j)
  s.cap({'planta':'Una célula vegetal de una hoja','pared':'La pared se encuentra por fuera de la membrana','verde':'Los cloroplastos captan la energía de la luz','vacuola':'Esta vacuola almacena agua y otras sustancias'}[codigo])
 elif codigo=='tejido':
  for i in range(4):
   for j in range(3):
    x,y=45+i*86,27+j*71
    s.box(x,y,84,69,'#d6ee96',18,'#248f4a',4)
    s.oval(x+42,y+35,26,17,'#e2fcda')
    s.dot(x+18,y+20,7,violet)
  s.arrow(406,137,469,137)
  s.path('M495 198 Q462 60 651 37 Q668 206 495 198Z','#56ad59','#166035',3)
  s.line(481,211,626,68,'#275738',5)
  for i in range(3):
   x=516+i*30;y=176-i*30
   s.line(x,y,x+45,y-4,'#275738',3)
   s.line(x,y,x+5,y-43,'#275738',3)
  s.cap('Células de un tejido    →    Hoja, un órgano')
 elif codigo=='placas':
  s.box(34,42,652,191,'#cbe6fc',18)
  s.path('M36 123 H282 L286 153 H36 Z',blue)
  s.path('M36 153 H285 Q355 141 452 228 L398 232 Q337 179 276 182 H36 Z','#70657f')
  s.path('M286 152 L325 108 L400 107 L437 65 L475 98 L512 47 L575 107 L683 118 V171 H394 Q315 143 286 152Z','#bd7c4a')
  s.text(148,94,'Pacífico',25,ink);s.text(569,145,'Continente',23,white)
  s.arrow(99,169,237,169,white,4);s.arrow(650,74,584,74,ink,4)
  s.cap('La placa de Nazca desciende bajo la Sudamericana')
 elif codigo=='foco':
  s.box(35,109,650,130,'#dda76f',9)
  s.line(36,107,682,107,ink)
  s.line(363,234,285,109,violet,6)
  s.line(338,104,338,194,ink,2)
  s.dot(338,106,9,mint)
  s.star(338,194,20)
  rotulo(338,106,'Epicentro',435,63)
  rotulo(338,194,'Foco',452,213)
  s.text(150,84,'Superficie',23)
  s.cap('El epicentro queda sobre el foco del sismo')
 elif codigo=='cuenca':
  s.path('M31 52 L150 21 L220 92 L312 121 L392 105 L534 176 L689 207 V241 H31Z','#75b66a')
  s.path('M34 115 L143 29 L204 110 L168 89 L135 97 L116 77 Z',white)
  s.path('M141 93 Q284 113 277 160 T459 197 T661 220',l=blue,lw=16)
  for x,y,t in [(116,211,'Alta'),(355,76,'Media'),(581,135,'Baja')]:s.text(x,y,t,26)
  s.arrow(270,188,339,203,white,4);s.arrow(448,205,510,211,white,4)
  s.cap('El agua y los sedimentos descienden por la cuenca')
 else:raise ValueError(codigo)
 return s.out()
