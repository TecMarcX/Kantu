"""Figuras de regularidad, equivalencia y cambio para cuarto de primaria."""
from figures import SVG, B, blue, gold, gray, ink, mint, red, violet, white, orange


def _axis(s, x1, y1, x2, y2):
    s.elem('line', x1=x1, x2=x2, y1=y1, y2=y2, stroke=red,
           stroke_width=4, stroke_dasharray='9 7')


def _tile(s, x, y, code, width=82):
    s.box(x-width/2, y-width/2, width, width, white, 13)
    if code == '?':
        s.text(x, y+14, '?', 44, violet)
        return
    colors = {'a':blue,'v':mint,'n':orange,'m':violet,'r':red}
    color = colors[code[0]]
    if code[1] in 'op':
        s.dot(x, y, width*(.35 if code[1]=='o' else .19), color)
        return
    dx,dy={'r':(1,0),'l':(-1,0),'u':(0,-1),'d':(0,1)}[code[1]]
    pts=[(-.35,-.10),(.04,-.10),(.04,-.26),(.35,0),(.04,.26),(.04,.10),(-.35,.10)]
    s.path('M'+' L'.join(f'{x+width*(dx*u-dy*v)} {y+width*(dx*v+dy*u)}'for u,v in pts)+'Z',color)


def _mirror(s,n):
    if n==1:
        for x,c in zip((195,525),('a','v')):
            _tile(s,x-63,135,c+'r',106)
            _tile(s,x+63,135,'al' if c=='a' else '?',106)
            _axis(s,x,54,x,217)
        s.cap('Dos parejas frente a su propio espejo')
    if n==2:
        for j,c in enumerate(('ar','nr','ml','mr','?','al')):
            _tile(s,85+110*j,137,c,92)
        _axis(s,360,45,360,224)
        s.cap('El dibujo completo se refleja')
    if n==3:
        for j,(c,d) in enumerate(zip(('ru','vd','ar'),('rd','?','ar'))):
            _tile(s,138+222*j,74,c,90)
            _tile(s,138+222*j,188,d,90)
        _axis(s,46,131,674,131)
        s.cap('Espejo horizontal entre las filas')
    if n==4:
        for j,c in enumerate(('ap','mo','vo','?','ap')):
            _tile(s,100+130*j,135,c,105)
        _axis(s,360,40,360,232)
        s.cap('Una figura queda sobre el eje')
    if n==5:
        for j,c in enumerate(['ar','nr','nl','al']*2):
            x=73+82*j
            _tile(s,x,116,c,70)
            s.text(x,193,j+1,29,ink)
        for x in (196,524):
            _axis(s,x,54,x,165)
            s.path(f'M{x-149} 206v14h298v-14','none',blue,4)
        s.cap('Dos bloques de cuatro lugares')


def _jumps(s,n):
    values,jumps,caption={
        6:([1850,2225,2600,'?',3350],['+375']*4,'El salto se conserva al cruzar el millar'),
        7:([5200,4720,'?',3760,3280],['−480']*4,'Cada paso reduce la cantidad'),
        8:([1120,1320,1270,1470,1420,'?'],['+200','−50','+200','−50','+200'],'Alternan un aumento y una disminución'),
        9:(['?',1620,540,180],['÷ 3']*3,'De izquierda a derecha se divide entre tres')
    }[n]
    w=660/len(values)
    for k,v in enumerate(values):
        x=30+w*(k+.5)
        s.box(x-w*.45,122,w*.9,90,violet if v=='?' else white,16)
        s.text(x,180,v,39,white if v=='?' else ink,w=w*.8)
        if k<len(values)-1:
            c=red if jumps[k].startswith('−') else blue
            s.text(x+w/2,67,jumps[k],29,c,w=.8*w)
            s.arrow(x+12,94,x+w-12,94,c,4)
    s.cap(caption)


def _equality(s,n):
    rows,caption={
      10:([('1180 + 620','1320 + ?'),('1800','1320 + 480')],'El total se mantiene en ambos lados'),
      11:([('90 ÷ 3','30'),('30 + 8','38')],'Una igualdad para cada paso'),
      12:([('Verde','18 − 6'),('Roja','Verde + 7')],'Usa el valor de la verde para hallar la roja'),
      13:([('Un paquete','24 ÷ 4'),('Una caja','3 paquetes')],'Cada caja reúne tres paquetes'),
      14:([('72 ÷ ?','12 ÷ 2'),('6 × ?','72')],'El signo de pregunta es el mismo número'),
      15:([('? ÷ 8','3 × 4'),('?','8 × 12')],'El reparto permite recuperar el total'),
      16:([('2 bolsas + 5','29'),('4 bolsas + 10','58')],'Se duplica cada término de los dos lados'),
      17:([('3 cajas + 9','66'),('1 caja + 3','22')],'Se reparte todo entre tres'),
      18:([('4 sacos + 11','2 sacos + 35'),('2 sacos + 11','35')],'Se retiran dos sacos de cada lado'),
      19:([('3 canastas','15'),('2 canastas + 1 fruta','19')],'Cada canasta tiene el mismo precio en soles')
    }[n]
    for j,(a,b) in enumerate(rows):
        y=82+107*j
        for x,w,part,col in ((182,280,a,blue),(538,280,b,mint)):
            s.box(x-w/2,y-41,w,82,white,17)
            s.text(x,y+12,part,36,col,w=w-20)
        s.text(360,y+14,'=',48,ink)
    s.cap(caption)


def _pairs(s,n):
    top,rows,caption={
        20:('Bandejas',[('Vasos',[18,30,'?'])],'Cada bandeja completa lleva seis vasos'),
        21:('Libros',[('Costo en soles',[10,14,18,'?'])],'El envío se paga una sola vez'),
        22:('Minutos',[('Agua en mL',[2750,2250,1750,'?'])],'Se usan 500 mL por minuto'),
        23:('Paquetes',[('Etiquetas',[12,24,35,48])],'Revisa si cada paquete aporta 12 etiquetas'),
        24:('Días',[('Equipo A',[12,16,20,24,'?']),('Equipo B',[0,8,16,24,'?'])],'Compara los avances desde el día cero')
    }[n]
    xs={20:[3,5,8],21:[1,2,3,5],22:[0,1,2,4],23:[1,2,3,4],24:[0,1,2,3,4]}[n]
    w=460/len(xs)
    for i,(label,vals) in enumerate([(top,xs)]+rows):
        y=(80 if len(rows)==1 else 55)+(106 if len(rows)==1 else 79)*i
        s.box(30,y-32,193,65,[ink,blue,mint][i],12)
        s.text(126,y+9,label,25,white,w=177)
        for j,v in enumerate(vals):
            x=230+w*(.5+j)
            s.box(x-w/2,y-32,w-7,65,violet if v=='?' else white,11)
            s.text(x-3,y+11,v,34,white if v=='?' else ink,w=w-16)
    s.cap(caption)


def regularidad4(key):
    n=int(key)
    if not 1<=n<=24:
        raise ValueError(key)
    s=SVG(0 if n<=5 else 1 if n<=9 else 2 if n<=19 else 4)
    draw=_mirror if n<=5 else _jumps if n<=9 else _equality if n<=19 else _pairs
    draw(s,n)
    return s.out()


def _mosaico5(lienzo, numero):
    """Representa bloques que se trasladan o se reflejan."""
    if numero in (1, 2, 5):
        columnas, filas, paso, pie = {
            1: (9, 2, 68, 'Tres casillas a la derecha por cada copia'),
            2: (8, 4, 48, 'Cada pareja avanza dos columnas y baja una fila'),
            5: (9, 2, 68, 'En el tercer bloque cambió un solo rasgo')
        }[numero]
        inicio = 360-columnas*paso/2
        alto = 131-filas*paso/2
        for columna in range(columnas):
            for fila in range(filas):
                x = inicio+columna*paso
                y = alto+fila*paso
                lienzo.box(x, y, paso-2, paso-2, white, 4)
            lienzo.text(x+paso/2, alto-9, columna+1, 22)
            if numero == 2:
                x += paso/2
                y = alto+(columna//2+.5)*paso
                if columna >= 6:
                    lienzo.text(x, y+10, '?', 31, violet)
                elif columna%2 == 0:
                    lienzo.path(f'M{x-15} {y+12}l15 -28l15 28Z',blue)
                else:
                    lienzo.box(x-10, y-10, 20, 20, red, 1)
            else:
                puesto = columna%3
                x += paso/2
                y = alto+(.5 if puesto==1 else 1.5)*paso
                if columna == 7 and numero == 1:
                    lienzo.text(x,y+13,'?',42,violet)
                elif puesto==1:
                    lienzo.star(x,y,23)
                else:
                    radio=12 if puesto==0 or (numero==5 and columna==8) else 24
                    lienzo.dot(x,y,radio,blue)
        if numero!=2:
            for k in (3,6):
                _axis(lienzo,inicio+k*paso-1,alto-1,inicio+k*paso-1,alto+2*paso)
        lienzo.cap(pie)
    elif numero==3:
        for columna in range(6):
            x=85+110*columna
            for fila in range(2):
                y=79+fila*108
                lienzo.box(x-45,y-45,90,90,white,10)
                codigo=('au','vr','nd')[columna%3] if fila==0 else ('ad','vr','nu')[columna%3]
                _tile(lienzo,x,y,'?' if fila==1 and columna==4 else codigo,80)
        _axis(lienzo,35,133,685,133)
        lienzo.cap('Reflejo horizontal de una terna que se repite')
    elif numero==4:
        for k in range(10):
            x=63+66*k
            if k%5==2:
                lienzo.star(x,112,27)
            else:
                _tile(lienzo,x,112,('ar','nr','','nl','al')[k%5],60)
            lienzo.text(x,195,k+1,26)
        for x in (195,525):
            lienzo.line(x-147,62,x+147,62,violet,4)
            lienzo.line(x,31,x,60,violet,4)
        lienzo.cap('Una estrella ocupa el centro de cada bloque')


def _diferencias5(lienzo, numero):
    valores, cambios, nota = {
        6:([7,10,15,22,31,'?'],[3,5,7,9,'?'],'Los aumentos crecen de dos en dos'),
        7:([16,20,27,37,'?','?'],[4,7,10,'?','?'],'Desde el cuarto término faltan dos saltos'),
        8:(['?',33,42,55,72],['?',9,13,17],'Un paso hacia atrás en la fila de saltos'),
        9:([9,15,'?',33,45,59],[6,'?','?',12,14],'Dos saltos enlazan el 15 con el 33'),
        10:([5,8,14,24,35,50],[3,6,10,11,15],'¿Qué término altera dos saltos vecinos?'),
        11:([120,116,109,99,'?','?'],[-4,-7,-10,'?','?'],'Cada retiro supera al anterior en tres'),
        12:([14,26,36,44,50,'?'],[12,10,8,6,'?'],'Cada nuevo aumento se reduce en dos')
    }[numero]
    paso=660/len(valores)
    for indice, valor in enumerate(valores):
        x=30+paso*(indice+.5)
        lienzo.box(x-paso*.43,32,paso*.86,72,violet if valor=='?' else white,15)
        lienzo.text(x,80,valor,36,white if valor=='?' else ink)
        if indice<len(cambios):
            salto=cambios[indice]
            color=red if numero==11 else blue
            lienzo.path(f'M{x} 114v9l{paso/2} 30l{paso/2} -30v-9','none',color,3)
            lienzo.box(x+paso*.11,165,paso*.78,59,white,10)
            etiqueta='?' if salto=='?' else ('+' if salto>0 else '−')+str(abs(salto))
            lienzo.text(x+paso*.5,205,etiqueta,31,color)
    lienzo.cap(nota)


def _puntos5(lienzo, numero):
    cantidades=[1,2,3,4] if numero!=29 else [1,2]
    for lado in cantidades:
        centro=90+(lado-1)*180 if numero!=29 else (160 if lado==1 else 483)
        columnas=lado if numero!=29 else lado*3
        filas=lado if numero!=29 else lado*2
        for fila in range(filas):
            for columna in range(fila+1 if numero==13 else columnas):
                x=centro+34*(columna-(columnas-1)/2)
                y=181-34*(filas-1-fila)
                nuevo=fila==filas-1 or (numero==14 and columna==columnas-1)
                if numero==29:
                    lienzo.box(x-16,y-16,32,32,blue if (fila//2+columna//3)%2==0 else mint,1)
                else:
                    lienzo.dot(x,y,13,orange if nuevo else blue)
        total=lado*(lado+1)//2 if numero==13 else columnas*filas
        lienzo.text(centro,239,total,28)
    lienzo.cap({13:'La fila nueva tiene un punto más que la anterior',
                14:'Cada borde nuevo forma una L',
                29:'Se duplican las filas y también las columnas'}[numero])


def _ecuaciones5(lienzo, numero):
    expresiones, nota = {
        15:([('x + 175','420'),('x + 175 − 175','420 − 175')],'Se resta la misma cantidad en ambos lados'),
        16:([('360 − x','142'),('360','142 + x')],'Lo que salió más lo que quedó da el inicio'),
        17:([('n − 95','162'),('n − 95 + 95','162 + 95')],'Sumar 95 recupera el valor inicial'),
        18:([('p + 87','223 + 54'),('p + 87','277')],'Primero calcula el total conocido'),
        19:([('3 × x + 8','83'),('3 × x','75')],'Tres grupos iguales y ocho unidades sueltas'),
        20:([('n ÷ 4 + 7','25'),('n ÷ 4','18')],'Cada grupo recibió siete unidades adicionales'),
        21:([('4 × (p + 3)','68'),('p + 3','17')],'El añadido de tres se repite cuatro veces'),
        22:([('5 × x + 6','2 × x + 42'),('3 × x + 6','42')],'Se retiran dos grupos de cada lado'),
        23:([('2 × x + 6','50'),('x + ?','25')],'Reparte también las seis unidades sueltas')
    }[numero]
    for fila,(izquierda,derecha) in enumerate(expresiones):
        y=69+126*fila
        for x,valor,color in ((184,izquierda,blue),(536,derecha,mint)):
            lienzo.box(x-148,y-40,296,80,white,17)
            lienzo.text(x,y+12,valor,35,color,w=272)
            if fila==0:
                lienzo.arrow(x,y+47,x,y+77,color,4)
        lienzo.text(360,y+14,'=',46)
    lienzo.cap(nota)


def _tablas5(lienzo,numero):
    filas, nota={
        24:([('Guirnaldas',[8,4,12]),('Flores',[56,'?','?'])],'Ocho guirnaldas más la mitad de ocho'),
        25:([('Litros',[4,6,10]),('Vasos',[30,45,'?'])],'Juntamos ambas jarras con vasos iguales'),
        26:([('Cajas',[9,6,3,1]),('Botellas',[54,36,'?','?'])],'El primer envío supera al segundo en tres cajas'),
        27:([('Hojas',[5,1,'?']),('Tarjetas',[40,8,136])],'Todas las hojas rinden igual'),
        28:([('Minutos',[3,5,15]),('Taller A',[18,'?','?']),('Taller B',['?',25,'?'])],'Compara los dos talleres en el mismo tiempo'),
        30:([('Porciones',[6,3,15]),('Choclos',[4,'?','?']),('Papas',[8,'?','?'])],'Dos recetas completas y media receta más')
    }[numero]
    paso=462/len(filas[0][1])
    for indice,(nombre,valores) in enumerate(filas):
        y=134+(indice-(len(filas)-1)/2)*(81 if len(filas)==3 else 98)
        lienzo.box(27,y-32,192,64,[ink,blue,mint][indice],11)
        lienzo.text(123,y+10,nombre,26,white,w=178)
        for columna,valor in enumerate(valores):
            x=229+paso*(columna+.5)
            lienzo.box(x-paso/2,y-32,paso-6,64,violet if valor=='?' else white,11)
            lienzo.text(x-3,y+12,valor,35,white if valor=='?' else ink)
    lienzo.cap(nota)


def regularidad5(clave):
    """Selecciona la representación de cada reto de quinto grado."""
    numero=int(clave)
    if not 1<=numero<=30:
        raise ValueError(clave)
    lienzo=SVG(0 if numero<=5 else 1 if numero<=14 else 2 if numero<=23 else 4)
    if numero<=5:
        _mosaico5(lienzo,numero)
    elif numero<=12:
        _diferencias5(lienzo,numero)
    elif numero in (13,14,29):
        _puntos5(lienzo,numero)
    elif numero<=23:
        _ecuaciones5(lienzo,numero)
    else:
        _tablas5(lienzo,numero)
    return lienzo.out()
