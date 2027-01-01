"""Vistas del montaje, mediciones y esquemas de Tecnología de cuarto de secundaria."""
from figures import SVG, B, ink, gray, white, blue, mint, red, gold, violet
from cantidad_secundaria_cuatro import cantidad10


def tec10(figura):
    _, tipo, *datos = figura.split()
    clases = ('goteo', 'soporte', 'repisa', 'punto', 'panel', 'anden', 'ruta', 'secar')
    if tipo not in clases:
        return cantidad10(figura)
    modo, nombre1, valor1, nombre2, valor2, pie = (dato.replace('_', ' ') for dato in datos)
    modo = int(modo)
    s = SVG(clases.index(tipo) % 5)
    s.box(20, 16, 380, 231, white, 20)
    for fila, (nombre, valor, color) in enumerate(((nombre1, valor1, blue), (nombre2, valor2, mint))):
        y = 16 + 121 * fila
        s.box(416, y, 284, 110, white, 20)
        s.text(558, y + 39, nombre, 25, color, w=258)
        s.text(558, y + 84, valor, 35, ink, w=254)

    def dimension(inicio, fin, y, etiqueta, color=gray):
        s.line(inicio, y, fin, y, color, 3)
        for x in (inicio, fin):
            s.line(x, y - 6, x, y + 6, color, 3)
        s.text((inicio + fin) / 2, y + 30, etiqueta, 24, color, w=fin-inicio+12)

    def trazo(puntos, color=blue, grosor=5):
        for a, b in zip(puntos, puntos[1:]):
            s.line(*a, *b, color, grosor)

    def gota(x,y):
        s.path(f'M{x} {y-12} q-14 21 0 22 q14 -1 0 -22',blue,blue,1)

    if tipo == 'goteo':
        if modo == 1:
            s.text(209,51,'Salida de cada ramal',23,ink,w=322)
            s.line(54,81,365,81,mint,10)
            for x,n in [(93,4),(210,3),(327,2)]:
                s.line(x,81,x,112,mint,8)
                gota(x,130)
                trazo([(x-34,154),(x-34,219),(x+34,219),(x+34,154)],gray,3)
                s.box(x-31,217-n*15,62,n*15,B[0],1)
                s.line(x-30,217-n*15,x+30,217-n*15,blue,3)
        elif modo == 2:
            s.text(210,49,'Vista desde arriba',22,ink)
            s.box(49,72,322,119,B[1],7)
            s.line(62,103,359,103,mint,5)
            s.line(62,159,359,159,mint,5)
            for x in (90,170,250,330):
                for y in (103,159):
                    s.dot(x,y,9,blue,white,2)
            dimension(50,370,202,'Largo del modelo')
        else:
            s.text(210,47,'Marca del nivel inicial',22,ink)
            trazo([(110,75),(110,172),(271,172),(271,75)],mint,5)
            s.box(113,99,155,70,B[0],0)
            s.line(103,98,279,98,blue,4)
            s.line(190,175,190,193,mint,7)
            gota(190,216)
            s.line(309,98,309,172,gray,3)
            for y in [98,172]:s.line(298,y,320,y,gray,4)
            s.text(346,144,'h',25,blue)
    elif tipo == 'soporte':
        if modo == 1:
            for y,t in [(68,'Plana'),(174,'Plegada')]:
                for x in (60,219):
                    s.box(x,y+12,37,37,B[1],5,mint,2)
                if y==68:
                    s.path('M55 80 Q158 101 261 80','none',blue,5)
                else:
                    s.box(55,y,206,12,B[4],2,blue,3)
                s.box(133,y-18+(22 if y==68 else 0),50,28,gold,3,ink,2)
                s.text(324,y+20,t,21,ink,w=110)
        elif modo == 2:
            s.text(208,54,'Sección del soporte',22,ink)
            trazo([(84,91),(84,162),(338,162),(338,91)],blue,7)
            dimension(84,338,186,'Base central')
            for x in (120,302):s.arrow(x,90,x,145,mint,4)
        else:
            s.text(209,50,'Vista de costado',23,ink)
            for x in (48,312):s.box(x,121,56,79,B[1],6,mint,2)
            s.line(51,114,365,114,gray,2)
            s.path('M51 114 Q209 171 365 114','none',blue,6)
            s.line(209,114,209,143,red,4)
            s.arrow(272,68,216,121,red,3)
            s.text(211,220,'Descenso en el centro',21,red,w=286)
    elif tipo == 'repisa':
        s.box(45,48,329,156,B[0],4)
        s.line(45,145,45,205,gray,7)
        s.line(45,47,374,47,gray,7)
        s.line(45,205,374,205,gray,7)
        s.line(374,47,374,205,gray,7)
        if modo == 1:
            s.text(205,84,'Vista interior de la maqueta',21,ink,w=303)
            for x,c,n in [(94,gold,'A'),(211,mint,'B'),(325,blue,'C')]:
                s.dot(x,145,22,c)
                s.text(x,153,n,22,ink if c==gold else white)
            s.text(204,236,'El sensor se mantiene horizontal',19,gray,w=338)
        else:
            s.line(36,104,135,104,mint,9)
            if modo == 2:
                s.arrow(27,65,99,97,red,4)
                for x in [163,222]:
                    s.arrow(108,98,x,53,gold,4)
                    s.arrow(x+6,55,x+84,168,blue,3)
                s.text(209,235,'Reflexión en repisa y techo',21,mint,w=326)
            else:
                s.arrow(200,89,141,103,blue,3)
                s.text(232,174,'Repisa horizontal',21,blue,w=218)
                dimension(35,135,122,'Fondo')
    elif tipo == 'punto':
        if modo in (1,2):
            for x,nom,col,letra in [(45,'Papel',blue,'P'),(222,'Botella',mint,'B')]:
                s.box(x,105,151,120,white,12,col,4)
                s.box(x+18,124,115,13,ink,4)
                if modo==1:
                    s.text(x+75,186,nom,24,col,w=125)
                else:
                    if letra == 'P':
                        s.box(x+19,152,31,42,white,1,col,3)
                        for y in (164,172,180):
                            s.line(x+26,y,x+43,y,col,3)
                    else:
                        s.box(x+27,148,16,9,col,1)
                        s.path(f'M{x+29} 158 h12 v8 l9 8 v20 h-30 v-20 l9 -8 Z',white,col,3)
                        s.line(x+22,182,x+48,182,col,5)
                    s.text(x+99,181,nom,21,col,w=77)
                s.arrow(x+75,73,x+75,100,col,3)
                s.box(x+12,32,127,37,B[0],5)
                s.text(x+75,59,'Tarjeta',22,ink,w=116)
        else:
            s.box(46,54,326,149,B[0],15,blue,4)
            s.box(85,94,248,41,white,7,ink,3)
            s.line(112,113,306,113,mint,13)
            dimension(85,333,148,'Ancho de la ranura')
            s.text(210,234,'Tarjeta centrada',23,mint,w=326)
    elif tipo == 'panel':
        if modo == 3:
            s.text(211,55,'Vista de frente',23,ink,w=298)
            for i in range(3):
                for j in range(2):
                    s.box(76+i*90,71+j*54,83,48,B[1],7,mint,3)
            dimension(75,339,190,'Tres módulos de ancho')
        else:
            s.line(43,207,370,207,gray,4)
            s.box(43,125,52,82,B[0],5,blue,3)
            s.dot(70,166,14,blue)
            s.line(334,169,334,206,ink,4)
            s.dot(334,153,13,mint,ink,3)
            if modo == 1:
                s.arrow(108,160,310,155,blue,4)
                s.text(210,91,'Sonido directo',23,blue,w=250)
            else:
                s.box(199,97,23,107,B[2],4,violet,5)
                s.arrow(107,158,192,137,blue,4)
                s.arrow(192,122,91,90,red,3)
                s.path('M91 76 Q211 45 317 139','none',mint,4)
                s.text(212,46,'Trayectorias posibles',21,ink,w=307)
            s.text(81,235,'Fuente',21,blue,w=109)
            s.text(331,235,'Sensor',21,mint,w=108)
    elif tipo == 'anden':
        if modo == 1:
            trazo([(42,73),(91,73),(326,193),(377,193)],mint,7)
            for x in [83,151,218,282]:
                gota(x,45)
            s.arrow(126,71,309,165,blue,5)
            s.text(155,195,'Ladera continua',21,mint,w=213)
        else:
            trazo([(43,55),(125,55),(125,100),(201,100),(201,145),(277,145),(277,190),(359,190)],mint,7)
            if modo==2:
                for x,y in [(52,55),(126,100),(202,145),(278,190)]:
                    s.arrow(x,y-17,x+50,y-17,blue,4)
                s.text(202,233,'Tramos con descansos',22,ink,w=328)
            else:
                s.line(59,55,59,190,red,4)
                for y in [55,190]:s.line(52,y,66,y,red,4)
                s.text(117,147,'Altura',22,red,w=83)
                dimension(48,356,203,'Avance horizontal')
    elif tipo == 'ruta':
        if modo==1:
            s.box(43,41,103,64,B[0],9)
            s.text(94,81,'Inicio',23,blue,w=87)
            s.box(282,41,98,64,B[1],9)
            s.text(331,81,'Sala',23,mint,w=81)
            s.arrow(152,72,208,72,blue,4)
            s.arrow(232,72,273,72,mint,4)
            s.arrow(220,85,220,163,red,4)
            s.text(217,204,'Desvío',23,red,w=230)
            s.dot(220,72,11,ink)
        elif modo==2:
            s.box(46,61,329,135,ink,13)
            s.text(151,141,'Libros',36,white,w=178)
            s.arrow(252,128,346,128,white,9)
            s.text(208,232,'Texto y flecha con contraste',21,ink,w=323)
        else:
            s.box(65,46,290,106,B[0],7,blue,4)
            s.box(91,70,129,58,white,4)
            s.text(154,109,'Texto',26,blue,w=107)
            s.arrow(244,99,327,99,blue,6)
            dimension(65,355,180,'Ancho del cartel')
    elif tipo == 'secar':
        if modo != 3:
            s.dot(83,67,24,gold)
            for x,y in [(41,53),(81,28),(120,43),(44,90)]:
                s.line(x,y,x+(82-x)*0.23,y+(67-y)*0.23,gold,4)
            for x in [134,194]:
                s.arrow(x,58,x+42,125,gold,4)
            s.box(69,150,268,32,B[0],6,blue,4)
            s.line(100,186,100,212,ink,4)
            s.line(304,186,304,212,ink,4)
            if modo==1:
                for x in [104,149,194,239,284]:s.box(x,139,27,13,mint,3)
                s.text(208,237,'Tiras de papel húmedo',22,ink,w=325)
            else:
                for x in [205,255,305]:
                    s.arrow(x,143,x+35,74,mint,4)
                s.text(213,236,'El aire transporta vapor',21,mint,w=332)
        else:
            s.box(65,41,282,141,white,6,blue,5)
            for x in [85,145,205,265]:s.box(x,61,48,101,B[1],4,mint,3)
            dimension(65,347,201,'Ancho de la bandeja')
    s.cap(pie)
    return s.out()
