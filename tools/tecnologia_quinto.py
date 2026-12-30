"""Modelos de partículas, energía y diseño para quinto de primaria."""
from math import cos,sin,pi
from figures import SVG,ink as tinta,blue as azul,mint as verde,red as rojo,white as blanco,gray as gris,violet as violeta,orange as naranja,gold as oro

cielo,agua,arena,rosa,lila,linea='#d7eafe','#9ed8f2','#ffe0a2','#ffd7cc','#e6dcff','#a2b9c8'
menta,oscuro,madera='#b4edd1','#264c57','#9d541f'

def texto(d,x,y,v,ancho=300,color=tinta,t=23):
    d.text(x,y,v,t,color,True,ancho)

def etiqueta(d,x,v,ancho=300):
    texto(d,x,231,v,ancho)

def punto(d,x,y,color=azul,r=9):
    d.dot(x,y,r,color)
    d.dot(x-r*.26,y-r*.26,r*.25,blanco)

def vaso(d,x,ancho=232,y=194,alto=152,nivel=0,tapa=False):
    if nivel:d.box(x-ancho/2,y-nivel,ancho,nivel,agua,1)
    d.path(f'M{x-ancho/2} {y-alto} v{alto} h{ancho} v{-alto}','none',gris,4)
    if tapa:d.line(x-ancho/2-4,y-alto,x+ancho/2+4,y-alto,oscuro,9)

def nube(d,x,y,ancho,alto,color=azul,radio=8):
    for j in range(3):
        for i in range(4):punto(d,x+ancho*((i+.5+.21*sin(4*i+j))/4-.5),y-alto*(j+.45+.22*cos(3*j+i))/3,color,radio)

def lista(d,x,renglones,ancho=253):
    for i,v in enumerate(renglones):
        texto(d,x,137+44*(i-(len(renglones)-1)/2),v,ancho,[azul,tinta,verde,violeta][i%4],25)

def tabla(d,datos,ancho=602,x=59,alto=48,y=33):
    for j,fila in enumerate(datos):
        for i,v in enumerate(fila):
            paso=ancho/len(fila)
            d.box(x+i*paso,y+j*alto,paso-2,alto-2,oscuro if not j else (cielo,menta,lila)[j%3],5)
            texto(d,x+(i+.5)*paso,y+j*alto+alto/2+7,v,paso-13,blanco if not j else tinta,22)

def flechas(d,etiquetas):
    cantidad=len(etiquetas)
    paso=666/cantidad
    for j,(titulo,accion) in enumerate(etiquetas):
        x=27+paso*(j+.5)
        d.box(x-paso/2+20,35,paso-40,150,[cielo,menta,arena][j],13)
        d.dot(x,73,24,[azul,verde,violeta][j])
        texto(d,x,81,j+1,50,blanco)
        texto(d,x,128,titulo,paso-56,tinta,25)
        texto(d,x,162,accion,paso-56,gris,20)
        if j+1<cantidad:d.arrow(x+paso/2-17,111,x+paso/2+17,111,verde,4)

def caja_envase(d,x,funda=False):
    d.box(x-38,22,76,19,azul,4)
    d.box(x-60,42,120,190,cielo,8,azul,3)
    d.box(x-56,76,112,152,agua,5)
    if funda:
        d.box(x-68,61,136,152,arena,3,madera,3)
        for i in range(8):d.line(x-57+16*i,67,x-57+16*i,207,'#d29242',3)
        d.box(x-32,118,64,32,blanco,6)
        texto(d,x,141,'B',55,madera)
    else:texto(d,x,141,'A',55,azul)

def ventana(d,x,y,u=29,hueco=1,frase=''):
    alto=4+hueco
    for h in [0,2+hueco]:d.box(x,y+h*u,16*u,2*u,menta,1,verde,2)
    for a in [0,14]:d.box(x+a*u,y,2*u,alto*u,arena,1,madera,2)
    if frase:texto(d,x+8*u,y+(2+hueco/2)*u+7,frase,11.8*u,tinta,min(22,hueco*u*.8))

def tec5(codigo):
    n=int(codigo)
    d=SVG((n+1)%5);d.box(19,12,682,239,blanco,19)
    linea_d,caja,pie=d.line,d.box,d.cap
    if n==1:
        for j,v in enumerate(['Sólido','Líquido','Gas']):
            x=138+222*j;vaso(d,x,188,tapa=True);etiqueta(d,x,v)
            if not j:
                for i in range(12):punto(d,x-27+i%4*18,183-i//4*18,azul,8)
            elif j==1:nube(d,x,188,112,76,azul,8)
            else:nube(d,x,190,180,145,azul,8)
        pie('Modelo de la misma sustancia en tres estados')
    elif n==2:
        for x,ancho,v in [(190,256,'Más espacio'),(527,137,'Menos espacio')]:
            vaso(d,x,ancho,tapa=True);nube(d,x,185,ancho-14,135)
            etiqueta(d,x,v)
        d.arrow(340,113,430,113,verde,5)
        pie('El gas ocupa menos espacio sin perder puntos')
    elif n==3:
        for x,ancho,nivel in [(183,103,123),(491,206,61.5)]:
            vaso(d,x,ancho,nivel=nivel)
            etiqueta(d,x,'150 mL')
        d.arrow(260,114,355,114,verde,5)
        pie('Misma cantidad de líquido, distinta altura')
    elif n==4:
        for j,x in enumerate((179,536)):
            vaso(d,x,nivel=138)
            for i in range(9):
                if not j:punto(d,x-54+54*(i%3),179-23*(i//3),violeta,9)
                else:punto(d,x-75+72*(i%3)+14*sin(i),169-42*(i//3)+6*cos(i),violeta,9)
            etiqueta(d,x,('Antes','Después')[j])
        d.arrow(316,122,399,122,verde,5)
        pie('Los puntos violetas representan el soluto')
    elif n==5:
        for j,x in enumerate((177,542)):
            vaso(d,x,tapa=True,nivel=94-26*j)
            for i in range(12-4*j):punto(d,x-75+50*(i%4),178-30*(i//4))
            if j:
                for a,b in [(-85,67),(-24,100),(27,65),(78,97)]:punto(d,x+a,b)
            etiqueta(d,x,['12 en el líquido','8 en el líquido y 4 arriba'][j])
        d.arrow(315,120,400,120,verde,5)
        pie('Recipiente cerrado · modelo simplificado')
    elif n==6:
        vaso(d,212,173,nivel=112,tapa=True)
        for k in range(8):d.oval(111 if k<4 else 312,74+(k%4)*31,6,10,azul)
        for j,y in enumerate([53,108,156]):
            punto(d,54,y,azul,5);punto(d,371,y+10,azul,5)
        d.arrow(379,95,331,95,verde,4)
        lista(d,535,['Aire con vapor','Pared fría','Gotas por fuera'],270)
        pie('El vapor del aire forma gotas en la pared fría')
    elif n==7:
        for j,x in enumerate([180,541]):
            vaso(d,x,261,tapa=True)
            for i in range(24):
                a=i%6;b=i//6
                punto(d,x-100+40*a+6*sin(i),70+31*b+6*cos(i),azul if (i in {0,2,3,5,7,10,12,13,17,19,20,22} if j else a<3) else naranja,9)
            if not j:linea_d(x,41,x,193,gris,3)
            etiqueta(d,x,['Con separación','Tras quitar la barrera'][j])
        d.arrow(329,121,391,121,verde,5)
        pie('Dos gases · el color identifica cada grupo')
    elif n==8:
        for j,x in enumerate([183,535]):
            vaso(d,x,166,149,106,0 if j==0 else 37,True)
            if not j:
                for k in range(3):caja(x-72+49*k,97,44,49,cielo,5,azul,2)
            caja(x-114,153,228,62,oscuro,10)
            texto(d,x,194,'120 g',165,blanco,30)
            texto(d,x,239,['Hielo','Agua líquida'][j],220,tinta,20)
        d.arrow(310,121,402,121,verde)
        pie('La balanza incluye el envase de 30 g')
    elif n==9:
        for j,x in enumerate((180,532)):
            vaso(d,x,252,tapa=True)
            for k in range(6):
                a=x-84+73*(k%3);b=85+70*(k//3)
                punto(d,a,b,azul,9)
                angulo=[-.6,.46,-.27,.24,-.38,.28][k]
                largo=(23+4*(k%2))*(1+j*.85)
                d.arrow(a+10,b,a+10+largo*cos(angulo),b+largo*sin(angulo),rojo,3)
            etiqueta(d,x,['Menor temperatura','Mayor temperatura'][j])
        pie('Flechas más largas indican mayor rapidez')
    elif n==10:
        tabla(d,[['Agua fresca','Al inicio','Tras 15 min'],['Sin funda','14 °C','19 °C'],['Con funda','14 °C','17 °C']],alto=56)
        etiqueta(d,360,'Ambiente a 24 °C',500)
        pie('Datos simulados · el ambiente está más cálido')
    elif n==11:
        for j,x in enumerate((183,535)):
            caja(x-122,128,244,54,gris if not j else arena,7)
            texto(d,x,164,['Metal','Madera'][j],202,blanco if not j else tinta)
            texto(d,x,52,'Mano más cálida',278,tinta,22)
            for k in range((3,1)[j]):d.arrow(x+39*(k-(1 if j==0 else 0)),65,x+39*(k-(1 if j==0 else 0)),113,rojo,4)
            etiqueta(d,x,'20 °C')
        pie('El calor se transfiere más rápido al metal')
    elif n==12:
        flechas(d,[('Agua','En movimiento'),('Turbina','Gira'),('Generador','Electricidad')])
        etiqueta(d,360,'Modelo de una central hidroeléctrica',561)
        pie('Transformación de la energía paso a paso')
    elif n==13:
        tabla(d,[['Registro','8 de la mañana','9 de la mañana'],['A mano','16 °C','18 °C'],['Automático','16 °C','18 °C']],alto=53)
        etiqueta(d,360,'El equipo también registró a las ocho y media',620)
        pie('Mismo lugar · registros ficticios de temperatura')
    elif n==14:
        for j,x in enumerate([39,384]):
            caja(x,34,293,155,menta,12)
            d.path(f'M{x} 86 q80 71 153 15 t140 15','none',azul,15+15*j)
            for k in range(3):caja(x+25+36*k,149,24,22,madera,3)
            etiqueta(d,x+146,['Imagen A','Imagen B'][j])
        pie('El cauce parece más ancho en la imagen B')
    elif n==15:
        tabla(d,[['Hora','Punto A','Punto B'],['8 de la mañana','18','22'],['2 de la tarde','25','20']],alto=54)
        etiqueta(d,360,'Partículas finas del aire · microgramos por m³',530)
        pie('Datos de práctica · dos puntos de monitoreo')
    elif n==16:
        flechas(d,[('Madera','Origen legal'),('Carpeta','Uso escolar'),('Reparación','Mayor duración')])
        etiqueta(d,360,'¿Qué se puede conservar antes de reemplazar?',615)
        pie('Una decisión de compra también mira el origen')
    elif n==17:
        flechas(d,[('Equipo','Fuera de uso'),('Adulto','Consulta oficial'),('Entrega','Punto autorizado')])
        etiqueta(d,360,'Sin abrir, desarmar ni manipular residuos',600)
        pie('Residuos eléctricos y electrónicos')
    elif n==18:
        for j,(x,largo,c) in enumerate([(117,459,verde),(117,612,azul)]):
            y=55+j*88;texto(d,75,y+36,'AB'[j],46)
            caja(x,y,largo*.83,53,c,7)
            texto(d,x+119,y+36,['18 kWh al mes','24 kWh al mes'][j],220,blanco)
        etiqueta(d,360,'Comparación ficticia para el mismo servicio',601)
        pie('El consumo se compara en el mismo periodo')
    elif n==19:
        caja_envase(d,147)
        lista(d,452,['Inicio a 14 °C','Ambiente a 24 °C','Después de 15 min','Meta de 17 °C o menos'],385)
        pie('Reto · limitar el aumento a 3 °C')
    elif n==20:
        caja(65,58,248,9,arena,1,madera,2)
        caja(65,123,248,5,arena,1,madera,2)
        caja(65,178,248,5,arena,1,madera,2)
        for i in range(8):d.path(f'M{65+31*i} 178 l15.5 -50 l15.5 50','none',madera,3)
        texto(d,189,43,'Papel delgado',225,tinta,21)
        texto(d,189,216,'Cartón corrugado',247,tinta,21)
        lista(d,497,['Huecos con aire','Cartón seco','Dobleces suaves'],290)
        pie('Una hipótesis que debe comprobarse')
    elif n==21:
        caja(76,47,227,151,cielo,0,azul,3)
        texto(d,189,135,'Vista superior',199)
        texto(d,189,35,'6 cm',130,tinta,20)
        texto(d,332,131,'4 cm',61,tinta,20)
        caja_envase(d,470,True)
        linea_d(576,61,576,213,madera,3)
        for y in (61,213):linea_d(568,y,584,y,madera,3)
        texto(d,630,146,'8 cm',86,madera)
        pie('La funda rodea la base sin cubrir la tapa')
    elif n==22:
        x=140
        for j,a in enumerate([6,4,6,4,2]):
            caja(x,45,20*a,160,[cielo,menta,cielo,menta,arena][j],0,gris,2)
            texto(d,x+10*a,130,f'{a}',49)
            x+=20*a
        texto(d,359,34,'Medidas de los tramos en centímetros',595,gris,21)
        texto(d,313,234,'Contorno de 20 cm',460,verde)
        texto(d,580,234,'Cierre',132,madera)
        pie('Largo total de la tira · 22 cm')
    elif n==23:
        for j,(titulo,largo) in enumerate([('A',1),('B',2)]):
            y=49+j*83
            texto(d,71,y+31,titulo,43)
            caja(106,y,480,46,cielo,3,azul,2)
            caja(586,y,largo*24,46,arena,2,madera,2)
            texto(d,337,y+31,'20 cm para rodear el envase',443)
            texto(d,608 if j else 598,y+31,largo,33,madera,20)
        etiqueta(d,360,'Pestaña de unión de 1 cm o de 2 cm',576)
        pie('Si falta largo, se reduce la zona de unión')
    elif n==24:
        tabla(d,[['Final','Sin funda','Con funda'],['Prueba 1','18 °C','16 °C'],['Prueba 2','18 °C','17 °C'],['Prueba 3','19 °C','17 °C']])
        pie('Tres ensayos simulados · inicio a 14 °C')
    elif n==25:
        for j,frase in enumerate(['El río pasa junto al valle.','Al otro lado crece un molle.','El camino llega a la plaza.']):
            y=69+57*j
            if j==1:caja(70,y-37,575,56,arena,6)
            texto(d,357,y,frase,528,tinta,26)
        pie('Reto · seguir una línea sin ocultar sus letras')
    elif n==26:
        for j,v in enumerate(['El río pasa junto al valle.','Al otro lado crece un molle.','El camino llega a la plaza.']):
            texto(d,187,54+49*j,v,259)
        caja(50,112,280,12,arena,4)
        ventana(d,376,62,18,1.5,'Al otro lado crece un molle.')
        etiqueta(d,190,'Tira debajo',271);etiqueta(d,519,'Ventana',253)
        pie('Dos propuestas para guiar la lectura')
    elif n==27:
        ventana(d,107,53,31,1,'12 cm libres')
        texto(d,355,38,'16 cm',171)
        texto(d,651,139,'5 cm',79)
        for y in (94,181):texto(d,355,y,'Tira de 2 cm de alto',339,verde,20)
        etiqueta(d,355,'Ventana central de 12 cm por 1 cm',609)
        pie('Medidas de una guía para renglones')
    elif n==28:
        for j in (0,1):
            caja(77,32+j*92,336,42,menta,0,verde,2)
            texto(d,245,60+j*92,'16 cm por 2 cm',306,verde,21)
            caja(494+j*91,33,42,105,arena,0,madera,2)
        texto(d,561,165,'2 cm por 5 cm',235,madera,21)
        etiqueta(d,350,'Dos tiras largas y dos uniones laterales',610)
        pie('Cuatro piezas de cartulina reutilizada')
    elif n==29:
        tabla(d,[['Prueba','Extremo A','Extremo B'],['Inicial','1,0 cm','0,7 cm'],['Ajuste','1,0 cm','1,0 cm']],alto=53)
        etiqueta(d,360,'Separación medida entre las dos tiras',600)
        pie('Revisar ambos extremos de la ventana')
    elif n==30:
        tabla(d,[['Guía','Texto común','Letra grande'],['Abertura 1 cm','5 de 5','2 de 5'],['Abertura 1,5 cm','5 de 5','5 de 5']],alto=56)
        etiqueta(d,360,'Líneas completas y sin invadir la fila vecina',617)
        pie('Resultados simulados · cinco intentos por caso')
    else:
        raise ValueError(f'Esquema de tecnología de quinto desconocido {codigo}')
    return d.out()
