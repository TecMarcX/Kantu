"""Construcciones y representaciones geométricas para primero de secundaria."""
from math import sqrt as raiz, cos, sin, radians as radianes, atan2 as angulo, degrees as grados
from figures import SVG, ink as tinta, blue as azul, mint as verde, white as blanco
from figures import gray as gris, violet as violeta, red as rojo
from geo_quinto import cielo, agua, lila, rosa, arena, linea, apunte, poligono, abanico, radial, recto, guiones
from tecnologia_quinto import texto
from espacio_sexto import arco

def rotulo(d,x,y,cadena,color=tinta,ancho=146,tamano=22):
    texto(d,x,y,cadena,ancho,color,tamano)

def punto(d,x,y,nombre,dx=0,dy=-10,color=tinta):
    d.dot(x,y,5,color)
    rotulo(d,x+dx,y+dy,nombre,color,80,20)

def croquis(d,titulo,datos,x=544,ancho=270):
    apunte(d,x,datos,ancho)
    d.cap(titulo)

def base_paralela(d,x,y,ancho,alto,desplazar=0):
    poligono(d,[(x,y),(x+ancho,y),(x+ancho+desplazar,y-alto),(x+desplazar,y-alto)])
    if desplazar:
        guiones(d,x+desplazar,y,x+desplazar,y-alto,rojo,3)
        recto(d,x+desplazar,y,12,-12)
    else:
        recto(d,x,y,12,-12)

def angulos(d,x,y,desde,hasta,valor,r=55):
    abanico(d,x,y,r,desde,hasta,arena)
    arco(d,x,y,r,desde,hasta,verde,3)
    p,q=radial(x,y,r+34,(desde+hasta)/2)
    rotulo(d,p,q+7,valor,verde)

def etiquetas(d,lista):
    for datos in lista:rotulo(d,*datos)

def prisma_recto(d,x,y,ancho,alto,fondo,abierto=False):
    a,b=fondo*.55,fondo*.37
    d.box(x,y-alto,ancho,alto,cielo,0,azul,2.5)
    poligono(d,[(x+ancho,y),(x+ancho+a,y-b),(x+ancho+a,y-alto-b),(x+ancho,y-alto)],lila,violeta,2.5)
    poligono(d,[(x,y-alto),(x+a,y-alto-b),(x+a+ancho,y-alto-b),(x+ancho,y-alto)],blanco if abierto else agua,verde,2.5)
    if abierto:
        d.line(x+a,y-alto-b,x+a,y-alto,verde,2)
        d.line(x+a,y-alto,x+a+ancho,y-alto,verde,2)
    guiones(d,x+a,y-b,x+a+ancho,y-b,gris,2)
    guiones(d,x+a,y-b,x+a,y-b-alto,gris,2)
    guiones(d,x+a,y-b,x,y,gris,2)

def plano(d,rotulos=True):
    def situar(x,y):
        return (219+27*x,130-27*y)
    for x in range(-6,7):d.line(*situar(x,-4),*situar(x,4),linea,1.3)
    for y in range(-4,5):d.line(*situar(-6,y),*situar(6,y),linea,1.3)
    d.arrow(49,130,389,130,tinta,2.5)
    d.arrow(219,239,219,21,tinta,2.5)
    for x in (-6,-4,-2,0,2,4,6):
        rotulo(d,219+27*x+(9 if x==0 else 0),148,x,gris,34,16)
    for y in ((-3,-1,1,3) if rotulos else ()):
        rotulo(d,204,136-27*y,y,gris,28,16)
    etiquetas(d,[(397,121,'x'),(241,33,'y')])
    return situar

def par_cartesiano(d,forma,nueva,titulo,notas,eje=None):
    situar=plano(d,'Ampliación' not in titulo)
    if eje is not None:
        d.line(*situar(eje,-4),*situar(eje,4),rojo,3)
    for grupo,borde,fondo in [(nueva,verde,agua),(forma,azul,cielo)]:
        puntos=[situar(*p) for p in grupo]
        poligono(d,puntos,fondo,borde,2.8)
        for x,y in puntos:d.dot(x,y,4,borde)
    if 'Ampliación' in titulo:
        d.line(219,233,219,33,gris,1.8)
        d.line(123,130,315,130,gris,1.8)
        for nivel in (-3,-1,1,3):
            rotulo(d,40,135-27*nivel,nivel,tinta,28,16)
    croquis(d,titulo,notas,546,257)

def geo7(codigo):
    n=int(codigo)
    d=SVG((n+1)%5)
    d.box(18,12,684,239,blanco,19)
    trazo=d.line
    if n==1:
        for y,nombre in [(68,'r'),(194,'s')]:
            trazo(49,y,381,y,azul,4)
            recto(d,176,y,17,-17)
            rotulo(d,62,y-11,nombre,azul)
        trazo(176,29,176,231,verde,4)
        rotulo(d,153,45,'t',verde)
        rotulo(d,223,140,'6 m')
        croquis(d,'Dos perpendiculares a una misma recta',['r y s en un plano','t cruza ambas','Dos marcas de 90°'])
    elif n==2:
        x,y=218,131
        angulos(d,x,y,0,63,'63°',43)
        angulos(d,x,y,180,243,'a',43)
        rotulo(d,187,66,'b',violeta)
        trazo(55,y,382,y,azul,4)
        trazo(*radial(x,y,113,63),*radial(x,y,113,243),violeta,4)
        punto(d,x,y,'O',-21,-11)
        croquis(d,'Ángulos que comparten un vértice',['Dos rectas secantes','a está frente a 63°','b es adyacente'])
    elif n==3:
        for y,nombre in [(79,'r'),(184,'s')]:
            x=220+(132-y)/raiz(3)
            angulos(d,x,y,0,60,'60°' if y==79 else 'a',32)
            trazo(46,y,387,y,azul,4)
            rotulo(d,60,y-8,nombre,azul)
        trazo(*radial(220,132,122,60),*radial(220,132,122,240),violeta,4)
        rotulo(d,152,165,'b',violeta)
        croquis(d,'Una transversal corta dos paralelas',['r es paralela a s','Misma inclinación','Compara a y b'])
    elif n==4:
        for x in [134,272]:
            for y in [37,221]:
                medio=grados(angulo(129-y,203-x))
                arco(d,x,129,115,round(medio)-13,round(medio)+13,azul,3)
            trazo(x,129,203,37,violeta,2)
        trazo(105,129,299,129,tinta,3)
        trazo(203,24,203,236,verde,3)
        recto(d,203,129,13,13)
        for p in [(134,129,'A',-17,25),(272,129,'B',18,25),(203,37,'P',31,6),(203,221,'Q',30,6),(203,129,'M',-18,26)]:
            punto(d,*p)
        croquis(d,'Mediatriz de un segmento de 6 cm',['AB = 6 cm','Dos centros, A y B','Radio común de 5 cm'],514,320)
    elif n==5:
        trazo(44,191,382,191,azul,4)
        arco(d,209,71,150,-141,-39,verde,3)
        for x in (119,299):trazo(209,71,x,191,violeta,2.5)
        guiones(d,209,71,209,191,rojo,3)
        recto(d,209,191,13,-13)
        for p in [(209,71,'P',0,-15),(119,191,'A',-26,24),(299,191,'B',26,24),(209,191,'M',14,23)]:punto(d,*p)
        croquis(d,'Desde un punto exterior hasta la recta',['PA = PB = 5 cm','AB = 6 cm','PM = 4 cm'])
    elif n==6:
        trazo(107,209,332,209,azul,4)
        trazo(107,209,107,28,azul,4)
        arco(d,107,209,120,0,90,gris,2)
        arco(d,227,209,120,74,106,violeta,3)
        arco(d,107,89,120,-16,16,violeta,3)
        trazo(107,209,270,46,verde,4)
        recto(d,107,209,17,-17)
        for p in [(107,209,'O',-16,23),(227,209,'A',7,23),(107,89,'B',-19,5),(227,89,'P',25,21)]:punto(d,*p)
        croquis(d,'Una bisectriz construida con compás',['Ángulo AOB de 90°','OA = OB = 4 cm','AP = BP = 4 cm'])
    elif n==7:
        poligono(d,[(82,207),(208,39),(334,207)])
        trazo(208,39,208,207,verde,3)
        recto(d,208,207,14,-14)
        etiquetas(d,[(115,115,'5 cm'),(304,115,'5 cm'),(208,232,'6 cm'),(247,158,'4 cm',verde)])
        punto(d,208,39,'C',24,1)
        punto(d,208,207,'M',-17,-10)
        croquis(d,'Una altura en el eje de simetría',['Dos lados iguales','CM es perpendicular','M divide la base'])
    elif n==8:
        poligono(d,[(85,132),(213,36),(341,132),(213,228)],lila,violeta)
        trazo(85,132,341,132,azul,3)
        trazo(213,36,213,228,verde,3)
        recto(d,213,132,15,-15)
        rotulo(d,307,71,'5 cm',violeta)
        croquis(d,'Un rombo y sus cuatro triángulos',['Diagonal azul de 8 cm','Diagonal verde de 6 cm','Cuatro lados de 5 cm'],519,325)
    elif n==9:
        vertices=[(73,130),(304,67),(367,130),(136,193)]
        poligono(d,vertices)
        trazo(*vertices[0],*vertices[2],verde,3)
        trazo(*vertices[1],*vertices[3],violeta,3)
        for (x,y),nombre,a,b in zip(vertices,'ABCD',[-20,0,19,0],[6,-12,6,23]):punto(d,x,y,nombre,a,b)
        punto(d,220,130,'M',-14,-9)
        croquis(d,'Las diagonales de un paralelogramo',['AC = 14 cm','BD = 10 cm','Cruce en M'],554,240)
    elif n==10:
        poligono(d,[(40,196),(133,72),(319,72),(412,196)])
        for x in [133,319]:
            guiones(d,x,196,x,72,verde,3)
            recto(d,x,196,12,-12)
        etiquetas(d,[(226,57,'6 m'),(226,224,'12 m'),(188,142,'4 m',verde),(55,123,'5 m'),(396,123,'5 m')])
        croquis(d,'Un trapecio en tres piezas',['Dos bases paralelas','Dos lados iguales','Altura de 4 m'],554,235)
    elif n==11:
        base_paralela(d,59,186,216,108)
        base_paralela(d,356,186,216,108,81)
        etiquetas(d,[(168,54,'A · Rectángulo'),(506,54,'B · Paralelogramo'),(168,219,'8 cm'),(463,219,'8 cm'),(93,143,'4 cm'),(479,143,'4 cm',rojo),(364,119,'5 cm')])
        d.cap('Igual base y altura · ¿igual contorno?')
    elif n==12:
        d.box(47,37,288,192,cielo,0,azul,3)
        d.box(119,109,144,48,blanco,0,violeta,3)
        etiquetas(d,[(191,71,'12 m',azul),(363,140,'8 m',azul),(191,139,'6 m',violeta),(295,141,'2 m',violeta)])
        croquis(d,'Patio con un jardín interior',['Borde exterior','Borde del jardín','Zona azul pavimentada'],534,288)
    elif n==13:
        poligono(d,[(66,201),(66,45),(222,45),(326,123),(326,201)])
        guiones(d,222,45,326,45)
        guiones(d,326,45,326,123)
        etiquetas(d,[(196,229,'10 m'),(41,134,'6 m'),(277,36,'4 m',gris),(365,90,'3 m',gris),(255,114,'5 m',azul)])
        croquis(d,'Un terreno con una esquina recortada',['Rectángulo de 10 × 6 m','Recorte de 4 × 3 m','Nuevo lado de 5 m'],544,283)
    elif n==14:
        d.box(61,33,288,192,agua,0,verde,3)
        d.box(181,34,48,190,arena,0)
        d.box(62,105,286,48,arena,0)
        d.box(181,105,48,48,rosa,0,rojo,2)
        etiquetas(d,[(111,78,'12 m'),(107,199,'8 m')])
        croquis(d,'Dos caminos perpendiculares en un jardín',['Terreno de 12 × 8 m','Caminos de 2 m de ancho','Un cruce compartido'],529,301)
    elif n==15:
        x,y=210,132
        d.dot(x,y,90,cielo,azul,3)
        trazo(55,42,367,42,violeta,3)
        trazo(55,186,367,186,verde,3)
        trazo(x,y,x,42,gris,2)
        trazo(x,y,x,186,gris,2)
        recto(d,x,42,13,13)
        recto(d,x,186,13,-13)
        for p in [(210,132,'O',-20,5),(210,42,'T',20,-9),(138,186,'A',-20,18),(282,186,'B',20,18),(210,186,'M',-17,-10)]:punto(d,*p)
        croquis(d,'Una recta toca el borde y otra lo atraviesa',['Radio de 5 cm','OM = 3 cm','Cuerda AB = 8 cm'])
    elif n==16:
        for x,r,c,f in [(151,96,azul,cielo),(295,48,verde,agua)]:d.dot(x,128,r,f,c,3)
        trazo(151,128,295,128,tinta,3)
        guiones(d,247,120,247,86,tinta,2)
        for p in [(151,128,'A',0,24),(247,128,'T',0,-51),(295,128,'B',0,24)]:punto(d,*p)
        croquis(d,'Dos discos se tocan por fuera',['Radio grande de 6 cm','Radio pequeño de 3 cm','Centros A y B'],521,300)
    elif n==17:
        abanico(d,217,198,145,0,180,arena)
        arco(d,217,198,145,0,180,verde,4)
        trazo(72,198,362,198,azul,4)
        punto(d,217,198,'O',0,-11)
        punto(d,72,198,'A',-9,24)
        punto(d,362,198,'B',9,24)
        rotulo(d,217,232,'20 m',azul)
        croquis(d,'El arco y el diámetro del semicírculo',['Radio de 10 m','Curva verde','Base recta azul'])
    elif n==18:
        d.box(42,56,216,144,cielo,0,azul,3)
        abanico(d,258,128,72,-90,90,agua)
        arco(d,258,128,72,-90,90,verde,3)
        trazo(258,56,258,200,blanco,4)
        guiones(d,258,56,258,200,rojo,3)
        etiquetas(d,[(147,42,'12 m'),(84,141,'8 m'),(287,136,'4 m',verde)])
        croquis(d,'Una sala con un extremo semicircular',['Rectángulo de 12 × 8 m','Diámetro compartido','Solo una semicircunferencia'],518,326)
    elif n==19:
        for x,base,altura in [(56,84,63),(333,252,189)]:
            poligono(d,[(x,218),(x,218-altura),(x+base,218)],arena,gris,3)
            trazo(x,218,x,218-altura,azul,6)
            recto(d,x,218,11,-11)
        etiquetas(d,[(98,241,'4 m'),(459,241,'12 m'),(108,163,'3 m',azul),(299,129,'?',azul),(556,76,'Mismo momento',verde,215)])
        d.cap('Sombras a la misma hora en terreno horizontal')
    elif n==20:
        for x,y,a,h,nombre,medidas in [(59,83,176,110,'A','8 × 5 cm'),(355,50,264,176,'B','12 × 8 cm')]:
            d.box(x,y,a,h,cielo,0,azul,3)
            rotulo(d,x+a/2,y+h/2-8,nombre,azul)
            rotulo(d,x+a/2,y+h/2+26,medidas)
        d.cap('¿La segunda tarjeta conserva la forma?')
    elif n==21:
        for x,y,c,f,factor in [(69,98,azul,cielo,1),(362,46,verde,agua,1.5)]:
            for i in range(6):
                for j in range(4):
                    u=30*factor
                    d.box(x+i*u,y+j*u,u,u,f,0,c,1.6)
        etiquetas(d,[(159,73,'6 × 4 cm',azul),(489,38,'9 × 6 cm',verde)])
        d.cap('Mismas divisiones con distinto tamaño de celda')
    elif n==22:
        techo=[(221+135*cos(radianes(a)),79-54*sin(radianes(a))) for a in (90,18,-54,-126,-198)]
        piso=[(x,y+105) for x,y in techo]
        for i in (1,2,3):
            j=(i+1)%5
            poligono(d,[piso[i],piso[j],techo[j],techo[i]],[agua,cielo,lila][i-1],azul,2.6)
        for i in (4,0):guiones(d,*piso[i],*piso[(i+1)%5])
        guiones(d,*piso[0],*techo[0])
        poligono(d,techo,arena,verde)
        for x,y in techo+piso:d.dot(x,y,4,tinta)
        croquis(d,'Un prisma de base pentagonal',['Dos bases iguales','Una arista lateral','por vértice de la base'])
    elif n==23:
        for i,(a,b) in enumerate([(0,3),(3,4),(7,5)]):
            d.box(68+15*a,78,b*15,105,[cielo,lila,cielo][i],0,azul,2)
            rotulo(d,68+15*(a+b/2),139,b,azul,40)
        for y,v in [(78,-45),(183,45)]:
            poligono(d,[(113,y),(173,y),(113,y+v)],agua,verde,2)
            recto(d,113,y,9,9 if v>0 else -9)
        rotulo(d,276,140,'7',azul,38)
        croquis(d,'Desarrollo de un prisma triangular',['Medidas en cm','Bases de lados 3, 4 y 5','Largo del prisma de 7 cm'],476,355)
    elif n==24:
        prisma_recto(d,77,206,216,81,135,True)
        etiquetas(d,[(179,232,'8 dm'),(47,173,'3 dm',tinta,51,19),(337,64,'5 dm')])
        croquis(d,'Caja abierta · cinco caras de material',['Base de 8 × 5 dm','Altura de 3 dm','Sin tapa'],550,244)
    elif n==25:
        a,b,c=(63,213),(261,213),(162,81)
        m,v,w=(197,164),(395,164),(296,32)
        poligono(d,[a,m,w,c],cielo,azul,2)
        poligono(d,[c,w,v,b],lila,violeta,3)
        poligono(d,[a,c,b],agua,verde)
        guiones(d,*m,*v)
        guiones(d,*a,*m)
        guiones(d,*w,*m)
        guiones(d,*c,162,213,rojo,3)
        recto(d,162,213,14,-14)
        etiquetas(d,[(163,238,'6 m'),(122,175,'4 m',rojo),(242,42,'9 m',azul)])
        croquis(d,'Una carpa con sección triangular constante',['Frente triangular','Largo de 9 m','Altura del frente de 4 m'],558,247)
    elif n==26:
        for x,y,a,h,f,nombre in [(48,188,8,2,3,'A · 8 × 3 × 2 cm'),(435,188,4,3,4,'B · 4 × 4 × 3 cm')]:
            prisma_recto(d,x,y,a*30,h*30,f*30)
            rotulo(d,x+150 if x<100 else x+97,221,nombre,tinta,278)
        d.cap('Dos cajas cerradas con igual volumen')
    elif n==27:
        prisma_recto(d,64,211,200,120,160,True)
        d.box(65,121,197,88,agua,0)
        trazo(64,121,264,121,verde,3)
        etiquetas(d,[(166,237,'50 cm'),(174,168,'30 cm de alto'),(390,67,'40 cm')])
        croquis(d,'Nivel de agua en un depósito rectangular',['Medidas interiores','Agua a 3/4 de altura','Botellas de 1,5 L'],548,268)
    elif n==28:
        for x,nombre,matriz in [(111,'A',[[1,2],[2,1]]),(433,'B',[[2,2],[2,2]])]:
            for j,fila in enumerate(matriz):
                for i,h in enumerate(fila):
                    d.box(x+72*i,48+72*j,72,72,cielo if h==1 else agua,0,azul,2)
                    rotulo(d,x+36+72*i,93+72*j,h,tinta,45,27)
            rotulo(d,x+72,37,nombre,azul)
            d.arrow(x-29,212,x-29,145,verde,4)
            rotulo(d,x+72,224,'Frente',verde)
        d.cap('Vista superior · números de cubos por pila')
    elif n==29:
        situar=plano(d)
        a,b,c=situar(-4,2),situar(-4,-2),situar(3,-2)
        d.arrow(*a,*b,azul,4)
        d.arrow(*b,*c,verde,4)
        punto(d,*a,'P',0,-12)
        punto(d,*b,'Q',-17,10)
        punto(d,*c,'R',12,22)
        croquis(d,'Una ruta que cruza los dos ejes',['P = (−4, 2)','Q = (−4, −2)','R = (3, −2)'],553,242)
    elif n==30:
        situar=plano(d)
        puntos=[situar(*p) for p in [(-3,-2),(2,-2),(4,1),(-1,1)]]
        for i in (0,1):trazo(*puntos[i],*puntos[i+1],azul,4)
        for i in (0,2):guiones(d,*puntos[i],*puntos[3],verde,3)
        for (x,y),nombre,dx,dy in zip(puntos,'ABC?',[-12,13,14,-14],[21,19,-10,-11]):punto(d,x,y,nombre,dx,dy)
        croquis(d,'Completar un paralelogramo en orden ABCD',['A = (−3, −2)','B = (2, −2)','C = (4, 1)'],551,235)
    elif n==31:
        par_cartesiano(d,[(-4,0),(-2,0),(-3,3)],[(4,0),(2,0),(3,3)],'Reflexión respecto del eje vertical',['Azul · original','Verde · imagen','Eje rojo · x = 0'],0)
    elif n==32:
        par_cartesiano(d,[(-3,0),(-1,-2),(-1,1)],[(5,0),(3,-2),(3,1)],'Un espejo desplazado del origen',['Azul · original','Verde · imagen','Eje rojo · x = 1'],1)
    elif n==33:
        par_cartesiano(d,[(3,1),(2,3),(1,1)],[(1,-3),(3,-2),(1,-1)],'Giro de 90° en sentido horario',['Centro en (0, 0)','Azul · inicio','Verde · final'])
    elif n==34:
        par_cartesiano(d,[(-5,-2),(-2,-2),(-5,0)],[(1,1),(4,1),(1,3)],'Una traslación entre cuadrantes',['Azul · posición inicial','Verde · posición final','Mismo desplazamiento'])
    elif n==35:
        par_cartesiano(d,[(-2,2),(2,2),(0,-2)],[(-3,3),(3,3),(0,-3)],'Ampliación con centro en el origen',['Azul · figura inicial','Verde · ampliación','Factor de 3/2'])
    elif n==36:
        puntos=[(55,206),(55,94),(223,94),(223,38)]
        for i,(a,b) in enumerate(zip(puntos,puntos[1:])):d.arrow(*a,*b,[azul,violeta,verde][i],4)
        for i,(x,y) in enumerate(puntos):punto(d,x,y,'ABCD'[i],16 if i in (0,3) else 0,6 if i in (0,3) else -12 if i==1 else 25)
        etiquetas(d,[(96,164,'2 cm'),(142,83,'3 cm'),(272,75,'1 cm')])
        croquis(d,'De A a D por tres tramos',['Escala 1 : 25 000','1 cm del plano','equivale a 250 m'],505,298)
    elif n==37:
        base_paralela(d,55,191,280,140)
        etiquetas(d,[(195,40,'8 cm'),(373,131,'4 cm'),(195,229,'60 m en el terreno',verde,266)])
        croquis(d,'Hallar la escala a partir de una medida',['Plano rectangular','Lado largo de 8 cm','Largo real de 60 m'],552,254)
    elif n==38:
        for y,longitud,etiqueta,color in [(79,155,'Original · 6 cm',azul),(190,310,'Copia · 12 cm',verde)]:
            trazo(50,y,50+longitud,y,color,5)
            for x in (50,50+longitud):trazo(x,y-11,x,y+11,color,3)
            rotulo(d,50+longitud/2,y-24,etiqueta,color,237)
        croquis(d,'Dos impresiones del mismo recorrido',['Original 1 : 2000','La copia duplica','todas las longitudes'])
    elif n==39:
        for i in range(4):d.box(53+88*i,173,88,25,azul if i%2==0 else blanco,0,azul,2)
        for i,v in enumerate(['0','250','500','750','1000']):
            rotulo(d,53+88*i,224,v,tinta,57,18)
        trazo(53,74,625,74,verde,5)
        for i in range(7):trazo(53+88*i,62,53+88*i,86,verde,3)
        trazo(625,62,625,86,verde,3)
        rotulo(d,339,49,'Recorrido completo',verde,378)
        rotulo(d,241,152,'Escala gráfica en metros',azul,352)
        rotulo(d,551,192,'6 tramos y medio',verde,227)
        d.cap('Una barra que conserva la proporción')
    elif n==40:
        d.box(54,37,256,192,agua,0,verde,3)
        for i in range(1,8):trazo(54+i*32,37,54+i*32,229,blanco,1.2)
        for i in range(1,6):trazo(54,37+i*32,310,37+i*32,blanco,1.2)
        rotulo(d,350,135,'6 cm')
        d.box(142,125,80,33,blanco,5)
        rotulo(d,182,150,'8 cm',tinta,108)
        croquis(d,'Escala lineal y área de una parcela',['Escala 1 : 500','8 cm por 6 cm','Cuadrícula de 1 cm'],548,253)
    elif n==41:
        for j,(x,y,a,c) in enumerate([(55,80,180,azul),(55,194,600,verde)]):
            trazo(x,y,x+a,y,c,6)
            for i in range(a//60+1):trazo(x+i*60,y-13,x+i*60,y+13,c,3)
        etiquetas(d,[(150,48,'24 pasos',azul,174),(150,117,'18 m',azul),(364,167,'80 pasos',verde,181),(499,82,'Cada tramo tiene 8 pasos',gris,339)])
        d.cap('Estimar una distancia con pasos calibrados')
    elif n==42:
        d.box(59,43,318,159,cielo,1,azul,4)
        trazo(59,149,377,149,rojo,3)
        trazo(203,137,228,161,rojo,5)
        trazo(203,161,228,137,rojo,5)
        punto(d,59,149,'A',-16,6)
        punto(d,377,149,'B',16,6)
        etiquetas(d,[(218,34,'6 cm'),(112,102,'2 cm'),(111,185,'1 cm'),(218,228,'6 cm')])
        croquis(d,'Dos desvíos entre A y B',['Escala 1 : 10 000','Tramo rojo cerrado','Lados opuestos iguales'],547,261)
    else:
        raise ValueError('No se reconoce el dibujo solicitado')
    return d.out()
