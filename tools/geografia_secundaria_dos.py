"""Mapas esquemáticos y gráficos para la gestión del espacio y el ambiente en segundo."""
from figures import SVG as Lienzo, ink as tinta, white as blanco, blue as azul, mint as verde, violet as morado, gray as gris, red as rojo, gold as oro

tonos=(azul,verde,morado,'#b14a26')
fondos=('#e1edff','#dcf6ef','#efe7ff','#ffede4')
trazo='#b3c8d4'
agua='#c5e7fc'
pasto='#b1dfa9'
tierra='#e9d6a6'

def _numero(valor):
    return f'{valor:g}'.replace('.',',')

def _encabezado(lienzo,titulo):
    lienzo.text(360,48,titulo,23,tinta,w=628)

def _norte(lienzo,x,y):
    lienzo.text(x,y,'N',21,tinta)
    lienzo.arrow(x,y+60,x,y+11,tinta,4)

def _barras(lienzo,titulo,serie,pie,unidad='',maximo=None):
    _encabezado(lienzo,titulo)
    techo=maximo or max(v for _,v in serie)
    alto=174/len(serie)
    ancho=min(32,alto*.61)
    for i,(nombre,valor) in enumerate(serie):
        y=61+(i+.5)*alto
        lienzo.text(196,y+7,nombre,21,tinta,True,163,'end')
        lienzo.box(214,y-ancho/2,323,ancho,fondos[i],5)
        lienzo.box(214,y-ancho/2,323*valor/techo,ancho,tonos[i],4)
        lienzo.text(551,y+7,_numero(valor)+unidad,22,tonos[i],True,132,'start')
    lienzo.line(213,60,213,235,tinta,2)
    lienzo.cap(pie)

def _fichas(lienzo,titulo,datos,pie):
    _encabezado(lienzo,titulo)
    paso=646/len(datos)
    for i,(cabecera,centro,detalle)in enumerate(datos):
        x=37+paso*(i+.5)
        lienzo.box(x-paso/2+4,65,paso-8,162,fondos[i],16)
        lienzo.text(x,100,cabecera,22,tinta,w=paso-21)
        lienzo.lines(x,144,centro,w=paso-26,h=61,sz=28,c=tonos[i],n=2)
        lienzo.text(x,207,detalle,20,tinta,w=paso-20)
    lienzo.cap(pie)

def _tramos(lienzo,titulo,serie,pie):
    _encabezado(lienzo,titulo)
    x=66
    total=sum(v for _,v in serie)
    for i,(etiqueta,v)in enumerate(serie):
        ancho=588*v/total
        lienzo.box(x,75,ancho,70,tonos[i],1)
        lienzo.text(x+ancho/2,121,_numero(v),27,blanco,w=ancho-8)
        x+=ancho
    paso=638/len(serie)
    for i,(etiqueta,v) in enumerate(serie):
        x=41+(i+.5)*paso
        lienzo.dot(x,173,7,tonos[i])
        lienzo.text(x,208,etiqueta,21,tinta,w=paso-11)
    lienzo.cap(pie)

def _cuadros(lienzo,titulo,filas,columnas,pie):
    _encabezado(lienzo,titulo)
    lado=min(48,590/columnas)
    for i,(cantidad,nombre)in enumerate(filas):
        y=69+i*87
        for j in range(columnas):
            lienzo.box(360+lado*(j-columnas/2)+2,y,lado-4,33,tonos[i]if j<cantidad else '#e0e8ec',5)
        lienzo.text(360,y+60,nombre,20,tonos[i])
    lienzo.cap(pie)

def _arbol(lienzo,x,y,tamano):
    lienzo.line(x,y,x,y-tamano,'#805032',5)
    lienzo.dot(x,y-tamano,tamano*.55,verde)

def _montana(lienzo,x,y,ancho,alto):
    lienzo.path(f'M{x-ancho/2} {y} L{x} {y-alto} L{x+ancho/2} {y} Z',tierra,'#9d875c',2)
    lienzo.path(f'M{x-.16*ancho} {y-.68*alto} L{x} {y-alto} L{x+.16*ancho} {y-.68*alto} L{x+.04*ancho} {y-.74*alto} L{x} {y-.64*alto} Z',blanco,'#9d875c',1.3)

def geografia_dos(clave):
    numero=int(clave)
    lienzo=Lienzo((numero-1)%5)
    lienzo.box(20,12,680,234,blanco,18)
    if numero==1:
        _encabezado(lienzo,'Feria de Huancayo · recorrido ficticio de cuatro cuadras')
        for x in (232,335,438):lienzo.line(x,78,x,224,trazo,3)
        for y in (100,203):lienzo.line(176,y,503,y,trazo,3)
        lienzo.dot(438,100,8,azul)
        lienzo.text(513,108,'Escuela',22,azul)
        lienzo.arrow(438,112,438,198,azul,5)
        lienzo.arrow(432,203,240,203,verde,5)
        lienzo.arrow(232,198,232,111,morado,5)
        lienzo.dot(232,100,8,morado)
        lienzo.text(179,108,'Feria',22,morado)
        lienzo.text(335,179,'2 al oeste',19,verde)
        _norte(lienzo,618,89)
        lienzo.cap('La feria queda al oeste de la escuela')
    elif numero==2:
        _encabezado(lienzo,'Cuadrícula local · cada lado representa 100 m')
        for i in range(5):
            lienzo.line(114+34*i,74,114+34*i,210,trazo,2)
            lienzo.line(114,210-34*i,250,210-34*i,trazo,2)
        lienzo.line(114,210,250,210,tinta,3)
        lienzo.line(114,210,114,74,tinta,3)
        lienzo.text(92,229,'0',16)
        lienzo.text(262,229,'E',18)
        lienzo.text(93,84,'N',18)
        for i,(e,n,nombre)in enumerate(((3,1,'Escuela'),(1,4,'Local comunal'),(4,3,'Posta'))):
            x,y=114+34*e,210-34*n
            lienzo.dot(x,y,11,tonos[i])
            lienzo.text(x,y+5,chr(65+i),14,blanco)
            lienzo.text(305,96+i*53,f'{chr(65+i)} · {nombre} ({100*e}, {100*n})',22,tonos[i],True,345,'start')
        lienzo.cap('Primero este, después norte · metros')
    elif numero==3:
        _encabezado(lienzo,'Red vial del valle · esquema sin escala')
        lienzo.path('M306 66 Q357 108 306 165 Q285 193 320 228','none',agua,37)
        lienzo.line(149,104,281,104,azul,5)
        lienzo.line(281,104,281,202,azul,5)
        lienzo.line(281,202,365,202,'#8a6540',10)
        lienzo.line(365,202,365,104,morado,5)
        for x,texto,dx in ((149,'B',-26),(281,'Inicio',-20),(365,'A',24)):
            lienzo.dot(x,104,8,tinta)
            lienzo.text(x+dx,88,texto,20)
        lienzo.text(206,136,'500 m',20,azul)
        lienzo.text(235,176,'350 m',19,azul)
        lienzo.text(414,160,'250 m',19,morado)
        lienzo.text(323,232,'Puente de 100 m',19)
        lienzo.text(559,130,'Ruta A · 700 m',20,morado)
        lienzo.text(559,179,'Ruta B · 500 m',20,azul)
        lienzo.cap('El río solo se cruza por el puente dibujado')
    elif numero==4:
        _encabezado(lienzo,'Parcela rectangular · dimensiones del plano original')
        lienzo.box(125,97,192,120,pasto,0,verde,2)
        for i in range(1,4):lienzo.line(125+i*48,97,125+i*48,217,verde,1.5)
        for i in (1,2):lienzo.line(125,97+i*48,317,97+i*48,verde,1.5)
        lienzo.text(221,85,'4 cm',21,verde)
        lienzo.text(81,165,'2,5 cm',19,verde)
        lienzo.text(496,113,'Escala 1 a 10 000',23,tinta)
        lienzo.text(496,155,'400 m × 250 m',26,azul)
        lienzo.text(496,202,'100 000 m² = 10 ha',23,verde)
        lienzo.cap('1 cuadrado completo representa 1 ha')
    elif numero==5:
        _barras(lienzo,'Superficies en miles de km² · cuadro 1.2 del INEI',[('Canadá',9880),('Estados Unidos',9832),('Brasil',8516),('Argentina',2780)],'Canadá ocupa cerca de 1,16 veces el área de Brasil')
    elif numero==6:
        _encabezado(lienzo,'Hogares sin conexión · cantidades y porcentajes')
        for i,(grupo,r,v,p)in enumerate((('A',56,80,10),('B',28,20,20))):
            x=123+i*147
            lienzo.dot(x,138,r,tonos[i])
            lienzo.text(x,146,v,23,blanco)
            lienzo.text(x,222,grupo,22,tonos[i])
            lienzo.text(378,128+60*i,grupo,22,tonos[i])
            lienzo.box(405,105+60*i,p*8,32,tonos[i],4)
            lienzo.text(615,128+60*i,f'{p} %',22,tonos[i])
        lienzo.cap('A tiene más hogares sin servicio y B mayor proporción')
    elif numero==7:
        _encabezado(lienzo,'Perfil idealizado de los Andes · sin escala')
        lienzo.path('M123 228 L138 221 L360 65 L582 221 L597 228 Z',tierra,'#8c734c',2)
        lienzo.dot(360,65,5,azul)
        lienzo.text(407,74,'Janca',18,azul)
        orden=(('Puna','Puna'),('Suni','Suni'),('Quechua','Quechua'),('Yunga','Yunga'),('','Rupa Rupa'),('Chala','Omagua'))
        for i,regiones in enumerate(orden,1):
            y=65+26*i
            for lado,nombre in zip((-1,1),regiones):
                if nombre:
                    x=360+37*i*lado
                    color=tonos[(i-1)%3]
                    lienzo.line(x,y,x+lado*18,y,color,2)
                    lienzo.dot(x,y,4,color)
                    lienzo.text(x+lado*24,y+6,nombre,18,color,True,108,'end' if lado<0 else 'start')
        lienzo.cap('Oeste · Yunga marítima y fluvial · Este')
    elif numero==8:
        _tramos(lienzo,'Reserva ficticia · distribución de 90 solicitudes',[('Mirador A',40),('Mirador B',30),('Pendientes',20)],'70 cupos por turno · 20 por reprogramar')
    elif numero==9:
        _encabezado(lienzo,'Dos vertientes de la Yunga · esquema sin escala')
        _montana(lienzo,360,224,370,151)
        lienzo.dot(240,171,9,azul)
        lienzo.dot(480,171,9,verde)
        for x,nombre,valor,color in ((149,'Marítima','125 600',azul),(571,'Fluvial','251 913',verde)):
            lienzo.text(x,102,nombre,24,color)
            lienzo.text(x,142,valor,23,tinta)
            lienzo.text(x,179,'unidades',19,gris)
        lienzo.cap('INEI · 377 513 unidades agropecuarias en 2012')
    elif numero==10:
        _encabezado(lienzo,'Valle ficticio · terrazas cultivadas de 60 visibles')
        for i in range(5):
            x=75+46*i
            y=202-27*i
            lienzo.box(x,y,46,226-y,tierra,1)
            lienzo.line(x,y,x+43,y,verde,6)
        for i,(fecha,n)in enumerate((('2010',48),('2025',36))):
            x=352
            y=104+73*i
            lienzo.text(419,y-10,fecha,20,tinta)
            lienzo.box(x,y,216,30,trazo,4)
            lienzo.box(x,y,216*n/60,30,tonos[i],4)
            lienzo.text(618,y+22,f'{n} de 60',19,tonos[i])
        lienzo.cap('El uso cambia del 80 % al 60 %')
    elif numero==11:
        _cuadros(lienzo,'Etapa sensible · cada casilla representa 3 ha',[(8,'Calendario A · 24 ha de 30'),(5,'Calendario B · 15 ha de 30')],10,'9 ha menos expuestas en la semana simulada')
    elif numero==12:
        _barras(lienzo,'Sernanp · vicuñas en el conjunto de áreas protegidas',[('2024',28856),('2025',40738)],'Aumento de 11 882 ejemplares en el registro')
    elif numero==13:
        _encabezado(lienzo,'Un parque puede abarcar distintos pisos naturales')
        _montana(lienzo,252,218,291,149)
        lienzo.line(87,160,627,160,azul,2)
        lienzo.oval(132,213,79,14,agua)
        lienzo.text(494,102,'Janca · 5400 m',25,azul)
        lienzo.text(494,134,'Cumbre ficticia',20,gris)
        lienzo.text(495,192,'Puna · 4474 m',25,verde)
        lienzo.text(495,224,'Laguna Llaca',20,gris)
        lienzo.text(115,143,'4800 m',17,azul)
        lienzo.cap('Desnivel de 926 m · perfil esquemático')
    elif numero==14:
        _cuadros(lienzo,'Café con árboles · cada casilla representa 2 ha',[(5,'Campaña inicial · 10 de 40 ha'),(13,'Campaña posterior · 26 de 40 ha')],20,'Del 25 % al 65 % en la cooperativa ficticia')
    elif numero==15:
        _barras(lienzo,'Aguajal ficticio · palmeras que permanecen de cada cien',[('Sector A',96),('Sector B',80)],'Iguales ventas y distinta permanencia',' %',100)
    elif numero==16:
        _encabezado(lienzo,'Dos clasificaciones de altitudes en la selva oriental')
        for i,limite in enumerate((400,500)):
            y=98+84*i
            lienzo.text(126,y+7,('Descripción','Censo inicial')[i],20,tinta)
            lienzo.box(222,y-14,limite*.55,28,verde,1)
            lienzo.box(222+limite*.55,y-14,(800-limite)*.55,28,morado,1)
            lienzo.text(222+limite*.55,y-23,f'{limite} m',18,tinta)
            for v in (250,450,490,750):
                x=222+.55*v
                lienzo.dot(x,y,6,blanco)
                lienzo.text(x+(-11 if v==450 else 11 if v==490 else 0),y+39,v,17,tinta)
        lienzo.cap('Omagua en verde · Rupa Rupa en morado')
    elif numero==17:
        _encabezado(lienzo,'Corredor ficticio · doce lugares de paso')
        lienzo.line(80,142,640,142,gris,3)
        for i in range(12):
            x=85+i*50
            if i in (4,5,6,7):
                lienzo.dot(x,142,17,blanco,rojo,3)
                lienzo.line(x-9,151,x+9,133,rojo,3)
            else:lienzo.dot(x,142,17,verde)
        lienzo.text(360,94,'Cuatro sitios alterados y contiguos',22,rojo)
        lienzo.text(360,205,'Ocho sitios aún ofrecen recursos',22,verde)
        lienzo.cap('Importan la cantidad y la conexión de los sitios')
    elif numero==18:
        _fichas(lienzo,'Visitas diarias en dos circuitos de humedal ficticios',[('A · 8 km','240 visitas','30 por kilómetro'),('B · 2 km','120 visitas','60 por kilómetro')],'B tiene la mitad de visitas y el doble por kilómetro')
    elif numero==19:
        _encabezado(lienzo,'Canal de Panamá · recorrido marítimo sin escala')
        lienzo.box(44,76,632,130,agua,8)
        lienzo.path('M244 76 L480 76 L490 134 L437 206 L235 206 L260 142 Z',pasto)
        lienzo.path('M237 161 L312 161 L360 115 L505 115','none',azul,11)
        lienzo.arrow(126,161,215,161,azul,5)
        lienzo.arrow(498,115,625,115,azul,5)
        lienzo.text(143,111,'Pacífico',22,azul)
        lienzo.text(576,171,'Caribe',22,azul)
        lienzo.text(368,191,'Istmo',20,tinta)
        lienzo.text(360,236,'Canal de aproximadamente 80 km',19,tinta)
        lienzo.cap('Desde el Callao hacia una ruta atlántica')
    elif numero==20:
        _encabezado(lienzo,'Ejemplo costero · residuos contados en una hora')
        lienzo.oval(501,146,129,69,agua)
        for i,(y,n)in enumerate(((100,45),(198,15))):
            lienzo.arrow(217,y,385,119+54*i,tonos[i],5)
            lienzo.text(131,y+7,f'Canal {"AB"[i]} · {n}',22,tonos[i])
        lienzo.text(508,141,'Laguna',22,azul)
        lienzo.text(508,173,'60 objetos',20,tinta)
        for x in (578,605,632):_arbol(lienzo,x,213,28)
        lienzo.cap('Canal A · 45 de los 60 objetos observados')
    elif numero==21:
        _encabezado(lienzo,'Confluencia · caudales simulados en m³ por segundo')
        for y,valor in ((82,30),(209,50)):
            lienzo.arrow(170,y,340,146,azul,6)
            lienzo.text(118,y+6,valor,26,azul)
        lienzo.dot(347,147,8,verde)
        lienzo.arrow(359,147,582,147,verde,8)
        lienzo.text(628,155,'80',27,verde)
        lienzo.text(473,122,'Aguas abajo',22,verde)
        lienzo.cap('Las entradas suman 80 · la salida no se vuelve a sumar')
    elif numero==22:
        _fichas(lienzo,'Clasificaciones relacionadas por la cordillera andina',[('Perú','Marítima','Flanco occidental'),('Perú','Fluvial','Flanco oriental'),('Argentina','Yungas','Selva oriental andina')],'Revisa la definición de cada país')
    elif numero==23:
        _cuadros(lienzo,'Área con riego · cada casilla representa 60 ha',[(2,'A · 120 de 600 ha bajo riego'),(9,'B · 540 de 600 ha bajo riego')],10,'En gris, cultivos de secano · caso ficticio')
    elif numero==24:
        _tramos(lienzo,'Selección ficticia de imágenes de la Patagonia',[('Fotos de glaciares',15),('Fotos de estepa',5)],'El 75 % de las fotos muestra glaciares')
    elif numero==25:
        _fichas(lienzo,'Agua en un canal compartido · tres dimensiones',[('Social','Acceso','¿A quién abastece?'),('Económica','Costos','¿Quién aporta?'),('Política','Decisión','¿Quién resuelve?')],'Un conflicto puede reunir necesidades diferentes')
    elif numero==26:
        _tramos(lienzo,'Defensoría del Pueblo · 192 conflictos en octubre de 2026',[('Activos en diálogo',76),('Otros activos',74),('Latentes',42)],'76 + 74 = 150 activos · 42 latentes')
    elif numero==27:
        _encabezado(lienzo,'Cuenca Pampas · provincias mencionadas por la ANA')
        for i,(nombre,cuenta) in enumerate((('Ayacucho',5),('Apurímac',1))):
            y=103+80*i
            lienzo.text(139,y+7,nombre,23,tonos[i])
            for k in range(cuenta):lienzo.dot(282+k*64,y,22,tonos[i])
            lienzo.text(624,y+9,cuenta,26,tonos[i])
        lienzo.cap('Seis provincias en esta etapa de reuniones')
    elif numero==28:
        _tramos(lienzo,'Cocha · ejemplo de distribución de 1100 m³ de capacidad',[('Reserva',220),('Sobre la reserva',550),('Sin llenar',330)],'Volumen almacenado en la simulación · 770 m³')
    elif numero==29:
        _encabezado(lienzo,'Bosque y acceso · alternativas ficticias sin escala')
        for i in range(2):
            x=70+i*322
            lienzo.box(x,74,247,110,pasto,7)
            for j in range(5):_arbol(lienzo,x+28+47*j,154 if j%2 else 125,25)
            camino=f'M{x-10} 177 L{x+250} 82' if i==0 else f'M{x-10} 71 L{x-10} 193 L{x+260} 193'
            lienzo.path(camino,'none','#9e642f',8)
            lienzo.text(x+122,225,('Cruza el bosque','Rodea el bosque')[i],20,tinta)
        lienzo.cap('Compara conectividad del hábitat y acceso')
    elif numero==30:
        _fichas(lienzo,'Organización Sinchiri-Pangoa · venta informada por Devida',[('Lote A','25,6 t','Cacao'),('Lote B','25,6 t','Cacao'),('Suma','51,2 t','51 200 kg')],'320 kg en promedio entre 160 familias')
    elif numero==31:
        _fichas(lienzo,'San Román · observaciones del Serfor en diciembre de 2026',[('Río y laguna','1038 aves','20 especies'),('Bajo puentes','189 aves','15 especies'),('Total','1227 aves','Revisar coincidencias')],'Las especies pueden repetirse entre lugares')
    elif numero==32:
        _tramos(lienzo,'Seguimiento municipal ficticio · ocho medidas',[('Verificadas',3),('Solo informadas',2),('Sin informe',3)],'Cinco medidas aún no tienen verificación')
    elif numero==33:
        _fichas(lienzo,'Colegio ficticio · dos indicadores para dos propósitos',[('Mitigación potencial','60 kWh menos','12 % de ahorro'),('Adaptación','6 de 8','75 % reubicadas')],'Los porcentajes tienen distintas bases')
    elif numero==34:
        _encabezado(lienzo,'Patio escolar · cada casilla representa 4 m²')
        for i,(hora,sombra,paso) in enumerate((('10:00',18,5),('12:00',12,3))):
            for j in range(20):
                color=gris if j<paso else verde if j<sombra else '#ffdf93'
                lienzo.box(87+i*317+j%5*24,83+j//5*24,21,21,color,2)
            lienzo.text(273+i*317,112,hora,22,tinta)
            lienzo.text(273+i*317,154,f'{(sombra-paso)*4} m²',25,verde)
        lienzo.text(360,220,'Verde = sombra útil   |   Gris = paso libre   |   Amarillo = sin sombra',19,tinta)
        lienzo.cap('Entre ambas horas se pierden 16 m² de sombra útil')
    elif numero==35:
        _barras(lienzo,'Descarte por cada cien porciones · ejemplo escolar',[('Semana inicial',2),('Semana posterior',2.5)],'Baja el total y aumenta el descarte por cien porciones',' kg')
    elif numero==36:
        _encabezado(lienzo,'Talavera · once pisonayes reconocidos por la municipalidad')
        for i,(nombre,n)in enumerate((('Accosca Chica',2),('Frente al cementerio',9))):
            y=117+i*82
            lienzo.text(149,y-5,nombre,21,tinta,w=224)
            for k in range(n):_arbol(lienzo,281+42*k,y+10,30)
            lienzo.text(655,y-4,n,25,verde)
        lienzo.cap('Dos grupos de árboles en el distrito')
    elif numero==37:
        _tramos(lienzo,'Balance semanal ficticio · demanda de 34 m³',[('Uso esencial',24),('Otros usos',6),('Faltante',4)],'Hay 30 m³ disponibles · faltan 4 m³')
    elif numero==38:
        _barras(lienzo,'Valoración de dos propuestas escolares · puntos',[('A · pesos iguales',7),('B · pesos iguales',7),('A · equidad doble',8),('B · equidad doble',10)],'La importancia de cada criterio cambia la comparación')
    elif numero==39:
        _fichas(lienzo,'Defensoría · corte del 27 de noviembre de 2026 a las 17 h',[('Tres distritos de Piura','Más de 12 000','personas afectadas'),('Tres distritos de Tumbes','Sin registro','municipal al corte')],'Un dato ausente es diferente de un cero confirmado')
    elif numero==40:
        _fichas(lienzo,'Dos informes de Áncash · diciembre de 2026',[('Llanganuco','Unos 400 m','de carretera afectada'),('Palcacocha','Unas 4000','viviendas expuestas')],'Daño observado y exposición estimada')
    elif numero==41:
        _fichas(lienzo,'Intervenciones publicadas en diciembre de 2026',[('Chicama','Apoyo a familias','Atención de emergencia'),('Lima','12 barreras','Diez quebradas priorizadas')],'El indicador debe corresponder a la acción')
    elif numero==42:
        _encabezado(lienzo,'Rangos de máximas citadas en dos comunicados · °C')
        for i,(nombre,maxima) in enumerate((('Ica · registros',38),('Sur de Chile · previsión',37))):
            y=120+i*82
            lienzo.text(131,y+7,nombre,21,tonos[i],w=182)
            lienzo.line(250,y,630,y,trazo,2)
            lienzo.line(250,y,250+95*(maxima-34),y,tonos[i],7)
            for j in range(34,maxima+1):
                x=250+95*(j-34)
                if j in (34,maxima):lienzo.dot(x,y,8,tonos[i])
                lienzo.text(x,y-18,j,20,tonos[i])
        lienzo.cap('Ámbitos y fechas diferentes · diciembre de 2026')
    elif numero==43:
        _barras(lienzo,'Chile · peso de 46 incendios en la temporada 2025 a 2026',[('En los eventos',.89),('En el área total',78)],'Un grupo pequeño concentró gran parte del área afectada',' %',100)
    elif numero==44:
        _cuadros(lienzo,'Avisos comprendidos · cada casilla representa un grupo',[(9,'Al inicio · 9 de 12 grupos'),(11,'Tras el ajuste · 11 de 12 grupos')],12,'Un grupo todavía requiere apoyo en el ensayo')
    else:
        raise ValueError(f'Ficha de geografía desconocida: {clave}')
    return lienzo.out()
