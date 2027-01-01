"""Geometría de cuarto de secundaria. Modelos, cortes y planos para Kantu Perú."""
from math import sqrt as raiz, sin, cos, tan, radians as radianes
from geometria_secundaria_dos import (
    SVG, tinta, gris, azul, oscuro, violeta, blanco, cielo, agua, lila, arena,
    linea, rotulo, punto, nota, red, tramo, poligono, recto, guiones,
    prisma_recto, arco, regular, radial, figuras_en_plano, marcas, piramide, rojo,
    rosa, abanico
)
from geometria_secundaria_tres import elipse, cilindro
from espacio_sexto import torres


def etiquetas(d, puntos, tamano=19, color=tinta):
    for x,y,t in puntos:
        rotulo(d,x,y,t,color,159,tamano)


def contorno(d,puntos,color=azul,grosor=3):
    for a,b in zip(puntos,puntos[1:]):
        d.line(*a,*b,color,grosor)


def planos(d,n):
    if n==1:
        puntos=[(59,54),(201,130),(343,206)]
        d.line(59,54,59,206,gris,2)
        d.line(59,206,343,206,gris,2)
        guiones(d,201,130,201,206)
        contorno(d,puntos,azul,4)
        for (x,y),v in zip(puntos,[200,500,800]):
            d.dot(x,y,5,oscuro)
            rotulo(d,x,230,v,tinta,45,18)
        etiquetas(d,[(98,44,'1540'),(245,124,'1525'),(345,188,'1510')])
        nota(d,['Perfil en metros','Desnivel  −30 m','Avance  600 m','Escalas distintas'])
        return
    limites={
        2:(0,10,0,6),3:(0,10,0,8),4:(0,8,0,5),5:(0,9,0,8),
        6:(0,8,0,7),7:(0,7,0,6),8:(0,7,0,7),9:(0,9,0,7),
        19:(-7,4,-5,3),21:(-2,5,-2,7),22:(0,8,0,5),24:(0,6,0,7),
        30:(0,12,0,7)
    }
    s=red(d,*limites[n])

    def linea_plana(a,b,color=azul,ancho=3.5):
        d.line(*s(*a),*s(*b),color,ancho)

    def marca(p,v,dx=0,dy=-10,c=tinta):
        punto(d,*s(*p),v,dx,dy,c)

    def guia(a,b,color=violeta):
        guiones(d,*s(*a),*s(*b),color,2.5)

    if n==2:
        guia((0,1),(10,6),gris)
        linea_plana((2,2),(8,5))
        for a,b,k in [(2,2,'A'),(8,5,'B'),(6,4,'C')]:marca((a,b),k,-4,-11)
        nota(d,['A(2, 2) y B(8, 5)','Pendiente  3/6','y = x/2 + 1','C(6, 4)'])
    elif n==3:
        linea_plana((0,3),(10,3),gris,2)
        linea_plana((4,0),(4,8),gris,2)
        linea_plana((4,7),(4,3))
        linea_plana((4,3),(9,3),oscuro)
        recto(d,*s(4,3),13,-13)
        marca((4,7),'P',-16,4)
        marca((4,3),'R',-16,20)
        marca((9,3),'Q',0,23)
        nota(d,['P → R   4 unidades','R → Q   5 unidades','9 × 25 = 225 m'])
    elif n==4:
        poligono(d,[s(0,0),s(6,0),s(0,4)],agua,oscuro)
        recto(d,*s(0,0),12,-12)
        marca((0,4),'B',17,-5)
        marca((6,0),'A',13,-9)
        rotulo(d,*s(1.8,1.2),'12 u²',oscuro,79)
        nota(d,['2x + 3y = 12','Base  6 × 5 m','Altura  4 × 5 m','Área  300 m²'])
    elif n==5:
        linea_plana((0,1),(9,5.5))
        linea_plana((0,2),(9,6.5),oscuro)
        linea_plana((2,8),(6,0),violeta)
        marca((4,4),'P',14,-12)
        nota(d,['Alameda  m = 1/2','Paralela  m = 1/2','Giro  (2, 1) → (−1, 2)','Perpendicular  m = −2'])
    elif n==6:
        linea_plana((0,1),(5,6))
        linea_plana((4,3),(7,0),oscuro)
        guia((3,4),(4,3))
        marca((3,4),'C',-17,0)
        marca((4,3),'B',20,3)
        nota(d,['Cruce  C(3, 4)','Extremo  B(4, 3)','Falta  √2 unidades','Cada unidad  20 m'])
    elif n==7:
        a,b,p,m=(1,1),(5,3),(2,4),(3,2)
        linea_plana(a,b)
        linea_plana((1,6),(4,0),oscuro)
        linea_plana((0,4),(7,4),violeta)
        guia(p,a,gris)
        guia(p,b,gris)
        marca(a,'A',8,-11)
        marca(b,'B',16,11)
        marca(m,'M',-16,27)
        marca(p,'P',16,-11)
        nota(d,['AB pasa por M(3, 2)','Mediatriz  y = 8 − 2x','Vía  y = 4','P(2, 4)'])
    elif n==8:
        p,h,e=(5,1),(3,3),(4,4)
        linea_plana((0,0),(6,6),azul)
        linea_plana(e,(6,6),oscuro,6)
        linea_plana(p,h,violeta)
        guia(p,e,gris)
        contorno(d,[s(3.28,3.28),s(3.56,3),s(3.28,2.72)],tinta,2)
        marca(p,'P',17,3)
        marca(h,'H',-18,3)
        marca(e,'E',20,3)
        nota(d,['Canal  y = x','Pie  H(3, 3)','Tramo verde  4 ≤ x ≤ 6','Extremo  E(4, 4)'])
    elif n==9:
        poligono(d,[s(0,0),s(4,0),s(4,6),s(0,2)],cielo,azul)
        poligono(d,[s(4,0),s(8,0),s(8,2),s(4,6)],agua,oscuro)
        guia((0,2),(8,2),gris)
        marca((4,6),'(4, 6)')
        for x in [2,6]:rotulo(d,*s(x,1),'16 u²',tinta,64,18)
        nota(d,['Dos trapecios','32 × 100 m²','3200 m² = 0,32 ha'])
    elif n==19:
        uno=[(1,1),(3,1),(1,2)]
        dos=[(-2*x,-2*y)for x,y in uno]
        guia(uno[0],dos[0],gris)
        figuras_en_plano(d,s,[uno,dos])
        marca((1,1),'A',11,16)
        marca((-2,-2),'A′',20,15)

        nota(d,['Centro  (0, 0)','k = −2','A(1, 1) → A′(−2, −2)','Longitudes  × 2'])
    elif n==21:
        for b,c in [(0,gris),(1,azul),(2,oscuro)]:
            linea_plana((-2,-2+b),(5,5+b),c,2.6)
        guia((0,0),(4,6),violeta)
        d.line(*s(2,3),s(2,3)[0]-24,s(2,3)[1]-53,gris,1.7)
        marca((2,3),'P',-25,-57)
        marca((4,6),'P′',-20,-2)
        nota(d,['O en la recta gris','Azul  y = x + 1','Verde  y = x + 2','Centro  O(0, 0)'])
    elif n==22:
        inicial=[(2,1),(3,1),(2,2)]
        ampliada=[(2*x,2*y)for x,y in inicial]
        final=[(x+2,y+1)for x,y in inicial]
        guia((0,0),(6,3),gris)
        figuras_en_plano(d,s,[inicial,ampliada,final])
        marca((2,1),'P',-14,4)
        marca((4,2),'D',-16,0)
        nota(d,['Inicio  P(2, 1)','Ampliación  × 2','Reducción desde D','Destino  P′(4, 2)'])
    elif n==24:
        for a in [(2,2),(4,2),(2,6)]:guia((0,0),a,gris)
        figuras_en_plano(d,s,[[(1,1),(2,1),(1,3)],[(2,2),(4,2),(2,6)]])
        marca((2,6),'C′',-18,-5,violeta)
        marca((2,5),'(2, 5)',42,5,rojo)
        nota(d,['Centro  (0, 0)','A y B se duplican','Error  (2, 5)','Esperado  (2, 6)'])
    elif n==30:
        for b in range(2):
            for a in range(2):
                x=4*a+b
                y=3*b
                poligono(d,[s(x,y),s(x+4,y),s(x+5,y+3),s(x+1,y+3)],cielo if (a+b)%2 else agua,oscuro,2)
        for b in range(3):
            for a in range(3):d.dot(*s(4*a+b,3*b),4,azul)
        marca((10,6),'P',15,3)
        marca((9,6),'Q',-3,-10,rojo)
        nota(d,['u = (4, 0)','v = (1, 3)','P(10, 6) = 2u + 2v','Q(9, 6) queda fuera'])


def mapas(d,n):
    if n==10:
        for i in range(3):
            d.line(95+i*91,41,95+i*91,223,linea,2)
            d.line(95,41+i*91,277,41+i*91,linea,2)
            rotulo(d,95+i*91,242,[792000,798000,804000][i],gris,84,16)
            rotulo(d,348,47+i*91,[9082000,9076000,9070000][i],gris,103,17)
        poligono(d,[(95,132),(186,41),(186,132)],agua,oscuro)
        punto(d,95,132,'A',-20,6)
        punto(d,186,41,'B',19,6)
        etiquetas(d,[(141,155,'6 km'),(216,94,'6 km')])
        nota(d,['Retícula de Calipuy','Este y norte en m','Escala  1:60 000','Diagonal  6√2 km'])
    elif n==11:
        for x,y,w,f,c,et in [(35,58,156,cielo,azul,'1:45 000'),(238,97,117,agua,oscuro,'1:60 000')]:
            d.box(x,y,w,w,f,0,c,3)
            rotulo(d,x+w/2,y-10,et,c,122,20)
            rotulo(d,x+w/2,240,'10 cm' if w==156 else '7,5 cm',tinta,126,19)
            rotulo(d,x+w/2,y+w/2+7,'4,5 km',c,116,19)
        nota(d,['Mejía  4,5 km','Escala lineal  × 3/4','Área en papel  × 9/16','Celda real  20,25 km²'])
    elif n==12:
        a,b,c=(115,215),(115,43),(244,215)
        poligono(d,[a,b,c],agua,oscuro)
        recto(d,*a,15,-15)
        tramo(d,b,c,'20 cm',-38)
        rotulo(d,180,239,'12 cm')
        rotulo(d,75,135,'16 cm',tinta,80,20)
        poligono(d,[a,(115,197.8),(127.9,215)],lila,violeta)
        nota(d,['Original  1:2 200 000','2 cm  →  44 km','Copia  1:220 000','20 cm  →  44 km'])


def visuales(d,n):
    if n==13:
        x,y,ancho=55,189,262
        h=ancho/raiz(3)
        d.box(36,y,308,17.47,lila,0)
        poligono(d,[(x,y),(x+ancho,y),(x+ancho,y-h)],cielo,azul)
        d.line(x+ancho,y-h,x+ancho,y+17.47,oscuro,5)
        recto(d,x+ancho,y,-14,-14)
        arco(d,x,y,65,0,30,violeta,3)
        etiquetas(d,[(140,174,'30°'),(183,232,'24 m'),(302,228,'1,60 m')],17)
        nota(d,['Elevación  30°','Desnivel  8√3 m','Ojos  1,60 m','Total  ≈ 15,46 m'])
    elif n==14:
        a,b,c=(49,55),(49,214),(49+159*raiz(3),214)
        poligono(d,[a,b,c],cielo,azul)
        guiones(d,49,55,347,55,oscuro,3)
        arco(d,49,55,56,-30,0,violeta,3)
        arco(d,*c,65,150,180,violeta,3)
        d.line(49,214,369,214,oscuro,3)
        recto(d,*b,14,-14)
        etiquetas(d,[(120,78,'30°'),(241,198,'30°'),(87,151,'30 m'),(198,236,'30√3 m')],18)
        tramo(d,a,c,'60 m',-16)
        nota(d,['Horizontal superior','Visual  60 m','Depresión  30°','Elevación  30°'])
    elif n==15:
        d.box(34,46,332,168,cielo,0)
        a,b,c=(158,214),(158+168/raiz(3),214),(158,46)
        poligono(d,[a,b,c],agua,oscuro)
        d.line(34,46,366,46,azul,3)
        d.line(34,214,366,214,azul,3)
        recto(d,*a,13,-13)
        arco(d,*b,47,120,180,violeta,3)
        etiquetas(d,[(195,187,'60°'),(78,137,'Ancho'),(207,240,'12 cm')])
        punto(d,*a,'A',-19,23)
        punto(d,*b,'B',19,23)
        punto(d,*c,'C',-20,-8)
        nota(d,['Plano  1:500','AB  12 cm → 60 m','AC  60√3 m reales','BC  24 cm en papel'])
    elif n==16:
        a,b,c,e=(44,200),(198,200),(352,200),(352,46)
        poligono(d,[a,c,e],cielo,azul)
        poligono(d,[b,c,e],agua,oscuro)
        d.line(44,213,352,213,gris,2)
        d.line(352,213,352,46,oscuro,4)
        recto(d,*c,-14,-14)
        arco(d,*a,38,0,27,violeta,3)
        arco(d,*b,36,0,45,violeta,3)
        etiquetas(d,[(122,237,'18 m'),(276,237,'x'),(231,78,'Lejos'),(298,155,'Cerca')])
        nota(d,['Tangente lejana  0,5','Tangente cercana  1','x = 0,5(x + 18)','Torre  19,5 m'])
    elif n==17:
        a,b,c,e=(41,189),(362,189),(148,189),(148,189-214/3)
        poligono(d,[a,c,e],agua,oscuro)
        poligono(d,[b,c,e],cielo,azul)
        d.line(*c,*e,violeta,5)
        recto(d,*c,13,-13)
        etiquetas(d,[(97,213,'15 m'),(256,213,'30 m'),(153,101,'10 m')])
        punto(d,*a,'A',-1,-14)
        punto(d,*b,'B',0,-14)
        rotulo(d,201,61,'Base de 45 m',gris,245)
        nota(d,['Desde A  tan α = 2/3','Desde B  tan β = 1/3','15 × 2/3 = 30 × 1/3','Altura  10 m'])
    elif n==18:
        a,b,c,e=(69,81),(257,34),(257,81),(257,222)
        poligono(d,[a,b,c],agua,oscuro)
        poligono(d,[a,c,e],cielo,azul)
        d.line(*b,*e,violeta,4)
        recto(d,*c,-12,12)
        punto(d,*a,'O',-18,6)
        etiquetas(d,[(169,106,'120 m'),(319,49,'3130 m'),(319,86,'3100 m'),(319,227,'3010 m')])
        nota(d,['Tangente  0,25','Arriba  +30 m','Abajo  −90 m','Tangente  0,75'])


def trama(d,n):
    if n==20:
        o,p,q=(58,213),(250,213),(346,213)
        u,v=(106,129.86),(130,88.29)
        poligono(d,[o,q,v],cielo,azul)
        poligono(d,[o,p,u],agua,oscuro)
        for i in range(3):
            d.dot(58+24*i,213-24*i*raiz(3),4,tinta)
            d.line(65+24*i,187-24*i*raiz(3),75+24*i,193-24*i*raiz(3),tinta,2)
        for a,k,dx,dy in [(o,'O',-12,22),(p,'P',0,23),(q,'P′',0,23),(u,'U',-21,4),(v,'V',0,-13)]:
            punto(d,*a,k,dx,dy)
        etiquetas(d,[(157,238,'8 cm'),(298,238,'4 cm'),(247,51,'Tres saltos iguales')])
        nota(d,['OU  4 cm','OV  6 cm','UP ∥ VP′','OP′ = 8 × 6/4'])
    elif n==23:
        o=(200,129)
        forma=[(35,-20),(115,-20),(99,-52),(51,-52)]
        for k,f,c in [(1,cielo,azul),(-1.5,agua,oscuro)]:
            poligono(d,[(200+x*k,129+y*k)for x,y in forma],f,c)
        for i in (0,2):
            x,y=forma[i]
            guiones(d,200+x,129+y,200-1.5*x,129-1.5*y,gris)
        punto(d,*o,'O',0,-10)
        etiquetas(d,[(272,65,'6 cm'),(285,136,'10 cm'),(75,234,'9 cm'),(87,148,'15 cm')])
        nota(d,['Trapecio  32 cm²','Imagen  72 cm²','k² = 72/32','Signo  negativo'])
    elif n==25:
        for x,k,paso in [(189,5,108),(522,6,120)]:
            for i in range(3):
                a=90+paso*i
                r=48/(2*sin(radianes(180/k)))
                centro=radial(x,126,r,a+paso/2)
                poligono(d,regular(*centro,r,k,a+paso/2+180),[agua,cielo,lila][i],azul,2.2)
            d.dot(x,126,4,tinta)
        abanico(d,189,126,48,54,90,arena)
        arco(d,189,126,48,54,90,rojo,3)
        rotulo(d,242,57,'36°',rojo,50,18)
        rotulo(d,192,242,'3 × 108° = 324°',tinta,282,21)
        rotulo(d,529,242,'3 × 120° = 360°',tinta,282,21)
    elif n==26:
        lado=92
        t=lado/(2+raiz(2))
        for i in range(2):
            for j in range(2):
                x=105+i*lado
                y=38+j*lado
                p=[(x+u,y+v)for u,v in [(t,0),(lado-t,0),(lado,t),(lado,lado-t),(lado-t,lado),(t,lado),(0,lado-t),(0,t)]]
                poligono(d,p,cielo if (i+j)%2 else agua,azul,2.3)
        poligono(d,[(197-t,130),(197,130+t),(197+t,130),(197,130-t)],arena,violeta)
        guiones(d,197-t,130,197+t,130)
        guiones(d,197,130-t,197,130+t)
        nota(d,['Cada corte  45°','2 × 135° + 90°','Lado común  2√2 cm','Centro  8 cm²'])
    elif n==27:
        r=37
        o=(197,130)
        puntos=[radial(*o,r*raiz(3),60*i)for i in range(6)]
        for p in puntos:poligono(d,regular(*p,r,6),cielo,azul,2.5)
        poligono(d,regular(*o,r,6),agua,oscuro,2.5)
        for i,a in enumerate(puntos):
            rotulo(d,a[0],a[1]+7,i+1,azul,35,19)
            for b in regular(*a,r,6):
                if (b[0]-o[0])**2+(b[1]-o[1])**2>r*r*1.1:d.dot(*b,2.4,azul)
        rotulo(d,197,136,'C',oscuro,31)
        nota(d,['7 × 6 = 42 lados','6 juntas con el centro','6 juntas en la corona','42 − 2 × 12 = 18'])
    elif n==28:
        cx,cy=6+2*cos(radianes(70)),2*sin(radianes(70))
        dx=(cy-cx*tan(radianes(155)))/(tan(radianes(75))-tan(radianes(155)))
        dy=dx*tan(radianes(75))
        p=[(0,0),(6,0),(cx,cy),(dx,dy)]
        for k,c,f in [(1,azul,cielo),(-1,oscuro,agua)]:
            forma=[(193+k*(x-3)*21,131-k*y*21)for x,y in p]
            poligono(d,forma,f,c)
            for (x,y),v in zip(forma[2:],'CD'):punto(d,x,y,v if k==1 else v+'′',18*int(x>=193)-12*int(x<193),-6*k+6,c)
        punto(d,130,131,'A',-18,5)
        punto(d,256,131,'B',18,5)
        punto(d,193,131,'M',0,23)
        nota(d,['M(3, 0) es el centro','Giro de 180°','A → B y B → A','75° + 110° + 95° + 80°'])
    elif n==29:
        for i in range(2):
            x=50+133*i
            y=64
            forma=[(x+13.3*a,y+13.3*b)for a,b in [(0,0),(10,0),(10,2),(14,5),(10,8),(10,10),(0,10),(0,8),(4,5),(0,2)]]
            poligono(d,forma,[cielo,agua][i],[azul,oscuro][i])
            guiones(d,x+133,y+26.6,x+133,y+106.4,violeta,2)
        d.arrow(50,41,183,41,violeta,2.4)
        etiquetas(d,[(117,30,'10 cm'),(117,224,'Entrante'),(314,224,'Saliente')])
        nota(d,['Lado  10 cm','Recorte  6 × 4 ÷ 2','Área  100 cm²','Perímetro  48 cm'])


def octaedro(d,x,y,r,alto,centro=True):
    a,b,c,e=(x-r,y+9),(x-20,y-23),(x+r,y-9),(x+20,y+23)
    u,v=(x,y-alto),(x,y+alto)
    for punta,f,g in [(u,cielo,agua),(v,lila,rosa)]:
        poligono(d,[a,e,punta],f,azul,2.6)
        poligono(d,[e,c,punta],g,oscuro,2.6)
        guiones(d,*b,*punta,gris)
    for p in [a,c]:guiones(d,*p,*b,gris)
    if centro:
        guiones(d,*u,*v,violeta)
        guiones(d,*a,*c,violeta)
        d.dot(x,y,4,violeta)


def poliedros(d,n):
    if n==31:
        superior=regular(204,83,93,5,90)
        superior=[(x,83+(y-83)*.49)for x,y in superior]
        inferior=[(x,y+108)for x,y in superior]
        for i in range(5):
            j=(i+1)%5
            a,b=superior[i],superior[j]
            if b[0]<a[0]:
                poligono(d,[a,b,inferior[j],inferior[i]],[cielo,agua,lila][i-1],azul,2.5)
            else:guiones(d,*inferior[i],*inferior[j])
        guiones(d,*superior[0],*inferior[0])
        for i in [1,4]:guiones(d,*inferior[0],*inferior[i])
        poligono(d,superior,arena,oscuro,2.5)
        for a in superior+inferior:d.dot(*a,4.4,tinta)
        nota(d,['Vértices  10','Caras  7','Aristas  15','10 − 15 + 7 = 2'])
    elif n==32:
        for i in range(6):
            a,b=radial(175,122,81,60*i),radial(175,122,81,60*i+60)
            poligono(d,[(175,122),a,b],agua if i%2 else cielo,azul,2.4)
        for i in range(3):
            a=90+i*108+54
            c=radial(508,122,53,a)
            poligono(d,regular(*c,53,5,a+180),[cielo,lila,agua][i],oscuro,2.3)
        abanico(d,508,122,46,54,90,arena)
        etiquetas(d,[(175,243,'6 × 60° = 360°'),(509,243,'3 × 108° = 324°')],20)
        rotulo(d,563,65,'36°',rojo,57)
    elif n==33:
        octaedro(d,192,130,101,100)
        etiquetas(d,[(318,87,'3√2 cm'),(318,187,'3√2 cm')])
        nota(d,['Dos pirámides','Arista  6 cm','Altura  6√2 cm','Área  72√3 cm²'])
    elif n==34:
        a,b,c,v=(79,213),(323,213),(244,145),(215.33,39)
        m,h=(201,213),(215.33,190.33)
        poligono(d,[a,b,v],cielo,azul)
        for p in [a,b,v,m]:guiones(d,*c,*p,oscuro,2.4)
        d.line(*v,*m,azul,3)
        guiones(d,*v,*h,violeta,3)
        d.dot(*h,5,violeta)
        d.dot(*m,4,azul)
        rotulo(d,200,238,'6 cm')
        rotulo(d,186,154,'g',azul,30)
        rotulo(d,269,151,'H',violeta,30)
        nota(d,['Base equilátera','Cara  g = 3√3 cm','Centro a vértice  2√3 cm','Interior  H = 2√6 cm'])
    elif n==35:
        x,y,u,w,h=88,90,142,68,-54
        o=(x+(u+w)/2,y+(u+h)/2)
        caras=[(x,y),(x+u,y),(x+u,y+u),(x,y+u)]
        fondo=[(a+w,b+h)for a,b in caras]
        for grupo in [caras,fondo]:contorno(d,grupo+[grupo[0]],linea,2.5)
        for a,b in zip(caras,fondo):d.line(*a,*b,linea,2.5)
        x,y=o
        extremos=[(x-u/2,y),(x-w/2,y-h/2),(x+u/2,y),(x+w/2,y+h/2)]
        for a in [(x,y-u/2),(x,y+u/2)]:
            for b in extremos[:3]:d.line(*a,*b,azul,3)
            guiones(d,*a,*extremos[3],violeta)
            d.dot(*a,5,oscuro)
        contorno(d,extremos[:3],azul)
        for b in [extremos[0],extremos[2]]:guiones(d,*extremos[3],*b,violeta)
        for a in extremos:d.dot(*a,5,oscuro)
        nota(d,['Cubo  8 cm de arista','6 centros de caras','12 aristas nuevas','Arista interior  4√2 cm'])
    elif n==36:
        for k,(i,j)in enumerate([(0,1),(1,1),(2,1),(3,1),(1,0),(1,2)]):
            x,y=60+68*i,29+68*j
            d.box(x,y,68,68,[cielo,agua,cielo,agua,lila,lila][k],0,azul,2.5)
            rotulo(d,x+34,y+43,'ABCDEF'[k],tinta,43,26)
        nota(d,['Pares opuestos','A ↔ C','B ↔ D','E ↔ F'])


def corte(d,x,y,base,h,texto,relleno=cielo,borde=azul):
    a,b,c=(x,y),(x+base,y),(x+base,y-h)
    poligono(d,[a,b,c],relleno,borde)
    recto(d,*b,-12,-12)
    tramo(d,a,b,texto[0],16)
    tramo(d,b,c,texto[1],37)
    tramo(d,a,c,texto[2],-39)


def piramides(d,n):
    if n==37:
        piramide(d,46,212,140,140,52.5,True)
        rotulo(d,113,237,'16 cm',tinta,90,19)
        corte(d,397,202,192,144,['8 cm','6 cm','10 cm'])
        rotulo(d,150,67,'Altura y apotema',azul,244)
    elif n==38:
        a,b,c,e=(84,228),(232,228),(304,172),(156,172)
        base=[a,b,c,e]
        tapa=[(x,y-138)for x,y in base]
        o=(194,131)
        for g in (base,tapa):contorno(d,g+[g[0]],gris,2)
        for p,q in zip(base,tapa):d.line(*p,*q,gris,2)
        for p in tapa:guiones(d,*o,*p,gris)
        for p,q in zip(base,[b,c,e,a]):
            if p in (a,b):poligono(d,[p,q,o],cielo if p==a else agua,azul,2.3)
            else:guiones(d,*o,*p,oscuro)
        d.line(*o,194,200,violeta,4)
        d.dot(*o,6,violeta)
        etiquetas(d,[(250,190,'6 cm'),(57,164,'12')])
        nota(d,['Lado del cubo  12 cm','Seis bases iguales','Cada altura  6 cm','Cada V  288 cm³'])
    elif n==39:
        corte(d,91,212,70,168,['5 cm','12 cm','13 cm'])
        corte(d,331,212,126,168,['9 cm','12 cm','15 cm'],agua,oscuro)
        rotulo(d,619,93,'Sobre 18 cm',azul,172,19)
        rotulo(d,619,123,'g = 13 cm',azul,172,20)
        rotulo(d,619,171,'Sobre 10 cm',oscuro,172,19)
        rotulo(d,619,201,'g = 15 cm',oscuro,172,20)
    elif n==40:
        o=(192,129)
        puntos=regular(*o,103,6,0)
        poligono(d,puntos,cielo,azul)
        for p in puntos:d.line(*o,*p,azul,2)
        p=(192,129+103*raiz(3)/2)
        d.line(*o,*p,violeta,3)
        recto(d,*p,10,-10)
        etiquetas(d,[(135,161,'4√3'),(192,240,'8 cm')])
        d.line(157,164,191,180,gris,1.5)
        nota(d,['Planta hexagonal','Apotema  4√3 cm','Altura  4 cm','Apotema lateral  8 cm'])
    elif n==41:
        a,b,c,e,v=(126,219),(246,219),(226,159),(146,159),(186,39)
        poligono(d,[a,b,c,e],agua,oscuro)
        for p in (c,e):guiones(d,*p,*v,azul,3)
        guiones(d,186,39,186,219,violeta)
        recto(d,186,219,9,-9)
        etiquetas(d,[(188,240,'12 cm'),(107,164,'8 cm'),(268,107,'12 cm'),(280,196,'6 cm')])
        nota(d,['Corte central','Pirámide  864 cm³','Punta  256 cm³','Tronco  608 cm³'])
    elif n==42:
        x,y,ancho=181,217,22
        for i,(lado,h)in enumerate([(12,3),(8,2),(4,2)]):
            d.box(x-ancho*lado/2,y-h*ancho,lado*ancho,h*ancho,[cielo,agua,lila][i],0,azul,2.5)
            rotulo(d,x,y-h*ancho/2+6,str(lado)+' cm',tinta,92,18)
            rotulo(d,32+x+ancho*lado/2,y-h*ancho/2+6,str(h)+' cm',oscuro,62,18)
            y-=h*ancho
        rotulo(d,180,43,'Perfil de la maqueta',azul,253)
        nota(d,['Dimensiones de práctica','12² × 3 = 432','8² × 2 = 128','4² × 2 = 32'])


def cono(d,x,y,r,h,relleno=cielo,borde=azul,base=True):
    poligono(d,[(x-r,y),(x+r,y),(x,y-h)],relleno,borde)
    if base:elipse(d,x,y,r,r*.22,blanco,borde)
    guiones(d,x,y,x,y-h,violeta)
    d.line(x,y,x+r,y,violeta,2.6)


def revolucion(d,n):
    if n==43:
        for x,r,h,c,b in [(178,90,120,cielo,azul),(523,120,90,agua,oscuro)]:
            cono(d,x,172,r,h,c,b)
            rotulo(d,x,233,'r = 6 cm, h = 8 cm'if r==90 else'r = 8 cm, h = 6 cm',b,298,20)
            rotulo(d,x-31,139,'8'if r==90 else'6',b,54)
    elif n==44:
        abanico(d,159,133,96,-108,108,cielo)
        arco(d,159,133,96,-108,108,oscuro,4)
        for a in (-108,108):d.line(159,133,*radial(159,133,96,a),azul,3)
        arco(d,159,133,31,-108,108,violeta)
        rotulo(d,219,140,'216°',violeta,67,20)
        d.dot(159,133,4,azul)
        etiquetas(d,[(94,93,'10 cm'),(301,137,'12π cm')])
        nota(d,['Radio del sector  10','Ángulo  216°','Radio de boca  6','Área  60π cm²'])
    elif n==45:
        a,b,c,e=(119,53),(263,53),(227,143),(155,143)
        poligono(d,[a,b,c,e],agua,oscuro)
        elipse(d,191,53,72,14,blanco,oscuro)
        elipse(d,191,143,36,7,blanco,oscuro)
        for p in [c,e]:guiones(d,*p,191,233,azul)
        for y,r in [(53,72),(143,36)]:d.line(191,y,191+r,y,azul,2.7)
        guiones(d,191,53,191,233,gris)
        etiquetas(d,[(302,59,'12 cm'),(270,148,'6 cm'),(80,107,'15 cm'),(80,192,'15 cm')])
        nota(d,['Se prolongan las paredes','Radio superior  12 cm','Radio inferior  6 cm','Altura del tronco  15 cm'])
    elif n==46:
        abanico(d,191,175,111,0,180,cielo)
        arco(d,191,175,111,0,180,azul,3)
        elipse(d,191,175,111,28,agua,oscuro)
        guiones(d,191,175,191,64,gris)
        d.line(191,175,302,175,violeta,3.3)
        d.dot(191,175,4,violeta)
        etiquetas(d,[(246,137,'6 cm'),(185,232,'Disco de apoyo')])
        nota(d,['Diámetro  12 cm','Solo la parte curva','2π × 6² = 72π cm²','V = 144π cm³'])
    elif n==47:
        cilindro(d,182,226,36,100.8)
        cono(d,182,125.2,36,86.4,agua,oscuro)
        etiquetas(d,[(256,87,'12 cm'),(256,182,'14 cm'),(83,132,'r = 5 cm')])
        nota(d,['Techo  65π cm²','Pared  140π cm²','Base  25π cm²','Total  230π cm²'])
    elif n==48:
        for x,t in [(155,5),(510,9)]:
            y=31+t*5.5
            cono(d,x,y,66,-5.5*(34-t),agua,oscuro)
            cono(d,x,y,66,5.5*t,cielo,azul)
            etiquetas(d,[(x+105,y+3,'12 cm'),(x-106,y-4,str(t)+' cm'),(x-106,y+56,str(34-t)+' cm')],18)
            rotulo(d,x,247,'Altura total  34 cm',tinta,211,18)


def compuestos(d,n):
    if n==49:
        a,b,c,e=(62,218),(204,218),(276,163),(134,163)
        frente=[a,b,c,e]
        tapa=[(x,y-132)for x,y in frente]
        o=tapa[1]
        def marca(p):
            return (o[0]+.6*(p[0]-o[0]),o[1]+.6*(p[1]-o[1]))
        u,v,w=map(marca,[tapa[0],tapa[2],b])
        poligono(d,[a,b,w,u,tapa[0]],cielo,azul)
        poligono(d,[b,c,tapa[2],v,w],lila,violeta)
        poligono(d,[tapa[0],u,v,tapa[2],tapa[3]],agua,oscuro)
        poligono(d,[u,v,w],arena,oscuro)
        for p in [u,v,w]:guiones(d,*o,*p,tinta,2.6)
        etiquetas(d,[(135,239,'10 cm')])
        for p in [u,v,w]:d.dot(*p,4,oscuro)
        nota(d,['Corte por tres marcas','Aristas retiradas  6 cm','Punta  36 cm³','Quedan  964 cm³'])
    elif n==50:
        d.box(79,149,224,84,agua,0,oscuro,3)
        abanico(d,191,149,112,0,180,cielo)
        arco(d,191,149,112,0,180,azul,3)
        d.line(79,149,303,149,violeta,2)
        d.line(191,149,191,37,violeta,2)
        recto(d,191,149,12,-12)
        etiquetas(d,[(234,109,'4 m'),(191,204,'8 m'),(337,195,'3 m')])
        nota(d,['Sección frontal','Largo  15 m','Sección  24 + 8π m²','Techo  60π m²'])
    elif n==51:
        prisma_recto(d,56,223,188,94,156.67)
        x,y=193.08,100
        elipse(d,x,y,31.3,11.6,arena,oscuro)
        for a in (x-31.3,x+31.3):guiones(d,a,y,a,y+94,violeta,2.5)
        elipse(d,x,y+94,31.3,11.6,'none',violeta)
        etiquetas(d,[(147,245,'12 cm'),(300,155,'6 cm'),(292,59,'10 cm')])
        nota(d,['Conducto  r = 2 cm','Hueco  24π cm³','Dos discos  8π cm²','Pared nueva  24π cm²'])
    elif n==52:
        x,y,u=57,119,66
        for i in range(4):
            a=x+i*u
            d.box(a,y,u,.8*u,cielo,0,azul,2)
            poligono(d,[(a,y),(a+u,y),(a+u/2,y-1.3*u)],agua,oscuro,2)
        d.box(x+u,y+.8*u,u,u,lila,0,violeta,2)
        rotulo(d,x+u*1.5,211,'Piso',violeta,58,18)
        guiones(d,x+u/2,y,x+u/2,y-1.3*u,violeta)
        etiquetas(d,[(50,78,'13'),(349,148,'8 cm'),(90,160,'10')])
        nota(d,['Desarrollo sin pestañas','4 paños  260 cm²','4 paredes  320 cm²','Piso  100 cm²'])
    elif n==53:
        cono(d,188,219,92,184)
        elipse(d,188,157.67,92*2/3,13,agua,oscuro)
        d.line(188,157.67,188+92*2/3,157.67,oscuro,3)
        etiquetas(d,[(288,102,'16 cm'),(314,193,'8 cm'),(306,239,'12 cm'),(108,145,'r = 8')],18)
        nota(d,['Altura total  24 cm','Punta  16 cm','Razón de radios  2/3','Razón de áreas  4/9'])
    elif n==54:
        x,y,r=188,132,66
        d.box(x-77,y-r,154,2*r,cielo,0,azul,2.5)
        for j in range(2):
            xx=x+(1 if j else -1)*77
            a=-90 if j else 90
            abanico(d,xx,y,r,a,a+180,agua)
            arco(d,xx,y,r,a,a+180,oscuro,3)
            guiones(d,xx,y-r,xx,y+r,gris)
        guiones(d,x-143,y,x+143,y,violeta)
        etiquetas(d,[(188,52,'14 cm'),(78,121,'6'),(298,121,'6'),(188,228,'Eje de 26 cm')])
        nota(d,['Perfil axial','Dos hemisferios','Radio común  6 cm','Franja  26 − 12 = 14'])


def vistas(d,n):
    if n==55:
        for x,filas,leyenda in [(63,[[3,1,1],[1,2,1]],'Mínimo  9 cubos'),(423,[[3,2,1],[2,2,1]],'Máximo  11 cubos')]:
            torres(d,filas,x=x,y=214,u=40)
            rotulo(d,x+91,42,leyenda,azul,281,21)
            rotulo(d,x+91,237,'Frente  3, 2, 1',tinta,252,19)
    elif n==56:
        torres(d,[[2,2],[3,1]],x=64,y=225,u=57)
        for i,v in enumerate([2,2,3,1]):
            x,y=247+i%2*50,84+i//2*50
            d.box(x,y,50,50,agua if i<2 else cielo,0,oscuro,2)
            rotulo(d,x+25,y+33,v,oscuro,37)
        rotulo(d,297,69,'Planta')
        rotulo(d,297,210,'Frente',gris,90,17)
        nota(d,['Cada cara  4 cm²','4 tapas','16 caras del contorno','4 caras por desniveles'])
    elif n==57:
        a,b,c,e,f=(53,211),(263,211),(263,127),(200,43),(53,43)
        poligono(d,[a,b,c,e,f],agua,oscuro)
        guiones(d,200,43,263,43,violeta,3)
        guiones(d,263,43,263,127,violeta,3)
        etiquetas(d,[(159,236,'10 cm'),(34,138,'8'),(231,34,'3'),(280,88,'4'),(211,105,'5'),(146,154,'74 cm²')])
        nota(d,['Frente pentagonal','Profundidad  12 cm','Anchos  10, 4, 5, 7, 8','Banda  34 × 12 cm²'])
    elif n==58:
        x,y,w=93,35,196
        d.box(x,y,w,w,cielo,0,azul,3)
        p=(x+70,y+w-70)
        for a in [(x,y),(x+w,y),(x+w,y+w),(x,y+w)]:guiones(d,*a,*p,gris)
        d.line(*p,p[0],y,oscuro,3)
        d.line(*p,x+w,p[1],oscuro,3)
        d.line(*p,x,p[1],violeta,3)
        d.line(*p,p[0],y+w,violeta,3)
        punto(d,*p,'P',-16,-8)
        etiquetas(d,[(129,185,'5'),(181,201,'5'),(186,94,'9'),(232,151,'9'),(335,134,'14 cm')])
        nota(d,['Vista superior','Pie de la punta  (5, 5)','Altura vertical  12 cm','Paños  g = 13 o 15 cm'])
    elif n==59:
        for r,f,c in [(99,lila,violeta),(66,cielo,azul),(33,agua,oscuro)]:
            d.dot(166,123,r+2,c)
            d.dot(166,123,r,f)
        d.line(166,123,265,123,tinta,2.3)
        for r in [33,66,99]:
            d.dot(166+r,123,3,tinta)
            rotulo(d,177+r,115,str(r*2//33),tinta,22,17)
        rotulo(d,164,242,'Radios en cm',gris,218,18)
        perfil=[(351,180),(351,120),(391,120),(391,140),(431,140),(431,160),(511,160),(511,140),(551,140),(551,120),(591,120),(591,180)]
        poligono(d,perfil,agua,oscuro)
        rotulo(d,470,77,'Corte central',azul,229)
        etiquetas(d,[(372,108,'3'),(411,129,'2'),(468,151,'1'),(531,129,'2'),(572,108,'3'),(471,217,'Alturas en cm')])
    elif n==60:
        a,b,c,e,f,g=(61,217),(309,217),(309,93),(185,93),(185,31),(61,31)
        poligono(d,[a,b,c,e,f,g],agua,oscuro)
        guiones(d,185,31,309,31,violeta,3)
        guiones(d,309,31,309,93,violeta,3)
        etiquetas(d,[(185,240,'8 cm'),(41,128,'6'),(247,67,'4 cm'),(339,68,'2 cm'),(176,167,'40 cm²')])
        nota(d,['Planta  1:150','Paso real  0,75 m','Altura reducida  1 cm','Maqueta  40 cm³'])


def geo10(codigo):
    n=int(codigo)
    d=SVG(n%5)
    d.box(18,12,684,239,blanco,17)
    if n<=9 or n in (19,21,22,24,30):planos(d,n)
    elif n<=12:mapas(d,n)
    elif n<=18:visuales(d,n)
    elif n<30:trama(d,n)
    elif n<=36:poliedros(d,n)
    elif n<=42:piramides(d,n)
    elif n<=48:revolucion(d,n)
    elif n<=54:compuestos(d,n)
    else:vistas(d,n)
    d.cap(titulos[n])
    return d.out()



titulos = {1: 'El desnivel tiene signo',
 2: 'Una regla que pasa por ambas señales',
 3: 'Qué coordenada permanece fija',
 4: 'El terreno entre el lindero y los ejes',
 5: 'Dos direcciones por una misma marca',
 6: 'Una prolongación llega al cruce',
 7: 'Cruzar la mediatriz con la vía',
 8: 'Una perpendicular y una restricción',
 9: 'El encuentro separa las franjas',
 10: 'Calipuy en la zona UTM 17 sur',
 11: 'Un mismo intervalo de 4,5 km',
 12: 'Diez veces más longitud en la copia',
 13: 'La horizontal nace a la altura de los ojos',
 14: 'Desde el observador hasta la boya',
 15: 'La orilla sirve de base de medición',
 16: 'El desnivel aparece dos veces',
 17: 'El pie divide la distancia conocida',
 18: 'La mirada separa dos desniveles',
 19: 'Cambiar de lado y duplicar distancias',
 20: 'Tres saltos frente a dos',
 21: 'Misma dirección, distinto corte',
 22: 'Recuperar el tamaño y cambiar de sitio',
 23: 'El área determina la magnitud',
 24: 'Dos pares predicen el tercero',
 25: 'Tres esquinas alrededor del punto',
 26: 'Un cuadrado entre cuatro octágonos',
 27: 'El centro y la corona comparten lados',
 28: 'Una media vuelta intercambia A y B',
 29: 'Un mismo recorte en bordes opuestos',
 30: 'Dos saltos generan la trama de centros',
 31: 'Cada arista aparece en dos caras',
 32: 'El ángulo libre permite cerrar una esquina',
 33: 'El cuadrado central queda dentro',
 34: 'La cara y el cuerpo tienen alturas distintas',
 35: 'Del cubo a un octaedro interior',
 36: 'La banda se cierra alrededor del cubo',
 37: 'Del corte central a los paños',
 38: 'Un cubo, seis bases y un centro común',
 39: 'Dos cortes perpendiculares diferentes',
 40: 'De seis triángulos a una pirámide',
 41: 'Prolongar los bordes recupera la punta',
 42: 'Cada nivel aporta su propio espesor',
 43: 'El eje elegido determina el radio',
 44: 'El arco se convierte en la boca',
 45: 'La prolongación recupera el cono menor',
 46: 'Medir la parte curva de una cúpula',
 47: 'El círculo de unión queda oculto',
 48: 'Mover la unión conserva la altura total',
 49: 'Una pirámide sale de la esquina',
 50: 'El arco se extiende a lo largo de la sala',
 51: 'Se pierden dos discos y aparece una pared',
 52: 'La red cuenta solo superficies exteriores',
 53: 'La razón se mide desde la punta',
 54: 'La longitud total incluye dos radios',
 55: 'Las mismas siluetas admiten dos extremos',
 56: 'Cada desnivel deja una pared expuesta',
 57: 'Cinco anchos construyen una banda',
 58: 'La planta localiza el pie de la punta',
 59: 'La planta y el corte se complementan',
 60: 'Un mismo proyecto en tres unidades'}
