"""Modelos y croquis de tercero de secundaria, con medidas y claves de lectura."""
from math import sqrt as raiz, pi
from geometria_secundaria_dos import (
    SVG, tinta, gris, azul, oscuro, violeta, blanco, cielo, agua, lila, arena,
    linea, rotulo, punto, nota, red, tramo, poligono, recto, guiones,
    prisma_recto, arco, regular, radial, figuras_en_plano, marcas
)


def triangulos(d,n):
    if n==1:
        a,b=104,36
        lado=27
        d.box(a,b,7*lado,7*lado,cielo,0,azul,3)
        poligono(d,[(a+x*lado,b+y*lado) for x,y in [(3,0),(7,3),(4,7),(0,4)]],agua,oscuro)
        rotulo(d,144,28,3,azul)
        rotulo(d,239,28,4,azul)
        rotulo(d,199,138,'c²',oscuro,70,28)
        tramo(d,(a+81,b),(a+189,b+81),'c',-14)
        for x,y,u,v in [(104,36,1,1),(293,36,-1,1),(293,225,-1,-1),(104,225,1,-1)]:
            recto(d,x,y,u*12,v*12)
        nota(d,['Lado exterior  3 + 4','Área total  7²','Cuatro piezas  4 × 6','Centro  c²'])
    elif n==3:
        poligono(d,[(70,207),(330,207),(265,51),(135,51)],cielo,azul)
        for x in (135,265):
            guiones(d,x,51,x,207,oscuro)
            recto(d,x,207,11,-11)
        for x,v in [(102,5),(200,10),(298,5)]:rotulo(d,x,232,v)
        rotulo(d,200,42,10)
        rotulo(d,80,130,13)
        rotulo(d,320,130,13)
        rotulo(d,155,134,'h',oscuro)
        nota(d,['Medidas en metros','20 − 10 = 10','10 ÷ 2 = 5','h² + 5² = 13²'])
    elif n in (4,5,6):
        u,v,etiquetas={
            4:(3.6,6.4,['Catetos  6 y 8 dm','AB = 10 dm','6 × 8 = 10 × CH']),
            5:(9,16,['AH = 9 cm','HB = 16 cm','AC² = 25 × 9','BC² = 25 × 16']),
            6:(4,9,['AH = 4 cm','HB = 9 cm','AB = 13 cm','CH² = 4 × 9'])
        }[n]
        k=302/(u+v)
        a,b,h,c=(49,208),(351,208),(49+u*k,208),(49+u*k,208-raiz(u*v)*k)
        if n==6:arco(d,200,208,151,0,180,violeta)
        poligono(d,[a,h,c],cielo,azul)
        poligono(d,[b,h,c],agua,oscuro)
        guiones(d,*h,*c,violeta)
        recto(d,*h,12,-12)
        for p,letra in zip((a,h,b),'AHB'):punto(d,*p,letra,0,24)
        punto(d,*c,'C',0,-10)
        e,f=raiz(u/(u+v)),raiz(v/(u+v))
        d.path(f'M{c[0]-14*e} {c[1]+14*f} l{14*f} {14*e} l{14*e} {-14*f}','none',tinta,2)
        if n==4:
            tramo(d,a,c,6,-16)
            tramo(d,c,b,8,-16)
        else:
            tramo(d,a,h,u,-15)
            tramo(d,h,b,v,-15)
        nota(d,etiquetas)
    elif n==12:
        y=197
        poligono(d,[(51,y),(231,y),(141,y-90*raiz(3))],cielo,azul)
        guiones(d,141,y,141,y-90*raiz(3),oscuro)
        recto(d,141,y,10,-10)
        d.box(270,y-90,90,90,agua,0,oscuro,3)
        d.line(270,y,360,y-90,violeta,3)
        rotulo(d,141,222,'12 cm')
        rotulo(d,315,222,'6 cm')
        rotulo(d,100,185,'60°',azul,50,17)
        rotulo(d,316,184,'45°',oscuro,50,17)
        nota(d,['Altura del equilátero','h² = 12² − 6²','Diagonal del cuadrado','d² = 6² + 6²'])
    else:
        base,altura,oblicuo,letras,datos={
            2:(9,12,15,'APB',['Distancias en cm','PA = 9   •   PB = 12','AB = 15','¿9² + 12² = 15²?']),
            7:(12,5,13,'ACB',['Con referencia en A','Opuesto  5 cm','Adyacente  12 cm','Hipotenusa  13 cm']),
            8:(120,90,150,'',['Cinta  150 cm','sen θ = 3/5','Vertical  150 × 3/5']),
            9:(75,40,85,'',['Recuadro  80 × 38 cm','cos θ = 15/17','Franja  85 cm','¿Supera el límite?']),
            10:(18,1.5,'','',['Maqueta  1 a 20','18 cm de avance','tan θ = 1/12','Desnivel  18 ÷ 12']),
            11:(15,8,17,'ACB',['Modelo proporcional','sen A = 8/17','cos B = 8/17','tan B = 15/8']),
            21:(6,8,10,'',['Desplazamientos','Este  10 × 0,6 m','Norte  10 × 0,8 m','Distancia directa  d'])
        }[n]
        k=min(255/base,151/altura)
        x=191-base*k/2
        y=131+altura*k/2
        a,c,b=(x,y),(x+base*k,y),(x+base*k,y-altura*k)
        if n==9:
            d.box(x,y-38*k,80*k,38*k,lila,0,violeta,3)
        poligono(d,[a,c,b],'none' if n==9 else cielo,azul)
        if n!=2:recto(d,*c,-11,-11)
        if letras:
            for p,v,dx,dy in zip([a,c,b],letras,[-16,15,0],[5,6,-10]):punto(d,*p,v,dx,dy)
        if n in (8,9,10):
            angulo={8:37,9:28,10:5}[n]
            arco(d,*a,35 if n!=10 else 80,0,angulo,violeta,2)
            if n==10:
                d.line(x+109,y-4,x+91,y-54,violeta,1.8)
                rotulo(d,x+87,y-63,'θ',violeta)
            else:rotulo(d,x+68,y-13 if n==8 else y-10,'θ',violeta)
        u,v,w={8:('avance','altura',150),9:('75','h',85),10:('18 cm','h',''),21:('6 m','8 m','d')}.get(n,(base,altura,oblicuo))
        tramo(d,a,c,u,19)
        tramo(d,c,b,v,39 if n==8 else 34 if n==9 else 21)
        if w:tramo(d,b,a,w,19)
        nota(d,datos)


def coordenadas(d,n):
    limites={13:(-4,6,-2,6),14:(-3,4,-1,5),15:(-5,7,-5,7),16:(-4,6,-2,4),
             17:(-4,4,-2,6),18:(-4,5,-2,3),25:(0,7,0,6),26:(0,9,0,7),
             49:(-4,5,-4,4),50:(-1,6,-1,5),51:(-2,6,-1,5),
             52:(-1,7,-1,5),53:(-5,5,-3,3),54:(-2,6,-2,5)}
    s=red(d,*limites[n])

    def poner(p,v,dx=0,dy=-11,color=tinta):
        punto(d,*s(*p),v,dx,dy,color)

    def unir(a,b,color=azul):
        d.line(*s(*a),*s(*b),color,3.5)

    def trazar(a,b,color=gris):
        guiones(d,*s(*a),*s(*b),color)

    def marcar(grupo,fondo=cielo,color=azul):
        poligono(d,[s(*p) for p in grupo],fondo,color,2.8)

    if n==13:
        a,b,h=(-3,-1),(5,5),(5,-1)
        marcar([a,h,b],'none',oscuro)
        unir(a,b,violeta)
        recto(d,*s(*h),-11,-11)
        poner(a,'A',-6,-12)
        poner(b,'B',14,3)
        poner(h,'H',16,5)
        nota(d,['1 unidad = 10 m','AH = 8 unidades','HB = 6 unidades','AB² = 8² + 6²'])
    elif n==14:
        unir((0,0),(2,3))
        unir((0,0),(0,4),oscuro)
        poner((0,0),'O',-16,8)
        poner((2,3),'A',15,5,azul)
        poner((0,4),'B',-14,2,oscuro)
        nota(d,['Medidas en metros','OA² = 2² + 3² = 13','OB² = 0² + 4² = 16','13 < 16'])
    elif n==15:
        d.dot(*s(1,1),80,'none',azul,3)
        unir((4,-5),(4,7),violeta)
        for b in [(4,-3),(4,5)]:
            unir((1,1),b,oscuro)
            d.dot(*s(*b),5,violeta)
        poner((1,1),'C',-11,-10)
        nota(d,['Centro  (1, 1)','Radio  5','Recta  x = 4','Norte  hacia arriba'])
    elif n==16:
        a,b,c,e=(-3,-1),(1,-1),(4,3),(0,3)
        marcar([a,b,c,e],'none')
        unir(a,c,oscuro)
        unir(b,e,violeta)
        poner(a,'A',-16,4)
        poner(b,'B',16,5)
        poner(c,'C',15,4)
        poner(e,'D',-15,1)
        poner((.5,1),'M',22,-24)
        nota(d,['AC y BD se cortan en M','M = (1/2, 1)','AC² = 65','BD² = 17'])
    elif n==17:
        trazar((-2,5),(2,5))
        trazar((2,2),(2,5))
        unir((-2,5),(2,2))
        unir((2,-1),(2,2),oscuro)
        poner((-2,5),'P',-16,5)
        poner((2,2),'Q',15,4)
        d.dot(*s(2,-1),5,oscuro)
        d.dot(*s(2,5),5,blanco,gris,2)
        nota(d,['P = (−2, 5)','Tramo en x = 2','Desde y = −1 hasta 2','Q es el extremo alto'])
    elif n==18:
        marcar([(-2,0),(1,2),(3,-1)],'none')
        poner((-2,0),'A',-11,22)
        poner((1,2),'B')
        poner((3,-1),'C',19,6)
        nota(d,['AB² = 3² + 2²','BC² = 2² + 3²','AC² = 5² + 1²','13 + 13 = 26'])
    elif n==25:
        marcar([(0,0),(6,0),(6,5),(0,5)],'none',gris)
        marcar([(0,0),(6,1),(2,5)],cielo,azul)
        poner((0,0),'A',19,-26)
        poner((6,1),'B',18,6)
        poner((2,5),'C')
        nota(d,['Marco  6 × 5','Recortes  3, 5 y 8','Interior  14 u²','Cada unidad mide 3 m'])
    elif n==26:
        marcar([(2,6),(5,3),(8,6)],lila,violeta)
        marcar([(0,0),(8,0),(8,6),(5,3),(2,6),(0,6)],'none')
        trazar((5,3),(5,6))
        nota(d,['Retiro triangular','Base  6 dm','Altura  3 dm','Lados nuevos  3√2 dm'])
    elif n==49:
        unir((-4,-4),(4,4),oscuro)
        unir((-4,0),(5,0),violeta)
        trazar((3,1),(3,-1))
        trazar((3,-1),(-1,3))
        poner((3,1),'P',15,2,azul)
        poner((3,-1),'Q',14,7,violeta)
        poner((-1,3),'R',-15,3,oscuro)
        nota(d,['P = (3, 1)','Eje x   →   Q = (3, −1)','y = x   →   R = (−1, 3)','Giro antihorario'])
    elif n==50:
        trazar((0,0),(5,5))
        unir((1,2),(4,1))
        unir((4,1),(1,4))
        unir((1,2),(2,1),oscuro)
        unir((2,1),(1,4),oscuro)
        poner((1,2),'P',-16,6)
        poner((1,4),'F',-15,6)
        poner((4,1),'M',17,7,azul)
        poner((2,1),'N',0,23,oscuro)
        nota(d,['P → M → F','M = (4, 1)','P → N → F','N = (2, 1)'])
    elif n==51:
        unir((1,1),(4,2))
        unir((1,1),(0,4),oscuro)
        arco(d,*s(1,1),raiz(10)*32,19,108,violeta,2)
        poner((1,1),'C',14,18)
        poner((4,2),'P',16,5,azul)
        poner((0,4),'Q',-15,6,oscuro)
        nota(d,['P = (4, 2)','Centro  C = (1, 1)','Q = (0, 4)','CP = CQ = √10'])
    elif n==52:
        trazar((0,0),(6,4))
        unir((6,4),(4,3),violeta)
        unir((2,1),(4,3),oscuro)
        poner((2,1),'C',-17,7)
        poner((3,2),'P',15,13,azul)
        poner((4,3),'Q',-12,-12,oscuro)
        poner((6,4),'R',15,4,violeta)
        nota(d,['P → R al duplicar','R + (−2, −1) = Q','Centro  C = (2, 1)','P está entre C y Q'])
    elif n==53:
        trazar((-3,2),(-3,-2))
        trazar((0,-2),(0,2))
        d.arrow(*s(-3,-2),*s(0,-2),azul,3)
        d.arrow(*s(0,2),*s(3,2),oscuro,3)
        poner((-3,2),'P',-15,6)
        poner((0,-2),'Q',16,7,azul)
        poner((3,2),'R',16,6,oscuro)
        nota(d,['P = (−3, 2)','Q = (0, −2)','R = (3, 2)','Avance total  (6, 0)'])
    elif n==54:
        figuras_en_plano(d,s,[[(1,-1),(2,-1),(1,0)],[(2,2),(2,4),(0,2)],[(2,2),(4,2),(2,0)]])
        poner((2,2),'A′',-14,20)
        poner((2,4),'B′',14,-5,violeta)
        poner((4,2),'B″',21,5,oscuro)
        nota(d,['Azul  •  original','Morado  •  con giro','Verde  •  con reflejo','A coincide, B cambia'])


def mapas(d,n):
    if n==19:
        for x,k,fondo,color,escala in [(47,8,cielo,azul,'1 a 25 000'),(202,20,agua,oscuro,'1 a 10 000')]:
            a,b,c=(x,201),(x+6*k,201),(x+6*k,201-8*k)
            poligono(d,[a,b,c],fondo,color,3)
            recto(d,*b,-10,-10)
            punto(d,*a,'A',-12,6,color)
            punto(d,*c,'B',13,1,color)
            rotulo(d,x+3*k,231,escala,color,137,19)
        nota(d,['Primer plano','2,4 cm  •  3,2 cm','Segundo plano','6 cm  •  8 cm'])
    elif n==20:
        for y,letras,tramos,escala,color in [(84,'ABC',[52,212,332],'1 a 10 000',azul),(186,'BCD',[105,165,245],'1 a 20 000',oscuro)]:
            rotulo(d,201,y-38,escala,color)
            d.line(tramos[0],y,tramos[2],y,color,5)
            j=1 if y==84 else 0
            d.line(tramos[j],y,tramos[j+1],y,violeta,8)
            for x,v in zip(tramos,letras):punto(d,x,y,v,0,25)
            for u,v,m in zip(tramos,tramos[1:],['4 cm','3 cm']if y==84 else ['1,5 cm','2 cm']):
                rotulo(d,(u+v)/2,y-10,m,tinta,v-u-3,17)
        nota(d,['AB = 400 m','BC = 300 m','CD = 400 m','BC es el tramo común'])
    elif n==22:
        for x,y,k,escala,fondo,color in [(45,175,20,'100 %',cielo,azul),(178,175,30,'150 %',agua,oscuro)]:
            d.box(x,y-2*k,4*k,2*k,fondo,0,color,3)
            rotulo(d,x+2*k,y+25,escala,color)
            rotulo(d,x+2*k,y-2*k-10,'4 cm'if k==20 else '6 cm',color)
            rotulo(d,x+4*k+27,y-k+6,'2 cm'if k==20 else '3 cm',color,45,17)
        nota(d,['Impresión uniforme','Factor  1,5','Escala nueva  1 a 10 000','600 m por 300 m'])
    elif n==23:
        for y,x,v,color in [(85,58,'A',azul),(161,202,'B',oscuro)]:
            d.line(x,y,x+144,y,color,7)
            rotulo(d,x+72,y-18,v,color)
            for i in range(3):
                d.dot(x+72*i,y,6,color)
                rotulo(d,x+72*i,y+25,790+(x-58)//72*10+10*i,color,58,18)
        guiones(d,202,31,202,189,violeta)
        rotulo(d,202,225,'Distancia en metros',tinta,307,21)
        nota(d,['A mide de 790 a 810 m','B mide de 810 a 830 m','Posible empate a 810 m'])
    elif n==24:
        a,b,o,c,e=(52,162),(52,32),(247,162),(325,214),(325,162)
        poligono(d,[a,b,o],cielo,azul)
        poligono(d,[o,c,e],agua,oscuro)
        for p,v in zip([a,b,o,c,e],'ABOCD'):
            punto(d,*p,v,-16 if v in 'ABO' else 15,25 if v=='O' else 7)
        tramo(d,a,o,'30 m',17)
        tramo(d,o,e,'12 m',-16)
        rotulo(d,354,194,'8 m',oscuro,52,16)
        nota(d,['A, O y D alineados','B, O y C alineados','AB paralelo a DC','AB / 8 = 30 / 12'])


def superficies(d,n):
    if n==27:
        poligono(d,[(47,216),(353,216),(302,46),(98,46)],cielo,azul)
        rotulo(d,200,38,'120 m')
        rotulo(d,200,238,'180 m')
        guiones(d,98,46,98,216)
        recto(d,98,216,12,-12)
        rotulo(d,133,139,'100 m',gris,58,17)
        d.box(166,105.5,68,51,arena,0,violeta,2)
        d.box(174.5,114,51,34,agua,0,oscuro,2)
        nota(d,['Lote  15 000 m²','Poza  30 m por 20 m','Franja de 5 m de ancho','Conjunto  40 m por 30 m'])
    elif n==28:
        a,b,c,m,p=(48,211),(352,211),(200,40),(124,125.5),(276,125.5)
        poligono(d,[a,b,p,m],agua,oscuro)
        poligono(d,[m,p,c],cielo,azul)
        guiones(d,*c,200,211)
        recto(d,200,211,11,-11)
        rotulo(d,165,116,'8 dm',azul,56,17)
        rotulo(d,200,234,'16 dm')
        for y in (98,177):rotulo(d,231,y,'4,5',gris,52,17)
        nota(d,['Altura total  9 dm','Razón de lados  1/2','Razón de áreas  1/4','Franja inferior  3/4'])
    elif n==29:
        d.path('M200 131 L200 35 A96 96 0 1 0 296 131 Z',agua,oscuro,3)
        arco(d,200,131,96,0,90,linea,2)
        recto(d,200,131,13,-13)
        rotulo(d,248,154,'8 cm')
        rotulo(d,168,93,'8 cm')
        rotulo(d,239,96,'90°',gris,66,18)
        nota(d,['Ángulo que queda  270°','Arco  12π cm','Radios  8 + 8 cm','Área  48π cm²'])
    elif n==30:
        for r,fondo,borde in [(72,lila,violeta),(60,agua,oscuro)]:
            d.box(38+72-r,131-r,180+2*r,2*r,fondo,r,borde,3)
        for x in (110,290):
            guiones(d,x,59,x,203)
            d.dot(x,131,4,tinta)
        d.line(110,131,50,131,oscuro,3)
        d.line(290,131,362,131,violeta,3)
        rotulo(d,200,48,'30 m')
        rotulo(d,200,228,'30 m')
        rotulo(d,83,119,'10',oscuro,46,18)
        rotulo(d,318,119,'12',violeta,46,18)
        nota(d,['Radios en metros','Interior  10','Exterior  12','Dos tramos rectos de 30'])


def extruir(d,puntos,ancho,vistas):
    def fondo(i):
        x,y=puntos[i]
        return x+.55*ancho,y-.37*ancho
    for i in vistas:
        j=(i+1)%len(puntos)
        poligono(d,[puntos[i],puntos[j],fondo(j),fondo(i)],lila if puntos[i][0]==puntos[j][0] else agua,violeta if puntos[i][0]==puntos[j][0] else oscuro,2.5)
    poligono(d,puntos,cielo,azul,3)


def prismas(d,n):
    if n==31:
        a,b,c,e=(65,109),(281,109),(335,181),(119,181)
        poligono(d,[a,b,c,e],agua,oscuro)
        guiones(d,119,109,119,181)
        recto(d,119,109,13,13)
        tramo(d,a,b,'12 cm',-17)
        tramo(d,b,c,'5 cm',-26)
        rotulo(d,92,98,'3',tinta,40,16)
        rotulo(d,139,157,'4',tinta,40,16)
        rotulo(d,200,223,'Vista de la base',tinta,242,19)
        nota(d,['Base  (12 × 4) cm²','Lado oblicuo  5 cm','Altura del prisma  10 cm'])
    elif n==32:
        extruir(d,[(79,224),(79,160),(143,112),(207,160),(207,224)],192,[1,2,3])
        guiones(d,79,160,207,160)
        guiones(d,143,112,143,160)
        rotulo(d,125,151,3)
        rotulo(d,143,244,'8 m',tinta,86,18)
        rotulo(d,55,198,4)
        rotulo(d,266,148,'12 m',tinta,73,17)
        nota(d,['Medidas en metros','Pared  4   •   subida  3','Cada faldón  5 por 12','Frente  32 + 12 m²'])
    elif n==33:
        d.box(50,61,96,144,cielo,0,azul,3)
        poligono(d,[(185,205),(245,61),(341,61),(281,205)],agua,oscuro)
        guiones(d,245,61,245,205)
        recto(d,245,205,11,-11)
        rotulo(d,98,141,12)
        rotulo(d,263,141,12)
        rotulo(d,197,131,13)
        rotulo(d,215,225,5)
        rotulo(d,98,225,8)
        rotulo(d,294,51,8)
        nota(d,['Perfiles en cm','Base de cada uno  8 × 6','Altura  √(13² − 5²)','Volumen  48 × 12 cm³'])
    elif n==34:
        puntos=[(61+32*x,214-32*y)for x,y in [(0,0),(0,1),(2,1),(2,2),(4,2),(4,3),(6,3),(6,0)]]
        extruir(d,puntos,160,[1,3,5,6])
        for i in [1,3,5]:
            x,y=puntos[i]
            rotulo(d,x+29,y+22,2,tinta,30,17)
            if i>1:guiones(d,x,y+32,x,214)
        rotulo(d,157,238,'6 cm')
        nota(d,['Un escalón  2 por 1 cm','Altura final  3 cm','Perfil  2 + 4 + 6 cm²','Ancho del prisma  5 cm'])
    elif n==35:
        extruir(d,[(58,216),(58,102),(210,102),(210,216)],190,[1,2])
        d.box(115,140,38,38,blanco,0,oscuro,3)
        guiones(d,115,140,219.5,69.7,oscuro)
        guiones(d,153,178,257.5,107.7,oscuro)
        for x in (219.5,257.5):guiones(d,x,69.7,x,107.7,oscuro)
        for y in (69.7,107.7):guiones(d,219.5,y,257.5,y,oscuro)
        rotulo(d,134,239,'8 cm')
        rotulo(d,40,165,6)
        nota(d,['Bloque  8 × 6 × 10 cm','Túnel  2 × 2 × 10 cm','Dos huecos de 4 cm²','Cuatro paredes internas'])
    elif n==36:
        prisma_recto(d,142,223,42,168,56)
        d.line(142,223,214.8,202.28,oscuro,4)
        d.line(142,223,214.8,34.28,violeta,4)
        rotulo(d,163,243,3,tinta,48,17)
        rotulo(d,228,226,4,tinta,48,17)
        rotulo(d,240,123,12)
        nota(d,['Medidas en dm','Base  3 por 4','Diagonal de base  5','Diagonal espacial  13'])


def elipse(d,x,y,r,h,fondo,borde):
    d.elem('ellipse',cx=x,cy=y,rx=r,ry=h,fill=fondo,stroke=borde,stroke_width=2.5)


def cilindro(d,x,y,r,h,fondo=cielo,borde=azul,vista=.3):
    t=r*vista
    d.path(f'M{x-r} {y-h} V{y} a{r} {t} 0 0 0 {2*r} 0 V{y-h} Z',fondo,borde,2.5)
    elipse(d,x,y-h,r,t,blanco,borde)


def cuerpos(d,n):
    if n==37:
        cilindro(d,125,205,84/pi,168)
        cilindro(d,277,205,168/pi,84,agua,oscuro)
        rotulo(d,125,239,'h = 24',azul,90,18)
        rotulo(d,277,239,'h = 12',oscuro,90,18)
        nota(d,['Cartulina  24 por 12 cm','Azul  •  contorno de 12','Verde  •  contorno de 24','Igual banda lateral'])
    elif n==38:
        k=8
        x=200-5*pi*k
        d.box(x,43,10*pi*k,12*k,cielo,0,azul,3)
        d.dot(200,179,5*k,agua,oscuro,3)
        d.line(200,179,240,179,oscuro,2)
        rotulo(d,200,32,'10π cm')
        rotulo(d,352,97,'12 cm',azul,57,17)
        rotulo(d,215,172,5,oscuro,32,18)
        nota(d,['Banda  (10π × 12) cm²','Un disco de radio 5 cm','Sin tapa ni solape'])
    elif n==39:
        d.box(136,48,128,160,cielo,0,azul,3)
        d.box(137.5,64,125,142.5,agua,0)
        d.line(136,64,264,64,oscuro,3)
        guiones(d,264,64,303,64)
        rotulo(d,200,35,'80 cm')
        rotulo(d,94,133,'1 m')
        rotulo(d,200,141,'90 cm',oscuro)
        rotulo(d,335,68,'10 cm',gris,65,19)
        nota(d,['Corte vertical','Radio  40 cm = 4 dm','Altura útil  9 dm','1 dm³ = 1 L'])
    elif n==40:
        cilindro(d,111,202,30,160)
        cilindro(d,268,202,60,40,agua,oscuro)
        rotulo(d,111,238,'A')
        rotulo(d,268,242,'B')
        rotulo(d,111,133,16,azul)
        rotulo(d,268,204,4,oscuro)
        nota(d,['Dimensiones en cm','A  •  r = 3 y h = 16','B  •  r = 6 y h = 4','Volumen  144π cm³'])
    elif n==41:
        d.dot(200,131,100,cielo,azul,2)
        d.dot(200,131,90,blanco,oscuro,2)
        d.dot(200,131,4,tinta)
        d.line(200,131,300,131,azul,3)
        d.line(200,131,110,131,oscuro,3)
        rotulo(d,156,121,'4,5',oscuro)
        rotulo(d,250,121,'5',azul)
        rotulo(d,200,165,'Radios en cm',gris,150,18)
        nota(d,['Corte transversal','Espesor  0,5 cm','Área  π(5² − 4,5²) cm²','Longitud  40 cm'])
    elif n==42:
        d.path('M73 80 A126 126 0 0 0 325 80 Z',agua,oscuro,3)
        d.line(73,80,325,80,blanco,5)
        guiones(d,73,80,325,80,gris)
        d.line(199,80,325,80,azul,3)
        d.dot(199,80,4,tinta)
        rotulo(d,262,68,'2 dm',azul)
        rotulo(d,199,153,'Sección',oscuro)
        nota(d,['Radio interior  2 dm','Longitud  10 dm','Media banda lateral','Dos semicírculos'])
    elif n==43:
        for x,a in [(74,60),(134,80),(214,100)]:
            d.box(x,87, a,90,cielo,0,azul,2.5)
            rotulo(d,x+a/2,138,a//10)
        for y,z in [(87,27),(177,237)]:
            poligono(d,[(134,y),(214,y),(134,z)],agua,oscuro)
        rotulo(d,324,138,'9',azul)
        nota(d,['Desarrollo en cm','Bandas de altura 9','Anchos  6, 8 y 10','Dos triángulos iguales'])
    elif n==44:
        d.box(40,91,300.6,72,cielo,0,azul,3)
        d.box(322.6,91,18,72,lila,0,violeta,3)
        rotulo(d,190,76,'33,4 cm')
        rotulo(d,181,134,'31,4 cm',azul)
        rotulo(d,360,132,'8',azul)
        d.line(331.6,163,331.6,195,violeta,2)
        rotulo(d,331.6,216,'2 cm',violeta)
        nota(d,['Ancho total  33,4 cm','Solape  2 cm','Contorno  31,4 cm','Altura  8 cm'])
    elif n==45:
        def base(y):
            return [(x,y+(z-y)*.4)for x,z in regular(112,y,63,6,0)]
        a,b=base(77),base(193)
        for i in range(3):
            poligono(d,[a[i],a[i+1],b[i+1],b[i]],cielo if i==1 else lila,azul,2.5)
        poligono(d,a,agua,oscuro,2.5)
        cilindro(d,281,193,63,116,agua,oscuro,.4)
        nota(d,['Prisma hexagonal','6 lados en cada base','Cilindro','Bordes circulares'])
    elif n==46:
        for x,fondo,color in [(77,cielo,azul),(252,agua,oscuro)]:
            d.box(x,133,80,100,fondo,0,color,3)
            if x==77:d.box(x,32,80,80,fondo,0,color,3)
            else:d.dot(x+40,72,40,fondo,color,3)
        rotulo(d,204,80,'8 cm',tinta,76,19)
        rotulo(d,204,190,'10 cm',tinta,76,19)
        nota(d,['Arriba  •  dos plantas','Abajo  •  dos frentes','Prisma  (8 × 8) cm²','Cilindro  π × 4² cm²'])
    elif n==47:
        for j,fila in enumerate([(2,2,1),(1,2,1)]):
            for i,numero in enumerate(fila):
                d.box(80+80*i,53+80*j,80,80,cielo if numero==2 else agua,0,tinta,2)
                rotulo(d,120+80*i,100+80*j,numero)
        rotulo(d,200,42,'Fondo')
        rotulo(d,200,237,'Frente')
        nota(d,['Planta  •  alturas','Frente  2, 2, 1','Perfil  2, 2','Total  9 cubos'])
    elif n==48:
        prisma_recto(d,88,220,156,52,130)
        # La proyección del círculo superior emplea los dos ejes del pedestal.
        x,y=201.75,143.95
        def circunferencia(h):
            return [(x+u+.55*v,y-h-.37*v)for u,v in (radial(0,0,39,k)for k in range(360))]
        base=circunferencia(0)
        cubierta=circunferencia(104)
        izquierda=min(range(360),key=lambda k:base[k][0])
        derecha=max(range(360),key=lambda k:base[k][0])
        poligono(d,base[derecha:]+base[:izquierda+1]+[cubierta[izquierda],cubierta[derecha]],arena,oscuro,2.5)
        poligono(d,cubierta,blanco,oscuro,2.5)
        nota(d,['Dimensiones en cm','Bloque  12 × 10 × 4','Torre  r = 3 y h = 8','Contacto  9π cm²'])


def geometria9(codigo):
    n=int(codigo)
    d=SVG(n%5)
    d.box(18,12,684,239,blanco,17)
    if n<=12 or n==21:triangulos(d,n)
    elif n<=18 or n in (25,26) or n>=49:coordenadas(d,n)
    elif n<=24:mapas(d,n)
    elif n<=30:superficies(d,n)
    elif n<=36:prismas(d,n)
    else:cuerpos(d,n)
    d.cap(titulos[n])
    return d.out()


titulos = {1: 'El área central explica el cuadrado de la hipotenusa',
 2: 'La tercera medida decide si hay perpendicularidad',
 3: 'Dos proyecciones iguales y una altura de 12 m',
 4: 'Dos bases distintas para el mismo banderín',
 5: 'Cada cateto se relaciona con su propia proyección',
 6: 'La perpendicular determina el lado del cuadrado',
 7: 'Tres cocientes desde el ángulo A',
 8: 'La cinta de 150 cm y sus dos componentes',
 9: 'Una franja que cabe solo a lo ancho',
 10: 'La escala conserva la relación entre catetos',
 11: 'Cambiar de vértice intercambia los catetos',
 12: 'Dos construcciones para tres ángulos notables',
 13: 'Dos recorridos entre los mismos módulos',
 14: 'Un empate aparente al redondear',
 15: 'La condición de orientación selecciona un punto',
 16: 'Las dos diagonales pasan por el mismo punto medio',
 17: 'La perpendicular queda fuera del tramo disponible',
 18: 'Una esquina recta con los dos catetos oblicuos',
 19: 'La misma distancia en dos planos ficticios',
 20: 'BC se dibuja dos veces y se recorre una',
 21: 'Diez pasos de cada persona producen catetos distintos',
 22: 'El terreno mantiene sus 18 hectáreas',
 23: 'Los dos intervalos admiten una igualdad',
 24: 'Dos paralelas y un punto de cruce',
 25: 'Tres recortes alrededor de un triángulo oblicuo',
 26: 'Dos bordes nuevos sustituyen un tramo de 6 dm',
 27: 'Un solo descuento para la poza y su franja',
 28: 'La mitad de la altura y la cuarta parte del área',
 29: 'Tres cuartos de disco y dos radios de borde',
 30: 'El ancho de la franja cambia ambos radios',
 31: 'Una altura se mide dentro de la base',
 32: 'El frente pentagonal se repite a lo largo del pabellón',
 33: 'Perfiles de dos prismas de la misma altura',
 34: 'El perfil escalonado sirve como base del prisma',
 35: 'Dos aberturas y cuatro paredes nuevas',
 36: 'Dos aplicaciones de Pitágoras en una caja',
 37: 'La misma cartulina en dos orientaciones',
 38: 'Un rectángulo y un disco para el portalápices',
 39: 'Hasta la marca quedan nueve decímetros útiles',
 40: 'Dos cilindros con la misma capacidad',
 41: 'Un diámetro atraviesa las dos paredes',
 42: 'La abertura superior se deja sin cubrir',
 43: 'Del perfil triangular al desarrollo de cinco caras',
 44: 'La tira de unión se descuenta antes de hallar el diámetro',
 45: 'Bases poligonales frente a bases circulares',
 46: 'Igual frente, igual perfil, distinta vista superior',
 47: 'La planta numerada permite reconstruir las vistas',
 48: 'Una superficie común queda oculta en cada sólido',
 49: 'Dos ejes con 45° de separación producen un giro de 90°',
 50: 'Dos caminos con el mismo punto de llegada',
 51: 'Un giro con centro C conserva las distancias a C',
 52: 'El centro de la ampliación queda fijo',
 53: 'Dos ciclos devuelven la altura y suman los avances',
 54: 'La misma área admite distintas posiciones'}
