"""Construcciones, medidas, vistas y planos propios para sexto de primaria."""
from math import tan,radians as radianes
from figures import SVG,ink as tinta,gray as gris,white as blanco,blue as azul,mint as verde,red as rojo,violet as violeta,gold as oro
from geo_quinto import cielo,agua,arena,rosa,lila,linea,poligono,guiones,recto,radial,abanico,trama,ruta,apunte
from tecnologia_quinto import texto,tabla

def marca(d,x,y,v,color=tinta,tamano=23):
    texto(d,x,y,v,137,color,tamano)

def altura(d,x,y,alto):
    guiones(d,x,y,x,y-alto,rojo,3)
    recto(d,x,y,13,-13)

def arco(d,x,y,r,desde,hasta,color=verde,grosor=3):
    d.path('M'+' L'.join('%.2f %.2f'%radial(x,y,r,a) for a in range(desde,hasta+1)),'none',color,grosor)

def vaso(d,x,y,r,h):
    d.box(x-r,y,2*r,h,cielo,0)
    d.oval(x,y+h,r,r*.28,cielo)
    d.line(x-r,y,x-r,y+h,azul,3);d.line(x+r,y,x+r,y+h,azul,3)
    d.path(f'M{x-r} {y+h} A{r} {r*.28} 0 0 0 {x+r} {y+h}','none',azul,3)
    d.oval(x,y,r,r*.28,azul);d.oval(x,y,r-2,r*.28-2,agua)

def cubo(d,x,y,u):
    a,b=.52*u,.38*u
    d.box(x,y,u,u,cielo,0,azul,2)
    poligono(d,[(x,y),(x+a,y-b),(x+u+a,y-b),(x+u,y)],agua,verde,2)
    poligono(d,[(x+u,y),(x+u+a,y-b),(x+u+a,y+u-b),(x+u,y+u)],lila,violeta,2)

def torres(d,columnas,x=61,y=216,u=46):
    for j,fila in enumerate(columnas):
        a=(len(columnas)-1-j)*.52*u
        b=(len(columnas)-1-j)*.38*u
        for i,cantidad in enumerate(fila):
            for k in range(cantidad):cubo(d,x+a+i*u,y-b-(k+1)*u,u)

def norte(d,x,y,derecha=False):
    if derecha:
        d.arrow(x-48,y,x+42,y,azul,5)
        marca(d,x+66,y+9,'N',azul,26)
    else:
        d.arrow(x,y+49,x,y-28,azul,5)
        marca(d,x,y-39,'N',azul,26)

def mapa(d,puntos,letras,cadena,nombre):
    ubicar=trama(d,66,36,7,4,45)
    norte(d,618,111)
    ruta(d,ubicar,puntos,letras)
    texto(d,493,101,cadena[0],149,azul,24);texto(d,493,144,cadena[1],149,verde,24)
    d.cap(nombre)

def cartesiano(d,origen,figura,nueva,frases,titulo):
    ubicar=trama(d,85,30,8,6,31,False,True)
    for grupo,c,f in [(figura,azul,cielo),(nueva,verde,agua)]:
        puntos=[ubicar(*v) for v in grupo]
        if len(grupo)>2:poligono(d,puntos,f,c,2.5)
        for x,y in puntos:d.dot(x,y,5,c)
    if origen:
        for p in [figura[0],nueva[0]]:
            guiones(d,*ubicar(*origen),*ubicar(*p),gris,2)
        a,b=ubicar(*origen);d.dot(a,b,6,rojo)
    apunte(d,511,frases,318)
    d.cap(titulo)

def geo6(codigo):
    n=int(codigo)
    d=SVG(n%5);d.box(19,12,682,239,blanco,20)
    caja,pie,trazo=d.box,d.cap,d.line
    if n==1:
        poligono(d,[(119,205),(119,49),(327,205)])
        recto(d,119,205,21,-21)
        marca(d,77,135,'3 cm');marca(d,219,239,'4 cm');marca(d,268,108,'5 cm')
        apunte(d,514,['Tres medidas','Una esquina recta'])
        pie('Clasificar por lados y por ángulos')
    elif n==2:
        for j,(x,a,t,c) in enumerate([(103,220,'4 cm',verde),(323,165,'3 cm',azul),(103,440,'8 cm',violeta)]):
            y=82 if j<2 else 180
            caja(x,y,a,18,c,8)
            marca(d,x+a/2,y-12,t,c)
        guiones(d,488,103,488,175);guiones(d,543,103,543,175)
        trazo(488,138,543,138,rojo,3)
        marca(d,568,74,'¿Alcanza?',rojo)
        pie('Comprueba si las tres tiras pueden cerrar')
    elif n==3:
        for x,ang in [(122,53),(362,127)]:arco(d,x,211,200,ang-12,ang+12,verde)
        poligono(d,[(122,211),(242,51),(362,211)])
        for x,y in [(122,211),(242,51),(362,211)]:d.dot(x,y,6,tinta)
        marca(d,242,239,'6 cm');marca(d,129,128,'5 cm');marca(d,352,128,'5 cm')
        apunte(d,530,['Apertura fija','Dos arcos','Un cruce arriba'])
        pie('La punta se ubica con dos distancias iguales')
    elif n==4:
        h=178
        a=334-h/tan(radianes(50));b=334+h/tan(radianes(60))
        poligono(d,[(a,212),(334,212-h),(b,212)])
        for x,y,ini,fin in [(a,212,0,50),(b,212,120,180),(334,34,230,300)]:
            arco(d,x,y,33,ini,fin,verde)
        marca(d,a+60,196,'50°');marca(d,b-52,196,'60°');marca(d,330,101,'?',rojo,27)
        apunte(d,561,['Tres ángulos','Media vuelta'],202)
        pie('Las tres esquinas juntas forman 180°')
    elif n==5:
        x,y=242,216
        abanico(d,x,y,150,0,60,cielo);abanico(d,x,y,150,60,120,agua)
        for a,c in [(0,azul),(60,rojo),(120,azul)]:trazo(x,y,*radial(x,y,195,a),c,4)
        for a in [0,60]:arco(d,x,y,65,a+3,a+57,gris)
        for a in [30,90]:
            u,v=radial(x,y,110,a);marca(d,u,v+8,'?',tinta,25)
        apunte(d,552,['Abertura de 120°','Dos partes iguales'],238)
        pie('La bisectriz divide el ángulo en dos')
    elif n==6:
        poligono(d,[(73,201),(393,201),(253,61),(73,61)])
        poligono(d,[(73,201),(253,61),(73,61)],agua,verde)
        recto(d,73,201,15,-15);recto(d,73,61,15,15)
        arco(d,253,61,47,180,315,rojo,3);marca(d,326,190,'45°');marca(d,253,91,'?',rojo,26)
        apunte(d,541,['Una diagonal','Dos triángulos'])
        pie('Cuatro ángulos interiores en un trapecio')
    elif n==7:
        poligono(d,[(49,190),(249,190),(324,90),(124,90)])
        poligono(d,[(49,190),(124,90),(124,190)],arena,'#995c20')
        recto(d,124,190,14,-14)
        marca(d,150,225,'8 m');marca(d,167,150,'4 m');marca(d,60,128,'5 m')
        d.arrow(335,136,390,136,verde,4)
        caja(422,90,200,100,cielo,0,azul,3)
        poligono(d,[(547,190),(622,90),(622,190)],arena,'#995c20')
        marca(d,522,225,'8 m');marca(d,655,149,'4 m')
        pie('Recortar y trasladar sin variar la superficie')
    elif n==8:
        poligono(d,[(82,214),(382,214),(457,34),(157,34)])
        poligono(d,[(82,214),(382,214),(157,34)],agua,verde)
        altura(d,157,214,180)
        marca(d,201,146,'6 cm');marca(d,240,242,'10 cm')
        apunte(d,563,['Dos triángulos','iguales en área'],212)
        pie('La diagonal divide el paralelogramo en dos')
    elif n==9:
        poligono(d,[(148,193),(358,193),(78,53)],arena,'#9c5617')
        guiones(d,78,193,148,193);altura(d,78,193,140)
        marca(d,250,229,'6 m');marca(d,44,132,'4 m',rojo,20)
        apunte(d,516,['Prolonga la base','Traza la altura'],271)
        pie('El pie de la altura puede estar fuera del lado')
    elif n==10:
        poligono(d,[(79,182),(419,182),(317,80),(181,80)])
        poligono(d,[(317,80),(657,80),(555,182),(419,182)],agua,verde)
        for x,y,v in [(249,64,'4 m'),(488,64,'10 m'),(249,215,'10 m'),(487,215,'4 m')]:marca(d,x,y,v)
        altura(d,181,182,102);marca(d,221,145,'3 m',rojo)
        pie('Dos trapecios iguales forman un paralelogramo')
    elif n==11:
        trama(d,82,54,7,5,27,cielo)
        trama(d,433,40,6,6,27,agua)
        texto(d,178,235,'7 m por 5 m',240)
        texto(d,515,235,'6 m por 6 m',240)
        pie('Cada cuadrícula representa metros cuadrados')
    elif n==12:
        poligono(d,[(83,210),(359,210),(359,26),(267,26),(267,95),(175,95),(175,26),(83,26)],agua,verde)
        guiones(d,175,26,267,26,rojo)
        marca(d,220,238,'12 m');marca(d,46,129,'8 m')
        marca(d,219,54,'4 m',rojo,20);marca(d,301,74,'3 m',rojo,20)
        apunte(d,531,['Patio rectangular','Entrada de 4 m por 3 m'])
        pie('Compara la superficie y el nuevo borde')
    elif n==13:
        d.dot(216,132,100,cielo,azul,3)
        trazo(116,132,316,132,rojo,4);trazo(216,132,216,232,verde,4)
        trazo(136,72,296,72,violeta,5);d.dot(216,132,6,tinta)
        for x,y,v in [(88,140,'A'),(344,140,'B'),(193,161,'O'),(115,64,'C'),(317,64,'D')]:marca(d,x,y,v)
        marca(d,263,186,'5 cm',verde)
        apunte(d,522,['Centro O','Radio de 5 cm','Cuerda CD de 8 cm'])
        pie('El diámetro pasa por el centro')
    elif n==14:
        d.dot(175,129,95,agua,verde,3);d.dot(175,129,5,tinta)
        for (x,y,v,c) in [(232,129,'A',azul),(175,34,'B',verde),(308,129,'C',rojo)]:
            if x==175:trazo(175,129,x,y,c,2)
            d.dot(x,y,6,c);marca(d,x+18,y+8,v,c)
        marca(d,150,141,'O')
        apunte(d,507,['OA = 3 cm','OB = 5 cm','OC = 7 cm'])
        pie('Círculo con centro O y radio de 5 cm')
    elif n==15:
        d.dot(123,125,60,cielo,verde,5);trazo(63,125,183,125,azul,4)
        marca(d,123,111,'10 cm')
        d.arrow(211,126,260,126,gris,4)
        trazo(283,126,660,126,verde,5)
        for x in [283,660]:trazo(x,113,x,139,verde,3)
        texto(d,472,92,'Una vuelta',260)
        texto(d,472,179,'¿Cuánto mide el borde?',312)
        pie('Una cinta extendida mide el borde circular')
    elif n==16:
        caja(95,27,194,194,arena,0,'#98551c',3)
        d.dot(192,124,97,agua,verde,3)
        d.dot(192,124,5,tinta);trazo(192,124,289,124,azul,3)
        marca(d,235,104,'5 m')
        apunte(d,483,['Cuadrado de lado 10 m','Círculo de radio 5 m','¿Cuánto queda fuera?'],328)
        pie('Área de las cuatro esquinas juntas')
    elif n==17:
        d.path('M204 57 H484 A70 70 0 0 1 484 197 H204 A70 70 0 0 1 204 57Z',cielo,azul,4)
        for x in [204,484]:guiones(d,x,57,x,197,verde,3)
        marca(d,344,43,'20 m');marca(d,344,231,'20 m');marca(d,256,136,'10 m',verde)
        arco(d,204,127,70,90,270,rojo,5);arco(d,484,127,70,-90,90,rojo,5)
        pie('Dos tramos rectos y dos semicircunferencias')
    elif n==18:
        vaso(d,148,57,60,144);trazo(88,57,208,57,verde,3)
        marca(d,147,36,'10 cm');marca(d,254,142,'12 cm')
        d.arrow(299,133,347,133,verde,4)
        caja(371,77,273,104,cielo,0,azul,3)
        marca(d,508,58,'¿Largo?');marca(d,508,140,'12 cm')
        pie('Etiqueta lateral del cilindro sin superposición')
    elif n==19:
        vaso(d,139,64,52,136)
        caja(324,56,104,136,cielo,0,azul,4);d.dot(565,122,52,agua,verde,3)
        for x,t in [(139,'Cilindro'),(375,'De frente'),(565,'Desde arriba')]:marca(d,x,234,t)
        pie('Dos vistas planas de un mismo cuerpo')
    elif n in (20,21):
        filas=[[2,3,1],[1,1,2]] if n==20 else [[1,3,2],[2,1,1]]
        torres(d,filas)
        if n==20:tabla(d,[['Izq.','Centro','Der.']]+filas,329,331,54,45)
        else:
            for i,h in enumerate([2,3,2]):
                for k in range(h):caja(379+i*62,198-(k+1)*52,62,52,agua,2,verde,2)
            texto(d,472,233,'Vista frontal',266)
        pie('Alturas desde arriba · Fila del fondo primero' if n==20 else 'De frente se ve la mayor altura de cada columna')
    elif n==22:
        x,y=47,104
        for u,v,a,b,c,r in [(0,0,8,3,cielo,'8 × 3'),(8,0,4,3,arena,'4 × 3'),(12,0,8,3,cielo,'8 × 3'),(20,0,4,3,arena,'4 × 3'),(0,-4,8,4,agua,'8 × 4'),(0,3,8,4,agua,'8 × 4')]:
            caja(x+u*18,y+v*18,a*18,b*18,c,0,gris,2);texto(d,x+(u+a*.5)*18,y+(v+b*.5)*18+7,r,a*18-6,tinta,21)
        apunte(d,583,['Caja cerrada','Sin pestañas','Medidas en cm'],180)
        pie('Seis caras en tres parejas de igual área')
    elif n==23:
        cubo(d,83,83,135)
        for i in range(1,10):
            trazo(83+i*13.5,83,83+i*13.5,218,azul,1);trazo(83,83+i*13.5,218,83+i*13.5,azul,1)
        marca(d,148,242,'10 cm')
        apunte(d,486,['Una capa de 100 cubitos','Diez capas','1 cubito de 1 cm³ = 1 mL'],351)
        pie('Un cubo interior de 10 cm por lado contiene 1 L')
    elif n==24:
        caja(76,94,306,102,cielo,0,gris,3)
        poligono(d,[(76,94),(131,60),(437,60),(382,94)],agua,verde)
        poligono(d,[(382,94),(437,60),(437,162),(382,196)],lila,violeta)
        marca(d,228,226,'30 cm');marca(d,436,205,'20 cm')
        marca(d,214,155,'6 L',azul,30);marca(d,45,151,'?',rojo,27)
        apunte(d,560,['Medidas internas','Base de 600 cm²','¿Qué altura tiene?'],207)
        pie('Capacidad total de un depósito rectangular')
    elif n==25:
        u=trama(d,65,35,6,4,45)
        ruta(d,u,[(1,3),(4,3),(4,1)],['A','B','C'])
        norte(d,507,68,True)
        texto(d,511,139,'A = aula    B = biblioteca',319)
        texto(d,511,184,'C = cancha',306)
        pie('Norte hacia la derecha del papel')
    elif n==26:
        mapa(d,[(1,1),(1,3),(5,3),(5,1)],['P','','M','E'],['P = plaza','M = museo'],'De la plaza a la escuela E pasando por M')
    elif n==27:
        caja(72,46,301,172,agua,0,verde,3)
        marca(d,223,146,'3,5 cm',verde,27);marca(d,113,98,'2 cm')
        recto(d,72,218,20,-20)
        apunte(d,532,['Escala 1 a 200','1 cm representa 2 m'],277)
        pie('Plano de un salón rectangular')
    elif n==28:
        mapa(d,[(1,0),(5,0),(5,3),(4,3)],['A','B','C','D'],['1 tramo','150 m'],'Recorrido escolar de A hasta D')
    elif n==29:
        for i in range(7):
            x=69+49*i
            trazo(x,29,x,225,tinta if not i else linea,3 if not i else 1.5)
            marca(d,x,246,i*2,gris,18)
        for j in range(5):
            y=225-49*j
            trazo(69,y,363,y,tinta if not j else linea,3 if not j else 1.5)
            if j:marca(d,45,y+7,j*2,gris,19)
        for v,x,y,c in [('P',3,2,azul),('Q',5,3,verde)]:
            d.dot(69+49*x,225-49*y,7,c);marca(d,83+49*x,216-49*y,v,c)
        apunte(d,519,['Dos unidades','por cada intervalo','en ambos ejes'])
        pie('Las marcas avanzan de dos en dos')
    elif n==30:
        u=trama(d,64,57,8,3,49,False,True)
        trazo(*u(1,2),*u(7,2),azul,4)
        for v,j,c in [('A',1,azul),('M',4,rojo),('B',7,verde)]:
            x,y=u(j,2);d.dot(x,y,7,c);marca(d,x,y-15,v,c)
        apunte(d,568,['A = (1, 2)','B = (7, 2)','M es el centro'],211)
        pie('Un encuentro a la misma distancia de A y B')
    elif n==31:
        cartesiano(d,(3,3),[(3,5)],[(5,3)],['P inicial = (3, 5)','Centro = (3, 3)','Un cuarto a la derecha'],'El punto mantiene su distancia al centro')
    elif n==32:
        cartesiano(d,(3,2),[(4,2),(6,2),(4,3)],[(3,3),(3,5),(2,3)],['Inicio en azul','Centro = (3, 2)','Resultado en verde'],'Un cuarto de vuelta en sentido antihorario')
    elif n==33:
        cartesiano(d,(4,3),[(2,5)],[(6,1)],['P inicial = (2, 5)','Centro = (4, 3)','Media vuelta'],'Dos puntos en lados opuestos del centro')
    elif n==34:
        u=trama(d,85,30,8,6,31,False,True)
        for x,y,c,t in [(4,3,rojo,'O'),(4,5,azul,'P'),(6,2,verde,'A'),(7,3,violeta,'B')]:
            a,b=u(x,y);d.dot(a,b,6,c);marca(d,a+12,b-9,t,c,20)
        apunte(d,519,['P = (4, 5)    O = (4, 3)','Trasladar y girar','Girar y trasladar'],317)
        pie('Dos órdenes de aplicación, dos resultados')
    elif n==35:
        cartesiano(d,(1,1),[(2,1),(3,1),(2,2)],[(4,1),(7,1),(4,4)],['Inicio en azul','Centro = (1, 1)','Ampliación al triple'],'Se multiplican las distancias desde el centro')
    elif n==36:
        u=trama(d,85,30,8,6,31,False,True)
        for x,y,a,b,c in [(2,6,6,4,azul),(1,3,3,2,verde)]:
            caja(*u(x,y),a*31,b*31,'none',0,c,4)
        d.dot(*u(0,0),6,rojo)
        apunte(d,527,['Original de 6 por 4','Centro = (0, 0)','Reducción a la mitad'],311)
        pie('Comparar el área y el perímetro al reducir')
    return d.out()
