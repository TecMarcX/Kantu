"""Gráficos de cursos universitarios, con los valores de los casos resueltos."""
from math import pi,sin,cos,atan2
from figures import SVG,A,B,blue,ink,gray,mint,red,gold,white,violet,orange

def academico(clave):
    s=SVG(2)
    recta=s.line
    txt=s.text
    def tarjeta(x,y,w,h,color=white):
        s.box(x,y,w,h,color,15)
    def numero(v):
        return str(v).replace('.',',').replace('-','−')
    def panel(filas,colores=A):
        tarjeta(434,16,267,236)
        for i,(texto,valor)in enumerate(filas):
            y=49+i*71
            txt(568,y,texto,20,gray,False,238)
            txt(568,y+29,valor,26,colores[i],True,237)
    def ejes(x,y,u,v,base=25,cima=25,fin=409,piso=230):
        tarjeta(18,16,402,236)
        recta(base,y,fin,y,gray,2)
        recta(x,piso,x,cima,gray,2)
        return lambda a,b:(x+u*a,y-v*b)
    def cadena(p,puntos,color=blue,grosor=4):
        s.path('M'+'L'.join('%.2f %.2f'%p(x,y) for x,y in puntos),'none',color,grosor)
    def circulo(p,a,b,color=red,radio=7):
        s.dot(*p(a,b),radio,color,white,1.5)
    def diagonal(x,y,a,b,c=blue):
        s.arrow(x,y,a,b,c,4)
    def marcas(p,valores,eje=0):
        for v in valores:
            x,y=p(v,0)if eje==0 else p(0,v)
            if eje==0:
                recta(x,y-3,x,y+4,gray,2)
                txt(x,y+25,numero(v),19,ink,w=55)
            else:
                recta(x-4,y,x+3,y,gray,2)
                txt(x-9,y+6,numero(v),18,ink,w=43,align='end')
    def cuadricula(filas):
        alto=214/len(filas)
        ancho=378/len(filas[0])
        for j,fila in enumerate(filas):
            for k,t in enumerate(fila):
                x=30+ancho*k
                y=29+alto*j
                s.box(x,y,ancho-4,alto-4,A[k] if not j else B[k],7)
                s.lines(x+ancho/2-2,y+alto/2-2,t,ancho-9,alto-9,21,white if not j else ink,n=2)
    def rotular(x,y,t,c=ink,w=360,tam=21):
        txt(x,y,t,tam,c,True,w)
    def bandas(datos):
        paso=216/len(datos)
        for j,(etiqueta,valor,fraccion) in enumerate(datos):
            y=33+paso*(j+.5)
            ancho=354
            txt(42,y-10,etiqueta,20,ink,True,211,'start')
            txt(396,y-10,valor,20,A[j],True,140,'end')
            s.box(42,y,ancho,20,B[j],5)
            if fraccion>0:s.box(42,y,ancho*fraccion,20,A[j],5)
    def tramos(titulo,datos):
        rotular(219,51,titulo)
        for i,valor in enumerate(datos):
            y=65+i*170/len(datos)
            h=164/len(datos)-4
            s.box(38,y,362,h,B[i],9)
            s.dot(63,y+h/2,16,A[i])
            rotular(63,y+h/2+7,str(i+1),white,25,19)
            s.lines(241,y+h/2,valor,294,h-5,21,ink,n=2)
    if clave=='arco':
        p=ejes(68,213,77,42)
        puntos=[(i/25,4-(i/25-2)**2)for i in range(101)]
        cadena(p,puntos,blue,6)
        for x in [1,2,3]:
            recta(*p(x,0),*p(x,4-(x-2)**2),mint,3)
        marcas(p,[0,1,2,3,4]);marcas(p,[2,4],1)
        for x,y in ((0,0),(2,4),(4,0)):circulo(p,x,y)
        txt(308,57,'(2, 4)',22,red,w=95)
        panel([('Altura en metros','4 − (x − 2)²'),('Punto más alto','x = 2 m'),('Ancho en el piso','4 − 0 = 4 m')])
        s.cap('El arco es simétrico respecto de x = 2')
    elif clave=='rango':
        tarjeta(20,18,680,231)
        x=lambda v:round(360+480*(v-80),2)
        s.box(x(79.6),110,384,57,B[1],10)
        recta(60,138,660,138,ink)
        for k in [-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6]:
            a=x(80+k/10)
            recta(a,132,a,145,ink,2)
            if k%2==0:txt(a,193,numero((800+k)//10 if k==0 else 80+k/10),20,gray,w=88)
        for v,c,y in [(79.6,mint,66),(80.2,mint,66),(80.5,red,66)]:
            recta(x(v),y+13,x(v),138,c,3)
            s.dot(x(v),138,10,c,white,2)
            txt(x(v),y,numero(v),24,c,w=83)
        recta(x(80.4),112,x(80.4),165,mint,5)
        txt(357,94,'80 cm',23,ink,w=93)
        txt(356,231,'Se admiten ambos extremos',22,mint)
        s.cap('Desviación máxima de 0,4 cm')
    elif clave=='invertir':
        for i,(a,b,n)in enumerate([('30','36','× 1,2'),('36','40','+ 4'),('40','36','− 4'),('36','30','÷ 1,2')]):
            x=38+(i%2)*284;y=83+i//2*121
            if i%2==0:tarjeta(19,y-57,682,113)
            recta(x+83,y,x+234,y,A[i//2],4)
            diagonal(x+204,y,x+276,y,A[i//2])
            for j,v in enumerate((a,b)):
                s.dot(x+38+j*284,y,36,B[i//2])
                txt(x+38+j*284,y+10,v,29,A[i//2])
            txt(x+177,y-15,n,23,A[i//2])
        s.cap('La vuelta deshace las operaciones en orden inverso')
    elif clave=='tarifa':
        p=ejes(69,215,19,4.7)
        for x,y in [(10,26),(16,35)]:
            recta(*p(x,0),*p(x,y),gray,2);recta(*p(0,y),*p(x,y),gray,2)
        marcas(p,[1,10,16]);marcas(p,[6,26,35],1)
        for x in range(1,17):
            y=6+2*x if x<=10 else 26+1.5*(x-10)
            circulo(p,x,y,blue if x<=10 else mint,6)
        panel([('Hasta 10 afiches','6 + 2x'),('Más de 10','26 + 1,5(x − 10)'),('Con 16 afiches','S/ 35')])
        s.cap('Cantidad en el eje horizontal y costo en soles')
    elif clave=='residuo':
        p=ejes(64,211,57,4.8)
        marcas(p,[1,3,5]);marcas(p,[8,16,24,32],1)
        cadena(p,[(0,12),(5.85,35.4)],blue,4)
        for x,y in [(1,17),(3,21),(5,34)]:
            z=12+4*x
            recta(*p(x,z),*p(x,y),red,6);circulo(p,x,y,red,6)
            a,b=p(x,y)
            txt(a,b+(27 if y<z else -12),('+' if y>z else '')+numero(y-z),20,red,w=44)
        panel([('Distancia','3 km'),('Modelo','24 min'),('Observación','21 min')])
        s.cap('Residuo a los 3 km = 21 − 24 = −3 min')
    elif clave=='giro':
        p=ejes(218,135,29,29,piso=241)
        angulo=atan2(2,3)
        r=13**.5
        cadena(p,[(r*cos(angulo+i*pi/60),r*sin(angulo+i*pi/60))for i in range(61)],'#98b6bd',2)
        for i,(x,y,valor)in enumerate([(3,2,'z'),(-2,3,'iz'),(-3,-2,'−z')]):
            recta(*p(0,0),*p(x,y),A[i],4);circulo(p,x,y,A[i])
            a,b=p(x,y)
            txt(a+(36 if x>0 else -36),b+7,valor,22,A[i],w=48)
        txt(377,127,'Real',19,gray,w=58)
        txt(248,42,'Im',19,gray,w=39)
        panel([('Punto inicial','(3, 2)'),('Giro de 90°','(−2, 3)'),('Giro de 180°','(−3, −2)')])
        s.cap('Cada multiplicación por i gira el punto 90°')
    elif clave=='factor':
        tarjeta(16,16,688,235)
        xs=[203,335,467,599]
        for i,x in enumerate(xs):
            txt(x,66,[1,'−6',11,'−6'][i],32,ink)
            if i:txt(x,126,[0,2,'−8',6][i],31,mint)
            txt(x,204,[1,'−4',3,0][i],34,red if i==3 else blue)
        recta(145,30,145,229)
        recta(145,147,666,147)
        txt(78,68,'2',35,violet)
        txt(78,103,'raíz',19,gray)
        txt(335,237,'Cociente',19,blue)
        txt(599,237,'Resto',19,red)
        s.cap('Al dividir entre x − 2 queda x² − 4x + 3')
    elif clave=='hueco':
        p=ejes(174,206,49,25)
        marcas(p,[-2,2,4]);marcas(p,[2,4,6],1)
        cadena(p,[(-3,-1),(4.6,6.6)],blue,5)
        x,y=p(2,4)
        s.dot(x,y,10,white,red,4)
        txt(x-48,y-13,'(2, 4)',21,red,w=87)
        panel([('Antes de dividir','x ≠ 2'),('Recta','y = x + 2'),('Punto excluido','(2, 4)')])
        s.cap('Una recta con un hueco en x = 2')
    elif clave=='variacion':
        for i,(n,w,h)in enumerate([(3,600,2),(5,1500,3)]):
            y=76+i*116;tarjeta(16,y-54,688,107)
            for j in range(n):
                a=68+j*65
                s.box(a-25,y-12,50,30,A[i],5)
                s.box(a-16,y-32,32,26,white,2,A[i],2)
                s.box(a-18,y+9,36,24,B[i],2,A[i],2)
                recta(a-9,y+17,a+9,y+17,A[i],2)
            txt(456,y-7,str(w),29,ink,w=140)
            txt(456,y+23,'hojas',20,gray)
            txt(612,y-7,str(h)+' h',29,A[i])
            txt(612,y+23,'de trabajo',20,gray,w=138)
        s.cap('Cada impresora produce 100 hojas en una hora')
    elif clave=='factible':
        p=ejes(72,214,23,14.5)
        puntos=[(0,0),(12,0),(6,6),(0,9)]
        s.path('M'+'L'.join('%.2f %.2f'%p(x,y)for x,y in puntos)+'Z',B[1],mint,2)
        cadena(p,[(0,12),(12,0)],blue)
        cadena(p,[(0,9),(14,2)],violet)
        marcas(p,[0,6,12]);marcas(p,[6,9,12],1)
        for x,y in puntos:circulo(p,x,y,red if x==6 else mint,7)
        txt(272,112,'(6, 6)',21,red,w=68)
        panel([('Artículos','x + y ≤ 12'),('Mejor plan','G = S/ 60'),('Tela','x + 2y ≤ 18')])
        s.cap('La zona verde cumple las dos restricciones')
    elif clave=='butacas':
        tarjeta(17,16,403,235)
        for i in range(12):
            k=18+2*i
            for j in range(k):
                s.box(210+(j-k/2)*7.7,30+i*17.5,6.4,12,A[0 if i<6 else 1],1.9)
            if i in (0,1,10,11):txt(389,42+i*17.5,str(k),16,ink,w=34)
        panel([('Fila 1','18 sillas'),('Fila 12','40 sillas'),('Seis parejas','6 × 58 = 348')])
        s.cap('La fila n contiene 18 + 2(n − 1) sillas')
    elif clave=='pagos':
        tarjeta(17,16,403,235)
        for i,v in enumerate([320,160,80,40,20]):
            x=71+i*72;alto=.43*v
            s.box(x-23,203-alto,46,alto,A[i%3],4)
            txt(x,190-alto,v,22,A[i%3],w=68)
            txt(x,231,i+1,19,ink)
        panel([('Aporte inicial','S/ 320'),('Razón','1/2'),('Cinco semanas','S/ 620')])
        s.cap('Aporte semanal en soles')
    elif clave=='binomio':
        tarjeta(17,16,402,235)
        from itertools import combinations
        for i,pos in enumerate(combinations(range(5),3)):
            x=41+(i//5)*191;y=32+(i%5)*42
            for j in range(5):
                c=0 if j in pos else 1
                s.box(x+j*34,y,31,36,B[c],5)
                txt(x+j*34+15,y+25,'2x'if not c else '3',19,A[c],w=30)
        panel([('Selecciones','C(5, 3) = 10'),('En cada fila','2³ × 3² = 72'),('Coeficiente','10 × 72 = 720')])
        s.cap('Tres copias de 2x y dos de 3 en cada producto')
    elif clave=='simples':
        tarjeta(17,16,682,235)
        def razon(x,y,a,b,ancho,color):
            txt(x,y-10,a,28,color,w=ancho)
            recta(x-ancho/2,y,x+ancho/2,y,color,3)
            txt(x,y+34,b,27,color,w=ancho)
        razon(170,87,'6','(x + 1)(x + 3)',236,ink)
        txt(331,97,'=',35)
        razon(423,87,'3','x + 1',107,blue);txt(514,97,'−',35)
        razon(610,87,'3','x + 3',110,violet)
        s.box(75,165,570,53,B[1],11)
        txt(360,201,'3(x + 3) − 3(x + 1) = 6',27,mint)
        s.cap('No se admiten x = −1 ni x = −3')
    elif clave=='paquetes':
        p=ejes(116,223,14,14)
        marcas(p,[4,8,11]);marcas(p,[4,8,13],1)
        for a in range(5):
            for b in range(4):
                circulo(p,2*a+b,a+3*b,'#839db1',4)
        diagonal(*p(0,0),*p(8,4),blue)
        diagonal(*p(8,4),*p(11,13),mint)
        circulo(p,11,13)
        txt(335,52,'(11, 13)',21,red,w=95)
        txt(194,163,'4 A',21,blue,w=72)
        txt(278,116,'3 B',21,mint,w=72)
        panel([('Paquetes A','4 × (2, 1)'),('Paquetes B','3 × (1, 3)'),('Pedido','(11, 13)')])
        s.cap('Eje horizontal de cuadernos y vertical de lapiceros')
    elif clave=='transpuesta':
        tarjeta(17,16,686,235)
        def tabla(rotulos,filas,x,y,w):
            for j,nom in enumerate(rotulos):
                txt(x+j*w,y,nom,19,gray,w=w-2)
            for i,fila in enumerate(filas):
                for j,v in enumerate(fila):
                    color=(i if x<180 else j-1)
                    xx=x+j*w;yy=y+36+i*49
                    if j:
                        s.box(xx-(w-6)/2,yy-26,w-6,42,B[color],8)
                    txt(xx,yy+4,v,21 if j else 18,A[color]if j else ink,w=w-9)
        tabla(['','Día 1','Día 2','Día 3'],[['G1',12,15,11],['G2',9,8,10]],66,86,72)
        diagonal(326,135,388,135,violet)
        tabla(['','G1','G2'],[['Día 1',12,9],['Día 2',15,8],['Día 3',11,10]],449,55,92)
        s.cap('La fila de un grupo se convierte en columna')
    elif clave=='inversa':
        tarjeta(17,16,686,235)
        def matriz(x,filas,color,ancho=53):
            w=ancho*len(filas[0])
            for i,fila in enumerate(filas):
                for j,v in enumerate(fila):txt(x+(j+.5)*ancho,114+i*60,numero(v),30,color,w=ancho-3)
            for z,t in ((x,1),(x+w,-1)):
                recta(z,71,z,195,color);recta(z,71,z+t*10,71,color);recta(z,195,z+t*10,195,color)
        matriz(90,[[1,-1],[-1,2]],blue,60);matriz(252,[[11],[7]],mint,60)
        txt(360,145,'=',38)
        matriz(412,[['11 − 7'],['−11 + 14']],violet,128)
        txt(560,145,'=',32);matriz(594,[[4],[3]],ink)
        txt(150,50,'Inversa',21,blue);txt(282,50,'Datos',21,mint);txt(476,50,'Suma por fila',21,violet);txt(621,50,'Par',21)
        txt(350,232,'Primero se aplica la inversa a la columna de datos',21,gray,w=632)
        s.cap('La mezcla original se invierte y devuelve 4 y 3')
    elif clave=='familia':
        tarjeta(17,16,686,235)
        for i,(etiqueta,color)in enumerate([('Primer grupo',blue),('Segundo grupo',mint),('Tercer grupo',violet)]):
            x=82+210*i
            s.box(x-18,37,18,18,color,4)
            txt(x+79,54,etiqueta,20,ink,w=148)
        for i in range(6):
            x=106+102*i;alt=204
            for j,t in enumerate((i+2,i,10-2*i)):
                if t:
                    h=t*11
                    s.box(x-32,alt-h,64,h,A[j],2)
                    if h>=21:txt(x,alt-h/2+6,t,18,white)
                    else:txt(x+42,alt+1,'1',19,mint)
                    alt-=h
            txt(x,235,'t = '+str(i),20,ink)
        s.cap('Cada reparto suma los mismos 12 turnos')
    elif clave=='incompatible':
        p=ejes(96,218,5.5,6.2)
        for k,c in [(50,blue),(52.5,red)]:
            cadena(p,[(0,k/2),(k,0)],c,4)
        marcas(p,[0,20,40])
        marcas(p,[10,20],1)
        txt(247,56,'Rectas paralelas',21,ink,w=213)
        panel([('Primera hoja','x + 2y = 50'),('Segunda hoja','2x + 4y = 105'),('Al eliminar','0 = 5')],[blue,red,violet])
        s.cap('Al restar dos veces la primera fila queda 0 = 5')
    elif clave=='nucleo':
        tarjeta(17,16,686,235)
        for i,(v,c)in enumerate([('(4, 7, 0)',blue),('(3, 6, 1)',mint)]):
            y=76+i*116
            s.box(48,y-38,180,76,B[i],14)
            txt(138,y+10,v,27,c)
            diagonal(234,y,436,132,c)
        txt(328,58,'(x + z, y + z)',20,gray)
        txt(328,219,'(x + z, y + z)',20,gray)
        s.box(455,79,211,106,B[2],20)
        txt(559,117,'Lectura común',21,violet)
        txt(559,159,'(4, 7)',33,violet)
        s.cap('El cambio (−1, −1, 1) deja la lectura intacta')
    elif clave=='subespacio':
        p=ejes(184,156,24,24)
        cadena(p,[(-3.5,3.5),(3.5,-3.5)],mint,5)
        cadena(p,[(-.9,4.9),(7.3,-3.3)],red,5)
        for a,b,c in [(0,0,mint),(0,4,red),(4,0,red)]:circulo(p,a,b,c,7)
        txt(146,177,'(0, 0)',19,mint,w=68)
        txt(241,62,'(0, 4)',19,red,w=68)
        txt(326,147,'(4, 0)',19,red,w=75)
        panel([('Por el origen','x + y = 0'),('Punto de la recta','(t, −t)'),('Sin el origen','x + y = 4')],[mint,mint,red])
        s.cap('Solo la recta verde es un subespacio')
    elif clave=='cambio':
        p=ejes(75,213,42,42)
        marcas(p,[0,2,4,6]);marcas(p,[2,4],1)
        diagonal(*p(0,0),*p(4,4),blue);diagonal(*p(4,4),*p(6,2),mint)
        diagonal(*p(0,0),*p(6,2),violet);circulo(p,6,2,red)
        txt(159,89,'4u',21,blue);txt(319,78,'2v',21,mint)
        txt(358,163,'(6, 2)',21,violet,w=96)
        panel([('Base auxiliar','(4, 2)'),('Componentes','4u + 2v'),('Ejes habituales','(6, 2)')])
        s.cap('Dos recorridos con el mismo punto final')
    elif clave=='orden':
        p=ejes(216,215,29,29)
        for a,b,c,marca,dx,dy in ((3,1,ink,'(3, 1)',39,-12),(-1,6,blue,'(−1, 6)',-48,4),(-2,3,mint,'(−2, 3)',-48,1)):
            diagonal(*p(0,0),*p(a,b),c)
            circulo(p,a,b,c)
            x,y=p(a,b)
            txt(x+dx,y+dy,marca,21,c,w=82)
        panel([('Estirar y girar','(−1, 6)'),('Girar y estirar','(−2, 3)'),('Vértice original','(3, 1)')],[blue,mint,ink])
        s.cap('El estiramiento solo duplica la coordenada x')
    elif clave=='ortogonal':
        p=ejes(61,218,91,91)
        marcas(p,[1,2,3]);marcas(p,[1,2],1)
        diagonal(*p(0,0),*p(2,2),blue)
        diagonal(*p(2,2),*p(3,1),mint)
        diagonal(*p(0,0),*p(3,1),violet)
        cadena(p,[(1.8,1.8),(2,1.6),(2.2,1.8)],ink,3)
        txt(144,87,'(2, 2)',21,blue)
        txt(343,103,'(3, 1)',21,mint,w=103)
        txt(319,178,'v',22,violet)
        panel([('Parte paralela','(2, 2)'),('Parte perpendicular','(1, −1)'),('Vector original','(3, 1)')])
        s.cap('El residuo es perpendicular a la proyección')
    elif clave=='areaCara':
        tarjeta(18,16,402,236)
        # Vista frontal del plano del triángulo, con sus longitudes reales a escala.
        s.path('M83 202 L83 82 L283 82 L283 202 Z',B[0],blue,3)
        s.path('M83 202 L83 82 L283 202 Z',B[1],mint,4)
        s.path('M83 183 L102 183 L102 202','none',mint,3)
        for x,y,v in ((64,219,'A'),(64,76,'B'),(302,219,'C')):txt(x,y,v,22)
        txt(183,234,'5 cm',21,mint)
        txt(51,149,'3 cm',21,mint,w=52)
        txt(215,52,'Vista de frente',21,gray)
        txt(159,180,'7,5 cm²',20,mint,w=90)
        panel([('Producto vectorial','(0, −9, 12)'),('Paralelogramo','15 cm²'),('Triángulo','7,5 cm²')])
        s.cap('La diagonal separa dos áreas iguales')
    elif clave=='crucePlano':
        p=ejes(74,215,130,22)
        for t in (1,2):recta(*p(t,0),*p(t,3+2*t),gray,2)
        marcas(p,[0,1,2])
        marcas(p,[3,5,7],1)
        recta(*p(0,7),*p(2.46,7),red,4)
        cadena(p,[(0,3),(2.45,7.9)],gray,3)
        cadena(p,[(0,3),(1,5)],blue,7)
        for t in (0,1,2):circulo(p,t,3+2*t,blue if t<2 else red)
        txt(185,46,'Suma = 7',20,red)
        txt(155,161,'Tramo',22,blue)
        panel([('Parámetro','0 ≤ t ≤ 1'),('Suma en la recta','3 + 2t'),('Cruce','t = 2')])
        s.cap('El eje vertical registra la suma x + y + z')
    elif clave=='distanciaPlano':
        p=ejes(79,222,29,29)
        marcas(p,[0,2,4,6]);marcas(p,[2,4,6],1)
        cadena(p,[(0,5),(20/3,0)],blue,5)
        cadena(p,[(.8,4.4),(2,6)],mint,5)
        cadena(p,[(1.04,4.72),(1.36,4.48),(1.12,4.16)],ink,3)
        circulo(p,.8,4.4,blue);circulo(p,2,6,mint)
        txt(177,51,'P',23,mint)
        txt(173,86,'2 cm',21,mint)
        txt(302,135,'3x + 4z = 20',20,blue,w=141)
        txt(308,45,'Vista en x y z',19,gray,w=182)
        panel([('Normal','(3, 0, 4)'),('Distancia','10 / 5 = 2'),('Pie de la normal','(4/5, 1, 22/5)')])
        s.cap('La perpendicular llega al punto más cercano')
    elif clave=='minimos':
        p=ejes(86,216,136,33)
        marcas(p,[0,1,2]);marcas(p,[1,2,3,4,5],1)
        cadena(p,[(0,1.5),(2.3,4.95)],blue,4)
        for x,y in enumerate([2,2,5]):
            ideal=1.5+1.5*x
            recta(*p(x,y),*p(x,ideal),red,6)
            circulo(p,x,ideal,blue,5);circulo(p,x,y,red,7)
        txt(180,86,'y = 1,5 + 1,5x',22,blue,w=184)
        txt(221,179,'−1',18,red)
        panel([('Predicción en x = 1','3'),('Valor observado','2'),('Suma de cuadrados','1,5')])
        s.cap('En rojo aparecen los datos y sus residuos')
    elif clave=='potencias':
        tarjeta(17,16,686,235)
        for i,(a,b) in enumerate([(3,1),(9,1),(27,1),(81,1)]):
            x=96+176*i
            if i>0:diagonal(x-100,132,x-73,132,gray)
            txt(x,60,'Paso '+str(i),23,ink)
            s.box(x-60,82,120,45,B[0],10)
            s.box(x-60,136,120,44,B[1],10)
            txt(x,114,str(a)+'u',24,blue)
            txt(x,167,'v',24,mint)
            txt(x,222,'('+str(a+b)+', '+str(a-b)+')',23,violet,w=142)
        s.cap('La componente sobre u se triplica en cada paso')
    elif clave=='margen':
        tarjeta(18,16,402,236)
        p=lambda x,y:(223+4600*(x-2),131-1050*(y-5))
        s.box(130,68,186,126,B[1],2)
        for i in (-1,0,1):
            x,y=p(2+i*.02,5+i*.06)
            recta(x,33,x,217,blue if i else gray,2)
            recta(94,y,389,y,mint if i else gray,2)
            txt(86,y+6,['4,94','5,00','5,06'][i+1],19,ink,w=57,align='end')
            txt(x,239,['1,98','2,00','2,02'][i+1],19,ink,w=72)
        cadena(p,[(1.97,4.91),(2.03,5.09)],violet,5)
        for i in (-1,1):circulo(p,2+i*.02,5+i*.06,red,5)
        s.dot(223,131,7,white,violet,3)
        panel([('Lectura central','2'),('Margen de entrada','δ = 0,02'),('Margen de salida','ε = 0,06')],[violet,blue,mint])
        s.cap('Una distancia de entrada se triplica en la salida')
    elif clave=='encaje':
        p=ejes(222,134,486,820)
        puntos=[i/1000 for i in range(-360,361)]
        for i in (-1,1):
            cadena(p,[(t,i*t*t) for t in puntos],mint)
        for i in (-1,1):
            cadena(p,[(t,t*t*sin(1/t)) for t in puntos if i*t>0],blue,4)
        s.dot(*p(0,0),5,white,blue,2)
        txt(272,47,'x²',23,mint)
        txt(270,229,'−x²',23,mint)
        txt(158,222,'x² sen(1/x)',18,blue,w=112)
        panel([('Cota superior','x²'),('Valor intermedio','x² sen(1/x)'),('Cota inferior','−x²')],[mint,blue,mint])
        s.cap('Las dos cotas se aproximan a cero')
    elif clave=='asintotas':
        p=ejes(144,155,24,11)
        recta(*p(3,-7),*p(3,11.4),red,3)
        recta(*p(-4,2),*p(10.7,2),mint,3)
        for a,b in [(-400,216),(375,1070)]:
            cadena(p,[(j/100,2+7/(j/100-3))for j in range(a,b+1)],blue,5)
        txt(182,52,'x = 3',20,red,w=62)
        txt(335,70,'y = 2',20,mint,w=72)
        marcas(p,[6,9])
        panel([('Descomposición','2 + 7/(x − 3)'),('Asíntota vertical','x = 3'),('Asíntota horizontal','y = 2')],[blue,red,mint])
        s.cap('Cada rama se acerca a y = 2 en un extremo lejano')
    elif clave=='esquina':
        p=ejes(58,213,42,29)
        cadena(p,[(0,6),(4,2)],blue,6)
        cadena(p,[(4,2),(8,6)],mint,6)
        marcas(p,[2,4,6,8]);marcas(p,[2,4,6],1)
        recta(*p(4,0),*p(4,2),gray,2)
        circulo(p,4,2,violet)
        txt(226,69,'(4, 2)',22,violet)
        panel([('Pendiente izquierda','−1'),('Valor en el vértice','d(4) = 2'),('Pendiente derecha','+1')],[blue,violet,mint])
        s.cap('La gráfica se une aunque las pendientes difieren')
    elif clave=='senal':
        p=ejes(65,219,102,13)
        recta(*p(0,10),*p(pi,10),gray,1)
        cadena(p,[(j*pi/100,10+3*sin(2*j*pi/100)) for j in range(101)],blue,5)
        cadena(p,[(0,10),(.72,10+6*.72)],mint)
        cadena(p,[(.44,13),(1.3,13)],violet)
        for t,c,n in [(0,mint,'0'),(pi/4,violet,'π/4'),(pi/2,blue,'π/2'),(pi,blue,'π')]:
            recta(*p(t,0),*p(t,9 if t!=pi/4 else 12.5),gray,1.4)
            txt(p(t,0)[0],240,n,19,ink)
            circulo(p,t,10+3*sin(2*t),c,6)
        marcas(p,[7,10,13],1)
        panel([('Altura media','10 cm'),('Velocidad inicial','6 cm/s'),('En t = π/4','0 cm/s')],[blue,mint,violet])
        s.cap('La tangente es horizontal en la altura máxima')
    elif clave=='pendienteInversa':
        p=ejes(51,216,14.5,14.5)
        cadena(p,[(0,0),(12.9,12.9)],gray,2)
        puntos=[(j/100,(j/100)**3+j/100)for j in range(221)]
        cadena(p,puntos,blue,4)
        cadena(p,[(b,a)for a,b in puntos],mint,4)
        cadena(p,[(2+i,10+13*i)for i in (-.48,.21)],red,3)
        cadena(p,[(10+i,2+i/13)for i in (-5.9,8.5)],red,3)
        circulo(p,2,10,blue);circulo(p,10,2,mint)
        txt(145,72,'(2, 10)',21,blue,w=84)
        txt(243,171,'(10, 2)',21,mint,w=86)
        txt(281,60,'y = x',18,gray)
        panel([('Entrada y salida','2 ↔ 10'),('Pendiente de f','13'),('Pendiente inversa','1/13')],[violet,blue,mint])
        s.cap('Reflejar la curva intercambia las dos coordenadas')
    elif clave=='tangenteCirculo':
        p=ejes(197,137,19.5,19.5)
        cadena(p,[(5*cos(i*pi/90),5*sin(i*pi/90))for i in range(181)],blue,4)
        cadena(p,[(0,0),(3,4)],mint)
        cadena(p,[(3+4*i,4-3*i)for i in (-.48,1.78)],red)
        cadena(p,[(2.61,3.48),(3.13,3.09),(3.52,3.61)],gray,2)
        circulo(p,3,4,red)
        txt(328,54,'(3, 4)',21,red)
        txt(84,125,'−5',18,ink)
        txt(319,158,'5',18,ink)
        panel([('Radio','5'),('Pendiente del radio','4/3'),('Pendiente tangente','−3/4')],[blue,mint,red])
        s.cap('El radio y la tangente forman un ángulo recto')
    elif clave=='tasaRelativa':
        from math import exp
        p=ejes(80,214,15,0.154)
        cadena(p,[(j/10,500*exp(.004*j))for j in range(211)],blue,5)
        cadena(p,[(0,500),(21,920)],mint)
        marcas(p,[5,10,15,20]);marcas(p,[500,1000],1)
        circulo(p,0,500,mint)
        txt(193,59,'Suscripciones',19,blue)
        txt(353,205,'Meses',17,gray)
        panel([('Cantidad inicial','500'),('Pendiente inicial','20 por mes'),('Tasa relativa','0,04 por mes')],[blue,mint,violet])
        s.cap('La tangente estima el cambio cerca del inicio')
    elif clave=='medio':
        p=ejes(61,213,78,2.72)
        a=7**.5
        cadena(p,[(i/40,(i/40)**3)for i in range(40,161)],blue,5)
        cadena(p,[(1,1),(4,64)],mint)
        cadena(p,[(t,a**3+21*(t-a))for t in (1.81,4.32)],violet)
        marcas(p,[1,2,3,4]);marcas(p,[21,42,64],1)
        for x in (1,4):circulo(p,x,x**3,mint)
        circulo(p,a,a**3,violet)
        txt(283,190,'√7',19,violet)
        panel([('Posición','t³'),('Pendiente media','21 m/s'),('Pendiente en √7','21 m/s')],[blue,mint,violet])
        s.cap('La secante y la tangente son paralelas')
    elif clave=='inflexion':
        p=ejes(218,134,85,36)
        for inicio,fin,c in [(-209,0,blue),(0,209,mint)]:
            cadena(p,[(i/100,(i/100)**3-3*i/100)for i in range(inicio,fin+1)],c,5)
        cadena(p,[(-.82,2.46),(.82,-2.46)],violet,3)
        circulo(p,0,0,violet)
        txt(267,120,'(0, 0)',18,violet)
        marcas(p,[-1,1])
        panel([('Antes del origen','f″ < 0'),('Pendiente en cero','−3'),('Después del origen','f″ > 0')],[blue,violet,mint])
        s.cap('Al descender por el origen cambia la concavidad')
    elif clave=='hospital':
        from math import log
        p=ejes(203,186,372,56)
        cadena(p,[(x/1000,log(1+2*x/1000))for x in range(-295,521)],blue,5)
        cadena(p,[(x,2*x)for x in (-.42,.52)],mint,3)
        circulo(p,0,0,violet,5)
        txt(113,82,'ln(1 + 2x)',20,blue)
        txt(329,120,'y = 2x',19,mint)
        txt(220,215,'0',18,ink)
        panel([('Numerador','ln(1 + 2x)'),('Tangente en cero','y = 2x'),('Razón al acercarse','2')],[blue,mint,violet])
        s.cap('Cerca del origen, el logaritmo se aproxima a 2x')
    elif clave=='newton':
        p=ejes(66,176,153,52)
        cadena(p,[(i/100,(i/100)**2-2)for i in range(98,216)],blue,5)
        cadena(p,[(x,4*x-6)for x in (1.27,2.15)],mint,3)
        cadena(p,[(x,3*x-4.25)for x in (1.1,2.25)],violet,3)
        for x,c in [(2,mint),(1.5,violet)]:
            recta(*p(x,0),*p(x,x*x-2),gray,1.7)
            circulo(p,x,x*x-2,c,5)
        circulo(p,1.5,0,mint,5);circulo(p,17/12,0,violet,5)
        txt(141,60,'y = x² − 2',21,blue)
        txt(301,54,'(2, 2)',19,mint)
        txt(248,130,'x = 1,5',18,violet,w=103)
        txt(326,204,'1,5',19,mint)
        txt(179,207,'17/12',19,violet)
        recta(315,193,298,182,mint,2);recta(215,202,277,180,violet,2)
        panel([('Punto de partida','x₀ = 2'),('Primer corte','x₁ = 1,5'),('Segundo corte','x₂ = 17/12')],[blue,mint,violet])
        s.cap('Cada paso emplea una tangente nueva')
    elif clave=='primitiva':
        p=ejes(69,217,84,3.6)
        for c,t in [(mint,0),(blue,7),(violet,14)]:
            cadena(p,[(i/30,3*(i/30)**2-2*i/30+t)for i in range(112)],c,5)
        marcas(p,[1,2,3,4]);marcas(p,[8,28],1)
        for x,y in [(1,8),(3,28)]:
            circulo(p,x,y,blue)
            txt(p(x,y)[0]-28,p(x,y)[1]-58,'('+str(x)+', '+str(y)+')',18,blue,w=90)
        panel([('Constante 0','s(1) = 1'),('Constante 7','s(1) = 8'),('Constante 14','s(1) = 15')],[mint,blue,violet])
        s.cap('Las tres curvas comparten la misma velocidad')
    elif clave=='promedio':
        p=ejes(65,216,82,6.86)
        s.box(*p(0,18),328,18*6.86,B[1],0)
        cadena(p,[(j/30,14+.75*(j/30)**2) for j in range(121)],blue,5)
        recta(*p(0,18),*p(4,18),mint,3)
        marcas(p,[1,2,3,4]);marcas(p,[14,18,26],1)
        c=4/3**.5
        recta(*p(c,0),*p(c,18),violet,2)
        circulo(p,c,18,violet)
        txt(164,50,'°C',21,gray)
        txt(346,207,'Horas',17,gray)
        panel([('Curva de medición','14 + 3t²/4'),('Temperatura media','18 °C'),('Coinciden a las','8:19 a. m.')],[blue,mint,violet])
        s.cap('La misma integral se reparte en cuatro horas')
    elif clave=='arandelas':
        tarjeta(18,16,402,236)
        s.dot(142,132,100,B[0],blue,3)
        s.dot(142,132,66.67,white,violet,3)
        recta(142,132,242,132,blue,3)
        recta(142,132,142,65,violet,3)
        txt(184,155,'3',20,blue)
        txt(124,109,'2',20,violet)
        txt(323,53,'Perfil',19,ink)
        s.path('M251 90 H275 L323 139 L371 90 H395 V139 H251 Z',B[0],blue,3)
        recta(323,76,323,162,gray,1)
        txt(323,205,'Altura 2 cm',20,ink,w=158)
        panel([('Radio exterior','3 cm'),('Hueco superior','2 cm'),('Área en la cima','5π cm²')],[blue,violet,mint])
        s.cap('Cada arandela corresponde a una altura de la pieza')
    elif clave=='capasCil':
        p=ejes(63,214,151,43)
        s.box(*p(.96,3),13,129,B[1],0)
        recta(*p(1,0),*p(1,3),mint,6)
        cadena(p,[(j/60,4-(j/60)**2)for j in range(121)],blue,5)
        marcas(p,[1,2]);marcas(p,[1,2,3,4],1)
        circulo(p,1,3,mint,6)
        recta(*p(0,.32),*p(1,.32),violet,4)
        txt(132,189,'r = 1',19,violet)
        txt(262,151,'h = 3',19,mint)
        panel([('Borde superior','4 − x²'),('Altura en x = 1','3 cm'),('Radio de esa capa','1 cm')],[blue,mint,violet])
        s.cap('Al girar la franja se forma una capa cilíndrica')
    elif clave=='arcoPlano':
        p=ejes(56,216,105,51)
        cadena(p,[(0,0),(3,12**.5)],mint,3)
        cadena(p,[(j/50,(j/50)**1.5*2/3) for j in range(151)],blue,5)
        for x,y in [(0,0),(3,12**.5)]:circulo(p,x,y,violet)
        marcas(p,[1,2,3]);marcas(p,[1,2,3],1)
        txt(155,57,'En metros',18,gray)
        panel([('Ancho','3 m'),('Distancia directa','√21 m'),('Arco completo','14/3 m')],[violet,mint,blue])
        s.cap('La longitud de la curva supera la del segmento')
    elif clave=='trabajo':
        p=ejes(67,213,36,10)
        s.path('M139 213 V173 L355 53 V213 Z',B[1],mint,2)
        cadena(p,[(0,0),(9,18)],blue,4)
        marcas(p,[2,4,6,8]);marcas(p,[4,8,12,16],1)
        for x in (2,8):circulo(p,x,2*x,violet)
        txt(150,52,'Fuerza (N)',19,ink)
        txt(381,241,'cm',17,gray)
        txt(272,173,'0,6 J',22,mint)
        panel([('Constante','200 N/m'),('Intervalo','2 a 8 cm'),('Trabajo','10 N × 0,06 m')],[blue,violet,mint])
        s.cap('Para obtener julios se convierte el ancho a metros')
    elif clave=='centroBarra':
        p=ejes(58,153,163,39)
        s.path('M58 153 V114 L384 36 V153 Z',B[0],blue,3)
        marcas(p,[1,2]);marcas(p,[1,2,3],1);txt(46,176,'0',18,ink)
        a=7/6
        recta(*p(a,3.1),*p(a,0),violet,2)
        txt(187,60,'7/6 m',19,violet)
        for j in range(10):
            s.box(58+32.6*j,197,32,16,B[0]if j<5 else blue,1)
            for b in range(1+j//3):s.dot(63+32.6*j+7*b,205,2.6,ink if j<5 else white)
        s.path('M248 214 l-17 23 h34 Z',violet)
        panel([('Densidad','1 + x'),('Masa','4 kg'),('Centro de masa','7/6 m')],[blue,ink,violet])
        s.cap('La posición de equilibrio queda a la derecha del medio')
    elif clave=='cuadradoSeno':
        p=ejes(62,205,102,154)
        for j in range(80):
            t=(j+.5)*pi/80
            recta(*p(t,0),*p(t,sin(t)**2),B[0],3.95)
        cadena(p,[(i*pi/120,sin(i*pi/120)**2)for i in range(121)],blue,5)
        recta(*p(0,.5),*p(pi,.5),mint,3)
        marcas(p,[.5,1],1)
        for i,n in [(0,'0'),(.25,'π/4'),(.5,'π/2'),(.75,'3π/4'),(1,'π')]:
            txt(p(i*pi,0)[0]-(15 if not i else 0),232,n,20,ink)
        panel([('Señal','sen²x'),('Integral','π/2'),('Promedio','1/2')],[blue,violet,mint])
        s.cap('El cuadrado del seno permanece entre cero y uno')
    elif clave=='sustitucionTrig':
        p=ejes(68,211,59,59)
        cadena(p,[(3*cos(i*pi/180),3*sin(i*pi/180))for i in range(91)],blue,4)
        q=27**.5/2
        cadena(p,[(0,0),(q,0),(q,1.5),(0,0)],mint,4)
        cadena(p,[(.83*cos(i*pi/180),.83*sin(i*pi/180))for i in range(31)],violet,4)
        txt(156,196,'π/6',17,violet)
        txt(134,148,'3',21,mint)
        txt(270,169,'3/2',20,ink)
        marcas(p,[3])
        txt(317,65,'x = 3 sen θ',20,blue,w=145)
        txt(318,95,'x/3 = 1/2',19,violet,w=154)
        panel([('Hipotenusa','3'),('Cateto opuesto','3/2'),('Ángulo','π/6')],[blue,mint,violet])
        s.cap('El cateto opuesto es la mitad de la hipotenusa')
    elif clave=='partesSimples':
        p=ejes(60,214,320,67)
        for funcion,c in [(lambda x:2/(x+1),blue),(lambda x:1/(x+2),mint),(lambda x:2/(x+1)+1/(x+2),violet)]:
            cadena(p,[(i/100,funcion(i/100))for i in range(101)],c,5)
            circulo(p,1,funcion(1),c,5)
        marcas(p,[.5,1]);marcas(p,[1,2],1);txt(49,236,'0',18,ink)
        txt(282,52,'Suma de alturas',20,violet)
        panel([('Primera fracción','2/(x + 1)'),('Segunda fracción','1/(x + 2)'),('Integral de la suma','ln 6')],[blue,mint,violet])
        s.cap('Los dos términos se suman en cada punto de la base')
    elif clave=='impropia':
        from math import log
        p=ejes(59,215,32,13)
        cadena(p,[(i/10,6-60/i)for i in range(10,106)],blue,5)
        cadena(p,[(i/10,6*log(i/10))for i in range(10,106)],red,5)
        recta(*p(0,6),*p(10.5,6),mint,2)
        marcas(p,[1,4,7,10]);marcas(p,[6,12],1)
        txt(142,57,'Litros',19,ink)
        txt(342,206,'Horas',18,gray)
        panel([('Acumulado acotado','6 − 6/R'),('Valor límite','6 litros'),('Sin límite finito','6 ln R')],[blue,mint,red])
        s.cap('Los dos acumulados crecen de manera distinta')
    elif clave=='geometrica':
        p=ejes(61,214,57,1.09)
        for i in range(1,6):
            v=80*(.5**(i-1))
            s.box(p(i,v)[0]-14,p(i,v)[1],28,1.09*v,B[0],2,blue,1.5)
        recta(*p(0,160),*p(6,160),mint,2)
        serie=[(i,160*(1-.5**i))for i in range(1,6)]
        cadena(p,serie,violet)
        for a,b in serie:circulo(p,a,b,violet,5)
        marcas(p,range(1,6));marcas(p,[80,160],1)
        txt(261,151,'Semanas',18,gray)
        panel([('Barras','Aporte semanal'),('Suma de 5 semanas','155'),('Total proyectado','160')],[blue,violet,mint])
        s.cap('Disminuyen los aportes y crece la suma parcial')
    elif clave=='alternada':
        from math import log
        p=ejes(63,214,41,173)
        recta(*p(0,log(2)),*p(8.3,log(2)),mint,3)
        suma=0
        puntos=[]
        for i in range(1,9):
            suma+=(-1)**(i+1)/i
            puntos.append((i,suma))
        cadena(p,puntos,gray,2)
        for x,y in puntos:circulo(p,x,y,violet if x%2 else blue)
        marcas(p,range(1,9));marcas(p,[.5,1],1)
        txt(252,191,'Cantidad de términos',19,gray)
        panel([('Suma de 4','7/12'),('Suma de 5','47/60'),('Entre ambas','ln 2')],[blue,violet,mint])
        s.cap('Los extremos se acercan a la misma altura')
    elif clave=='maclaurin':
        from math import exp
        p=ejes(60,213,169,55)
        a=[j/50 for j in range(0,57)]
        cadena(p,[(x,exp(x))for x in a],blue,4)
        cadena(p,[(x,1+x+x*x/2+x*x*x/6)for x in a],violet,2.6)
        marcas(p,[.2,1]);marcas(p,[1,2,3],1)
        recta(*p(.2,0),*p(.2,exp(.2)),mint,2)
        circulo(p,.2,exp(.2),mint,5)
        txt(328,90,'x = 0,2',20,ink)
        txt(328,127,'1,221402…',20,blue)
        txt(328,164,'1,221333…',20,violet)
        panel([('Valor de exp(0,2)','1,221402…'),('Aproximación','1,221333…'),('Cota del error','< 0,000134')],[blue,violet,mint])
        s.cap('En la escala del dibujo la diferencia apenas se ve')
    elif clave=='areaPolar':
        p=ejes(77,133,48,48)
        s.dot(*p(2,0),96,B[0],blue,3)
        recta(*p(0,0),*p(4,0),mint,3)
        for i in (-2,-1,1,2):
            t=i*pi/6
            r=4*cos(t)
            recta(*p(0,0),*p(r*cos(t),r*sin(t)),gray,1.6)
        recta(*p(2,0),*p(2,2),violet,4)
        circulo(p,2,0,violet,6)
        txt(190,153,'(2, 0)',19,violet)
        txt(304,116,'(4, 0)',19,ink)
        txt(56,154,'0',19,ink)
        txt(339,70,'r = 4 cos θ',19,blue,w=128)
        panel([('Radio geométrico','2'),('Diámetro','4'),('Área del disco','4π')],[violet,mint,blue])
        s.cap('El polo queda en el borde del disco')
    elif clave=='helice':
        tarjeta(18,16,402,236)
        q=lambda a,b,c:(134+55*a/3-27*b/3,215-5.5*c+16*a/3+9*b/3)
        for h in (0,8*pi):
            cadena(lambda a,b:q(a,b,h),[(3*cos(t*pi/42),3*sin(t*pi/42))for t in range(85)],gray,2)
        for a,b in [(-2.68,1.34),(2.68,-1.34)]:
            recta(*q(a,b,0),*q(a,b,8*pi),gray,2)
        recta(*q(3,0,0),*q(3,0,8*pi),mint,4)
        s.path('M'+'L'.join('%.2f %.2f'%q(3*cos(t*pi/60),3*sin(t*pi/60),4*t*pi/60)for t in range(121)),'none',blue,5)
        for h in (0,8*pi):s.dot(*q(3,0,h),6,red,white,1.5)
        recta(246,206,366,206,gray,3)
        recta(366,206,366,46,mint,4)
        recta(246,206,366,46,blue,5)
        txt(302,232,'6π',22,ink)
        txt(387,132,'8π',19,mint,w=37)
        txt(266,119,'10π',21,blue)
        panel([('Rapidez','5 cm/s'),('Subida','8π cm'),('Arco de una vuelta','10π cm')],[violet,mint,blue])
        s.cap('Al extender el cilindro, la hélice queda en diagonal')
    elif clave=='dominioelipse':
        p=ejes(218,133,28,28)
        for radio,c,relleno in [(6,blue,B[0]),(20**.5,mint,B[1])]:
            s.path('M'+'L'.join('%.2f %.2f'%p(radio*cos(t*pi/60),radio*sin(t*pi/60)/2)for t in range(121))+' Z',relleno,c,4)
        recta(30,133,404,133,gray,2)
        recta(218,30,218,237,gray,2)
        txt(78,158,'−6',18,ink)
        txt(359,158,'6',18,ink)
        txt(201,41,'3',18,ink)
        txt(190,238,'−3',18,ink)
        circulo(p,0,0,violet,6)
        txt(279,109,'h = 4',20,mint)
        panel([('Semiejes de la base','6 m y 3 m'),('Plano de corte','h = 4 m'),('Altura máxima','6 m')],[blue,mint,violet])
        s.cap('El contorno interior representa la sección a 4 m')
    elif clave=='caminoslimite':
        p=ejes(177,187,80,80)
        for a,b,c in [(2.6,0,blue),(1.9,1.9,mint)]:
            diagonal(*p(a,b),*p(.12,.12 if b else 0),c)
            for f in (.37,.71,.98):circulo(p,a*f,b*f,c,5)
        s.dot(*p(0,0),8,white,red,3)
        txt(208,72,'y = x',21,mint,w=89)
        txt(322,217,'y = 0',21,blue)
        panel([('Sobre el eje','R = 0'),('Sobre la diagonal','R = 1/2'),('Límite conjunto','No existe')],[blue,mint,red])
        s.cap('Los dos caminos se acercan al mismo punto')
    elif clave=='aproxplano':
        p=ejes(214,198,1010,1390)
        cadena(p,[(i/1000,3*(i/1000)**2)for i in range(-180,181)],blue,5)
        recta(*p(-.18,0),*p(.18,0),mint,4)
        recta(*p(.1,0),*p(.1,.03),red,4)
        circulo(p,.1,.03,blue,6)
        circulo(p,.1,0,mint,6)
        txt(198,226,'0',18,gray)
        txt(316,226,'0,1',18,gray)
        txt(124,68,'6 + 3t²',22,blue)
        txt(353,184,'0,03',19,red,w=73)
        panel([('Aproximación','6'),('Altura exacta','6,03'),('Error absoluto','0,03')],[mint,blue,red])
        s.cap('Corte de la superficie con x = 2 + t, y = 1 − t')
    elif clave=='cadenaespacial':
        tarjeta(18,16,402,236)
        for i,(variable,v,color)in enumerate([('Eje x',4,blue),('Eje y',-2,red),('Local',-1,violet),('Total',1,mint)]):
            y=39+52*i
            txt(70,y+19,variable,20,ink,w=84)
            s.box(220+min(0,v*34),y,34*abs(v),25,color,5)
            txt(220+v*34+(22 if v>0 else -22),y+20,numero(v),20,color,w=39)
        recta(220,26,220,235,gray,2)
        panel([('Por el recorrido','+2 °C/min'),('En un sitio fijo','−1 °C/min'),('Tasa observada','+1 °C/min')],[blue,violet,mint])
        s.cap('Tres aportes simultáneos a la variación de temperatura')
    elif clave=='direccionunitaria':
        p=ejes(167,158,154,154)
        diagonal(*p(0,0),*p(.6,.8),blue)
        diagonal(*p(0,0),*p(12/13,-5/13),mint)
        recta(*p(12/13,-5/13),*p(.6*3.2/13,.8*3.2/13),gray,2)
        circulo(p,.6*3.2/13,.8*3.2/13,red,5)
        txt(320,60,'Ruta',23,blue)
        txt(217,239,'Mayor subida',18,mint,w=141)
        txt(98,96,'Proyección',18,red,w=123)
        panel([('Rumbo unitario','(3/5, 4/5)'),('Subida máxima','13 cm/m'),('Por la ruta','3,2 cm/m')],[blue,mint,red])
        s.cap('Dos direcciones de longitud uno en el mapa')
    elif clave=='lagrangemalla':
        tarjeta(18,16,402,236)
        s.box(70,75,293,146.5,B[0],0)
        for j in range(15):
            recta(70+j*20,73,83+j*20,59,gray,2)
        recta(68,75,365,75,gray,6)
        recta(70,75,70,221.5,mint,6)
        recta(70,221.5,363,221.5,mint,6)
        recta(363,221.5,363,75,mint,6)
        txt(215,48,'Pared',21,gray)
        txt(214,134,'Área máxima',20,ink)
        txt(214,174,'200 m²',30,blue)
        txt(42,156,'10',19,mint,w=41)
        txt(390,156,'10',19,mint,w=41)
        txt(215,245,'20 m',19,mint)
        panel([('Malla disponible','40 m'),('Lado repetido','10 m'),('Frente','20 m')],[mint,mint,mint])
        s.cap('Solo se cercan los tres lados marcados en verde')
    elif clave=='franjatriangular':
        p=ejes(124,218,175,175)
        s.path('M124 218 L124 43 L299 43 Z',B[0],blue,3)
        marcas(p,[1]);marcas(p,[1],1)
        for j in [1,2,3,4,5,6,7]:
            y=j/8
            recta(*p(0,y),*p(y,y),mint if j==5 else white,4 if j==5 else 2)
        circulo(p,5/8,5/8,mint,5)
        txt(247,179,'x = y',21,blue)
        txt(320,106,'ancho y',20,mint,w=120)
        recta(238,108.625,265,108.625,mint,2)
        panel([('Alturas','0 ≤ y ≤ 1'),('Corte a altura y','0 ≤ x ≤ y'),('Integral','(e − 1) / 2')],[blue,mint,violet])
        s.cap('Al cambiar el orden, integramos primero respecto de x')
    elif clave=='anillopolar':
        tarjeta(18,16,402,236)
        s.dot(213,134,101,B[0],blue,3)
        s.dot(213,134,101/3,white,blue,3)
        p=lambda r,t:(213+101/3*r*cos(t),134-101/3*r*sin(t))
        s.path('M'+'L'.join('%.2f %.2f'%p(r,t/100)for r,t in [(3,j)for j in range(25,66)]+[(1,j)for j in range(65,24,-1)])+' Z',B[1],mint,3)
        recta(*p(0,0),*p(3,0),gray,2)
        diagonal(*p(0,0),*p(3,2.3),blue)
        txt(126,46,'3',22,blue)
        txt(229,125,'1',19,blue)
        txt(339,80,'dθ',21,mint,w=45)
        panel([('Radios','1 m y 3 m'),('Área','8π m²'),('Masa','104π/3 g')],[blue,violet,mint])
        s.cap('A igual ángulo, el arco exterior es tres veces mayor')
    elif clave=='cilindroparabola':
        tarjeta(18,16,402,236)
        p=lambda a,b:(218+78*a,202-41*b)
        for t in (0,1,2,3):
            r=(4-t)**.5
            s.path('M'+'L'.join('%.2f %.2f'%p(r*cos(j*pi/60),t+.4*r*sin(j*pi/60))for j in range(121))+' Z',B[1] if t==2 else 'none',mint if t==2 else gray,3 if t==2 else 1.5)
        cadena(p,[(i/30,4-(i/30)**2)for i in range(-60,61)],blue,5)
        recta(*p(0,0),*p(0,4),gray,2)
        recta(*p(0,2),*p(2**.5,2),mint,4)
        txt(356,88,'r = √2',19,mint,w=86)
        recta(331,114,344,97,mint,2)
        txt(217,32,'4',19,blue)
        panel([('Radio de la base','2 m'),('Sección a 2 m','2π m²'),('Volumen','8π m³')],[blue,mint,violet])
        s.cap('A mayor altura, los discos se hacen más pequeños')
    elif clave=='centromasa':
        tarjeta(18,16,402,236)
        for i,c in enumerate(['#e7f0fc','#d5e6fd','#bfdbfe','#9bc6fa','#74aef8','#558ee8','#3876dc','#2255c4']):
            s.box(48+43*i,49,43.5,172,c,0)
        for j,c in [(1,gray),(7/6,red)]:
            x=48+172*j
            recta(x,49,x,221,c,2)
            s.dot(x,135,7,c,white,2)
        txt(204,92,'1',20,ink,w=44)
        txt(277,92,'7/6',20,ink,w=43)
        txt(220,242,'Densidad creciente hacia la derecha',17,gray,w=360)
        panel([('Masa total','4 kg'),('Centro geométrico','(1, 1/2)'),('Centro de masa','(7/6, 1/2)')],[blue,gray,red])
        s.cap('El punto de equilibrio avanza un sexto de metro')
    elif clave=='cambiolineal':
        tarjeta(18,16,402,236)
        s.box(32,93,132,66,B[0],1,blue,3)
        txt(98,84,'4',20,blue)
        txt(98,135,'Área 8',21,blue,w=116)
        txt(178,134,'2',20,blue)
        diagonal(195,126,228,126,ink)
        p=lambda x,y:(242+52*x,164-52*y)
        s.path('M'+'L'.join('%.2f %.2f'%p(*par)for par in [(0,0),(2,2),(3,1),(1,-1)])+' Z',B[1],mint,3)
        txt(319,141,'Área 4',19,mint,w=85)
        txt(98,215,'Plano (u, v)',18,gray,w=145)
        txt(315,239,'Plano (x, y)',18,gray,w=145)
        panel([('Rectángulo','4 × 2 = 8'),('Factor de área','1/2'),('Integral de x + y','8')],[blue,mint,violet])
        s.cap('El valor absoluto del determinante reduce el área a la mitad')
    elif clave=='trabajopotencial':
        p=ejes(78,203,139,139)
        for i,(x,y,u,v)in enumerate([(0,0,2,0),(2,0,2,1),(0,0,2,1)]):
            diagonal(*p(x,y),*p(u,v),[mint,mint,blue][i])
        for x,y in [(0,0),(2,1)]:circulo(p,x,y)
        txt(77,231,'(0, 0)',19,ink,w=85)
        txt(351,45,'(2, 1)',19,ink,w=88)
        txt(193,180,'0 J',20,mint)
        txt(384,139,'5 J',19,mint,w=45)
        txt(183,115,'5 J',21,blue)
        panel([('Potencial inicial','0'),('Potencial final','5'),('Trabajo','5 J')],[blue,mint,red])
        s.cap('El trabajo coincide para la recta y la ruta por tramos')
    elif clave=='greenrectangulo':
        tarjeta(18,16,402,236)
        p=lambda x,y:(90+83*x,214-83*y)
        s.box(*p(0,2),249,166,B[1],0)
        for j,(x,y,u,v,n)in enumerate([(0,0,3,0,'0'),(3,0,3,2,'+6'),(3,2,0,2,'+6'),(0,2,0,0,'0')]):
            diagonal(*p(x,y),*p(u,v),blue)
            txt(*[(213,241),(371,138),(214,40),(64,138)][j],n,20,blue)
        txt(215,122,'Área = 6',23,mint)
        txt(215,155,'Giro local = 2',23,mint)
        panel([('Sentido','Antihorario'),('Suma del borde','0 + 6 + 6 + 0'),('Circulación','12')],[blue,blue,mint])
        s.cap('La circulación es dos veces el área del rectángulo')
    elif clave=='flujocaja':
        tarjeta(18,16,402,236)
        p=lambda a,b,c:(135+72*a-24*b,174+13*b-83*c)
        for cara,color in [([(0,0,0),(0,3,0),(0,3,1),(0,0,1)],B[0]), ([(2,3,0),(2,0,0),(2,0,1),(2,3,1)],B[2]), ([(0,3,0),(2,3,0),(2,3,1),(0,3,1)],B[1]), ([(0,0,1),(2,0,1),(2,3,1),(0,3,1)],B[0])]:
            s.path('M'+'L'.join('%.2f %.2f'%p(*k)for k in cara)+' Z',color,gray,2)
        diagonal(169,29,169,103,red)
        diagonal(*p(2,1.5,.5),*p(3.44,1.5,.5),blue)
        diagonal(*p(1,3,.5),*p(.92,6.1,.5),mint)
        txt(200,52,'−6',20,red)
        txt(347,140,'+6',20,blue)
        txt(32,184,'+12',18,mint,w=52)
        panel([('Divergencia','2 por segundo'),('Volumen','6 m³'),('Flujo exterior','12 m³/s')],[violet,blue,mint])
        s.cap('Las flechas muestran el sentido del flujo en cada cara')
    elif clave=='stokesdisco':
        tarjeta(18,16,402,236)
        p=lambda a,b:(218+128*a,176-128*b)
        cadena(p,[(cos(j*pi/100),sin(j*pi/100))for j in range(101)],gray,3)
        s.path('M'+'L'.join('%.2f %.2f'%p(cos(j*pi/65),.32*sin(j*pi/65)) for j in range(131))+' Z',B[0],blue,3)
        diagonal(*p(0,0),*p(0,1.13),mint)
        for j in (0,pi):
            diagonal(*p(cos(j-.16),.32*sin(j-.16)),*p(cos(j+.16),.32*sin(j+.16)),blue)
        txt(324,60,'Normal',20,mint,w=116)
        txt(219,203,'Área 4π',18,ink,w=130)
        panel([('Radio','2'),('Normal del disco','(0, 0, 1)'),('Circulación','8π')],[blue,mint,violet])
        s.cap('El disco y la semiesfera comparten la curva orientada')
    elif clave.startswith('edo'):
        from math import exp,sqrt
        def marcas_tiempo(valores,t=233):
            for v in valores:
                x,y=p(v,0)
                recta(x,y-3,x,y+4,gray,2)
                txt(x,t,numero(v),19,ink,w=55)
        def trazar(funcion,desde,hasta,tono=blue,ancho=4):
            paso=(hasta-desde)/180
            cadena(p,[(desde+j*paso,funcion(desde+j*paso))for j in range(181)],tono,ancho)
        if clave=='edocampo':
            p=ejes(90,212,87,66)
            for i in range(0,7):
                for j in range(1,6):
                    a,b=i/2,j/2
                    delta=12/(87**2+(66*(a-b))**2)**.5
                    cadena(p,[(a-delta,b-delta*(a-b)),(a+delta,b+delta*(a-b))],mint if a==b else gray,3)
            cadena(p,[(0,0),(2.62,2.62)],violet,2)
            trazar(lambda t:t-1+exp(1-t),0,3.35,blue,5)
            marcas(p,[1,2,3]);marcas(p,[1,2],1)
            circulo(p,1,1)
            s.box(139,89,76,35,white,7)
            txt(177,114,'(1, 1)',18,red)
            panel([('Regla local','y′ = x − y'),('Pendiente nula','y = x'),('En el mínimo','y″ = 1')])
            s.cap('La solución azul toca una dirección horizontal en (1, 1)')
        elif clave=='edopolo':
            p=ejes(152,194,300,15)
            for y in range(35,220,16):recta(302,y,302,y+7,red,2)
            trazar(lambda t:2/(1-2*t),-.38,.404,blue,5)
            marcas(p,[0,.5]);marcas(p,[6,10],1)
            circulo(p,0,2)
            txt(358,66,'t = 0,5',19,red)
            panel([('Dato inicial','y(0) = 2'),('Solución','2 / (1 − 2t)'),('Intervalo','t < 0,5')])
            s.cap('La rama inicial termina al llegar al polo')
        elif clave=='edounicidad':
            p=ejes(70,205,75,36)
            marcas(p,[1,2,3,4]);marcas(p,[1,2,3,4],1)
            trazar(lambda t:0,0,4.32,violet,7)
            trazar(lambda t:max(0,t-2)**2,0,4.16,blue,4)
            circulo(p,2,0);circulo(p,4,4);circulo(p,4,0,violet)
            panel([('Punto común','y(0) = 0'),('Salida','t = 2'),('Al tiempo cuatro','4 frente a 0')])
            s.cap('Una trayectoria sigue en cero y otra empieza a subir')
        elif clave=='edofactor':
            p=ejes(66,210,99,30)
            marcas(p,[1,2,3]);marcas(p,[2,4,6],1)
            trazar(lambda t:2*t,0,3,mint)
            trazar(lambda t:2*t-1+4*exp(-2*t),0,3.25,blue,5)
            circulo(p,0,3)
            recta(*p(2.5,5),*p(2.5,4+4*exp(-5)),violet,5)
            panel([('Dato inicial','y(0) = 3'),('Referencia','2t'),('Desfase al final','Tiende a 1')])
            s.cap('La respuesta y la referencia se acercan a rectas paralelas')
        elif clave=='edotanque':
            tarjeta(18,16,402,236)
            s.box(90,96,242,105,B[0],2)
            s.path('M87 61V206H335V61',l=ink,lw=5)
            s.path('M37 53H140V83',l=mint,lw=5)
            diagonal(140,73,140,116,mint)
            s.dot(335,166,6,blue)
            diagonal(335,166,398,166,blue)
            txt(215,136,'100 L',30,blue)
            txt(215,177,'M(t) gramos',23,ink)
            txt(226,61,'5 L/min',22,mint)
            txt(372,142,'5 L/min',18,blue,w=65)
            txt(212,236,'Volumen constante',19,gray)
            panel([('Masa inicial','50 g'),('Tasa de salida','M / 20'),('A los 20 min','18,39 g')])
            s.cap('Entra agua limpia y sale una mezcla uniforme')
        elif clave=='edocambio':
            p=ejes(71,208,60,13)
            nivel=20*(1-exp(-1))
            marcas(p,[1,2,3,4,5]);marcas(p,[4,8,12],1)
            for t in [2,4]:
                b=nivel*exp(-(t-2)/2)
                recta(*p(t,0),*p(t,b),gray,2)
            trazar(lambda t:20*(1-exp(-t/2)),0,2,blue,5)
            trazar(lambda t:nivel*exp(-(t-2)/2),2,5.3,mint,5)
            circulo(p,2,nivel);circulo(p,4,nivel/exp(1))
            panel([('Volumen inicial','0 L'),('Minuto 2','12,64 L'),('Minuto 4','4,65 L')])
            s.cap('El volumen es continuo cuando se interrumpe la entrada')
        elif clave=='edowronskiano':
            p=ejes(69,134,92,76)
            trazar(lambda t:cos(2*t),0,3.6,blue)
            trazar(lambda t:sin(2*t),0,3.6,mint)
            marcas_tiempo([1,2,3]);marcas(p,[-1,1],1)
            circulo(p,0,1,blue);circulo(p,0,0,mint)
            panel([('Primera función','cos(2t)'),('Segunda función','sen(2t)'),('Wronskiano','W(0) = 2')])
            s.cap('Dos funciones independientes permiten ajustar dos datos')
        elif clave=='edoreales':
            p=ejes(65,205,155,34)
            trazar(lambda t:3*exp(-2*t),0,2.12,mint,3)
            trazar(lambda t:2*exp(-3*t),0,2.12,violet,3)
            trazar(lambda t:3*exp(-2*t)+2*exp(-3*t),0,2.12,blue,5)
            marcas(p,[.5,1,1.5,2]);marcas(p,[1,2,3,4,5],1)
            panel([('Suma al inicio','5'),('Modo lento','3 exp(−2t)'),('Modo rápido','2 exp(−3t)')])
            s.cap('El modo lento domina la suma cuando pasa el tiempo')
        elif clave=='edodoble':
            p=ejes(76,204,127,128)
            marcas(p,[.5,1,1.5,2,2.5]);marcas(p,[.5,1],1)
            trazar(lambda t:(1+4*t)*exp(-2*t),0,2.51,blue,5)
            maximo=2*exp(-.5)
            recta(*p(.25,0),*p(.25,maximo),mint,2)
            circulo(p,.25,maximo)
            txt(198,48,'t = 0,25',19,red)
            panel([('Raíz doble','r = −2'),('Posición inicial','1'),('Valor máximo','2 exp(−0,5)')])
            s.cap('La respuesta sube al inicio y después tiende a cero')
        elif clave=='edocomplejo':
            p=ejes(65,134,70,48)
            for signo in [1,-1]:trazar(lambda t:signo*2*exp(-t),0,4.8,mint,2)
            trazar(lambda t:2*exp(-t)*cos(3*t),0,4.8,blue,5)
            marcas_tiempo([1,2,3,4]);marcas(p,[-2,-1,1,2],1)
            panel([('Señal','2 exp(−t) cos(3t)'),('Envolvente superior','2 exp(−t)'),('Vuelta de fase','2π / 3')])
            s.cap('Las dos envolventes limitan la oscilación')
        elif clave=='edoparticular':
            p=ejes(69,147,75,29)
            trazar(lambda t:2*t-3,0,3.41,mint,3)
            trazar(lambda t:4*exp(-t)-exp(-2*t)+2*t-3,0,3.4,blue,5)
            circulo(p,0,0)
            marcas(p,[1,2,3]);marcas(p,[-2,2,4],1)
            panel([('Respuesta','y(0) = y′(0) = 0'),('Particular','2t − 3'),('Transitorios','Tienden a 0')])
            s.cap('La respuesta se acerca a la recta de la solución particular')
        elif clave=='edoresonancia':
            p=ejes(69,210,42,298)
            trazar(lambda t:t*t*exp(-t),0,7.8,blue,5)
            marcas(p,[1,2,3,4,5,6,7]);marcas(p,[.2,.4],1)
            circulo(p,2,4*exp(-2))
            txt(221,46,'t = 2',19,red)
            panel([('Raíz doble','−1'),('Factor nuevo','t²'),('Respuesta','t² exp(−t)')])
            s.cap('El máximo es finito y el término vuelve a cero')
        elif clave=='edoenergia':
            p=ejes(67,206,120,420)
            trazar(lambda t:.36*cos(3*t)**2,0,2.7,blue,4)
            trazar(lambda t:.36*sin(3*t)**2,0,2.7,mint,4)
            recta(*p(0,.36),*p(2.7,.36),violet,3)
            marcas(p,[.5,1,1.5,2,2.5]);marcas(p,[.18,.36],1)
            panel([('Potencial','0,36 cos²(3t)'),('Cinética','0,36 sen²(3t)'),('Suma','0,36 J')])
            s.cap('Una energía aumenta mientras disminuye la otra')
        elif clave=='edoamortigua':
            p=ejes(68,169,92,123)
            trazar(lambda t:exp(-t)*(cos(sqrt(8)*t)+sin(sqrt(8)*t)/sqrt(8)),0,3.55,blue)
            trazar(lambda t:(1+3*t)*exp(-3*t),0,3.55,mint)
            trazar(lambda t:(9*exp(-t)-exp(-9*t))/8,0,3.55,violet)
            marcas_tiempo([1,2,3]);marcas(p,[.5,1],1)
            panel([('Subamortiguado','c = 2'),('Crítico','c = 6'),('Sobreamortiguado','c = 10')])
            s.cap('Las tres curvas parten de uno con velocidad inicial cero')
        elif clave=='edoforzada':
            p=ejes(66,121,46,8)
            for signo in [1,-1]:trazar(lambda t:signo*1.5*t,0,7.1,mint,2)
            trazar(lambda t:1.5*t*sin(2*t),0,7.1,blue,5)
            marcas_tiempo([2,4,6]);marcas(p,[-10,-5,5,10],1)
            panel([('Respuesta','1,5t sen(2t)'),('Cota superior','1,5t'),('Frecuencia angular','2 rad/s')])
            s.cap('En el modelo ideal, la amplitud aumenta con el tiempo')
        elif clave=='edoserie':
            tarjeta(18,16,402,236)
            for j,(nombre,datos)in enumerate([('Índices pares',['1','−1/2','1/24']),('Índices impares',['2','−1/3','1/60'])]):
                y=97+j*108
                txt(218,y-41,nombre,22,ink)
                for i,dato in enumerate(datos):
                    x=95+i*125
                    s.box(x-49,y-26,98,52,B[j],10)
                    txt(x,y+9,dato,26,A[j],w=90)
                    if i<2:diagonal(x+50,y,x+73,y,gray)
            panel([('Inicio par','a₀ = 1'),('Inicio impar','a₁ = 2'),('Expansión de','cos x + 2 sen x')])
            s.cap('La recurrencia de segundo orden avanza dos índices')
        else:
            raise ValueError('Esquema de ecuaciones diferenciales desconocido '+clave)
    elif clave.startswith('prob'):
        def rotulo(x,y,t,color=ink,ancho=365,tam=21):
            txt(x,y,t,tam,color,True,ancho)
        if clave=='probgrid':
            tarjeta(18,16,402,236)
            for i in range(1,7):
                rotulo(81+i*42,43,i,blue,29,18)
                rotulo(80,44+i*30,i,mint,29,18)
                for j in range(1,7):
                    t=i+j
                    color={5:blue,9:mint}.get(t,B[0])
                    s.box(63+42*i,24+30*j,36,26,color,4)
                    rotulo(81+42*i,44+30*j,t,white if t in (5,9) else gray,31,18)
            panel([('Suma cinco','4 parejas'),('Suma nueve','4 parejas'),('En conjunto','8 / 36 = 2 / 9')])
            s.cap('Cada casilla representa un resultado de dos dados')
        elif clave=='probcom':
            tarjeta(18,16,402,236)
            rotulo(220,53,'Tres lecturas correctas')
            for i,t in enumerate(('0,90','0,80','0,95')):
                x=42+i*126
                s.box(x,75,95,49,B[i],13)
                rotulo(x+47,107,t,A[i],80,24)
                if i<2:rotulo(x+110,107,'×',ink,23,24)
            s.box(40,159,356,40,red,5)
            s.box(40,159,356*.684,40,mint,5)
            rotulo(162,187,'68,4 %',white,210)
            rotulo(339,187,'31,6 %',white,96)
            rotulo(158,230,'Sin registro',mint,190,19)
            rotulo(337,230,'Registro',red,103,19)
            panel([('Éxitos','0,90 × 0,80 × 0,95'),('Todos leen','0,684'),('Algún fallo','1 − 0,684')])
            s.cap('El complemento incluye uno, dos o tres fallos')
        elif clave=='probramas':
            tarjeta(18,16,402,236)
            for i,(nombre,peso,tasa,parte) in enumerate([('Lima','0,50','0,40','0,20'),('Huancayo','0,30','0,70','0,21'),('Tacna','0,20','0,80','0,16')]):
                y=60+i*74
                recta(57,134,110,y,A[i],3)
                s.box(103,y-27,112,54,B[i],7)
                rotulo(159,y-4,nombre,A[i],103,17)
                rotulo(159,y+18,peso,ink,96,20)
                rotulo(267,y+7,'× '+tasa,ink,83)
                diagonal(304,y,332,y,A[i])
                rotulo(371,y+8,parte,A[i],68,20)
            s.dot(57,134,10,ink)
            panel([('Peso de digitalizados','0,20 + 0,21 + 0,16'),('Probabilidad total','0,57'),('Por cada mil','570 documentos')])
            s.cap('Cada rama aporta el peso de la sede por su tasa interna')
        elif clave=='probsim':
            tarjeta(18,16,402,236)
            for i,(lab,a,b)in enumerate([('Simples',90,80),('Complejas',40,30),('Global',45,75),('Ajustada',65,55)]):
                x=74+i*95
                for j,alto in enumerate([a,b]):
                    y=207-alto*1.65
                    xx=x+36*j-18
                    s.box(xx-16,y,32,207-y,A[j],4)
                    rotulo(xx,y-7,alto,A[j],36,17)
                rotulo(x,232,lab,ink,89,18)
            panel([('Equipo A','45 % global'),('Equipo B','75 % global'),('A igual mezcla','65 % y 55 %')])
            s.cap('Porcentajes de resolución con diferentes mezclas de consultas')
        elif clave=='probpar':
            tarjeta(18,16,402,236)
            for i,t in enumerate(['Par','A','B','Coinciden']):
                rotulo(76+90*i,50,t,A[i],86,18)
            for i,par in enumerate(('CC','CS','SC','SS')):
                y=80+i*43
                s.box(37,y-17,364,37,B[1]if i==0 else B[0],6)
                rotulo(76,y+7,par,ink,72,20)
                for j,cumple in enumerate([par[0]=='C',par[1]=='C',par[0]==par[1]]):
                    if cumple:s.dot(166+90*j,y+1,11,A[1+j])
                    else:recta(157+90*j,y,175+90*j,y,gray,2)
            panel([('Cada evento','1 / 2'),('Cada pareja','1 / 4'),('Intersección triple','1 / 4 ≠ 1 / 8')])
            s.cap('Solo la fila con dos caras reúne las tres condiciones')
        elif clave=='probmasa':
            p=ejes(80,213,82,162,55,29)
            marcas(p,[0,1,2,3])
            marcas(p,[.55,1],1)
            a=0
            for i,b in enumerate([.15,.55,.9,1]):
                x,y=p(i,b)
                recta(x,p(i,a)[1],x,y,gray,1.6)
                recta(x,y,x+81,y,mint,4)
                if i<3:s.dot(x+81,y,5,white,mint,2)
                else:diagonal(x+57,y,x+82,y,mint)
                s.dot(x,y,6,mint)
                if i==2:
                    recta(x+17,y+7,x+17,p(i,a)[1]-6,red,3)
                    rotulo(x+46,y+32,'0,35',red,48,18)
                a=b
            panel([('Hasta cero','F(0) = 0,15'),('Hasta dos','F(2) = 0,90'),('Uno o dos','0,90 − 0,15')])
            s.cap('La altura de cada salto coincide con una masa')
        elif clave=='probvar':
            tarjeta(18,16,402,236)
            for i,(var,nums)in enumerate([('Cuadernillos',[5,8,11]),('Soles',[13,19,25])]):
                y=83+112*i
                rotulo(220,y-33,var,A[i])
                recta(43,y,395,y,gray,2)
                for j,n in enumerate(nums):
                    x=219+(j-1)*(1+i)*73
                    s.dot(x,y,8,A[i])
                    rotulo(x,y+32,n,A[i],70,22)
            panel([('Regla de cobro','Y = 2X + 3'),('Desviación','3 × 2 = 6'),('Varianza','9 × 4 = 36')])
            s.cap('Media en el centro y una desviación estándar a cada lado')
        elif clave=='probcov':
            tarjeta(18,16,402,236)
            for i,(a,b)in enumerate([(2,6),(6,2)]):
                y=81+i*102
                rotulo(219,y-23,'Escenario '+str(i+1),ink,246,20)
                for j,n in enumerate([a,b]):
                    x=51+(a*42 if j else 0)
                    s.box(x,y-6,42*n,43,A[j],4)
                    rotulo(x+21*n,y+24,n,white,72,26)
            panel([('Puesto uno','2 o 6'),('Puesto dos','6 o 2'),('Total constante','8 decenas')])
            s.cap('Las dos composiciones dan la misma venta total')
        elif clave=='probhiper':
            tarjeta(18,16,402,236)
            rotulo(219,53,'Lote de diez cuadernos')
            for i in range(10):
                x=37+37*i
                s.box(x,74,31,47,red if i<4 else blue,4)
                recta(x+6,78,x+6,117,white,1.4)
            rotulo(219,163,'Ejemplo de una terna')
            for i in range(3):
                x=160+44*i
                s.box(x,178,31,47,red if i<2 else blue,4)
                recta(x+6,182,x+6,221,white,1.4)
            panel([('Ternas posibles','120'),('Dos rojos y otro','6 × 6 = 36'),('Probabilidad','36 / 120 = 3 / 10')])
            s.cap('Cada cuaderno puede aparecer una vez en la terna')
        elif clave=='probgeo':
            tarjeta(18,16,402,236)
            rotulo(219,53,'Tres fallos iniciales')
            for i in range(3):
                x=67+83*i
                s.dot(x,139,32,red)
                rotulo(x,146,'0,8',white,53,21)
                if i<2:diagonal(x+33,139,x+48,139,gray)
            for i,(n,t)in enumerate([('0,2','Acierto'),('0,8','Fallo')]):
                y=95+84*i
                diagonal(266,139,310,y,A[i])
                s.box(316,y-21,74,42,A[i],12)
                rotulo(353,y+7,n,white,66,21)
                rotulo(351,y+42,t,A[i],90,18)
            panel([('Termina en cuatro','0,1024'),('Pasa de cuatro','0,4096'),('Llega al cuarto','0,512')])
            s.cap('Separa terminar en el cuarto intento de seguir esperando')
        elif clave=='probpoi':
            from math import exp, factorial
            p=ejes(49,206,45,545,38,28)
            for i in range(8):
                x,y=p(i+.55,exp(-2)*2**i/factorial(i))
                s.box(x-16,y,32,206-y,mint if i==2 else blue,2)
                rotulo(x,234,i,ink,39,18)
                if i==2:rotulo(x,y-9,'0,2706',mint,76,18)
            panel([('Ventana','20 minutos'),('Media','6 × 1/3 = 2'),('Dos llegadas','27,06 %')])
            s.cap('Primeros ocho valores del conteo de llegadas')
        elif clave=='probuni':
            p=ejes(57,207,15,2450,30,27)
            s.box(87,84.5,300,122.5,B[0],0)
            s.box(207,84.5,90,122.5,mint,0)
            recta(87,84.5,387,84.5,blue,4)
            for v in [10,18,24,30]:
                rotulo(87+(v-10)*15,231,v,ink,40,18)
            recta(327,66,327,207,red,3)
            rotulo(327,53,'P80 = 26',red,107,20)
            rotulo(252,151,'30 %',white,89)
            rotulo(138,71,'0,05',blue,89,19)
            panel([('Rango','10 a 30'),('Tramo','18 a 24'),('Área','6 / 20 = 0,30')])
            s.cap('El área verde indica la probabilidad del intervalo de seis minutos')
        elif clave=='probden':
            p=ejes(72,203,155,157)
            s.path('M72 203 L382 46 L382 203 Z',B[0])
            s.path('M149.5 203 L149.5 163.75 L304.5 85.25 L304.5 203 Z',mint)
            cadena(p,[(0,0),(2,1)])
            marcas(p,[0,.5,1.5,2])
            marcas(p,[.5,1],1)
            rotulo(248,174,'0,50',white,79,22)
            rotulo(196,65,'f(x) = x / 2',blue,150,22)
            panel([('Área total','2 × 1 / 2 = 1'),('Área hasta 1,5','0,5625'),('Área hasta 0,5','0,0625')])
            s.cap('El área entre los límites es la diferencia de dos triángulos')
        elif clave=='probexp':
            from math import exp
            p=ejes(70,207,21,153)
            cadena(p,[(x/10,exp(-.02*x))for x in range(157)])
            marcas(p,[0,5,8,13])
            marcas(p,[.5,1],1)
            for i in (8,13):
                x,y=p(i,exp(-.2*i))
                recta(x,y,x,207,mint,2)
                circulo(p,i,exp(-.2*i))
            diagonal(238,118,343,118,mint)
            rotulo(291,100,'5 min más',mint,134,21)
            panel([('Espera previa','8 min'),('Para superar','13 min'),('Probabilidad','exp(−1) ≈ 0,3679')])
            s.cap('Probabilidad de seguir esperando después de cada minuto')
        else:
            raise ValueError('Caso de probabilidad desconocido '+clave)
    elif clave.startswith('des'):
        def r(x,y,t,c=ink,an=359,tam=21):
            txt(x,y,t,tam,c,True,an)
        def fila(y,etiqueta,valores,color=blue):
            r(97,y,etiqueta,color,130,18)
            for i,v in enumerate(valores):
                x=159+(i+.5)*248/len(valores)
                r(x,y,v,ink,240/len(valores),20)
        if clave=='desvisitas':
            tarjeta(18,16,402,236)
            for i,n in enumerate([3,2,0,1,0]):
                x=78+i*70
                if n:s.box(x-18,192-43*n,36,43*n,A[i],6)
                r(x,179-43*n,n,A[i],56,23)
                r(x,226,'ABCDE'[i],ink,47,21)
            recta(40,193,400,193,gray,2)
            panel([('Retiros','6 libros'),('Por usuario activo','6 / 3 = 2'),('Por inscrito','6 / 5 = 1,2')])
            s.cap('Los inscritos sin retiros aportan dos ceros a la lista')
        elif clave=='descodigos':
            tarjeta(18,16,402,236)
            for i,valor in enumerate([0,2,5,99,8,3]):
                x=66+i*61
                color=red if i==3 else violet if i==4 else blue
                s.box(x-23,53,46,46,color,8)
                r(x,84,valor,white,43,24)
                diagonal(x,111,x,155,color)
                r(x,188,['0','2','5','—','4','3'][i],color,45,25)
            r(219,228,'El cero se conserva y el 99 se excluye',ink,375,18)
            panel([('Omisión','99'),('Según la ficha','8 pasa a 4'),('Media','14 / 5 = 2,8')])
            s.cap('La corrección del quinto dato cuenta con evidencia')
        elif clave=='dessalto':
            tarjeta(18,16,402,236)
            for col in range(4):
                x=48+col*88
                r(x+39,43,'ABCD'[col],A[col],72,19)
                for f in range(6):
                    y=51+32*f
                    s.box(x,y,78,28,mint if col==2 else B[0],5)
                    r(x+39,y+21,f*4+col+1,white if col==2 else ink,60,19)
            panel([('Arranque','Fila 3'),('Intervalo','24 / 6 = 4'),('Turno elegido','Siempre C')])
            s.cap('El salto entre filas coincide con el ciclo de turnos')
        elif clave=='despesos':
            tarjeta(18,16,402,236)
            for i,(titulo,proporcion,a,b)in enumerate([('Muestra de 80',.5,'40 de A','40 de B'),('Población de 1000',.8,'800 de A','200')]):
                y=67+107*i
                r(219,y-12,titulo)
                s.box(39,y,360,51,mint,6)
                s.box(39,y,360*proporcion,51,blue,6)
                r(39+180*proporcion,y+33,a,white,156,22)
                r(219+180*proporcion,y+33,b,white,340*(1-proporcion),22)
            panel([('Factor en A','800 / 40 = 20'),('Factor en B','200 / 40 = 5'),('Estimación','320 de 1000')])
            s.cap('Cada sede tiene un peso diferente en la población')
        elif clave=='desfrec':
            p=ejes(72,208,16,4.2)
            puntos=[(0,0),(5,8),(10,22),(15,34),(20,40)]
            cadena(p,puntos)
            for x,y in puntos[1:]:
                a,b=p(x,y)
                recta(72,b,a,b,gray,1)
                recta(a,b,a,208,gray,1)
                circulo(p,x,y,mint if x==15 else blue,6)
            marcas(p,[0,5,10,15,20])
            marcas(p,[8,22,34,40],1)
            panel([('Menos de 15 min','34 de 40'),('Acumulado','85 %'),('Entre 5 y 15 min','34 − 8 = 26')])
            s.cap('Atenciones acumuladas antes de cada límite de minutos')
        elif clave=='deshist':
            p=ejes(72,208,10.6,80)
            for i,(a,b,h,v)in enumerate([(0,5,2,10),(5,15,1.5,15),(15,30,11/15,11)]):
                x,y=p(a,h)
                s.box(x,y,10.6*(b-a),80*h,A[i],0)
                r(p((a+b)/2,0)[0],(y+208)/2+8,v,white,44,23)
            marcas(p,[0,5,15,30])
            marcas(p,[.5,1,1.5,2],1)
            panel([('Altura','Casos por minuto'),('Área por clase','10, 15 y 11'),('Área total','36 atenciones')])
            s.cap('La segunda barra es más ancha y contiene más casos')
        elif clave=='desmarcas':
            tarjeta(18,16,402,236)
            fila(53,'Intervalo',['0 a 10','10 a 20','20 a 40'])
            fila(107,'Marca',[5,15,30],mint)
            fila(158,'Frecuencia',[4,10,6],violet)
            fila(211,'Producto',[20,150,180],red)
            for y in [74,128,179]:recta(33,y,402,y,B[0],2)
            panel([('Total estimado','S/ 350'),('Registros','20'),('Importe medio','S/ 17,50')])
            s.cap('Se asigna a cada dato el valor de su marca de clase')
        elif clave=='destallo':
            tarjeta(18,16,402,236)
            recta(144,34,144,233,gray,2)
            r(84,55,'Tallo',blue,102,19)
            r(276,55,'Hojas',blue,180,19)
            for i,hojas in enumerate([[1,6,9],[2,4,4,6,8],[],[2,3]]):
                y=95+i*41
                r(84,y,i+1,ink,50,22)
                for j,h in enumerate(hojas):
                    x=181+46*j
                    if i==1 and j in (1,2):s.box(x-17,y-24,34,31,B[1],5)
                    r(x,y,h,mint if i==1 and j in (1,2)else ink,31,22)
            panel([('Clave','2 | 4 significa 24'),('Centro','24 y 24'),('Mediana','24 min')])
            s.cap('Cada hoja equivale a una observación, incluidas las repeticiones')
        elif clave=='desinterp':
            p=ejes(65,210,8,4.3)
            cadena(p,[(0,0),(10,8),(20,28),(40,40)])
            x,y=p(16,20)
            recta(65,y,x,y,red,3)
            recta(x,y,x,210,red,3)
            for a,b in [(10,8),(20,28),(40,40)]:circulo(p,a,b,blue)
            circulo(p,16,20,red)
            marcas(p,[0,10,16,20,40])
            marcas(p,[8,20,28,40],1)
            panel([('Antes de la clase','8 de 40'),('Avance en la clase','12 / 20 = 0,6'),('Mediana estimada','10 + 6 = 16 min')])
            s.cap('El nivel veinte de la acumulada corta el tramo central')
        elif clave=='descola':
            tarjeta(18,16,402,236)
            for i,val in enumerate([15,33]):
                y=95+i*106
                r(219,y-43,['Registro original','Registro corregido'][i],ink,320,19)
                recta(37,y,399,y,gray,2)
                for j,num in enumerate([4,5,5,6,7,val]):
                    s.dot(36+num*10.6,y-(21 if j==2 else 8),5.7,red if num==val else blue)
                for n in [5,15,25,33]:r(36+10.6*n,y+23,n,gray,33,16)
            panel([('Mediana','5,5 min en ambos'),('Media inicial','7 min'),('Nueva media','10 min')])
            s.cap('El valor más alto pasa de quince a treinta y tres minutos')
        elif clave=='desrobusta':
            tarjeta(18,16,402,236)
            r(219,54,'Recorte del 20 % por cola')
            for i,v in enumerate([2,4,4,5,5,5,6,6,8,35]):
                x=54+i*37
                color=mint if 2<=i<8 else red
                s.box(x-17,76,34,36,color,6)
                r(x,102,v,white,32,21)
            r(219,166,'Distancias a la mediana')
            for i,v in enumerate([0,0,0,1,1,1,1,3,3,30]):
                x=54+i*37
                s.box(x-17,185,34,36,B[2]if i in (4,5)else B[0],6)
                r(x,210,v,violet if i in (4,5)else ink,32,21)
            panel([('Media sin recortar','S/ 8'),('Media recortada','S/ 5,17 aprox.'),('Distancia mediana','S/ 1')])
            s.cap('Para el segundo cálculo se usan los diez datos originales')
        elif clave=='descv':
            tarjeta(18,16,402,236)
            for i,(unidad,datos,esc) in enumerate([('Desviación en minutos',[6,9],27),('Variación relativa en %',[15,12],17)]):
                y=41+114*i
                r(219,y,unidad,ink,322,19)
                for j,v in enumerate(datos):
                    h=y+12+j*33
                    r(59,h+20,'AB'[j],A[j],45,20)
                    s.box(87,h,esc*v,25,A[j],5)
                    r(114+esc*v,h+20,v,A[j],48,19)
            panel([('Centro A','6 / 40 = 15 %'),('Centro B','9 / 75 = 12 %'),('Mayor razón','Centro A')])
            s.cap('La comparación cambia al tener en cuenta la media de cada centro')
        elif clave=='desz':
            tarjeta(18,16,402,236)
            for i,(t,z)in enumerate([('78 en la primera',2),('86 en la segunda',1.5)]):
                y=81+i*112
                r(219,y-30,t,A[i],300)
                recta(41,y,394,y,gray,2)
                for k in [-1,0,1,2]:
                    x=152+98*k
                    recta(x,y-6,x,y+6,gray,2);r(x,y+28,numero(k),ink,37,17)
                x=152+z*98
                recta(152,y,x,y,A[i],4);s.dot(x,y,8,A[i])
            panel([('Primera práctica','8 / 4 = 2'),('Segunda práctica','12 / 8 = 1,5'),('Diferencia','0,5 unidades z')])
            s.cap('El cero representa la media propia de cada prueba')
        elif clave=='desindice':
            p=ejes(65,208,137,2.4)
            for y in [80,100,125]:
                nivel=p(0,y-70)[1]
                recta(65,nivel,397,nivel,gray if y==100 else B[0],2)
                r(42,nivel+6,y,ink,44,17)
            for i,serie in enumerate([[100,125,112.5],[80,100,90]]):
                pts=[(j+.25,n-70)for j,n in enumerate(serie)]
                cadena(p,pts,A[i])
                for a,b in pts:circulo(p,a,b,A[i])
            for j in range(3):r(p(j+.25,0)[0],233,'Mes '+str(j+1),ink,87,18)
            panel([('Primer mes = 100','100 · 125 · 112,5'),('Segundo mes = 100','80 · 100 · 90'),('Cambio final','−10 %')])
            s.cap('Dos escalas para la misma serie de visitas')
        elif clave=='desnube':
            p=ejes(218,200,79,37)
            marcas(p,[-2,-1,1,2])
            marcas(p,[1,2,3,4],1)
            cadena(p,[(x/20,(x/20)**2)for x in range(-40,41)],mint,3)
            for i in range(-2,3):circulo(p,i,i*i,blue)
            panel([('Cinco pares','y = x²'),('Productos centrados','Suman cero'),('Correlación lineal','r = 0')])
            s.cap('Los cinco puntos siguen una curva que no es una recta')
        else:
            raise ValueError('Caso de estadística desconocido '+clave)
    elif clave.startswith('inf'):
        from math import exp
        tarjeta(18,16,402,236)
        def rot(x,y,t,c=ink,an=350,tam=21):
            txt(x,y,t,tam,c,True,an)
        def curva(corte,izquierda=False):
            posicion=lambda z:218+z*44
            altura=lambda z:202-135*exp(-z*z/2)
            camino=lambda z:'%.1f %.1f'%(posicion(z),altura(z))
            todos=[k/50 for k in range(-190,191)]
            for signo in ([1,-1] if izquierda else [1]):
                lateral=[z for z in todos if signo*z>=corte]
                s.path('M%.1f 202 L'%posicion(lateral[0])+'L'.join(map(camino,lateral))+'L%.1f 202 Z'%posicion(lateral[-1]),orange)
                recta(posicion(signo*corte),119,posicion(signo*corte),203,red,3)
                rot(posicion(signo*corte),107,numero(signo*corte),red,84)
            s.path('M'+'L'.join(map(camino,todos)),'none',blue,4)
            recta(42,204,395,204,gray,2)
        def barras(filas,maximo,colores=A):
            for i,(nombre,n,valor)in enumerate(filas):
                y=66+70*i
                rot(91,y+6,nombre,ink,123,19)
                s.box(160,y-12,163,23,'#e7eff6',6)
                s.box(160,y-12,163*n/maximo,23,colores[i],6)
                rot(367,y+6,valor,colores[i],75,19)
        if clave=='inftamano':
            barras([('Cálculo',384.16,'384,16'),('Respuestas',385,'385'),('Invitaciones',482,'482')],482)
            panel([('Margen','5 puntos'),('Participación','80 %'),('Meta','482 personas')])
            s.cap('Se redondea hacia arriba en las dos etapas')
        elif clave=='infpesos':
            for i,(titulo,dia,noche) in enumerate([('Padrón',800,200),('Muestra',40,40),('Estimación favorable',480,60)]):
                y=48+i*71
                rot(216,y,titulo,ink,340,18)
                x=48
                for k,n in enumerate((dia,noche)):
                    w=338*n/(dia+noche)
                    s.box(x,y+6,w,28,A[k],3)
                    rot(x+w/2,y+27,n,white,w-4,19)
                    x+=w
            panel([('Peso de día','800 / 40 = 20'),('Peso de noche','200 / 40 = 5'),('Proporción','540 / 1 000')])
            s.cap('En cada fila se compara día con noche')
        elif clave=='inffinita':
            for i in range(100):
                s.box(52+20*(i%10),36+20*(i//10),16,16,blue if i<64 else '#cfdcea',4)
            for y,c,n in [(82,blue,64),(176,gray,36)]:
                rot(330,y,n,c,103,32)
                rot(330,y+27,'elegidos' if n==64 else 'restantes',c,116,19)
            panel([('Muestra','64 de 100'),('Factor','√0,36 = 0,6'),('Error estándar','2 × 0,6 = 1,2')])
            s.cap('La selección se hace sin reemplazo')
        elif clave=='infsuma':
            curva(2)
            rot(218,45,'Tiempo total en el turno',ink,333,19)
            rot(218,232,'256 min',ink,85,18)
            rot(306,232,'280 min',red,85,18)
            panel([('Total esperado','256 min'),('Desviación','12 min'),('Cola derecha','2,28 %')])
            s.cap('El límite queda dos desviaciones sobre la media')
        elif clave=='infcobertura':
            x=lambda n:66+(n-45)*30
            recta(x(50),39,x(50),216,gray,2)
            for i,(a,b)in enumerate([(47,53),(48,50),(51,55),(45,49),(49,54)]):
                y=53+i*36
                tono=mint if a<=50<=b else red
                recta(x(a),y,x(b),y,tono,6)
                for n,desp in [(a,-21),(b,21)]:
                    s.dot(x(n),y,6,tono)
                    rot(x(n)+desp,y+6,n,tono,29,17)
            rot(x(50),237,'Media real = 50',ink,204,18)
            panel([('Intervalos','5'),('Contienen 50','3'),('Cobertura','60 %')])
            s.cap('El segundo intervalo incluye 50 en su extremo')
        elif clave=='infpotencia':
            for i,etiqueta in enumerate(['Sin alerta','Con alerta']):
                rot(191+i*143,57,etiqueta,ink,135,19)
            for j,(n,cuentas)in enumerate([(5,(190,10)),(6,(36,164))]):
                y=107+80*j
                rot(69,y+7,'μ = '+str(n),ink,78,21)
                for i,v in enumerate(cuentas):
                    x=191+i*143
                    s.box(x-67,y-33,134,65,mint if i==j else red,8)
                    rot(x,y+9,v,white,116,27)
            panel([('Falsas alertas','10 de 200'),('Omisiones','36 de 200'),('Potencia si μ = 6','164 / 200')])
            s.cap('Cada fila considera una media real diferente')
        elif clave=='infuna':
            curva(2)
            rot(218,45,'Si la puntualidad es de 80 %',ink,350,20)
            for z,p in [(-2,'72 %'),(0,'80 %'),(2,'88 %')]:
                rot(218+z*44,232,p,red if z==2 else ink,79,19)
            panel([('Diferencia','0,08'),('Error estándar','0,04'),('Estadístico','z = 2')])
            s.cap('La cola sombreada representa el valor p unilateral')
        elif clave=='infwelch':
            x=lambda n:146+29*n
            recta(48,163,390,163,gray,2)
            for v in [-2,0,2,4,6,8]:
                recta(x(v),157,x(v),169,gray,2)
                rot(x(v),193,numero(v),gray,39,19)
            rot(222,53,'A menos B · minutos')
            recta(x(0),76,x(0),158,red,3)
            recta(x(-1.49),106,x(7.49),106,blue,5)
            for v in [-1.49,3,7.49]:
                s.dot(x(v),106,8,mint if v==3 else blue,white,2)
                rot(x(v),138,numero(v),ink,69,19)
            rot(220,229,'La diferencia cero queda dentro',red,326,18)
            panel([('Diferencia','3 min'),('Margen','4,49 min'),('Intervalo al 95 %','−1,49 a 7,49')])
            s.cap('La variabilidad de las dos sedes influye en el margen')
        elif clave=='infdos':
            barras([('Sede A',60,'60 %'),('Sede B',40,'40 %'),('Combinada',50,'50 %')],100)
            recta(241.5,36,241.5,230,red,2)
            panel([('Referencia','100 / 200'),('Diferencia','0,20'),('Estadístico','z ≈ 2,83')])
            s.cap('Igual tamaño de muestra en las dos sedes')
        elif clave=='infajuste':
            for i,(grupo,o,e)in enumerate([('Matrícula',60,50),('Pagos',24,30),('Constancias',16,20)]):
                x=94+125*i
                for k,v in enumerate([o,e]):
                    a=x-20+40*k
                    s.box(a-16,193-2.3*v,32,2.3*v,A[k],5)
                    rot(a,184-2.3*v,v,A[k],40,19)
                rot(x,224,grupo,ink,113,17)
            recta(40,194,398,194,gray,2)
            panel([('Observadas','60 · 24 · 16'),('Esperadas','50 · 30 · 20'),('Suma de aportes','4')])
            s.cap('La referencia se fija antes de observar la muestra')
        elif clave=='infanova':
            rot(218,58,'Suma de cuadrados = 390',ink,339,22)
            for x,w,t,v,c in [(41,109,'Entre',120,blue),(150,245,'Dentro',270,mint)]:
                s.box(x,84,w,74,c,4)
                rot(x+w/2,114,t,white,w-6,18)
                rot(x+w/2,143,v,white,w-6,24)
            rot(216,198,'Grados de libertad',gray,304,19)
            rot(216,228,'2 + 27 = 29',ink,283,22)
            panel([('Entre grupos','120 / 2 = 60'),('Dentro de grupos','270 / 27 = 10'),('Cociente','60 / 10 = 6')])
            s.cap('El resultado global supera el valor crítico de 3,35')
        elif clave=='infvar':
            # La curva es proporcional a la densidad ji cuadrado con 15 grados de libertad.
            x=lambda n:45+n*9
            y=lambda n:197-132*(n/13)**6.5*exp((13-n)/2)
            camino=lambda v:'%.2f %.2f'%(x(v),y(v))
            p=[i/5 for i in range(195)]
            s.path('M'+camino(24.996)+'L'+'L'.join(camino(v)for v in p if v>=25)+'L395 198L270 198Z',orange)
            s.path('M'+'L'.join(camino(v)for v in p),'none',blue,4)
            recta(45,199,397,199,gray,2)
            for n,v,color,alto in [(24.996,'25',red,130),(33.75,'33,75',violet,82)]:
                recta(x(n),alto,x(n),198,color,3)
                rot(x(n),alto-12,v,color,72,18)
            rot(218,230,'Ji cuadrado con 15 grados de libertad',ink,355,18)
            panel([('Varianza de referencia','4 mm²'),('Valor crítico','24,996'),('Estadístico','33,75')])
            s.cap('El punto crítico se aproxima a 25 en el gráfico')
        elif clave=='infcorr':
            rot(218,47,'Ejemplo de la actividad de investigación',ink,364,17)
            p=lambda a,b:(217+64*a,206-31*b)
            recta(52,206,385,206,gray,2)
            recta(217,62,217,210,gray,2)
            cadena(p,[(i/10,(i/10)**2)for i in range(-20,21)],blue,3)
            for i in range(-2,3):
                circulo(p,i,i*i)
                rot(p(i,0)[0],232,numero(i),ink,54,17)
            panel([('Coordenadas','y = x²'),('Forma','Curva en U'),('Correlación lineal','r = 0')])
            s.cap('Cinco pares con relación exacta y correlación cero')
        elif clave=='infvarias':
            rot(218,50,'Valores p de cuatro contrastes',ink,351,20)
            for i,n in enumerate(['0,008','0,014','0,031','0,46']):
                x=80+i*92
                rot(x,92,'Prueba '+str(i+1),ink,85,17)
                s.box(x-42,106,84,46,red if not i else blue,10)
                rot(x,136,n,white,79,21)
            rot(219,191,'Umbral de Bonferroni',gray,337,19)
            rot(219,226,'0,05 / 4 = 0,0125',red,337,25)
            panel([('Sin ajuste','3 rechazos'),('Con ajuste','1 rechazo'),('Primer valor p','0,008')])
            s.cap('El conjunto de pruebas se acuerda de antemano')
        else:
            raise ValueError('Caso de inferencia desconocido '+clave)
    elif clave.startswith('fm'):
        tarjeta(18,16,402,236)
        def rot(x,y,t,c=ink,w=365,tam=21):
            txt(x,y,t,tam,c,True,w)
        if clave=='fmmedir':
            s.box(73,63,300,162.5,B[0],4,blue,3)
            rot(223,48,'2,40 m',blue)
            s.box(30,123,88,38,white,7)
            rot(74,149,'1,3 m',mint,82)
            rot(229,138,'2,40 × 1,3')
            rot(229,173,'3,12 m²',violet,149,26)
            for j in range(13):
                x=73+25*j
                recta(x,226,x,237 if j%2==0 else 232,blue,2)
            panel([('Área sin redondear','3,12 m²'),('Dos cifras','3,1 m²'),('Perímetro','7,4 m')])
            s.cap('La medida menos precisa limita el resultado')
        elif clave=='fmvector':
            p=lambda x,y:(76+2*x,211-1.75*y)
            for j in range(5):recta(*p(30*j,0),*p(30*j,90),'#d5e2ed',2)
            for j in range(4):recta(*p(0,30*j),*p(120,30*j),'#d5e2ed',2)
            diagonal(*p(0,0),*p(120,0))
            diagonal(*p(120,0),*p(120,90),mint)
            diagonal(*p(120,90),*p(60,90),violet)
            diagonal(*p(0,0),*p(60,90),red)
            s.dot(*p(0,0),7,ink)
            rot(194,239,'120 m al este',blue,229)
            rot(255,42,'60 m al oeste',violet,167)
            rot(366,124,'90 m',mint,78);rot(366,150,'norte',mint,73)
            rot(84,79,'108,2 m',red,106)
            panel([('Recorrido','270 m'),('Desplazamiento','(60, 90) m'),('Módulo','≈ 108,2 m')])
            s.cap('El vector rojo va desde la partida hasta la llegada')
        elif clave=='fmpos':
            p=ejes(76,204,34,13,fin=403,cima=32,piso=212)
            marcas(p,[0,3,5,9]);marcas(p,[2,11],1)
            datos=[(0,2),(3,11),(5,11),(9,3)]
            for a,b,c in zip(datos,datos[1:],[blue,mint,violet]):recta(*p(*a),*p(*b),c,5)
            for v in datos:
                if v[0]:recta(*p(v[0],0),*p(*v),'#b2c0ce',2)
                circulo(p,*v)
            rot(136,41,'x (m)',ink,87);rot(363,187,'t (s)',gray,55)
            rot(218,92,'En reposo',mint,114,17)
            panel([('Primer tramo','+3 m/s'),('Segundo tramo','0 m/s'),('Tercer tramo','−2 m/s')])
            s.cap('Recorre 17 m y termina 1 m por encima del inicio')
        elif clave=='fmarea':
            p=ejes(74,134,34,13,fin=402)
            s.path('M74 134L176 56L244 56L312 134Z',B[1])
            s.path('M312 134L380 212L380 134Z',B[3])
            for j in (3,5,9):recta(*p(j,0),*p(j,6 if j!=9 else -6),gray,2)
            cadena(p,[(0,0),(3,6),(5,6),(9,-6)],blue,5)
            marcas(p,[0,3,5,7]);marcas(p,[6,-6],1)
            rot(382,125,'9',ink,30,18);rot(341,127,'t (s)',ink,40,17)
            rot(126,44,'v (m/s)',ink,98)
            for x,y,t in [(143,123,'9'),(210,100,'12'),(266,123,'6')]:rot(x,y,t,mint,42,18)
            rot(361,163,'−6',red,34,18)
            panel([('Área positiva','27 m'),('Área negativa','−6 m'),('Desplazamiento','21 m')])
            s.cap('Distancia recorrida al sumar magnitudes · 33 m')
        elif clave=='fmrelativa':
            s.box(36,57,365,154,'#d8f1fc',0)
            for j in (57,211):recta(36,j,401,j,mint,5)
            for x in (49,79,311,345):
                diagonal(x,133,x+24,133,'#74bce5')
            diagonal(137,209,137,58,mint)
            diagonal(137,58,252,58,blue)
            diagonal(137,209,252,58,violet)
            rot(194,44,'90 m',blue)
            rot(85,110,'120 m',mint,84)
            rot(242,170,'150 m',violet,82)
            rot(134,240,'Inicio');rot(341,240,'Este',gray,90);diagonal(373,231,402,231,gray)
            panel([('Corriente al este','3 m/s'),('Cruce al norte','4 m/s'),('Rapidez resultante','5 m/s')])
            s.cap('El cruce de 120 m al norte toma 30 segundos')
        elif clave=='fmfriccion':
            for i,(empuje,friccion,t)in enumerate([(25,25,'Reposo'),(48,24,'Deslizamiento')]):
                y=89+108*i
                recta(45,y+25,398,y+25,gray,4)
                s.box(161,y-27,80,49,B[2],4,violet,3)
                rot(201,y+6,'8 kg',ink,70)
                diagonal(248,y,248+3*empuje,y,blue)
                diagonal(154,y,154-3*friccion,y,red)
                rot(201,y-38,t,violet,178,20)
                rot(322,y-12,str(empuje)+' N',blue,82)
                rot(85,y-12,str(friccion)+' N',red,76)
            panel([('Normal','80 N'),('Máximo estático','40 N'),('En movimiento','24 N')])
            s.cap('En movimiento, la fuerza neta es 48 − 24 = 24 N')
        elif clave=='fmresorte':
            p=ejes(75,208,29,7.5,cima=34,piso=220)
            s.path('M75 208L365 58L365 208Z',B[1])
            recta(*p(10,0),*p(10,20),mint,3)
            cadena(p,[(0,0),(10,20)],blue,5)
            marcas(p,[0,5,10]);marcas(p,[10,20],1)
            rot(136,48,'F (N)',ink,86)
            rot(262,170,'1 J',mint,81,28)
            rot(299,237,'x (cm)',gray,75)
            panel([('Elongación','0,10 m'),('Fuerza máxima','20 N'),('Energía elástica','1 J')])
            s.cap('El área se calcula con la base en metros')

        elif clave=='fmcentro':
            pos=lambda x:68+(x+1)*53
            for i,(v,centro)in enumerate([(3,1.6),(5,2.6)]):
                y=86+i*112
                recta(51,y,394,y,gray,3)
                for x in range(-1,6):recta(pos(x),y,pos(x),y+6,gray,2)
                for j,(x,m)in enumerate([(-1,2),(1,3),(v,5)]):
                    s.dot(pos(x),y-5,13+m*1.5,A[j])
                    rot(pos(x),y+2,str(m),white,29)
                    rot(pos(x),y+28,numero(x)+' m',gray,58,17)
                r=pos(centro)
                s.path(f'M{r-8} {y-15}l8 14l8 -14Z',red)
                recta(r,y-33,r,y-7,red,3)
                rot(r,y-42,'Centro en '+numero(centro)+' m',red,215,19)
            panel([('Piezas en kg','2 + 3 + 5'),('Pieza de 5 kg','+2 m'),('Centro de masa','+1 m')])
            s.cap('La mitad de la masa se desplaza dos metros')
        elif clave=='fmangular':
            p=ejes(76,208,48,36,cima=34,piso=220)
            s.path('M76 208L364 64L364 208Z',B[2])
            recta(364,64,364,208,violet,3)
            cadena(p,[(0,0),(6,4)],blue,5)
            marcas(p,[0,2,4,6]);marcas(p,[2,4],1)
            rot(185,48,'Giro en rad/s',ink,197)
            rot(280,182,'12 rad',violet,120,26)
            rot(376,47,'t = 6 s',blue,76,19)
            rot(305,234,'t (s)',gray,47,17)
            panel([('Aceleración','2/3 rad/s²'),('Velocidad media','2 rad/s'),('A 0,3 m del eje','1,2 m/s')])
            s.cap('El área del triángulo mide el ángulo recorrido')
        elif clave in ('fminercia','fmmomento'):
            acerca=clave=='fmmomento'
            for i,c in enumerate([blue,mint]):
                x=119+i*196
                r=([87,71]if acerca else[43,86])[i]
                s.dot(x,118,r,B[i],c,2)
                recta(x-r,118,x+r,118,c,3)
                for lado in (-1,1):s.dot(x+lado*r,118,10,red,white,2)
                s.dot(x,118,5 if x!=168 else 8,gray if x==269 else ink)
                rot(x,101,(['6','4']if acerca else['1','4'])[i]+' kg·m²',ink,109 if acerca or i else 76,19)
                rot(x,233,(['2 rad/s','3 rad/s']if acerca else['r = 0,5 m','r = 1 m'])[i],c,156)
            if acerca:
                panel([('Momento angular','12 kg·m²/s'),('Energía inicial','12 J'),('Energía final','18 J')])
                s.cap('Acercar la masa al eje aumenta la rapidez de giro')
            else:
                panel([('Torque','3 N·m'),('Aceleración inicial','3 rad/s²'),('Aceleración final','0,75 rad/s²')])
                s.cap('El doble de radio da cuatro veces la inercia')
        elif clave=='fmoscilar':
            p=ejes(95,134,265,1260,fin=397,base=74,cima=36,piso=213)
            cadena(p,[(j/100,0.05*cos(2*pi*j/100))for j in range(111)],blue,5)
            marcas(p,[-.05,.05],1)
            for j in range(5):
                u=j/4;v=.05*cos(2*pi*u)
                recta(*p(u,0),*p(u,v),gray,2)
                circulo(p,u,v,red if j%2==0 else mint)
            rot(125,45,'x (m)',ink,85)
            rot(361,45,'1 ciclo',red,90)
            rot(117,166,'0 s',gray,46)
            rot(358,166,'0,628 s',gray,90)
            rot(225,235,'Medio ciclo',violet,164,19)
            panel([('Amplitud','0,05 m'),('Periodo','≈ 0,628 s'),('Rapidez máxima','0,5 m/s')])
            s.cap('En cada extremo el carro se detiene un instante')
        elif clave=='fmondas':
            p=ejes(55,142,116,51,cima=68,piso=207)
            cadena(p,[(j/100,sin(2*pi*j/80))for j in range(296)],blue,5)
            for i in range(4):
                x=.2+.8*i
                recta(*p(x,1),*p(x,0),mint,2)
                circulo(p,x,1)
                rot(p(x,1)[0],64,numero(round(x,1))+' m',ink,79,19)
            for i in range(3):
                x=p(.2+.8*i,1)[0]
                recta(x,220,x+92.8,220,gray,2)
                recta(x,213,x,227,gray,2)
                rot(x+45,243,'0,8 m',violet,82,18)
            recta(x+92.8,213,x+92.8,227,gray,2)
            panel([('Cuatro crestas','3 intervalos'),('Longitud de onda','0,8 m'),('Frecuencia','2,5 Hz')])
            s.cap('Cada segundo la onda avanza 0,8 × 2,5 = 2 m')
        elif clave=='fmeco':
            s.box(363,42,29,179,gray,4)
            for j in range(6):recta(364,55+j*27,391,55+j*27,white,2)
            s.box(46,97,26,64,blue,5)
            s.path('M68 104L102 80L102 178L68 154Z',blue)
            for r in (13,27,41):
                s.path(f'M{108+r/2} {129-r}q{r} {r} 0 {r*2}','none',mint,3)
            diagonal(161,92,351,92,blue)
            diagonal(351,169,161,169,violet)
            rot(254,73,'Ida · 20,4 m',blue,191)
            rot(263,203,'Vuelta · 20,4 m',violet,196)
            rot(266,140,'120 ms en total',ink,183)
            panel([('Rapidez del sonido','340 m/s'),('Recorrido total','40,8 m'),('Hasta la pared','20,4 m')])
            s.cap('El tiempo de ida es la mitad del retardo del eco')
        else:raise ValueError(clave)

    elif clave.startswith('td'):
        tarjeta(18,16,402,236)
        def rot(x,y,t,c=ink,w=365,tam=21):
            txt(x,y,t,tam,c,True,w)
        def ficha(x,y,ancho,alto,titulo,dato,j):
            s.box(x,y,ancho,alto,B[j],12,A[j],2)
            rot(x+ancho/2,y+alto/2-4,titulo,A[j],ancho-12,20)
            rot(x+ancho/2,y+alto/2+23,dato,ink,ancho-12,23)
        def columna(x,y,alto,ancho,dato,titulo,i):
            s.box(x-ancho/2,y-alto,ancho,alto,A[i],5)
            rot(x,y-alto-9,dato,A[i],148,19)
            rot(x,y+27,titulo,gray,150,19)
        if clave=='tdescala':
            p=ejes(73,202,5.8,5.9,fin=395)
            for x,y in [(12,5),(36,17),(52,25)]:
                recta(*p(x,0),*p(x,y),'#b1c5d3',2)
                recta(*p(0,y),*p(x,y),'#b1c5d3',2)
            cadena(p,[(12,5),(52,25)],blue,5)
            for a,b in [(12,5),(36,17),(52,25)]:circulo(p,a,b,red if a==36 else blue)
            marcas(p,[12,36,52]);marcas(p,[5,17,25],1)
            rot(207,228,'Sensor',ink,97,18)
            rot(183,44,'Temperatura (°C)',ink,177,19)
            rot(337,137,'(36, 17)',red,90)
            panel([('Cada unidad','0,5 °C'),('Aumento','12 K'),('Temperatura','290,15 K')])
            s.cap('Una subida de 12 °C equivale a una subida de 12 K')

        elif clave=='tdlargo':
            for j,(y,r,t)in enumerate([(75,69,'Antes · 3 mm'),(181,24.84,'Después · 1,08 mm')]):
                rot(219,y-28,t,A[j],286,18)
                s.box(42,y-14,177-r,29,A[j],2)
                s.box(219+r,y-14,177-r,29,A[j],2)
                for x in [41,397]:recta(x,y-22,x,y+22,ink,5)
                for x in [219-r,219+r]:recta(x,y-20,x,y+20,red,2)
            diagonal(86,120,170,120,red);diagonal(353,120,268,120,red)
            rot(220,238,'Detalle ampliado del espacio central',gray,350,17)
            panel([('Cada tira','2 000 mm'),('Avance por lado','0,96 mm'),('Reducción total','1,92 mm')])
            s.cap('Al subir 40 K, la holgura pasa de 3 a 1,08 mm')
        elif clave=='tdvaso':
            ficha(60,35,319,65,'Agua a 62 °C','Cede 9 240 J',3)
            diagonal(140,104,120,142,blue)
            diagonal(295,104,315,142,mint)
            ficha(35,149,174,82,'Agua a 20 °C','Gana 8 400 J',0)
            ficha(225,149,176,82,'Calorímetro','Gana 840 J',1)
            panel([('Equilibrio','40 °C'),('Alza del recipiente','20 K'),('Capacidad','42 J/K')])
            s.cap('9 240 J cedidos = 8 400 J + 840 J absorbidos')
        elif clave=='tdhielo':
            p=ejes(90,108,3.6,7,cima=48,piso=210,base=87,fin=396)
            cadena(p,[(0,-10),(10.5,0),(82,0)],blue,5)
            for x in [10.5,77.3]:circulo(p,x,0,mint if x==10.5 else red)
            marcas(p,[-10,0],1)
            rot(134,48,'T (°C)',ink,76)
            rot(131,91,'10,5',mint,62)
            rot(368,91,'77,3',red,62)
            rot(246,91,'Fusión',blue,106,20)
            rot(267,141,'Energía añadida (kJ)',gray,255,18)
            s.box(168,173,208,42,blue,4)
            s.box(168,173,124.8,42,mint,4)
            rot(230,201,'60 % hielo',white,119,18);rot(333,201,'40 %',white,78,19)
            panel([('Calentamiento','10,5 kJ'),('Fusión parcial','66,8 kJ'),('Agua líquida','0,20 kg')])
            s.cap('El hielo y el agua quedan en equilibrio a 0 °C')
        elif clave=='tdaire':
            for j,(t,q)in enumerate([(50,180),(35,72)]):
                x=124+190*j
                s.box(x-80,184,160,23,orange if not j else gold,5)
                rot(x,236,str(t)+' °C',ink,123)
                for i in (-1,0,1):
                    a=x+i*37
                    diagonal(a,177,a,177-q/2,A[j])
                rot(x,165-q/2,str(q)+' W',A[j],137)
            rot(219,44,'Aire a 25 °C en los dos casos')
            panel([('Área expuesta','0,60 m²'),('Diferencia inicial','25 K'),('Diferencia final','10 K')])
            s.cap('Con el mismo aire, la potencia cae a 72 W')
        elif clave=='tdradia':
            recta(50,202,391,202,gray,3)
            columna(131,201,139,82,'793,8 W','ε = 0,80',0)
            columna(304,201,69.5,82,'396,9 W','ε = 0,40',1)
            panel([('Panel','400 K'),('Envolvente','300 K'),('Superficie','1 m²')])
            s.cap('La emisividad y el intercambio neto bajan a la mitad')
        elif clave=='tdmolec':
            rot(216,49,'Rapidez cuadrática media')
            for j,(y,t,m)in enumerate([(101,'A',1),(179,'B',3)]):
                s.dot(89,y,10*m,A[j])
                rot(45,y+7,t,A[j])
                diagonal(133,y,133+252/m,y,A[j])
                rot(254 if not j else 180,y-16,'3 v' if not j else 'v',A[j],70)
            rot(221,236,'Ambas muestras a 320 K',gray,296,19)
            panel([('Masa molar A','4 g/mol'),('Masa molar B','36 g/mol'),('Cociente A entre B','√9 = 3')])
            s.cap('La raíz de la razón inversa de las masas da 3')
        elif clave=='tdmolar':
            for j,x in enumerate([126,310]):
                s.box(x-66,107,132,103,blue,6)
                rot(x,154,'ΔU',white,74,22);rot(x,182,'498,6 J',white,118,21)
                rot(x,238,'Volumen fijo'if not j else'Presión fija',ink,154,19)
            s.box(244,36,132,69,mint,6)
            rot(310,64,'Trabajo',white,117,19);rot(310,89,'332,4 J',white,117,21)
            rot(126,88,'Q = 498,6 J',blue,144)
            panel([('Sustancia','2 mol'),('Aumento','20 K'),('Calor a presión fija','831 J')])
            s.cap('A presión fija hay trabajo de expansión')
        elif clave=='tdciclo':
            p=ejes(78,201,64,0.44,cima=37,fin=394,piso=209)
            marcas(p,[1,4]);marcas(p,[100,300],1)
            s.box(142,69,192,88,B[1],0)
            for v,w,rotulo,dx,dy in [((1,100),(1,300),'A',-17,12),((1,300),(4,300),'B',-16,-10),((4,300),(4,100),'C',17,-10),((4,100),(1,100),'D',18,12)]:
                diagonal(*p(*v),*p(*w),mint)
                x,y=p(*v)
                rot(x+dx,y+dy,rotulo,ink,30,18)
            rot(237,121,'600 J',mint,135,27)
            rot(138,37,'p (kPa)',ink,84,18);rot(241,228,'Volumen (L)',gray,136,18)
            panel([('Expansión','+900 J'),('Compresión','−300 J'),('Trabajo neto','+600 J')])
            s.cap('La vuelta es horaria y el gas entrega trabajo')
        elif clave=='tdisoterma':
            p=ejes(80,200,48,.49,cima=38,piso=208,fin=401)
            ptos=[(i/20,600/(i/20))for i in range(40,121)]
            s.path('M176 200L'+'L'.join('%.1f %.1f'%p(x,y)for x,y in ptos)+'L368 200Z',B[0])
            for x in [2,6]:recta(*p(x,0),*p(x,600/x),mint,2)
            cadena(p,ptos,blue,5)
            for x in [2,6]:circulo(p,x,600/x)
            marcas(p,[2,4,6]);marcas(p,[100,300],1)
            rot(130,40,'p (kPa)',ink,91,17);rot(126,228,'V (L)',ink,63,17)
            rot(257,177,'659,4 J',blue,115)
            rot(320,72,'pV = 600 J',mint,148)
            panel([('V final entre inicial','6/2 = 3'),('Trabajo del gas','659,4 J'),('Calor recibido','659,4 J')])
            s.cap('El área bajo la curva es 600 × ln 3')
        elif clave=='tdadiabatica':
            p=ejes(88,206,36,.235,cima=32,fin=398,piso=214)
            marcas(p,[1,2,4,6,8]);marcas(p,[150,600],1)
            cadena(p,[(i/10,600/(i/10)**(2/3))for i in range(10,81)],blue,5)
            for a,b in [(1,600),(8,150)]:
                recta(*p(a,b),*p(a,0),mint,2)
                circulo(p,a,b)
            rot(122,40,'T (K)',ink,66,18);rot(317,76,'0 J de calor',mint,154)
            rot(326,101,'γ = 5/3',ink,125)
            rot(350,194,'V (L)',gray,72,17)
            panel([('Al inicio','1 L · 600 K'),('Al final','8 L · 150 K'),('Trabajo del gas','5 400 J')])
            s.cap('A ocho veces el volumen, un cuarto de la temperatura')

        elif clave=='tdlibre':
            for i,y in enumerate([57,168]):
                s.box(62,y,310,64,B[i],8,A[i],3)
                if not i:
                    recta(217,y,217,y+64,ink,4)
                    rot(293,y+40,'Vacío',ink,101)
                for j in range(12):
                    x=78+(j%6)*(53 if i else 23)
                    s.dot(x,y+19+26*(j//6),7,A[i])
                rot(215,y-9,('Antes · 3 L','Después · 6 L')[i],A[i],196,19)
            panel([('Temperatura','300 K'),('Calor y trabajo','0 J'),('Cambio de entropía','+5,76 J/K')])
            s.cap('El gas ideal ocupa todo el espacio disponible')
        elif clave=='tdbomba':
            ficha(42,31,159,68,'Exterior','2,40 kW',0)
            ficha(234,31,162,68,'Electricidad','0,80 kW',2)
            diagonal(120,108,184,149,blue)
            diagonal(315,108,252,149,violet)
            ficha(102,159,235,72,'Entrega al aula','3,20 kW',1)
            panel([('Refrigeración','2,40/0,80 = 3'),('Calefacción','3,20/0,80 = 4'),('En media hora','1,60 kWh')])
            s.cap('El efecto útil depende del lado que se estudia')
        elif clave=='tdentropia':
            ficha(38,71,128,111,'Caliente','400 K',3)
            ficha(271,71,128,111,'Frío','300 K',0)
            diagonal(175,141,261,141,red)
            rot(219,121,'1 200 J',red,93,18)
            rot(102,218,'−3 J/K',A[3],119,22);rot(334,218,'+4 J/K',A[0],119,22)
            panel([('Cambio en caliente','−1 200/400'),('Cambio en frío','1 200/300'),('Entropía generada','1 J/K')])
            s.cap('La energía total se conserva y la entropía aumenta')
        elif clave=='tdmicro':
            for i,(k,c)in enumerate(zip([1,4,6,4,1],[blue,mint,violet,mint,blue])):
                x=79+i*70
                s.box(x-23,200-k*21,46,k*21,c,4)
                rot(x,189-k*21,k,c,46,22);rot(x,224,i,ink,42,17)
            recta(46,200,398,200,ink,2)
            rot(218,46,'Microestados por reparto',ink,312)
            rot(218,245,'Partículas del lado izquierdo',gray,325,16)
            panel([('Dos a la izquierda','6 de 16'),('Todas a la izquierda','1 de 16'),('Probabilidad de 2','37,5 %')])
            s.cap('La suma de las cinco multiplicidades es 16')
        else:raise ValueError(clave)

    elif clave.startswith('el'):
        tarjeta(18,16,402,236)
        def rot(x,y,t,c=ink,w=365,tam=21):
            txt(x,y,t,tam,c,True,w)
        def bola(x,y,t,j=0,r=37):
            s.dot(x,y,r,B[j],A[j],3);rot(x,y+7,t,A[j],r*1.88,21)
        def zigzag(x,y,ancho,vertical=False):
            paso=ancho/8
            puntos=[(x+(0 if vertical else i*paso),y+(i*paso if vertical else 0))for i in range(9)]
            for i in range(1,8):
                d=8*(1 if i%2==0 else -1)
                a,b=puntos[i]
                puntos[i]=(a+d,b)if vertical else(a,b+d)
            cadena(lambda x,y:(x,y),puntos,mint,3)
        if clave=='elcarga':
            bola(88,88,'+8 nC',0,40);bola(350,88,'−2 nC',3,40)
            bola(88,195,'+3 nC',1,40);bola(350,195,'+3 nC',1,40)
            rot(88,40,'A',blue,60);rot(350,40,'B',red,60)
            diagonal(291,89,145,89,red)
            rot(219,72,'Electrones',red,144)
            rot(219,119,'De B hacia A',gray,158,18)
            rot(218,202,'Al separarse',mint,161,20)
            panel([('Total inicial','+6 nC'),('Variación en A','−5 nC'),('Total final','+6 nC')])
            s.cap('La simetría permite repartir en partes iguales')
        elif clave=='elcero':
            recta(74,140,363,140,gray,3)
            bola(74,140,'+1',0,28);bola(363,140,'+4',2,28)
            s.dot(170,140,7,red)
            diagonal(170,128,232,128,blue)
            diagonal(170,152,108,152,violet)
            rot(215,61,'Dos aportes de 225 N/C',ink,324)
            rot(74,102,'1 nC',blue,83,18);rot(363,102,'4 nC',violet,83,18)
            for x in [74,170,363]:recta(x,184,x,197,gray,2)
            recta(74,191,363,191,gray,2)
            rot(122,225,'20 cm',blue,85);rot(266,225,'40 cm',violet,126)
            panel([('Desde la izquierda','+225 N/C'),('Desde la derecha','−225 N/C'),('Campo total','0 N/C')])
            s.cap('El punto de equilibrio se acerca a la carga menor')
        elif clave=='elflujo':
            s.box(64,77,181,143,B[1],2,mint,3)
            for a,b in [(64,77),(245,77),(245,220)]:recta(a,b,a+37,b-35,mint,3)
            recta(101,42,282,42,mint,3);recta(282,42,282,185,mint,3)
            bola(117,132,'+8 nC',0,35);bola(201,167,'−5 nC',3,35)
            bola(351,90,'+12 nC',2,41)
            rot(351,158,'Fuera',violet,83)
            panel([('Carga interior','+3 nC'),('Carga exterior','+12 nC'),('Flujo neto','339 N·m²/C')])
            s.cap('Para el flujo neto se suman las cargas interiores')
        elif clave=='elpotencial':
            recta(46,180,182,180,blue,6);recta(255,80,391,80,mint,6)
            bola(112,138,'−3 μC',0,34);bola(322,118,'−3 μC',1,34)
            diagonal(163,133,273,120,violet)
            rot(113,213,'A · 2 V',blue,124)
            rot(325,60,'B · 8 V',mint,124)
            rot(215,100,'+6 V',violet,95)
            panel([('Carga','−3 μC'),('Energía potencial','−18 μJ'),('Trabajo del campo','+18 μJ')])
            s.cap('El potencial aumenta y la carga es negativa')
        elif clave=='elmapa':
            for i,(x,v)in enumerate([(66,12),(168,8),(372,4)]):
                recta(x,68,x,191,A[i],5)
                rot(x,49,str(v)+' V',A[i],68)
                rot(x,227,['0 cm','2 cm','6 cm'][i],gray,83)
            for y in [93,163]:
                diagonal(79,y,154,y,red)
                diagonal(245,y,282,y,red)
            rot(117,134,'200 V/m',ink,89,18);rot(268,134,'100 V/m',ink,135,18)
            panel([('Cada descenso','4 V'),('Primera distancia','0,02 m'),('Segunda distancia','0,04 m')])
            s.cap('El campo apunta hacia potenciales menores')
        elif clave=='elcondensadores':
            recta(75,148,138,148,ink,3);recta(153,148,285,148,ink,3);recta(300,148,363,148,ink,3)
            for i,x in enumerate([145,292]):
                for k in [-1,1]:
                    recta(x+7*k,104,x+7*k,188,A[i],5)
                    rot(x+24*k,125,'+'if k==-1 else'−',A[i],29)
                rot(x,85,['3 μF','6 μF'][i],A[i],99,24)
                rot(x,225,['6 V','3 V'][i],A[i],94,23)
            for x in (75,363):s.dot(x,148,7,ink)
            rot(218,46,'9 V entre los extremos')
            panel([('En serie','2 μF'),('Carga por placa','18 μC'),('En paralelo','9 μF')])
            s.cap('En serie, el de menor capacitancia recibe más voltaje')
        elif clave=='elgeometria':
            for i,(x,r)in enumerate([(116,35),(302,70)]):
                s.dot(x,128,r,B[i],A[i],3)
                recta(x-r,128,x+r,128,A[i],3)
                rot(x,117,'d'if not i else'2d',A[i],57,19)
                rot(x,231,'0,60 mm²'if not i else'2,40 mm²',A[i],167)
            rot(215,47,'Dos secciones circulares')
            panel([('Longitud inicial','12 m'),('Longitud final','36 m'),('Relación de R','3/4')])
            s.cap('Al duplicar el diámetro se cuadruplica el área')
        elif clave=='elfuente':
            p=ejes(87,199,726,177,cima=34,piso=207,base=87)
            marcas(p,[0,.1,.2,.3,.4])
            for y in (8.2,8.4,8.6,8.8,9):
                x1,y1=p(0,y-8.2)
                recta(x1-4,y1,x1+4,y1,gray,2)
                rot(55,y1+6,numero(y),ink,47,18)
            cadena(p,[(0,.8),(.4,0)],blue,4)
            for x in (0,.1,.3):
                y=.8-2*x
                recta(*p(x,y),*p(x,0),'#b5c9de',2)
                circulo(p,x,y)
            rot(152,40,'V (voltios)',ink,116,17)
            rot(335,93,'V = 9 − 2I',blue,129,20)
            rot(271,244,'Corriente (A)',gray,150,17)
            panel([('Voltaje en vacío','9 V'),('Pendiente','−2 V/A'),('Resistencia interna','2 Ω')])
            s.cap('El modelo da 8,4 V cuando entrega 0,30 A')

        elif clave=='elnodo':
            s.dot(215,133,10,ink)
            diagonal(56,133,198,133,blue)
            diagonal(215,44,215,116,mint)
            diagonal(215,221,215,150,violet)
            diagonal(233,133,383,133,red)
            rot(118,116,'35 mA',blue,115)
            rot(301,76,'20 mA',mint,118)
            rot(124,202,'15 mA',violet,118)
            rot(322,116,'70 mA',red,118)
            rot(308,198,'Entrada real',violet,138,18)
            recta(239,193,226,193,violet,2)
            panel([('Entradas conocidas','55 mA'),('Salida','70 mA'),('Respecto a la salida','−15 mA')])
            s.cap('El balance exige que entren otros 15 mA')
        elif clave=='elmallas':
            for x in (54,218,382):
                recta(x,65,x,107,ink,3)
                recta(x,165,x,204,ink,3)
            recta(54,204,382,204,ink,3)
            recta(54,65,103,65,ink,3)
            zigzag(103,65,65)
            recta(168,65,382,65,ink,3)
            rot(135,44,'2 Ω',mint,71)
            zigzag(218,107,58,True)
            zigzag(382,107,58,True)
            rot(246,85,'1 Ω',mint,46,18)
            rot(349,85,'2 Ω',mint,46,18)
            recta(54,107,54,126,ink,3);recta(54,145,54,165,ink,3)
            recta(33,126,75,126,red,4);recta(43,145,65,145,blue,4)
            rot(95,118,'+',red,26);rot(96,154,'−',blue,26)
            rot(76,239,'10 V',ink,92)
            for x,t,j in [(143,'3,75 A',0),(302,'1,25 A',2)]:
                diagonal(x-36,97,x+36,97,A[j])
                rot(x,144,t,A[j],71,19)
                diagonal(x+36,178,x-36,178,A[j])
            s.dot(218,65,5,ink);s.dot(218,204,5,ink)
            panel([('Malla izquierda','3,75 A'),('Malla derecha','1,25 A'),('Rama central','2,50 A')])
            s.cap('En la rama común se restan las dos corrientes')
        elif clave=='eldivisor':
            rot(90,49,'6 V',red,72)
            recta(90,64,210,64,ink,3)
            zigzag(210,64,58,True)
            recta(210,122,210,143,ink,3)
            recta(210,135,360,135,ink,3)
            recta(360,135,360,143,ink,3)
            s.dot(210,135,7,red)
            for x in (210,360):
                zigzag(x,143,58,True);recta(x,201,x,212,ink,3)
                rot(x-48,177,'4 kΩ',mint,72)
            recta(90,212,360,212,ink,3)
            s.dot(90,212,6,ink);s.dot(90,64,6,ink)
            rot(92,240,'0 V',ink,77,19)
            rot(156,98,'2 kΩ',mint,80)
            rot(293,116,'Salida · 3 V',red,136,19)
            rot(329,240,'Carga',gray,101,18)
            panel([('En vacío','4 V'),('Con carga','3 V'),('Disminución','25 %')])
            s.cap('La carga queda en paralelo con la resistencia inferior')
        elif clave=='elfaraday':
            p=ejes(86,204,430,32,fin=396,piso=209,cima=36)
            marcas(p,[0,.5,.7]);marcas(p,[1.5,4.5],1)
            rot(180,40,'Flujo (mWb)',ink,156,18)
            rot(238,228,'t (s)',gray,56,18)
            recta(*p(.5,0),*p(.5,4.5),gray,2)
            cadena(p,[(0,1.5),(.5,4.5)],blue,5)
            cadena(p,[(.5,4.5),(.7,4.5)],mint,5)
            for a,b in [(0,1.5),(.5,4.5),(.7,4.5)]:circulo(p,a,b)
            rot(198,170,'−0,24 V',blue,125);rot(351,108,'0 V',mint,66)
            panel([('Número de vueltas','40'),('Cambio por vuelta','+3 mWb'),('Primer intervalo','0,50 s')])
            s.cap('En la meseta ya no hay variación del flujo')
        elif clave=='elinductor':
            from math import exp
            p=ejes(92,207,3.6,286,fin=400,piso=211)
            marcas(p,[0,20,40,60,80]);marcas(p,[.5],1)
            recta(*p(0,.5),*p(80,.5),violet,2)
            cadena(p,[(i,.5*(1-exp(-i/20)))for i in range(81)],blue,5)
            recta(*p(20,0),*p(20,.316),mint,3)
            recta(*p(0,.316),*p(20,.316),mint,3)
            circulo(p,20,.316)
            rot(258,133,'0,316 A',red,132)
            rot(139,44,'I (A)',ink,79);rot(322,187,'t (ms)',gray,98)
            panel([('Constante de tiempo','20 ms'),('Corriente final','0,50 A'),('Energía final','25 mJ')])
            s.cap('Tras 20 ms se alcanza el 63,2 % de la corriente final')
        elif clave=='eleficaz':
            p=ejes(70,141,306,74,cima=41,piso=228)
            cadena(p,[(k/100,sin(2*pi*k/100))for k in range(101)],blue,5)
            recta(*p(0,1/2**.5),*p(1,1/2**.5),mint,3)
            rot(146,44,'Pico de la señal',blue,195,19)
            rot(313,76,'6 V eficaces',mint,142,18)
            rot(154,184,'1 ciclo',gray,102)
            rot(362,134,'t',ink,40,17)
            rot(45,70,'+',ink,31);rot(45,217,'−',ink,31)
            panel([('Frecuencia','60 Hz'),('Resistencia','12 Ω'),('Potencia media','3 W')])
            s.cap('El voltaje medio se anula y la potencia media es 3 W')
        elif clave=='eltransforma':
            s.box(103,65,231,137,'#cddde6',8)
            s.box(140,91,157,84,white,6)
            for j,x in enumerate([121,315]):
                n=(12,4)[j]
                for k in range(n):
                    y=83+104*(k+.5)/n
                    recta(x-26,y+2,x+26,y-2,A[j],4.7)
                rot(x,47,['240 vueltas','80 vueltas'][j],A[j],142,20)
                rot(x,234,['12 V','4 V'][j],A[j],133,23)
            rot(218,126,'Núcleo',gray,109,19);rot(218,155,'ideal',gray,109,19)
            panel([('Razón de vueltas','1/3'),('Corriente primaria','1/6 A'),('Corriente secundaria','0,5 A')])
            s.cap('Modelo ideal con una carga resistiva de 8 Ω')
        else:raise ValueError(clave)

    elif clave.startswith('qg'):
        tarjeta(18,16,402,236)
        def rot(x,y,t,c=ink,w=365,tam=21):
            txt(x,y,t,tam,c,True,w)
        def cuadro(x,y,w,h,t,j=0,tam=22):
            s.box(x,y,w,h,B[j],9,A[j],2)
            rot(x+w/2,y+h/2+tam*.32,t,A[j],w-12,tam)
        def valor(x,y,n,j):
            s.dot(x,y,27,B[j],A[j],2)
            rot(x,y+8,n,A[j],49,23)
        if clave=='qgisotopos':
            for k in range(16):
                i=0 if k%4<3 else 2
                x=81+k%4*91
                y=54+k//4*53
                s.dot(x,y,21,B[i],A[i],2)
                rot(x,y+7,'24'if not i else'26',A[i],36,19)
            panel([('12 de cada 16','24,0 u'),('4 de cada 16','26,0 u'),('Masa media','24,5 u')])
            s.cap('La masa media está más cerca del isótopo más abundante')

        elif clave=='qgorbital':
            rot(217,56,'Capa de valencia del azufre')
            for k,x in enumerate([73,186,268,350]):
                s.box(x-34,90,68,83,B[0 if not k else 1],6,gray,2)
                diagonal(x-13 if k<2 else x,160,x-13 if k<2 else x,104,blue)
                if k<2:diagonal(x+13,104,x+13,160,red)
            recta(151,185,386,185,mint,2)
            rot(73,220,'3s²',blue,73,24);rot(270,220,'3p⁴',mint,113,24)
            panel([('Electrones','16'),('En la capa n = 3','6'),('Desapareados','2')])
            s.cap('Las tres cajas de 3p se ocupan antes de formar pares')
        elif clave=='qgradio':
            rot(217,50,'Diez electrones en cada ion')
            for k,(t,z)in enumerate(zip(['O²⁻','F⁻','Na⁺','Mg²⁺'],[8,9,11,12])):
                x=79+94*k
                r=[45,40,34,29][k]
                s.dot(x,121,r,B[k],A[k],3)
                rot(x,128,t,A[k],2*r-4,22)
                rot(x,193,'Z = '+str(z),gray,91,18)
            diagonal(77,218,363,218,ink)
            panel([('Mayor radio','O²⁻'),('Más protones','Mg²⁺'),('Menor radio','Mg²⁺')])
            s.cap('El dibujo indica el orden relativo de los radios')

        elif clave=='qgnombre':
            rot(221,52,'Hematita · Fe₂O₃',ink,306,26)
            for x in (124,221):valor(x,98,'+3',0)
            for x in (75,172,269):valor(x,173,'−2',3)
            rot(351,105,'+6',blue,75,25);rot(351,181,'−6',red,75,25)
            rot(219,231,'Carga total · 0',mint,264)
            panel([('Hierro','2 × (+3)'),('Oxígeno','3 × (−2)'),('Suma algebraica','+6 − 6 = 0')])
            s.cap('Fe₂O₃ se denomina óxido de hierro(III)')
        elif clave=='qgcarbonato':
            for u in (-1,1):recta(214+u*6,64,214+u*6,124,blue,3)
            for lado in (-1,1):recta(214,127,214+lado*116,194,blue,4)
            for x,y,t,j in [(214,128,'C',0),(214,49,'O',1),(98,194,'O⁻',3),(330,194,'O⁻',3)]:
                s.dot(x,y,23,B[j],A[j],2);rot(x,y+7,t,A[j],40,23)
                if j:
                    for a in ((0,pi)if j==1 else (0,pi,pi/2)):
                        for b in (-.15,.15):s.dot(x+34*cos(a+b),y+34*sin(a+b),3,ink)
            rot(214,227,'Una forma de Lewis',gray,181,17)
            panel([('Electrones','24'),('Pares libres','8'),('Carga total','−2')])
            s.cap('Hay tres posiciones equivalentes para el enlace doble')
        elif clave=='qgformula':
            for i,(tipo,t,cantidad,cuenta)in enumerate([('C','3,33 mol',1,'6'),('H','6,67 mol',2,'12'),('O','3,33 mol',1,'6')]):
                y=85+i*60
                rot(55,y+6,tipo,A[i],40)
                rot(140,y+6,t,ink,105,19)
                cuadro(208,y-20,52,40,cantidad,i,21)
                diagonal(270,y,301,y,gray)
                cuadro(312,y-20,63,40,cuenta,i,21)
            rot(123,47,'En 100 g',gray,142,18)
            rot(235,47,'Mínima',gray,90,18)
            rot(343,47,'Final',gray,87,18)
            panel([('Fórmula empírica','CH₂O'),('Factor','180 ÷ 30 = 6'),('Fórmula molecular','C₆H₁₂O₆')])
            s.cap('El seis multiplica los tres subíndices por igual')
        elif clave=='qgbalance':
            rot(217,48,'Conteo por miembro de la ecuación')
            for i,(letra,n)in enumerate([('Na',2),('H',2),('C',2),('O',6)]):
                y=78+i*38
                rot(219,y+7,letra,ink,53)
                for k in range(n):
                    s.dot(182-24*k,y,9,blue)
                    s.dot(256+24*k,y,9,mint)
            rot(115,237,'Reactivos',blue,127,18)
            rot(321,237,'Productos',mint,127,18)
            panel([('Bicarbonato','2 NaHCO₃'),('Carbonato','Na₂CO₃'),('Otros productos','CO₂ + H₂O')])
            s.cap('Se conservan los átomos de los cuatro elementos')
        elif clave=='qgrendimiento':
            for j,(y,t,w,dato)in enumerate([(81,'Recogido',230,'12,5 g'),(143,'Puro',193.2,'10,5 g'),(205,'Teórico',220.8,'12,0 g')]):
                rot(90,y+7,t,ink,125)
                s.box(163,y-18,w,36,A[j],6)
                rot(163+w/2,y+7,dato,white,134)
            rot(218,44,'Masa de la muestra y del producto',gray,328,19)
            panel([('Pureza','84 %'),('Rendimiento aparente','104,2 %'),('Rendimiento real','87,5 %')])
            s.cap('Los otros 2 gramos no se cuentan como producto')
        elif clave=='qghess':
            for x,y,t,c in [(56,63,'X',blue),(172,214,'Y',red),(320,166.8,'Z',mint)]:
                recta(x,y,x+61,y,c,5)
                rot(x+31,y-15,t,c,54,20)
            diagonal(116,67,175,207,red)
            diagonal(234,212,316,170,mint)
            rot(99,154,'−80',red,77);rot(301,224,'+25',mint,75)
            recta(123,63,356,63,gray,2)
            diagonal(285,66,285,166,blue)
            rot(330,127,'−55',blue,82)
            panel([('Primera etapa','−80 kJ'),('Etapa invertida','+25 kJ'),('Para un mol','−55 kJ')])
            s.cap('Las dos rutas tienen los mismos estados extremos')

        elif clave=='qgpresion':
            for j,(v,t,u) in enumerate([(1.5,'100 kPa','300 K'),(2,'75 kPa','300 K'),(1.9,'75 kPa','285 K')]):
                x=97+j*122
                rot(x,48,t,ink,107,19)
                rot(x,72,u,gray,106,18)
                s.box(x-40,191-v*54,80,v*54,B[j],7,A[j],2)
                for a in range(8):
                    s.dot(x-21+(a%3)*21,172-(a//3)*v*15,5,A[j])
                rot(x,226,f'{v:.2f} L'.replace('.',','),A[j],102)
            panel([('Estado inicial','1,50 L'),('Solo baja la presión','2,00 L'),('También baja T','1,90 L')])
            s.cap('La temperatura menor limita la expansión del gas')
        elif clave=='qgatraccion':
            rot(219,47,'Dos moléculas de etanol',gray)
            rot(127,98,'C₂H₅–O–H',blue,149,26)
            for i in range(5):s.dot(202+i*9,89,2.8,red)
            rot(305,98,'O–C₂H₅',mint,134,26)
            recta(261,103,275,120,mint,3)
            rot(285,140,'H',mint,38,24)
            rot(146,133,'Puente de hidrógeno',red,194,18)
            recta(50,155,389,155,gray,1)
            rot(219,185,'Éter dimetílico',gray)
            rot(219,227,'CH₃–O–CH₃',ink,220,26)
            panel([('Etanol a 1 atm','78 °C'),('Éter a 1 atm','−25 °C'),('Diferencia','103 K')])
            s.cap('Solo el etanol tiene un grupo O–H en esta comparación')
        elif clave=='qgsolubilidad':
            rot(219,52,'En 150 g de agua',gray)
            for i,(t,n,maximo)in enumerate([('50 °C',75,90),('20 °C',36,36)]):
                y=95+83*i
                rot(75,y+7,t,ink,91)
                s.box(125,y-20,n*3,40,blue,4)
                rot(125+n*1.5,y+7,f'{n} g',white,91)
                if i:
                    s.box(125+3*n,y-20,39*3,40,gold,4)
                    rot(292,y+7,'39 g',ink,88)
                x=125+3*maximo
                recta(x,y-27,x,y+25,red,3)
                rot(x-45,y+47,'Límite '+str(maximo)+' g',red,128,17)
            panel([('Soluto total','75 g'),('Disuelto al final','36 g'),('Sólido al final','39 g')])
            s.cap('El segmento azul muestra la masa de soluto disuelto')
        elif clave=='qgvelocidad':
            for j,(id,a,b,k,t) in enumerate([('I','0,10','0,20',1,'0,004'),('II','0,20','0,20',4,'0,016'),('III','0,10','0,40',2,'0,008')]):
                y=92+58*j
                rot(52,y+6,id,ink,41,19)
                rot(107,y+6,a,blue if j==1 else gray,62,20)
                rot(179,y+6,b,mint if j==2 else gray,62,20)
                s.box(222,y-14,23*k,28,A[j],5)
                rot(359,y+6,t,A[j],79,19)
            rot(105,50,'[A]',blue,59);rot(179,50,'[B]',mint,58)
            rot(302,50,'Velocidad',gray,162)
            panel([('Duplicar solo A','v × 4'),('Duplicar solo B','v × 2'),('Ley de velocidad','v = k[A]²[B]')])
            s.cap('Concentración en mol/L y velocidad en mol/(L·s)')
        elif clave=='qgequilibrio':
            rot(217,55,'A + B ⇌ C',ink,274,28)
            x=lambda q:55+67*q
            recta(x(0),148,x(5),148,gray,3)
            for i in range(6):
                recta(x(i),141,x(i),155,gray,2)
                rot(x(i),182,i,ink,51,19)
            for i,(letra,k)in enumerate([('Q₁',1),('Q₂',2),('K',4)]):
                s.dot(x(k),148,8,A[i])
                rot(x(k),107,letra,A[i],58,23)
                recta(x(k),117,x(k),134,A[i],2)
            diagonal(x(1),211,x(4)-5,211,blue)
            diagonal(x(2),232,x(4)-5,232,mint)
            panel([('Primer estado','Q = 1'),('Si se duplica C','Q = 2'),('A temperatura fija','K = 4')])
            s.cap('En ambos casos se favorece la formación de C')
        else:raise ValueError(clave)
    elif clave.startswith('oq'):
        tarjeta(18,16,402,236)
        def rot(x,y,t,c=ink,w=353,tam=21):
            txt(x,y,t,tam,c,True,w)
        def grupo(x,y,t,j=0,w=65):
            s.box(x-w/2,y-21,w,42,B[j],8,A[j],2)
            rot(x,y+8,t,A[j],w-6,23)
        def ciclo(x,y,n,r,c=blue,inicio=-pi/2,dobles=()):
            coords=[(x+r*cos(inicio+k*2*pi/n),y+r*sin(inicio+k*2*pi/n)) for k in range(n)]
            for k,(a,b) in enumerate(coords):
                u,v=coords[(k+1)%n]
                recta(a,b,u,v,c,4)
                if k in dobles:recta(x+.78*(a-x),y+.78*(b-y),x+.78*(u-x),y+.78*(v-y),c,3)
            return coords
        def cadena_lineal(x,y,partes,paso,js):
            recta(x,y,x+(len(partes)-1)*paso,y,ink,3)
            for i,(t,j) in enumerate(zip(partes,js,strict=True)):grupo(x+paso*i,y,t,j,61)
        if clave=='oqesqueleto':
            cadena(lambda a,b:(a,b),[(63,121),(158,55),(253,121),(348,55)],blue,5)
            recta(158,55,158,148,blue,5)
            for k,(x,y,t)in enumerate([(63,121,3),(158,55,1),(253,121,2),(348,55,3),(158,148,3)]):
                s.dot(x,y,15,B[t-1],A[t-1],2)
                rot(x,y+6,t,A[t-1],26,17)
            rot(219,193,'Número de H en cada carbono',gray,346,19)
            rot(219,232,'CH₃CH(CH₃)CH₂CH₃',ink,330,25)
            panel([('Tres extremos','9 H'),('Dos vértices internos','1 H + 2 H'),('Fórmula molecular','C₅H₁₂')])
            s.cap('Las cinco posiciones de carbono conservan doce hidrógenos')
        elif clave=='oqgrados':
            recta(171,54,171,211,ink,3)
            cadena_lineal(77,132,['CH₃','C','CH₂','CH₃'],94,[0,2,1,0])
            for y in (54,211):grupo(171,y,'CH₃',0)
            rot(292,53,'4 vecinos',violet,133,19)
            diagonal(265,65,205,102,violet)
            rot(277,212,'2 vecinos',mint,122,19)
            panel([('Primarios','4 grupos CH₃'),('Secundarios','1 grupo CH₂'),('Cuaternarios','1 carbono')])
            s.cap('Cada enlace entre carbonos aparece en dos listas de vecinos')
        elif clave=='oqsigmapi':
            for x,n in [(82,2),(180,1),(273,3)]:
                for i in range(n):
                    y=102+10*(i-(n-1)/2)
                    recta(x,y,x+75,y,ink,3)
            for i,t in enumerate(['CH₂','CH','C','CH']):grupo(76+i*95,102,t,i//2,63)
            for x,t in [(123,'1 π'),(218,'0 π'),(313,'2 π')]:
                rot(x,60,t,red,71,21)
                rot(x,166,'1 σ',mint,69,22)
            rot(219,225,'Cada enlace C–H agrega un σ',gray)
            panel([('Entre carbonos','3 σ'),('Con hidrógenos','4 σ'),('Enlaces múltiples','3 π')])
            s.cap('El triple enlace tiene un componente sigma y dos pi')
        elif clave=='oqinsat':
            ciclo(115,120,5,62,blue,-pi/2,(1,))
            cadena(lambda a,b:(a,b),[(225,139),(269,107),(310,139),(350,139),(390,139)],mint)
            for d in (-7,7):recta(351,139+d,390,139+d,mint,3)
            rot(115,210,'Ciclopenteno',blue,168,19)
            rot(309,210,'Pent-1-ino',mint,159,19)
            rot(217,46,'Dos candidatos para C₅H₈',gray,303,18)
            panel([('Referencia','C₅H₁₂'),('Diferencia','12 − 8 = 4 H'),('Índice','4 ÷ 2 = 2')])
            s.cap('Un mismo índice admite estructuras con conexiones distintas')
        elif clave=='oqcadena':
            puntos=[(55+i*54,144-37*(i%2)) for i in range(7)]
            cadena(lambda a,b:(a,b),puntos,blue)
            cadena(lambda a,b:(a,b),[puntos[2],(163,196),(110,226)],mint)
            recta(*puntos[3],217,49,violet,4)
            for i,(x,y)in enumerate(puntos):
                s.dot(x,y,16,B[0],blue,2)
                rot(x,y+6,i+1,blue,28,18)
            for x,y,c in [(163,196,mint),(110,226,mint),(217,49,violet)]:s.dot(x,y,9,c)
            rot(230,213,'Etil',mint,87,21)
            rot(301,56,'Metil',violet,111,21)
            panel([('Cadena principal','7 carbonos'),('Ramas en orden','3 y 4'),('Sentido contrario','4 y 5')])
            s.cap('El nombre queda como 3-etil-4-metilheptano')
        elif clave=='oqanillo':
            puntos=ciclo(226,136,6,80,gray)
            for i in (0,5):
                recta(*puntos[i],*puntos[i-1],mint,6)
            for i,(x,y) in enumerate(puntos):
                if i in (0,4):
                    u,v=(318,43)if not i else (75,192)
                    recta(x,y,u,v,blue,3)
                    grupo(u,v,'CH₃',0,61)
                s.dot(x,y,18,B[1 if i in(0,4,5)else 0],mint if i in(0,4,5)else blue,2)
                rot(x,y+7,chr(65+i),ink,28,20)
            panel([('Camino largo','A, B, C, D, E'),('Camino corto','A, F, E'),('Localizadores','1 y 3')])
            s.cap('Desde A se llega a E en dos pasos por el lado de F')
        elif clave=='oqconforma':
            for j,ang in enumerate([60,180]):
                x=120+198*j
                y=126
                s.dot(x,y,31,white,gray,2.5)
                for fondo in (True,False):
                    for k in range(3):
                        a=(k*120+(ang if fondo else 0)-90)*pi/180
                        c=gray if k else mint if fondo else blue
                        d=31 if fondo else 0
                        recta(x+d*cos(a),y+d*sin(a),x+54*cos(a),y+54*sin(a),c,3)
                        rot(x+75*cos(a),y+75*sin(a)+6,'H'if k else 'CH₃',c,49,18)
                s.dot(x,y,5,ink)
                rot(x,237,str(ang)+'°',ink,94)
            panel([('Metilo delantero','Arriba'),('Metilo de atrás','Gira 120°'),('Menor energía','180° · anti')])
            s.cap('Proyecciones de Newman del enlace central del butano')
        elif clave=='oqcis':
            for j,x in enumerate((118,319)):
                for z in (-1,1):
                    recta(x-22,122+z*5,x+22,122+z*5,ink,3)
                    rot(x+z*34,129,'C',ink,26,21)
                    for v in (-1,1):
                        recta(x+z*42,122+v*10,x+z*60,122+v*40,ink,3)
                        grande=v==(-1 if z==-1 or j==0 else 1)
                        rot(x+z*63,128+v*61,'CH₃'if grande else 'H',A[j]if grande else gray,58,19)
                rot(x,230,'cis'if not j else 'trans',A[j],119,22)
            panel([('But-1-eno','1 disposición'),('But-2-eno','2 disposiciones'),('En conjunto','3 estructuras')])
            s.cap('Las dos formas del but-2-eno difieren en la posición de los metilos')
        elif clave=='oqquiral':
            for j,x in enumerate([118,315]):
                for z in (-1,1):
                    recta(x+z*14,126,x+z*36,126,ink,3)
                    recta(x,126+z*17,x,126+z*43,ink,3)
                rot(x,133,'C',ink,31,23)
                rot(x-59,133,'CH₃',mint,50,18)
                rot(x+59,133,'C₂H₅'if j else 'CH₃',violet if j else mint,54,18)
                rot(x,79,'OH',blue,62)
                rot(x,198,'H',red,39)
                rot(x,237,'4 grupos distintos'if j else '2 grupos iguales',gray,180,18)
            recta(216,39,216,211,B[2],3)
            rot(118,43,'Propan-2-ol',ink,181,19)
            rot(315,43,'Butan-2-ol',ink,181,19)
            panel([('Grupo repetido','Metilo'),('Nueva rama','Etilo'),('En el butan-2-ol','1 centro')])
            s.cap('El esquema enumera vecinos sin asignar una configuración')
        elif clave=='oqaroma':
            for i,x in enumerate([121,316]):
                ciclo(x,121,6,63,A[i],-pi/2,()if i==0 else (0,))
                rot(x,219,'Benceno'if not i else 'Ciclohexeno',A[i],176,21)
            s.dot(121,121,36,white,blue,3)
            panel([('Benceno','6 electrones π'),('Regla de Hückel','4 × 1 + 2 = 6'),('Ciclohexeno','Red interrumpida')])
            s.cap('El círculo representa la deslocalización en todo el anillo')
        elif clave=='oqalcohol':
            for i,(y,titulo,t)in enumerate([(57,'Alcohol','CH₂–OH'),(134,'Fenol','OH'),(211,'Éter','O–CH₃')]):
                rot(90,y+7,titulo,A[i],111,20)
                ciclo(200,y,6,32,gray,0)
                s.dot(200,y,18,white,gray,2)
                recta(232,y,255,y,ink,3)
                grupo(317,y,t,i,124)
            panel([('Alcohol bencílico','C₇H₈O'),('Fenol','C₆H₆O'),('Metoxibenceno','C₇H₈O')])
            s.cap('Compara el átomo del grupo que se une al anillo')
        elif clave=='oqcarbonilo':
            for i,(x,t,u)in enumerate([(122,'C₃H₇','H'),(317,'C₂H₅','CH₃')]):
                rot(x,167,'C',ink,35,24)
                rot(x,80,'O',red,35,24)
                for z in (-1,1):
                    recta(x+z*5,91,x+z*5,137,red,3)
                    recta(x+z*15,159,x+z*32,159,A[i],3)
                rot(x-61,166,t,A[i],60)
                rot(x+59,166,u,A[i],49)
                rot(x,226,'Butanal'if not i else 'Butan-2-ona',A[i],177,20)
            panel([('Aldehído','Un H en C=O'),('Cetona','Dos vecinos C'),('Fórmula','C₄H₈O')])
            s.cap('El carbono del carbonilo distingue ambas funciones')
        elif clave=='oqacido':
            for i in range(10):
                for j in range(11):
                    s.dot(61+31.5*j,47+17*i,6,blue if j<10 else red)
            rot(184,235,'100 carboxilatos',blue,222,19)
            rot(340,235,'10 ácidos',red,122,19)
            panel([('pH menos pKa','5,8 − 4,8 = 1'),('Razón base a ácido','10 a 1'),('Fracción de la base','10/11 ≈ 90,9 %')])
            s.cap('Cada fila presenta diez carboxilatos y un ácido')
        elif clave=='oqester':
            for i,(y,t,u)in enumerate([(81,'CH₃C(=O)','CH₂CH₃'),(192,'CH₃CH₂C(=O)','CH₃')]):
                rot(217,y-34,'Propanoato de metilo'if i else 'Etanoato de etilo',ink)
                recta(105,y,330,y,ink,3)
                grupo(125,y,t,0,170)
                grupo(347,y,u,1,106)
                s.dot(252,y,18,white)
                rot(252,y+7,'O',red,39,22)
            panel([('Primer reparto','2 + 2'),('Segundo reparto','3 + 1'),('Ambos ésteres','C₄H₈O₂')])
            s.cap('El carbono del grupo C=O se cuenta en la parte azul')
        elif clave=='oqamida':
            for i,(y,t)in enumerate([(82,'CH₂'),(194,'C(=O)')]):
                rot(218,y-34,'Etanamida'if i else 'Etilamina',ink)
                recta(92,y,332,y,ink,3)
                grupo(93,y,'CH₃',0,79)
                grupo(217,y,t,3 if i else 0,105)
                grupo(343,y,'NH₂',1,86)
            panel([('Amina','C₂H₇N'),('Amida','C₂H₅NO'),('N más básico','Etilamina')])
            s.cap('En la amida el nitrógeno es vecino inmediato del carbonilo')
        elif clave=='oqpolimero':
            rot(217,52,'Unidad de polietileno',ink)
            for u in (-1,1):
                x=216+u*114
                recta(x,82,x,177,blue,4)
                for y in (82,177):recta(x,y,x-u*19,y,blue,4)
            recta(61,130,372,130,gray,3)
            for x in (163,268):grupo(x,130,'CH₂',1,78)
            rot(345,187,'n',blue,40,22)
            rot(218,227,'n = 750',blue,155,24)
            panel([('Masa por unidad','28 g/mol'),('Carbonos','750 × 2 = 1500'),('Masa molar estimada','21 000 g/mol')])
            s.cap('La estimación omite la contribución de los grupos terminales')
        else:raise ValueError(clave)
    elif clave.startswith('bg'):
        tarjeta(18,16,402,236)
        def rotulo(x,y,t,c=ink,w=372,tam=22):
            txt(x,y,t,tam,c,True,w)
        def hoja(x,y,l,arriba=True):
            v=-1 if arriba else 1
            s.path(f'M{x} {y} q{.35*l} {v*.8*abs(l)} {l} {v*.34*abs(l)} q{-.22*l} {-v*.74*abs(l)} {-l} {-v*.34*abs(l)}Z','#91cf70',mint,2)
            recta(x,y,x+.72*l,y+v*.24*abs(l),mint,2)
        def ficha(x,y,t,i,w=85):
            s.box(x-w/2,y-20,w,40,B[i],9,A[i],2)
            rotulo(x,y+8,t,A[i],w-7,22)
        if clave=='bgorganos':
            rotulo(219,50,'Órganos de reserva')
            s.path('M39 143 C23 107 82 85 117 105 C166 138 130 182 87 178 Q47 176 39 143Z','#f6cf84','#a76725',3)
            for x,y in [(59,124),(73,159),(101,117),(119,149)]:
                s.path(f'M{x-6} {y} q6 8 12 0','none','#97591c',3)
                s.dot(x,y-2,3,mint)
            s.path('M230 77 Q244 96 236 111 Q247 138 218 151 Q194 166 186 197 Q192 170 178 151 Q155 111 205 98 L218 78Z','#da784b','#98462b',3)
            for x,y,dx in [(186,164,-19),(180,126,-14),(227,140,15),(203,166,12)]:
                s.path(f'M{x} {y} q{dx} 14 {dx} 26','none','#98462b',2)
            for ancho,col in [(60,'#efb1b1'),(46,white),(34,'#f4c8cb'),(20,white)]:
                s.path(f'M338 82 C{334-ancho*.4} 107 {338-ancho} 101 {338-ancho} 145 Q{338-ancho} 187 338 186 Q{338+ancho} 187 {338+ancho} 145 C{338+ancho} 101 {341+ancho*.4} 107 338 82Z',col,'#a54861',2)
            recta(326,186,350,186,mint,5)
            for x,t in [(87,'Papa'),(208,'Camote'),(338,'Cebolla')]:rotulo(x,225,t,ink,109)
            panel([('Ojos de la papa','Tallo'),('Parte del camote','Raíz'),('Capas de cebolla','Bases de hojas')])
            s.cap('La estructura permite reconocer el órgano')
        elif clave=='bgvasos':
            rotulo(219,49,'Carbono por hora')
            recta(72,92,72,184,mint,5)
            hoja(72,112,87)
            hoja(72,169,72,False)
            rotulo(106,145,'12',mint)
            for j,(y,t,cant)in enumerate([(86,'Fruto',5),(148,'Reserva',4),(210,'Hoja joven',3)]):
                diagonal(146,140,244,y,A[j])
                ficha(271,y,str(cant),j,43)
                rotulo(353,y+6,t,ink,107,20)
            panel([('Fuente','Hoja madura'),('Tejido','Floema'),('Reparto','5 + 4 + 3 = 12')])
            s.cap('La hoja joven es sumidero en esta etapa')
        elif clave=='bgestomas':
            rotulo(219,50,'Estomas por mm²')
            for i,(y,valor) in enumerate([(99,120),(152,100)]):
                rotulo(51,y+9,'AB'[i])
                s.box(83,y-15,valor*2,30,A[i],5)
                rotulo(363,y+8,str(valor),A[i],72)
            rotulo(224,217,'Cada barra usa la misma área',gray,351,20)
            panel([('A en 0,4 mm²','48 estomas'),('B en 0,75 mm²','75 estomas'),('A respecto a B','20 % más')])
            s.cap('La apertura de los poros puede variar')
        elif clave=='bgflor':
            for k in range(4):
                angulo=k*pi/2
                x,y=176+cos(angulo)*78,133+sin(angulo)*78
                s.oval(x,y,24 if k%2 else 33,33 if k%2 else 24,mint)
            for k in range(4):
                a=k*pi/2+pi/4
                x,y=176+cos(a)*68,133+sin(a)*68
                s.dot(x,y,43,'#f6aaa4',red,2)
            s.dot(176,133,50,white,red,2)
            for k in range(6):
                a=k*pi/3
                s.dot(176+36*cos(a),133+36*sin(a),10,gold,A[4],2)
            s.dot(176,133,19,B[2],violet,3)
            recta(176,115,176,151,violet,2)
            for y,t,c in [(52,'Sépalo',mint),(107,'Pétalo',red),(165,'Estambre',A[4]),(222,'Pistilo',violet)]:
                s.dot(308,y-6,7,c)
                rotulo(363,y,t,c,89,19)
            panel([('Piezas externas','4 + 4'),('Estambres','6 en total'),('Carpelos unidos','2 en 1 pistilo')])
            s.cap('Esquema de recuento de las 16 piezas')
        elif clave=='bgfruto':
            rotulo(217,52,'¿Cuál es el conjunto inicial?')
            for y,t,v,n,col in [(82,'Flores que dan fruto',12,20,blue),(155,'Óvulos de esos frutos',36,48,mint)]:
                rotulo(154,y+10,t,gray,225,19)
                rotulo(343,y+10,str(v)+' de '+str(n),col,105,20)
                s.box(46,y+22,343,26,B[0 if col==blue else 1],5)
                s.box(46,y+22,343*v/n,26,col,5)
            panel([('Flores con fruto','12/20 = 60 %'),('En esos frutos','36/48 = 75 %'),('En todo el inicio','36/80 = 45 %')])
            s.cap('Cambiar el denominador cambia la pregunta')
        elif clave=='bgred':
            for x,t in [(90,'Plantas'),(344,'Visitas de')]:rotulo(x,47,t,gray,136,20)
            orden=[85,148,211]
            for i,j,peso,c in [(0,0,3,mint),(0,1,1,blue),(1,1,2,blue),(2,0,1,mint),(2,2,4,violet)]:
                recta(94,orden[i],344,orden[j],c,peso*2)
            for k,y in enumerate(orden):
                ficha(91,y,'ABC'[k],k,56)
                ficha(344,y,'XYZ'[k],[1,0,2][k],56)
            panel([('Parejas','5'),('Visitas totales','11'),('Más visitas','C recibe 5')])
            s.cap('Una línea más gruesa indica más visitas')
        elif clave=='bgdispersion':
            rotulo(219,48,'Seguimiento de un grupo')
            for i,(n,nom) in enumerate([(120,'Semillas'),(30,'Plántulas'),(18,'Al cierre')]):
                y=86+i*59
                rotulo(94,y+8,nom,ink,120,21)
                s.box(167,y-13,n*1.48,26,A[i],4)
                rotulo(375,y+8,str(n),A[i],62)
            panel([('Aparición','30/120 = 25 %'),('Persistencia','18/30 = 60 %'),('Del grupo inicial','18/120 = 15 %')])
            s.cap('El 60 % se refiere a las plántulas')
        elif clave=='bgnombres':
            rotulo(125,52,'Género',gray,170)
            rotulo(324,52,'Epíteto',gray,166)
            for i,(a,b)in enumerate([('Calidris','alba'),('Calidris','mauri'),('Leucophaeus','pipixcan')]):
                ficha(125,94+57*i,a,i//2,179)
                ficha(324,94+57*i,b,2,155)
            panel([('Entradas','4'),('Nombres distintos','3'),('Géneros','2')])
            s.cap('C. alba y Calidris alba coinciden aquí')
        elif clave=='bgclado':
            s.box(162,24,246,159,B[1],12)
            s.box(250,29,154,94,B[0],10)
            for i,(x,y,t) in enumerate([(274,53,'A'),(274,98,'B'),(182,154,'C'),(87,218,'D')]):
                recta(x,y,348,y,A[min(2,max(0,i-1))],4)
                rotulo(375,y+8,t,ink,41,24)
            for x,y,z,v in [(87,115,218,50),(182,75.5,154,87),(274,53,98,182)]:
                recta(x,y,x,z,ink,3)
                recta(v,(y+z)/2,x,(y+z)/2,ink,3)
                s.dot(x,(y+z)/2,6,mint)
            rotulo(69,76,'Raíz',gray,78,20)
            recta(68,89,85,155,gray,2)
            panel([('Hermanos','A y B'),('Clado con A y C','A, B y C'),('Árbol completo','A, B, C y D')])
            s.cap('Las longitudes no representan el tiempo')
        elif clave=='bghomologia':
            rotulo(219,46,'Miembro anterior')
            for i,(y,t,fac)in enumerate([(93,'Ave',1),(174,'Murciélago',1.28)]):
                rotulo(102,y+7,t,ink,137,20)
                x=171;u=x+70;v=u+107*fac
                recta(x,y,u,y,blue,11)
                for j in [-1,1]:
                    recta(u,y,v,y+18*j,[mint,violet][(j+1)//2],7)
                    s.dot(v,y+18*j,6,[mint,violet][(j+1)//2])
                for a in (x,u):s.dot(a,y,9,blue)
            for x,t,c in [(91,'Húmero',blue),(226,'Radio',mint),(350,'Cúbito',violet)]:rotulo(x,232,t,c,124,19)
            panel([('Plan óseo','Homología'),('Función de ala','Analogía'),('Superficies','Plumas y piel')])
            s.cap('Mismo origen del patrón óseo anterior')
        elif clave=='bgvariacion':
            rotulo(219,48,'Pelaje claro en el registro')
            for i,(nombre,v) in enumerate([('Antes',30),('Después',50)]):
                y=106+66*i
                rotulo(86,y+9,nombre,ink,106,20)
                s.box(146,y-17,246,34,B[i],8)
                s.box(146,y-17,246*v/100,34,A[i],8)
                rotulo(351,y+8,str(v)+' %',A[i],71,21)
            rotulo(221,226,'Porción coloreada del total',gray,360,20)
            panel([('Primer registro','24 de 80'),('Segundo registro','50 de 100'),('Diferencia','20 puntos')])
            s.cap('Faltan evidencias para establecer la causa')
        elif clave=='bgestratos':
            for i,(t,desc) in enumerate([('Nivel superior','160 millones de años'),('Fósil marino','Edad intermedia'),('Nivel inferior','170 millones de años')]):
                y=27+70*i
                s.box(33,y,370,70,[B[4],B[1],B[3]][i],2)
                rotulo(217,y+28,t,[A[4],mint,red][i],343)
                rotulo(218,y+54,desc,ink,341,20)
            panel([('Referencia antigua','170'),('Referencia reciente','160'),('Intervalo','10 millones')])
            s.cap('Las edades se cuentan hacia el pasado')
        elif clave=='bgmigracion':
            rotulo(219,50,'Registro simulado')
            for i,(t,n)in enumerate([('Lunes',240),('Viernes',180)]):
                y=99+i*70
                rotulo(82,y+8,t,A[i],104)
                for k in range(n//20):
                    a=151+k%6*41;b=y-14+27*(k//6)
                    s.path(f'M{a-12} {b-6}Q{a-5} {b-5} {a} {b+7}Q{a+4} {b-5} {a+12} {b-6}','none',A[i],4)
            rotulo(218,231,'Cada símbolo representa 20 aves',gray,368,19)
            panel([('Lunes','240 aves'),('Viernes','180 aves'),('Disminución','25 %')])
            s.cap('Los conteos se refieren al tramo observado')
        elif clave=='bgrecambio':
            s.dot(156,131,99,B[0],blue,3)
            s.dot(280,131,99,B[1],mint,3)
            s.path('M218 53.8 A99 99 0 0 1 218 208.2 A99 99 0 0 1 218 53.8Z',B[2],violet,2)
            for x,t,a,b,c in [(117,'Norte','A','D',blue),(218,'Ambos','B','C',violet),(319,'Sur','E','F',mint)]:
                rotulo(x,118,t,c,80,18)
                rotulo(x,148,a,ink,44,24)
                rotulo(x,176,b,ink,44,24)
            panel([('Compartidas','2'),('En la unión','6'),('Jaccard','2/6 = 1/3')])
            s.cap('Cuatro especies en cada lista local')
        elif clave=='bgbofedal':
            rotulo(219,45,'Toneladas de carbono')
            s.path('M33 157 Q85 131 143 153 T259 151 T403 151 L403 235 L33 235Z','#865737')
            s.path('M33 138 Q85 112 143 134 T259 132 T403 132 L403 151 Q324 123 259 151 T143 153 Q85 131 33 157Z','#7abd5c')
            for x,y in [(48,128),(86,123),(157,135),(239,133),(358,128),(388,127)]:
                for d in [-12,0,12]:recta(x,y,x+d,y-20+abs(d)*.4,mint,3)
            diagonal(120,72,120,174,blue)
            diagonal(302,177,302,74,red)
            rotulo(180,91,'+12',blue,76)
            rotulo(253,89,'−10',red,71)
            rotulo(218,217,'Cambio neto de +2 t',white,319)
            panel([('Inicio','320 t'),('Un año','+12 t − 10 t'),('Cierre','322 t')])
            s.cap('El balance abarca las cuatro hectáreas')
        else:raise ValueError(clave)

    elif clave.startswith('ana'):
        tarjeta(18,16,402,236)
        def rotulo(x,y,t,c=ink,w=366,tam=21):
            txt(x,y,t,tam,c,True,w)
        def banda(x,y,w,t,i=0):
            s.box(x-w/2,y-20,w,39,B[i],9,A[i],1.7)
            rotulo(x,y+7,t,A[i],w-7,21)
        if clave=='anapiel':
            s.box(38,163,213,74,'#fee79c',9)
            for i in range(7):
                s.dot(54+30*i,215,14,'#fff1ba',orange,1)
            s.path('M38 81 H251 V182 Q222 158 199 179 T137 175 T87 175 T38 179 Z','#f5c4ad')
            s.path('M38 72 Q59 80 81 72 T125 72 T169 72 T213 72 T251 72 V100 Q225 117 194 105 T135 103 T88 104 T38 103 Z','#b87252')
            s.path('M47 155 H80 Q91 158 86 130 Q83 115 94 116 Q104 116 104 132 V146 Q104 153 118 153 H132',l=red,lw=5)
            s.path('M216 132 q-39 35 -23 55 c19 23 53 -19 8 -17 c-33 0 -7 46 17 13 c17 -25 -28 -18 -24 -46 Q204 112 191 90 L199 72',l=blue,lw=6)
            s.path('M197 37 q-23 26 0 28 q22 -3 0 -28',blue)
            rotulo(105,55,'Sudor',blue,104)
            diagonal(145,48,177,48,blue)
            for y,t,c in ((88,'Epidermis',ink),(137,'Dermis',ink),(214,'Hipodermis',ink)):
                recta(241,y-6,274,y-6,c,2)
                rotulo(342,y,t,c,128)
            panel([('Porción secretora','En profundidad'),('Masa evaporada','90 g y 50 g'),('Diferencia de energía','96 kJ')])
            s.cap('El conducto atraviesa la epidermis y se abre al exterior.')
        elif clave=='anaejes':
            recta(214,43,214,221,'#d9e3ed',2)
            for ang in (0,.5,1.02):
                recta(111,146,111-69*sin(ang),146-69*cos(ang),B[0],14)
            recta(111,146,177,146,blue,16)
            recta(111,146,50,107,blue,16)
            s.dot(111,146,15,white,blue,5)
            s.dot(111,146,5,blue)
            s.path('M65 87 A75 75 0 0 1 178 112',l=red,lw=4)
            diagonal(169,98,179,112,red)
            s.oval(316,121,56,56,B[1])
            s.dot(316,121,54,'none',mint,3)
            s.path('M262 121 C265 92 369 92 370 121 C369 150 264 150 262 121 M316 67 C284 69 284 173 316 175 C346 173 346 67 316 67',l=mint,lw=2)
            for x,y,c in ((394,121,red),(316,36,blue),(253,181,mint)):
                diagonal(316,121,x,y,c)
            for x,t,v,c in ((118,'Bisagra','1 giro',blue),(314,'Esfera','3 giros',mint)):
                rotulo(x,207,t,c,170)
                rotulo(x,232,v,ink,163,19)
            panel([('Humerocubital','1 ángulo'),('Glenohumeral','3 ángulos'),('Cadena ideal','4 coordenadas')])
            s.cap('Los sentidos opuestos de una rotación comparten un eje.')
        elif clave=='anamomento':
            recta(67,111,370,111,'#d4c4a9',24)
            s.dot(67,111,18,white,ink,5)
            s.dot(67,111,5,ink)
            rotulo(65,152,'Eje',ink,65)
            diagonal(107,109,107,43,blue)
            rotulo(175,49,'Flexor',blue,95)
            for x,v,t in ((217,'12 N','0,15 m'),(367,'20 N','0,30 m')):
                diagonal(x,115,x,189,red)
                rotulo(x,218,v,red,75)
                rotulo(x-6,86,t,ink,94,18)
            recta(67,174,107,174,blue,2)
            for x in (67,107):recta(x,166,x,182,blue,2)
            rotulo(95,207,'0,04 m',blue,100)
            panel([('Pesos','6 + 1,8 N·m'),('Brazo del flexor','4 cm'),('Fuerza ideal','195 N')])
            s.cap('La suma de los momentos sobre el codo es cero en equilibrio.')
        elif clave=='anavia':
            rotulo(215,46,'Tramo con mielina y nodos',ink,363)
            recta(42,90,395,90,orange,11)
            for x in (50,140,230,320):
                s.box(x,68,68,44,B[0],21,blue,2)
                recta(x+9,90,x+57,90,orange,8)
            diagonal(126,129,126,100,mint)
            rotulo(127,155,'Nodo',mint,95)
            for y,d,t,c in ((181,78,'12 cm  ·  5 ms',mint),(220,208,'32 cm  ·  9 ms',blue)):
                recta(45,y,45+d,y,c,6)
                s.dot(45+d,y,6,c)
                rotulo(45+d+77,y+6,t,c,145,19)
            panel([('Distancia adicional','0,20 m'),('Tiempo adicional','0,004 s'),('Velocidad','50 m/s')])
            s.cap('La diferencia de latencia elimina el retraso compartido.')
        elif clave=='anacerebelo':
            rotulo(217,48,'Posición final en centímetros')
            recta(238,65,238,169,ink,2)
            for y,t,c,datos in ((95,'A',blue,(-3,3,-2,2)),(158,'B',mint,(-1,1,0,0))):
                recta(88,y,388,y,gray,2)
                rotulo(52,y+8,t,c,42,25)
                for i in range(-3,4):
                    x=238+46*i
                    recta(x,y-5,x,y+5,gray,2)
                for j,a in enumerate(datos):
                    s.dot(238+46*a,y+(10 if j==3 and a==0 else -10 if a==0 else 0),10,c,white,1.5)
            for i in range(-3,4):rotulo(238+46*i,193,str(i+25),ink,41,18)
            banda(238,224,120,'Meta 25',2)
            panel([('Error firmado medio','0 en ambos'),('Distancia media A','2,5 cm'),('Distancia media B','0,5 cm')])
            s.cap('Cada punto es un intento. Dos intentos de B llegan a la meta.')
        elif clave=='anaojo':
            s.path('M300 144 Q351 163 388 197 L376 219 Q342 189 288 167 Z','#f5d17b',orange,2)
            s.dot(223,132,98,'#edf7fe',blue,3)
            s.path('M253 44 A94 94 0 0 1 316 145 M303 181 A94 94 0 0 1 251 221',l=red,lw=8)
            s.path('M142 79 Q93 132 142 184 Q127 132 142 79Z','#c3e6f1',blue,3)
            s.oval(165,132,13,43,'#6bc9c3')
            for y in (109,154):
                recta(40,y,130,y,orange,3)
                recta(130,y,165,132+(y-132)*.68,orange,3)
                recta(165,132+(y-132)*.68,314,132,orange,3)
            for x,y,t,a,b,c in ((103,63,'Lente',165,88,mint),(366,76,'A',315,132,blue),(383,151,'B',310,160,ink),(309,228,'C',287,199,violet)):
                recta(x,y,a,b,c,2)
                s.dot(a,b,5,c)
                s.box(x-35,y-16,70,30,white,4)
                rotulo(x,y+7,t,c,68,20)
            panel([('A · Fóvea','Detalle fino'),('B · Disco óptico','Punto ciego'),('C · Periferia','Luz tenue')])
            s.cap('La lente enfoca la luz. Los fotorreceptores están en la retina.')
        elif clave=='anaoido':
            rotulo(216,48,'Membrana basilar desenrollada')
            s.path('M50 130 L379 79 V186 L50 152 Z','#fdeed6',orange,3)
            recta(50,141,378,141,gray,2)
            for centro,ancho,alto,c in ((118,25,34,blue),(294,38,53,mint)):
                pts=[(x,141-alto*2.718281828**(-((x-centro)/ancho)**2)*cos((x-centro)*.34)) for x in range(51,379,2)]
                cadena(lambda x,y:(x,y),pts,c,3)
            for x,t,c in ((118,'3000 Hz',blue),(294,'400 Hz',mint)):
                rotulo(x,79,t,c,130,20)
            rotulo(84,218,'Base',blue,95)
            rotulo(328,218,'Ápice',mint,96)
            diagonal(145,211,257,211,gray)
            panel([('A · 80 ciclos','400 Hz'),('B · 600 ciclos','3000 Hz'),('Intervalo común','0,20 s')])
            s.cap('El máximo de la frecuencia más alta está más cerca de la base.')
        elif clave=='anagiro':
            s.dot(131,161,30,'#f4d3b7',orange,3)
            for d,c in (('M120 138 C64 -15 274 18 152 149',blue),('M120 175 C-7 170 33 56 129 145',mint),('M148 139 C218 79 263 184 153 163',violet)):
                s.path(d,l=c,lw=14)
                s.path(d,l=white,lw=5)
            s.dot(132,158,14,orange)
            s.dot(149,187,13,gold)
            s.path('M156 194 Q183 236 213 198 Q226 168 194 177 Q175 192 196 200 Q205 200 205 193',l=gray,lw=9)
            for x,y,t,xx,yy,c in ((310,76,'Canales',181,80,blue),(325,141,'Utrículo',132,158,orange),(328,219,'Sáculo',146,187,ink)):
                recta(x-52,y-6,xx,yy,c,2)
                rotulo(x,y,t,ink,132)
            panel([('Arranque del bus','Aceleración lineal'),('Inicio del giro','Cambio angular'),('Inclinación fija','Gravedad')])
            s.cap('Los canales y las máculas responden a cambios distintos.')
        elif clave=='anapulso':
            rotulo(212,48,'P, QRS y dos picos R')
            for x in range(47,407,16):recta(x,80,x,183,'#edf1f6',1)
            for y in range(85,183,16):recta(45,y,396,y,'#edf1f6',1)
            s.path('M42 147 H60 Q72 121 85 147 H105 L110 153 L113 85 L118 166 L124 147 H157 Q183 119 201 147 H266 Q278 121 291 147 H311 L316 153 L319 85 L324 166 L330 147 H358 Q378 119 397 147',l=blue,lw=3)
            for x,t in ((70,'P'),(113,'R'),(319,'R')):
                rotulo(x,115 if t=='P'else 80,t,blue,33,18)
            for x,y,z in ((60,105,182),(113,319,102)):
                for j in (x,y):recta(j,z-5,j,z+5,red,2)
                recta(x,z,y,z,red,2)
            rotulo(215,96,'800 ms',red,113,19)
            rotulo(90,211,'PR',red,89)
            rotulo(252,212,'160 ms',red,103)
            recta(112,204,196,204,red,2)
            panel([('Desde P hasta QRS','160 ms'),('Entre picos R','0,8 s'),('Ritmo del modelo','75 por minuto')])
            s.cap('El ciclo completo se mide entre puntos equivalentes del registro.')
        elif clave=='anasangre':
            for x,h,l,n in ((108,100,'A','58 mL'),(303,84,'B','42 mL')):
                s.box(x-58,206-h*1.45,116,h*1.45,'#ffe9b0',7)
                s.box(x-58,206-42*1.45,116,42*1.45,'#ad3048',7)
                s.path(f'M{x-58} 43 V200 Q{x-58} 207 {x-51} 207 H{x+51} Q{x+58} 207 {x+58} 200 V43',l=ink,lw=3)
                rotulo(x,141-.725*(h-42)+8,n,ink,109)
                rotulo(x,183,'42 mL',white,109)
                rotulo(x,236,l+' · '+str(h)+' mL',ink,147)
            panel([('Rojo · Eritrocitos','42 mL en ambos'),('A · 42 de 100','42 %'),('B · 42 de 84','50 %')])
            s.cap('Se mantiene el volumen de eritrocitos y disminuye el de plasma.')
        elif clave=='anaaire':
            rotulo(219,50,'Seis litros de aire por minuto')
            for y,t,u,v in ((96,'A',4.2,1.8),(161,'B',3,3)):
                rotulo(47,y+8,t,ink,34,24)
                for x,c,a in ((70,mint,u),(70+55*u,blue,v)):
                    s.box(x,y-24,55*a,48,c,6)
                    rotulo(x+27.5*a,y+7,numero(a)+' L',white,55*a-9)
            for x,c,t in ((54,mint,'Alveolar'),(222,blue,'Espacio muerto')):
                s.dot(x,218,9,c)
                txt(x+16,225,t,19,ink,True,161,'start')
            panel([('A · 12 por minuto','500 mL por ciclo'),('B · 20 por minuto','300 mL por ciclo'),('Espacio muerto','150 mL por ciclo')])
            s.cap('Se resta el volumen de conducción en cada ciclo respiratorio.')
        elif clave=='anabolo':
            for i,(x,t,v) in enumerate(((88,1,4),(220,3,12),(350,7,24))):
                y=75+v*3.75
                rotulo(x,46,str(t)+' s',ink,94)
                for m in (-1,1):
                    z=x+29*m
                    s.path(f'M{z} 61 V{y-15} q{-31*m} 14 0 27 V199',l='#df8667',lw=9)
                s.oval(x,y+17,16,13,'#eeb637')
                diagonal(x+46,y-12,x+46,y+20,mint)
                rotulo(x,233,str(v)+' cm',ink,114)
            panel([('Tramo 1','8 cm en 2 s'),('Tramo 2','12 cm en 4 s'),('Rapidez de la onda','4 y 3 cm/s')])
            s.cap('La contracción se desplaza por detrás del contenido.')
        elif clave=='anavellos':
            s.path('M44 200 H87 Q102 200 101 177 V81 C101 22 184 22 184 81 V178 Q184 200 208 200 H231 V231 H44Z','#ffe5cf','#b96148',4)
            s.path('M128 223 V131 Q128 110 141 110 Q155 110 155 131 V223 Z','#9ee0bf',mint,3)
            s.path('M112 225 V87 C112 45 172 45 172 87 V219',l=red,lw=5)
            for k in range(10):
                a=(k/9-1)*pi
                recta(143+47*cos(a),81+47*sin(a),143+53*cos(a),81+53*sin(a),orange,2)
            recta(184,78,254,60,gray,2)
            recta(186,128,254,182,gray,2)
            s.box(247,35,153,178,B[1],14)
            for x in (261,301,341):
                s.box(x,100,38,83,'#f7c0a0',8,'#ad6243',2)
                s.oval(x+19,158,10,14,violet)
                for j in range(5):recta(x+4+j*7,99,x+4+j*7,75,'#ad6243',4)
            rotulo(323,60,'Microvellosidades',ink,146,17)
            rotulo(323,204,'Enterocitos',ink,135,18)
            panel([('Superficie lisa','40 cm²'),('Pliegues y vellosidades','240 cm²'),('Maqueta completa','960 cm²')])
            s.cap('En verde, un vaso quilífero. En rojo, una red capilar simplificada.')
        elif clave=='anatiroides':
            for y,t,i in ((51,'Hipotálamo',0),(132,'Adenohipófisis',1),(214,'Tiroides',3)):
                banda(160,y,202,t,i)
            for y,t in ((71,'TRH'),(153,'TSH')):
                diagonal(116,y+4,116,y+35,mint)
                rotulo(200,y+27,t+'  +',mint,110)
            s.path('M265 214 H345 V51 H282 M345 131 H283',l=red,lw=4)
            for y in (51,131):
                recta(281,y-12,281,y+12,red,4)
                rotulo(307,y-8,'−',red,32,26)
            rotulo(303,182,'T4 y T3',ink,74,19)
            panel([('Hacia la hipófisis','TRH'),('Hacia la tiroides','TSH'),('Retroalimentación','Negativa')])
            s.cap('Las barras rojas indican inhibición. Las flechas verdes, estímulo.')
        elif clave=='analinfa':
            rotulo(218,50,'Balance de líquido en dos horas')
            for y,c,n,a,b in ((104,blue,'1 h','15','+3'),(191,mint,'2 h','21','−3')):
                rotulo(59,y+6,n,ink,49)
                rotulo(127,y-7,'18 mL',blue,89,18)
                diagonal(93,y+8,165,y+8,blue)
                banda(226,y+6,100,b+' mL',1 if c==mint else 0)
                rotulo(340,y-7,a+' mL',mint,96,18)
                diagonal(286,y+8,379,y+8,mint)
            rotulo(226,237,'Cambio por hora',ink,194,18)
            panel([('Entrada total','36 mL'),('Salida total','36 mL'),('Cambio acumulado','0 mL')])
            s.cap('Una reserva constante al final no implica ausencia de flujo.')
        else:
            raise ValueError('Gráfico de anatomía desconocido '+clave)
    elif clave.startswith('mx'):
        tarjeta(18,16,402,236)
        def rotulo(x,y,t,c=ink,w=365,tam=21):
            txt(x,y,t,tam,c,True,w)
        def cuadro(titulos,filas):
            for fila,celdas in enumerate([titulos]+list(filas)):
                for col,v in enumerate(celdas):
                    x=30+125*col
                    h=214/len([titulos]+list(filas))
                    y=28+h*fila
                    s.box(x,y,120,h-5,A[col]if not fila else B[col],8)
                    s.lines(x+60,y+h/2-2,v,110,h-9,21,white if not fila else ink,n=2)
        def proporcion(titulo,a,b,la,lb,sub):
            rotulo(219,56,titulo)
            long=352*a/(a+b)
            for x,w,c,t,v in ((43,long,blue,la,a),(43+long,352-long,mint,lb,b)):
                s.box(x,94,w,55,c,5)
                rotulo(x+w/2,128,numero(round(v*100/(a+b),1))+' %',white,w-5)
                rotulo(min(337,max(99,x+w/2)),179,t,c,max(110,w-16),19)
            rotulo(219,222,sub,ink,360,20)
        def cambio(titulo,casos):
            rotulo(218,53,titulo)
            mayor=max(abs(u[1]) for u in casos)
            for i,(nombre,valor,etiqueta) in enumerate(casos):
                y=92+i*54
                rotulo(99,y+7,nombre,ink,127,19)
                a=104*valor/mayor
                c=red if a<0 else mint
                s.box(274+min(a,0),y-13,abs(a),26,c,4)
                rotulo(211 if a>=0 else 341,y+7,etiqueta,c,94,19)
            recta(274,70,274,222,ink,2.5)
        if clave=='mxgasto':
            cuadro(('Perú','Gasto','Signo'),[('Interno','628 305','+'),('Exporta','160 759','+'),('Importa','183 356','−')])
            panel([('Demanda interna','628 305'),('Saldo externo real','−22 597'),('PBI por gasto','605 708')])
            s.cap('BCRP · Perú, 2025 · Millones de soles a precios de 2007')
        elif clave=='mxstock':
            cuadro(('Inversión','2024','2025'),[('Fija','144 416','157 479'),('Cambio de inventario','−16 200','−12 513'),('Total','128 216','144 966')])
            panel([('Cambio de la fija','+13 063'),('Menor desacumulación','+3687'),('Incremento total','+16 750')])
            s.cap('BCRP · La menor caída de inventarios aporta al incremento total.')
        elif clave=='mxsectores':
            proporcion('Reparto del aumento de 20 090',3688,16402,'Primarios','No primarios','Proporción del cambio total')
            panel([('Aporte primario','0,63 puntos'),('Aporte no primario','2,80 puntos'),('Crecimiento','3,43 %')])
            s.cap('BCRP · Perú, 2024 a 2025 · Se usa un mismo denominador.')
        elif clave=='mxpersona':
            cuadro(('Serie','2024','2025'),[('S/ por persona','17 204,6','17 633,3'),('PBI real','+3,5 %','+3,4 %'),('Población','+0,9 %','+0,9 %')])
            panel([('Cambio por persona','S/ 428,7'),('Base de comparación','S/ 17 204,6'),('Variación real','+2,5 %')])
            s.cap('BCRP · Producto real por habitante en soles de 2007')
        elif clave=='mxprecios':
            cuadro(('Perú','2024','2025'),[('Nominal','1 109 216','1 213 905'),('Real','585 618','605 708'),('Deflactor','189,41','200,41')])
            panel([('Año base','2007 = 100'),('Cambio en el índice','11 puntos'),('Cambio relativo','5,81 %')])
            s.cap('PBI nominal y real en millones de soles. Deflactor calculado.')
        elif clave=='mxingreso':
            cambio('Ajustes sobre el PBI de 2024',[('Renta',-35989,'−35 989'),('Intercambio',56054,'+56 054'),('Transferencias',16261,'+16 261')])
            panel([('PBI','585 618'),('Suma redondeada','621 944'),('Agregado publicado','621 945')])
            s.cap('BCRP · El total se redondea después de agregar las cifras.')
        elif clave=='mxcuenta':
            cuadro(('Bienes','Servicios','Subtotal'),[('35 433','−8230','27 203'),('Primario','Secundario','Ingresos'),('−23 104','7906','−15 198')])
            panel([('Intercambio','27 203'),('Ingresos netos','−15 198'),('Cuenta corriente','12 005')])
            s.cap('BCRP · Balanza de pagos del Perú, 2025 · Millones de dólares')
        elif clave=='mxremesas':
            proporcion('Ingreso secundario en 2025',5299,2607,'Remesas','Resto neto','5299 + 2607 = 7906 millones de dólares')
            panel([('Remesas en 2024','4934 millones'),('Remesas en 2025','5299 millones'),('Crecimiento anual','7,40 %')])
            s.cap('BCRP · Las remesas del exterior ya integran el ingreso secundario.')
        elif clave=='mxintercambio':
            cuadro(('Índices','2024','2025'),[('Exportar','169,6','199,3'),('Importar','124,6','122,2'),('Relación','136,1','163,1')])
            panel([('Base común','2007 = 100'),('Cambio del índice','27 puntos'),('Variación anual','19,8 %')])
            s.cap('BCRP · El índice compara precios, no volúmenes de comercio.')
        elif clave=='mxreservas':
            cuadro(('Rubro','2024','2025'),[('Resultado','7054','7855'),('Valuación','900','3373'),('Variación','7954','11 228')])
            panel([('Cambio del resultado','+801'),('Cambio de valuación','+2473'),('Diferencia total','+3274')])
            s.cap('BCRP · Variación de las reservas en millones de dólares')
        elif clave=='mxprimario':
            cuadro(('Balance','2024','2025'),[('Primario','−19 730','−7196'),('Intereses','18 532','19 230'),('Económico','−38 262','−26 426')])
            panel([('Mejora primaria','+12 534'),('Gasto de intereses','+698'),('Mejora económica','+11 836')])
            s.cap('BCRP · Sector público no financiero en millones de soles')
        elif clave=='mxdeuda':
            cuadro(('Rubro','2024','2025'),[('Pasivos','32,0 %','30,1 %'),('Activos','8,6 %','7,4 %'),('Deuda neta','23,4 %','22,7 %')])
            panel([('Razón de pasivos','−1,9 puntos'),('Razón de activos','−1,2 puntos'),('Razón de deuda neta','−0,7 puntos')])
            s.cap('BCRP · Las tres razones están expresadas respecto al PBI.')
        elif clave=='mxmoneda':
            proporcion('Crédito privado según moneda',78.07,21.93,'Nacional','Extranjera','Razón sobre el crédito total del cuadro')
            panel([('Crédito en divisas','7,85746 % del PBI'),('Crédito total','35,82371 % del PBI'),('Participación','21,93 %')])
            s.cap('BCRP · Perú, 2025 · Porcentaje sobre el crédito total de la serie')
        elif clave=='mxtasa':
            rotulo(219,54,'Poder de compra al cabo de un año')
            rotulo(218,107,'1,045',blue,246,34)
            recta(100,122,334,122,ink,3)
            rotulo(218,162,'1,0311',mint,246,34)
            rotulo(218,218,'Factor real esperado ≈ 1,01348',ink,342,22)
            panel([('Tasa nominal supuesta','4,50 %'),('Inflación esperada','3,11 %'),('Rendimiento real','1,35 %')])
            s.cap('Ejercicio con la expectativa a doce meses de noviembre de 2026')
        elif clave=='mxrondas':
            rotulo(217,49,'Primeras cinco rondas del modelo')
            for i,v in enumerate((80,40,20,10,5)):
                x=74+i*71
                s.box(x-25,202-1.35*v,50,1.35*v,blue if i==0 else mint,3)
                rotulo(x,194-1.35*v,str(v),ink,60)
                rotulo(x,229,'R'+str(i+1),gray,54,18)
            recta(38,203,395,203,gray,2)
            panel([('Impulso ficticio','S/ 80 millones'),('Fracción inducida','0,50'),('Suma límite','S/ 160 millones')])
            s.cap('Cada ronda aporta la mitad del monto de la anterior.')
        else:
            raise ValueError('Gráfico macroeconómico desconocido '+clave)
    elif clave.startswith('mf'):
        tarjeta(18,16,402,236)
        def rotulo(x,y,t,c=ink,w=365,tam=21):
            txt(x,y,t,tam,c,True,w)
        def cuadro(titulos,filas):
            for fila,celdas in enumerate([titulos]+list(filas)):
                for col,v in enumerate(celdas):
                    x=30+125*col
                    h=214/len([titulos]+list(filas))
                    y=28+h*fila
                    s.box(x,y,120,h-5,A[col]if not fila else B[col],8)
                    s.lines(x+60,y+h/2-2,v,110,h-9,20,white if not fila else ink,n=2)
        def calendario(titulo,fechas,montos,colores,nota):
            rotulo(218,50,titulo)
            paso=355/len(fechas)
            recta(42,150,391,150,gray,3)
            for i,(t,m,c) in enumerate(zip(fechas,montos,colores)):
                x=218+paso*(i-(len(fechas)-1)/2)
                if m:
                    rotulo(x,90,m,c,paso-5,22)
                    diagonal(x,144,x,104,c)
                s.dot(x,150,6,c)
                rotulo(x,182,t,ink,paso-3,18)
            rotulo(218,227,nota,blue,362,19)
        def recuadro(x,y,w,t,v,c):
            s.box(x,y,w,64,B[c],10)
            rotulo(x+w/2,y+23,t,A[c],w-10,18)
            rotulo(x+w/2,y+50,v,ink,w-10,23)
        if clave=='mftasas':
            cuadro(('2026','Octubre','Noviembre'),[('Activa','17,0 %','17,2 %'),('Pasiva','2,0 %','2,0 %'),('Brecha','15,0 pp','15,2 pp')])
            panel([('Unidad de la tasa','% efectivo anual'),('Cambio de brecha','+0,2 puntos'),('Puntos básicos','+20 pb')])
            s.cap('BCRP · Tasas en soles, observadas en cada mes')
        elif clave=='mfnominal':
            rotulo(218,48,'Interés acumulado en soles')
            for i in range(5):
                x=69+74*i
                ganancia=10000*(1.03**i-1)
                h=ganancia*.094
                s.box(x-22,196-h,44,h,A[i%3],6)
                rotulo(x,188-h,str(round(ganancia)),ink,69,17)
                rotulo(x,224,'T'+str(i),gray,59,18)
            recta(35,196,402,196,gray,2)
            panel([('Tasa nominal anual','12 %'),('Cada trimestre','3 %'),('Efectiva anual','12,550881 %')])
            s.cap('S/ 10 000 por cuatro trimestres al 3 %')
        elif clave=='mfreal':
            rotulo(218,50,'La misma canasta de consumo')
            recuadro(38,78,150,'Dinero al cierre','S/ 10 556',0)
            recuadro(248,78,151,'Valor real','S/ 10 400',1)
            diagonal(195,112,239,112,mint)
            rotulo(218,177,'Dividir entre 1,015',blue)
            rotulo(218,222,'Medido a precios del inicio del año.',gray,359,18)
            panel([('Aumento en soles','5,56 %'),('Variación del IPC','1,5 %'),('Rendimiento real','4 %')])
            s.cap('El mismo saldo expresado a precios del inicio')
        elif clave=='mfdescuento':
            rotulo(218,50,'Dos anticipos de una factura')
            recuadro(127,63,182,'Vence en 60 días','S/ 10 200',0)
            diagonal(158,131,116,161,blue)
            diagonal(278,131,320,161,mint)
            recuadro(36,171,162,'Comercial','S/ 9996',1)
            recuadro(240,171,162,'Racional','S/ 10 000',2)
            panel([('Plazo en años','60 / 360'),('Descuento comercial','S/ 204'),('Descuento racional','S/ 200')])
            s.cap('La tasa comercial se aplica al valor nominal')
        elif clave=='mffocal':
            rotulo(218,47,'Todo al final del mes 2')
            rotulo(89,91,'S/ 3000',blue,108)
            rotulo(345,91,'S/ 4410',red,105)
            diagonal(67,118,147,118,blue)
            diagonal(369,118,188,118,red)
            for x,t in ((67,'Mes 1'),(168,'Mes 2'),(269,'Mes 3'),(370,'Mes 4')):
                s.dot(x,118,5 if x!=168 else 8,gray if x==269 else ink)
                rotulo(x,155,t,gray,108,18)
            s.box(58,177,321,54,B[1],12)
            rotulo(218,211,'3150 + 4000 = 7150',ink,302,24)
            panel([('Un mes adelante','× 1,05'),('Dos meses atrás','÷ 1,1025'),('Fecha focal','Mes 2')])
            s.cap('Los dos pagos se expresan en la misma fecha')
        elif clave=='mfvencida':
            calendario('Aportes vencidos en soles',('Inicio','Mes 1','Mes 2','Mes 3'),('','500','500','500'),(gray,blue,mint,red),'Con interés por 2, 1 y 0 periodos')
            panel([('Capital aportado','S/ 1500'),('Interés al mes 3','S/ 30,20'),('Saldo disponible','S/ 1530,20')])
            s.cap('El primer depósito genera dos meses de interés')
        elif clave=='mfanticipada':
            rotulo(218,48,'Tres pagos y una fecha de retiro')
            for i in range(4):
                x=163+72*i
                rotulo(x,80,'t = '+str(i),gray,63,16)
                recta(x,95,x,181,gray,1)
            for y,t,a,c in ((114,'Al inicio',0,mint),(172,'Al cierre',1,blue)):
                rotulo(79,y+6,t,c,93,18)
                for i in range(a,a+3):
                    x=163+72*i
                    s.box(x-28,y-17,56,34,c,7)
                    rotulo(x,y+7,'400',white,48,18)
            rotulo(218,229,'Al inicio, cada pago gana un mes más.',gray,365,18)
            panel([('Pagos al cierre','S/ 1261'),('Pagos al inicio','S/ 1324,05'),('Diferencia','S/ 63,05')])
            s.cap('Los dos calendarios se valoran en el mes 3')
        elif clave=='mfcosto':
            cuadro(('Oferta','Neto hoy','Al año'),[('A','4900','5488'),('B','5000','5550')])
            panel([('Costo de A','12 % anual'),('Costo de B','11 % anual'),('Diferencia','1 punto')])
            s.cap('Cada pago se compara con los soles recibidos')
        elif clave=='mfcapital':
            cuadro(('Mes','Capital','Interés'),[('1','2000','120'),('2','2000','80'),('3','2000','40')])
            panel([('Primera cuota','S/ 2120'),('Segunda cuota','S/ 2080'),('Última cuota','S/ 2040')])
            s.cap('La amortización es fija y el interés disminuye')
        elif clave=='mfprepago':
            rotulo(218,47,'Intereses futuros en soles')
            for i,(v,t,c) in enumerate(((120,'Sin prepago',blue),(84,'Con prepago',mint))):
                y=75+60*i
                w=v*1.61
                rotulo(92,y+22,t,ink,119,18)
                s.box(165,y,w,30,c,7)
                rotulo(165+w/2,y+22,str(v),white,97,20)
            rotulo(218,218,'120 − 84 = 36 soles menos',ink,350,21)
            panel([('Saldo anterior','S/ 3000'),('Prepago de hoy','S/ 900'),('Nuevo saldo','S/ 2100')])
            s.cap('El prepago y el ahorro son importes distintos')
        elif clave=='mfgracia':
            cuadro(('Saldo','Parcial','Total'),[('Mes 0','5000','5000'),('Mes 1','5000','5100'),('Mes 2','5000','5202')])
            panel([('Tasa mensual','2 %'),('Salidas en A','S/ 200'),('Salidas en B','S/ 0')])
            s.cap('Evolución de la deuda bajo dos tipos de gracia')
        elif clave=='mfbono':
            calendario('Pagos del emisor al inversionista',('Hoy','Año 1','Año 2'),('','S/ 80','S/ 1080'),(gray,blue,mint),'El segundo cobro incluye el nominal.')
            panel([('Tasa de cupón','8 %'),('Tasa de valoración','10 %'),('Precio de hoy','S/ 965,29')])
            s.cap('El precio es la suma de los cobros descontados')
        elif clave=='mfcompra':
            rotulo(218,49,'Costos de compra a valor de hoy')
            recuadro(34,75,112,'Equipo','8000',0)
            recuadro(163,75,112,'Mantener','1000',1)
            recuadro(292,75,112,'Reventa','2000',2)
            rotulo(218,178,'8000 + 1000 − 2000',ink,352,24)
            rotulo(218,223,'S/ 7000',mint,350,29)
            panel([('Comprar','S/ 7000'),('Alquilar','S/ 7200'),('Diferencia de hoy','S/ 200')])
            s.cap('La recuperación por reventa reduce el costo')
        elif clave=='mfaequiv':
            rotulo(218,49,'Reposiciones en seis años')
            for i in range(7):
                x=83+49*i
                rotulo(x,80,str(i),gray,46,18)
                recta(x,93,x,195,gray,1)
            for y,t,a,c in ((114,'A',2,blue),(174,'B',3,mint)):
                rotulo(49,y+7,t,c,46,21)
                for i in range(0,6,a):
                    x=83+49*i
                    s.box(x+1,y-18,49*a-2,36,c,6)
                    rotulo(x+49*a/2,y+7,str(a)+' años',white,49*a-9,18)
            rotulo(218,228,'Cada bloque representa un ciclo.',gray,350,18)
            panel([('Costo anual de A','S/ 12 100'),('Costo anual de B','S/ 13 310'),('Diferencia anual','S/ 1210')])
            s.cap('Comparar el costo del mismo servicio por año')
        elif clave=='mftir':
            rotulo(218,47,'VAN en soles según la tasa')
            def punto(t,v):
                return 46+17.2*(t-5),121-v*10
            recta(43,121,397,121,gray,2)
            for t in (5,10,15,20,25):
                x,y=punto(t,0)
                recta(x,118,x,125,ink,2)
                rotulo(x,237,str(t)+' %',gray,61,17)
            def valor(t):
                f=1+t/100
                return -1000+2300/f-1320/f**2
            cadena(punto,[(i/10,valor(i/10))for i in range(50,251)],blue,4)
            for tasa in (10,20):
                circulo(punto,tasa,0,red,7)
            circulo(punto,15,valor(15),mint,7)
            rotulo(218,86,'+1,89',mint,94,19)
            rotulo(68,104,'0',gray,30,17)
            panel([('Primera raíz','10 %'),('Segunda raíz','20 %'),('VAN al 15 %','S/ 1,89')])
            s.cap('La curva cruza dos veces la línea de VAN cero')
        else:
            raise ValueError('Gráfico financiero desconocido '+clave)
    elif clave.startswith('nu'):
        tarjeta(18,16,402,236)
        def rotulo(x,y,t,c=ink,w=362,tam=21):
            txt(x,y,t,tam,c,True,w)
        def columnas(titulo,datos,maximo,unidad=''):
            rotulo(219,47,titulo)
            paso=345/len(datos)
            recta(39,194,398,194,gray,2)
            for j,(rot,v) in enumerate(datos):
                alto=v/maximo*112
                x=219+paso*(j-(len(datos)-1)/2)
                ancho=min(78,paso*.68)
                s.box(x-ancho/2,194-alto,ancho,alto,A[j%5],4)
                rotulo(x,186-alto,numero(v)+unidad,A[j%5],paso-4,20)
                rotulo(x,222,rot,ink,paso-4,20)
        def matriz(filas):
            alto=214/len(filas)
            for j,fila in enumerate(filas):
                for k,t in enumerate(fila):
                    x=29+127*k
                    y=28+alto*j
                    s.box(x,y,123,alto-4,A[k] if not j else B[k],7)
                    s.lines(x+61,y+alto/2-2,t,116,alto-9,20,white if not j else ink,n=2)
        def partes(y,izq,der,porcion,color=blue):
            s.box(42,y,354,23,B[1],6)
            s.box(42,y,354*porcion,23,color,6)
            txt(43,y-10,izq,19,color,True,197,'start')
            txt(395,y-10,der,19,mint,True,147,'end')
        if clave=='nuseca':
            rotulo(219,49,'Agua y sólidos en 100 g de quinua')
            partes(103,'A53 · 79 g de agua','21 g secos',.79)
            partes(184,'A54 · 11,5 g de agua','88,5 g secos',.115)
            panel([('Proteína por 100 g','de materia seca'),('A53 · Cocida','13,3 g'),('A54 · Grano','15,4 g')])
            s.cap('La base seca excluye el agua de la masa de referencia')
        elif clave=='nufibra':
            rotulo(219,49,'40 g de kiwicha · A1')
            partes(111,'Disponibles','Fibra',23.92/27.64)
            rotulo(160,163,'23,92 g',blue)
            rotulo(357,163,'3,72 g',mint,103)
            recta(42,183,396,183)
            for x in (42,396):
                recta(x,175,x,183)
            rotulo(219,217,'27,64 g de carbohidratos totales')
            panel([('Porción sobre 100 g','40 ÷ 100 = 0,4'),('Disponibles','59,8 × 0,4'),('Fibra','9,3 × 0,4')])
            s.cap('Las dos fracciones ya están incluidas en el total')
        elif clave=='nuenergia':
            rotulo(219,51,'Anchoveta · E18')
            for j,(base,coef) in enumerate([('19,1 g','× 4,27'),('8,2 g','× 9,02')]):
                x=128+j*180
                s.box(x-80,74,160,79,B[j],12)
                rotulo(x,107,base,A[j])
                rotulo(x,136,coef,ink,144)
                diagonal(x,158,x,186,A[j])
                rotulo(x,216,['81,557 kcal','73,964 kcal'][j],A[j],156)
            panel([('Aporte combinado','155,521 kcal'),('Valor redondeado','156 kcal'),('Con factores 4 y 9','150,2 kcal')])
            s.cap('Factores específicos de Atwater por grupo de alimento')
        elif clave=='nunitrogeno':
            rotulo(219,51,'Nitrógeno total · 1,2 g')
            for j,(grupo,factor,proteina) in enumerate([('Arroz pilado','5,95','7,14 g'),('Lácteo','6,38','7,656 g')]):
                x=124+j*185
                diagonal(219,67,x,100,A[j])
                tarjeta(x-83,109,166,121,B[j])
                rotulo(x,141,grupo,A[j],158)
                rotulo(x,174,'× '+factor)
                rotulo(x,211,proteina,A[j])
            panel([('Componente','Proteína'),('Factores del INS','Tabla 5'),('Diferencia','0,516 g')])
            s.cap('El grupo de alimento define el factor de conversión')
        elif clave=='numezcla':
            rotulo(219,50,'Porciones cocidas')
            partes(102,'Quinua · 150 g','Pallar · 100 g',.6)
            partes(186,'Proteína · 4,2 g','7,7 g',4.2/11.9)
            panel([('Masa final','250 g'),('Proteína total','11,9 g'),('Por cada 100 g','4,76 g')])
            s.cap('La masa y el aporte de proteína tienen distintos repartos')
        elif clave=='nufalta':
            matriz([['Alimento','Masa','Vitamina C'],['C40','200 g','97,4 mg'],['E50','100 g','Sin dato']])
            panel([('Masa evaluable','200 de 300 g'),('Cobertura por masa','66,7 %'),('Cobertura por filas','50 %')])
            s.cap('La viñeta señala una ausencia de información')
        elif clave=='nuestrato':
            columnas('Aguadito de pollo · kcal por 100 g',list(zip('ABCDE',[38,43,45,41,45])),45)
            panel([('Preparación','SE1'),('Rango','7 kcal'),('Media simple','42,4 kcal')])
            s.cap('Una misma preparación en cinco estratos de la muestra')
        elif clave=='nuescala':
            matriz([['Ingrediente','4 porciones','36 porciones'],['Pollo','0,5 kg','4,5 kg'],['Arroz','1,75 tazas','15,75 tazas'],['Arveja','0,75 tazas','6,75 tazas']])
            panel([('Cocina universitaria','Arroz con pollo'),('Escala','36 ÷ 4 = 9'),('Control posterior','Rendimiento')])
            s.cap('Escala las cantidades, conserva las unidades originales')
        elif clave=='nutara':
            for j,(bruto,neto) in enumerate([(275,195),(282,202),(283,203)]):
                x=100+119*j
                rotulo(x,51,str(bruto)+' g',gray,108)
                s.path('M%d 75 l10 51 h68 l10 -51Z'%(x-44),B[j],A[j],3)
                s.path('M%d 83 q32 -3 19 23 q-5 8 -23 7'%(x+45),'none',A[j],3)
                rotulo(x,110,'−80 g',A[j],68,17)
                s.box(x-51,145,102,64,ink,9)
                rotulo(x,185,str(neto)+' g',white,90)
                rotulo(x,233,'Neto '+str(j+1),gray,105,17)
            panel([('Tara común','80 g'),('Media neta','200 g'),('Rango','8 g')])
            s.cap('Descuenta el recipiente una sola vez en cada pesada')
        elif clave=='nusodio':
            matriz([['Base','A','B'],['Porción','85 mg','108 mg'],['100 g','425 mg','360 mg'],['Envase','255 mg','432 mg']])
            panel([('Masa de A','3 × 20 g'),('Masa de B','4 × 30 g'),('Mayor concentración','Producto A')])
            s.cap('El orden cambia al pasar de 100 g al envase completo')
        elif clave=='nuvitamina':
            rotulo(219,51,'Camu-camu · C9')
            for j in range(8):
                x=84+89*(j%4)
                y=98+59*(j//4)
                s.dot(x,y,25,B[2] if j else violet)
                rotulo(x,y+7,str(j+1),violet if j else white,41)
            rotulo(219,223,'12,5 g son un octavo de 100 g')
            panel([('Referencia','2 780 mg'),('Una octava parte','347,5 mg'),('Equivalencia','0,3475 g')])
            s.cap('La cifra cambia con la unidad y la cantidad se conserva')
        elif clave=='nucanasta':
            matriz([['Rubro','Inicio','Final'],['Frutas','S/ 40','S/ 47,20'],['Pan y cereales','S/ 30','S/ 33,30'],['Pescados y mariscos','S/ 50','S/ 50,50']])
            panel([('Canasta inicial','S/ 120'),('Costo actualizado','S/ 131'),('Variación','+9,17 %')])
            s.cap('Escenario con las tasas del INEI para 2023')
        elif clave=='nurecuerdo':
            rotulo(219,51,'Estimaciones en gramos por día')
            for i,(n,a,b) in enumerate([('A',100,120),('B',150,130)]):
                y=94+67*i
                rotulo(51,y+7,n)
                xa=87+4.7*(a-95)
                xb=87+4.7*(b-95)
                diagonal(xa,y,xb,y,A[i])
                s.dot(xa,y,7,A[i])
                rotulo(xa,y-13,str(a),A[i])
                rotulo(xb,y-13,str(b),A[i])
                rotulo(360,y+7,['+20','−20'][i],A[i],66)
            rotulo(219,221,'Recordatorios a cuestionario',gray)
            panel([('Media diaria','125 g'),('Diferencia media','0 g'),('Media absoluta','20 g')])
            s.cap('Las discrepancias opuestas se compensan en la media')
        elif clave=='nuvigilancia':
            rotulo(219,50,'SIEN-HIS · Enero a junio de 2026')
            rotulo(219,87,'Con determinación de hemoglobina',gray)
            s.box(40,108,358,42,B[0],8)
            s.box(40,108,358*102250/460881,42,blue,8)
            rotulo(80,135,'22,2 %',white,72,18)
            rotulo(219,188,'102 250 casos de 460 881')
            rotulo(219,218,'Adolescentes de 12 a 17 años',gray)
            panel([('Fuente','Registro HIS'),('Numerador','102 250'),('Denominador','460 881')])
            s.cap('La base del cálculo corresponde al indicador observado')
        elif clave=='nuregion':
            matriz([['Registro','Ica','Piura'],['Evaluados','6 785','35 085'],['Casos','2 084','9 048'],['Proporción','30,7 %','25,8 %']])
            panel([('Más casos','Piura'),('Proporción mayor','Ica'),('Diferencia','4,9 puntos')])
            s.cap('Adolescentes con determinación de hemoglobina · 2026')
        elif clave=='nucausal':
            rotulo(219,50,'Elecciones en la encuesta simulada')
            for i,(r,a,b) in enumerate([('Revisa el aviso',84,120),('No lo revisa',40,80)]):
                y=97+78*i
                txt(41,y,r,20,ink,True,228,'start')
                txt(395,y,str(a)+' de '+str(b),20,A[i],True,121,'end')
                s.box(40,y+11,355,23,B[i],7)
                s.box(40,y+11,355*a/b,23,A[i],7)
            panel([('Proporciones','70 % y 50 %'),('Razón','1,4'),('Diferencia','20 puntos')])
            s.cap('La asociación observada deja abierta la pregunta causal')
        else:
            raise ValueError('Gráfico de nutrición desconocido '+clave)
    elif clave.startswith('ep'):
        tarjeta(18,16,402,236)
        if clave=='epmedicion':
            bandas([('Medición alta','14,6 %',.146),('Diagnóstico referido','10,8 %',.108)])
            panel([('INEI · 2025','15 años a más'),('Diferencia','3,8 puntos'),('Coincidencias','Falta el cruce')])
            s.cap('Los totales por separado admiten varios cruces posibles')
        elif clave=='epcobertura':
            for i,(ancho,etiqueta) in enumerate([(350,'25 000 personas'),(294,'1300 con diagnóstico'),(219,'871 con tratamiento')]):
                s.box(219-ancho/2,34+72*i,ancho,49,A[i],11)
                rotular(219,66+72*i,etiqueta,white,ancho-15,22)
                if i!=2:recta(219,85+72*i,219,101+72*i,gray,3)
            panel([('Diagnóstico','5,2 % del total'),('Tratamiento','67 % del grupo'),('En el ejemplo','3,484 % del total')])
            s.cap('La segunda proporción se calcula dentro del subgrupo')
        elif clave=='eprespuesta':
            cuadricula([('Unidad','Base','Completas'),('Viviendas','36 750','35 606'),('Personas','36 260','32 700')])
            panel([('Viviendas','96,89 %'),('Personas','90,18 %'),('ENDES 2025','Razones brutas')])
            s.cap('Una vivienda puede reunir a varias personas elegibles')
        elif clave=='eppeso':
            bandas([('Zona 1 · 10 de 50','20 %',.2),('Zona 2 · 30 de 50','60 %',.6),('Con ponderación','28 %',.28)])
            panel([('Sin pesos','40 de 100'),('Con pesos 80 y 20','1400 de 5000'),('Cambio','−12 puntos')])
            s.cap('La primera zona representa el 80 % de la población')
        elif clave=='eprp':
            bandas([('Viaje largo','36 de 120',.3),('Viaje corto','48 de 240',.2)])
            panel([('Prevalencias','30 % y 20 %'),('Razón','30 / 20 = 1,5'),('Diferencia','10 puntos')])
            s.cap('El grupo más numeroso puede tener menor prevalencia')
        elif clave=='epmomios':
            cuadricula([('Grupo','Con viaje largo','Sin viaje largo'),('Casos','30','20'),('Controles','25','50')])
            panel([('Momios en casos','30 / 20 = 1,5'),('En controles','25 / 50 = 0,5'),('Razón de momios','1,5 / 0,5 = 3')])
            s.cap('Compara la exposición de casos y controles independientes')
        elif clave=='eptiempo':
            rotular(219,49,'Meses en observación')
            for j,(mes,rot) in enumerate([(12,'Cierre'),(9,'Evento'),(6,'Traslado'),(3,'Evento')]):
                y=86+42*j
                s.box(45,y-12,219,22,B[j],5)
                s.box(45,y-12,219*mes/12,22,A[j],5)
                rotular(322,y+6,str(mes)+' · '+rot,ink,115,18)
            panel([('Tiempo total','30 personas-mes'),('En años','2,5 personas-año'),('Por 100 personas-año','80 eventos')])
            s.cap('Suma el tiempo de cada trayectoria hasta su salida')
        elif clave=='epperdida':
            bandas([('Límite inferior','34 / 200 = 17 %',.17),('Casos completos','34 / 170 = 20 %',.20),('Límite superior','64 / 200 = 32 %',.32)])
            panel([('Con información','170 de 200'),('Desconocidos','30 resultados'),('Rango posible','17 % a 32 %')])
            s.cap('Los extremos asignan cero o treinta eventos adicionales')
        elif clave=='epdirecto':
            cuadricula([('Tasa por mil','70 %','30 %'),('Lugar A','2','12'),('Lugar B','3','15')])
            panel([('A con los pesos','5 por mil'),('B con los pesos','6,6 por mil'),('B menos A','1,6 por mil')])
            s.cap('Se aplican las mismas proporciones de edad a cada distrito')
        elif clave=='epindirecto':
            cuadricula([('Habitantes','Por mil','Esperados'),('8000','2','16'),('2000','12','24')])
            panel([('Esperados','16 + 24 = 40'),('Observados','50 eventos'),('Razón','50 / 40 = 1,25')])
            s.cap('Las tasas externas se aplican a los grupos de edad locales')
        elif clave=='epsimpson':
            cuadricula([('Consulta','A','B'),('Sencilla','9 de 10','72 de 90'),('Compleja','36 de 90','3 de 10'),('Total','45 %','75 %')])
            panel([('Mismos pesos','50 % y 50 %'),('A con ajuste','65 %'),('B con ajuste','55 %')])
            s.cap('La dificultad tiene un peso distinto en cada servicio')
        elif clave=='epescala':
            cuadricula([('Sede','Sin aviso','Con aviso'),('A','20 %','10 %'),('B','8 %','4 %')])
            panel([('Brecha en A','10 puntos'),('Brecha en B','4 puntos'),('Razón en ambas','0,5')])
            s.cap('Una misma razón admite reducciones absolutas diferentes')
        elif clave=='epprecision':
            rotular(219,49,'Intervalo normal ilustrativo')
            recta(51,139,387,139,gray,2)
            recta(82,139,356,139,mint,7)
            for j,(pos,v) in enumerate([(82,'8,9'),(219,'11,7'),(356,'14,5')]):
                recta(pos,121,pos,157,A[j],3)
                s.dot(pos,139,9,A[j],white,2)
                rotular(pos,105,v,A[j],92,23)
            rotular(219,204,'Por mil nacidos vivos',gray)
            panel([('Coeficiente','12,1 %'),('Error estándar','1,42 por mil'),('Margen aproximado','2,77 por mil')])
            s.cap('El cálculo parte de cifras redondeadas del informe')
        elif clave=='epsuperv':
            cuadricula([('Edad','Supervivencia'),('Primer mes','0,990'),('1 a 2 meses','0,997'),('3 a 5 meses','0,998'),('6 a 11 meses','0,999')])
            panel([('Producto ilustrativo','0,98407'),('Complemento','0,01593'),('Por mil','15,9')])
            s.cap('El cálculo combina probabilidades condicionales ficticias')
        elif clave=='epdistrito':
            bandas([('Positiva','216',216/1893),('Valor cero','830',830/1893),('Sin valor directo','847',847/1893)])
            panel([('Informe del INEI','1893 distritos'),('Con datos directos','1046 distritos'),('Sin estimación directa','44,7 %')])
            s.cap('Los mapas distritales también usan estimaciones de modelos')
        elif clave=='epdid':
            rotular(219,44,'Infracciones por cada 100')
            for i,(a,b)in enumerate([(18,11),(15,12)]):
                y=74+15*(18-a)
                z=74+15*(18-b)
                recta(101,y,321,z,A[i],4)
                s.dot(101,y,7,A[i])
                s.dot(321,z,7,A[i])
                rotular(68,y+7,a,A[i],52,20)
                rotular(355,z+(-2 if i else 14),b,A[i],52,20)
            rotular(102,225,'Antes',gray,144)
            rotular(320,225,'Después',gray,144)
            panel([('Participantes','11 − 18 = −7'),('Comparación','12 − 15 = −3'),('Diferencia','−7 − (−3) = −4')])
            s.cap('Se contrasta el cambio de un grupo con el del otro')
        else:
            raise ValueError('Gráfico de epidemiología desconocido '+clave)
    else:
        raise ValueError('Gráfico universitario desconocido '+clave)
    return s.out()
