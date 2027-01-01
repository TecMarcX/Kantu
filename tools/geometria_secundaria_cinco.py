"""Construcciones, mapas y cuerpos geométricos para quinto de secundaria."""
from math import sqrt as raiz, sin, cos, radians as radianes, hypot as distancia, atan2 as direccion, degrees as grados
from geometria_secundaria_dos import (
    SVG, tinta, gris, azul, oscuro, violeta, blanco, cielo, agua, lila, arena,
    linea, rotulo, punto, nota, red, tramo, poligono, recto, guiones,
    prisma_recto, arco, regular, radial, marcas, rojo, rosa, abanico
)
from geometria_secundaria_tres import elipse, cilindro
from geometria_secundaria_cuatro import contorno, etiquetas


def segmento(d,a,b,color=azul,ancho=3):
    d.line(*a,*b,color,ancho)


def letra(d,lugares):
    for a,t,x,y in lugares:
        punto(d,*a,t,x,y)


def esquina(d,p,a,b,lado=11):
    def vecino(q):
        f=lado/distancia(q[0]-p[0],q[1]-p[1])
        return p[0]+f*(q[0]-p[0]),p[1]+f*(q[1]-p[1])
    u,v=vecino(a),vecino(b)
    contorno(d,[u,(u[0]+v[0]-p[0],u[1]+v[1]-p[1]),v],tinta,2)


def productos(d,n):
    if n<=3:
        m,k,u,v,l=[(9,16,60,207,12),(8,10,57,212,16),(5,9,62,217,20)][n-1]
        a,h,b=(u,v),(u+l*m,v),(u+l*(m+k),v)
        c=(h[0],v-l*raiz(m*k))
        if n==3:arco(d,202,v,140,0,180,oscuro,3)
        poligono(d,[a,h,c],cielo,azul)
        poligono(d,[b,h,c],lila,violeta)
        segmento(d,h,c,oscuro)
        esquina(d,c,a,b)
        recto(d,*h,13,-13)
        letra(d,[(a,'A',-16,7),(b,'B',17,6),(c,'C',0,-11),(h,'H',0,25)])
        tramo(d,a,h,str(m),17)
        tramo(d,h,b,str(k),17)
        if n==1:
            tramo(d,a,c,'15',-20)
            tramo(d,c,b,'20',-19)
            nota(d,['AB = 25 cm','AH = 15²/25','BH = 20²/25','CH = 12 cm'])
        if n==2:
            nota(d,['Base de 18 cm','CH² = 8 × 10','9² supera 80','CH = 4√5 cm'])
        if n==3:
            punto(d,202,v,'O',0,25,oscuro)
            guiones(d,202,v,*c,oscuro,2)
            nota(d,['Radio de 7 cm','OH = 2 cm','CH² = 7² − 2²','CH² = 5 × 9'])
    elif n==4:
        o,h,a,b,c=(200,213),(200,77),(98,77),(302,77),(200,43)
        poligono(d,[a,o,b],cielo,azul)
        arco(d,200,213,170,26,154,azul,3)
        segmento(d,o,h,gris,2)
        segmento(d,h,c,violeta,5)
        recto(d,*h,12,12)
        letra(d,[(o,'O',0,26),(a,'A',-17,1),(b,'B',17,1),(h,'H',-14,24)])
        etiquetas(d,[(145,100,'12'),(220,66,'4'),(181,161,'16'),(274,151,'20')])
        nota(d,['Medidas en cm','AH = AB/2','R² = 12² + (R − 4)²','R = 20'])
    elif n==5:
        o=(205,131)
        d.dot(*o,91,cielo,azul,3)
        a,b,c,e,p=(114,131),(296,131),(170,47),(170,215),(170,131)
        segmento(d,a,b)
        segmento(d,c,e,violeta)
        recto(d,*p,11,-11)
        letra(d,[(a,'A',-19,5),(b,'B',19,5),(c,'C',-19,-7),(e,'D',-15,20),(p,'P',-13,24)])
        punto(d,*o,'O',0,24,oscuro)
        etiquetas(d,[(142,119,'4'),(240,118,'9'),(154,95,'6'),(152,182,'6')])
        nota(d,['Longitudes en cm','PA × PB = 36','PC × PD = 36','CD = 12'])
    elif n==6:
        o,p,a,b=(245,153),(50,153),(170,153),(320,153)
        t=(245-75*75/195,153-75*180/195)
        d.dot(*o,75,cielo,azul,3)
        segmento(d,p,b)
        segmento(d,t,o,oscuro)
        segmento(d,p,t,violeta,4)
        esquina(d,t,p,o)
        letra(d,[(o,'O',0,23),(p,'P',-16,7),(t,'T',-4,-13),(a,'A',0,25),(b,'B',19,7)])
        etiquetas(d,[(109,177,'4 cm'),(278,140,'5 cm'),(117,101,'6 cm')])
        nota(d,['Escala 1 a 200','PB = 4 + 5','PT² = 4 × 9','PT real = 12 m'])

def circulos(d,n):
    if n in (7,8,12):
        o=(198,132)
        r=88 if n==7 else (89 if n==8 else 93)
        if n==12:poligono(d,regular(*o,r/cos(radianes(30)),6,30),arena,violeta)
        d.dot(*o,r,cielo,azul,3)
        def borde(x):return radial(*o,r,x)
        if n==7:
            a,b,c,e=map(borde,[38,142,270,90])
            contorno(d,[a,c,b],oscuro)
            contorno(d,[a,e,b],violeta)
            guiones(d,*a,*b)
            arco(d,*o,r,38,142,rojo,4)
            letra(d,[(a,'A',18,0),(b,'B',-18,0),(c,'C',0,23),(e,'D',0,-11)])
            etiquetas(d,[(198,171,'52°'),(198,102,'128°')])
            nota(d,['Arco AB menor 104°','Arco AB mayor 256°','C y D en lados opuestos'])
        elif n==8:
            a,b,c,e=map(borde,[0,65,200,285])
            poligono(d,[a,b,c,e],agua,oscuro)
            marcas(d,[a,b,c,e],'ABCD',tinta,20)
            for v,t,z in [(0,'110°',.51),(65,'80°',.65),(200,'70°',.57),(285,'100°',.6)]:
                x,y=radial(*o,r*z,v)
                rotulo(d,x,y+6,t,tinta,54,18)
            nota(d,['A + C = 180°','B + D = 180°','Cuadrilátero cíclico'])
        else:
            poligono(d,regular(*o,r,6,0),agua,oscuro)
            segmento(d,o,borde(0),tinta)
            segmento(d,o,borde(60),tinta)
            recto(d,*borde(0),-10,-10)
            etiquetas(d,[(239,155,'6 cm'),(196,101,'60°')])
            nota(d,['Hexágono interior','Lado = radio','Hexágono exterior','Apotema = radio'])
    elif n==9:
        o,m,p=(140,132),(233,132),(326,132)
        d.dot(*o,93,cielo,azul,3)
        d.dot(*m,93,'none',violeta,3)
        for t,v,s in [(radial(*o,93,60),'T',-11),(radial(*o,93,-60),'U',26)]:
            contorno(d,[o,t,p],oscuro)
            esquina(d,t,p,o)
            punto(d,*t,v,0,s)
        segmento(d,o,p,gris,2)
        letra(d,[(o,'O',-15,6),(m,'M',-19,32),(p,'P',17,7)])
        etiquetas(d,[(264,121,'30°'),(264,157,'30°')],17)
        nota(d,['OP = 10 cm','Dos radios de 5 cm','PT = PU = 5√3 cm','Apertura de 60°'])
    elif n==10:
        a,b,c,i=(85,218),(295,218),(160,38),(175,158)
        poligono(d,[a,b,c],cielo,azul)
        d.dot(*i,60,agua,oscuro,3)
        for v in (a,b,c):guiones(d,*v,*i,violeta,2)
        segmento(d,i,(175,218),oscuro)
        recto(d,175,218,11,-11)
        punto(d,*i,'I',14,2)
        tramo(d,a,b,'14 cm')
        tramo(d,a,c,'13 cm',-31)
        tramo(d,c,b,'15 cm',-33)
        rotulo(d,157,195,'4',oscuro)
        nota(d,['Área de 84 cm²','s = 21 cm','Radio de 4 cm','Diámetro de 8 cm'])
    elif n==11:
        o,a,b,c=(196,142),(120,85),(272,85),(196,47)
        d.dot(*o,95,cielo,azul,3)
        poligono(d,[a,b,c],agua,oscuro)
        guiones(d,196,29,196,224)
        contorno(d,[a,o,b],violeta)
        letra(d,[(a,'A',-20,1),(b,'B',20,1),(c,'C',17,-6),(o,'O',0,24)])
        recto(d,196,85,11,11)
        etiquetas(d,[(213,118,'3'),(138,136,'5'),(250,136,'5')])
        nota(d,['Coordenadas en m','Base de 8 m','C(0, 2)','O(0, −3)'])

def plano(x,y,k):
    return lambda a,b:(x+k*a,y-k*b)


def ejes(d,s,a,b,c,e,origen=True):
    d.arrow(*s(a,0),*s(b,0),gris,2.3)
    d.arrow(*s(0,c),*s(0,e),gris,2.3)
    x,y=s(b,0)
    rotulo(d,x+14,y+6,'x',tinta,36,18)
    x,y=s(0,e)
    rotulo(d,x-16,y+7,'y',tinta,36,18)
    if origen:
        x,y=s(0,0)
        rotulo(d,x-14,y+19,'0',gris,25,16)


def regiones(d,n):
    if n==13:
        s=plano(57,219,.98)
        o,p,q=s(120,110),s(165,170),s(180,160)
        d.dot(*o,75*.98,agua,oscuro,3)
        ejes(d,s,-12,285,-10,195)
        guiones(d,*o,*s(120,0))
        guiones(d,*o,*s(0,110))
        segmento(d,o,p)
        segmento(d,o,q,violeta)
        letra(d,[(o,'C',-14,-7),(p,'P',-5,-14),(q,'Q',18,10)])
        etiquetas(d,[(175,242,'120'),(37,116,'110')],16)
        nota(d,['Radio de 75 cm','C(120, 110)','P en el borde','Q fuera del disco'])
    elif n==14:
        s=plano(150,85,15)
        d.box(*s(-2,4),180,180,lila,0,violeta,2)
        d.dot(*s(4,-3),90,'none',azul,3)
        ejes(d,s,-6,13,-9,3.6,False)
        arco(d,*s(4,-3),90,237,303,rojo,5)
        punto(d,*s(4,-3),'C',0,-11)
        etiquetas(d,[(210,243,'y = −9'),(361,207,'y = −8')],17)
        nota(d,['Centro (4, −3)','Radio de 6 cm','Ventana hasta −8','Falta 1 cm abajo'])
    elif n==15:
        s=plano(64,191,17)
        d.dot(*s(5,4),85,cielo,azul,3)
        ejes(d,s,-1,16,-2,10,False)
        a,p,b,f=[s(x,7)for x in (1,3,9,12)]
        guiones(d,*a,*p,gris,3)
        segmento(d,p,b,oscuro,6)
        d.arrow(*b,*f,violeta,4)
        punto(d,*s(5,4),'C',0,24)
        for v,t,dy in [(a,'1',-12),(p,'3',25),(b,'9',-12),(f,'12',-12)]:punto(d,*v,t,0,dy)
        rotulo(d,312,a[1]+5,'y = 7',tinta,86,19)
        nota(d,['Cruces en 1 y 9','Ruta desde 3 hasta 12','Dentro de 3 a 9','6 × 20 m = 120 m'])
    elif n==16:
        s=plano(138,160,17)
        d.dot(*s(1,2),85,cielo,azul,3)
        ejes(d,s,-5,12,-4,8,False)
        c,t,a=map(lambda v:s(*v),[(1,2),(4,6),(8,3)])
        segmento(d,c,t)
        segmento(d,s(2,7.5),s(10,1.5),violeta)
        esquina(d,t,c,a)
        letra(d,[(c,'C',16,9),(t,'T',9,-13),(a,'A',14,-9)])
        nota(d,['C(1, 2) y T(4, 6)','A(8, 3)','3x + 4y = 36','CT perpendicular a TA'])
    elif n==17:
        s=plano(118,131,16)
        a,b,p,q=s(0,0),s(8,0),s(4,3),s(4,-3)
        d.dot(*a,85,cielo,azul,3)
        d.dot(*b,85,'none',oscuro,3)
        segmento(d,a,b,gris,2)
        guiones(d,*s(4,-5.1),*s(4,5.1),violeta,3)
        contorno(d,[a,p,b,q,a],violeta)
        letra(d,[(a,'A',-17,6),(b,'B',17,6)])
        etiquetas(d,[(210,41,'(4, 3)'),(212,232,'(4, −3)'),(147,122,'4'),(217,122,'4')],17)
        d.arrow(349,179,349,89,oscuro,3)
        rotulo(d,349,74,'N',oscuro)
        nota(d,['Ambos radios de 5 m','AB = 8 m','Dos cruces en x = 4','Norte hacia arriba'])
    elif n==18:
        s=plano(184,133,17)
        for r in [51,85]:d.dot(*s(0,0),r,'none',linea,2)
        puntos=[radial(*s(0,0),85,a)for a in range(91)]+[radial(*s(0,0),51,a)for a in range(90,-1,-1)]
        poligono(d,puntos,agua,oscuro)
        ejes(d,s,-7,8,-6,6)
        a,b=s(3,4),s(-4,1)
        segmento(d,s(0,0),a,violeta,2)
        letra(d,[(a,'P',14,-10),(b,'Q',14,-9)])
        etiquetas(d,[(222,157,'3'),(282,157,'5')],17)
        nota(d,['Centro (0, 0)','P(3, 4) admitido','Q(−4, 1) excluido','Área de 4π cm²'])

def curva(d,s,f,x1,x2,color=azul,invertida=False):
    xs=[x1+(x2-x1)*k/120 for k in range(121)]
    contorno(d,[s(f(x),x) if invertida else s(x,f(x)) for x in xs],color,3.5)


def conicas(d,n):
    if n==19:
        s=plano(196,158,25)
        ejes(d,s,-6.2,6.4,-3,5.2,False)
        segmento(d,s(-6,-2),s(6,-2),violeta)
        curva(d,s,lambda x:x*x/8,-6,6)
        a,b,f=s(-4,2),s(4,2),s(0,2)
        contorno(d,[a,b,s(4,-2)],oscuro)
        recto(d,*s(4,-2),-12,-12)
        letra(d,[(a,'A',-11,25),(b,'P',-12,-13),(f,'F',-16,-11)])
        etiquetas(d,[(251,96,'4 m'),(325,190,'4 m'),(125,233,'y = −2')])
        nota(d,['F(0, 2)','x² = 8y','A(−4, 2)','P(4, 2)'])
    elif n==20:
        s=plano(136,170,21)
        ejes(d,s,-4.8,11.3,-2.8,6.8)
        segmento(d,s(-4,-2),s(10,-2),violeta)
        curva(d,s,lambda x:(x-3)**2/12+1,-4.7,10.7)
        guiones(d,*s(3,6.4),*s(3,-2),oscuro,2)
        segmento(d,s(-3,4),s(9,4),oscuro)
        letra(d,[(s(3,1),'V',17,-8),(s(3,4),'F',16,-9),(s(-3,4),'A',-15,20),(s(9,4),'B',17,19)])
        etiquetas(d,[(207,237,'y = −2'),(216,189,'3')])
        nota(d,['V(3, 1) y F(3, 4)','Eje vertical x = 3','A(−3, 4) y B(9, 4)','AB = 12 cm'])
    elif n==21:
        s=plano(201,211,19)
        d.box(*s(-5,5),190,95,agua,0,oscuro,3)
        segmento(d,s(-8.8,0),s(8.8,0),gris,3)
        guiones(d,*s(0,5),*s(0,9))
        curva(d,s,lambda x:8-x*x/8,-8,8)
        for u in [-5,5]:d.dot(*s(u,5),8,'none',rojo,3)
        etiquetas(d,[(200,162,'10 × 5 cm'),(49,238,'−8'),(352,238,'8'),(202,238,'0'),(228,47,'8')])
        nota(d,['Perfil y = 8 − x²/8','Altura en x = 5','4,875 cm < 5 cm','Sobresalen las esquinas'])
    elif n==22:
        s=plano(125,130,15)
        ejes(d,s,-4,13,-7,7,False)
        segmento(d,s(-2.25,-6.5),s(-2.25,6.5),violeta)
        curva(d,s,lambda y:y*y/9,-6,6,azul,True)
        segmento(d,s(4,-6),s(4,6),oscuro)
        segmento(d,s(1,-3),s(1,3),violeta)
        punto(d,*s(2.25,0),'F',0,25)
        etiquetas(d,[(209,48,'6'),(209,226,'−6'),(255,106,'Boca de 12 cm'),(250,178,'x = 4')],18)
        nota(d,['Vértice (0, 0)','Perfil y² = 9x','Foco (9/4, 0)','En x = 1, ancho 6 cm'])
    elif n==23:
        s=lambda x,y:(181+x*41,199-y*16)
        ejes(d,s,-3.6,4.45,-2.6,10.7)
        curva(d,s,lambda x:x*x,-3.2,3.2)
        segmento(d,s(.5,-2),s(3.5,10),oscuro,3)
        guiones(d,*s(.25,-2),*s(3.25,10),violeta,3)
        for x,t,dx,dy,c in [(1,'A',23,43,violeta),(2,'T',23,1,oscuro),(3,'B',33,18,violeta)]:
            punto(d,*s(x,x*x),t,dx,dy,c)
        etiquetas(d,[(94,185,'y = x²')],18)
        nota(d,['T(2, 4) es el contacto','Al subir una unidad','A(1, 1) y B(3, 9)','Escalas distintas'])
    elif n==24:
        s=plano(201,207,16)
        segmento(d,s(-10.6,0),s(10.6,0),gris)
        arco(d,201,207,160,0,180,oscuro,4)
        curva(d,s,lambda x:10-x*x/10,-10,10,violeta)
        guiones(d,*s(0,0),*s(0,10))
        guiones(d,*s(6,0),*s(6,6.4))
        segmento(d,s(6,6.4),s(6,8),rojo,4)
        for y in (6.4,8):d.dot(*s(6,y),4,rojo)
        etiquetas(d,[(40,233,'−10'),(361,233,'10'),(200,233,'0'),(296,233,'6'),(200,37,'10'),(326,58,'8'),(268,123,'6,4')])
        nota(d,['Medición en x = 6','Semicírculo de 8 cm','Parábola de 6,4 cm','Diferencia de 1,6 cm'])

def distancias(d,n):
    if n==25:
        a,b,c=(116,202),(206,202-90*raiz(3)),(296,202)
        d.arrow(116,206,116,54,gris,3)
        d.arrow(*a,*b,azul,4)
        d.arrow(*b,*c,oscuro,4)
        guiones(d,*a,*c,violeta,3)
        guiones(d,*b,(a[0]+c[0])/2,205)
        arco(d,*a,55,60,90,violeta,2)
        etiquetas(d,[(116,42,'N'),(134,136,'30°'),(206,230,'2 km al este'),(271,113,'2 km'),(141,94,'2 km')],18)
        nota(d,['Azimut desde el norte','Rumbos 30° y 150°','Recorrido 4 km','Desplazamiento 2 km'])
    elif n==26:
        a,b,c,h=(62,70),(302,113.2),(302,127.6),(302,70)
        poligono(d,[a,b,h],cielo,azul)
        segmento(d,b,c,violeta,4)
        segmento(d,(235,b[1]),(354,b[1]),oscuro,2)
        guiones(d,*c,381,c[1],violeta,2)
        recto(d,*h,-12,12)
        etiquetas(d,[(76,48,'4510 m'),(203,58,'200 m'),(350,99,'36 m'),(195,143,'4474 m'),(329,160,'4462 m')])
        d.lines(199,206,'Los 12 m bajo la superficie pertenecen al modelo.',330,53,18,tinta,True,2)
        nota(d,['Superficie de Llaca','4474 m s. n. m.','Modelo de aula','36 + 12 = 48 m'])
    elif n==27:
        a=(131,186)
        b,c=radial(*a,145,120),radial(*a,145*5/3,0)
        poligono(d,[a,b,c],cielo,azul)
        segmento(d,b,c,oscuro,5)
        arco(d,*a,36,0,120,violeta,3)
        etiquetas(d,[(170,148,'120°'),(63,139,'3 km'),(266,212,'5 km'),(250,98,'7 km'),(136,235,'Plaza')])
        nota(d,['cos 120° = −1/2','c² = 34 + 15','Distancia de 7 km','Vía la plaza 8 km'])
    elif n==28:
        a,b=(59,216),(324,216)
        u=265*raiz(3)/(1+raiz(3))
        c,h=(59+u,216-u),(59+u,216)
        poligono(d,[a,b,c],cielo,azul)
        segmento(d,c,h,oscuro,3)
        recto(d,*h,13,-13)
        marcas(d,[a,b,c],'ABC')
        arco(d,*a,37,0,45,violeta,3)
        arco(d,*b,34,120,180,violeta,3)
        etiquetas(d,[(114,202,'45°'),(277,198,'60°'),(192,239,'100 m'),(175,172,'63,4 m')],18)
        nota(d,['En C se forman 75°','AC mide unos 89,7 m','Altura de unos 63,4 m'])
    elif n==29:
        a,b=(67,143),(197,143)
        c,f,h=[radial(*a,13*k,30)for k in (5*raiz(3)-2*raiz(6),5*raiz(3)+2*raiz(6),5*raiz(3))]
        d.dot(*b,91,cielo,azul,3)
        segmento(d,a,b)
        segmento(d,a,radial(*a,221,30),oscuro)
        guiones(d,*b,*h,violeta,3)
        esquina(d,h,b,c)
        contorno(d,[c,b,f],violeta)
        letra(d,[(a,'A',-15,9),(b,'B',3,26),(c,'U',-18,-9),(f,'V',1,-17),(h,'H',-10,-31)])
        etiquetas(d,[(141,168,'10'),(118,119,'7'),(236,108,'7'),(300,210,'en m')],17)
        nota(d,['Rayo a 30° de AB','BH = 5 m','Radio de 7 m','C puede ser U o V'])
    elif n==30:
        s=plano(98,131,17)
        a,b,c,p=s(1,3),s(7,5),s(7,-5),s(3.25,0)
        segmento(d,s(-2,0),s(14,0),gris,2)
        segmento(d,s(2,0),s(5,0),oscuro,8)
        guiones(d,*b,*c,gris,2)
        guiones(d,*p,*c,violeta,3)
        contorno(d,[a,p,b],azul,4)
        letra(d,[(a,'A',-4,-13),(b,'B',23,0),(c,'B′',23,5),(p,'P',-10,28)])
        etiquetas(d,[(192,153,'5'),(114,153,'2'),(307,119,'Mostrador')],17)
        nota(d,['B(7, 5) → B′(7, −5)','P con x = 3,25','PB = PB′','Trayecto de 10 m'])

def cartografia(d,n):
    if n==31:
        for i,(y,k,a,b) in enumerate([(71,16,'4 cm','13 cm'),(176,24,'6 cm','19,5 cm')]):
            x=60
            rotulo(d,197,y-26,['Copia A','Copia B'][i],tinta,150,20)
            segmento(d,(x,y),(x+13*k,y),azul,7)
            for j in range(4):
                d.box(x+j*k,y+18,k,12,tinta if j%2==0 else blanco,0,tinta,1)
            rotulo(d,x+2*k,y+51,a,tinta,85,17)
            rotulo(d,x+10.3*k,y+29,b,azul,102,19)
        nota(d,['Barra de 20 m','13/4 = 19,5/6','3,25 barras = 65 m'])
    elif n==32:
        s=plano(52,91,100)
        alturas=[.2,.4,.6,.4]
        for k in range(3):
            poligono(d,[s(k,0),s(k+1,0),s(k+1,-alturas[k+1]),s(k,-alturas[k])],[cielo,agua,lila][k],tinta,2)
        for i,a in enumerate(alturas):
            rotulo(d,52+100*i,71,f'{i} m',tinta,63,19)
            rotulo(d,52+100*i,117+100*a,str(a).replace('.',','),oscuro,50,18)
        segmento(d,(52,205),(152,205),tinta,5)
        etiquetas(d,[(102,231,'1 m'),(277,218,'Espesores en m')],18)
        nota(d,['Perfil de práctica','Ancho de 3 m','Suma de trapecios','1,3 m² de sección'])
    elif n==33:
        s=plano(86,214,33)
        v=[s(*p)for p in [(0,0),(6,0),(6,5),(3,3),(0,5)]]
        poligono(d,v,cielo,azul)
        poligono(d,v[2:],rosa,violeta,3)
        for i in range(1,6):guiones(d,*s(i,0),*s(i,5),linea,1.7)
        for i in range(1,5):guiones(d,*s(0,i),*s(6,i),linea,1.7)
        letra(d,[(v[0],'A',-17,9),(v[1],'B',17,9),(v[2],'C',18,0),(v[3],'D',0,24),(v[4],'E',-17,0)])
        etiquetas(d,[(185,77,'6 u²'),(185,180,'24 u²'),(185,240,'1 unidad = 20 m')])
        nota(d,['Rectángulo 6 × 5','Menos 6 del entrante','24 × 400 m²','Resultado 0,96 ha'])
    elif n==34:
        for y,a,b,c in [(85,12,17,oscuro),(149,16,20,azul)]:
            for i in range(11,22):
                x=44+(i-9)*27
                d.line(x,y-12,x,y+12,linea,2)
            segmento(d,(44+(a-9)*27,y),(44+(b-9)*27,y),c,10)
            for k in [a,b]:
                x=44+(k-9)*27
                d.dot(x,y,7,c)
                rotulo(d,x,y+(-20 if y==85 else 36),str(k),c,57,21)
        for i in (16,17):
            x=44+(i-9)*27
            guiones(d,x,89,x,145,violeta,2)
        etiquetas(d,[(66,93,'A'),(63,157,'B'),(206,223,'De 16 a 17 ha')],19)
        nota(d,['Cotas en hectáreas','A entre 12 y 17','B entre 16 y 20','B − A de −1 a 8'])
    elif n==35:
        for i,(k,t)in enumerate([(13.5,'1 a 60 000'),(18,'1 a 45 000')]):
            y=82+95*i
            d.box(54,y-20,15*17,40,lila,3)
            segmento(d,(54,y),(54+17*k,y),azul if i==0 else violeta,9)
            rotulo(d,174,y-32,t,tinta,158,20)
            rotulo(d,186,y+36,['13,5 cm','18 cm'][i],tinta,155,18)
        guiones(d,309,28,309,215,rojo,3)
        rotulo(d,309,236,'Límite de 15 cm',rojo,160,18)
        nota(d,['Franja de 8,1 km','Detalle de 90 m','1,5 mm en la general','2 mm en la ampliación'])
    elif n==36:
        e,a,b,p=(75,125),(211,44),(211,206),(347,125)
        for x,y,t,c,dx,dy in [(e,a,'18',gris,-17,-9),(e,b,'23',oscuro,-9,24),(a,b,'10',oscuro,23,7),(a,p,'14',oscuro,17,-9),(b,p,'22',gris,17,24)]:
            segmento(d,x,y,c,5 if c==oscuro else 2)
            rotulo(d,(x[0]+y[0])/2+dx,(x[1]+y[1])/2+dy,t,tinta,47,19)
        for v,t in zip((e,a,b,p),'EABP'):
            d.dot(*v,18,azul)
            rotulo(d,v[0],v[1]+7,t,blanco,27,20)
        rotulo(d,201,245,'Red sin escala · medidas en m',gris,336,17)
        nota(d,['E → A → B → P','50 m','E → B → A → P','47 m'])

def motivos(d,n):
    if n==37:
        s=plano(62,201,40)
        for i,t in [(2,'x = 2'),(5,'x = 5')]:
            guiones(d,*s(i,0),*s(i,3.8),gris,3)
            rotulo(d,*s(i,4.1),t,tinta,85,18)
        for i,k,f,c in [(0,1,cielo,azul),(4,-1,lila,violeta),(6,1,agua,oscuro)]:
            poligono(d,[s(i,2),s(i+k,2.5),s(i,0.4)],f,c)
            punto(d,*s(i,2),str(i),0,95)
        d.arrow(66,70,218,70,violeta,3)
        d.arrow(228,70,298,70,oscuro,3)
        nota(d,['Se conserva y = 2','Primero 0 pasa a 4','Luego 4 pasa a 6','Avance de 6 unidades'])
    elif n==38:
        s=plano(118,164,26)
        ejes(d,s,-2.5,8.5,-2.8,5.1)
        guiones(d,*s(-2,-2),*s(5,5),gris,2)
        for a,b,t,dx,dy,c in [((4,1),(3,2),'P',18,-3,azul),((4,-1),(3,-2),'R',18,11,violeta),((-1,4),(-2,3),'S',-9,-14,oscuro)]:
            segmento(d,s(*a),s(*b),c,6)
            punto(d,*s(*a),t,dx,dy,c)
            d.dot(*s(*b),5,c)
        rotulo(d,293,44,'y = x',gris,82,18)
        nota(d,['Marca P(4, 1)','Reflejo R(4, −1)','Reflejo S(−1, 4)','Giro antihorario de 90°'])
    elif n==39:
        s=plano(38,130,30)
        guiones(d,*s(0,0),*s(11.5,0),gris,2)
        for i in range(4):
            k=(-1)**i
            x=1+3*i
            v=[s(x+u,k*y)for u,y in [(0,2),(.85,2.5),(1.45,1.2),(.65,1.4),(-.42,1.4)]]
            poligono(d,v,[cielo,lila][i%2],[azul,violeta][i%2])
            d.dot(*s(x,2*k),5,oscuro)
            rotulo(d,*s(x,-.76*k-.18),str(x),tinta,55,17)
        d.arrow(68,33,248,33,oscuro,3)
        rotulo(d,206,236,'Abscisas de las cuatro marcas',gris,340,18)
        nota(d,['Ordenadas 2 y −2','G(x, y) = (x + 3, −y)','Dos pasos suman 6'])
    elif n==40:
        s=plano(56,189,33)
        ejes(d,s,-.5,9.7,-1.2,4.8,False)
        a,b,c,e,f=[s(*p)for p in [(1,2),(2,4),(4,1),(5,3),(8,2)]]
        contorno(d,[a,b,e],azul,3)
        contorno(d,[a,c,f],violeta,3)
        guiones(d,*e,*f,oscuro,3)
        for p,t,x,y in [(a,'(1, 2)',44,-8),(b,'(2, 4)',0,-13),(c,'(4, 1)',-3,23),(e,'(5, 3)',22,-13),(f,'(8, 2)',9,-12)]:
            punto(d,*p,t,x,y)
        nota(d,['Origen fijo','Factor 2','Traslado (3, −1)','Resultados separados'])
    elif n==41:
        s=plano(44,239,32)
        guiones(d,*s(5,.2),*s(5,6),violeta,3)
        rotulo(d,204,37,'x = 5',violeta)
        for x,y in [(1,1),(1,4),(3,2)]:guiones(d,*s(x,y),*s(10-x,y),linea,2)
        for x,y,t,f,c in [(1,3,['A','B','C'],cielo,azul),(9,7,['A′','B′','C′'],agua,oscuro)]:
            v=[s(x,1),s(x,4),s(y,2)]
            poligono(d,v,f,c)
            marcas(d,v,t,c)
        nota(d,['A(1, 1) y A′(9, 1)','B(1, 4) y B′(9, 4)','C(3, 2) y C′(7, 2)'])
    elif n==42:
        for i in range(12):
            a=i*30
            abanico(d,195,133,106,a,a+30,[cielo,agua][i%2])
            segmento(d,(195,133),radial(195,133,106,a),blanco,2)
            d.arrow(*radial(195,133,49,a+15),*radial(195,133,93,a+15),[azul,oscuro][i%2],3)
        d.dot(195,133,39,blanco,gris,2)
        rotulo(d,195,139,'60°',tinta,56,19)
        nota(d,['12 pasos de 30°','2 colores alternados','6 giros posibles','La rueda sin estrella'])

def clasificar(d,n):
    if n==43:
        a,b,c,f=(52,114),(164,50),(340,114),(164,210)
        v=[a,b,c,f]
        w=[((x+u)/2,(y+t)/2)for (x,y),(u,t)in zip(v,v[1:]+v[:1])]
        poligono(d,v,cielo,azul)
        poligono(d,w,agua,oscuro)
        guiones(d,*a,*c,gris,2)
        guiones(d,*b,*f,gris,2)
        recto(d,164,114,12,12)
        for p in w:d.dot(*p,5,oscuro)
        etiquetas(d,[(201,105,'9'),(236,148,'5')])
        nota(d,['Diagonales de 18 y 10','Área exterior 90 cm²','Lados de 9 y 5 cm','Área interior 45 cm²'])
    elif n==44:
        a,b,c,f=(97,176),(193,32),(289,176),(193,224)
        poligono(d,[a,b,c,f],cielo,azul)
        segmento(d,a,c,gris,2)
        segmento(d,b,f,gris,2)
        recto(d,193,176,13,-13)
        punto(d,193,128,'M',-19,0,violeta)
        punto(d,193,176,'O',-19,0,oscuro)
        etiquetas(d,[(209,86,'6'),(211,210,'2'),(79,183,'A'),(218,38,'B'),(308,182,'C'),(193,244,'D')])
        nota(d,['Dos diagonales de 8','M, mitad de BD','O, cruce de AC y BD','M no coincide con O'])
    elif n==45:
        for i,(t,a,b)in enumerate([('Opuestos de 8 y 9',8,9),('Opuestos de 11 y 7',11,7),('Opuestos de 11 y 6',11,6)]):
            y=56+74*i
            rotulo(d,196,y-9,t,tinta,295,19)
            for x,k,c in [(54,a,azul),(54+16*a,b,violeta)]:
                d.box(x,y,16*k,30,c,1)
                rotulo(d,x+8*k,y+22,str(k),blanco,63,19)
        guiones(d,326,47,326,236,oscuro,3)
        nota(d,['Control en centímetros','8 + 9 = 17','11 + 7 = 18','11 + 6 = 17'])
    elif n==46:
        o=(197,131)
        d.dot(*o,104,cielo,azul,3)
        abanico(d,*o,104,45,135,arena)
        a,b=[radial(*o,104,u)for u in (45,135)]
        poligono(d,[o,a,b],agua,oscuro)
        arco(d,*o,104,45,135,violeta,4)
        esquina(d,o,a,b)
        rotulo(d,197,51,'Franja',tinta,118,17)
        rotulo(d,197,95,'90°',oscuro,88,19)
        segmento(d,(93,131),(301,131),azul,2)
        rotulo(d,197,160,'212 mm',tinta,154)
        nota(d,['Radio de 10,6 cm','Área en cm²','Sector de 28,09π','Menos 56,18'])
    elif n==47:
        o=(195,133)
        d.dot(*o,100,cielo,azul,3)
        poligono(d,regular(*o,100,6,0),agua,oscuro)
        for k in range(24):
            t=radial(*o,100,15*k)
            if k%4==0:segmento(d,o,t,oscuro,2)
            elif k%2==0:guiones(d,*o,*t,azul,2)
            d.dot(*t,6 if k%4==0 else 5,[oscuro,violeta,azul,violeta][k%4])
        nota(d,['6 vértices originales','6 nuevos en azul','12 más en violeta','24 arcos de 15°'])
    else:
        s=plano(68,207,40)
        a,b,c,e,f,g=[s(*p)for p in [(0,0),(4,0),(4,4),(0,4),(6,4),(2,4)]]
        poligono(d,[a,b,c,e],cielo,azul)
        poligono(d,[a,b,f,g],'none',oscuro,4)
        guiones(d,*g,*s(2,0),gris,2)
        recto(d,*s(2,0),-12,-12)
        d.arrow(68,27,148,27,violeta,3)
        etiquetas(d,[(148,231,'4 cm'),(41,131,'4'),(186,134,'16 cm²'),(292,166,'2√5')])
        nota(d,['Base de 4 cm','Altura de 4 cm','Nuevo lado de 2√5 cm','Misma área'])

def perfil(d,n):
    if n==49:
        x,y=197,49
        cilindro(d,x,209,114,160,cielo,azul,.22)
        elipse(d,x,y,114,25,arena,azul)
        elipse(d,x,y,45.6,10,blanco,oscuro)
        guiones(d,x-45.6,y,x-45.6,209,oscuro,2)
        guiones(d,x+45.6,y,x+45.6,209,oscuro,2)
        elipse(d,x,209,45.6,10,'none',oscuro)
        segmento(d,(340,y),(340,209),gris,2)
        etiquetas(d,[(363,139,'7'),(196,130,'Hueco'),(196,156,'r = 2 cm'),(110,100,'R = 5')],17)
        nota(d,['Medidas en cm','Anillo de 21π cm²','Altura de 7 cm','Material de 147π cm³'])
    elif n==50:
        o=(197,127)
        d.dot(*o,99,agua,oscuro,3)
        d.dot(*o,55,blanco,oscuro,3)
        d.dot(*o,77,'none',azul,2)
        segmento(d,o,(274,127),azul,3)
        segmento(d,(274,127),(296,127),violeta,4)
        d.dot(*o,5,tinta)
        d.dot(274,127,5,violeta)
        rotulo(d,220,113,'7',tinta,48,20)
        rotulo(d,284,154,'2',violeta,48,20)
        nota(d,['Vista superior en cm','Hueco de diámetro 10','Diámetro exterior 18','Perfil de diámetro 4'])
    elif n==51:
        o=(197,131)
        d.dot(*o,104,cielo,azul,3)
        for y in [91,171]:d.line(101,y,293,y,oscuro,3)
        guiones(d,197,28,197,234,gris,2)
        poligono(d,[o,(197,91),(293,91)],arena,violeta,2)
        recto(d,197,91,10,10)
        etiquetas(d,[(178,118,'5'),(243,85,'12'),(249,133,'13'),(234,196,'24 cm')])
        nota(d,['Corte axial, R = 13 cm','Distancia al centro 5','Radio de corte 12','Dos niveles simétricos'])
    elif n==52:
        o=(191,128)
        d.dot(*o,100,arena,azul,3)
        d.dot(*o,80,blanco,oscuro,3)
        segmento(d,(91,128),(291,128),gris,2)
        for i in (91,271):segmento(d,(i,128),(i+20,128),violeta,6)
        etiquetas(d,[(190,113,'16 cm'),(190,166,'Hueco'),(69,136,'2'),(316,136,'2')])
        nota(d,['Sección central','Dos paredes de 2 cm','Interior de radio 8 cm','Volumen hueco 51,2 %'])
    elif n==53:
        s=plano(191,217,15)
        a,b,c,e,o=[s(*p) for p in [(-9,0),(9,0),(3,8),(-3,8),(0,12)]]
        poligono(d,[a,b,c,e],agua,oscuro)
        guiones(d,*o,*c,violeta,3)
        guiones(d,*o,*e,violeta,3)
        guiones(d,*o,*s(0,0),gris,2)
        segmento(d,s(0,8),c,azul,3)
        punto(d,*o,'V',23,-2)
        etiquetas(d,[(147,64,'4'),(174,161,'8'),(205,91,'3'),(250,239,'9 cm'),(300,154,'10'),(243,62,'5')])
        nota(d,['Sección en cm','Vértice imaginario','Lado completo 15','Parte retirada 5'])
    else:
        o=(201,145)
        puntos=[radial(*o,111,a)for a in range(-18,199)]+[radial(*o,55.5,a)for a in range(198,-19,-1)]
        poligono(d,puntos,cielo,azul)
        for a in (-18,198):guiones(d,*o,*radial(*o,55.5,a),gris,2)
        d.dot(*o,4,tinta)
        arco(d,*o,41,-18,198,violeta,3)
        etiquetas(d,[(201,134,'216°'),(170,177,'5'),(117,200,'5'),(195,237,'10 cm y 5 cm')])
        nota(d,['La fracción es 3/5','Arco externo 12π cm','Arco interno 6π cm','Área de 45π cm²'])

def piezas(d,n):
    if n==55:
        s=plano(193,210,13.5)
        poligono(d,[s(-7,12),s(7,12),s(4,0),s(-4,0)],agua,oscuro)
        for u in [-5.5,5.5]:
            guiones(d,*s(u,0),*s(u,12),violeta,3)
        segmento(d,s(-5.5,0),s(5.5,0),violeta,2)
        etiquetas(d,[(193,35,'14 cm'),(193,234,'8 cm'),(192,140,'R medio 5,5'),(65,136,'12')])
        nota(d,['Corte del recipiente','Tronco de 372π cm³','Cilindro de 363π cm³','Diferencia de 9π cm³'])
    elif n==56:
        s=plano(190,224,13)
        a,b,c,e,f,g,h,i=[s(*p)for p in [(-5,0),(5,0),(5,8),(2,12),(2,15),(-2,15),(-2,12),(-5,8)]]
        poligono(d,[a,b,c,i],cielo,azul)
        poligono(d,[c,e,h,i],agua,oscuro)
        poligono(d,[e,f,g,h],lila,violeta)
        guiones(d,*s(0,0),*s(0,15))
        etiquetas(d,[(240,52,'3'),(276,101,'4'),(280,184,'8'),(188,244,'10 cm'),(132,81,'5'),(119,51,'4 cm')])
        nota(d,['Altura total de 15 cm','Hombro de 4 cm','Paredes de 127π cm²','Capacidad de 264π mL'])
    elif n==57:
        s=plano(120,226,14)
        a,b,c,e=[s(*p)for p in [(0,0),(8,0),(8,14),(0,6)]]
        poligono(d,[a,b,c,e],cielo,azul)
        guiones(d,*e,*s(0,14),gris,2)
        guiones(d,*s(0,14),*c,gris,2)
        guiones(d,*s(4,0),*s(4,10),oscuro,3)
        etiquetas(d,[(93,185,'6'),(257,133,'14'),(198,169,'10'),(172,246,'8 cm')])
        nota(d,['Sección vertical','Diámetro de 8 cm','Altura media 10 cm','Pieza azul 160π cm³'])
    elif n==58:
        d.box(52,78,280,160,cielo,0,azul,3)
        o=(192,78)
        v=[radial(*o,100,t)for t in range(180,361)]
        poligono(d,v,blanco,'none',0)
        contorno(d,v,violeta,4)
        guiones(d,92,78,292,78,gris,2)
        guiones(d,192,78,192,178,gris,2)
        etiquetas(d,[(192,61,'Boca de 10 cm'),(151,133,'5 cm'),(221,214,'3 cm'),(360,175,'8')])
        nota(d,['Corte por el centro','Base de 14 por 12 cm','Radio de 5 cm','Fondo de 3 cm'])
    elif n==59:
        o=(197,132)
        d.dot(*o,101,'none',linea,2)
        for lado in [-1,1]:
            x,y=o
            v=[(x+lado*raiz(10000-k*k),y+k)for k in range(-80,81)]
            poligono(d,v,agua,oscuro)
        guiones(d,197,52,257,52,gris,2)
        guiones(d,197,52,197,212,gris,2)
        segmento(d,o,(257,52),violeta)
        segmento(d,o,(257,132),azul)
        recto(d,257,132,-10,-10)
        etiquetas(d,[(180,94,'4'),(227,152,'3'),(240,82,'5'),(278,223,'en cm')],18)
        nota(d,['Primer corte axial','Radio del paso 3 cm','Semialtura 4 cm','Altura de 8 cm'])
    elif n==60:
        o=(190,130)
        d.dot(*o,102,cielo,azul,3)
        a,b=[radial(*o,102,t)for t in (225,315)]
        poligono(d,[radial(*o,102,t)for t in range(225,316)],agua,oscuro)
        poligono(d,[o,a,b],blanco,violeta,2)
        esquina(d,o,a,b)
        segmento(d,o,(292,130),azul,3)
        etiquetas(d,[(241,117,'10 cm'),(190,187,'90°')])
        nota(d,['Sección transversal','Bajo la cuerda','Área de 25π − 50 cm²','Largo de 40 cm'])

def desarrollos(d,n):
    if n==61:
        d.box(49,70,312,130,cielo,0,azul,3)
        segmento(d,(49,200),(361,70),violeta,4)
        for x in (49,361):guiones(d,x,70,x,200,oscuro,5)
        etiquetas(d,[(199,53,'24 cm'),(82,134,'10 cm'),(190,116,'26 cm'),(197,231,'Bordes unidos')],18)
        nota(d,['Un desarrollo','10² + 24² = 26²','Añadir dos márgenes','Total de 30 cm'])
    elif n==62:
        d.box(120,37,64,192,cielo,0,azul,3)
        d.box(184,37,80,192,agua,0,oscuro,3)
        segmento(d,(120,229),(264,37),violeta,4)
        guiones(d,184,37,184,229,gris,3)
        d.dot(184,229-16*16/3,5,violeta)
        etiquetas(d,[(152,55,'4'),(224,225,'5'),(77,140,'12 cm'),(222,158,'16/3'),(300,94,'15 cm')],18)
        nota(d,['Caja de 4, 5 y 12 cm','Desarrollo 9 por 12','Diagonal de 15 cm','Junta a 16/3 cm'])
    elif n==63:
        d.box(57,51,112,168,cielo,0,azul,3)
        rotulo(d,112,38,'Frente común',azul,154,18)
        rotulo(d,114,140,'8 × 12',tinta)
        d.dot(290,78,47,agua,oscuro,3)
        d.box(243,143,94,94,lila,0,violeta,3)
        segmento(d,(243,78),(337,78),oscuro,2)
        etiquetas(d,[(290,67,'8'),(289,197,'8 × 8')])
        nota(d,['Dos posibles plantas','Unidades en cm','Cilindro de 192π cm³','Prisma de 768 cm³'])
    elif n==64:
        a,b,c,e=(65,217),(317,217),(317,49),(65,154)
        poligono(d,[a,b,c,e],cielo,azul)
        guiones(d,*e,317,154,gris,2)
        recto(d,317,154,-11,-11)
        segmento(d,c,e,oscuro,4)
        etiquetas(d,[(193,241,'12 cm'),(44,193,'3'),(341,144,'8'),(171,84,'13 cm'),(297,113,'5')])
        nota(d,['Perfil trapezoidal','Dos caras de 66 cm²','Cubierta de 65 cm²','Volumen de 330 cm³'])
    elif n==65:
        d.box(100,32,196,12.25,azul,0)
        for x in (100,286.2):d.box(x,44.25,9.8,183.75,oscuro,0)
        guiones(d,111,223,286,223,gris,2)
        guiones(d,110,44.25,286,44.25,gris,2)
        etiquetas(d,[(195,156,'72 cm'),(195,109,'Hueco'),(64,142,'80'),(331,137,'75'),(197,247,'80 cm'),(335,49,'5 cm')])
        nota(d,['Vista frontal','Dos paneles de 4 cm','Altura libre 75 cm','Fondo uniforme 40 cm'])
    else:
        s=plano(193,154,17)
        a,b,c,e=[s(*p)for p in [(-8,0),(8,0),(5,5),(-5,5)]]
        poligono(d,[a,b,c,e],cielo,azul)
        segmento(d,c,s(5,0),oscuro,3)
        recto(d,*s(5,0),11,-11)
        etiquetas(d,[(199,53,'10 cm'),(167,182,'16 cm'),(302,181,'3'),(262,118,'5'),(69,94,'√34')],18)
        d.lines(193,216,'Cuatro caras laterales de 65 cm²',332,52,18,oscuro,True,2)
        nota(d,['Bases de 16 y 10 cm','Altura vertical 4 cm','Altura de cara 5 cm','Arista de √34 cm'])

def proyectos(d,n):
    if n==67:
        s=plano(65,218,9)
        a,b,c,e,f=[s(*p)for p in [(0,0),(24,0),(24,18),(12,18),(12,9)]]
        for i,j in [(a,b),(b,c),(c,e),(e,f)]:d.arrow(*i,*j,azul,4)
        segmento(d,f,a,oscuro,4)
        guiones(d,*f,*s(12,0),violeta,2)
        recto(d,*s(12,0),13,-13)
        etiquetas(d,[(126,243,'24'),(310,148,'18'),(229,44,'12'),(156,101,'9'),(82,159,'15 m'),(68,100,'N')])
        d.arrow(68,83,68,45,gris,3)
        nota(d,['Tramos en metros','Este 12 y norte 9','Cierre de 15 m','En el plano, 5 cm'])
    elif n==68:
        s=plano(48,208,64)
        d.box(*s(0,2.5),5.2*64,2.5*64,blanco,0,tinta,3)
        d.box(*s(4,2.5),1.2*64,2.5*64,lila,0,violeta,3)
        for i in range(4):
            d.box(*s(.2+i*.9,2),.9*64,1.5*64,agua,0,oscuro,3)
            rotulo(d,*s(.65+i*.9,1.15),str(i+1),tinta,54)
        etiquetas(d,[(176,37,'4 m útiles'),(341,109,'1,20'),(341,135,'m'),(210,237,'5,20 m en total')],17)
        nota(d,['Fondo de 2,50 m','Módulos 0,90 × 1,50 m','Una sola fila','La franja queda libre'])
    elif n==69:
        s=plano(188,229,14)
        v=[s(*p)for p in [(0,0),(-6,9),(-6,14),(6,14),(6,9)]]
        agua_recortada=[s(*p)for p in [(0,0),(-6,9),(-6,10),(6,10),(6,9)]]
        poligono(d,v,cielo,azul)
        poligono(d,agua_recortada,agua,oscuro)
        guiones(d,*s(-6,9),*s(6,9))
        segmento(d,s(-14/3,7),s(14/3,7),violeta)
        etiquetas(d,[(316,40,'14'),(314,95,'10'),(308,136,'7'),(71,113,'9'),(188,69,'12 cm')])
        nota(d,['Niveles desde la punta','Unión a 9 cm','Mitad de altura 7 cm','Mitad de volumen 10 cm'])
    elif n==70:
        s=plano(204,221,15)
        ejes(d,s,-9,10,-1,13.2)
        curva(d,s,lambda x:12-x*x/4,-6,6)
        segmento(d,s(-8,2),s(8,10),violeta,4)
        guiones(d,*s(-6,3),*s(4,3),gris,2)
        guiones(d,*s(4,3),*s(4,8),gris,2)
        letra(d,[(s(-6,3),'A',-15,-10),(s(4,8),'B',16,-15)])
        etiquetas(d,[(158,198,'10'),(248,150,'5')],18)
        nota(d,['A(−6, 3) y B(4, 8)','Desnivel de 5 m','Longitud real 5√5 m','Plano a escala 1 a 100'])
    elif n==71:
        o=(188,131)
        d.dot(*o,105,cielo,azul,3)
        d.box(104,68,168,126,agua,0,oscuro,3)
        segmento(d,(104,194),(272,68),violeta,3)
        etiquetas(d,[(188,93,'169,6'),(126,130,'127,2'),(221,163,'212 mm')],17)
        nota(d,['Proporción 3 a 4','Diagonal de 5k','Diámetro de 212 mm','k = 42,4 mm'])
    else:
        for x,r,h,f,c in [(84,4,27,cielo,azul),(190,6,12,agua,oscuro),(319,8,6.75,rosa,violeta)]:
            cilindro(d,x,199,6*r,6*h,f,c,.20)
            rotulo(d,x,237,f'r = {r}',tinta,94,19)
            rotulo(d,x,199-6*h-(12 if r==4 else 23),str(h).replace('.',','),tinta,86,18)
        nota(d,['Medidas en cm','Máximo diámetro 14','Radio 8 no cabe','Gana radio 6'])


def geo11(codigo):
    n=int(codigo)
    d=SVG(n%5)
    d.box(18,12,684,239,blanco,17)
    grupos=[productos,circulos,regiones,conicas,distancias,cartografia,motivos,clasificar,perfil,piezas,desarrollos,proyectos]
    grupos[(n-1)//6](d,n)
    d.cap(titulos[n])
    return d.out()


titulos = {1: 'Las proyecciones suman 25 cm',
 2: 'Prueba exacta con tramos de 8 y 10 cm',
 3: 'Una perpendicular conserva el área',
 4: 'Del arco al centro del trazado',
 5: 'Los productos coinciden en P',
 6: 'Se multiplica el exterior por el total',
 7: 'Misma cuerda, distintos arcos',
 8: 'Una prueba en esquinas opuestas',
 9: 'Dos círculos localizan los contactos',
 10: 'Tres alturas iguales desde el incentro',
 11: 'Un circuncentro exterior',
 12: 'El radio se usa de dos formas',
 13: 'Un disco de 150 cm de diámetro',
 14: 'Un centímetro fuera del papel',
 15: 'La ruta empieza dentro del disco',
 16: 'Una dirección sin quiebre en T',
 17: 'Dos soluciones simétricas a 6 m',
 18: 'Un cuarto de corona entre radios 3 y 5',
 19: 'El recorrido exige dos distancias iguales',
 20: 'La simetría se mide desde x = 3',
 21: 'Un arco de 16 cm de luz y 8 de alto',
 22: 'El ancho se mide entre dos ramas',
 23: 'Una raíz doble indica contacto',
 24: 'Tres coincidencias y una diferencia',
 25: 'Dos rumbos desde el norte',
 26: 'Una cota publicada y dos supuestos',
 27: 'Tres y cinco kilómetros con 120°',
 28: 'Una base y dos visuales oblicuas',
 29: 'Dos cortes de un rayo de 30°',
 30: 'Una ruta se despliega al reflejar B',
 31: 'Una barra de 20 m en dos reproducciones',
 32: 'Tres trapecios sobre una franja de 3 m',
 33: 'Un entrante de seis unidades cuadradas',
 34: 'Dos intervalos que se superponen',
 35: 'Una vista general y un recuadro',
 36: 'Dos órdenes en una red de ejemplo',
 37: 'Dos reflejos, seis unidades de avance',
 38: 'De dos espejos a un cuarto de vuelta',
 39: 'La orientación vuelve cada dos pasos',
 40: 'Una misma marca en dos posiciones',
 41: 'Una mediatriz para tres parejas',
 42: 'Doce sectores y dos colores alternados',
 43: 'Un rectángulo de lados 9 y 5 cm',
 44: 'Dos diagonales de ocho no bastan',
 45: 'Una condición de los cuatro contactos',
 46: 'Un sector menos un triángulo',
 47: 'De seis posiciones a veinticuatro',
 48: 'Cuadrado y paralelogramo de igual área',
 49: 'Un hueco de radio 2 cm',
 50: 'Dos radios para un aro',
 51: 'Dos cortes dan el mismo diámetro',
 52: 'La pared se descuenta dos veces',
 53: 'Prolongar la pared recupera dos conos',
 54: 'Una plantilla de 216 grados',
 55: 'El mismo alto y dos capacidades',
 56: 'Tres paredes sin discos interiores',
 57: 'Dos copias completan una altura de 20 cm',
 58: 'Una cavidad de 5 cm de profundidad',
 59: 'Misma altura y distintas esferas',
 60: 'Un arco de 90 grados no llena un cuarto',
 61: 'Una vuelta se convierte en diagonal',
 62: 'Dos caras reunidas en 9 por 12 cm',
 63: 'Dos frentes iguales y dos plantas distintas',
 64: 'El perfil permite medir la cubierta',
 65: 'Un hueco que la planta no muestra',
 66: 'Una cara inclinada tiene altura de 5 cm',
 67: 'Una diagonal de regreso al inicio',
 68: 'Diez metros cuadrados y cuatro módulos',
 69: 'La mitad de la capacidad está a 10 cm',
 70: 'Una longitud inclinada entre dos cruces',
 71: 'Una diagonal que agota el diámetro',
 72: 'Tres radios para una capacidad de 432π cm³'}
