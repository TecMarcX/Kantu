"""Ejemplos visuales de regularidad, equivalencia y cambio para sexto de primaria."""

from figures import (SVG as Lienzo, blue as azul, ink as tinta, mint as verde,
                     red as rojo, white as blanco, violet as morado, orange as naranja)


def _giro(lienzo, numero):
    """El centro se traslada sobre una fila y el motivo gira alrededor de él."""
    cantidad, paso, pie = {
        1: (6, 106, 'Avanza una casilla y gira un cuarto de vuelta'),
        2: (9, 72, 'Dos columnas de avance y un giro antihorario'),
        3: (5, 133, 'La estrella y el disco giran alrededor del centro'),
        4: (8, 82, 'Dos ciclos distintos en la misma tira'),
        5: (7, 94, 'Hay una sola flecha que se debe corregir')
    }[numero]
    direcciones = [(0,-1), (1,0), (0,1), (-1,0)]
    for indice in range(cantidad):
        centro = 360+(indice-(cantidad-1)/2)*paso
        medida = paso-7
        alto = 115
        lienzo.box(centro-medida/2, alto-medida/2, medida, medida, blanco, 12)
        lienzo.text(centro, 229, indice+1, 29, tinta)
        if numero==3:
            if indice==4:
                lienzo.text(centro,alto+15,'?',50,morado)
                continue
            lienzo.dot(centro,alto,5,tinta)
            for lado in (0,1):
                avance,bajada=direcciones[(indice+lado)%4]
                punto=(centro+avance*39,alto+bajada*39)
                if lado==0:
                    lienzo.star(*punto,18)
                else:
                    lienzo.dot(*punto,13,azul)
            continue
        if numero==2 and indice%2:
            continue
        if (numero==1 and indice==5) or (numero==2 and indice==8):
            lienzo.text(centro,alto+14,'?',42,morado)
            continue
        giro=indice
        if numero==2:
            giro=1-indice//2
        if numero==5:
            giro=indice+1 if indice!=5 else 0
        avance,bajada=direcciones[giro%4]
        brazo=.31*medida
        lienzo.arrow(centro-brazo*avance,alto-brazo*bajada,
                     centro+brazo*avance,alto+brazo*bajada,azul,7)
        if numero==4:
            for sitio in range(indice%3+1):
                lienzo.dot(centro+17*(sitio-(indice%3)/2),179,6,rojo)
    lienzo.cap(pie)


def _puntos(lienzo, numero):
    pie={
        6:'Dos filas de n puntos y tres puntos fijos',
        7:'Cuatro brazos de n puntos comparten un centro',
        8:'Tres filas de n puntos, con una vacante',
        9:'Dos cuadrados vecinos comparten un lado',
        10:'Hay n filas y dos columnas más que filas'
    }[numero]
    for indice in range(1,5):
        centro=90+(indice-1)*180
        altura=121
        lienzo.text(centro,43,'n = '+str(indice),25,tinta)
        if numero==6:
            for fila in range(3):
                lienzo.dot(centro-indice*28/2,altura+29*(fila-1),11,naranja)
            for fila in range(2):
                for columna in range(indice):
                    lienzo.dot(centro+28*(columna+1-indice/2),altura+29*(fila-1),11,azul)
        if numero==7:
            lienzo.dot(centro,altura,7,naranja)
            for avance,bajada in [(0,-1),(1,0),(0,1),(-1,0)]:
                for paso in range(1,indice+1):
                    lienzo.dot(centro+17*paso*avance,altura+17*paso*bajada,6.8,azul)
        if numero==8:
            for fila in range(3):
                for columna in range(indice):
                    x=centro+34*(columna-(indice-1)/2)
                    y=altura+34*(fila-1)
                    if fila==2 and columna==indice-1:
                        lienzo.dot(x,y,12,blanco,rojo,2)
                        lienzo.line(x-6,y,x+6,y,rojo,3)
                    else:
                        lienzo.dot(x,y,12,azul)
        if numero==9:
            for columna in range(indice+1):
                x=centro+38*(columna-indice/2)
                lienzo.line(x,altura-16,x,altura+16,naranja if 0<columna<indice else azul,6)
                if columna<indice:
                    for y in (altura-19,altura+19):
                        lienzo.line(x+4,y,x+34,y,azul,6)
        if numero==10:
            for fila in range(indice):
                for columna in range(indice+2):
                    x=centro+26*(columna-(indice+1)/2)
                    y=altura+26*(fila-(indice-1)/2)
                    lienzo.dot(x,y,10,naranja if columna>=indice else azul)
        total={6:2*indice+3,7:4*indice+1,8:3*indice-1,9:3*indice+1,10:indice*(indice+2)}[numero]
        lienzo.box(centro-49,202,98,46,blanco,12)
        lienzo.text(centro,235,total,31,tinta)
    lienzo.cap(pie)


def _tabla(lienzo, numero):
    filas, pie={
        11:([('Posición',[1,2,3,4,20]),('Valor',[6,10,14,18,'?'])],'La primera posición es 1 y el aumento es 4'),
        12:([('Posición',[1,2,3,4,'?']),('Valor',[4,11,18,25,81])],'¿Qué posición corresponde al valor 81?'),
        13:([('Posición',[4,10,15]),('Valor',[17,41,'?'])],'Entre la posición 4 y la 10 hay seis saltos'),
        29:([('Litros',[4,1,'2,5']),('Costo en soles',[14,'?','?'])],'Todas las compras usan el mismo precio por litro'),
        30:([('Mapa en cm',[3,1,'7,5']),('Ruta en km',[12,'?','?'])],'La unidad del mapa equivale a una distancia real'),
        31:([('Paquetes',[4,2,10]),('Cinta en m',[6,'?','?'])],'La cantidad se multiplica por el mismo factor'),
        32:([('Cuadernos',[1,2,3,4]),('Tienda A',[4,8,12,16]),('Tienda B',[7,11,15,19])],'Precios en soles. ¿Dónde hay un cobro fijo?'),
        33:([('Pliegos',[2,1,7]),('Tarjetas',[6,3,'?']),('Adhesivos',[24,12,'?'])],'Cada tarjeta usa cuatro adhesivos'),
        34:([('Piezas',[1,10,15,16]),('Cinta en m',['0,25','2,50','?','?'])],'Solo disponemos de 3,90 metros de cinta')
    }[numero]
    ancho=477/len(filas[0][1])
    for fila,(nombre,valores) in enumerate(filas):
        alto=132+(fila-(len(filas)-1)/2)*(80 if len(filas)==3 else 100)
        lienzo.box(24,alto-33,185,66,(tinta,azul,verde)[fila],11)
        lienzo.text(116,alto+9,nombre,25,blanco,w=167)
        for columna,valor in enumerate(valores):
            x=219+(columna+.5)*ancho-3
            lienzo.box(x-ancho/2+3,alto-33,ancho-6,66,morado if valor=='?' else blanco,10)
            lienzo.text(x,alto+12,valor,35,blanco if valor=='?' else tinta,w=ancho-14)
    lienzo.cap(pie)


def _saltos(lienzo, numero):
    if numero==14:
        serie=[2,6,18,54,162,'?']
        cambios=['× 3']*5
        pie='La primera cantidad se triplica cinco veces'
    else:
        serie=[4,8,11,22,25,50,'?']
        cambios=['× 2','+ 3']*3
        pie='Cada pareja de flechas forma un ciclo'
    paso=658/len(serie)
    for indice,valor in enumerate(serie):
        x=31+(indice+.5)*paso
        lienzo.box(x-paso*.46,115,paso*.92,73,blanco,13)
        lienzo.text(x,162,valor,36,tinta)
        lienzo.text(x,227,'n='+str(indice+1),23,morado)
        if indice<len(cambios):
            cambio=cambios[indice]
            color=verde if cambio=='+ 3' else azul
            lienzo.text(x+paso/2,59,cambio,29,color)
            lienzo.arrow(x+6,87,x+paso-6,87,color,4)
    lienzo.cap(pie)


def _operaciones(lienzo, numero):
    pasos, nota={
        16:([('3 × ((x − 4) ÷ 2) + 5','=','32'),('3 × ((x − 4) ÷ 2)','=','27'),('(x − 4) ÷ 2','=','9')],'Deshaz primero la suma exterior'),
        17:([('(150 − (4x + 10)) ÷ 5','=','12'),('150 − (4x + 10)','=','60'),('4x + 10','=','90')],'Separa lo que se usó de lo que se repartió'),
        18:([('96 ÷ (x + 2)','=','8'),('8 × (x + 2)','=','96'),('x + 2','=','12')],'Número de grupos por tamaño de cada grupo'),
        19:([('5 × (x − 1,20) + 2','=','36'),('5 × (x − 1,20)','=','34'),('x − 1,20','=','6,80')],'El cobro de dos soles se hace una sola vez'),
        20:([('2 × (x + 5)','=','x + 24'),('2x + 10','=','x + 24'),('x + 10','=','24')],'El cinco se repite y se cancela una x por lado'),
        21:([('3 × (x + 4)','=','3x + 12'),('3x + 12','≠','3x + 14'),('12','≠','14')],'Dos expresiones iguales y otra con dos de más'),
        26:([('4x + 3','<','2x + 15'),('2x + 3','<','15'),('2x','<','12')],'Restamos dos veces x en cada miembro'),
        27:([('21','<','29'),('21 + 3','<','29 − 3'),('21 + 4','=','29 − 4')],'Cada traslado reduce la diferencia en dos')
    }[numero]
    for fila,(izquierda,signo,derecha) in enumerate(pasos):
        alto=53+80*fila
        for centro,valor,color in [(190,izquierda,azul),(530,derecha,verde)]:
            lienzo.box(centro-150,alto-31,300,62,blanco,12)
            lienzo.text(centro,alto+11,valor,32,color,w=282)
        lienzo.text(360,alto+12,signo,37,tinta)
    lienzo.cap(nota)


def _comparar(lienzo, numero):
    condicion, valores, cumple, nota={
        22:('n + 8 < 15',list(range(3,10)),[True]*4+[False]*3,'En la marca 7 se alcanza la igualdad'),
        23:('4n + 3 > 31',list(range(5,12)),[False]*3+[True]*4,'Buscamos el primer natural que supera el límite'),
        24:('2,50 × n ≤ 12',list(range(2,9)),[True]*3+[False]*4,'Hay que comparar costos de unidades completas'),
        25:('2,4 < x < 2,8',[f'2,{i}' for i in range(3,10)],[False]*2+[True]*3+[False]*2,'Aquí solo se prueban décimos exactos'),
        28:('14 < 2n + 1 ≤ 19',list(range(5,12)),[False]*2+[True]*3+[False]*2,'Cada candidato debe superar las dos pruebas')
    }[numero]
    lienzo.box(171,17,378,63,tinta,15)
    lienzo.text(360,61,condicion,37,blanco)
    lienzo.line(46,140,674,140,tinta,4)
    for indice,(valor,valido) in enumerate(zip(valores,cumple)):
        x=90+indice*90
        color=verde if valido else morado
        lienzo.dot(x,140,13,color if valido else blanco,color,4)
        lienzo.text(x,108,valor,26,tinta)
        lienzo.box(x-34,176,68,48,color if valido else blanco,10)
        lienzo.text(x,209,'Sí' if valido else 'No',27,blanco if valido else morado)
    lienzo.cap(nota)


def regularidad6(clave):
    """Devuelve el esquema de la ficha de sexto identificada por su número."""
    numero=int(clave)
    if not 1<=numero<=34:
        raise ValueError(clave)
    if numero<=5:
        familia, dibujar = 0, _giro
    elif numero<=10:
        familia, dibujar = 1, _puntos
    elif numero in (14,15):
        familia, dibujar = 0, _saltos
    elif 16<=numero<=21 or numero in (26,27):
        familia, dibujar = 2, _operaciones
    elif 22<=numero<=28:
        familia, dibujar = 3, _comparar
    else:
        familia, dibujar = 4, _tabla
    lienzo=Lienzo(familia)
    dibujar(lienzo,numero)
    return lienzo.out()
