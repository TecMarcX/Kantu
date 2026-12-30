"""Esquemas de observación para las propuestas motrices de quinto de primaria."""
from figures import SVG,ink as tinta,blue as azul,mint as verde,red as rojo,white as blanco,gray as gris,violet as violeta,orange as naranja,gold as oro
from tecnologia_quinto import texto,tabla,cielo,agua,arena,rosa,lila,menta,oscuro,madera,linea
from math import cos,sin,pi
piel='#a65436'
def etiqueta(d,x,t,ancho=250):
    texto(d,x,231,t,ancho,tinta,22)
def persona(d,x,y,k=1,flexion=0,brazo=0,color=azul,vuelo=0,marcha=False):
    def p(a,b):return x+a*k,y+(b-vuelo)*k
    def trazo(a,b,c,ancho):d.line(*p(*a),*p(*b),c,ancho*k)
    cadera=(0,-54+flexion)
    hombro=(flexion*.35,-91+flexion)
    for lado in [-1,1]:
        rodilla=(lado*(8+vuelo*.22)+flexion*.85,-30+flexion*.39)
        pie=(lado*(14+vuelo*.11),-3)
        if marcha:
            rodilla=(lado*(13+.54*vuelo)+9,-30+flexion*.39)
            pie=(lado*(19+.79*vuelo),-3-(11 if lado<0 else 0))
        trazo(cadera,rodilla,noche if lado==1 else gris,11)
        trazo(rodilla,pie,noche if lado==1 else gris,9)
        trazo(pie,(pie[0]+12,pie[1]),tinta,8)
    if marcha:
        trazo(hombro,(-19,hombro[1]+18),turquesa,11)
        trazo((-19,hombro[1]+18),(-4,hombro[1]+37),piel,8)
    trazo(cadera,hombro,color,26)
    trazo(hombro,(hombro[0]+3,hombro[1]-13),piel,10)
    d.dot(*p(hombro[0]+5,hombro[1]-25),15*k,piel)
    d.dot(*p(hombro[0]+9,hombro[1]-27),2*k,blanco)
    codo=(hombro[0]+9+brazo*12,hombro[1]+20-brazo*8)
    mano=(codo[0]+16+brazo*6,codo[1]+9-brazo*17)
    trazo(hombro,codo,color,12)
    trazo(codo,mano,piel,8)
    d.dot(*p(*mano),6*k,piel)
    return p(*mano)

noche='#283354'
turquesa="#0f6b71"
def suelo(d,x,y,w=111):d.line(x-w/2,y,x+w/2,y,gris,3)
def letra(d,x,y,v,c=verde,r=17):
    d.dot(x,y,r,c);texto(d,x,y+7,v,2*r-4,blanco,20)
def equipo(d,x,y,c=azul):
    d.oval(x,y,29,16,c);d.dot(x,y,14,piel)
    d.path(f'M{x-13} {y-4} q13 -17 26 0 l-4 3 h-17 Z',noche)
def punto(d,x,y,vacante=True):
    d.box(x-78,y-61,156,122,menta,2,verde,3)
    d.line(x-73,y,x+73,y,blanco,2)
    if not vacante:d.line(x,y-59,x,y+59,blanco,2)
def tipo(d,x,y,nombre):
    if nombre=='izquierda':d.path(f'M{x-25} {y+23} l25 -45 25 45 Z',azul)
    else:d.dot(x,y,23,violeta)
def pasillo(d,y,libre=True):
    d.box(104,y-30,519,60,cielo,5)
    d.box(423,y-30,200,60,menta if libre else rosa,3)
    d.arrow(137,y,386,y,azul)
    d.line(415,y-32,415,y+32,noche,5)
    pos=625 if libre else 426
    d.box(pos,y-35,15,70,gris,1)
    texto(d,525,y+7,'Tramo libre' if libre else 'Muro',157,tinta,21)
def mot5(codigo):
    n=int(codigo)
    d=SVG((n+1)%5)
    d.box(17,12,686,237,blanco,19)
    pie=d.cap
    if n==1:
        for i,x in enumerate([195,525]):
            d.box(x-127,40,254,150,cielo,11)
            d.box(x-62,63,124,105,blanco,6,gris,3)
            d.dot(x-95+190*i,141,17,verde)
            d.arrow(x-37 if i==0 else x,117 if i==0 else 150,x+37 if i==0 else x,117 if i==0 else 83,violeta,6)
            etiqueta(d,x,['Apoyo izquierdo','Apoyo derecho'][i])
        pie('Punto verde · sostener el plano al girar la tarjeta')
    elif n==2:
        for i,(y,v) in enumerate([(78,4),(167,8)]):
            texto(d,113,y+9,['Izquierda','Derecha'][i],145)
            for j in range(v):
                d.box(211+j*54,y-29,53,56,cielo if i==0 else lila,1,gris,2)
            for j in range(4):letra(d,211+54*v*(j+1)/4,y,j+1,[verde,violeta][i],15)
        pie('Cuatro cuentas · un cuadro o dos por cuenta')
    elif n==3:
        for i in range(2):
            x=59+i*322
            d.box(x,54,278,106,[cielo,lila][i],13)
            for j,c in enumerate(['IID','DDI'][i]):letra(d,x+61+78*j,107,c,azul if c=='I' else violeta,27)
            etiqueta(d,x+139,['Primer grupo','Grupo invertido'][i])
        d.line(270,176,535,176,naranja,6)
        pie('La línea reúne tres contactos derechos')
    elif n==4:
        for i,x in enumerate([188,522]):
            d.box(x-130,37,260,150,[lila,cielo][i],12)
            tipo(d,x,83,['derecha','izquierda'][i])
            texto(d,x,159,['Espera','Ahora'][i],166)
            etiqueta(d,x,['Círculo · derecha','Triángulo · izquierda'][i])
        pie('La forma prepara y el mensaje decide')
    elif n==5:
        for i,y in enumerate([72,167]):
            letra(d,68,y,'AB'[i],azul if not i else verde)
            pasillo(d,y,i==1)
        etiqueta(d,360,'La línea oscura indica la meta',520)
        pie('¿Qué ocurre después de cruzar la meta?')
    elif n==6:
        for i,x in enumerate([190,528]):
            suelo(d,x,185,218)
            persona(d,x,184,1,3,.75,[verde,azul][i],19*i,True)
            etiqueta(d,x,['Marcha · con apoyo','Carrera · vuelo breve'][i])
        pie('Dos instantes del desplazamiento')
    elif n==7:
        for i,(y,paso) in enumerate([(78,2),(165,3)]):
            letra(d,71,y,'AB'[i])
            for j in range(12):d.box(117+45*j,y-33,45,66,[menta,cielo][i],0,gris,1)
            for j in range(12//paso):
                a=117+45*j*paso
                d.arrow(a+10,y,a+45*paso-9,y,[verde,azul][i],5)
        etiqueta(d,360,'Una flecha por paso',515)
        pie('Intervalos iguales · casillas del mismo tamaño')
    elif n==8:
        for i,x in enumerate([190,528]):
            d.box(x-139,39,278,153,[menta,arena][i],12)
            texto(d,x,88,['Primer tramo','Segundo tramo'][i],246)
            texto(d,x,145,[8,16][i],92,tinta,43)
            texto(d,x,177,'segundos',165)
        etiqueta(d,360,'Ambos tramos tienen igual longitud',532)
        pie('Registro simulado · consulta cómo se sintió')
    elif n==9:
        for i,x in enumerate([143,360,577]):
            d.box(x-87,44,174,133,[cielo,menta,arena][i],12)
            letra(d,x,70,'ABC'[i],[azul,verde,violeta][i])
            if i==0:d.arrow(x-47,126,x+47,126,azul)
            elif i==1:
                for j in [-1,1]:d.box(x+j*16-7,105,14,44,verde,4)
            else:d.star(x,127,34,violeta)
            etiqueta(d,x,['Avanzar','Estabilizarse','Señalar'][i],192)
        pie('Tres zonas en un trayecto individual')
    elif n==10:
        for i,x in enumerate([117,283,449,615]):
            suelo(d,x,191)
            persona(d,x,190,.96,[17,0,0,14][i],[0,.93,1,.7][i],[azul,verde,violeta,azul][i],[0,4,25,0][i])
            etiqueta(d,x,['Preparación','Despegue','Vuelo','Recepción'][i],155)
        pie('Un salto breve en el mismo lugar')
    elif n==11:
        for i,x in enumerate([195,520]):
            for j,v in enumerate(['Piernas','Brazos']):
                y=70+61*j
                texto(d,x-83,y+7,v,100,gris,18)
                for t in range(2):d.box(x-26+80*t,y-19,78,42,(cielo,menta)[j] if t==i*j else blanco,5,gris,1)
            etiqueta(d,x,['A · a la vez','B · después'][i])
        pie('Las columnas indican dos momentos seguidos')
    elif n==12:
        for i,x in enumerate([193,525]):
            punto(d,x,114)
            for j in range(2):
                a=x-28+j*(56+75*i)
                d.oval(a,128,14,23,noche)
                d.oval(a+4,91,16,10,noche)
            etiqueta(d,x,['A · dentro','B · un pie fuera'][i])
        pie('Ubicación de los apoyos · vista desde arriba')
    elif n==13:
        for i,x in enumerate([138,360,582]):
            suelo(d,x,187,149)
            if i==0:
                for j in range(2):
                    a=x-22+j*44
                    d.line(a,178,a,103,piel,21)
                d.oval(x,92,53,25,piel)
                d.arrow(x+70,169,x+70,98,azul,4)
            else:persona(d,x,186,1,7 if i==1 else 0,.7,verde if i==1 else violeta,0 if i==1 else 19)
            etiqueta(d,x,['A · dedos','B · con apoyo','C · salto mínimo'][i],195)
        pie('Tres formas de explorar el impulso')
    elif n==14:
        for i,y in enumerate([79,169]):
            letra(d,63,y,'AB'[i])
            d.box(110,y-40,524,80,cielo,7)
            d.line(265,y-40,265,y+40,gris,3)
            letra(d,302,y,'S',azul)
            d.arrow(337,y,477,y,verde,5)
            d.box(488,y-17,64,34,arena,4,madera,3)
            texto(d,520,y+6,'Caja',56,madera,17)
            for j in range(2):
                x=[580,617][j] if i==0 else 150+58*j
                letra(d,x,y,'E',violeta,15)
        etiqueta(d,360,'E indica espera y S indica salida',582)
        pie('El sector delantero debe quedar libre')
    elif n==15:
        for i,x in enumerate([107,311,511]):
            suelo(d,x,187,160)
            a,b=persona(d,x,186,1,[9,4,0][i],[0,.47,.83][i],[azul,verde,violeta][i])
            d.dot(a+[6,28,74][i],b-[14,18,11][i],14,oro,madera,2)
            etiqueta(d,x+16,['Sostener','Soltar','Completar'][i],173)
        pie('La pelota de espuma se separa de las manos')
    elif n==16:
        punto(d,338,101,False)
        d.arrow(146,184,146,51,tinta,5)
        texto(d,146,216,'Avance',134,gris,20)
        letra(d,338,185,'A',azul)
        letra(d,485,101,'B',violeta)
        texto(d,593,108,'Derecha',144,gris,20)
        etiqueta(d,338,'Salida',168)
        pie('Vista desde la salida · dos llegadas diferentes')
    elif n==17:
        tabla(d,[['Mano','Intento 1','Intento 2','Intento 3'],['Izquierda','Dentro','Fuera','Dentro'],['Derecha','Dentro','Dentro','Dentro']],635,43,55,38)
        etiqueta(d,360,'Registro ficticio de un participante',579)
        pie('Una zona igual para las dos manos')
    elif n==18:
        for i,x in enumerate([193,535]):
            punto(d,x,116,False)
            puntos=[(x-113,82),(x-120,115),(x-109,151)] if not i else [(x+29,35),(x+107,110),(x-24,191)]
            for a,b in puntos:d.dot(a,b,11,violeta)
            etiqueta(d,x,['A · agrupadas','B · dispersas'][i])
        pie('Las marcas indican la llegada de la ficha')
    elif n==19:
        for i,x in enumerate([193,529]):
            d.box(x-146,37,292,153,[cielo,lila][i],13)
            d.dot(x,114,14,oro,madera,2)
            for j in [-1,1]:
                equipo(d,x+72*j,114,azul if j==-1 else verde)
                signo=1-2*i
                d.arrow(x+(72+30*signo)*j,114,x+(72+53*signo)*j,114,noche,4)
            etiqueta(d,x,['A · hacia afuera','B · al centro'][i])
        pie('La flecha indica la dirección de cada gesto')
    elif n==20:
        for i,x in enumerate([195,522]):
            d.box(x-142,46,284,143,[cielo,menta][i],12)
            distancia=64+53*i
            d.dot(x,114,11,noche)
            for lado in [-1,1]:d.arrow(x+15*lado,114,x+distancia*lado,114,azul if not i else verde,6)
            etiqueta(d,x,['A · recorrido corto','B · recorrido amplio'][i],278)
        pie('La misma señal de inicio y de cierre')
    elif n==21:
        for i,x in enumerate([190,526]):
            d.box(x-143,24,286,182,[cielo,menta][i],11)
            d.dot(x,115,10,oro)
            for j in [-1,1]:
                for k in [-1,1]:
                    a=x+87*j;b=118+49*k
                    d.dot(a,b,14,noche)
                    if i:d.arrow(a-19*j,b-10*k,a-60*j,b-34*k,violeta,4)
                    else:d.arrow(a,b-17,a,b-41,violeta,4)
            etiqueta(d,x,['Al frente','Al centro'][i])
        pie('Las posiciones se mantienen al orientar los gestos')
    elif n==22:
        for i,y in enumerate([75,152]):
            letra(d,78,y,'AB'[i],verde if not i else azul)
            d.line(124,y,636,y,linea,4)
            for j in range(4+4*i):
                x=124+j*(64 if i else 128)
                d.dot(x,y,16,verde if (not i or j%2==0) else blanco,verde,3)
                texto(d,x,y+6,j+1,23,blanco if not i or j%2==0 else verde,17)
            d.line(636,y-20,636,y+20,gris,4)
        etiqueta(d,360,'Círculo lleno · realizar un gesto',526)
        pie('El mismo periodo con cuatro y ocho señales')
    elif n==23:
        for i,x in enumerate([191,529]):
            d.box(x-135,30,270,161,[menta,cielo][i],11)
            d.line(x,154,x,116,verde,8)
            d.oval(x-21,125,22,10,verde)
            d.oval(x+19,112,19,10,verde)
            if not i:
                d.arrow(x,94,x,49,verde,6)
            else:
                d.path(f'M{x-73} 93 Q{x} 6 {x+73} 93','none',violeta,14)
            etiqueta(d,x,['Crecer · abrirse','Cuidar · cubrir'][i])
        pie('Dos gestos diferentes para una relación')
    elif n==24:
        for i,x in enumerate([194,525]):
            d.box(x-135,30,270,159,[menta,cielo][i],12)
            d.dot(x,109,14,oro,madera,2)
            for j in [-1,1]:
                a,b=(99,29) if not i else (29,99)
                d.arrow(x+a*j,109,x+b*j,109,violeta,6)
            etiqueta(d,x,['Hacia el centro','Desde el centro'][i])
        pie('Describe primero el gesto y luego lo que sugiere')
    else:raise ValueError('Esquema motriz desconocido')
    return d.out()
