"""Esquemas para leer modelos físicos y químicos de segundo de secundaria."""
from math import sin, cos, pi
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, verde, violeta, gris, cielo, agua, menta, arena, rosa, lila, madera, oscuro, linea, tabla
from fisica_secundaria_uno import rotulo, tarjeta, grafica

def fisica8(codigo):
    n=int(codigo)
    d=SVG(n%5)
    d.box(18,12,684,244,blanco,18)
    funcion=materia if n<=12 else ondas if n<=24 else calor if n<=30 else movimiento if n<=36 else trabajo
    titulo=funcion(d,n)
    assert titulo,n
    d.cap(titulo,tinta)
    return d.out()

def bandas(d,datos,escala,unidad,origen=205,alto=46):
    for i,(concepto,valor,tono) in enumerate(datos):
        y=132+((i-(len(datos)-1)/2)*(alto+17))
        rotulo(d,(origen+25)/2,y+7,concepto,origen-40)
        d.box(origen,y-alto/2,valor*escala,alto,tono,5)
        rotulo(d,origen+valor*escala/2,y+7,str(valor).replace('.',',')+' '+unidad,valor*escala-8,blanco,21)

def segmento(d,a,b,color=gris):
    d.line(*a,*b,color,4)

def materia(d,n):
    if n in (1,2,5):
        niveles={1:[0,2,5],2:[0,2,6],5:[-8,-3,0,3]}[n]
        def altura(v):
            return 222-182*(v-niveles[0])/(niveles[-1]-niveles[0])
        for valor in niveles:
            y=altura(valor)
            d.line(130,y,647,y,gris if valor>=0 else violeta,3)
            rotulo(d,79,y+7,str(valor).replace('-','−')+' eV',84)
        if n==1:
            d.arrow(286,altura(2)-4,286,altura(5)+5,verde,6)
            tarjeta(d,455,96,200,46,'Absorbe 3 eV',menta)
            rotulo(d,392,202,'Estado inicial a 2 eV',392,gris,20)
            return 'La diferencia de energía decide el salto'
        if n==2:
            for x,a,b,tono in [(178,6,0,azul),(375,6,2,violeta),(526,2,0,verde)]:
                d.arrow(x,altura(a)+5,x,altura(b)-5,tono,5)
                rotulo(d,x+59,(altura(a)+altura(b))/2+7,f'{a-b} eV',89,tono)
            return 'Una emisión directa o dos en cascada'
        d.arrow(175,altura(-8)-3,175,altura(-3)+4,azul,5)
        d.arrow(406,altura(-8)-3,406,altura(3)+5,verde,5)
        rotulo(d,258,192,'+5 eV',100,azul)
        rotulo(d,504,192,'+11 eV',123,verde)
        rotulo(d,546,77,'Libre con 3 eV',189,verde,19)
        rotulo(d,284,77,'Umbral en 0 eV',196,gris,19)
        return 'Excitación e ionización desde −8 eV'
    if n==3:
        for i,(titulo,cantidad,tono) in enumerate([('A · 400 THz',6,azul),('B · 800 THz',3,violeta)]):
            y=74+i*115
            rotulo(d,122,y+7,titulo,176)
            ancho=432/cantidad
            for j in range(cantidad):
                x=221+j*ancho
                d.box(x+3,y-32,ancho-6,64,tono,10)
                rotulo(d,x+ancho/2,y+8,6//cantidad,54,blanco,25)
        return 'Cada fila suma seis unidades de energía'
    if n==4:
        bandas(d,[('1 eV',1240,azul),('2 eV',620,rojo),('4 eV',310,violeta)],.396,'nm',157)
        return 'Longitud de onda en el vacío, en nanómetros'
    if n==6:
        for i,(letra,datos) in enumerate([('A',[420,510,640]),('B',[470,510,660]),('Muestra',[420,470,510,640,660])]):
            y=39+i*62
            rotulo(d,85,y+26,letra,115)
            d.box(150,y,522,40,tinta,5)
            for v in datos:
                x=173+1.96*(v-420)
                d.line(x,y+6,x,y+34,{420:'#b398ff',470:'#7acaff',510:'#5afab4',640:'#ff8061',660:'#ff6477'}[v],8)
                if i==2:rotulo(d,x,228,v,37,tinta,18)
        return 'Líneas simuladas en nm · Coincidencia en 510'
    if n in (7,8):
        datos=[('Na',[2,8,1]),('Cl',[2,8,7])] if n==7 else [('Li',[2,1]),('Na',[2,8,1]),('K',[2,8,8,1])]
        for j,(letra,reparto) in enumerate(datos):
            x=[192,528][j] if n==7 else [142,360,578][j]
            for i,c in enumerate(reparto):
                r=27+19*i
                tono=violeta if i+1==len(reparto) else azul
                d.dot(x,115,r,'none',linea,2)
                for k in range(c):
                    a=2*pi*k/c-pi/2
                    d.dot(x+r*cos(a),115+r*sin(a),6 if tono==azul else 8,tono)
            rotulo(d,x,121,letra,43,tinta,18)
            rotulo(d,x,232,' · '.join(map(str,reparto)),210)
        return 'Reparto por capas · En morado, la capa exterior' if n==7 else 'Un electrón externo en tres metales del grupo 1'
    if n==9:
        for j,v in enumerate([160,140,120]):
            x=145+215*j
            r=v/2
            d.dot(x,120,r,[cielo,menta,lila][j],gris,2)
            d.dot(x,120,6,tinta)
            d.arrow(x,120,x+r,120,tinta,3)
            rotulo(d,x,234,f'{v} pm',172)
        return 'Radios simulados con un solo criterio de medida'
    if n==10:
        bandas(d,[('A · 2 capas',6,azul),('B · 3 capas',5,verde),('C · 4 capas',4,violeta)],75,'eV')
        return 'Energía mínima para retirar el primer electrón'
    if n==11:
        for i in range(4):
            x=120+i*160
            d.box(x-70,41,140,192,cielo,14)
            for j in range(2):
                d.dot(x-30+60*j,183,24,verde)
                rotulo(d,x-30+60*j,190,'−1',40,blanco,20)
            d.dot(x,95,36,violeta)
            rotulo(d,x,103,'+2',58,blanco,25)
        return 'Cuatro iones de magnesio y ocho de cloruro'
    if n==12:
        d.box(43,74,634,110,arena,20)
        for j in range(8):
            for y in (95,163):
                x=87+78*j
                d.dot(x,y,14,madera)
                rotulo(d,x,y+6,'+',25,blanco,18)
        d.line(360,54,360,203,gris,3)
        d.arrow(319,130,103,130,azul,5)
        d.arrow(405,130,584,130,verde,5)
        rotulo(d,198,47,'16 hacia la izquierda',297,azul)
        rotulo(d,529,47,'10 hacia la derecha',283,verde)
        rotulo(d,360,233,'Corriente convencional hacia la derecha',584)
        return 'Balance de cruces de electrones en una sección'

def ondas(d,n):
    if n==13:
        for j,(nombre,signo) in enumerate([('Extremo fijo',1),('Extremo libre',-1)]):
            x=55+j*336
            rotulo(d,x+132,48,nombre,280)
            d.line(x,142,x+262,142,linea,3)
            d.line(x+262,72,x+262,214,tinta,6)
            if signo<0:d.dot(x+262,142,11,blanco,tinta,4)
            d.path(f'M{x+30} 142 q50 {signo*109} 100 0','none',violeta,5)
            d.path(f'M{x+145} 142 q50 -109 100 0','none',azul,5)
            d.arrow(x+160,72,x+225,72,azul,4)
            d.arrow(x+109,219,x+41,219,violeta,4)
        return 'Azul al llegar y morado al regresar'
    if n==14:
        for x in [66,642]:
            d.box(x-8,35,16,191,gris,4)
        d.box(244,64,28,134,verde,9)
        for a,b,v in [(238,82,'34 m'),(280,626,'68 m')]:
            d.arrow(a,96,b,96,azul,4)
            d.arrow(b,159,a,159,violeta,4)
            rotulo(d,(a+b)/2,136,v,128)
        rotulo(d,157,220,'Eco a los 0,2 s',166,gris,19)
        rotulo(d,457,220,'Eco a los 0,4 s',230,gris,19)
        return 'Dos paredes opuestas separadas por 102 m'
    if n==15:
        for j,(nombre,instante,color) in enumerate([('Onda P',10,azul),('Onda S',20,violeta)]):
            y=77+j*90
            rotulo(d,89,y+7,nombre,121,color)
            d.line(167,y,653,y,linea,3)
            inicio=167+18*instante
            trazo=' '.join(f'L{inicio+k} {y-25*sin(k*pi/10)*(1-k/110)}' for k in range(106))
            d.path(f'M{inicio} {y} '+trazo,'none',color,4)
            d.line(inicio,y-33,inicio,y+34,color,2)
            rotulo(d,inicio-42,y-19,f'{instante} s',63,color,18)
        d.arrow(167,217,652,217,gris,3)
        rotulo(d,389,242,'Tiempo desde el inicio',455,gris,19)
        return 'Llegadas simuladas de una fuente a 60 km'
    if n==16:
        for j,(rotulo_corto,datos,color) in enumerate([('Pulso A',[1,4,1],azul),('Pulso B',[-1,-3,-1],violeta),('Suma',[0,1,0],verde)]):
            x=135+j*222
            rotulo(d,x,40,rotulo_corto,186,color)
            d.line(x-93,147,x+93,147,linea,3)
            puntos=[(x-68+68*k,147-18*v) for k,v in enumerate(datos)]
            for a,b in zip(puntos,puntos[1:]):segmento(d,a,b,color)
            for (a,b),v in zip(puntos,datos):
                d.dot(a,b,7,color)
                rotulo(d,a,b+(26 if v<0 else -13),str(v).replace('-','−'),51,color,19)
        return 'Desplazamientos en cm en las mismas tres marcas'
    if n==17:
        for x,paso,fondo,tono,frase in [(62,72,cielo,azul,'12 cm/s'),(350,48,menta,verde,'8 cm/s')]:
            d.box(x,76,288,118,fondo,1)
            for k in range(288//paso):d.line(x+k*paso,76,x+k*paso,194,tono,4)
            rotulo(d,x+144,52,frase,217,tono)
            rotulo(d,x+144,228,f'{paso//24} cm entre crestas',255)
        d.line(638,76,638,194,verde,4)
        return 'Cuatro crestas por segundo a ambos lados'
    if n==18:
        grafica(d,[0,2,4,6,8,10,12],[0,12,24,36,48],[([(0,0),(4,24),(8,48)],azul,''),([(0,0),(6,24),(12,48)],violeta,'')],'Tiempo (s)','Distancia (m)')
        rotulo(d,572,35,'6 m/s',112,azul,18)
        rotulo(d,661,60,'4 m/s',72,violeta,18)
        return 'El retraso se duplica de 24 a 48 metros'
    if n==19:
        for i in range(9):
            x=93+25*i
            d.line(x,33,x,233,linea,1)
            d.line(93,33+25*i,293,33+25*i,linea,1)
        d.line(60,133,314,133,gris,6)
        d.arrow(118,83,168,133,azul,4)
        d.arrow(168,133,268,33,verde,4)
        for k in range(10):
            x=168+10*k
            y=133+10*k
            d.line(x,y,x+4,y+4,violeta,3)
        for a,b,v in [(118,83,'A'),(168,133,'P'),(268,33,'B'),(268,233,'B′')]:
            d.dot(a,b,6,tinta)
            rotulo(d,a-15,b+5 if v!='P' else b+21,v,32,tinta,17)
        for j,(etiqueta,tono) in enumerate([('A (0, 2) y B (6, 4)',cielo),('Auxiliar B′ (6, −4)',lila),('Reflexión P (2, 0)',menta)]):
            tarjeta(d,497,63+71*j,309,55,etiqueta,tono)
        return 'La prolongación auxiliar ubica la reflexión'
    if n==20:
        for i,r in enumerate([4,7]):
            y=87+111*i
            d.line(93,y,630,y,linea,2)
            d.dot(93,y,10,azul)
            x=93+38*r
            d.line(x,y-30,x,y+32,gris,6)
            d.dot(93+76*r,y,10,blanco,violeta,4)
            for a,v in [(93,'Objeto'),(x,f'{r} cm'),(93+76*r,f'{2*r} cm')]:rotulo(d,a,y-39,v,121,tinta,19)
            for a in (93+19*r,93+57*r):rotulo(d,a,y+30,f'{r} cm',116,gris,18)
        return 'Objeto, espejo e imagen a la misma escala'
    if n==21:
        bandas(d,[('n = 1',300000,azul),('n = 1,5',200000,verde),('n = 2',150000,violeta)],.00158,'km/s',169)
        return 'Rapidez de la luz en medios ideales'
    if n==22:
        d.box(47,29,626,212,lila,15)
        d.box(47,83,626,96,cielo,1)
        for y in [83,179]:d.line(47,y,673,y,gris,2)
        d.arrow(58,178,350,83,azul,4)
        d.arrow(350,83,642,178,verde,4)
        d.line(350,43,350,173,gris,2)
        rotulo(d,169,64,'Revestimiento',218,violeta,20)
        rotulo(d,601,65,'Normal',129,gris,19)
        d.line(525,58,359,58,gris,2)
        rotulo(d,293,144,'72°',75,azul,21)
        rotulo(d,418,144,'72°',75,verde,21)
        rotulo(d,363,220,'Núcleo de mayor índice entre las líneas',575)
        return 'Reflexión interna total con ángulo crítico de 60°'
    if n==23:
        x=130
        y=60
        d.line(x,y,x+526,y,gris,2)
        rotulo(d,403,44,'Dirección de referencia',470,gris,19)
        for angulo,color,altura in [(38,rojo,109),(40,verde,162),(43,violeta,215)]:
            a=angulo*pi/180
            d.line(x,y,x+264*cos(a),y+264*sin(a),color,4)
            d.line(412,altura,479,altura,color,6)
            rotulo(d,575,altura+7,{38:'Rojo',40:'Verde',43:'Violeta'}[angulo]+f' · {angulo}°',178,color,20)
        d.dot(x,y,7,tinta)
        return 'Direcciones de salida en el modelo del prisma'
    if n==24:
        d.dot(372,121,91,cielo,azul,3)
        angulo=59.4*pi/180
        refractado=40.2*pi/180
        puntos=[]
        a=pi-angulo
        for j in range(3):
            puntos.append((372+91*cos(a),121-91*sin(a)))
            a-=pi-2*refractado
        primero,segundo,tercero=puntos
        d.arrow(80,primero[1],*primero,rojo,4)
        d.arrow(*primero,*segundo,rojo,4)
        d.arrow(*segundo,*tercero,rojo,4)
        d.arrow(*tercero,tercero[0]-42,tercero[1]+38,rojo,4)
        rotulo(d,168,84,'1 · Entrada',202)
        rotulo(d,577,132,'2 · Reflexión',203)
        rotulo(d,148,219,'3 · Salida',187)
        return 'Ruta de un rayo en la gota del arco primario'

def calor(d,n):
    if n==25:
        for j,(leyenda,datos,tono) in enumerate([('Referencia',[10,20,30],azul),('Pantalla',[12,22,32],violeta)]):
            y=78+96*j
            rotulo(d,125,y+8,leyenda,175,tono)
            for i,v in enumerate(datos):
                x=280+i*152
                tarjeta(d,x,y,132,59,f'{v} °C',[cielo,lila][j])
                if j==0:d.arrow(x,y+33,x,y+61,gris,3)
        rotulo(d,442,236,'Corrección del registro · Restar 2 °C',460,verde,21)
        return 'Comparaciones con una diferencia constante'
    if n==26:
        d.box(95,27,47,194,cielo,19,gris,3)
        d.box(109,94,19,115,rojo,3)
        d.dot(118,213,27,rojo,gris,3)
        for i in range(7):
            y=194-25*i
            d.line(145,y,173,y,gris,3)
            rotulo(d,212,y+6,10+5*i,54,rojo if i==4 else tinta,19)
        d.arrow(312,94,255,94,rojo,3)
        rotulo(d,218,232,'°C',67)
        for i,(frase,tono) in enumerate([('6 intervalos entre 10 y 40 °C',cielo),('Paso de 5 °C',menta),('10 + 4 × 5 = 30 °C',rosa)]):
            tarjeta(d,493,67+i*67,332,55,frase,tono)
        return 'La columna llega a la cuarta división desde 10 °C'
    if n==27:
        bandas(d,[('Récord previo',30.4,azul),('Diciembre de 2026',33.0,verde)],13,'°C',236)
        rotulo(d,418,232,'Diferencia de 2,6 °C',380,gris,22)
        return 'Callao · Registros publicados por el SENAMHI'
    if n==28:
        for x,t,tono in [(135,18,cielo),(575,28,rosa)]:
            d.box(x-81,78,162,107,tono,7,gris,3)
            rotulo(d,x,118,'200 g',139,gris,20)
            rotulo(d,x,161,f'{t} °C',142,tinta,28)
        d.arrow(246,132,468,132,rojo,6)
        rotulo(d,356,101,'1 800 J',195,rojo,24)
        rotulo(d,356,179,'Sube 10 °C',208)
        return 'Aluminio · Se necesitan 180 J para subir 1 °C'
    if n==29:
        for i,(etiquetas,datos,tonos) in enumerate([(('40 °C','20 °C'),(1,3),(rojo,azul)),(('25 °C',),(4,),(verde,))]):
            x=153
            y=49+i*109
            rotulo(d,82,y+37,['Antes','Después'][i],106,tinta,20)
            for etiqueta,v,c in zip(etiquetas,datos,tonos):
                d.box(x,y,126*v,62,c,5)
                rotulo(d,x+63*v,y+38,f'{100*v} g a {etiqueta}',126*v-9,blanco,21)
                x+=v*126
        return 'Mezcla de agua · La masa total es 400 g'
    if n==30:
        grafica(d,[0,1000,2000,3000,3760],[0,5,10],[([(0,0),(3340,0),(3760,10)],azul,'')],'Energía recibida (J)','Temperatura (°C)')
        rotulo(d,293,110,'Fusión a 0 °C',292,azul)
        d.arrow(493,138,554,188,gris,3)
        rotulo(d,452,113,'3 340 J',129,gris)
        return 'Primero cambia el estado y luego la temperatura'

def movimiento(d,n):
    if n==31:
        grafica(d,[0,10,20,30,40],[0,20,40,60,80,100,120],[([(0,0),(20,40),(40,80)],azul,''),([(0,120),(20,100),(40,80)],verde,'')],'Tiempo (s)','Posición (m)')
        rotulo(d,286,185,'A',60,azul)
        rotulo(d,290,41,'B',60,verde)
        d.dot(620,200-148*80/120,8,violeta)
        return 'Los dos llegan a la posición 80 m en 40 s'
    if n==32:
        grafica(d,[0,5,10,15,20],[0,60,120,180],[([(0,60),(10,120),(20,180)],azul,''),([(0,0),(10,90),(20,180)],violeta,'')],'Tiempo desde la salida de B (s)','Posición (m)')
        rotulo(d,170,115,'A',47,azul)
        rotulo(d,249,185,'B',47,violeta)
        return 'B parte 60 m detrás y alcanza a A en 20 s'
    if n==33:
        d.box(86,39,535,70,cielo,15,azul,4)
        for i in range(7):d.box(104+73*i,52,54,32,blanco,6)
        for x in [159,191,514,546]:d.dot(x,115,14,tinta)
        d.line(55,131,665,131,gris,4)
        d.arrow(87,164,615,164,azul,4)
        d.arrow(615,189,527,189,violeta,4)
        d.arrow(87,225,527,225,verde,4)
        rotulo(d,354,156,'Tren · +48 m',236,azul,18)
        rotulo(d,390,194,'Pasillo · −8 m',214,violeta,18)
        rotulo(d,285,218,'Desde el andén · +40 m',334,verde,18)
        return 'La posición después de cuatro segundos'
    if n==34:
        for i,(frase,direccion,resultado) in enumerate([('A favor',1,18),('En contra',-1,12)]):
            y=75+i*111
            rotulo(d,114,y+11,frase,151)
            d.arrow(210,y-21,210+15*16,y-21,azul,4)
            d.arrow(450,y-21,450+3*16*direccion,y-21,violeta,4)
            d.arrow(210,y+24,210+resultado*16,y+24,verde,4)
            rotulo(d,581,y-12,f'15 {"+" if direccion>0 else "−"} 3',117,violeta)
            rotulo(d,581,y+31,f'{resultado} km/h',139,verde)
        return 'La corriente aporta o descuenta 3 km/h'
    if n==35:
        for i,(rapidez,tiempo) in enumerate([(12,1),(24,.5)]):
            y=62+102*i
            rotulo(d,117,y+15,f'{rapidez} km/h',149)
            d.box(203,y-23,442*tiempo,36,[azul,violeta][i],6)
            rotulo(d,203+221*tiempo,y+2,['1 h','0,5 h'][i],205,blanco,19)
            d.box(203,y+18,442,33,menta,6)
            rotulo(d,424,y+41,'12 km',180,tinta,20)
        return 'Igual recorrido con distintas duraciones'
    if n==36:
        grafica(d,[0,1,2,3,4,5,6],[0,2,4,6,8],[([(0,8),(3,4),(6,0)],azul,'')],'Tiempo (s)','Velocidad (m/s)',True)
        rotulo(d,231,165,'24 m',145,verde,25)
        return 'La distancia equivale al área del triángulo'

def balance(d,entrada,tramos):
    rotulo(d,360,57,f'Total del modelo · {entrada} J',532,tinta,23)
    x=55
    for i,(v,texto,tono) in enumerate(tramos):
        ancho=610*v/entrada
        d.box(x,86,ancho,66,tono,2)
        rotulo(d,x+ancho/2,126,f'{v} J',ancho-10,blanco,23)
        rotulo(d,x+ancho/2,199,texto,ancho+8,tono,21)
        x+=ancho

def trabajo(d,n):
    if n==37:
        d.box(76,150,104,63,arena,5,madera,3)
        d.line(44,217,664,217,gris,4)
        d.line(180,181,372,181,linea,3)
        d.line(372,181,372,37,linea,3)
        d.arrow(180,181,372,37,azul,5)
        rotulo(d,193,84,'Fuerza de 10 N',232,azul,21)
        rotulo(d,280,205,'8 N',103,tinta)
        rotulo(d,421,111,'6 N',73,tinta)
        d.arrow(444,178,642,178,verde,5)
        rotulo(d,549,154,'Avance de 5 m',188,verde,20)
        return 'Solo la componente de 8 N actúa a favor'
    if n==38:
        d.box(245,92,123,92,cielo,9,azul,3)
        d.line(42,189,669,189,gris,4)
        d.arrow(374,139,644,139,verde,6)
        d.arrow(238,139,148,139,rojo,6)
        rotulo(d,513,119,'15 N',170,verde)
        rotulo(d,184,119,'5 N',100,rojo)
        d.arrow(307,87,307,29,violeta,4)
        d.arrow(307,158,307,216,violeta,4)
        rotulo(d,379,54,'Apoyo',99,violeta,18)
        rotulo(d,372,225,'Peso',92,violeta,18)
        d.arrow(469,219,642,219,azul,4)
        rotulo(d,557,244,'Avance de 4 m',194,azul,19)
        return 'La fuerza a favor aporta 60 J y el roce resta 20 J'
    if n==39:
        grafica(d,list(range(7)),[0,9,18,27,36],[([(x,x*x)for x in range(7)],azul,'')],'Rapidez (m/s)','Energía cinética (J)')
        rotulo(d,439,37,'Masa de 2 kg',239,gris)
        d.dot(358,163,8,verde)
        d.dot(620,52,8,verde)
        return 'Al pasar de 3 a 6 m/s, la energía se cuadruplica'
    if n==40:
        for i,(concepto,valor,cifra,tono) in enumerate([('Inicial',16,'16 J',azul),('Trabajo neto',20,'+20 J',violeta),('Final',36,'36 J',verde)]):
            y=57+75*i
            inicio=208+(16*12 if i==1 else 0)
            rotulo(d,113,y+8,concepto,152)
            d.box(inicio,y-23,valor*12,46,tono,5)
            rotulo(d,inicio+6*valor,y+6,cifra,135,blanco)
        return 'La rapidez del carrito pasa de 4 a 6 m/s'
    if n==41:
        for j,longitud in enumerate([5,8]):
            x=90+313*j
            base=31*(longitud**2-4)**.5
            d.box(x-36,143,36,39,cielo,5,azul,3)
            d.line(x+base,120,x+base,182,gris,2)
            d.arrow(x+base+16,182,x+base+16,120,gris,3)
            d.line(x,182,x+base,182,linea,2)
            d.line(x,182,x+base,120,[azul,verde][j],5)
            rotulo(d,x+base/2,98,f'Ruta de {longitud} m',204,[azul,verde][j],19)
            rotulo(d,x+base/2,213,'Sube 2 m',161,tinta,19)
        rotulo(d,359,45,'La altura pasa de 1 a 3 m',438)
        return 'El cambio de energía es de 80 J en ambas rutas'
    if n==42:
        balance(d,100,[(64,'Movimiento',azul),(36,'Aumento interno',madera)])
        return 'De 100 J iniciales quedan 64 J de energía cinética'
    if n==43:
        for i,(duracion,potencia,tono) in enumerate([(12,50,cielo),(8,75,menta)]):
            x=198+328*i
            alto=potencia*2
            ancho=duracion*20
            d.box(x-ancho/2,208-alto,ancho,alto,tono,4,[azul,verde][i],3)
            rotulo(d,x,241,f'{duracion} s',171)
            rotulo(d,x,194-alto,f'{potencia} W',146)
            rotulo(d,x,215-alto/2,'600 J',133)
        return 'Áreas iguales · Potencia por tiempo da trabajo'
    if n==44:
        for i,v in enumerate([3,6]):
            x=103+257*i
            base=49*(v*v-1)**.5
            d.path(f'M{x} 169 l{base} -49 v49 Z',[cielo,menta][i],gris,3)
            rotulo(d,x+base/2,87,f'{v} m de recorrido',203,tinta,20)
            rotulo(d,x+base/2,221,['40 N','20 N'][i],157,[azul,verde][i],24)
        rotulo(d,361,46,'Altura vertical común de 1 m',431)
        return 'Un trabajo ideal de 120 J en las dos rampas'
    if n==45:
        d.line(79,40,205,40,gris,9)
        d.dot(183,143,43,cielo,azul,3)
        d.path('M 140 40 L 140 143 A 43 43 0 0 0 226 143 L 226 33','none',madera,5)
        d.arrow(109,132,109,69,verde,4)
        d.arrow(257,132,257,69,verde,4)
        rotulo(d,71,110,'90 N',74,verde,19)
        rotulo(d,301,110,'90 N',77,verde,19)
        d.dot(183,143,8,tinta)
        d.line(183,143,183,194,tinta,4)
        d.box(116,195,134,48,arena,5,madera,3)
        rotulo(d,183,226,'180 N',108,tinta)
        tarjeta(d,515,68,281,57,'2 tramos de cuerda')
        tarjeta(d,515,136,281,57,'Ascenso de 2 m',menta)
        tarjeta(d,515,204,281,57,'Se recogen 4 m',arena)
        return 'Dos tensiones iguales equilibran la carga'
    if n==46:
        d.line(112,170,608,170,madera,12)
        d.path('M236 176 l-35 55 h70 Z',cielo,azul,4)
        d.arrow(112,34,112,160,rojo,6)
        d.arrow(608,118,608,160,verde,6)
        rotulo(d,187,58,'90 N',99,rojo)
        rotulo(d,607,92,'30 N',102,verde)
        rotulo(d,151,206,'0,20 m',126)
        rotulo(d,433,206,'0,60 m',191)
        rotulo(d,377,133,'Apoyo',110,gris,20)
        d.line(325,127,236,165,gris,2)
        return 'El brazo triple compensa una fuerza tres veces menor'
    if n==47:
        balance(d,500,[(400,'Trabajo útil · 80 %',verde),(100,'Otros · 20 %',madera)])
        return 'La energía útil se compara con toda la entrada'
    if n==48:
        for i,(equipo,entrada,porcentaje) in enumerate([('A',150,'80 %'),('B',192,'62,5 %')]):
            y=82+103*i
            rotulo(d,67,y+7,equipo,74)
            d.box(102,y-23,300,46,verde,4)
            d.box(402,y-23,(entrada-120)*2.5,46,madera,4)
            rotulo(d,256,y+7,'120 J útiles',245,blanco)
            rotulo(d,402+(entrada-120)*1.25,y+7,f'{entrada-120} J',(entrada-120)*2.5-7,blanco,20)
            rotulo(d,627,y+6,porcentaje,89,verde if not i else madera,20)
            rotulo(d,248,y-34,f'Entrada de {entrada} J',306,gris,20)
        return 'Dos diseños con la misma energía útil'
