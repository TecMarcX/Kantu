"""Dibujos de partículas y proyectos escolares de sexto grado."""
from tecnologia_quinto import SVG,blanco,tinta,azul,rojo,verde,oro,violeta,gris,cielo,agua,menta,arena,rosa,lila,madera,oscuro,linea,texto,etiqueta,punto,tabla,vaso
from math import sin,cos

def rotulo(d,x,y,valor,ancho=180,color=tinta):
    texto(d,x,y,valor,ancho,color,22)

def par(d,x,y,distancia,apartar=False):
    a,b=x-distancia/2,x+distancia/2
    if apartar:
        d.arrow(a-24,y,a-72,y,rojo,5)
        d.arrow(b+24,y,b+72,y,rojo,5)
    elif distancia<155:
        d.arrow(a+22,y,x-6,y,verde,5)
        d.arrow(b-22,y,x+6,y,verde,5)
    punto(d,a,y,azul,18)
    punto(d,b,y,azul,18)

def filas_solidas(d,x,y,desorden=False):
    for f in range(3):
        for i in range(5):
            a=x+(i-2)*36+(10*sin(f*7+i) if desorden else 0)
            b=y+(f-1)*37+(11*cos(f*i+i+f) if desorden else 0)
            if (f+i)%3==0:
                d.path(f'M{a-13} {b-10} q-9 12 0 20 M{a+13} {b-10} q9 12 0 20','none',rojo,3)
            punto(d,a,b,azul,11)

def molecula(d,x,y,c1=azul,c2=rojo):
    d.line(x-21,y,x+21,y,gris,7)
    for a,c in [(x-21,c1),(x+21,c2)]:punto(d,a,y,c,16)

def celda(d,x,y,a,b,leyenda,color=cielo):
    d.box(x,y,a,b,color,8,tinta,2)
    rotulo(d,x+a/2,y+b/2+7,leyenda,a-12)

def cota(d,x,y,x2,y2,v,ancho=115):
    d.line(x,y,x2,y2,gris,2)
    for i,j in [(x,y),(x2,y2)]:
        d.line(i-6*(y!=y2),j-6*(x!=x2),i+6*(y!=y2),j+6*(x!=x2),gris,2)
    rotulo(d,(x+x2)/2+42*(x==x2),(y+y2)/2+7-15*(y==y2),v,ancho)

def tira(d,x,alto,marca=4):
    d.box(x-96,169,192,39,agua,1)
    d.path(f'M{x-96} 132 v76 h192 v-76','none',gris,4)
    d.box(x-30,30,60,157,arena,0,madera,3)
    d.box(x-28,169-20*alto,56,18+20*alto,azul,0)
    for i in range(7):
        d.line(x+32,169-i*20,x+42,169-i*20,gris,2)
        texto(d,x+59,176-i*20,str(i),28,tinta,17)
    d.line(x-38,169-20*marca,x+31,169-20*marca,rojo,4)

def base_tubo(d,x,abertura,forma='U',alto=52):
    ancho=abertura+104
    d.box(x-ancho/2,164,ancho,11,arena,1,madera,2)
    for s in ((-1,1) if forma=='U' else ()):
        a=x+s*abertura/2
        d.path(f'M{a+s*47} 160 H{a} V{160-alto}','none',verde,7)
    d.dot(x,114,44,cielo,azul,4)
    d.dot(x,114,30,blanco,azul,2)
    if forma=='U':cota(d,x-abertura/2,57,x+abertura/2,57,str(round(abertura/22))+' cm')

def ruta(d,x,y,u=22,final=False):
    for i in range(13):
        d.line(x+u*i,y,x+u*i,y+u*8,linea,1.5)
    for j in range(9):d.line(x,y+j*u,x+12*u,y+j*u,linea,1.5)
    d.path(f'M{x+u} {y+6*u} H{x+7*u} V{y+2*u} H{x+(10 if final else 9)*u}','none',verde,12)
    d.dot(x+u,y+6*u,14,azul)
    d.box(x+(10 if final else 9)*u-13,y+2*u-13,26,26,violeta,3)
    for a,b,c in [(4,5,'6'),(5.9,4.1,'4'),(8.5,1,'3' if final else '2')]:rotulo(d,x+u*a,y+u*b+6,c,30)

def marcador(d,x,y,paso,elegido=None):
    for i in range(8):
        a=x+i*paso
        celda(d,a,y,paso,paso,i-1 if 0<i<7 else '',(cielo if i%2 else menta) if 0<i<7 else arena)
    if elegido is not None:
        a=x+(elegido+1)*paso
        d.box(a-4,y-4,paso+8,paso+8,'none',4,rojo,6)
        d.arrow(a+paso/2,y-44,a+paso/2,y-12,rojo,4)

def tec6(codigo):
    n=int(codigo)
    d=SVG((n+3)%5)
    d.box(19,12,682,239,blanco,19)
    if n==1:
        for x,v,r in [(142,160,'Muy separadas'),(360,116,'Se atraen'),(578,40,'Demasiado cerca')]:
            par(d,x,114,v,v<50)
            etiqueta(d,x,r,193)
        titulo='La distancia cambia la interacción'
    elif n==2:
        for x,b,t in [(196,False,'Orden repetido'),(524,True,'Sin patrón regular')]:
            filas_solidas(d,x,111,b)
            etiqueta(d,x,t,284)
        titulo='En ambos sólidos hay vibración'
    elif n==3:
        for k,x in enumerate([202,518]):
            vaso(d,x,245,190,147,126)
            for i,(u,v) in enumerate([(-76,-30),(-83,-85),(-18,-55),(22,-98),(45,-36),(85,-72)]):
                a,b=x+u,190+v
                d.dot(a,b,20,azul if i not in [2,4] else violeta if i==(4 if k else 2) else verde)
                rotulo(d,a,b+7,('ABCEFD' if not k else 'ABFECD')[i],34,blanco)
            etiqueta(d,x,('Primer instante','Segundo instante')[k],285)
        d.arrow(342,113,378,113,gris,3)
        titulo='Seis partículas de un líquido'
    elif n==4:
        for x,v,t in [(203,False,'Cerca de una pared'),(517,True,'Tras el choque')]:
            d.box(x-121,36,242,151,cielo,9,azul,3)
            for i,j in [(16,15),(-61,-47),(-77,42),(37,50)]:punto(d,x+i,110+j,verde,9)
            if not v:d.arrow(x+39,62,x+107,94,rojo,5)
            else:d.arrow(x+107,95,x+52,142,rojo,5)
            punto(d,x+(107 if not v else 52),94 if not v else 142,rojo,10)
            etiqueta(d,x,t,282)
        titulo='Un choque cambia la dirección'
    elif n==5:
        d.oval(185,166,107,15,cielo)
        d.oval(185,116,69,58,agua)
        for i in range(8):
            for j in range(5):
                if ((i-3.5)/4)**2+((j-2)/3)**2<1:punto(d,129+16*i,78+18*j,azul,6)
        etiqueta(d,185,'Gota sobre una base',265)
        for j in range(3):
            for i in range(5):punto(d,410+46*i,66+j*59,azul,11)
        d.arrow(502,73,502,109,rojo,4)
        d.arrow(493,71,464,106,rojo,4)
        d.arrow(511,71,540,106,rojo,4)
        etiqueta(d,502,'Atracción hacia el interior',318)
        titulo='Cohesión en la superficie de una gota'
    elif n==6:
        d.box(67,133,586,65,agua,2)
        d.path('M67 95 V198 H653 V95','none',gris,4)
        for x,a,h,t in [(214,26,92,'Conducto angosto'),(507,72,35,'Conducto ancho')]:
            d.box(x-a/2,133-h,a,h,agua,0)
            for s in [-1,1]:d.line(x+s*a/2,25,x+s*a/2,177,tinta,4)
            d.path(f'M{x-a/2} {133-h} q{a/2} 12 {a} 0',blanco,azul,3)
            etiqueta(d,x,t,256)
        titulo='Agua y conductos que se humedecen'
    elif n==7:
        for x,nombre,r,color in [(190,'A',15,azul),(516,'B',6,madera)]:
            d.path(f'M{x-93} 32 L{x+93} 183','none',gris,6)
            d.dot(x-93,32,6,verde)
            a=x-93+186*r/15
            b=32+151*r/15
            d.oval(a,b-13,18,12,color)
            etiqueta(d,x,f'{nombre} recorre {r} cm',280)
        titulo='Dos líquidos en el mismo tiempo'
    elif n==8:
        for x,h,t in [(202,140,'Agua líquida'),(518,153,'Hielo')]:
            vaso(d,x,155,191,166,h)
            if x>300:
                d.box(x-75,191-h,150,h-2,cielo,0)
                for j in range(3):d.path(f'M{x-64} {55+j*47} l30 25 l34 -25 l31 25 l30 -25','none',blanco,5)
            celda(d,x-62,93,124,47,f'{100 if x<300 else 109} mL',blanco)
            etiqueta(d,x,t,290)
        titulo='La misma masa de agua, 100 g'
    elif n==9:
        for x,v,t in [(191,False,'Desde la superficie'),(526,True,'También en el interior')]:
            vaso(d,x,230,186,137,97)
            for a in (-67,0,67):d.arrow(x+a,82,x+a,36,azul,4)
            if v:
                for i,j,r in [(38,116,16),(-11,138,12),(-76,155,18),(79,158,11),(-48,102,9)]:d.dot(x+i,j,r,blanco,azul,2)
            etiqueta(d,x,t,299)
        titulo='Evaporación y ebullición'
    elif n==10:
        filas_solidas(d,166,107)
        for i in range(15):punto(d,453+44*(i%5)+9*sin(i),46+64*(i//5)+7*cos(i),azul,9)
        d.arrow(266,83,421,83,verde,5)
        d.arrow(421,141,266,141,violeta,5)
        rotulo(d,342,66,'A',30,verde)
        rotulo(d,342,174,'B',30,violeta)
        etiqueta(d,166,'Sólido',210)
        etiqueta(d,544,'Gas',220)
        titulo='Cambios sin pasar por el líquido'
    elif n==11:
        tabla(d,[['Minuto','Pieza A','Pieza B'],['0','32 °C','16 °C'],['2','27 °C','21 °C'],['6','24 °C','24 °C']],600,60,49,33)
        titulo='Dos piezas iguales en contacto'
    elif n==12:
        for y,v,r in [(76,100,'8 mm'),(175,25,'2 mm')]:
            d.box(75,y,285-v/2,38,arena,2,madera,3)
            d.box(360+v/2,y,285-v/2,38,arena,2,madera,3)
            cota(d,360-v/2,y-5,360+v/2,y-5,r)
            if v==25:
                d.arrow(188,y+19,304,y+19,rojo,4)
                d.arrow(522,y+19,412,y+19,rojo,4)
        titulo='Junta de un puente, cambio ampliado'
    elif n==13:
        for y,a,c,t in [(36,222,azul,'A'),(103,249,rojo,'B')]:
            d.box(65,y,a,37,c,4)
            rotulo(d,110,y+25,t,45,blanco)
        d.path('M386 86 Q503 147 642 86','none',azul,31)
        d.path('M373 111 Q503 183 655 111','none',rojo,31)
        etiqueta(d,185,'Si estuvieran libres',276)
        etiqueta(d,518,'Al quedar unidas',292)
        titulo='Dilatación diferente de dos tiras'
    elif n==14:
        for x,v,t in [(192,31,'Menor temperatura'),(525,63,'Mayor temperatura')]:
            d.box(x-130,30,260,158,cielo,8,azul,4)
            for i,(a,b,c) in enumerate([(-92,52,1),(84,92,-1),(-83,126,1),(107,152,-1),(-23,163,1),(24,109,-1)]):
                d.arrow(x+a,b,x+a+c*v,b+(-1)**i*19,verde,3)
                punto(d,x+a,b,azul,9)
            etiqueta(d,x,t,294)
        titulo='Mismo gas y volumen fijo'
    elif n==15:
        for x,t in [(132,'Hoja'),(361,'Dos trozos'),(589,'Papel plegado')]:
            if x==361:
                for i in (-1,1):d.box(x+i*46-39,47,78,129,cielo,3,azul,3)
            elif x==589:
                d.path('M521 41 L666 107 L521 174 Z',menta,verde,3)
                d.line(521,41,585,107,verde,3)
                d.line(585,107,521,174,verde,3)
            else:d.box(x-78,47,156,129,cielo,3,azul,3)
            etiqueta(d,x,t,207)
        titulo='¿Cambió la sustancia o la forma?'
    elif n==16:
        for x,c in [(117,azul),(245,rojo)]:molecula(d,x,103,c,c)
        for x in [468,600]:molecula(d,x,103)
        d.arrow(310,103,397,103,verde,5)
        etiqueta(d,182,'Antes',238)
        etiqueta(d,530,'Después',270)
        titulo='Átomos iguales con nuevas parejas'
    elif n==17:
        for x,t,p,c in [(135,'Hierro','56 g',cielo),(360,'Oxígeno','24 g',menta),(588,'Óxido','¿? g',arena)]:
            celda(d,x-75,61,150,93,p,c)
            etiqueta(d,x,t,190)
        rotulo(d,248,116,'+',35)
        d.arrow(453,108,495,108,madera,4)
        titulo='Ejemplo idealizado de oxidación'
    elif n==18:
        for x,t,b,c in [(172,'Madera y oxígeno','20 g en total',arena),(551,'Ceniza','1 g',lila),(551,'Otros productos','¿Cuántos gramos?',cielo)]:
            y=109 if x==172 else 52 if t=='Ceniza' else 166
            d.box(x-122,y-36,244,90,c,12)
            rotulo(d,x,y-3,t,224)
            rotulo(d,x,y+34,b,224)
        d.arrow(310,109,417,70,verde,4)
        d.arrow(310,130,417,171,verde,4)
        titulo='Un registro simulado de masas'
    elif n==19:
        for x,r,t in [(132,False,'Metal sólido'),(360,True,'Metal líquido'),(588,False,'Óxido superficial')]:
            d.box(x-84,47,168,126,cielo,6)
            for i in range(4):
                for j in range(3):punto(d,x-57+i*38+(8*sin(i+j) if r else 0),82+j*34+(9*cos(i-j) if r else 0),azul,10)
            if x==588:
                for i in range(4):
                    d.line(x-57+i*38,78,x-57+i*38,55,madera,5)
                    punto(d,x-57+i*38,55,rojo,9)
            etiqueta(d,x,t,212)
        titulo='Cambio de estado y reacción del metal'
    elif n==20:
        for x,j in [(190,0),(520,1)]:
            vaso(d,x,234,195,166,111)
            for i in range(6):d.dot(x+85*sin(i*1.8),52+23*i,8+i,blanco,azul,2)
            etiqueta(d,x,['Gas ya disuelto','Gas nuevo identificado'][j],300)
        titulo='Burbujas con dos explicaciones'
    elif n==21:
        for x,v,t in [(188,1,'Marca todavía seca'),(532,4,'Frente en la marca')]:
            tira(d,x,v)
            etiqueta(d,x,t,272)
        titulo='Testigo de humedad con una tira'
    elif n==22:
        d.box(110,61,432,108,arena,2,madera,3)
        d.box(110,61,54,108,agua,1)
        for i in range(7):
            x=164+i*54
            d.line(x,61,x,82,rojo if i==4 else gris,3)
            rotulo(d,x,110,str(i),38)
        d.line(380,61,380,169,rojo,4)
        cota(d,110,54,542,54,'8 cm')
        cota(d,550,61,550,169,'2 cm')
        etiqueta(d,360,'El cero queda a 1 cm del extremo',535)
        titulo='Escala en centímetros desde el nivel del agua'
    elif n==23:
        for x,v,t in [(138,2,'A'),(361,5,'B'),(583,4,'C')]:
            tira(d,x,v)
            etiqueta(d,x,t,120)
        titulo='Papel del mismo tamaño tras 60 segundos'
    elif n==24:
        tabla(d,[['Versión','Prueba 1','Prueba 2','Prueba 3'],['Inicial','3 cm','4 cm','3 cm'],['Mejora','5 cm','4 cm','5 cm'],['Mínimo','4 cm','4 cm','4 cm']])
        titulo='Altura alcanzada en un minuto'
    elif n==25:
        base_tubo(d,184,110,'plana')
        d.arrow(247,109,301,109,rojo,4)
        base_tubo(d,522,110)
        etiqueta(d,184,'Tabla lisa',252)
        etiqueta(d,522,'Con topes laterales',264)
        titulo='Un rollo de cartón visto de frente'
    elif n==26:
        d.box(96,64,528,114,arena,1,madera,3)
        for v in [2,4,9,11]:
            x=96+v*528/13
            d.line(x,65,x,177,verde if v in (2,11) else rojo,4)
        a=96
        for v in [2,2,5,2,2]:
            b=a+v*528/13
            rotulo(d,(a+b)/2,128,f'{v}',55)
            a=b
        cota(d,96,55,624,55,'13 cm')
        etiqueta(d,360,'Rojo para separar y verde para doblar',540)
        titulo='Piezas del soporte, medidas en centímetros'
    elif n==27:
        for x,v,t in [(198,154,'A'),(526,110,'B')]:
            base_tubo(d,x,v)
            etiqueta(d,x,f'{t} · rollo de 4 cm',265)
        titulo='Ajuste del espacio entre topes'
    elif n==28:
        tabla(d,[['Soporte','Éxitos de 5','Cinta','Costo'],['A','3','20 cm','S/ 1'],['B','5','30 cm','S/ 2'],['C','5','60 cm','S/ 3']])
        titulo='Prueba y recursos del soporte'
    elif n==29:
        ruta(d,64,42)
        for y,c,t in [(64,azul,'Salida'),(130,verde,'Trayecto'),(196,violeta,'Llegada')]:
            if c==verde:d.line(407,y,449,y,verde,10)
            elif c==azul:d.dot(428,y,13,azul)
            else:d.box(415,y-13,26,26,violeta,3)
            rotulo(d,545,y+7,t,157)
        titulo='Una ruta con marcas de distinto relieve'
    elif n==30:
        ruta(d,106,29,23,True)
        rotulo(d,542,84,'Cada cuadrado',225)
        rotulo(d,542,125,'del plano mide',224)
        rotulo(d,542,171,'2 cm de lado',224,verde)
        titulo='Tres tramos de una ruta a escala'
    elif n==31:
        for x,t,v in [(74,'A · con separación',36),(409,'B · con unión',0)]:
            d.line(x,176,x+171-v,176,verde,15)
            d.line(x+171,176,x+171,52,verde,15)
            d.dot(x,176,17,azul)
            d.box(x+156,36,30,30,violeta,3)
            if v:d.arrow(x+117,98,x+149,150,rojo,4)
            etiqueta(d,x+83,t,269)
        titulo='El encuentro de dos tramos en relieve'
    elif n==32:
        tabla(d,[['Recorrido','Sigue la ruta','Distingue el final'],['1','Sí','Sí'],['2','Sí','No'],['3','Sí','Sí']])
        titulo='Se prueban dos funciones por separado'
    elif n==33:
        marcador(d,112,107,62,2)
        etiqueta(d,360,'Los extremos sirven para sujetar la tira',533)
        titulo='Marcador de turnos del 0 al 5'
    elif n==34:
        marcador(d,104,88,64)
        cota(d,104,66,616,66,'24 cm')
        cota(d,360,192,424,192,'3 cm')
        etiqueta(d,360,'Un espacio por cifra o margen',502)
        titulo='Medidas de una tira móvil'
    elif n==35:
        for y,desvio,t in [(32,0,'A'),(141,27,'B')]:
            rotulo(d,72,y+47,t,45)
            for i in range(6):celda(d,126+75*i+desvio,y,75,75,i,cielo)
            d.box(276,y,75,75,'none',4,rojo,6)
            d.line(313.5,y-10,313.5,y+9,rojo,4)
        titulo='Marco fijo y dos posiciones de la tira'
    elif n==36:
        tabla(d,[['Prueba','Tiempo','Lectura','Atascos'],['1','12 s','Correcta','0'],['2','13 s','Correcta','0'],['3','11 s','Correcta','0']])
        titulo='Tres cambios de turno con el prototipo'
    else:
        raise ValueError('Esquema de sexto grado desconocido')
    d.cap(titulo)
    return d.out()
