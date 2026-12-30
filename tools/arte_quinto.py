"""Bocetos de apoyo para cuatro proyectos visuales escolares de quinto de primaria."""
from math import sin,cos,pi
from figures import SVG,ink as tinta,blue as azul,mint as verde,red as rojo,white as blanco,gray as gris,violet as violeta,orange as naranja,gold as oro
from tecnologia_quinto import texto

agua,cielo,verde_claro,sol,rosa,lila,linea='#96daec','#d5ecf7','#acd973','#ffdda0','#fac09b','#ece3fa','#82999e'
teja,tierra,muro,noche,hoja,luz,turquesa='#b44828','#874927','#e57743','#283456','#fff6df','#f2d6a7','#146b69'

def forma(d,puntos,color,borde='none',ancho=0):
    d.path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in puntos)+' Z',color,borde,ancho)

def etiqueta(d,x,t,ancho=300):
    texto(d,x,232,t,ancho,tinta,22)

def arbol(d,x,y,k=1,sombra=0):
    if sombra:d.oval(x+sombra*29*k,y,39*k,7*k,'#b08a60')
    d.line(x,y,x,y-76*k,tierra,k*12)
    for i,j,r in [(-18,67,25),(16,71,26),(0,92,30)]:
        d.dot(x+i*k,y-j*k,r*k,verde)
    for i,j,r in [(-20,76,14),(-9,101,14),(21,78,9)]:
        d.dot(x+i*k,y-j*k,r*k,verde_claro)

def banca(d,x,y,k=1,sombra=0):
    if sombra:d.oval(x+24*sombra*k,y+4*k,62*k,6*k,'#b08a60')
    for a in [-45,45]:
        d.line(x+a*k,y,x+a*k,y-55*k,noche,k*5)
    for j,c in [(60,teja),(47,muro),(30,teja)]:
        d.box(x-54*k,y-j*k,108*k,10*k,c,2)

def galeria(d,x,y,ancho=246,alto=90):
    d.box(x,y,ancho,alto,muro,0)
    for i in range(4):
        a=x+ancho*(i+.11)/4;b=ancho*.78/4
        d.path(f'M{a} {y+alto} V{y+alto*.55} c0 {-alto*.60} {b} {-alto*.60} {b} 0 V{y+alto}',noche,hoja,3)
    d.line(x,y+4,x+ancho,y+4,teja,5)

def patio(d,x,letras=0):
    d.box(x,25,270,173,cielo,8)
    galeria(d,x,93,270,70)
    d.box(x,163,270,37,luz,0)
    banca(d,x+145,187,.87,1);arbol(d,x+77,190,1.04,1)
    if letras:
        a,b=(x+120,163) if letras==1 else (x+155,56)
        d.box(a-100,b-22,200,34,hoja,6)
        texto(d,a,b,'Leemos en el patio',192,noche,19)

def ave(d,x,y,k=1,sentido=1,color=azul,detalle=False,pico_corto=False):
    def p(a,b):return x+a*sentido*k,y+b*k
    d.oval(x,y,32*k,22*k,color)
    d.dot(*p(26,-19),18*k,color)
    forma(d,[p(38,-27),p(48,-28) if pico_corto else p(82,-39),p(40,-16)],color)
    forma(d,[p(7,-6),p(-46,-65),p(-34,-12),p(-5,12)],color)
    for i,(a,b) in enumerate([(-61,57),(-28,69)]):
        d.line(*p(-14+8*i,11),*p(a,b),color,6*k)
        d.oval(*p(a,b),10*k,12*k,color)
    if detalle:
        d.dot(*p(29,-23),4*k,blanco)
        d.dot(*p(30,-24),2*k,noche)
        forma(d,[p(3,-6),p(-42,-57),p(-30,-12),p(-7,8)],verde_claro)
        forma(d,[p(21,-9),p(42,-17),p(31,0)],turquesa)

def tarjeta(d,x,ave_x=0,nombre=0,falta=False,desplaza=0):
    d.box(x-90,29,180,176,hoja,7,tierra,2)
    d.dot(x,94,48,oro)
    ave(d,x+ave_x,94+desplaza,.67,pico_corto=falta)
    if nombre:
        d.box(x-81,159,162,36,blanco,6)
        texto(d,x,184,'Biblioteca Alas',152,noche,19)
    else:
        d.box(x-74,158,148,34,'none',5,tierra,2)

def buho(d,x,y=126,k=1,alas=True,textura=0,nota=0):
    def p(a,b):return x+a*k,y+b*k
    d.oval(*p(0,69),79*k,10*k,'#c9bbc1')
    d.path(f'M{x-52*k} {y-56*k} q{-58*k} {124*k} {23*k} {127*k} h{58*k} q{81*k} {-3*k} {23*k} {-127*k} Z',muro,teja,2)
    if alas:
        for j in [-1,1]:
            d.oval(*p(j*58,14),23*k,42*k,teja)
            if textura:
                for a,b in [(0,-6),(-6,6),(6,6),(0,19),(-6,31),(6,31)]:d.dot(*p(j*58+a,b),4*k,rosa)
    if textura==2:
        for j in range(3):
            for i in range(5):d.dot(*p(-30+i*15,19+j*15),4*k,teja)
    for a in [-24,24]:
        d.dot(*p(a,-17),22*k,hoja)
        d.dot(*p(a,-17),10*k,noche)
        d.dot(*p(a-4,-21),3*k,blanco)
    forma(d,[p(-11,-3),p(11,-3),p(0,13)],oro)
    d.oval(*p(0,-55),58*k,16*k,teja)
    d.oval(*p(0,-55),42*k,9*k,tierra)
    if nota:
        d.box(*p(-34,-93),68*k,40*k,hoja,2,tierra,1)
        if nota==2:d.box(*p(-34,-76),68*k,96*k,hoja,4,tierra,2)
        for j in range(2):d.line(*p(-15,-84+10*j),*p(15,-84+10*j),gris,2)

def bote(d,x,y,k=1,proa=True):
    if not proa:
        d.oval(x,y,79*k,16*k,tierra)
        return
    forma(d,[(x-85*k,y-15*k),(x+39*k,y-15*k),(x+88*k,y-35*k),(x+53*k,y+13*k),(x-66*k,y+13*k)],tierra)
    d.line(x-73*k,y-6*k,x+55*k,y-6*k,sol,4*k)
    d.line(x-15*k,y-12*k,x-15*k,y-30*k,noche,5*k)
    d.line(x-37*k,y-30*k,x+5*k,y-30*k,noche,6*k)

def rio(d,x,arriba=True,proa=True):
    d.box(x-145,41,290,151,verde_claro,8)
    if arriba:
        d.path(f'M{x-145} 100 q70 -29 142 -2 t148 -2 v48 q-80 28 -148 3 t-142 -1 Z',agua)
        for a in [-75,56]:
            d.box(x+a-12,61,24,117,gris,0)
            for j in range(6):d.line(x+a,67+19*j,x+a,75+19*j,hoja,3)
        for a in [-121,-33,7,108]:
            d.box(x+a-10,59,20,17,teja,2);d.box(x+a-10,159,20,17,teja,2)
    else:
        d.box(x-145,41,290,66,cielo,6)
        for i in range(11):d.dot(x-124+25*i,91-6*sin(i*2),18,verde)
        d.box(x-145,103,290,89,agua,0)
        for j in [-1,1]:
            d.path(f'M{x+94*j-33} 168 q18 9 35 0 t33 0','none',azul,3)
        bote(d,x,141,.98,proa)

def ar5(codigo):
    n=int(codigo)
    d=SVG((n+1)%5)
    d.box(17,12,686,237,blanco,18)
    pie=d.cap
    if n==1:
        galeria(d,40,72,184,98)
        arbol(d,307,183,1.16)
        banca(d,370,186,.8)
        d.arrow(420,122,452,122,verde,4)
        d.box(473,40,205,156,cielo,6)
        galeria(d,473,86,205,86)
        banca(d,592,187,.69)
        arbol(d,531,185,.97)
        for x,v in [(131,'Arcos de referencia'),(333,'Recuerdo'),(577,'Patio inventado')]:etiqueta(d,x,v,193)
        pie('Dos referencias para una idea propia')
    elif n==2:
        d.box(55,29,610,174,cielo,9)
        forma(d,[(55,205),(55,123),(665,123),(665,205)],verde_claro)
        forma(d,[(98,205),(365,123),(612,205)],hoja)
        d.line(55,123,665,123,verde,3)
        for x in [98,612]:d.line(x,205,365,123,violeta,5)
        for x in [131,244,302,424,472,566]:
            y=123+abs(x-365)*.31
            d.line(x,y,x,123-abs(x-365)*.31,tierra,6)
        d.dot(365,123,9,rojo)
        texto(d,365,69,'Punto de fuga',239,noche)
        d.line(365,78,365,104,rojo,3)
        etiqueta(d,357,'Línea verde · horizonte',550)
        pie('Las dos guías del piso van al mismo punto')
    elif n==3:
        d.box(66,25,590,181,hoja,9)
        forma(d,[(88,34),(525,104),(525,135),(88,198)],muro)
        for i,(a,b) in enumerate([(103,267),(288,395),(408,463)]):
            fondo=lambda x:210-.152*x
            alto=lambda x:32+.155*x
            d.path(f'M{a} {fondo(a)} L{a} 114 Q{(a+b)/2} {alto(a)-25} {b} 114 V{fondo(b)}',noche,blanco,4)
        d.line(88,34,621,120,verde,3)
        d.line(88,198,621,120,verde,3)
        d.dot(621,120,8,rojo)
        etiqueta(d,155,'Cerca',211);etiqueta(d,511,'Lejos',211)
        pie('Galería aproximada con tres aberturas')
    elif n in [4,5]:
        for i,x in enumerate([191,527]):
            d.box(x-139,29,278,168,cielo,9)
            d.box(x-139,163,278,35,luz,0)
            if n==4:
                if i==0:arbol(d,x-27,183,1.14)
                banca(d,x,181,1.41)
                if i==1:arbol(d,x-27,183,1.14)
                etiqueta(d,x,['Tronco detrás','Tronco delante'][i])
            else:
                lado=[1,-1][i]
                d.dot(x-lado*95,60,22,oro)
                arbol(d,x-36,179,1,lado);banca(d,x+47,182,.82,lado)
                etiqueta(d,x,['Luz desde la izquierda','Luz desde la derecha'][i])
        pie('Dónde se detienen las líneas del respaldo' if n==4 else 'Las sombras cambian al mover la luz')
    elif n==6:
        for i,x in enumerate([54,394]):
            patio(d,x,i+1)
            etiqueta(d,x+135,['A · sobre la escena','B · en el cielo'][i])
        pie('El mismo mensaje en dos posiciones')
    elif n==7:
        ave(d,153,107,.95,1,violeta,True)
        ave(d,365,107,.91,1,azul)
        tarjeta(d,571,0,True)
        for x,t in [(150,'Rasgos'),(368,'Silueta'),(570,'Exlibris')]:etiqueta(d,x,t,190)
        pie('Del colibrí observado a una marca propia')
    elif n==8:
        for i,x in enumerate([187,532]):
            d.box(x-111,34,222,167,[rosa,hoja][i],5,tierra,2)
            d.dot(x,44,6,rojo)
            ave(d,x,113,.95,2*i-1)
            etiqueta(d,x,['Matriz · izquierda','Estampa · derecha'][i])
        d.arrow(323,110,390,110,verde,5)
        pie('El borde de arriba conserva la marca roja')
    elif n==9:
        d.box(51,32,216,167,rosa,9,tierra,2);ave(d,161,111,.93,-1)
        etiqueta(d,157,'De frente')
        d.box(360,151,274,41,rosa,3,tierra,2)
        for x,w in [(397,83),(500,96)]:
            d.box(x,116,w,35,azul,1)
            d.line(x,112,x+w,112,violeta,6)
        texto(d,497,60,'Película de color',257,violeta,21)
        d.arrow(444,70,444,99,violeta,3)
        etiqueta(d,494,'De perfil · parte elevada')
        pie('Solo la figura elevada recibe pintura')
    elif n==10:
        for i,x in enumerate([143,360,578]):
            d.box(x-96,36,192,162,hoja,8)
            if i==2:ave(d,x-8,115,.79,1,'#92b5cd')
            ave(d,x,112,.79,1,'#a6cada' if i==0 else azul)
            if i==0:
                for j in range(17):d.dot(x+18*cos(j*4),112+13*sin(j*5),1+j%4,hoja)
            etiqueta(d,x,['Pálida','Nítida','Desplazada'][i],203)
        pie('Tres huellas con la misma silueta')
    elif n==11:
        for i,x in enumerate([173,535]):
            d.box(x-112,38,224,167,hoja,5)
            d.path(f'M{x-119} 89 V31 h55','none',rojo,6)
            d.dot(x,119,62,oro)
            if i:ave(d,x,114,.86)
            etiqueta(d,x,['Primera capa','Segunda capa'][i])
        d.arrow(313,120,400,120,verde,5)
        pie('La esquina roja ayuda a repetir la posición')
    elif n==12:
        for i,x in enumerate([142,360,578]):
            tarjeta(d,x,0,0,i==0,45 if i==1 else 0)
            etiqueta(d,x,['A · pico cortado','B · sin espacio','C · franja libre'][i],188)
        pie('¿Qué tarjeta permite escribir el nombre?')
    elif n==13:
        d.oval(144,182,87,12,lila)
        d.path('M64 94 Q73 184 144 184 Q215 184 224 94 Z',muro,teja,3)
        d.oval(144,94,80,22,teja)
        d.oval(144,94,64,15,tierra)
        d.arrow(250,120,326,120,verde)
        buho(d,437,120,1)
        buho(d,588,130,.86,nota=1)
        etiqueta(d,144,'Recipiente',205)
        etiqueta(d,507,'Dos pruebas del personaje',329)
        pie('Una abertura en el cuerpo de un búho')
    elif n==14:
        for y in [63,175]:d.line(59,y,442,y,linea,2)
        buho(d,150,119,.80)
        d.oval(361,119,55,56,muro)
        d.oval(361,70,41,10,tierra)
        d.oval(344,130,31,35,teja)
        forma(d,[(406,108),(444,123),(406,130)],oro)
        d.dot(395,100,14,hoja);d.dot(395,100,7,noche)
        d.oval(565,117,65,61,muro)
        d.oval(565,117,39,40,tierra)
        forma(d,[(552,170),(565,197),(578,170)],oro)
        for i,x in enumerate([152,362,565]):etiqueta(d,x,['Frente','Perfil','Desde arriba'][i],181)
        pie('La misma pieza vista desde tres posiciones')
    elif n==15:
        d.dot(151,109,66,muro)
        d.box(78,166,145,30,blanco,0)
        d.line(117,166,185,166,teja,3)
        for j,x in enumerate([359,567]):
            d.path(f'M{x-64} 50 Q{x-115} 180 {x-31} 180 h62 Q{x+115} 180 {x+64} 50 Z',muro,teja,3)
            a=0 if j else -14
            d.path(f'M{x-43+a} 47 Q{x-69+a} 155 {x-26+a} 155 h52 Q{x+69+a} 155 {x+43+a} 47 Z',blanco)
            d.line(x-31,181,x+31,181,tierra,4)
        d.arrow(355,27,355,98,verde,4)
        for i,x in enumerate([151,359,567]):etiqueta(d,x,['Base plana','Lado delgado','Paredes parejas'][i],193)
        pie('Corte imaginario · conservar el fondo')
    elif n==16:
        for i,x in enumerate([174,528]):
            buho(d,x-16,117,.93,False)
            if i==0:
                d.oval(x+73,129,23,39,teja)
                d.dot(x+50,132,5,oro)
            else:
                d.oval(x+51,129,23,39,teja)
                d.line(x+34,106,x+34,151,oro,6)
            etiqueta(d,x,['Contacto pequeño','Franja de unión'][i],273)
        pie('El amarillo indica la zona de contacto')
    elif n==17:
        for i,x in enumerate([207,519]):
            buho(d,x,116,1.13,True,2-i)
            etiqueta(d,x,['Huellas en toda la figura','Huellas en las alas'][i],286)
        pie('Un cambio de textura separa alas y pecho')
    elif n==18:
        for i,x in enumerate([198,522]):
            buho(d,x,124,1,True,1,2-i)
            etiqueta(d,x,['Nota larga','Nota corta'][i],252)
        pie('Comparar la posición del papel y los ojos')
    elif n==19:
        rio(d,197)
        rio(d,523,False)
        etiqueta(d,197,'Rímac · Lima',275)
        etiqueta(d,523,'Madre de Dios · Puerto Maldonado',310)
        pie('Dos escenas en el mismo mural de papel')
    elif n==20:
        for i,x in enumerate([198,519]):
            d.box(x-143,46,286,141,agua,8)
            if not i:
                d.path(f'M{x-98} 87 H{x+23} Q{x+67} 90 {x+106} 119 Q{x+67} 150 {x+23} 151 H{x-98} Z',tierra)
                d.path(f'M{x-83} 97 H{x+22} Q{x+56} 100 {x+89} 119 Q{x+56} 140 {x+22} 141 H{x-83} Z',luz)
                d.box(x-24,88,20,63,tierra,2)
            else:
                d.box(x-143,46,286,97,cielo,6)
                bote(d,x,141,1.16)
                d.arrow(602,64,619,95,verde,4)
            etiqueta(d,x,['Desde arriba','De costado'][i],240)
        pie('El mismo bote · ancho y altura de la proa')
    elif n==21:
        for i,(x,u) in enumerate([(142,39),(499,78)]):
            d.box(x-u*2,116-u,4*u,2*u,cielo,0)
            bote(d,x,116+u*.25,u/47)
            for j in range(-2,3):d.line(x+j*u,116-u,x+j*u,116+u,gris,1.7)
            for j in range(-1,2):d.line(x-2*u,116+j*u,x+2*u,116+j*u,gris,1.7)
            etiqueta(d,x,['Lado de 1 cm','Lado de 2 cm'][i],235)
        d.arrow(242,116,312,116,verde)
        pie('Cuatro columnas y dos filas en ambos dibujos')
    elif n==22:
        for i,x in enumerate([145,362,579]):
            d.box(x-95,43,190,148,hoja,6)
            if i==0:
                for j in range(5):d.path(f'M{x-77} {65+j*26} q20 -10 40 0 t40 0 t40 0 t36 0','none',noche,3)
            elif i==1:
                for j in range(8):
                    for k in range(13):d.line(x-81+k*13,67+j*16,x-74+k*13,55+j*16,noche,2.4)
            else:
                for j in range(6):
                    for a in [x-83,x+47] if 1<=j<=4 else [x-79,x-39,x+1,x+41]:
                        d.path(f'M{a} {64+22*j} q9 -9 18 0 t18 0','none',noche,2.5)
                forma(d,[(x-44,117),(x+14,117),(x+42,105),(x+24,134),(x-28,134)],noche)
            etiqueta(d,x,['Agua','Orilla','Bote y espacio'][i],189)
        pie('Pruebas de trama con un solo color')
    elif n==23:
        for i,(x,t) in enumerate([(152,'Composición'),(360,'Texturas'),(568,'Revisión')]):
            d.box(x-84,41,168,138,[cielo,sol,lila][i],10)
            if i==0:
                d.box(x-70,57,140,104,verde_claro,5)
                d.path(f'M{x-70} 91 q38 -26 72 0 t68 0 v38 q-34 25 -68 0 t-72 0 Z',agua)
                d.box(x-9,62,23,94,gris,0)
            elif i==1:
                for j in range(6):d.path(f'M{x-60} {71+17*j} q14 -10 30 0 t30 0 t30 0 t30 0','none',tierra,3)
            else:
                d.dot(x-13,94,35,blanco,noche,6)
                d.line(x+12,119,x+44,151,noche,9)
                d.path(f'M{x-30} 95 l13 12 21 -24','none',verde,5)
            if i<2:d.arrow(x+87,114,x+121,114,verde,4)
            etiqueta(d,x,t,189)
        d.arrow(558,195,162,195,verde,3)
        pie('Los tres roles se alternan por rondas')
    elif n==24:
        for j,x in enumerate([198,523]):
            rio(d,x,False,bool(j))
            etiqueta(d,x,['Prueba · parece una hoja','Ajuste · proa y asiento'][j],299)
        pie('¿Qué forma sugiere una embarcación?')
    else:raise ValueError('Esquema visual desconocido')
    return d.out()
