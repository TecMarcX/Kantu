"""Modelos de materia, luz y movimiento para primero de secundaria."""
from math import sin,cos,pi
from tecnologia_quinto import SVG,blanco,tinta,azul,rojo,verde,oro,violeta,gris,cielo,agua,menta,arena,rosa,lila,madera,oscuro,linea,texto,punto,tabla,vaso

def rotulo(d,x,y,frase,ancho=280,color=tinta,tamano=22):
    texto(d,x,y,frase,ancho,color,tamano)

def tarjeta(d,x,y,ancho,alto,frase,tono=cielo,color=tinta):
    d.box(x-ancho/2,y-alto/2,ancho,alto,tono,10)
    rotulo(d,x,y+7,frase,ancho-15,color)

def grafica(d,equis,ordenadas,series,rotulo_x,rotulo_y,area=False):
    def abscisa(n):return 96+524*(n-equis[0])/(equis[-1]-equis[0])
    def ordenada(n):return 200-148*(n-ordenadas[0])/(ordenadas[-1]-ordenadas[0])
    if area:
        forma=series[0][0]
        camino=' '.join(f'L{abscisa(x)} {ordenada(y)}'for x,y in forma)
        d.path(f'M{abscisa(forma[0][0])} {ordenada(0)} '+camino+f' L{abscisa(forma[-1][0])} {ordenada(0)} Z',menta)
    for valor in equis:
        x=abscisa(valor)
        d.line(x,52,x,200,linea,1)
        rotulo(d,x,223,str(valor),54,tinta,18)
    for valor in ordenadas:
        y=ordenada(valor)
        d.line(96,y,620,y,linea,1)
        rotulo(d,66,y+6,str(valor).replace('-','−'),47,tinta,18)
    d.line(96,52,96,200,tinta,3)
    d.line(96,ordenada(0),620,ordenada(0),tinta,3)
    rotulo(d,179,36,rotulo_y,300,tinta,19)
    rotulo(d,515,247,rotulo_x,318,tinta,19)
    for puntos,color,nombre in series:
        for (a,b),(c,e) in zip(puntos,puntos[1:]):d.line(abscisa(a),ordenada(b),abscisa(c),ordenada(e),color,5)
        for a,b in puntos:d.dot(abscisa(a),ordenada(b),6,color)
        if nombre:rotulo(d,655,ordenada(puntos[-1][1])+7,nombre,53,color,22)

def materia(d,n):
    if n==1:
        for x,cantidad,letra in [(181,1,'A'),(500,2,'B')]:
            ancho=cantidad*114
            for i in range(cantidad):
                a=x-ancho/2+114*i
                d.box(a,80,114,85,arena,2,madera,3)
                d.path(f'M{a} 80 l25 -22 h114 l-25 22 Z',oro,madera,3)
            d.path(f'M{x+ancho/2} 80 l25 -22 v85 l-25 22 Z','#e8a671',madera,3)
            rotulo(d,x,37,letra,80,azul,24)
            tarjeta(d,x,211,252,48,f'{90*cantidad} g en {30*cantidad} cm³')
        return 'Al duplicar la muestra se conserva la densidad'
    if n==2:
        for x,v in [(180,40),(519,65)]:
            vaso(d,x,125,200,166,2*v)
            if v==65:d.path(f'M{x-41} 164 l10 -38 36 -18 34 16 9 37 -21 20 -42 3 Z',madera,oscuro,3)
            for i in range(5,81,5):
                d.line(x+62,200-2*i,x+(49 if i%20 else 40),200-2*i,gris,2)
                if not i%20:rotulo(d,x+90,206-2*i,str(i),38,gris,17)
            d.line(x-60,200-2*v,x+60,200-2*v,azul,4)
            rotulo(d,x,233,f'{v} mL',130,azul)
        d.arrow(305,121,394,121,verde,6)
        return 'El nivel sube de 40 a 65 mL'
    if n==3:
        grafica(d,[0,5,10,15,20],[0,10,20,30,40,50,60],[([(0,0),(10,30),(20,60)],azul,'A'),([(0,0),(10,20),(20,40)],violeta,'B')],'Volumen (cm³)','Masa (g)')
        return 'A igual volumen, A aporta más masa'
    if n==4:
        d.box(36,125,648,114,agua,5)
        d.box(120,65,240,150,arena,4,madera,4)
        d.box(122,125,236,88,'#eed0a9',1)
        d.line(38,125,681,125,azul,3)
        rotulo(d,240,102,'200 cm³ fuera',214)
        rotulo(d,240,177,'300 cm³ dentro',218)
        d.arrow(473,127,473,49,verde,7)
        d.arrow(473,129,473,207,rojo,7)
        rotulo(d,568,66,'Empuje',150,verde)
        rotulo(d,568,200,'Peso',145,tinta)
        return 'Flota en reposo con tres quintos sumergidos'
    if n==5:
        for j,x in enumerate((137,360,583)):
            d.box(x-97,27,194,179,[cielo,menta,lila][j],15)
            for i in range(6):
                a=x-42+(i%2)*84
                b=63+i//2*53
                if j==0 or (j==2 and i%2):punto(d,a,b,azul,14)
                else:
                    d.line(a-17,b,a+17,b,tinta,5)
                    punto(d,a-17,b,azul,14);punto(d,a+17,b,'#c46219',14)
            rotulo(d,x,237,'ABC'[j],65)
        return 'El trazo entre dos círculos indica unión'
    if n==6:
        tarjeta(d,126,132,180,70,'Mezcla 110 g')
        d.arrow(221,119,299,67,verde,5)
        d.arrow(221,145,299,187,violeta,5)
        tarjeta(d,397,64,178,59,'Arena 6 g',arena)
        tarjeta(d,397,190,178,59,'Solución 104 g',menta)
        d.arrow(494,185,540,143,azul,4)
        d.arrow(494,190,540,220,azul,4)
        tarjeta(d,615,135,134,49,'Vapor 100 g')
        tarjeta(d,615,222,134,49,'Sal 4 g',lila)
        return 'Filtración y evaporación en un modelo ideal'
    if n==7:
        for y,cantidad,porcentaje,letra in [(57,1,6,'A'),(162,2,5,'B')]:
            rotulo(d,70,y+27,letra,40)
            for i in range(cantidad):
                x=108+i*289
                d.box(x,y,270,40,agua,3)
                d.box(x,y,270*porcentaje/100,40,violeta,3)
                rotulo(d,x+135,y+66,f'{porcentaje} g de sal en 100 g',266,tinta,19)
        return 'Cada barra representa 100 g de solución'
    if n==8:
        for x,g,t in [(182,100,28),(532,200,24)]:
            vaso(d,x,176,190,148,g*.6)
            rotulo(d,x,176,f'{g} g',130)
            d.arrow(x-139,139,x-95,139,rojo,7)
            rotulo(d,x,229,f'De 20 a {t} °C',222)
        return 'La misma energía eleva 8 °C o 4 °C'
    if n==9:
        grafica(d,[0,2,4,6,8],[-4,-2,0,2,4,6],[([(0,-4),(2,0),(4,0),(6,0),(8,6)],azul,'')],'Tiempo (min)','Temperatura (°C)')
        rotulo(d,358,114,'Fusión',185,violeta,20)
        return 'Entre los minutos 2 y 6 coexisten dos fases'
    if n==10:
        d.dot(112,101,36,oro)
        for a in range(8):d.line(112+41*cos(a*pi/4),101+41*sin(a*pi/4),112+55*cos(a*pi/4),101+55*sin(a*pi/4),oro,5)
        d.arrow(170,100,267,100,'#c98913',5)
        d.box(286,37,140,156,arena,4)
        d.arrow(299,125,414,125,'#b94a24',6)
        d.arrow(473,169,473,61,rojo,5)
        d.arrow(615,61,615,169,azul,5)
        d.path('M473 59 Q544 13 615 59 M473 173 Q544 214 615 173','none',gris,3)
        for x,t in [(146,'Radiación'),(355,'Conducción'),(566,'Convección')]:rotulo(d,x,232,t,198)
        rotulo(d,357,81,'Metal',108)
        rotulo(d,544,124,'Aire',110)
        return 'Ondas, interacciones en el metal y aire en movimiento'
    if n==11:
        tarjeta(d,360,135,199,107,'Sistema',cielo)
        for x,a,b,f,t in [(149,46,248,verde,'Entran 70'),(572,472,674,violeta,'Salen 100')]:
            d.arrow(a,135,b,135,f,7)
            rotulo(d,x,104,t,185,f)
        return 'El entorno gana 30 unidades de energía'
    if n==12:
        for x,abierto in [(177,False),(544,True)]:
            vaso(d,x,187,192,127,68,not abierto)
            for i in range(7):punto(d,x+(i-3)*22,(40 if abierto else 96)+9*cos(3*i),verde,6)
            rotulo(d,x,170,'113 g',114)
            rotulo(d,x,228,'Abierto' if abierto else 'Cerrado',208)
            if abierto:d.arrow(x,115,x,58,verde,5)
        rotulo(d,360,46,'Gas 7 g',143,verde)
        return 'La masa registrada depende de qué queda dentro'

def fis7(codigo):
    numero=int(codigo)
    d=SVG(0)
    d.box(18,12,684,244,blanco,18)
    if numero<=12:pie=materia(d,numero)
    elif numero<=20:pie=atomo(d,numero)
    elif numero<=28:pie=luz(d,numero)
    elif numero<=40:pie=movimiento(d,numero)
    else:pie=aplicacion(d,numero)
    assert pie,numero
    d.cap(pie,tinta)
    return d.out()

def atomo(d,n):
    if n==13:
        for i,(hidrogeno,oxigeno) in enumerate([(1,8),(3,24),(2,12)]):
            y=42+76*i
            rotulo(d,57,y+24,'ABC'[i],42)
            for j,(letra,g,color)in enumerate([('H',hidrogeno,azul),('O',oxigeno,verde)]):
                b=y+27*j
                rotulo(d,108,b+6,letra,31,color,18)
                d.box(133,b-9,g*18,18,color,3)
                rotulo(d,178+18*g,b+6,f'{g} g',73,color,18)
        return 'Las masas de oxígeno e hidrógeno guardan una razón'
    if n==14:
        for y,c,s in [(40,rojo,'+'),(220,azul,'−')]:
            d.box(188,y-17,340,34,c,8)
            for i in range(6):rotulo(d,211+58*i,y+8,s,30,blanco,23)
        d.path('M65 154 H185 Q355 155 506 93','none',azul,5)
        d.arrow(505,93,603,65,azul,5)
        for i in range(3):punto(d,70+i*42,154,azul,9)
        rotulo(d,119,126,'Haz',137)
        rotulo(d,501,157,'Desviación',209,azul)
        return 'El haz se desvía hacia la placa positiva'
    if n==15:
        d.dot(339,139,37,arena,oro,3)
        rotulo(d,339,149,'+',56,madera,34)
        d.line(67,56,297,56,azul,4)
        d.arrow(297,56,634,40,azul,4)
        d.line(67,208,300,208,azul,4)
        d.arrow(300,208,634,231,azul,4)
        d.path('M65 138 H212 Q267 138 260 99 Q254 72 160 84','none',violeta,5)
        d.arrow(162,84,102,92,violeta,5)
        rotulo(d,507,117,'Núcleo positivo',225)
        rotulo(d,505,154,'Tamaño ampliado',222,gris,18)
        return 'Trayectorias ilustrativas, sin escala de frecuencia'
    if n==16:
        for x,cantidad in [(187,12),(530,13)]:
            rotulo(d,x,43,f'Carbono-{cantidad}',243)
            for i in range(cantidad):
                xx=x+(i%4-1.5)*42 if i<12 else x+89
                yy=92+41*(i//4) if i<12 else 134
                proton=i<12 and (i+i//4)%2==0
                d.dot(xx,yy,18,rojo if proton else gris)
                rotulo(d,xx,yy+6,'+' if proton else '0',24,blanco,18)
            rotulo(d,x,230,f'6 protones y {cantidad-6} neutrones',289,tinta,21)
        return 'El número de protones identifica al carbono'
    if n==17:
        for i,(nombre,cantidad) in enumerate([('A',11),('B',10)]):
            y=51+i*115
            rotulo(d,70,y+26,nombre,47)
            for j in range(11):
                x=134+45*j
                d.dot(x,y,17,rojo)
                rotulo(d,x,y+7,'+',24,blanco,21)
                if j<cantidad:
                    d.dot(x,y+40,17,azul)
                    rotulo(d,x,y+47,'−',24,blanco,21)
                else:d.dot(x,y+40,17,blanco,linea,2)
        return 'Sodio · balance de protones (+) y electrones (−)'
    if n==18:
        for j,valores in enumerate([[430,510,650],[430,560,610],[430,510,650]]):
            y=48+j*54
            rotulo(d,86,y+6,['A','B','Muestra'][j],105)
            d.box(157,y-19,516,38,oscuro,5)
            for valor in valores:d.line(157+(valor-400)*1.72,y-14,157+(valor-400)*1.72,y+14,{430:'#b1abff',510:'#5df4a3',560:'#d2f64d',610:'#feab51',650:'#ff6666'}[valor],6)
        for valor in range(400,701,50):
            x=157+(valor-400)*1.72
            d.line(x,181,x,190,tinta,2)
            rotulo(d,x,211,str(valor),50,tinta,17)
        rotulo(d,416,240,'Longitud de onda (nm)',369)
        return 'Patrones didácticos con colores aproximados'
    if n==19:
        for valor in [1,4,8]:
            y=242-24*valor
            d.line(126,y,452,y,azul,5)
            rotulo(d,72,y+6,str(valor),50)
        d.arrow(335,56,335,139,violeta,7)
        rotulo(d,539,103,'Emite 4 unidades',258,violeta)
        rotulo(d,530,195,'Niveles permitidos',240,gris,18)
        return 'Energías ficticias, sin escala real'
    if n==20:
        from random import Random as Azar
        azar=Azar(721)
        for x,cantidad,nombre,c in [(196,70,'A',azul),(524,30,'B',violeta)]:
            d.box(x-136,29,272,158,cielo if nombre=='A' else lila,4)
            posiciones=[]
            while len(posiciones)<cantidad:
                p=azar.randrange(x-124,x+125);q=azar.randrange(39,177)
                if all((p-a)**2+(q-b)**2>157 for a,b in posiciones):
                    posiciones.append((p,q));d.dot(p,q,5,c)
            rotulo(d,x,226,f'{nombre} · {cantidad} detecciones',266,c)
        return 'Cien mediciones simuladas en regiones de igual tamaño'

def curva(d,x,y,ancho,alto,ciclos,color):
    d.line(x,y,x+ancho,y,linea,2)
    d.path('M'+' L'.join(f'{x+ancho*i/200:.2f} {y-alto*sin(2*pi*ciclos*i/200):.2f}'for i in range(201)),'none',color,4)

def normal(d):
    for y in range(24,237,16):d.line(360,y,360,y+7,gris,2)

def luz(d,n):
    if n in (21,22):
        marcas=[0,400,800,1200] if n==21 else [0,1,2]
        for v in marcas:
            x=92+534*v/marcas[-1]
            d.line(x,30,x,188,linea,1)
            rotulo(d,x,209,v,76,tinta,18)
        for j,ciclos in enumerate([3,2] if n==21 else [4,2]):
            c=(violeta,azul)[j]
            y=67+86*j
            curva(d,92,y,534,31,ciclos,c)
            rotulo(d,59,y+7,'AB'[j],42,c)
        rotulo(d,364,240,'Posición (nm)' if n==21 else 'Tiempo (s)',253,tinta,20)
        return 'En 1200 nm caben 3 ciclos de A y 2 de B' if n==21 else 'Sensor fijo · registro lento de dos señales'
    if n==23:
        for j,(longitud,frecuencia,c) in enumerate([(600,500,'#ad5310'),(500,600,verde)]):
            y=75+j*112
            curva(d,52,y,324,31,frecuencia/100,c)
            tarjeta(d,533,y,263,68,f'{longitud} nm · {frecuencia} THz',arena if not j else menta)
        return 'En el vacío, menor longitud implica mayor frecuencia'
    if n==24:
        for i,(t,tono) in enumerate([('UV',lila),('Visible',menta),('Infrarrojo',rosa)]):
            x=(50,191,523)[i]
            ancho=(141,332,148)[i]
            d.box(x,70,ancho,68,tono,1)
            rotulo(d,x+ancho/2,57,t,ancho-5)
        tonos=['#6942aa','#4551ba','#1f80c7','#119768','#b5c037','#f8c21c','#ed7c24','#bc3434']
        for j,c in enumerate(tonos):d.box(191+j*41.5,70,41.5,68,c,0)
        for x,v in [(117,350),(335,550),(596,900)]:
            d.line(x,115,x,157,tinta,3)
            d.dot(x,115,6,blanco,tinta,2)
            rotulo(d,x,185,str(v)+' nm',135)
        d.arrow(172,217,549,217,gris,4)
        rotulo(d,359,244,'Aumenta la longitud de onda',412,gris,18)
        return 'Zonas vecinas del visible · franjas sin escala'
    if n==25:
        d.box(45,204,630,22,agua,3)
        d.line(45,204,675,204,azul,4)
        x=172*sin(35*pi/180)/cos(35*pi/180)
        normal(d)
        d.arrow(360-x,32,360,204,verde,5)
        d.arrow(360,204,360+x,32,violeta,5)
        rotulo(d,146,57,'Incidente',150,verde)
        rotulo(d,579,57,'Reflejado',165,violeta)
        rotulo(d,360,32,'Normal',104,tinta,17)
        for a in [317,403]:rotulo(d,a,80,'35°',51,tinta,19)
        rotulo(d,253,175,'55°',58)
        rotulo(d,573,194,'Espejo',140,azul,19)
        return '35° desde la normal, 55° desde el espejo'
    if n==26:
        d.box(41,124,638,119,cielo,4)
        d.line(41,124,679,124,azul,3)
        normal(d)
        d.arrow(264,28,360,124,verde,5)
        d.arrow(360,124,360+110*sin(32*pi/180)/cos(32*pi/180),234,violeta,5)
        rotulo(d,124,74,'Aire',130)
        rotulo(d,124,190,'Agua',130)
        rotulo(d,321,55,'45°',43)
        rotulo(d,387,220,'32°',40,tinta,18)
        rotulo(d,405,38,'Normal',80,gris,17)
        return 'La luz que entra al agua se acerca a la normal'
    if n==27:
        tarjeta(d,140,67,206,65,'Rojo y verde',arena)
        d.arrow(258,67,452,67,oro,7)
        tarjeta(d,570,67,201,65,'Amarillo',arena)
        d.arrow(95,142,461,168,rojo,6)
        d.arrow(95,166,461,179,verde,6)
        d.box(476,126,162,110,menta,5,verde,3)
        rotulo(d,557,174,'Tarjeta',136)
        rotulo(d,557,201,'verde',132)
        d.arrow(457,184,203,224,verde,6)
        rotulo(d,120,232,'Reflejo',136,verde)
        return 'Arriba, suma de luces. Abajo, reflexión selectiva'
    if n==28:
        tabla(d,[['Caso','Aire','Índice UV'],['A','18 °C','12'],['B','29 °C','8']],604,58,51,23)
        tarjeta(d,360,216,565,47,'Extremo desde un índice UV de 11',arena)
        return 'La temperatura y el índice UV usan escalas distintas'

def carrito(d,x,y,frase=''):
    d.box(x-63,y-40,126,60,cielo,9,azul,3)
    if frase:rotulo(d,x,y-3,frase,101,azul)
    for a in [-39,39]:
        d.dot(x+a,y+30,13,gris)
        d.dot(x+a,y+30,5,blanco)

def recta(d,puntos,x0=98,paso=63,y=145):
    d.arrow(x0-45,y,x0+paso*puntos[-1]+46,y,gris,3)
    for i in puntos:
        x=x0+i*paso
        d.line(x,y-8,x,y+8,tinta,3)
        rotulo(d,x,y+33,str(i),43,tinta,18)

def movimiento(d,n):
    if n==29:
        recta(d,[0,2,4,6,8,10],92,48,186)
        for y,x,v in [(63,188,'0 s'),(135,572,'4 s')]:
            d.path(f'M{x-77} {y} h154 l-19 22 h-116 Z',cielo,azul,3)
            d.box(x-12,y-20,24,20,madera,5)
            d.line(x,y+25,x,178,verde,2)
            rotulo(d,x+112 if x<300 else x-110,y+16,v,58)
        rotulo(d,375,247,'Posición respecto de la orilla (m)',470,gris,19)
        return 'La mochila conserva el mismo sitio en el bote'
    if n==30:
        recta(d,list(range(9)),102,64,190)
        d.arrow(102,67,614,67,azul,6)
        d.arrow(614,139,294,139,violeta,6)
        rotulo(d,358,46,'Ida de 8 m',190,azul)
        rotulo(d,451,117,'Vuelta de 5 m',225,violeta)
        d.line(294,150,294,178,violeta,2)
        rotulo(d,360,247,'Posición (m) · este hacia la derecha',467,gris,18)
        return 'Recorre 13 m y termina 3 m al este de la entrada'
    if n==31:
        rotulo(d,360,51,'Duración completa · 180 s',538)
        for a,b,t,c in [(84,198,'75 s',menta),(282,79.2,'30 s',arena),(361.2,198,'75 s',menta)]:
            x=360+(a-321.6)*1.18
            d.box(x,84,1.18*b,62,c,1)
            rotulo(d,x+b*.59,123,t,b)
        rotulo(d,360,180,'Pausa',116)
        rotulo(d,360,224,'Dos tramos de 75 s como ejemplo',572,gris,19)
        return '900 m en 180 s, incluidos 30 s de pausa'
    if n==32:
        grafica(d,[0,1,2,3,4],[0,2,4,6,8,10],[([(0,2),(2,6),(4,10)],azul,'')],'Tiempo (s)','Posición (m)')
        return 'El registro empieza en 2 m y avanza 2 m cada segundo'
    if n==33:
        grafica(d,list(range(8)),[0,2,4,6],[([(0,0),(3,6),(5,6),(7,2)],azul,'')],'Tiempo (s)','Posición (m)')
        rotulo(d,397,39,'Pausa',145,violeta,18)
        return 'La posición aumenta, permanece y luego disminuye'
    if n==34:
        grafica(d,list(range(8)),[-2,-1,0,1,2,3],[([(0,3),(4,3),(4,-2),(7,-2)],azul,'')],'Tiempo (s)','Velocidad (m/s)',True)
        rotulo(d,246,105,'+12 m',125,verde)
        rotulo(d,506,179,'−6 m',133,violeta)
        return 'Dos áreas con signo suman un desplazamiento de +6 m'
    if n==35:
        grafica(d,[0,1,2,3],[0,2,4,6,8],[([(0,8),(1,8),(2,8),(3,8)],violeta,''),([(0,2),(1,4),(2,6),(3,8)],azul,'')],'Tiempo (s)','Velocidad (m/s)')
        rotulo(d,292,41,'B',32,violeta,20)
        rotulo(d,367,90,'A',32,azul,20)
        return 'A gana velocidad. B conserva 8 m/s'
    if n==36:
        carrito(d,296,138)
        d.arrow(222,123,122,123,violeta,6)
        d.arrow(370,123,610,123,verde,6)
        rotulo(d,169,93,'5 N',108,violeta)
        rotulo(d,492,93,'12 N',159,verde)
        d.line(69,183,662,183,gris,3)
        d.arrow(287,223,427,223,azul,6)
        rotulo(d,213,230,'7 N',88,azul)
        return 'La flecha inferior representa la resultante'
    if n==37:
        d.box(248,92,224,73,arena,5,madera,3)
        d.box(109,166,502,14,madera,3)
        d.arrow(360,127,360,41,verde,6)
        d.arrow(360,127,360,213,violeta,6)
        rotulo(d,297,136,'3 kg',92)
        rotulo(d,488,58,'Normal · 30 N',201,verde)
        rotulo(d,470,228,'Peso · 30 N',192,violeta)
        return 'En reposo, las dos fuerzas de la caja se equilibran'
    if n==38:
        d.dot(347,86,60,cielo,azul,6)
        d.dot(347,86,11,azul)
        for i in range(8):d.line(347,86,347+55*cos(i*pi/4),86+55*sin(i*pi/4),azul,2)
        d.box(57,151,604,45,arena,5)
        d.arrow(347,140,584,140,verde,6)
        d.arrow(347,166,110,166,violeta,6)
        rotulo(d,524,93,'Sobre la rueda',209,verde)
        rotulo(d,514,120,'24 N',104,verde,19)
        rotulo(d,196,226,'Sobre el piso · 24 N',312,violeta)
        return 'Par de interacción · actúan en cuerpos distintos'
    if n==39:
        carrito(d,224,158)
        for x,pares in [(224,'SN'),(525,'NS')]:
            for i,p in enumerate(pares):
                d.box(x-60+i*60,108,60,59,rojo if p=='N' else azul,2)
                rotulo(d,x-30+60*i,145,p,48,blanco)
        d.arrow(153,137,60,137,violeta,6)
        d.arrow(169,76,313,76,verde,5)
        rotulo(d,235,47,'Velocidad',193,verde)
        rotulo(d,108,111,'4 N',73,violeta)
        rotulo(d,524,207,'Imán fijo',187)
        return 'Polos iguales · la repulsión frena al carrito'
    if n==40:
        for x,m,a in [(190,2,6),(530,6,2)]:
            carrito(d,x-54,128,str(m)+' kg')
            d.arrow(x+20,118,x+142,118,verde,6)
            rotulo(d,x+73,93,'12 N',100,verde)
            tarjeta(d,x,211,230,44,f'a = {a} m/s²',cielo)
        return 'Igual fuerza neta, distintas aceleraciones'

def aplicacion(d,n):
    if n==41:
        for i,j in enumerate([20,12]):
            y=61+106*i
            rotulo(d,109,y+29,['Despejado','Nublado'][i],148)
            d.box(210,y,400,44,cielo,2)
            d.box(210,y,20*j,44,verde,2)
            rotulo(d,210+j*10,y+29,f'{j} unidades',177,blanco)
        d.line(510,48,510,221,violeta,5)
        rotulo(d,510,37,'Demanda de 15',239,violeta,20)
        return 'Solo el día despejado supera la demanda'
    if n==42:
        for j,(p,c) in enumerate([(60,azul),(40,violeta)]):
            y=50+j*106
            rotulo(d,115,y+28,['A · 60 W','B · 40 W'][j],151,c)
            for i in range(5):d.box(204+i*p*1.45,y,p*1.45-3,40,c,3)
            rotulo(d,362,y+68,f'{p*5} Wh tras 5 h',244,c)
        return 'Cada segmento representa una hora de consumo'
    if n==43:
        d.path('M69 102 Q70 163 139 158 Z',cielo,azul,4)
        d.path('M97 153 L74 203 H123 Z',gris)
        d.line(86,143,128,103,azul,5)
        d.dot(128,103,7,azul)
        for i,j,r in [(568,101,38),(608,79,48),(638,100,37)]:d.dot(i,j,r,cielo)
        for i in range(4):d.line(565+26*i,150,556+26*i,174,azul,5)
        d.arrow(165,91,512,91,verde,5)
        d.arrow(512,163,165,163,violeta,5)
        rotulo(d,336,65,'Ida · 15 km',210,verde)
        rotulo(d,337,201,'Vuelta · 15 km',236,violeta)
        rotulo(d,108,235,'Radar',137)
        rotulo(d,592,219,'Lluvia',143)
        return 'Eco simulado · 100 microsegundos en total'
    if n==44:
        x=51
        for i,(kg,c) in enumerate([(130,verde),(50,azul),(20,violeta)]):
            ancho=kg*3.09
            d.box(x,82,ancho,68,c,2)
            rotulo(d,x+ancho/2,124,str(kg),ancho-6,blanco)
            x+=ancho
            a=[152,357,564][i]
            d.dot(a,188,9,c)
            rotulo(d,a,228,['Recuperados','En tratamiento','Disposición final'][i],195,tinta,19)
        rotulo(d,360,51,'Masa de residuos (kg)',520)
        return 'De 200 kg recogidos se recuperaron 130 kg'
