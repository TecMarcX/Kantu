"""Geometría de segundo de secundaria. Longitudes, vistas y composiciones en el plano."""
from math import sqrt as raiz, cos, sin, tan, radians as radianes, hypot as longitud
from figures import SVG, ink as tinta, blue as azul, mint as verde, white as blanco, gray as gris, violet as violeta, red as rojo
from geo_quinto import cielo, agua, lila, arena, rosa, linea, poligono, radial, abanico, recto, guiones
from geometria_secundaria_uno import rotulo, punto, prisma_recto, etiquetas
from espacio_sexto import arco

oscuro='#0c6356'
naranja='#984610'
celeste='#d4e7ff'
suave='#f4f7fa'

def nota(d,filas,x=546,ancho=281):
    alto=min(56,215/len(filas))
    for i,fila in enumerate(filas):
        y=132+(i-(len(filas)-1)/2)*alto
        color=[azul,tinta,oscuro,violeta][i%4]
        d.box(x-ancho/2,y-alto/2+3,ancho,alto-6,[celeste,suave,agua,lila][i%4],8)
        rotulo(d,x,y+7,fila,color,ancho-13,21)

def marcas(d,puntos,letras,color=tinta,separacion=19):
    x=sum(a for a,b in puntos)/len(puntos)
    y=sum(b for a,b in puntos)/len(puntos)
    for (a,b),letra in zip(puntos,letras):
        largo=longitud(a-x,b-y)
        punto(d,a,b,letra,(a-x)*separacion/largo,(b-y)*separacion/largo+6,color)

def tramo(d,p,q,valor,desplazar=15,color=tinta,tamano=19):
    x,y=p
    a,b=q
    k=desplazar/longitud(a-x,b-y)
    rotulo(d,(x+a)/2+(y-b)*k,(y+b)/2+(a-x)*k+6,valor,color,118,tamano)

def triangulo(d,puntos,letras,medidas=(),fondo=cielo,borde=azul,exterior=17):
    poligono(d,puntos,fondo,borde,3)
    if letras:marcas(d,puntos,letras,borde)
    for i,v in enumerate(medidas):
        if v:tramo(d,puntos[i],puntos[(i+1)%3],v,exterior,borde)

def oblicuo(x,y,lado,izquierda,derecha):
    alto=lado/(1/tan(radianes(izquierda))+1/tan(radianes(derecha)))
    return [(x,y),(x+lado,y),(x+alto/tan(radianes(izquierda)),y-alto)]

def regular(x,y,r,n,inicial=90):
    return [radial(x,y,r,inicial-360*j/n)for j in range(n)]

def congruencia(d,n):
    if n==1:
        a,b,c,e=(125,131),(251,131),(188,47),(188,215)
        poligono(d,[a,b,c],cielo,azul)
        poligono(d,[a,b,e],agua,oscuro)
        for x,y,inicio in [(125,131,53),(251,131,127)]:
            for k in (inicio,-inicio):arco(d,x,y,105,k-15,k+15,violeta,2)
        etiquetas(d,[(188,125,'6 cm'),(132,78,'5'),(244,78,'5'),(132,196,'5'),(244,196,'5')])
        for p in [(125,131,'A',-16,6),(251,131,'B',16,6),(188,47,'C',0,-11),(188,215,'D',0,26)]:punto(d,*p)
        nota(d,['Radio de 5 cm','AB es común','ABC ≅ ABD'])
    elif n==2:
        uno=[(68,201),(268,201),(68,51)]
        dos=[(634,51),(434,51),(634,201)]
        triangulo(d,uno,'ABC',['8 cm','10 cm','6 cm'],exterior=33)
        triangulo(d,dos,'PQR',['8 cm','¿QR?','6 cm'],agua,oscuro,33)
        recto(d,68,201,18,-18)
        recto(d,634,51,-18,18)
        rotulo(d,350,129,'LAL',violeta,91,26)
    elif n in (3,7):
        valores=[(53,202,222,50,65,'ABC','8 cm'),(438,202,222,65,50,'DEF','8 cm')] if n==3 else [(62,198,175,40,60,'ABC','6 cm'),(397,198,262.5,40,60,'DEF','9 cm')]
        for i,(x,y,l,a,b,nombres,medida) in enumerate(valores):
            pts=oblicuo(x,y,l,a,b)
            triangulo(d,pts,nombres,[medida],[cielo,agua][i],[azul,oscuro][i])
            for v,ini,fin,t in [(x,0,a,a),(x+l,180-b,180,b)]:
                arco(d,v,y,30,ini,fin,rojo,3)
                u,z=radial(v,y,41 if n==7 and i==0 and v==x+l else 57,(ini+fin)/2)
                rotulo(d,u,z+5,f'{t}°',tinta,37,16)
            if n==7:
                h=pts[2][0]
                guiones(d,h,pts[2][1],h,y,violeta,2)
                recto(d,h,y,12,-12)
        rotulo(d,346 if n==3 else 311,124,'ALA' if n==3 else 'AA',violeta,87,25)
    elif n==4:
        uno=[(57,166),(297,166),(297,66)]
        dos=[(647,99),(407,99),(407,199)]
        triangulo(d,uno,'ABC',['12','5','13'])
        triangulo(d,dos,'RST',['12','5','13'],agua,oscuro)
        recto(d,297,166,-15,-15)
        recto(d,407,99,15,15)
        rotulo(d,355,234,'Correspondencia en centímetros · ABC ≅ RST',tinta,600)
    elif n==5:
        for i in range(11):d.line(48+28*i,42,48+28*i,210,linea,1)
        for i in range(7):d.line(48,42+28*i,328,42+28*i,linea,1)
        a,b,c,e=(48,210),(216,98),(132,210),(300,210)
        poligono(d,[a,e,b],agua,oscuro)
        poligono(d,[a,c,b],cielo,azul)
        arco(d,216,98,140,-147,-33,violeta,3)
        for x,y,m in [(48,210,'A'),(132,210,'C'),(300,210,'D')]:punto(d,x,y,m,0,25)
        punto(d,216,98,'B',0,-12)
        tramo(d,b,c,'5',10,azul,16)
        tramo(d,b,e,'5',-15,oscuro)
        nota(d,['BC = BD = 5','AC = 3 y AD = 9','Ángulo común en A'])
    elif n==6:
        pts=[(49,193),(247,193),(313,105),(115,105)]
        poligono(d,pts,agua,oscuro)
        poligono(d,pts[:3],cielo,azul)
        marcas(d,pts,'ABCD')
        tramo(d,pts[0],pts[1],'9 dm')
        tramo(d,pts[1],pts[2],'5 dm',24)
        tramo(d,pts[2],pts[3],'9 dm')
        tramo(d,pts[3],pts[0],'5 dm',24)
        for x,y,a,b in [(49,193,0,18),(313,105,180,198)]:
            arco(d,x,y,49,a,b,rojo,3)
            arco(d,x,y,34,b,a+53,violeta,3)
        nota(d,['AB ∥ CD','AD ∥ BC','ABC ≅ CDA'])

def semejanza(d,n):
    if n==8:
        for i,(x,y,f)in enumerate([(74,204,18),(389,204,27)]):
            pts=[(x,y),(x+8*f,y),(x,y-6*f)]
            triangulo(d,pts,'',['8'if not i else'12','10'if not i else'15','6'if not i else'9'],[cielo,agua][i],[azul,oscuro][i])
            recto(d,x,y,13,-13)
        rotulo(d,290,130,'× 3/2',violeta,99)
        rotulo(d,290,161,'en cm',gris,95,18)
    elif n==9:
        for i,(x,y,f)in enumerate([(84,206,18),(381,206,18)]):
            a,b=(4,6) if not i else(10,15)
            pts=[(x,y),(x+b*f,y),radial(x,y,a*f,60)]
            triangulo(d,pts,'',[str(b)+' cm'],[cielo,agua][i],[azul,oscuro][i])
            rotulo(d,x+a*f/4-40,y-a*f*.433+6,str(a)+' cm',tinta,55,18)
            arco(d,x,y,24,0,60,rojo,3)
            rotulo(d,x+43,y-19,'60°',tinta,44,16)
            px,py=radial(x,y,a*f/2,60)
            d.dot(px,py,5,violeta)
        d.arrow(194,140,325,140,gris,3)
        rotulo(d,259,117,'× 2,5',violeta)
    elif n==10:
        a,b,c=(75+17*19/24,209-17*raiz(100-(19/24)**2)),(75,209),(279,209)
        e,f=[(a[0]*.4+p[0]*.6,a[1]*.4+p[1]*.6) for p in (b,c)]
        poligono(d,[a,b,c],cielo,azul)
        poligono(d,[a,e,f],agua,oscuro)
        marcas(d,[a,b,c],'ABC')
        punto(d,*e,'D',-18,6)
        punto(d,*f,'E',20,0)
        tramo(d,b,c,'12 cm',21)
        tramo(d,a,c,'15 cm',-27)
        tramo(d,a,e,'6',22)
        tramo(d,e,b,'4',22)
        nota(d,['DE ∥ BC','AD/AB = 6/10','AE = 9 cm','DE = 7,2 cm'])
    elif n==11:
        for i,(x,s)in enumerate([(96,10),(444,25)]):
            pts=[(x,211),(x+8*s,211),(x+8*s,211-4*s),(x+4*s,211-7*s),(x,211-4*s)]
            poligono(d,pts,[cielo,agua][i],[azul,oscuro][i])
            for j,v in enumerate([['8','4','5'],['20','10','12,5']][i]):tramo(d,pts[j],pts[j+1],v,18)
        d.arrow(230,138,360,138,gris,3)
        rotulo(d,295,107,'× 2,5',violeta)
        rotulo(d,295,172,'en dm',gris)
    elif n==12:
        for i,(x,f)in enumerate([(63,16),(393,24)]):
            pts=[(x,205),(x+8*f,205),(x,205-6*f)]
            triangulo(d,pts,'',[['8 cm','', '6 cm'],['12 cm','','9 cm']][i],[cielo,agua][i],[azul,oscuro][i],25)
            recto(d,x,205,13,-13)
            rotulo(d,x+2.6*f,205-1.55*f,['24 cm²','54 cm²'][i],tinta,94,19)
        rotulo(d,282,116,'Lados × 3/2',violeta,149,21)
        rotulo(d,282,157,'Área × 9/4',oscuro,149,21)

def poligonos(d,n):
    if n==13:
        h=112*tan(radianes(35))
        pts=[(81,211),(305,211),(305,119),(193,119-h),(81,119)]
        poligono(d,pts,agua,oscuro)
        poligono(d,[pts[j] for j in [0,2,3]],cielo,azul)
        for a,b in [(0,2),(0,3)]:d.line(*pts[a],*pts[b],azul,3)
        recto(d,81,211,13,-13)
        recto(d,305,211,-13,-13)
        etiquetas(d,[(52,121,'125°',tinta,49,17),(335,121,'125°',tinta,49,17),(193,30,'?',violeta)])
        nota(d,['3 triángulos','Suma de 540°','540° − 430° = 110°'])
    elif n==14:
        pts=regular(197,132,97,7)
        poligono(d,pts,cielo,azul)
        for p in pts[2:6]:d.line(*pts[0],*p,oscuro,3)
        marcas(d,pts,'ABCDEFG')
        nota(d,['7 vértices','4 desde cada vértice','7 × 4 ÷ 2 = 14'])
    elif n==15:
        pts=regular(160,132,105,15,102)
        poligono(d,pts,cielo,azul)
        d.line(*pts[0],*pts[1],rojo,5)
        d.line(*pts[1],*pts[2],rojo,5)
        d.box(305,28,376,201,suave,13)
        rotulo(d,494,58,'Detalle de una esquina',tinta,340,21)
        d.line(326,107,454,107,azul,4)
        guiones(d,454,107,663,107,gris)
        d.line(454,107,*radial(454,107,208,-24),rojo,4)
        arco(d,454,107,101,-24,0,rojo,3)
        arco(d,454,107,45,-180,-24,azul,3)
        rotulo(d,598,138,'24°',rojo)
        rotulo(d,412,188,'156°',azul)
    elif n==16:
        s=55
        r=s/(2*sin(radianes(22.5)))
        a=s/(2*tan(radianes(22.5)))
        for i in range(2):
            poligono(d,regular(121+2*a*i,111,r,8,22.5),[cielo,agua][i],[azul,oscuro][i])
        x,y=121+a,111+s/2
        poligono(d,regular(x,y+s/raiz(2),s/raiz(2),4),arena,naranja)
        d.dot(x,y,5,tinta)
        etiquetas(d,[(117,111,'135°'),(257,111,'135°'),(x,y+45,'90°',naranja,56,17)])
        nota(d,['135° + 135° = 270°','360° − 270° = 90°','Mismo lado de 4 cm'])
    elif n in (17,18):
        x,y,r=194,132,102
        pts=regular(x,y,r,6 if n==17 else 8,0 if n==17 else 67.5)
        if n==17:d.dot(x,y,r,blanco,gris,2)
        poligono(d,pts,cielo,azul)
        for i,p in enumerate(pts):d.line(x,y,*p,azul,2)
        if n==17:
            poligono(d,[(x,y),pts[0],pts[-1]],agua,oscuro)
            arco(d,x,y,31,0,60,rojo,3)
            rotulo(d,x+45,y-15,'60°',tinta,50,16)
            tramo(d,pts[0],pts[-1],'7 cm',40)
            nota(d,['Diámetro de 14 cm','Radio y lado de 7 cm','6 × 7 = 42 cm'])
        else:
            poligono(d,[(x,y),pts[0],pts[-1]],agua,oscuro)
            v=pts[0][1]
            d.line(x,y,x,v,rojo,3)
            recto(d,x,v,11,11)
            rotulo(d,x+13,y-53,'a',rojo)
            rotulo(d,x,29,'10 cm',azul,123,18)
            nota(d,['a ≈ 12,07 cm','P = 8 × 10 cm','A = P × a ÷ 2','A ≈ 482,8 cm²'])
        d.dot(x,y,5,tinta)

def compuestas(d,n):
    if n==19:
        x,y=185,130
        d.dot(x,y,104,cielo,azul,3)
        d.dot(x,y,65,blanco,oscuro,3)
        d.line(x,y,x+104,y,azul,3)
        d.line(x,y,x,y-65,oscuro,3)
        d.dot(x,y,5,tinta)
        etiquetas(d,[(224,156,'8 cm',azul,46,16),(160,109,'5 cm',oscuro,43,16)])
        nota(d,['Ancho de 3 cm','π × (64 − 25)','Área de 39π cm²','Bordes de 26π cm'])
    elif n==20:
        x,y=86,217
        abanico(d,x,y,180,0,90,cielo)
        abanico(d,x,y,108,0,90,blanco)
        for radio,color in [(180,azul),(108,oscuro)]:arco(d,x,y,radio,0,90,color,4)
        for a in (0,90):
            guiones(d,x,y,*radial(x,y,108,a))
            d.line(*radial(x,y,108,a),*radial(x,y,180,a),rojo,4)
        recto(d,x,y,15,-15)
        etiquetas(d,[(52,82,'4 m',rojo),(232,242,'4 m',rojo),(143,241,'6 m'),(182,121,'3π',oscuro),(245,90,'5π',azul)])
        nota(d,['Radio mayor de 10 m','Arco exterior de 5π m','Arco interior de 3π m','Cierres de 8 m en total'])
    elif n==21:
        x,y,r=191,132,102
        d.dot(x,y,r,blanco,gris,2)
        abanico(d,x,y,r,0,120,cielo)
        for a in [0,120]:d.line(x,y,*radial(x,y,r,a),azul,3)
        arco(d,x,y,r,0,120,oscuro,5)
        arco(d,x,y,30,0,120,violeta,3)
        etiquetas(d,[(213,92,'120°',tinta,55,17),(243,157,'9 cm',azul),(290,52,'6π cm',oscuro)])
        d.dot(x,y,5,tinta)
        nota(d,['Vuelta de 18π cm','6π/18π = 1/3','Ángulo de 120°','Área de 27π cm²'])
    elif n==22:
        d.box(96,26,198,198,arena,0,tinta,3)
        for x,y,a in [(96,224,0),(294,224,90),(294,26,180),(96,26,270)]:
            abanico(d,x,y,99,a,a+90,cielo)
            arco(d,x,y,99,a,a+90,azul,3)
        d.line(96,26,195,26,rojo,4)
        rotulo(d,142,54,'6 cm',tinta,77,18)
        rotulo(d,195,246,'12 cm',tinta,100,19)
        nota(d,['Área total de 144 cm²','Esquinas de 9π cm²','Centro de (144 − 36π) cm²'])
    elif n==23:
        s=lambda a,b:(73+28*a,246-28*b)
        puntos=[s(*p)for p in [(1,1),(9,1),(9,7),(5,4),(1,7)]]
        poligono(d,puntos,agua,oscuro)
        poligono(d,puntos[2:],arena,naranja,2)
        for i in range(1,10):guiones(d,*s(i,1),*s(i,7),linea,1)
        for i in range(1,8):guiones(d,*s(1,i),*s(9,i),linea,1)
        guiones(d,*s(5,4),*s(5,7),rojo,3)
        recto(d,*s(5,7),10,10)
        for i,(x,y) in enumerate(puntos):
            punto(d,x,y,'ABCDE'[i],[-13,13,14,0,-14][i],[18,18,-7,24,-7][i])
        rotulo(d,239,97,'3 m',naranja,52,17)
        rotulo(d,211,242,'8 m',tinta)
        nota(d,['Rectángulo de 8 m × 6 m','Quitar 12 m²','Quedan 36 m²'],554,273)
    elif n==24:
        filas=['..pppp..','.pccccp.','ppccccpp','.pccccp.','...pp...']
        for j,fila in enumerate(filas):
            for i,v in enumerate(fila):
                x,y=54+39*i,26+39*j
                d.box(x,y,37,37,{'c':agua,'p':arena,'.':suave}[v],3,linea,1)
                if v!='.':rotulo(d,x+18,y+25,v.upper(),oscuro if v=='c'else naranja,36,18)
        rotulo(d,210,243,'Cada celda representa 4 m²',tinta,332,19)
        nota(d,['C · 12 completas','P · 14 parciales','De 48 a 104 m²','Punto medio de 76 m²'])

def piramide(d,x,y,ancho,fondo,alto,medidas=False):
    a,b=fondo*.55,fondo*.37
    i,j,k,m=(x,y),(x+ancho,y),(x+ancho+a,y-b),(x+a,y-b)
    h=(x+(ancho+a)/2,y-b/2)
    v=(h[0],h[1]-alto)
    poligono(d,[i,j,v],cielo,azul)
    poligono(d,[j,k,v],agua,oscuro)
    for r in [i,k,v]:guiones(d,*m,*r,gris,1.8)
    if medidas:
        medio=(x+ancho/2,y)
        d.line(*v,*medio,rojo,3)
        guiones(d,*v,*h,violeta,3)
        d.line(*h,*medio,gris,2)
        d.dot(*h,4,violeta)
        d.dot(*medio,4,rojo)
    return v,h

def pentagonales(d):
    for i,x in enumerate([176,533]):
        puntos=[(a,196+.36*(b-196))for a,b in regular(x,196,99,5,90)]
        inicio=[(x,38)]*5 if not i else [(a,b-122) for a,b in puntos]
        poligono(d,puntos,blanco,gris,2)
        for j in (1,2,3):
            k=(j+1)%5
            poligono(d,[puntos[j],puntos[k],inicio[k],inicio[j]],[agua,cielo,lila][j-1],azul,2.5)
        if i:poligono(d,inicio,arena,naranja,2)
        for j in (1,4):guiones(d,*puntos[0],*puntos[j])
        guiones(d,*puntos[0],*inicio[0])
        rotulo(d,x,247,['Pirámide · 10 aristas','Prisma · 15 aristas'][i],tinta,302,20)
        for a,b in puntos:d.dot(a,b,4,tinta)
        for a,b in inicio:d.dot(a,b,4,tinta)

def cuerpos(d,n):
    if n==25:pentagonales(d)
    elif n==26:
        x,y,a,h=197,132,78,65
        d.box(x-a/2,y-a/2,a,a,arena,0,naranja,2)
        for i in range(4):
            extremo=radial(x,y,a/2+h,90*i)
            poligono(d,[extremo,radial(x,y,a/raiz(2),90*i-45),radial(x,y,a/raiz(2),90*i+45)],cielo,azul,2.5)
        d.line(x,y-a/2,x,y-a/2-h,rojo,3)
        recto(d,x,y-a/2,11,-11)
        rotulo(d,x+64,70,'5 cm',rojo,68,18)
        rotulo(d,x,y+7,'6 cm',naranja,62,19)
        nota(d,['Cuadrado de 36 cm²','4 triángulos de 15 cm²','96 cm² en total'])
    elif n==27:
        v,h=piramide(d,60,227,136,136,163.2,True)
        d.line(v[0],133,265,113,violeta,1.8)
        d.line(141,162,66,139,rojo,1.8)
        etiquetas(d,[(126,248,'10 cm',tinta,92,18),(285,120,'12',violeta),(46,145,'13',rojo,28,19)])
        nota(d,['Altura interior de 12 cm','Apotema lateral de 13 cm','Volumen de 400 cm³','Lateral de 260 cm²'])
    elif n==28:
        x,y,f=84,229,18
        piramide(d,x,y,6*f,6*f,9*f)
        a,b=6*f*.55,6*f*.37
        pts=[(x,y),(x+6*f,y),(x+6*f+a,y-b),(x+a,y-b)]
        techo=[(p,q-9*f)for p,q in pts]
        poligono(d,techo,'none',violeta,2.3)
        for p,q in zip(pts,techo):guiones(d,*p,*q,violeta,2.3)
        etiquetas(d,[(47,155,'9 cm',violeta,53,17),(139,246,'6 cm',tinta,75,17)])
        nota(d,['Bases de 36 cm²','Prisma de 324 cm³','Pirámide de 108 cm³','Resto de 216 cm³'])
    elif n==29:
        frente=[(45,156),(185,156),(157,212),(73,212)]
        fondo=[(x+177,y-106)for x,y in frente]
        poligono(d,fondo,agua,oscuro)
        poligono(d,[frente[0],frente[1],fondo[1],fondo[0]],agua,oscuro)
        poligono(d,[frente[1],frente[2],fondo[2],fondo[1]],lila,violeta)
        poligono(d,frente,cielo,azul)
        d.line(115,156,115,212,rojo,2)
        recto(d,115,156,9,9)
        tramo(d,frente[0],fondo[0],'30 cm',-30,oscuro)
        etiquetas(d,[(152,143,'10 cm',azul),(115,238,'6 cm',azul),(87,191,'4',rojo,31,17)])
        nota(d,['Sección de 32 cm²','Longitud de 30 cm','960 cm³ = 960 mL'])
    elif n in (30,31):
        lado,h,t=(80,100,60)if n==30 else(84,112,56)
        x,y=116,232
        prisma_recto(d,x,y,lado,h,lado)
        v,c=piramide(d,x,y-h,lado,lado,t)
        d.line(x-20,y-h,x-20,y,rojo,2)
        if n==31:
            d.line(*v,x+lado/2,y-h,rojo,3)
            rotulo(d,x+lado/2-39,y-h-t/2-11,'5',rojo,27,17)
        else:
            guiones(d,*v,*c,violeta,3)
            d.dot(*c,4,violeta)
            d.line(v[0],v[1]+28,v[0]+82,v[1]+11,violeta,2)
            rotulo(d,v[0]+100,v[1]+17,'6',violeta,32,19)
        etiquetas(d,[(x-49,y-h/2,'10'if n==30 else '8',rojo),(x+lado/2,251,'8 cm'if n==30 else '6 cm',tinta,77,17)])
        nota(d,['Prisma de 640 cm³','Techo de 128 cm³','Total de 768 cm³']if n==30 else['Paredes de 192 cm²','Piso de 36 cm²','Techo de 60 cm²','Exterior de 288 cm²'])
    elif n==32:
        d.box(35,53,192,128,cielo,0,azul,3)
        d.line(35,53,227,181,azul,2)
        d.line(35,181,227,53,azul,2)
        d.dot(131,117,5,tinta)
        for centro,base in [(371,192),(591,128)]:
            pts=[(centro-base/2,181),(centro+base/2,181),(centro,101)]
            poligono(d,pts,agua,oscuro)
            guiones(d,centro,101,centro,181,rojo,2)
            recto(d,centro,181,10,-10)
            rotulo(d,centro,69,'Altura 5 m',naranja,144,19)
        for x,b,vista in [(131,'12 m × 8 m','Superior'),(371,'12 m','Frontal'),(591,'8 m','Lateral')]:
            rotulo(d,x,210,b,tinta,183,18)
            rotulo(d,x,238,vista,azul,179,21)
    elif n==33:
        for i,(nombre,datos)in enumerate([('Planta',[[3,1,1],[1,2,1]]),('Frontal',[3,2,1]),('Lateral',[2,3])]):
            x=[40,300,531][i]
            rotulo(d,x+[93,78,51][i],46,nombre,tinta,175,22)
            if not i:
                for j,fila in enumerate(datos):
                    for k,h in enumerate(fila):
                        d.box(x+62*k,72+62*j,58,58,[cielo,agua,arena][h-1],4,gris,1.6)
                        rotulo(d,x+62*k+29,110+62*j,h)
            else:
                for j,h in enumerate(datos):
                    for k in range(h):d.box(x+52*j,153-47*k,48,44,[cielo,agua,arena][h-1],4,gris,1.6)
                    rotulo(d,x+52*j+24,224,h,tinta,39,19)
        etiquetas(d,[(134,224,'Frente',gris,142,19),(586,245,'De adelante hacia atrás',gris,207,15)])
    elif n==34:
        x,y=69,228
        def ubicar(a,b,c):return (x+24*a+13.2*b,y-24*c-8.88*b)
        def cara(puntos,color,borde=azul):poligono(d,[ubicar(*v) for v in puntos],color,borde,2.4)
        cara([(0,0,0),(6,0,0),(6,0,4),(4,0,4),(4,0,6),(0,0,6)],cielo)
        cara([(6,0,0),(6,6,0),(6,6,6),(6,2,6),(6,2,4),(6,0,4)],agua,oscuro)
        cara([(0,0,6),(4,0,6),(4,2,6),(6,2,6),(6,6,6),(0,6,6)],lila,violeta)
        cara([(4,0,4),(4,2,4),(4,2,6),(4,0,6)],arena,naranja)
        cara([(4,2,4),(6,2,4),(6,2,6),(4,2,6)],rosa,naranja)
        cara([(4,0,4),(6,0,4),(6,2,4),(4,2,4)],'#ffedc1',naranja)
        for p in [(4,0,6),(6,2,6),(6,0,4)]:guiones(d,*ubicar(6,0,6),*ubicar(*p),rojo,2)
        etiquetas(d,[(141,249,'6 cm',azul,120,18),(185,158,'2 cm',naranja,90,17)])
        nota(d,['Cubo de 216 cm³','Retiro de 8 cm³','Volumen de 208 cm³','Superficie de 216 cm²'])
    elif n==35:
        for x,lado,alto in [(95,90,180),(374,180,45)]:
            v,h=piramide(d,x,233,lado,lado,alto)
            guiones(d,*v,*h,rojo,3)
            rotulo(d,x+lado/2,251,'6 cm'if x==95 else'12 cm',tinta,121,17)
            rotulo(d,v[0]+[78,0][int(x!=95)],113 if x==95 else 109,'12 cm'if x==95 else'3 cm',rojo,130,19)
        rotulo(d,521,52,'144 cm³ por modelo',oscuro,343,23)
    elif n==36:
        for x,f in [(108,12),(422,18)]:
            prisma_recto(d,x,207,4*f,8*f,6*f)
            rotulo(d,x+2*f,229,'4' if f==12 else'6',azul)
            rotulo(d,x-20,213-4*f,'8'if f==12 else'12',azul)
            rotulo(d,x+int(6*f)+14,220-f,'6'if f==12 else'9',oscuro)
        d.arrow(255,132,362,132,gris,3)
        rotulo(d,307,108,'× 3/2',violeta)
        rotulo(d,307,167,'en cm',gris,102,19)

def red(d,xmin=-5,xmax=5,ymin=-4,ymax=4):
    u=min(324/(xmax-xmin),192/(ymax-ymin))
    centro=190-(xmin+xmax)*u/2,131+(ymin+ymax)*u/2
    def situar(a,b):return (centro[0]+a*u,centro[1]-b*u)
    for a in range(xmin,xmax+1):
        d.line(*situar(a,ymin),*situar(a,ymax),linea,1.3)
        x,y=situar(a,ymin)
        rotulo(d,x,y+18,a,gris,25,15)
    for b in range(ymin,ymax+1):
        d.line(*situar(xmin,b),*situar(xmax,b),linea,1.3)
        x,y=situar(xmin,b)
        rotulo(d,x-16,y+5,b,gris,25,15)
    a,b=situar(xmin,0)
    c,e=situar(xmax,0)
    d.arrow(a,b,c+11,e,gris,2)
    rotulo(d,c+24,e+5,'x',gris,25,16)
    a,b=situar(0,ymin)
    c,e=situar(0,ymax)
    d.arrow(a,b,c,e-11,gris,2)
    rotulo(d,c+17,e-9,'y',gris,25,16)
    return situar

def figuras_en_plano(d,s,grupos):
    for j,grupo in enumerate(grupos):
        borde=[azul,violeta,oscuro][j]
        fondo=[cielo,lila,agua][j]
        puntos=[s(*p)for p in grupo]
        if len(puntos)==3:poligono(d,puntos,fondo,borde,2.7)
        else:d.line(*puntos[0],*puntos[1],borde,3)
        for i,p in enumerate(puntos):d.dot(*p,5 if not i else 3,borde)

def mover(d,n):
    s=red(d,*{37:(-6,5,-3,4),38:(-5,5,-1,4),40:(-4,6,-1,5),42:(-5,6,-1,6),45:(-4,5,-2,5),46:(-1,6,-1,4)}.get(n,(-5,5,-4,4)))
    def marcar(p,v,dx,dy,c=tinta):punto(d,*s(*p),v,dx,dy,c)
    def guia(filas):nota(d,filas,546,278)
    if n==37:
        grupos=[[(-5,-2),(-3,-2),(-5,0)],[(-1,1),(1,1),(-1,3)],[(2,-1),(4,-1),(2,1)]]
        figuras_en_plano(d,s,grupos)
        for a,b in [((-5,-2),(-1,1)),((-1,1),(2,-1))]:d.arrow(*s(*a),*s(*b),gris,2.5)
        guia(['A en (−5, −2)','Tras (4, 3) llega a (−1, 1)','Tras (3, −2) llega a (2, −1)','Vector total (7, 1)'])
    elif n==38:
        for x in (-1,2):d.line(*s(x,-1),*s(x,4),rojo,3)
        figuras_en_plano(d,s,[[(-4,1),(-3,1),(-4,3)],[(2,1),(1,1),(2,3)],[(2,1),(3,1),(2,3)]])
        guia(['Ejes en −1 y 2','A pasa de −4 a 2','Altura constante de 1','Avance de 6 unidades'])
    elif n==39:
        figuras_en_plano(d,s,[[(1,1),(4,1),(1,3)],[(-1,1),(-4,1),(-1,3)],[(-1,-1),(-4,-1),(-1,-3)]])
        guiones(d,*s(4,1),*s(-4,-1),naranja)
        d.dot(*s(0,0),5,naranja)
        guia(['Inicio en el I cuadrante','Espejo vertical → II','Espejo horizontal → III','Media vuelta en (0, 0)'])
    elif n==40:
        for centro,a,b,c in [((0,0),(1,2),(-2,1),azul),((0,0),(4,2),(-2,4),oscuro)]:
            guiones(d,*s(*centro),*s(*a),c)
            guiones(d,*s(*centro),*s(*b),c)
        d.arrow(*s(-2,1),*s(1,1),azul,3)
        d.arrow(*s(1,2),*s(4,2),oscuro,3)
        for p,c in [((1,2),tinta),((-2,1),azul),((4,2),oscuro)]:d.dot(*s(*p),5,c)
        marcar((1,1),'A',27,1,azul)
        marcar((-2,4),'B',-17,5,oscuro)
        guia(['Parte de (1, 2)','A · Giro y traslado','A llega a (1, 1)','B · Traslado y giro','B llega a (−2, 4)'])
    elif n==41:
        grupos=[[(-4,1),(-1,1),(-4,3)],[(-4,-1),(-1,-1),(-4,-3)],[(1,-1),(4,-1),(1,-3)]]
        figuras_en_plano(d,s,grupos)
        guiones(d,*s(-4,1),*s(-4,-1),rojo,2)
        d.arrow(*s(-4,-3),*s(1,-3),oscuro,3)
        guia(['A empieza en (−4, 1)','Se refleja en (−4, −1)','Avanza hasta (1, −1)','Se conservan los lados'])
    elif n==42:
        grupos=[[(2,1),(3,1),(2,2)],[(3,2),(5,2),(3,4)],[(-2,3),(-2,5),(-4,3)]]
        for k in range(3):guiones(d,*s(1,0),*s(*grupos[1][k]),naranja,2)
        figuras_en_plano(d,s,grupos)
        marcar((1,0),'H',10,19,naranja)
        guia(['A empieza en (2, 1)','Factor 2 desde H(1, 0)','A pasa a (3, 2)','Giro de 90° desde (0, 0)','A termina en (−2, 3)'])
    elif n==43:
        d.arrow(*s(1,-4),*s(-2,-3),azul,3)
        d.arrow(*s(-2,-3),*s(-2,3),oscuro,3)
        marcar((1,-4),'F',17,0,azul)
        marcar((-2,-3),'M',-18,5,violeta)
        marcar((-2,3),'P',-17,5,oscuro)
        guia(['F en (1, −4)','Quitar (3, −1)','M en (−2, −3)','Reflejar sobre y = 0','P en (−2, 3)'])
    elif n==44:
        for a,b in [((-4,3),(2,-1)),((-2,3),(0,-1))]:guiones(d,*s(*a),*s(*b),violeta,2.5)
        for p,nombre,desp,c in [((-4,3),'A',-13,azul),((-2,3),'B',-13,azul),((2,-1),'A′',22,oscuro),((0,-1),'B′',22,oscuro)]:marcar(p,nombre,0,desp,c)
        marcar((-1,1),'H',-25,5,naranja)
        guia(['Mitad de AA′','Mitad de BB′','H en (−1, 1)','Ángulo de 180°'])
    elif n==45:
        for a,b,c in [((3,1),(1,3),azul),((1,4),(-2,1),oscuro)]:d.line(*s(*a),*s(*b),c,3)
        for a,b in [((-2,-2),(5,5)),((-3,5),(4,-2))]:guiones(d,*s(*a),*s(*b),violeta,2.7)
        for p,nombre,dx,dy,c in [((3,1),'A',18,6,azul),((1,3),'A′',20,6,azul),((1,4),'B',18,5,oscuro),((-2,1),'B′',-18,5,oscuro),((1,1),'H',3,26,naranja)]:marcar(p,nombre,dx,dy,c)
        guia(['Mediatriz de AA′','Mediatriz de BB′','Cruce en H(1, 1)','Giro antihorario de 90°'])
    elif n==46:
        guiones(d,*s(0,0),*s(2,2),gris)
        guiones(d,*s(0,0),*s(4,2),gris)
        figuras_en_plano(d,s,[[(1,1),(2,1)],[(2,2),(4,2)],[(3,2),(4,2)]])
        marcar((1,1),'P',-16,6,azul)
        marcar((2,1),'Q',11,21,azul)
        marcar((2,2),'P′',-13,-8,violeta)
        marcar((3,2),'P″',0,-12,oscuro)
        marcar((4,2),'H',19,6,naranja)
        guia(['PQ mide 1','Ampliación a 2 unidades','Longitud final de 1','Desplazamiento (2, 1)'])

def mapas(d,n):
    if n==47:
        rutas=[[(0,0),(1,0),(1,3),(5,3),(5,1),(6,1),(6,4)],[(0,0),(5,0),(5,1),(1,1),(1,3),(1,4),(6,4)]]
        for i,ruta in enumerate(rutas):
            s=lambda a,b:(60+344*i+42*a,202-42*b)
            for a in range(7):d.line(*s(a,0),*s(a,4),linea,2)
            for b in range(5):d.line(*s(0,b),*s(6,b),linea,2)
            for p,q in zip(ruta,ruta[1:]):d.line(*s(*p),*s(*q),[azul,oscuro][i],4)
            for p,v,dx,dy in [((0,0),'E',-17,10),((1,3),'A',-16,-11),((5,1),'B',15,23),((6,4),'L',17,2)]:punto(d,*s(*p),v,dx,dy,tinta)
            rotulo(d,s(3,0)[0],238,['E → A → B → L · 280 m','E → B → A → L · 360 m'][i],tinta,302,21)
    else:
        for i,(nombre,referencia)in enumerate([('Plano A','1 cm por 30 m'),('Plano B','1 cm por 10 m'),('Unificado','1 cm por 15 m')]):
            x=126+233*i
            d.box(x-103,21,202,223,[cielo,lila,agua][i],11)
            rotulo(d,x,48,nombre,tinta,181,20)
            rotulo(d,x,230,referencia,tinta,179,18)
            if i==1:
                d.arrow(x+22,81,x+63,81,tinta,2.5)
                rotulo(d,x+75,87,'N',tinta,22,17)
                d.arrow(x-42,81,x-42,162,violeta,4)
                rotulo(d,x,133,'3 cm',violeta,64,18)
            else:
                d.arrow(x+66,131,x+66,91,tinta,2.5)
                rotulo(d,x+66,80,'N',tinta,23,17)
                d.arrow(x-42,194,x-42,81,azul,4)
                rotulo(d,x,153,'8 cm' if i else'4 cm',azul,63,18)
                if i:d.arrow(x-42,81,x-14,81,violeta,4)
                if i:rotulo(d,x+12,86,'2 cm',violeta,49,16)
            punto(d,x-42,81,'P',-19,4,naranja)
    if n==48:rotulo(d,360,261,'P indica la misma puerta en cada dibujo',gris,520,15)

def geometria8(codigo):
    n=int(codigo)
    d=SVG(n%5)
    d.box(14,11,692,254,blanco,16)
    if n<=7:congruencia(d,n)
    elif n<=12:semejanza(d,n)
    elif n<=18:poligonos(d,n)
    elif n<=24:compuestas(d,n)
    elif n<=36:cuerpos(d,n)
    elif n<=46:mover(d,n)
    else:mapas(d,n)
    d.cap(titulos[n],tinta)
    return d.out()
titulos = {1: 'Dos cruces de arcos y una misma plantilla',
 2: 'El ángulo recto une los lados conocidos',
 3: 'La misma base con los ángulos intercambiados',
 4: 'Una pieza girada conserva sus correspondencias',
 5: 'Un arco alcanza la semirrecta en dos puntos',
 6: 'Una diagonal y dos pares de paralelas',
 7: 'Bases de 6 y 9 cm con dos ángulos comunes',
 8: 'Tres comparaciones en un mismo sentido',
 9: 'Una esquina de 60° en dos tamaños',
 10: 'Una paralela determina el mismo reparto',
 11: 'Dos pentágonos con razón de contornos 5/2',
 12: 'De la superficie al factor de los lados',
 13: 'Un pentágono dividido en tres triángulos',
 14: 'Las cuatro diagonales que salen de A',
 15: 'Giro exterior de 24° en cada vértice',
 16: 'Encuentro de dos octágonos y un cuadrado',
 17: 'Seis cuerdas con la abertura del radio',
 18: 'Ocho triángulos con la misma altura',
 19: 'Un hueco quita superficie y añade un borde',
 20: 'Un cuarto de corona con dos cierres de 4 m',
 21: 'Un arco de 6π cm en un radio de 9 cm',
 22: 'Cuatro esquinas y una región libre',
 23: 'Área del vivero con un entrante triangular',
 24: 'Registro de cobertura por celdas de 4 m²',
 25: 'Una base pentagonal y dos familias de sólidos',
 26: 'Cuatro caras alrededor de un cuadrado',
 27: 'Qué altura sirve para cada cálculo',
 28: 'Espacio ocupado dentro de un mismo prisma',
 29: 'Un canal recto con sección trapezoidal',
 30: 'Dos cuerpos comparten una base de 64 cm²',
 31: 'La tapa y la base del techo quedan ocultas',
 32: 'Frente de 12 m, fondo de 8 m y altura de 5 m',
 33: 'Una distribución mínima con nueve cubos',
 34: 'Una muesca cúbica en la esquina del modelo',
 35: 'Bases distintas para un volumen de 144 cm³',
 36: 'Tres factores en una copia a razón de 3/2',
 37: 'Dos traslaciones del vértice A',
 38: 'Dos ejes verticales separados por 3 unidades',
 39: 'Dos reflexiones equivalen a girar 180°',
 40: 'El mismo punto inicial produce dos destinos',
 41: 'Un motivo a ambos lados de la línea central',
 42: 'Factor dos desde H y giro alrededor del origen',
 43: 'Desde F hasta el punto de partida',
 44: 'Los dos segmentos comparten punto medio',
 45: 'Dos mediatrices localizan un centro candidato',
 46: 'Tamaño recuperado con desplazamiento final',
 47: 'Dos órdenes de visita para la feria',
 48: 'Dos flechas del norte y una puerta común'}
