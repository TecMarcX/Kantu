"""Treinta y tres problemas originales de geometría, medición y ubicación para quinto."""
from math import cos, sin, radians as radianes, hypot as distancia
from figures import SVG, ink as tinta, gray as gris, blue as azul, mint as verde, red as rojo, violet as violeta, white as blanco, orange as naranja, gold as oro

cielo,agua,arena,rosa,lila,linea='#d4ebff','#9ceada','#ffdfa0','#ffd9d0','#e6dcff','#acbfd2'

def poligono(d,puntos,color=cielo,borde=azul,grosor=3):
    d.path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in puntos)+' Z',color,borde,grosor)

def guiones(d,x,y,u,v,color=gris,grosor=2):
    tramos=max(2,int(distancia(u-x,v-y)/10))
    for k in range(tramos):
        a=k/tramos
        b=(k+.48)/tramos
        d.line(x+(u-x)*a,y+(v-y)*a,x+(u-x)*b,y+(v-y)*b,color,grosor)

def recto(d,x,y,ancho=16,alto=16):
    d.path(f'M{x+ancho} {y} v{alto} h{-ancho}','none',tinta,3)

def radial(x,y,r,a):
    return x+r*cos(radianes(a)),y-r*sin(radianes(a))

def abanico(d,x,y,r,desde,hasta,color):
    poligono(d,[(x,y)]+[radial(x,y,r,a) for a in range(desde,hasta+1)],color,'none',0)

def medir(d,desde,hasta):
    x,y=248,222
    abanico(d,x,y,192,0,180,'#eff6fc')
    abanico(d,x,y,106,desde,hasta,arena)
    for a in range(0,181,5):
        d.line(*radial(x,y,192,a),*radial(x,y,173 if not a%10 else 181,a),gris,2)
        if (a%30==0 and abs(a-hasta)!=10) or a in [desde,hasta]:
            u,v=radial(x,y,153,a)
            d.text(u,v+(4 if a%180 else -4),a,20,azul)
    d.line(46,y,450,y,gris,2)
    for a,c in ((desde,verde),(hasta,rojo)):
        d.line(x,y,*radial(x,y,128,a),c,5)
        d.line(*radial(x,y,172,a),*radial(x,y,206,a),c,4)
    d.dot(x,y,7,tinta)
    for i,(v,c) in enumerate(((f'Inicio {desde}°',verde),(f'Fin {hasta}°',rojo))):
        d.text(568,90+i*58,v,29,c,True,210)
    d.text(568,209,'Escala de la derecha',19,gris,True,220)

def prisma(d,base,alto):
    tapa=[(x,y-alto) for x,y in base]
    for k,a in enumerate(base):
        b=base[(k+1)%len(base)]
        if b[0]<a[0]:
            poligono(d,[a,b,(b[0],b[1]-alto),(a[0],a[1]-alto)],cielo if k%2 else lila,azul)
    poligono(d,tapa,agua,verde)
    for k,a in enumerate(base):
        b=base[(k+1)%len(base)]
        if b[0]>a[0]:guiones(d,*a,*b)
        if k==0:guiones(d,*a,*tapa[k])
        else:d.line(*a,*tapa[k],azul,3)
    for x,y in base+tapa:d.dot(x,y,5,tinta)

def trama(d,x,y,columnas,filas,paso,relleno=False,marcas=False):
    for i in range(columnas+1):
        d.line(x+i*paso,y,x+i*paso,y+filas*paso,linea,1.4)
    for j in range(filas+1):
        d.line(x,y+j*paso,x+columnas*paso,y+j*paso,linea,1.4)
    if relleno:
        for i in range(columnas):
            for j in range(filas):
                d.box(x+i*paso,y+j*paso,paso,paso,relleno,0,tinta,1.5)
    if marcas:
        d.line(x,y,x,y+paso*filas,tinta,3)
        d.line(x,y+paso*filas,x+paso*columnas,y+paso*filas,tinta,3)
        for i in range(columnas+1):d.text(x+i*paso,y+paso*filas+23,i,19)
        for j in range(1,filas+1):d.text(x-19,y+(filas-j)*paso+6,j,19)
    return lambda a,b:(x+a*paso,y+(filas-b)*paso)

def ruta(d,ubicar,puntos,nombres):
    lista=[ubicar(*p) for p in puntos]
    for a,b in zip(lista,lista[1:]):d.arrow(*a,*b,verde,5)
    for j,(x,y) in enumerate(lista):
        d.dot(x,y,6,rojo if j==len(lista)-1 else azul)
        if nombres[j]:d.text(x-15 if nombres[j]=='M' else x+14,y-11,nombres[j],18,tinta)

def apunte(d,x,frases,ancho=250):
    for k,v in enumerate(frases):
        d.text(x,140+(k-(len(frases)-1)/2)*48,v,24,(azul,tinta,verde,violeta)[k%4],True,ancho)

def barra(d,x,y,ancho,rotulo,color):
    d.box(x,y,ancho,44,color,6)
    d.text(x+ancho/2,y+30,rotulo,23,tinta,True,ancho-12)

def recipiente(d,x,y,ancho,alto,fraccion,rotulo,rayas=0):
    d.box(x-ancho/2,y-alto,ancho,alto,'#edf5fb',4,gris,2)
    d.box(x-ancho/2+2,y-alto*fraccion,ancho-4,alto*fraccion-2,'#8edaf1',2)
    for j in range(1,rayas):
        dy=alto*j/rayas
        d.line(x-ancho/2,y-dy,x-ancho/2+(19 if j%2 else 32),y-dy,azul,2.3)
    d.text(x,y+32,rotulo,23,tinta,True,ancho+40)

def geo5(codigo):
    n=int(codigo)
    d=SVG((n+2)%5)
    d.box(19,12,682,239,blanco,21)
    texto,trazo,caja,pie=d.text,d.line,d.box,d.cap
    if n==1:
        caja(103,46,150,150,cielo,0,azul,3)
        recto(d,103,196,18,-18)
        poligono(d,[(350,188),(500,188),(590,68),(440,68)],agua,verde)
        for x,t in [(178,'A'),(470,'B')]:texto(x,231,t,25)
        pie('Cada lado de ambas figuras mide 5 cm')
    elif n==2:
        poligono(d,[(208,201),(488,201),(368,41),(208,41)],cielo)
        for x,y,a in [(208,201,-16),(208,41,16)]:recto(d,x,y,16,a)
        for x,y,t in [(288,32,'4 cm'),(348,232,'7 cm'),(157,131,'4 cm'),(493,127,'5 cm')]:texto(x,y,t,24)
        pie('Dos bases paralelas y dos ángulos rectos')
    elif n==3:
        caja(130,45,224,168,cielo,0,azul,3)
        poligono(d,[(130,45),(354,213),(130,213)],agua,azul)
        trazo(130,45,354,213,rojo,5)
        texto(242,34,'8 cm',23);texto(80,137,'6 cm',23)
        apunte(d,526,['Diagonal','10 cm','Dos piezas iguales'],270)
        pie('El corte aparece en las dos piezas')
    elif n in (4,5):
        medir(d,*((0,60) if n==4 else (30,110)))
        pie('Lee desde la base derecha' if n==4 else 'Resta las lecturas de una misma escala')
    elif n==6:
        for a,b,c in [(0,45,cielo),(45,75,agua),(75,90,arena)]:
            abanico(d,192,220,188,a,b,c)
            trazo(192,220,*radial(192,220,188,a),tinta,3)
            x,y=radial(192,220,145,(a+b)/2);texto(x,y+7,'?' if b==90 else f'{b-a}°',21)
        trazo(192,220,192,32,tinta,3);recto(d,192,220,16,-16)
        apunte(d,536,['Ángulo recto','45° + 30° + ?','Total de 90°'])
        pie('Tres aberturas sin superposición')
    elif n==7:
        prisma(d,[(197,155),(320,215),(70,215)],110)
        apunte(d,513,['Prisma triangular','2 bases iguales','3 caras laterales'],300)
        pie('Los guiones indican aristas ocultas')
    elif n==8:
        puntos=[(200+132*cos(radianes(a)),188+44*sin(radianes(a))) for a in [-90,-18,54,126,198]]
        prisma(d,puntos,113)
        apunte(d,512,['Bases pentagonales','5 lados por base','5 aristas de unión'],300)
        pie('Las dos bases coinciden en forma y tamaño')
    elif n==9:
        x=108;y=75
        for a,t in [(3,cielo),(4,agua),(5,lila)]:
            caja(x,y,a*18,108,t,0,azul,2)
            texto(x+9*a,139,a,25)
            x+=18*a
        for dy,yy in [(-54,75),(54,183)]:
            poligono(d,[(162,yy),(234,yy),(162,yy+dy)],arena,azul,2)
            recto(d,162,yy,10,10 if dy>0 else -10)
        apunte(d,506,['Anchos en cm','Altura de 6 cm','Dos bases de lados','3 cm, 4 cm y 5 cm'],290)
        pie('Plantilla de un prisma triangular recto')
    elif n==10:
        for j in range(5):caja(46+j*57,76,57,114,agua if j%2 else cielo,0,azul,2)
        for y in [133]:
            for j in range(5):texto(74.5+j*57,y+8,'2',23)
        apunte(d,526,['Anchos en cm','Cada cara mide','2 cm por 4 cm','Faltan las bases'],270)
        pie('Banda lateral para un prisma pentagonal')
    elif n==11:
        for x,y,a,b,c in [(2,2,4,3,arena),(2,0,4,2,cielo),(2,5,4,2,cielo),(0,2,2,3,agua),(6,2,2,3,agua)]:
            trama(d,81+x*29,29+y*29,a,b,29,c)
        apunte(d,504,['Caja sin tapa','Fondo de 4 por 3','Altura de 2','Cada celda vale 1'],283)
        pie('Cuenta el fondo y las cuatro paredes')
    elif n==12:
        for i,nombre in enumerate(['Sol','Luna','Mar','Paz']):
            x=194+i*139;trazo(x,64,x,226,linea,16);texto(x,46,nombre,23)
        for j,nombre in enumerate(['Flores','Pinos','Sauces']):
            y=75+j*67;trazo(178,y,631,y,linea,16);texto(94,y+7,nombre,23)
        ruta(d,lambda i,j:(194+i*139,75+j*67),[(0,2),(2,2),(2,0),(3,0)],['A','','','B'])
        pie('Calles verticales y avenidas horizontales')
    elif n==13:
        for j in range(3):trazo(82,52+76*j,638,52+76*j,linea,13)
        for i in range(5):trazo(84+138*i,43,84+138*i,214,linea,13)
        ruta(d,lambda i,j:(84+138*i,52+76*j),[(0,1),(1,1),(1,0),(3,0),(3,1),(4,1)],['A','','','','','B'])
        for a in (-1,1):trazo(270,128+a*15,308,128-a*15,rojo,7)
        texto(389,185,'Tramo cerrado',20,rojo)
        pie('Cada cuadra del croquis equivale a 150 m')
    elif n in (14,15,16,17,18,19,21):
        columnas,filas,paso=(10,5,37) if n==16 else ((6,6,32) if n==17 else (8,5,38))
        punto=trama(d,78,27,columnas,filas,paso,marcas=True)
        if n==14:
            ruta(d,punto,[(1,1),(5,1),(5,4),(7,4)],['A','B','C','D'])
            apunte(d,541,['Desde A','4 a la derecha','3 hacia arriba','2 a la derecha'])
            pie('Primero se lee el eje horizontal')
        elif n==15:
            ruta(d,punto,[(2,1),(6,1),(6,4),(4,4)],['?','','','M'])
            apunte(d,537,['Ruta de ida','4 a la derecha','3 hacia arriba','2 a la izquierda'])
            pie('Meta M en (4, 4) · recupera la partida')
        elif n in (16,17):
            inicial=[(1,1),(3,1),(3,4),(1,3)] if n==16 else [(1,3),(4,3),(4,5),(2,4)]
            reflejo=[(10-x,y) if n==16 else (x,6-y) for x,y in inicial]
            for puntos,c,b in [(inicial,arena,'#aa5b19'),(reflejo,agua,verde)]:
                poligono(d,[punto(*v) for v in puntos],c,b,3)
                for v in puntos:d.dot(*punto(*v),4,tinta)
            if n==16:
                trazo(*punto(5,0),*punto(5,5),violeta,4)
                guiones(d,*punto(3,4),*punto(7,4),tinta,2)
                texto(*[v+u for v,u in zip(punto(3,4),(-14,-5))],'P',20)
                apunte(d,568,['Eje vertical','en la marca 5','P está en (3, 4)'],218)
            else:
                trazo(*punto(0,3),*punto(6,3),violeta,4)
                apunte(d,475,['Eje horizontal en 3','Lado sobre el eje','Punto alto en (4, 5)'],360)
            pie('Puntos a la misma distancia del eje')
        elif n in (18,19,21):
            if n==18:
                menor=[(0,0),(3,0),(3,2),(0,2)];mayor=[(2*x,2*y) for x,y in menor]
                notas=['Desde (0, 0)','3 por 2','6 por 4'];titulo='Cada medida lateral se duplica'
            elif n==19:
                menor=[(1,1),(4,1),(4,3),(1,3)];mayor=[(1+2*(x-1),1+2*(y-1)) for x,y in menor]
                notas=['Desde (1, 1)','6 por 4','3 por 2'];titulo='Distancias a la mitad desde la esquina fija'
            else:
                menor=[(0,0),(2,0),(3,2),(1,2)];mayor=[(2*x,2*y) for x,y in menor]
                notas=['Vértice superior','(3, 2) pasa a (6, 4)','Desde el origen'];titulo='La inclinación también se conserva'
            for puntos,color in [(mayor,verde),(menor,'#b85317')]:
                poligono(d,[punto(*v) for v in puntos],'none',color,4)
                for v in puntos:d.dot(*punto(*v),5,color)
            apunte(d,536,notas,267)
            pie(titulo)
    elif n==20:
        for x,y,a,b,c,t in [(84,89,3,2,arena,'Modelo'),(365,57,6,3,cielo,'Propuesta')]:
            trama(d,x,y,a,b,43,c)
            texto(x+43*a/2,227,t,23)
        pie('¿Se duplicaron las dos medidas?')
    elif n==22:
        trazo(64,134,652,134,linea,13)
        for x,nombre,c in [(64,'A',verde),(414,'B',azul),(652,'C',rojo)]:d.dot(x,134,12,c);texto(x,187,nombre,25)
        texto(239,98,'1 km y 250 m',28);texto(533,98,'850 m',28)
        pie('Dos tramos para una sola distancia')
    elif n==23:
        for j,(largo,t,c) in enumerate([(135,'A · 135 cm',cielo),(140,'B · 1 m y 40 cm',agua),(148,'C · 148 cm',arena)]):barra(d,56,39+72*j,4*largo,t,c)
        pie('Las tres cintas parten de la misma línea')
    elif n==24:
        for j in range(4):barra(d,79+120*j,43,118,'200 m',agua if j%2 else cielo)
        barra(d,79,137,564,'Ruta medida · 940 m',arena)
        guiones(d,559,35,559,204,gris)
        texto(595,226,'¿Cuánto falta?',19,gris,True,169)
        pie('Cuatro tramos dan una primera estimación')
    elif n==25:
        caja(135,61,250,150,cielo,0,azul,3);caja(385,61,200,150,agua,0,verde,3)
        trazo(385,61,385,211,rojo,5)
        texto(260,49,'5 m',24);texto(485,49,'4 m',24);texto(89,140,'3 m',24)
        texto(260,145,'Huerto A',24);texto(485,145,'Huerto B',24)
        pie('La división interior mide 3 m')
    elif n==26:
        caja(84,55,280,160,agua,0,verde,4)
        texto(224,43,'7 m',23);texto(48,144,'4 m',21)
        for j in range(3):
            trazo(418,82+57*j,655,82+57*j,(azul,verde,violeta)[j],6)
            texto(537,70+57*j,f'Vuelta {j+1}',22)
        pie('Tres cintas recorren el mismo borde')
    elif n==27:
        for x,filas in [(85,[(0,2),(0,4),(0,4),(0,2)]),(429,[(0,4)]*3)]:
            for j,(a,b) in enumerate(filas):
                for i in range(a,b):
                    especial=(x==85 and j==3) or (x==429 and j==0 and i>=2)
                    caja(x+i*42,37+j*42,42,42,arena if especial else cielo,0,azul,2)
        d.arrow(285,124,380,124,verde,6)
        texto(168,234,'Antes',22);texto(513,234,'Después',22)
        pie('Dos piezas cambian de lugar sin perder área')
    elif n==28:
        poligono(d,[(122,203),(482,203),(362,83),(242,83)],agua,verde)
        trama(d,122,83,6,2,60)
        for x,y in [(152,173),(212,113),(392,113),(452,173)]:
            d.dot(x,y,4,verde)
        apunte(d,586,['Cada par','de mitades','forma uno'],165)
        pie('Una celda cuadrada es la unidad de área')
    elif n==29:
        trama(d,53,28,7,5,40,arena)
        trama(d,93,68,5,3,40,blanco)
        apunte(d,520,['Marco exterior','7 por 5','Hueco interior','5 por 3'],280)
        pie('Se cuentan solo las celdas del marco')
    elif n==30:
        for j,(cantidad,rotulo) in enumerate([(1.05,'1,05 L'),(1.5,'1,50 L'),(1.25,'1,25 L')]):
            recipiente(d,138+222*j,199,133,166,cantidad/2,rotulo,0)
        pie('Recipientes iguales con capacidad de 2 L')
    elif n==31:
        for j,(cantidad,rotulo) in enumerate([(3.5,'3,50 L'),(1.75,'1,75 L'),(0.5,'0,50 L')]):
            x=138+222*j
            recipiente(d,x,192,125,130,cantidad/4,rotulo,8)
            texto(x,46,['Inicio','Retiro 1','Retiro 2'][j],22)
        pie('Resta ambos retiros a la cantidad inicial')
    elif n==32:
        for j,(cantidad,rotulo) in enumerate([(1.2,'1,2 L'),(1.2,'1,2 L'),(.6,'0,6 L')]):
            recipiente(d,91+128*j,193,85,142,cantidad/1.5,rotulo,5)
        d.arrow(414,139,474,139,verde,6);recipiente(d,582,193,152,167,3/3.5,'Meta de 3 L',7)
        pie('Reunir tres cantidades de agua')
    elif n==33:
        for j,(contenido,rotulo) in enumerate([(3.25,'3,25 L'),(3.5,'3,50 L')]):
            recipiente(d,127+203*j,194,135,166,contenido/4,rotulo,8)
        apunte(d,551,['Capacidad','4 L cada uno','¿Cuánto falta?'],228)
        pie('Contenido actual y espacio disponible')
    else:raise ValueError(f'Figura de quinto no definida {codigo}')
    return d.out()
