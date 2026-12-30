"""Jugadas escolares y decisiones compartidas de sexto de primaria."""
from figures import SVG as Lienzo, ink as tinta, blue as azul, mint as verde, red as rojo, gold as oro, violet as violeta, white as blanco
def juego6(tipo):
    lienzo=Lienzo(1)
    lienzo.box(20,18,680,228,blanco,18)
    def punto(x,y,letra,color=azul):
        lienzo.dot(x,y,28,color)
        lienzo.text(x,y+9,letra,26,blanco,w=47)
    def fila(letras,colores):
        posiciones=[80+560*i/(len(letras)-1) for i in range(len(letras))]
        for indice,(x,letra,color) in enumerate(zip(posiciones,letras,colores)):
            punto(x,134,letra,color)
            if indice:lienzo.arrow(posiciones[indice-1]+37,134,x-38,134)
    def texto(cadena,y=62):
        lienzo.text(360,y,cadena,26,tinta,w=620)
    if tipo=='cadena':
        texto('Cada puesto participa antes del cierre')
        fila('ABCD',[azul,violeta,verde,tinta])
        lienzo.text(80,213,'Salida',23)
        lienzo.text(640,213,'Llegada',23)
        pie='Tres pases para reunir cuatro marcas'
    elif tipo=='pared':
        punto(118,184,'A')
        punto(351,64,'B',violeta)
        punto(596,184,'A2')
        lienzo.arrow(150,167,314,82)
        lienzo.arrow(388,82,561,167)
        for x in range(161,543,38):lienzo.line(x,184,x+14,184,azul,5)
        lienzo.text(358,224,'A pasa a B y cambia de casilla',22)
        pie='B devuelve el pase a la nueva posición A2'
    elif tipo=='bandas':
        for i,nombre in enumerate(['Izquierda','Centro','Derecha']):
            x=41+i*216
            lienzo.box(x,34,204,193,['#ffe9e0','#e2edff','#d8f5ed'][i])
            lienzo.text(x+102,68,nombre,24)
        punto(143,113,'X',rojo)
        punto(360,184,'A')
        punto(576,113,'B',verde)
        lienzo.arrow(395,173,538,126)
        lienzo.text(143,185,'Cerrada',23)
        pie='A cambia el juego hacia la banda libre'
    elif tipo=='dos':
        texto('La tarjeta X cierra el camino al aro')
        punto(95,154,'A')
        punto(337,199,'B',verde)
        punto(355,116,'X',rojo)
        lienzo.dot(610,103,30,blanco,violeta,7)
        lienzo.arrow(130,161,298,192)
        lienzo.arrow(374,185,572,117)
        pie='A elige el pase. B llega por otra línea.'
    elif tipo=='voleibol':
        texto('La pareja prepara la devolución')
        fila(['A','B','A','D'],[azul,violeta,azul,verde])
        for x,rotulo in zip([80,267,453,640],['Recibir','Preparar','Enviar','Otro lado']):
            lienzo.text(x,212,rotulo,22,w=126)
        pie='Tres acciones en el lado de la pareja'
    elif tipo=='dobles':
        texto('Azules contra verdes')
        fila(['A1','B1','A2','B2'],[azul,verde,azul,verde])
        texto('Después de B2 vuelve A1',216)
        pie='Cambian el equipo y el turno dentro de la pareja'
    elif tipo=='relevo':
        for indice in range(1,8):
            x=45+91*(indice-1)
            lienzo.box(x,96,83,76,'#d8f5ed' if 3<=indice<=5 else '#e2edff')
            lienzo.text(x+41,144,indice,32)
        texto('Franja de entrega')
        lienzo.line(227,77,492,77,verde,6)
        texto('Recibir y confirmar antes de seguir',217)
        pie='La entrega vale en 3, 4 o 5'
    elif tipo=='giro':
        for i,(rotulo,direccion) in enumerate([('Inicio',(0,-1)),('Un cuarto',(1,0)),('Dos cuartos',(0,1))]):
            x=150+i*211
            lienzo.dot(x,111,65,'#f0eaff')
            lienzo.arrow(x,111,x+direccion[0]*50,111+direccion[1]*50,violeta,8)
            lienzo.dot(x,111,9,tinta)
            lienzo.text(x,215,rotulo,24)
        pie='Dos giros de un cuarto hacia la derecha'
    elif tipo=='mundo':
        for i,casilla in enumerate([('1',),('2','3'),('4',),('5','6'),('7',)]):
            for j,numero in enumerate(casilla):
                x=65+120*i
                y=91 if len(casilla)==1 else 46+91*j
                lienzo.box(x,y,107,78,'#ffe9e0' if numero=='2' else '#d8f5ed',12,tinta,3)
                lienzo.text(x+53,y+51,numero,33)
                if numero=='2':lienzo.line(x+17,y+13,x+89,y+66,rojo,7)
        pie='Si el 2 se cierra, del 1 se pasa al 3'
    elif tipo=='arbol':
        punto(89,137,'A')
        punto(627,137,'B',verde)
        lienzo.box(205,80,298,110,'#d8f5ed',18)
        lienzo.text(355,144,'Jardín protegido',28,verde)
        for y,color in [(47,azul),(219,violeta)]:
            lienzo.line(120,137+(y-137)*0.21,175,y,color,5)
            lienzo.line(175,y,537,y,color,5)
            lienzo.arrow(537,y,596,137+(y-137)*0.21,color,5)
        pie='Dos senderos rodean el jardín sin cruzarlo'
    elif tipo=='circuito':
        texto('Una sola dirección de avance')
        punto(132,159,'A')
        punto(360,114,'B',verde)
        punto(587,159,'C',violeta)
        lienzo.arrow(168,152,321,121)
        lienzo.arrow(398,121,548,152)
        lienzo.line(587,196,587,216)
        lienzo.line(587,216,132,216)
        lienzo.arrow(132,216,132,195)
        pie='Cada grupo cambia de puesto a una señal'
    else:raise ValueError(tipo)
    lienzo.cap(pie)
    return lienzo.out()
