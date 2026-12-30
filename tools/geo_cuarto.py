"""Problemas de cuarto de primaria. Escalas y trazos de autoría de Kantu."""
from math import sin,cos,pi
from figures import B,SVG,ink,mint,blue,gold,gray,red,violet,white
from geo_primaria import _polygon,_grid,_dash

sea, lime, sand = "#9de2f8","#a5e2bc","#ffe5a1"


def _prism(s,x,y,w,h,dx,dy,dots=False):
    a,b,c,d=((x,y),(x+w,y),(x+w,y+h),(x,y+h))
    e,f,g,h0=((xx+dx,yy-dy) for xx,yy in (a,b,c,d))
    _polygon(s,[a,b,c,d],B[0],blue,False)
    _polygon(s,[a,b,f,e],sea,blue,False)
    _polygon(s,[b,c,g,f],lime,blue,False)
    for other in [d,g,e]:
        _dash(s,*h0,*other,gray)
    if dots:
        for point in (a,b,c,d,e,f,g,h0):s.dot(*point,7,gold,ink,2)


def _axes(s,x,y,cols,rows,u):
    _grid(s,x,y-rows*u,cols,rows,u)
    s.line(x,y-rows*u,x,y,ink,3)
    s.line(x,y,x+cols*u,y,ink,3)
    for i in range(cols+1):s.text(x+u*i,y+26,i,21)
    for j in range(1,rows+1):s.text(x-20,y-u*j+6,j,21)
    return lambda a,b:(x+a*u,y-b*u)


def _marks(s,coords,spots):
    for name,i,j,dx,dy,c in spots:
        x,y=coords(i,j)
        s.dot(x,y,7,c,ink,2)
        s.text(x+dx,y+dy,name,23,c,w=130)


def _pieces(s,x,y,n,w,h,color,division=False):
    for j in range(h):
        for i in range(w):
            a=x+n*i;b=y+n*j
            s.box(a,b,n,n,color,0,ink,2)
            if division:
                s.path(f'M{a} {b} h{n} v{n} Z',sand,ink,1.5)


def _bar(s,x,y,count,palette,n=59,h=80):
    for k in range(count):
        s.box(x+n*k,y,n,h,palette[k],1,ink,2.5)
        s.text(x+n*(k+.5),y+h/2+8,'1/4',22,w=n-5)


def geo4(code):
    n=int(code)
    s=SVG((n+1)%5)
    s.box(19,12,682,239,white,20)
    box,dot,tx,pa,ln,cap=s.box,s.dot,s.text,s.path,s.line,s.cap
    if n==1:
        for y,label in [(70,'A'),(175,'B')]:
            ln(99,y,652,y,blue,10)
            tx(61,y+9,label,27,blue)
        ln(355,37,355,219,mint,10)
        tx(388,234,'C',26,mint)
        for y in (70,175):pa(f'M355 {y-25}h25v25','none',ink,3)
        cap('A y B son paralelas · C es perpendicular a ambas')
    elif n==2:
        for x,angle,label in ((64,48,'Agudo'),(290,90,'Recto'),(556,124,'Obtuso')):
            a=angle*pi/180
            ln(x,174,x+115,174,blue,6)
            ln(x,174,x+129*cos(a),174-129*sin(a),mint,6)
            if angle==90:pa(f'M{x} 147h27v27','none',red,4)
            else:
                pa(f'M{x+38} 174 A38 38 0 0 0 {x+38*cos(a)} {174-38*sin(a)}','none',red,4)
            dot(x,174,6,ink);tx(x+52,228,label,23)
        cap('Compara cada abertura con la esquina recta')
    elif n==3:
        box(63,43,237,136,B[0],0,blue,4)
        _polygon(s,[(410,43),(548,43),(642,179),(410,179)],B[1],mint,False)
        for x,c in ((63,1),(300,-1),(410,1)):
            for y,d in ((43,1),(179,-1)):
                pa(f'M{x+c*21} {y}v{d*21}h{-c*21}','none',red,4)
        tx(182,227,'Rectángulo',25);tx(527,227,'Trapecio',25)
        cap('El cuadrito marca cada ángulo recto')
    elif n==4:
        xy=[(311,30),(483,103),(420,224),(180,224),(110,108)]
        for i,col in enumerate((B[3],B[1],B[0]),1):
            _polygon(s,[xy[0],xy[i],xy[i+1]],col,gray,False)
        _polygon(s,xy,'none',ink,False)
        for pt in xy[2:4]:_dash(s,*xy[0],*pt)
        for x,y in xy:dot(x,y,6,gold,ink,2)
        for i,(x,y) in enumerate([(398,120),(300,165),(205,121)],1):tx(x,y,i,28)
        tx(586,94,'5 lados',25);tx(586,140,'2 diagonales',24,w=196);tx(586,184,'3 triángulos',24,w=196)
        cap('Las divisiones interiores no suman lados al borde')
    elif n==5:
        _prism(s,94,80,120,120,60,44)
        _prism(s,406,101,182,86,55,51)
        tx(183,231,'Cubo',25);tx(520,231,'Prisma rectangular',25)
        cap('Cada cuerpo tiene 2 bases y 4 caras laterales')
    elif n==6:
        _prism(s,72,87,232,133,85,55,True)
        tx(546,70,'8 vértices',28)
        tx(546,120,'4 aristas arriba',25)
        tx(546,158,'4 aristas abajo',25)
        tx(546,196,'4 que unen',25)
        cap('Las líneas discontinuas muestran aristas ocultas')
    elif n==7:
        for x,y,rows in [(60,92,[(1,-1),(0,0),(1,0),(2,0),(3,0),(1,1)]),(382,62,[(i,j) for j in range(2) for i in range(3)])]:
            for i,j in rows:box(x+i*54,y+j*54,54,54,B[0] if x<200 else B[3],0,ink,3)
        tx(168,231,'Plantilla A',24);tx(467,231,'Plantilla B',24)
        tx(615,105,'2 filas',22);tx(615,144,'de 3',22)
        cap('¿Cuál se cierra sin superponer caras?')
    elif n==8:
        x,y,u=62,91,28
        for k,w in enumerate((4,2,4,2)):
            box(x,y,w*u,3*u,B[0] if not k%2 else sand,0,ink,3)
            tx(x+w*u/2,141,f'{w}×3',23,w=w*u-6)
            x+=w*u
        for yy in [35,175]:
            box(62,yy,4*u,2*u,lime,0,ink,3)
            tx(118,yy+37,'4×2',23)
        _prism(s,456,100,144,108,55,42)
        tx(543,237,'Medidas en cm',21)
        cap('La plantilla reúne tres pares de rectángulos')
    elif n in (9,10,11):
        p=_axes(s,62,214,8,5,35)
        if n==9:
            _marks(s,p,[('A',3,2,19,23,blue),('B',2,3,-17,-10,mint)])
            for j,(lbl,y,c) in enumerate([('A = (3, 2)',96,blue),('B = (2, 3)',155,mint)]):tx(532,y,lbl,31,c)
            cap('Primero a la derecha · Después hacia arriba')
        elif n==10:
            s.arrow(*p(2,1),*p(6,1),blue,5);s.arrow(*p(6,1),*p(6,3),mint,5)
            _marks(s,p,[('A',2,1,-19,-8,blue),('B',6,3,20,-8,mint)])
            tx(526,82,'A = (2, 1)',26);tx(526,133,'4 a la derecha',25,blue)
            tx(526,175,'2 hacia arriba',25,mint)
            cap('La referencia fija es el origen de la cuadrícula')
        else:
            for a,b,col in [(0,0,blue),(4,1,mint)]:
                _polygon(s,[p(1+a,1+b),p(3+a,1+b),p(1+a,3+b)],B[1] if a else B[0],col)
            _dash(s,*p(1,3),*p(5,4),violet)
            tx(529,83,'Cada vértice',26);tx(529,132,'4 a la derecha',24,blue)
            tx(529,173,'1 hacia arriba',24,mint)
            cap('Trasladar conserva la forma, el tamaño y la orientación')
    elif n==12:
        _grid(s,63,34,10,5,39)
        _dash(s,258,27,258,237,ink)
        for d,color in [(-1,blue),(1,mint)]:
            _polygon(s,[(258+d*39,73),(258+d*156,112),(258+d*78,190)],'none',color)
        tx(570,80,'Misma altura',23,w=195)
        tx(570,135,'Igual distancia',23,w=194)
        tx(570,175,'al eje',23)
        cap('Reflejo respecto del eje vertical')
    elif n==13:
        for i,(dx,dy,lbl) in enumerate([(0,-64,'Norte'),(64,0,'Este'),(0,64,'Sur')]):
            x=141+219*i
            dot(x,114,78,B[1],mint,2)
            s.arrow(x,114,x+dx,114+dy,blue,9)
            dot(x,114,7,ink);tx(x,229,lbl,25)
        cap('Dos cuartos de vuelta hacia la derecha')
    elif n in (14,15):
        p=_axes(s,61,213,7,5,36)
        route=[(1,1),(1,4),(5,4),(5,2)] if n==14 else [(1,1),(4,1),(4,5)]
        for i,(a,b) in enumerate(zip(route,route[1:])):s.arrow(*p(*a),*p(*b),[blue,mint,violet][i],5)
        _marks(s,p,[('A',1,1,-17,0,blue),('B',*route[-1],19,8,mint)])
        if n==14:
            s.arrow(397,165,397,73);tx(397,52,'N',24)
            tx(553,77,'3 al norte',24,blue)
            tx(553,127,'4 al este',24,mint)
            tx(553,177,'2 al sur',24,violet)
            cap('En cada esquina cambia la dirección')
        else:
            tx(519,80,'1 tramo = 25 m',26,w=270)
            tx(519,132,'3 tramos al este',24,blue)
            tx(519,178,'4 al norte',24,mint)
            cap('Recorre la ruta marcada desde A hasta B')
    elif n==16:
        for y,cm,c,label in [(81,225,blue,'2 m 25 cm'),(177,208,mint,'2 m 8 cm')]:
            tx(116,y+8,label,24,w=168)
            for x,dx in [(201,100),(401,100),(601,cm-200)]:
                box(x,y-23,dx*2,46,c,0,white,2)
                if dx==100:tx(x+100,y+8,'100 cm',22,white)
            tx(630,y-32,str(cm-200),21,c)
        cap('Cada tramo largo representa un metro')
    elif n==17:
        box(60,42,600,49,blue,4);tx(360,75,'1 metro de referencia',25,white)
        colors=[B[1],B[0],B[1],B[0],B[1]]
        for i,c in enumerate(colors):
            box(60+120*i,103,120,55,c,0,ink,2)
            tx(120+i*120,137,'20 cm',22)
        s.arrow(61,204,651,204,mint)
        tx(360,238,'Aproximadamente cinco palmos',22)
        cap('Un palmo estimado en 20 cm · Luego mido con cinta')
    elif n==18:
        box(84,60,256,160,B[1],0,mint,7)
        tx(212,44,'8 m',23);tx(390,148,'5 m',24)
        ln(180,220,244,220,white,9)
        _dash(s,180,220,244,220,red)
        tx(212,202,'2 m',23,red)
        tx(541,99,'El portón',26,red);tx(541,143,'queda libre',25)
        cap('Para la cerca se descuenta la entrada')
    elif n==19:
        box(122,64,272,170,B[4],0,ink,5)
        tx(258,52,'8 m',25)
        for x in (82,432):tx(x,155,'?',33,violet)
        tx(258,160,'Perímetro 26 m',26)
        tx(552,117,'Dos lados',23);tx(552,158,'iguales',23)
        cap('Quita los dos largos antes de repartir el resto')
    elif n==20:
        xy=[(104,57),(252,57),(252,131),(363,131),(363,205),(104,205)]
        _polygon(s,xy,B[1],mint,False)
        for x,y,label in [(178,45,'4 m'),(300,116,'3 m'),(63,140,'4 m'),(232,237,'7 m'),(404,173,'2 m'),(217,101,'2 m')]:
            tx(x,y,label,22)
        tx(546,102,'Seis tramos',25);tx(546,150,'de borde',25)
        cap('Una entrada en el contorno también aporta longitud')
    elif n==21:
        _pieces(s,53,74,43,6,2,sea);_pieces(s,404,53,43,5,3,lime)
        tx(182,222,'6 por 2',25);tx(515,222,'5 por 3',25)
        cap('Dos rectángulos con 16 unidades de perímetro')
    elif n==22:
        _pieces(s,75,56,66,3,2,sea);_pieces(s,445,56,66,3,2,sea,True)
        tx(174,227,'Cuadrados',25);tx(544,227,'Medios cuadrados',25)
        s.arrow(314,118,398,118)
        cap('Mismo espacio · Otra unidad de medida')
    elif n==23:
        _pieces(s,84,61,48,4,3,sea);_pieces(s,276,109,48,2,2,lime)
        tx(180,48,'4 por 3',22);tx(324,95,'2 por 2',22)
        tx(536,89,'Dos zonas',26);tx(536,132,'sin huecos',25)
        tx(536,174,'ni cruces',25)
        cap('Las dos partes se unen sin superponerse')
    elif n==24:
        _bar(s,54,64,4,[sea]*4)
        _bar(s,421,64,4,[lime,lime,sand,sand])
        tx(172,193,'1 litro',26);tx(480,193,'1/2 L',23);tx(598,193,'1/2 L',23)
        tx(355,119,'=',45)
        cap('Un litro contiene dos medios o cuatro cuartos')
    elif n==25:
        for j in range(2):
            _bar(s,96,40+104*j,4,[lime,lime,sea,sea],n=73,h=64)
            tx(454,83+104*j,'1 L',25)
        box(553,39,44,38,lime,5,ink,2);box(600,39,44,38,lime,5,ink,2)
        tx(600,110,'Medio litro',21)
        box(577,136,44,38,sea,5,ink,2);tx(600,209,'Un cuarto',21)
        cap('Con 2 litros se llenan jarras de medio y vasos de cuarto')
    elif n==26:
        _bar(s,60,68,10,[sea]*9+[sand],60,77)
        for i,x in enumerate((179,419,599)):
            ln(x-(116 if i<2 else 56),49,x+(116 if i<2 else 56),49,mint,5)
            tx(x,39,'1 L' if i<2 else '1/2 L',21)
        tx(328,193,'Nueve vasos llenos',24,blue)
        tx(616,193,'Resto',22)
        cap('Cada vaso contiene un cuarto de litro')
    else:
        raise ValueError(f"Esquema de cuarto de primaria desconocido {code}")
    return s.out()
