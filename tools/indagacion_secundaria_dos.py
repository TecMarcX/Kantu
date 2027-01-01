"""Esquemas de indagación científica para segundo de secundaria."""
from math import pi, sin as seno, cos as coseno
from figures import SVG as Lienzo, ink as tinta, white as blanco, blue as azul, mint as verde, violet as morado, gray as gris, red as rojo, gold as oro

fondos = ('#e1edff','#dcf6ef','#efe7ff','#ffede4')
tonos = (azul,verde,morado,'#ba493d')
claro = '#d0e1e8'

def numero(valor):
    return f'{valor:g}'.replace('.',',').replace('-','−')

def encabezado(lienzo,titulo):
    lienzo.text(360,48,titulo,23,tinta,w=625)

def barras(lienzo,titulo,nombres,valores,pie,unidad=''):
    encabezado(lienzo,titulo)
    paso=173/len(nombres)
    for i,(nombre,valor) in enumerate(zip(nombres,valores)):
        y=65+paso*(i+.5)
        color=tonos[i%4]
        lienzo.text(193,y+7,nombre,21,tinta,True,155,'end')
        largo=336*valor/max(valores)
        alto=min(31,paso*.62)
        lienzo.box(212,y-alto/2,336,alto,fondos[i%4],4)
        if valor:lienzo.box(212,y-alto/2,largo,alto,color,4)
        lienzo.text(560,y+7,numero(valor)+unidad,22,color,True,118,'start')
    lienzo.line(211,65,211,236,tinta,2)
    lienzo.cap(pie)

def paneles(lienzo,titulo,datos,pie):
    encabezado(lienzo,titulo)
    paso=640/len(datos)
    for i,(etiqueta,valor,detalle) in enumerate(datos):
        x=40+paso*(i+.5)
        ancho=paso-24
        lienzo.box(x-paso/2+5,66,paso-10,163,fondos[i],16)
        lienzo.text(x,100,etiqueta,22,tinta,w=ancho)
        lienzo.text(x,155,valor,33,tonos[i],w=ancho)
        lienzo.text(x,202,detalle,19,tinta,w=ancho)
    lienzo.cap(pie)

def puntos(lienzo,titulo,datos,pie,prevision=None,banda=None,unir=True):
    encabezado(lienzo,titulo)
    posiciones,alturas=zip(*datos)
    minimo=min(alturas)-1 if banda else min(0,min(alturas))
    maximo=max(alturas)
    if banda:maximo=max(maximo,banda[1])
    def alto(v):return 180-91*(v-minimo)/(maximo-minimo)
    def pos(t):return 102+516*(t-min(posiciones))/(max(posiciones)-min(posiciones))
    if banda:lienzo.box(67,alto(banda[1]),586,alto(banda[0])-alto(banda[1]),'#abead4',0)
    lienzo.line(66,alto(minimo if banda else 0),654,alto(minimo if banda else 0),gris,2)
    lienzo.line(66,65,66,190,gris,2)
    for t,v in datos:
        lienzo.line(pos(t),alto(v),pos(t),194,claro,2)
    for (t,v),(s,w) in zip(datos,datos[1:]):
        if unir:lienzo.line(pos(t),alto(v),pos(s),alto(w),azul,4)
    for t,v in datos:
        x,y=pos(t),alto(v)
        color=morado if t==prevision else verde
        lienzo.dot(x,y,7,color,blanco,1)
        lienzo.text(x,y-13,numero(v),20,color,w=90)
        lienzo.text(x,225,numero(t),20,gris,w=90)
    lienzo.cap(pie)

def intervalos(lienzo,titulo,datos,pie):
    encabezado(lienzo,titulo)
    limite=min(a for n,a,b in datos)
    amplitud=max(b for n,a,b in datos)-limite
    def punto(v):return 239+392*(v-limite)/amplitud
    paso=174/len(datos)
    for i,(nombre,a,b) in enumerate(datos):
        y=60+paso*(i+.5)
        lienzo.text(171,y+7,nombre,21,tinta,True,138,'end')
        lienzo.line(216,y,655,y,claro,3)
        if limite<0:lienzo.line(punto(0),y-14,punto(0),y+14,gris,2)
        if a!=b:lienzo.line(punto(a),y,punto(b),y,tonos[i],8)
        for v in sorted({a,b}):
            lienzo.dot(punto(v),y,8,tonos[i],blanco,2)
            ajuste = (-20 if v==a else 20) if punto(b)-punto(a)<67 else 0
            lienzo.text(punto(v)+ajuste,y-12,numero(v),19,tonos[i],w=94)
    lienzo.cap(pie)

def indaga_dos(clave):
    caso=int(clave)
    lienzo=Lienzo((caso-1)%5)
    lienzo.box(20,12,680,234,blanco,18)
    if caso==1:
        encabezado(lienzo,'Péndulos sin rozamiento · mismo ángulo de salida')
        for i,(x,largo) in enumerate(((183,35),(503,140))):
            y=73
            angulo=pi/36
            lienzo.line(x-100,y,x+100,y,gris,5)
            lienzo.line(x,y,x,y+largo,claro,3)
            lienzo.line(x,y,x+largo*seno(angulo),y+largo*coseno(angulo),tonos[i],3)
            lienzo.dot(x,y,5,tinta)
            lienzo.dot(x+largo*seno(angulo),y+largo*coseno(angulo),11,tonos[i])
            lienzo.text(x-24,109,('25 cm','100 cm')[i],21,tonos[i],True,100,'end')
            lienzo.text(x+36,148,('1 s','2 s')[i],28,tonos[i],True,85,'start')
        lienzo.cap('Diez ciclos tardan 10 s o 20 s')
    elif caso==2:
        encabezado(lienzo,'Periodo en segundos · comparar por filas y columnas')
        for i,valor in enumerate(('100 g','200 g')):
            lienzo.text(308+228*i,83,valor,22,gris)
        for i,(largo,periodo) in enumerate((('25 cm','1,00 s'),('100 cm','2,00 s'))):
            y=125+i*69
            lienzo.text(117,y+8,largo,23,tinta)
            for x in (308,536):
                lienzo.box(x-102,y-27,204,54,fondos[i],12)
                lienzo.text(x,y+9,periodo,27,tonos[i])
        lienzo.cap('A igual largo, cambia solo la masa')
    elif caso==3:
        encabezado(lienzo,'Pasos por el centro · tiempo en segundos')
        lienzo.line(85,142,635,142,claro,6)
        for i in range(5):
            x=92+i*134
            color=tonos[i%2]
            sentido=1 if i%2==0 else -1
            lienzo.arrow(x-29*sentido,99,x+29*sentido,99,color,5)
            lienzo.dot(x,142,9,color)
            lienzo.text(x,181,numero(.8*i),23,color)
        for x in (92,360):
            lienzo.line(x,209,x+268,209,morado,3)
            for j in (0,268):lienzo.line(x+j,202,x+j,216,morado,3)
            lienzo.text(x+134,232,'1 ciclo',17,morado)
        lienzo.cap('Mismo sentido cada 1,6 s')
    elif caso==4:
        intervalos(lienzo,'Intervalos posibles del periodo en segundos',[('Una vuelta',1.8,2.2),('Diez vueltas',1.98,2.02)],'Margen por vuelta de 0,20 s a 0,02 s')
    elif caso==5:
        puntos(lienzo,'Cuadrado del periodo (s²) según el largo (cm)',[(25,1),(56.25,2.25),(100,4)],'Punto morado · predicción para 56,25 cm',56.25)
    elif caso==6:
        barras(lienzo,'Desvío absoluto del periodo respecto a 2,00 s',['5°','15°','30°','60°'],[0,.01,.03,.15],'El criterio admite hasta 0,03 s',' s')
    elif caso==7:
        puntos(lienzo,'Posición (m) según el tiempo (s)',[(0,1),(1,3),(4,9),(6,13)],'Los tres intervalos dan 2 m/s')
    elif caso==8:
        puntos(lienzo,'Posiciones registradas (m) en tres instantes (s)',[(0,2),(2,8),(4,2)],'Ida y vuelta · al menos 12 m')
    elif caso==9:
        puntos(lienzo,'Camino acumulado (m) según el tiempo (min)',[(0,0),(4,600),(6,600),(9,900)],'Dos minutos de espera sin avance')
    elif caso==10:
        puntos(lienzo,'Posición (m) según el tiempo (s) en el riel virtual',[(0,0),(1,1),(2,4),(3,9),(4,16),(5,25)],'En morado, la posición prevista a los 5 s',5)
    elif caso==11:
        barras(lienzo,'Camino de frenado según franja y rapidez de entrada',['A · 2 m/s','B · 3 m/s','B · 2 m/s'],[4,4.5,2],'Compara las dos entradas a 2 m/s',' m')
    elif caso==12:
        encabezado(lienzo,'Dos fuerzas horizontales sobre el mismo móvil')
        for i,(a,b) in enumerate(((12,4),(16,8))):
            y=102+i*84
            lienzo.box(303,y-28,86,56,fondos[i],10)
            lienzo.text(346,y+9,'AB'[i],27,tonos[i])
            lienzo.arrow(297,y,297-b*14,y,rojo,6)
            lienzo.arrow(395,y,395+a*14,y,verde,6)
            lienzo.text(297-b*7,y-16,f'{b} N',21,tinta)
            lienzo.text(395+a*7,y-16,f'{a} N',21,tinta)
        lienzo.cap('Ambas resultantes son de 8 N a la derecha')
    elif caso==13:
        encabezado(lienzo,'Sombra de una tarjeta de 4 cm · esquema a escala')
        lienzo.path('M93 146 L561 68 L561 224 Z','#fff1c6')
        for y in (68,224):lienzo.line(93,146,561,y,gris,2)
        lienzo.dot(93,146,10,oro)
        lienzo.line(249,120,249,172,azul,9)
        lienzo.line(561,68,561,224,verde,9)
        lienzo.text(246,102,'4 cm',20,azul)
        lienzo.text(616,152,'12 cm',22,verde)
        for x,x2,medida in ((93,249,'12 cm'),(249,561,'24 cm')):
            lienzo.text((x+x2)/2,206 if x==93 else 153,medida,18,tinta)
        lienzo.line(93,183,249,183,gris,2)
        for x in (93,249):lienzo.line(x,178,x,188,gris,2)
        lienzo.cap('Desde la fuente · 36 cm entre 12 cm = 3')
    elif caso==14:
        encabezado(lienzo,'Ancho de un rasgo en dos copias del disco')
        for i,(x,r) in enumerate(((157,52),(485,78))):
            lienzo.dot(x,148,r,fondos[i],tonos[i],2)
            lienzo.line(x-r,148,x+r,148,gris,2)
            lienzo.dot(x,148,r*.12,tonos[i])
            lienzo.text(x+r+47,141,('36 px','54 px')[i],19,tonos[i])
            lienzo.text(x,181,('300 px','450 px')[i],19,tinta)
        lienzo.cap('36 de 300 y 54 de 450 · misma razón')
    elif caso==15:
        encabezado(lienzo,'Sentido y tamaño de la flecha en la lente virtual')
        lienzo.line(75,122,645,122,gris,2)
        lienzo.oval(296,122,16,62,'#c0dfec')
        lienzo.line(162,77,564,212,gris,2)
        lienzo.arrow(162,122,162,77,azul)
        lienzo.arrow(564,122,564,212,verde)
        lienzo.text(112,95,'3 cm',22,azul)
        lienzo.text(620,171,'6 cm',22,verde)
        lienzo.text(296,231,'Lente',19,gris)
        lienzo.cap('Aumento de −2 · el doble e invertida')
    elif caso==16:
        barras(lienzo,'Sensor limitado a 255 · entrada y valor almacenado',['A · 120','B · 250','C · 280','D · 330'],[120,250,255,255],'Los registros de C y D quedan iguales')
    elif caso==17:
        encabezado(lienzo,'Luz roja y verde con cuatro filtros ideales')
        for i,(texto,colores) in enumerate((('Rojo',[rojo]),('Verde',[verde]),('Azul',[]),('Todos',[rojo,verde]))):
            x=119+160*i
            lienzo.text(x,89,texto,22,tinta)
            lienzo.box(x-66,104,132,66,tinta,12)
            for j,color in enumerate(colores):
                lienzo.dot(x+47*(j-(len(colores)-1)/2),137,19,color,blanco,2)
            lienzo.text(x,206,('Rojo','Verde','Oscuridad','Rojo y verde')[i],19,gris)
        lienzo.cap('Componentes que pasan por cada filtro')
    elif caso==18:
        barras(lienzo,'Desviación hacia la perpendicular · entrada y medio',['30° · A','30° · B','60° · A','60° · B'],[8,11,19,25],'Compara A y B a igual ángulo de entrada','°')
    elif caso==19:
        barras(lienzo,'Aumentos de temperatura con energía constante',['100 g','200 g','400 g · previsto'],[8,4,2],'Al duplicar la masa, el aumento se reduce a la mitad',' °C')
    elif caso==20:
        intervalos(lienzo,'Temperaturas de menor a mayor (°C) · entorno de 20 °C',[('Caso A',35,40),('Caso B',29,32)],'Disminuye el 25 % del exceso en ambos')
    elif caso==21:
        encabezado(lienzo,'Equilibrio previsto para dos masas del mismo material')
        lienzo.line(104,153,616,153,gris,4)
        for j in range(17):
            x=104+32*j
            lienzo.line(x,145,x,161,gris,2)
        for j,etiqueta,detalle,color in ((0,'20 °C','300 g',azul),(4,'24 °C','Equilibrio',verde),(16,'36 °C','100 g',morado)):
            x=104+32*j
            lienzo.dot(x,153,9,color)
            lienzo.text(x,110,etiqueta,25,color)
            lienzo.text(x,208,detalle,20,tinta)
        lienzo.cap('El equilibrio queda más cerca del bloque mayor')
    elif caso==22:
        puntos(lienzo,'Temperatura (°C) durante la fusión · tiempo (min)',[(0,-4),(2,0),(4,0),(6,0),(8,2)],'De 2 a 6 min cambia la fracción líquida')
    elif caso==23:
        paneles(lienzo,'Energía eléctrica con potencia constante',[('Grupo A · 90 W','4 horas','90 × 4 = 360 Wh'),('Grupo B · 60 W','6 horas','60 × 6 = 360 Wh')],'Cada grupo consume 0,36 kWh')
    elif caso==24:
        puntos(lienzo,'Respuesta del sensor (°C) cada dos segundos',[(0,20),(2,26),(4,28.8),(6,29.4),(8,29.9)],'Desde 6 s dentro de la banda de 29 a 31 °C',banda=(29,31))
    elif caso==25:
        encabezado(lienzo,'Crestas de una onda · dos registros diferentes')
        for i,(nombre,pasos) in enumerate((('Lugar (m)',(1,5,9)),('Tiempo (s)',(.5,2.5,4.5)))):
            y=105+i*88
            lienzo.text(100,y+6,nombre,21,tinta)
            lienzo.line(176,y,650,y,claro,2)
            trazo='M'+' L'.join(f'{180+n} {y-18*coseno((n-40)*pi/95):.2f}' for n in range(461))
            lienzo.path(trazo,'none',tonos[i],4)
            for n,v in enumerate(pasos):
                x=220+n*190
                lienzo.dot(x,y-18,6,tonos[i])
                lienzo.text(x,y+35,numero(v),20,tinta)
        lienzo.cap('Una cresta avanza 4 m en 2 s')
    elif caso==26:
        intervalos(lienzo,'Extremos de cada oscilación en centímetros',[('Señal A',1,9),('Señal B',-2,6)],'Ambas amplitudes miden 4 cm')
    elif caso==27:
        encabezado(lienzo,'Tiempos de llegada después de corregir los relojes')
        lienzo.arrow(134,143,582,143,verde)
        for x,v,c in ((120,'10,0 s',azul),(600,'13,0 s',morado)):
            lienzo.dot(x,143,12,c)
            lienzo.text(x,100,v,24,c)
        lienzo.text(360,119,'900 m',24,tinta)
        lienzo.text(360,208,'El reloj B se adelantaba 0,5 s',22,gris)
        lienzo.cap('Retardo de 3 s · rapidez de 300 m/s')
    elif caso==28:
        puntos(lienzo,'Altura (cm) en distintos instantes (s) · muestras',[(0,3),(.5,-3),(1,3),(1.5,-3),(2,3)],'Los segundos enteros ocultan el movimiento',unir=False)
    elif caso==29:
        encabezado(lienzo,'Modelo de un eco con retorno a los 1,6 ms')
        for i,nombre in enumerate(('Ida · 240 km','Vuelta · 240 km')):
            y=108+i*86
            extremos=(143,577) if i==0 else (577,143)
            lienzo.arrow(extremos[0],y,extremos[1],y,tonos[i],6)
            lienzo.text(360,y-15,nombre,23,tonos[i])
        for x,nombre in ((120,'Emisor'),(600,'Región')):
            lienzo.line(x,90,x,203,gris,5)
            lienzo.text(x,232,nombre,20,tinta)
        lienzo.cap('La señal recorre 480 km en total')
    elif caso==30:
        paneles(lienzo,'Márgenes de dos posiciones con ceros independientes',[('Posición A','4,0 ± 0,3','3,7 a 4,3 cm'),('Posición B','9,0 ± 0,3','8,7 a 9,3 cm'),('Distancia','5,0 ± 0,6','4,4 a 5,6 cm')],'Extremos opuestos · los márgenes se suman')
    elif caso==31:
        barras(lienzo,'Senamhi · anomalía de máxima en noviembre de 2026',['Huarmey','Lambayeque','Trujillo','Campo de Marte'],[8,7.5,7.3,7],'Diferencia frente al promedio de 1991 a 2020',' °C')
    elif caso==32:
        encabezado(lienzo,'Cambio de la brecha en °C · noviembre de 2026')
        for i,(lugar,v) in enumerate((('Reque',-1.7),('Campo de Marte',.4),('Trujillo',-.9))):
            y=95+54*i
            lienzo.text(190,y+6,lugar,20,tinta,True,153,'end')
            lienzo.box(490+min(v,0)*120,y-14,abs(v)*120,28,tonos[i],4)
            lienzo.text(490+v*120+(43 if v>0 else -43),y+6,('+' if v>0 else '')+numero(v),21,tonos[i])
        lienzo.line(490,65,490,232,tinta,3)
        lienzo.cap('Anomalía de máxima menos anomalía de mínima')
    elif caso==33:
        intervalos(lienzo,'Senamhi · extremos de mínima en °C, noviembre de 2026',[('Sierra norte',3.2,26.2),('Sierra central',-2.6,20.2),('Sierra sur',-11.2,19.2)],'Extremos de localidades diferentes')
    elif caso==34:
        barras(lienzo,'Eventos destacados en Tumbes · noviembre de 2026',['Matapalo','Cañaveral','El Salto','Rica Playa'],[88.4,88.9,110.3,112.5],'La mediana de estos cuatro eventos es 99,6 mm',' mm')
    elif caso==35:
        paneles(lienzo,'Senamhi · observaciones de diciembre de 2026',[('Ciudad de Ica','Índice UV 18','21 de diciembre'),('Copara, Nasca','36,9 °C','Entre el 11 y el 20 de diciembre')],'Dos lugares y dos magnitudes distintas')
    elif caso==36:
        encabezado(lienzo,'Parciales de precipitación del registro simulado')
        lienzo.box(216,70,288,144,fondos[1],17)
        lienzo.line(107,135,613,135,gris,3)
        for i,(fecha,hora,v) in enumerate((('30 abr.','07:00',2),('30 abr.','19:00',6),('1 may.','07:00',4),('1 may.','19:00',3))):
            x=108+168*i
            color=verde if i in (1,2) else gris
            lienzo.text(x,107,f'{v} mm',24,color)
            lienzo.dot(x,135,9,color)
            lienzo.text(x,174,fecha,21,color)
            lienzo.text(x,199,hora,20,color)
        lienzo.cap('El día 30 suma 6 mm + 4 mm = 10 mm')
    elif caso==37:
        barras(lienzo,'Contraste térmico de cada par · ejemplo simulado',['07:00','13:00','19:00'],[1,5,0],'Sin bosque menos con bosque · media de 2 °C',' °C')
    elif caso==38:
        intervalos(lienzo,'Número de celdas positivas en dos cuadrículas ficticias',[('Imagen A',26,30),('Imagen B',18,23)],'Al menos 3 celdas de separación')
    elif caso==39:
        paneles(lienzo,'Copal Sacha · ejemplo con una base anual ficticia',[('Cambio de −5 %','1140 mm','60 mm menos'),('Referencia','1200 mm','Sin cambio'),('Cambio de +5 %','1260 mm','60 mm más')],'Escenario anual centrado en 2050')
    elif caso==40:
        encabezado(lienzo,'Probabilidad de cada categoría de lluvia · simulación')
        x=60
        for i,(nombre,v) in enumerate((('Inferior',30),('Central',25),('Superior',45))):
            ancho=6*v
            lienzo.box(x,90,ancho,76,tonos[i],0)
            lienzo.text(x+ancho/2,140,f'{v} %',29,blanco)
            lienzo.text(x+ancho/2,200,nombre,21,tinta)
            x+=ancho
        lienzo.cap('Inferior o central · 30 % + 25 % = 55 %')
    elif caso==41:
        encabezado(lienzo,'Boletín del Senamhi · dos trimestres en la página 12')
        for i,mes in enumerate(('Nov. 2026','Dic. 2026','Ene. 2027','Feb. 2027')):
            lienzo.text(249+i*124,90,mes,18,tinta)
        for i,nombre in enumerate(('Encabezado','Figura 4')):
            y=109+i*59
            lienzo.text(110,y+27,nombre,21,tinta)
            for k in range(3):
                x=249+(i+k)*124
                color=verde if i+k in (1,2) else morado
                lienzo.box(x-55,y,110,43,color,9)
                lienzo.text(x,y+28,'Coincide' if color==verde else 'Difiere',19,blanco)
        lienzo.cap('Diciembre y enero aparecen en ambos')
    elif caso==42:
        barras(lienzo,'Medias de temperatura según la ponderación · simulación',['A · por registro','B · por registro','A · por horario','B · por horario'],[22.5,18.5,20,21],'El orden cambia al equilibrar los horarios',' °C')
    elif caso==43:
        encabezado(lienzo,'Clasificación de doce dibujos por dos equipos')
        for i in range(12):
            x=85+50*i
            color=azul if i<4 else verde if i<9 else morado
            lienzo.box(x-21,83,42,58,color,6)
            lienzo.text(x,120,i+1,19,blanco)
        for x,nombre,largo,color in ((160,'Poca · 4',190,azul),(385,'Mucha · 5',240,verde),(585,'Difieren · 3',140,morado)):
            lienzo.line(x-largo/2,155,x+largo/2,155,color,3)
            lienzo.text(x,194,nombre,21,color,w=largo)
        lienzo.cap('Acuerdos en 9 de 12 dibujos · 75 %')
    elif caso==44:
        puntos(lienzo,'Presión adicional (kPa) según la profundidad (m)',[(0,0),(1,9.8),(1.5,14.7),(2,19.6)],'Punto morado · predicción para 1,5 m',1.5)
    else:
        raise ValueError(f'Ficha de indagación desconocida: {clave}')
    return lienzo.out()
