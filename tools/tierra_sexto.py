"""Modelos explicativos para los paisajes y observatorios de sexto de primaria."""
from figures import SVG,blue,gold,mint,violet,red,gray,white,ink,green,B
from math import pi,cos,sin

def tierra6(codigo):
 s=SVG(0)
 marron='#935730';roca='#bd8060';arena='#f3bc82';agua='#2387be';noche='#152951'
 def etiqueta(x,y,texto,ancho,color=ink):
  s.box(x-ancho/2,y-28,ancho,40,white,12)
  s.text(x,y,texto,24,color,w=ancho-12)
 def estrellas():
  s.box(18,16,684,232,noche,18)
  for i in range(34):s.dot(41+(i*227)%635,31+(i*59)%202,1+(i%3)*.5,white)
 def pendientes(tipo,x):
  s.box(x,26,308,208,'#d7effb',14)
  if tipo=='v':
   s.path(f'M{x} 67 l65 32 97 106 73 -93 73 -35 V240 H{x}Z',roca)
   s.path(f'M{x+136} 177 h48 l-22 30Z',agua)
  elif tipo=='u':
   s.path(f'M{x} 75 l71 20 q3 112 80 112 q90 0 87 -110 l70 -27 V240 H{x}Z',roca)
   s.path(f'M{x+71} 95 q3 112 80 112 q90 0 87 -110 L{x+71} 95Z',white)
   s.path(f'M{x+92} 142 Q{x+150} 178 {x+218} 142 L{x+192} 183 L{x+128} 184Z','#a4dafa')
 if codigo=='altura':
  s.path('M17 224 L113 195 L228 126 L312 152 L430 69 L532 146 L706 229 V248 H17Z',roca)
  s.path('M17 236 L113 211 L228 148 L312 175 L430 106 L532 171 L706 240 V248 H17Z',marron)
  s.path('M377 105 L430 69 L472 101 L430 94 L408 107Z',white)
  s.arrow(360,228,360,136,white,7)
  s.arrow(536,114,645,177,blue,6)
  s.arrow(206,123,88,185,blue,6)
  etiqueta(414,49,'Levantamiento',221)
  etiqueta(138,101,'Erosión',141,blue)
  etiqueta(589,100,'Transporte',172,blue)
  s.cap('La altura cambia por procesos simultáneos')
 elif codigo=='falla':
  for x in (24,375):s.box(x,30,322,205,white,16)
  for y,t in ((105,arena),(146,roca),(187,marron)):
   s.path(f'M34 {y} q72 55 150 0 t152 0 v37 q-72 -55 -152 0 t-150 0Z',t)
   s.path(f'M385 {y-23} h120 l22 37 H385Z',t)
   s.path(f'M{532} {y+12} H688 v37 H554Z',t)
  s.line(505,81,576,235,ink,5)
  s.arrow(426,148,426,90,ink,5);s.arrow(638,125,638,191,ink,5)
  s.text(185,64,'Pliegue',28);s.text(534,64,'Falla',28)
  s.cap('Capas dobladas y capas con desplazamiento')
 elif codigo=='cauce':
  s.path('M25 67 H218 L352 214 L489 67 H691 V249 H25Z',roca)
  s.path('M25 110 H256 L352 214 L451 110 H691 V137 H426 L352 227 L277 137 H25Z',arena)
  s.path('M210 65 H499 L478 82 H229Z',agua)
  for x in range(254,471,36):s.line(x,144,x+14,144,gray,3)
  s.path('M310 177 H394 L353 219Z',agua)
  s.arrow(352,93,352,161,mint,6)
  etiqueta(353,48,'Cauce antiguo',229)
  etiqueta(155,203,'Roca',95)
  etiqueta(532,203,'Cauce actual',196)
  s.cap('Un río puede profundizar su valle')
 elif codigo=='capas':
  s.box(38,32,644,205,white,14)
  for i,(color,texto) in enumerate(((arena,'Capa superior'),(roca,'Capa intermedia'),(marron,'Capa inferior'))):
   y=60+53*i;s.box(66,y,310,51,color,2)
   s.line(390,y+25,428,y+25,gray)
   s.text(542,y+34,texto,25,w=209)
   for j in range(5):
    x=92+j*61
    if i==1:s.path(f'M{x-13} {y+25} q13 -21 23 0 q-11 19 -23 0 M{x+9} {y+25} l12 -11 v22Z',white)
    else:s.oval(x,y+25,13,6,'#ffe2b1')
  s.cap('El orden ayuda a interpretar una historia')
 elif codigo=='rocas':
  for x,y,titulo,detalle,color in [(356,67,'Ígnea','Se enfría el magma',red),(165,196,'Sedimentaria','Se unen sedimentos',marron),(555,196,'Metamórfica','Calor y presión',violet)]:
   s.box(x-135,y-45,270,92,white,16)
   s.text(x,y-4,titulo,27,color,w=246);s.text(x,y+29,detalle,22,w=246)
  s.arrow(182,68,138,135,marron)
  s.arrow(317,195,400,195,violet)
  s.arrow(570,134,530,65,red)
  s.cap('Tres tipos de roca · una ruta posible')
 elif codigo=='desgaste':
  for x in [121,365,601]:s.box(x-99,35,198,195,white,17)
  s.path('M44 145 L62 79 L127 61 L190 80 L186 134 L124 152Z',roca)
  s.path('M285 145 L302 79 L342 63 L363 106 L340 145Z M359 63 L436 80 L421 134 L362 151 L382 105Z',roca)
  for j in range(13):s.oval(541+31*(j%5),87+25*(j//5),8+j%6,10,roca if j%3 else marron)
  s.arrow(208,111,260,111,mint);s.arrow(451,111,505,111,mint)
  for i,v in enumerate(('Roca','Fracturas','Fragmentos')):s.text(121+240*i,202,v,25,w=183)
  s.cap('La meteorización ocurre en el mismo lugar')
 elif codigo=='curva':
  s.box(20,20,680,225,'#bfdfbc',19)
  s.path('M55 117 C235 -114 430 410 665 100','none',agua,78)
  s.path('M86 136 Q164 62 245 118 Q158 100 86 136Z',arena)
  s.path('M418 166 Q517 218 598 108 Q525 166 418 166Z',arena)
  s.path('M46 65 Q130 -7 242 30 M432 222 Q566 268 656 168','none',red,8)
  s.arrow(277,100,371,159,white,6)
  etiqueta(147,205,'Depósito',149)
  s.arrow(157,165,157,106,ink,4)
  etiqueta(509,52,'Desgaste',158,red)
  s.arrow(631,64,650,180,red,5)
  s.cap('En una curva se erosionan unas orillas y se forman otras')
 elif codigo=='terraza':
  s.path('M25 32 H111 V76 H224 V134 H296 V204 H433 V134 H512 V76 H618 V32 H695 V245 H25Z',roca)
  for x1,x2 in [(111,224),(512,618)]:s.line(x1,75,x2,75,green,9)
  for x1,x2 in [(224,296),(433,512)]:s.line(x1,133,x2,133,green,9)
  s.box(296,186,137,22,agua,2)
  etiqueta(366,55,'Niveles antiguos',247)
  s.arrow(228,51,177,70,ink,4);s.arrow(499,51,548,70,ink,4)
  etiqueta(361,112,'Terrazas',120);s.arrow(282,108,253,127,ink,4)
  etiqueta(365,231,'Cauce de hoy',183)
  s.cap('Cortes sucesivos pueden dejar superficies elevadas')
 elif codigo=='ladera':
  s.path('M22 54 L206 54 Q298 103 451 185 L689 206 V246 H22Z',marron)
  s.path('M22 48 H210 L486 184 L688 200 L679 218 L451 197 L194 81 H22Z',arena)
  s.path('M212 52 L244 98 Q321 176 449 186Z',roca)
  s.path('M214 48 L238 94 Q329 186 468 192','none',red,5)
  for j in range(5):s.line(300+j*42,32,286+j*42,60,agua,5)
  etiqueta(119,151,'Rotura',128)
  s.arrow(186,144,236,99,white,5)
  etiqueta(542,102,'Movimiento',163)
  s.arrow(350,89,501,165,violet,7)
  s.cap('La gravedad impulsa el material pendiente abajo')
 elif codigo=='valles':
  pendientes('v',35);pendientes('u',377)
  etiqueta(179,58,'Río',76);etiqueta(525,58,'Glaciar',110)
  s.cap('Perfiles posibles · valle en V y valle en U')
 elif codigo=='inventario':
  s.text(360,52,'Superficie con hielo · periodo de 62 años',27)
  for j,(texto,v,c) in enumerate((('Inicial',100,blue),('Final',40.85,mint))):
   y=80+j*83
   s.text(87,y+37,texto,26)
   s.box(158,y,512,51,white,10)
   s.box(158,y,512*v/100,51,c,10)
   s.text(158+256*v/100,y+35,str(v).replace('.',',')+' %',27,white)
  s.cap('Se redujo en 59,15 % · Inventario del INAIGEM de 2026')
 elif codigo=='laguna':
  s.path('M26 207 L158 57 L247 176 L330 217 L466 215 L527 137 L619 215 H693 V244 H26Z',roca)
  s.path('M86 140 L158 57 L250 173 L273 188 L192 174 L148 117Z',white)
  s.path('M238 172 H499 L466 218 H330Z',agua)
  for j in range(19):s.oval(488+12*(j%7)+(j%2)*4,183+10*(j//7)+abs((j%7)-3)*7,9,7,marron)
  etiqueta(146,39,'Hielo',111);etiqueta(375,129,'Laguna',111,blue)
  etiqueta(540,71,'Morrena',137);s.arrow(540,96,529,140,ink,4)
  s.cap('Algunas lagunas quedan detrás de depósitos de roca')
 elif codigo=='flujo':
  s.path('M25 39 H205 L365 141 L539 186 H697 V248 H25Z',roca)
  s.path('M109 41 Q198 99 343 167 L532 226 H689','none',marron,30)
  s.path('M487 185 H697 V245 H579Z',agua)
  for i in range(12):s.oval(127+32*i,54+17*i-(i//7)*4,7+(i%3)*2,6,gray)
  s.arrow(256,51,469,158,mint,6)
  etiqueta(135,174,'Lodo y roca',166)
  etiqueta(551,80,'Agua turbia',171)
  s.arrow(551,99,584,202,ink,4)
  s.cap('El material arrastrado puede modificar un cauce')
 elif codigo=='cuenca':
  s.path('M29 36 L83 69 L165 36 L267 104 L351 214 L482 88 L547 109 L644 28 L694 62 V244 H29Z',roca)
  s.path('M32 41 L82 74 L165 41 L267 108 L351 214 L481 88 L547 110 L644 28 L692 62','none',green,7)
  s.path('M320 185 H380 L351 216Z',agua)
  for x,y,ex,ey in [(141,45,81,105),(202,67,289,132),(560,49,455,129),(654,40,685,86)]:
   s.arrow(x,y,ex,ey,blue,6)
  etiqueta(356,48,'Dentro de la cuenca',281)
  s.text(350,241,'Río',22,white)
  s.cap('Las divisorias separan recorridos del agua')
 elif codigo=='registro':
  for i in range(3):
   y=62+72*i
   s.text(106,y+8,'Estación '+str(i+1),23)
   s.box(197,y-33,491,66,white,8)
   x=254+i*88
   s.line(208,y,x,y,blue,3)
   s.path(f'M{x} {y} l9 -7 8 21 7 -38 8 47 7 -44 9 32 9 -19 19 15 11 -21 18 20 25 -15 12 13 21 -4 H675','none',blue,3)
   s.line(x,y-27,x,y+27,red,3)
  s.cap('Una vibración llega en momentos distintos · ejemplo')
 elif codigo=='volcan':
  s.path('M35 232 L215 180 L321 73 L355 90 L395 73 L518 188 L686 232Z',roca)
  s.path('M325 230 Q379 190 348 86 L370 86 Q359 191 411 230Z',red)
  for j in range(5):s.oval(315+j*34,40-j*2,38,17,'#9baabd')
  etiqueta(148,60,'Gases y ceniza',210);s.arrow(255,53,304,43,gray,4)
  etiqueta(563,117,'Deformación',188)
  s.arrow(479,148,517,119,ink,5)
  for j in range(3):s.path(f'M{203-j*21} 149 q-19 35 0 70','none',violet,4)
  etiqueta(86,179,'Sismos',112,violet)
  s.cap('Se comparan varias señales a lo largo del tiempo')
 elif codigo=='radar':
  for i in range(3):s.oval(457+i*64,72+(i%2)*16,65,41,white)
  for i in range(9):
   x=410+28*i;s.line(x,118+i%2*11,x-7,142+i%2*11,agua,5)
  s.path('M100 231 L139 114 L178 231Z',gray);s.dot(139,113,21,mint)
  s.arrow(166,94,398,67,mint,6);s.arrow(406,109,171,145,violet,6)
  s.text(270,56,'Pulso',24,mint);s.text(279,168,'Eco',24,violet)
  s.text(537,203,'Gotas de lluvia',25)
  s.cap('El radar estima la ubicación e intensidad de la lluvia')
 elif codigo=='pixeles':
  for k,lado in enumerate((6,18)):
   tam=211/lado
   for i in range(lado):
    for j in range(lado):
     f=(j+.5)/lado;z=(i+.5)/lado
     color=blue if abs(f-.46-.22*sin(z*7))<.089 else green if f>.46+.22*sin(z*7)else arena
     s.box(89+335*k+i*tam,26+j*tam,tam-1,tam-1,color,0)
  s.cap('Una misma zona con menos y más píxeles · simulación')
 elif codigo=='antes':
  for i in range(2):
   x=20+i*350
   s.box(x,25,321,218,'#9ad2a4',19)
   for j in range(5):s.box(x+21+47*j,143,34,79,arena,3)
   s.path(f'M{x+193} 46 Q{x+276} 108 {x+150} 131 T{x+179} 215','none',agua,21+20*i)
   s.line(x+56,106,x+226,106,ink,9)
   etiqueta(x+76,64,('Antes','Después')[i],123)
  s.cap('Compara la ribera junto al puente · datos simulados')
 elif codigo=='sat':
  s.text(360,57,'Puntos observados por CONIDA · 2026',29)
  s.box(42,97,636,73,white,12)
  s.box(42,97,636*536/1700,73,mint,12)
  s.text(141,147,'536',38,white)
  s.text(454,143,'1 164 fuera de la selección',25)
  s.text(361,228,'Se identificaron 1 700 zonas vulnerables',26)
  s.cap('La selección cubre un poco menos de un tercio')
 elif codigo=='planetario':
  estrellas()
  s.path('M84 207 A119 116 0 0 1 322 207Z','#384e75',white,4)
  for x,y in [(156,142),(257,159),(188,111),(294,168),(135,181)]:s.star(x,y,8,gold)
  s.path('M201 207 L185 122 L280 172Z','#7186a8')
  s.box(181,199,44,26,blue,7)
  s.path('M453 151 l128 -95 31 43 -127 89Z',white)
  s.line(501,158,446,229,gray,9);s.line(501,158,557,229,gray,9)
  s.line(579,56,613,102,agua,9)
  s.text(193,60,'Proyección',28,white);s.text(607,217,'Luz del cielo',21,white,w=150)
  s.cap('El planetario simula el cielo y el telescopio recoge luz')
 elif codigo=='telescopio':
  estrellas()
  s.oval(367,132,25,94,'#9fe4fa')
  for y in (62,98,165,201):
   s.arrow(87,y,334,y,gold,4)
   s.line(358,y,585,132,gold,3)
  s.dot(585,132,9,white)
  s.text(142,142,'Luz',25,white)
  s.text(364,239,'Lente',22,white);s.text(600,177,'Foco',23,white)
  s.cap('Una lente desvía la luz hacia un foco · modelo')
 elif codigo=='jupiter':
  estrellas()
  for j,xs in enumerate(((188,318,511,592),(247,418,484,602),(294,329,465,548))):
   y=61+j*73
   s.text(84,y+8,'Noche '+str(j+1),22,white)
   s.dot(375,y,25,arena)
   for dis in (-10,3,13):s.line(357,y+dis,392,y+dis,roca,4)
   for x in xs:s.dot(x,y,6,white)
  s.cap('Cuatro puntos cambian de posición · serie ilustrativa')
 elif codigo=='venus':
  estrellas()
  s.elem('ellipse',cx=348,cy=128,rx=203,ry=73,stroke=gray,fill='none',stroke_width=3)
  s.dot(348,128,41,gold);s.text(348,136,'Sol',20)
  s.dot(651,131,34,agua);s.text(650,201,'Tierra',21,white)
  for x,y,rotulo,mitad in ((146,128,'Lejos',1),(548,128,'Cerca',-1)):
   s.dot(x,y,21,'#627392')
   s.path(f'M{x} {y-21} A21 21 0 0 {int(mitad==1)} {x} {y+21}Z',white)
   s.text(x,92,rotulo,22,white)
  s.text(348,234,'Órbita de Venus',21,white)
  s.cap('Desde la Tierra se ven distintas porciones iluminadas')
 elif codigo=='luna':
  estrellas()
  for y in (64,133,202):s.arrow(57,y,220,y,gold,5)
  s.dot(404,132,39,blue)
  s.text(406,139,'Tierra',20,white)
  for x,y in ((285,131),(404,52),(535,131),(404,212)):
   s.dot(x,y,21,'#5d718e')
   s.path(f'M{x} {y-21} A21 21 0 0 0 {x} {y+21}Z',white)
  s.text(138,104,'Luz solar',23,white)
  s.text(616,141,'Luna',24,white)
  s.cap('El Sol ilumina media Luna · vista desde arriba')
 elif codigo=='eclipse':
  estrellas()
  for j,y in enumerate((77,185)):
   s.text(128,y+6,('Solar','Lunar')[j],25,white)
   s.dot(258,y,41,gold)
   s.path(f'M260 {y-20} H612 v40 H260Z','#736843')
   s.dot(258,y,36,gold)
   x=426 if j==0 else 590;z=590 if j==0 else 426
   s.dot(x,y,16,white);s.dot(z,y,32,blue)
   s.text(z,y+7,'T',22,white);s.text(x,y+7,'L',21)
  s.cap('Dos alineaciones · T es la Tierra y L es la Luna')
 elif codigo=='escala':
  estrellas()
  s.dot(93,136,57,gold);s.text(92,144,'Sol',24)
  s.dot(615,136,32,agua)
  s.text(611,207,'Tierra',24,white)
  s.arrow(172,134,560,134,gold,7)
  s.text(365,98,'Unos 8 min 20 s',25,white)
  s.text(364,193,'Cerca de 150 millones de km',23,white,w=380)
  s.cap('Tiempo de viaje de la luz solar · esquema sin escala')
 elif codigo=='radio':
  estrellas()
  for i in range(3):
   x=163+i*201
   s.path(f'M{x-68} 124 Q{x} 214 {x+68} 124Z',white)
   s.line(x,171,x,219,gray,15)
   s.line(x-50,219,x+50,219,gray,10)
   for j in (-1,0,1):
    s.path(f'M{x-59} {80+j*17} Q{x} {47+j*17} {x+59} {80+j*17}','none',gold,3)
  s.cap('Las antenas captan ondas de radio · modelo')
 else:raise ValueError(codigo)
 return s.out()
