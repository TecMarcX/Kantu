"""Esquemas de células y herencia para sexto grado, sin escala común."""
from figures import SVG as Lienzo, ink as tinta, blue as azul, mint as verde, gold as oro, red as rojo, violet as morado, orange as naranja, white as blanco

menta='#a8e3be'
rosa='#ffb7a9'
crema='#fff1bf'
celeste='#bfdcfa'

def _rotulos(lienzo,izquierda,derecha,pie):
    for centro,nombre in ((184,izquierda),(536,derecha)):
        lienzo.text(centro,237,nombre,26,tinta,w=310)
    lienzo.cap(pie)

def _vida(l,n):
    if n==1:
        l.oval(184,120,138,70,verde)
        l.oval(184,120,130,63,crema)
        for lado in [-1,1]:
            l.oval(184+lado*59,120,50,31,naranja)
            for i in range(-5,6):
                alto=49-.72*i*i
                l.line(184+i*21,120+lado*alto,184+i*21,120+lado*(alto-13),verde,3)
        l.dot(184,120,17,morado)
        for fila in range(3):
            for col in range(4):
                x=402+col*68
                y=41+fila*54
                l.box(x,y,67,53,menta,10,verde,3)
                for i,j in [(17,14),(48,15),(22,38),(50,36)]:
                    l.oval(x+i,y+j,10,6,verde)
                l.dot(x+32,y+22,7,morado)
        _rotulos(l,'Una diatomea','Parte de una hoja','Un organismo unicelular y parte de uno pluricelular')
    if n==2:
        l.box(36,53,296,140,celeste,23)
        for i in range(3):
            y=83+i*38
            l.path(f'M60 {y} q30 -20 60 0 t60 0 t60 0 t60 0','none',azul,3)
        l.box(387,53,296,140,crema,23)
        for i in range(4):
            for j in range(3):
                l.oval(428+i*72,83+j*42,25,15,'#d6ac67')
        for x,y in [(88,114),(158,91),(229,164),(278,77),(425,86),(529,146),(583,86),(645,120)]:
            l.box(x-19,y-10,38,20,morado,10,blanco,2)
        _rotulos(l,'Ambiente acuático','Suelo','Hay bacterias de vida libre en ambos ambientes')
    if n==3:
        for y in (52,104,157,201):
            l.line(195,123,96,y,azul,8)
            for cambio in (-16,16):l.line(96,y,44,y+cambio,azul,5)
        l.oval(194,123,55,48,azul)
        l.dot(192,123,26,celeste)
        l.dot(192,123,13,morado)
        l.line(226,122,588,122,azul,9)
        for i in range(5):l.box(259+64*i,104,52,36,menta,15,verde,3)
        for y in [62,109,160,190]:
            l.line(588,122,659,y,azul,5)
            l.dot(659,y,8,morado)
        l.arrow(281,64,537,64,morado,5)
        l.text(404,47,'Señal',25)
        for x,texto in ((105,'Dendritas'),(417,'Axón'),(608,'Extremos')):l.text(x,242,texto,25,tinta)
        l.cap('Las ramas reciben y el axón conduce señales')
    if n==4:
        for y,ancho,nombre in [(83,430,'Reposo'),(184,320,'Contracción')]:
            l.text(116,y+9,nombre,25,tinta,w=185)
            inicio=456-ancho/2
            l.box(inicio,y-30,ancho,60,rosa,23,rojo,4)
            for i in range(1,14):
                x=inicio+i*ancho/14
                l.line(x,y-23,x,y+23,rojo,5)
            for i in [2,7,12]:l.oval(inicio+i*ancho/14,y-20,12,6,morado)
        l.arrow(237,184,281,184,azul,5)
        l.arrow(675,184,631,184,azul,5)
        l.cap('Una misma fibra muscular puede acortarse')
    if n==5:
        for x,r in [(175,89),(536,89)]:
            l.dot(x,118,r,crema,naranja,5)
            l.dot(x,112,70,oro)
            l.oval(x,194,23,8,morado)
        l.text(175,122,'Grasa',25,tinta)
        l.line(536,194,607,194,morado,3)
        l.text(662,181,'Núcleo',23,tinta,w=91)
        _rotulos(l,'Gota grande','Núcleo desplazado','Adipocito blanco en dos vistas del mismo modelo')
    if n==6:
        for i in range(6):
            x=64+i*99
            l.box(x,88,98,148,rosa,13,rojo,4)
            for j in range(7):l.box(x+5+13*j,52,9,47,rojo,4)
            l.oval(x+49,190,24,31,morado)
        l.text(356,36,'Microvellosidades',24,tinta)
        l.cap('Las prolongaciones amplían la superficie')
    if n==7:
        for fila in (0,1,2):
            y=27+fila*75
            if fila==1:
                l.path('M46 102 H242 Q259 102 281 116 H552 Q595 116 595 139 T552 159 H281 Q259 178 242 178 H46 Z',menta,verde,4)
            else:l.box(46,y,205,74,menta,7,verde,4)
            l.dot(110,y+37,20,morado)
        l.text(426,81,'Pelo absorbente',25,tinta)
        l.line(423,90,423,114,tinta,3)
        for x,y in [(322,185),(501,194),(654,134),(624,82)]:l.dot(x,y,11,azul)
        l.arrow(434,216,434,171,azul,4)
        l.text(584,229,'Agua',25,azul)
        l.cap('Una célula de la raíz prolonga su superficie')
    if n==8:
        for centro,ancho in [(184,23),(536,1)]:
            l.box(centro-134,25,268,180,menta,25)
            for lado in [-1,1]:
                x=centro+ancho*lado
                exterior=centro+lado*135
                l.path(f'M{centro} 40 C{exterior} 15 {exterior} 215 {centro} 190 Q{x+ancho*lado} 115 {centro} 40 Z','#6bb951',verde,4)
                for y in (81,149):l.oval(centro+lado*59,y,11,8,verde)
                l.dot(centro+lado*66,115,12,morado)
        _rotulos(l,'Poro abierto','Poro casi cerrado','Dos células regulan la abertura del estoma')
    if n==9:
        for x in (146,222):
            l.box(x-32,23,64,175,celeste,7,azul,4)
            for i in range(6):l.line(x-28,38+i*27,x+28,28+i*27,azul,4)
            l.arrow(x,178,x,42,tinta,5)
        for x in (501,571):
            for y in (23,81,139):l.box(x-33,y,66,58,menta,9,verde,3)
            l.arrow(x,41,x,178,tinta,5)
        _rotulos(l,'Xilema · agua y sales','Floema · azúcares','Ejemplo de transporte desde la raíz y una hoja')
    if n==10:
        for i in range(4):
            for j in range(3):
                x,y=56+i*64,32+j*53
                l.box(x,y,64,53,menta,9,verde,3)
                l.dot(x+32,y+26,13,morado)
        for i in range(4):
            x=408+i*64
            l.box(x,32,64,159,menta,10,verde,3)
            l.box(x+10,42,44,105,blanco,11)
            l.dot(x+32,168,12,morado)
        l.arrow(334,115,387,115,azul,5)
        _rotulos(l,'Zona de división','Zona de alargamiento','Dos procesos contribuyen al crecimiento de la raíz')
    if n==11:
        for y,color in ((66,azul),(160,morado)):
            l.dot(148,y,42,blanco,color,4)
            l.dot(148,y,15,color)
            l.arrow(211,y,404,125,color,5)
        l.dot(535,125,73,blanco,verde,5)
        l.oval(535,125,44,31,menta)
        l.dot(518,125,13,azul)
        l.dot(551,125,13,morado)
        _rotulos(l,'Gametos','Cigoto','El color representa el origen de la información')
    if n==12:
        for y,color,marcas in [(74,azul,'AB'),(171,morado,'XY')]:
            for i,m in enumerate(marcas):
                x=69+83*i
                l.box(x,y-34,69,68,color,14)
                l.text(x+35,y+12,m,34,blanco)
        l.arrow(248,121,328,121,tinta,5)
        for i,par in enumerate(['AX','AY','BX','BY']):
            for j,letra in enumerate(par):
                x=359+165*(i%2)+64*j
                y=40+96*(i//2)
                l.box(x,y,60,66,[azul,morado][j],10)
                l.text(x+30,y+45,letra,33,blanco)
        _rotulos(l,'Dos pares de tarjetas','Posibles combinaciones','Modelo simplificado de aportes hereditarios')

def vida6(clave):
    """Dibuja una representación conceptual indicada por la ficha."""
    numero=int(clave)
    if not 1<=numero<=12:
        raise ValueError(clave)
    lienzo=Lienzo((numero-1)%5)
    _vida(lienzo,numero)
    return lienzo.out()
