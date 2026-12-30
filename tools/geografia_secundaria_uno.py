"""Mapas didácticos, perfiles y datos de geografía peruana para primero de secundaria."""
from figures import SVG as Lienzo, ink as tinta, blue as azul, mint as verde, violet as morado, white as blanco, gold as amarillo, red as rojo, gray as gris

agua = '#d5edf9'
hierba = '#b4dfbd'
arena = '#f8e9c5'
fondo = '#ebf1f9'
cafe = '#935621'
linea = '#b8c9d4'


def _norte(lienzo,x,y):
    lienzo.arrow(x,y+55,x,y+10,tinta,4)
    lienzo.text(x,y,'N',22)


def _clave(lienzo,rotulos,x=498):
    for indice,(texto,color) in enumerate(rotulos):
        y=69+indice*61
        if texto=='Escuela':lienzo.dot(x,y-9,13,color)
        elif texto=='Canal':lienzo.line(x-17,y-9,x+17,y-9,color,7)
        else:lienzo.box(x-17,y-24,31,29,color,5)
        lienzo.text(x+24,y,texto,24,tinta,w=650-x,align='start')


def _barra(lienzo,x,y,largo,pasos,etiquetas):
    for n in range(pasos):
        lienzo.box(x+n*largo,y,largo,12,azul if n%2==0 else agua,0,tinta,2)
    for n,etiqueta in enumerate(etiquetas):
        lienzo.text(x+n*largo,y+39,etiqueta,21)


def _red(lienzo,n):
    if n==1:
        lienzo.box(44,30,394,201,fondo,9)
        lienzo.box(210,101,166,111,hierba,0,verde,3)
        lienzo.path('M44 182 Q152 213 226 158 T438 67',l=azul,lw=8)
        lienzo.dot(128,90,13,rojo)
        _norte(lienzo,265,46)
        _clave(lienzo,[('Escuela',rojo),('Canal',azul),('Parque',hierba)],482)
        lienzo.cap('Croquis ficticio de Ica  ·  Sin escala')
    elif n in (2,9):
        lado=59 if n==2 else 81
        for col in range(3):
            x=194+lado*col
            lienzo.text(x,43 if n==2 else 37,chr(65+col),25)
            for fila in range(3 if n==2 else 2):
                y=87+lado*fila
                if col==0:lienzo.text(121,y+8,1+fila,24)
                lienzo.box(x-lado/2,y-lado/2,lado,lado,hierba if n==9 and col==1 else fondo,0,gris,2)
                if n==2 and (col,fila) in [(1,1),(2,0)]:
                    lienzo.dot(x,y,18,[morado,azul][fila])
                    lienzo.text(x,y+8,['P','B'][fila],23,blanco)
                if n==9 and (col,fila) in [(0,0),(1,1),(2,1)]:lienzo.dot(x,y,13,rojo)
        if n==2:
            lienzo.arrow(76,145,47,145,tinta,5)
            lienzo.text(53,120,'N',26)
            lienzo.text(502,91,'B   Biblioteca',27,azul)
            lienzo.text(502,141,'P   Posta',27,morado)
            lienzo.text(502,198,'Norte a la izquierda',23)
            lienzo.cap('De B2 a C1  ·  Un paso al sur y uno al este')
        else:
            lienzo.dot(489,84,13,rojo)
            lienzo.text(578,92,'Escuela',25)
            lienzo.box(472,136,34,35,hierba,0,gris,2)
            lienzo.lines(588,153,'Área protegida',140,83,24)
            lienzo.cap('Modelo ficticio  ·  Coincidencia en B2')
    elif n==10:
        for fecha in (0,1):
            origen=54+344*fecha
            lienzo.text(origen+122,52,'Imagen '+('A','B')[fecha],27)
            for indice in range(6):
                x=origen+82*(indice%3)
                y=73+71*(indice//3)
                cubierta=fecha and indice in (1,5)
                color=gris if cubierta else arena if indice==3 or (fecha and indice==2) else hierba
                lienzo.box(x,y,82,71,color,0,blanco,3)
                if cubierta:lienzo.text(x+41,y+44,'?',32,blanco)
                if indice==2:lienzo.box(x+5,y+5,72,61,'none',2,morado,4)
        lienzo.cap('Nube = ?  ·  El marco señala el cambio visible')


def _escalas(lienzo,n):
    if n==3:
        lienzo.text(360,55,'Original a escala 1:25 000',26)
        _barra(lienzo,104,88,128,4,['0','1','2','3','4 cm'])
        for indice in range(5):
            lienzo.line(104+128*indice,147,104+128*indice,176,gris,2)
            lienzo.text(104+128*indice,208,('0','250','500','750','1 000 m')[indice],22,verde)
        lienzo.cap('Cada centímetro del original representa 250 m')
    elif n==4:
        lienzo.dot(76,193,9,morado)
        lienzo.line(76,193,276,193,verde,7)
        lienzo.line(276,193,276,43,verde,7)
        lienzo.dot(276,43,9,morado)
        lienzo.text(176,225,'400 m',24)
        lienzo.text(215,123,'300 m',24)
        lienzo.text(530,64,'Escala gráfica',27,azul)
        _barra(lienzo,424,119,100,2,['0','200','400 m'])
        _norte(lienzo,89,58)
        lienzo.cap('Dos tramos de la ruta  ·  400 m + 300 m = 700 m')
    elif n==5:
        lienzo.text(360,48,'El mismo tramo de 100 m en dos originales',26)
        for y,largo,escala,rotulo in [(105,388,'1:1 000','10 cm'),(193,3.88,'1:100 000','1 mm')]:
            lienzo.text(131,y+8,escala,25)
            lienzo.box(224,y-10,largo,20,azul,0)
            lienzo.text(442,y+37,rotulo,23,gris)
        lienzo.cap('Longitudes relativas del dibujo  ·  Sin medir la pantalla')
    elif n==7:
        for inicio,separacion,rotulo in [(50,80,'A    200 m'),(340,160,'B    400 m')]:
            for i in range(3):
                x=inicio+separacion*i
                lienzo.path(f'M{x} 70 q-27 32 0 68 t0 64',l=cafe,lw=4)
                lienzo.text(x,50,100+20*i,24)
            lienzo.line(inicio,138,inicio+2*separacion,138,azul,4)
            lienzo.text(inicio+separacion,232,rotulo,23,azul)
        lienzo.cap('Curvas en metros  ·  El mismo desnivel en menos espacio')


def _coordenadas(lienzo,n):
    if n==6:
        for grado in range(78,83):
            x=84+(82-grado)*69
            lienzo.line(x,59,x,229,linea,2)
            lienzo.text(x,44,f'{grado}° O',20)
        for grado in range(5,11):
            y=59+(grado-5)*34
            lienzo.line(84,y,360,y,linea,2)
            lienzo.text(51,y+6,f'{grado}° S',18)
        for i,(lat,lon,lugar) in enumerate([(5+5/60,81+6/60,'Paita'),(6+50/60,79+56/60,'Pimentel'),(9+4/60,78+37/60,'Chimbote')]):
            x=84+(82-lon)*69
            y=59+(lat-5)*34
            lienzo.line(x,y,422,y,gris,2)
            lienzo.dot(x,y,9,(azul,verde,morado)[i])
            lienzo.text(443,y+8,lugar,24,tinta,align='start')
        _norte(lienzo,651,64)
        lienzo.cap('Posiciones aproximadas  ·  INEI, cuadro 1.14')
    elif n==8:
        lienzo.arrow(374,132,374,69,gris,4)
        lienzo.arrow(374,132,374,195,gris,4)
        lienzo.arrow(374,132,232,132,gris,4)
        lienzo.arrow(374,132,490,132,gris,4)
        for x,y,s in [(374,49,'N  ·  Loreto'),(374,232,'S  ·  Tacna'),(123,140,'O  ·  Piura'),(601,140,'E  ·  Madre de Dios')]:
            lienzo.text(x,y,s,24,azul,w=192)
        lienzo.cap('Extremos continentales  ·  Esquema sin escala')


def geografia_uno(clave):
    numero=int(clave)
    lienzo=Lienzo(numero%5)
    lienzo.box(17,12,686,236,blanco,18)
    if numero in (1,2,9,10):_red(lienzo,numero)
    elif numero in (3,4,5,7):_escalas(lienzo,numero)
    elif numero in (6,8):_coordenadas(lienzo,numero)
    else:_otros(lienzo,numero)
    return lienzo.out()


def _valor(cifra):
    return f'{cifra:,}'.replace(',',' ').replace('.',',')


def _barras(lienzo,datos):
    titulo,grupos,cierre=datos
    lienzo.text(360,48,titulo,26)
    altura=166/len(grupos)
    mayor=max(grupos,key=lambda par:par[1])[1]
    for fila,(nombre,valor) in enumerate(grupos):
        y=68+(fila+.5)*altura
        color=(azul,verde,morado,cafe)[fila%4]
        lienzo.text(196,y+8,nombre,24,tinta,w=155,align='end')
        ancho=326*valor/mayor
        lienzo.box(217,y-altura*.31,ancho,altura*.62,color,2)
        lienzo.text(234+ancho,y+8,_valor(valor),23,color,w=131,align='start')
    lienzo.cap(cierre)


def _bloques(lienzo,datos):
    titulo,celdas,cierre=datos
    lienzo.text(360,51,titulo,26)
    for i,(izq,der)in enumerate(celdas):
        x=39+i*223
        color=(azul,verde,morado)[i]
        lienzo.box(x,85,195,122,fondo,14)
        lienzo.text(x+97,128,izq,25,color,w=175)
        lienzo.text(x+97,177,der,23,tinta,w=176)
        if i<2:lienzo.arrow(x+192,146,x+223,146,gris,4)
    lienzo.cap(cierre)


def _humedad(lienzo,n):
    if n==18:
        lienzo.box(47,177,626,48,agua,0)
        lienzo.path('M193 177 Q296 173 377 108 T540 91 L673 111 L673 225 H193Z',arena)
        lienzo.path('M193 177 Q296 173 377 108 T540 91 L673 111',l=verde,lw=8)
        for x,y in [(99,106),(162,90),(205,110),(268,94),(305,103)]:lienzo.oval(x,y,54,20,'#cedfe8')
        lienzo.arrow(148,68,307,68,azul,4)
        lienzo.text(179,51,'Neblina marina',25)
        lienzo.text(109,211,'Mar',25,azul)
        lienzo.text(518,160,'Ladera',26,cafe)
        lienzo.text(518,193,'con vegetación',21,verde)
        lienzo.cap('Lachay  ·  Perfil idealizado en temporada húmeda')
    elif n==20:
        lienzo.text(360,54,'Bofedal altoandino  ·  Corte esquemático',26)
        lienzo.path('M44 100 L160 142 H541 L675 100 V224 H44Z',arena)
        lienzo.box(160,142,380,71,agua,8)
        lienzo.line(160,142,540,142,verde,7)
        for x in range(178,534,25):
            lienzo.line(x,141,x-9,120,verde,4)
            lienzo.line(x,141,x+6,112,verde,4)
        lienzo.text(349,99,'Pastos',24,verde)
        lienzo.text(351,184,'Suelo con agua retenida',24,azul)
        lienzo.cap('La humedad ayuda a sostener los pastos')
    elif n==26:
        lienzo.path('M41 206 L162 54 L301 174 L358 202 L455 169 L565 54 L676 199 V231 H41Z',arena)
        lienzo.arrow(157,88,84,185,azul,5)
        lienzo.arrow(184,100,288,186,azul,5)
        lienzo.arrow(548,100,466,186,azul,5)
        lienzo.arrow(571,97,640,187,azul,5)
        lienzo.oval(366,205,87,16,azul)
        lienzo.text(361,142,'Cuenca',27,verde)
        lienzo.text(363,53,'Divisorias',23,cafe)
        for x in (162,565):lienzo.dot(x,54,7,cafe)
        lienzo.line(195,48,279,48,cafe,2)
        lienzo.line(449,48,530,48,cafe,2)
        lienzo.cap('El relieve orienta el drenaje hacia distintas salidas')


def _riego(lienzo):
    lienzo.box(44,28,74,199,agua)
    lienzo.text(81,61,'Río',23,azul)
    lienzo.dot(118,122,13,morado)
    lienzo.arrow(136,122,291,122,azul,6)
    lienzo.text(205,98,'Ingreso 90',23)
    lienzo.line(295,74,295,183,azul,5)
    for letra,y,valor in [('A',74,40),('B',183,30)]:
        lienzo.arrow(295,y,409,y,verde,5)
        lienzo.box(429,y-33,221,66,hierba)
        lienzo.text(540,y+8,f'Lateral {letra}  ·  {valor}',24)
    lienzo.cap('Simulación  ·  Faltan por explicar 20 unidades')


def _otros(lienzo,n):
    barras={
        11:('Censo 2025  ·  Personas por región natural',[('Costa',19187420),('Sierra',8732203),('Selva',4786405)],'INEI  ·  Total censado de 32 706 028 personas'),
        12:('Densidad de población  ·  Habitantes por km²',[('Loreto',2.7),('Ucayali',5.7),('Piura',58.6),('Lambayeque',94.1)],'INEI  ·  Promedios departamentales de 2025'),
        13:('Personas censadas de 12 a 16 años en 2025',[('Loreto',123220),('Ucayali',66368),('Tumbes',25019),('Pasco',23337)],'INEI  ·  Grupo de edad en cuatro departamentos'),
        14:('Alcance desde la costa en millas náuticas',[('Paita',100),('Chicama',100),('Chimbote',60)],'IMARPE, junio de 2026  ·  Alcance común de 60'),
        15:('Desembarque de recursos marítimos en 2025 (t)',[('Chimbote',1080981),('Callao',661396),('Paita',489012)],'INEI  ·  Cifras preliminares de tres puertos'),
        19:('Abras de Junín  ·  Altitud en metros',[('Anticona',4705),('La Viuda',4638),('Acopalca',4592),('La Cumbre',4355)],'INEI  ·  Referencia al nivel medio del mar'),
        22:('Bultos recibidos por semana en el puerto',[('Referencia',120),('Vaciante',60)],'Simulación  ·  Menos viajes y menos bultos por viaje'),
        24:('Pérdida de bosque húmedo amazónico en 2024 (ha)',[('Ucayali',34431),('Madre de Dios',31382),('Loreto',24635)],'INEI y MINAM  ·  Pérdida en un año'),
    }
    bloques={
        16:('Veda de concha negra  ·  Tumbes, 2026',[('15 de febrero','Inicio'),('6 de marzo','Reporte'),('31 de marzo','Fin del período')],'El cambio de marea no modifica el período'),
        21:('Dos puntos llamados Lampayuni en el Titicaca',[('Isla Soto','Muelle'),('Latitud sur','32′ frente a 39′'),('Isla Amantaní','Desembarcadero')],'INEI  ·  La referencia de Soto se ubica más al norte'),
        23:('Santa Clara de Raimondi, Ucayali',[('Parcela','Cacao y árboles'),('Planta','Transformación'),('Producto','Chocolate')],'El compromiso de conservar bosque se mide aparte'),
    }
    if n in barras:_barras(lienzo,barras[n])
    elif n in bloques:_bloques(lienzo,bloques[n])
    elif n in (18,20,26):_humedad(lienzo,n)
    elif n==17:_riego(lienzo)
    else:_aplicaciones(lienzo,n)


def _plaza(lienzo):
    for fila in range(3):
        for col in range(4):
            x,y=97+69*col,58+69*fila
            color,clave=(azul,'P') if fila==1 else (morado,'D') if fila==0 and col<2 else (verde,'J')
            lienzo.box(x-32,y-32,64,64,color,6)
            lienzo.text(x,y+10,clave,29,blanco)
    lienzo.arrow(31,127,59,127,tinta,4)
    lienzo.arrow(344,127,372,127,tinta,4)
    _clave(lienzo,[('Paso',azul),('Descanso',morado),('Juego',verde)],433)
    lienzo.cap('Plaza ficticia  ·  Cuatro casillas de paso continuo')


def _horarios(lienzo):
    for hora in range(7,14):
        x=243+(hora-7)*66
        lienzo.line(x,56,x,224,linea,2)
        lienzo.text(x,45,f'{hora} h',20)
    lienzo.box(309,62,66,107,arena,0)
    for fila,(nombre,inicio,fin) in enumerate([('Descarga',7,9),('Pasajeros',8,10),('Feria',7,13)]):
        y=92+fila*57
        lienzo.text(211,y+8,nombre,23,align='end')
        lienzo.box(243+(inicio-7)*66,y-14,(fin-inicio)*66,28,(azul,verde,morado)[fila],3)
    lienzo.cap('Caso simulado  ·  Descarga y pasajeros de 8 a 9 h')


def _aplicaciones(lienzo,n):
    barras={
        34:('Emisión por persona  ·  Unidades simuladas',[('Vehículo A',6),('Vehículo B',3)],'El mismo trayecto  ·  12 ÷ 2 = 6 y 30 ÷ 10 = 3'),
        36:('Descartables por 100 refrigerios  ·  Simulación',[('Semana 1',40),('Semana 2',30)],'La tasa baja aunque el total pasa de 80 a 90'),
        39:('Inundaciones  ·  Distritos por nivel de riesgo',[('Muy alto',279),('Alto',425)],'Cenepred  ·  Escenario de enero a marzo de 2027'),
    }
    if n in barras:_barras(lienzo,barras[n])
    elif n==30:_plaza(lienzo)
    elif n==31:_horarios(lienzo)
    elif n==28:
        lienzo.text(360,52,'Cusco  ·  Dos indicadores distintos',26)
        for x,color,medio,lugar,dato in [(194,azul,'Aire','Parque Mariscal Gamarra','Partículas finas'),(526,morado,'Luz','Avenidas y óvalo','Luminancia')]:
            lienzo.box(x-151,76,302,143,fondo)
            lienzo.text(x,110,medio,25,color)
            lienzo.text(x,153,lugar,22,tinta,w=277)
            lienzo.text(x,196,dato,23,color)
        lienzo.cap('MINAM 2026  ·  Más de 200 mediciones de luz')
    elif n==33:
        lienzo.text(360,59,'Superficie glaciar inicial  ·  100 %',27)
        for x,fraccion,color,dato,leyenda in [(53,.4085,azul,'40,85 %','Permanece'),(53+614*.4085,.5915,cafe,'59,15 %','Reducción')]:
            ancho=614*fraccion
            lienzo.box(x,91,ancho,72,color,0)
            lienzo.text(x+ancho/2,138,dato,28,blanco)
            lienzo.text(x+ancho/2,208,leyenda,24,color)
        lienzo.cap('Inventario de 2026  ·  Cambio en 62 años')
    elif n==38:
        lienzo.text(360,47,'Red ficticia con una sola conexión',25)
        lienzo.line(86,144,392,144,gris,6)
        for y,letra in [(90,'A'),(204,'B')]:
            lienzo.line(392,144,493,y,gris,6)
            lienzo.dot(493,y,11,azul)
            lienzo.text(593,y+8,'Centro '+letra,24)
        lienzo.dot(86,144,11,verde)
        lienzo.text(119,196,'Servicio',24,verde)
        lienzo.line(234,122,270,166,rojo,9)
        lienzo.line(234,166,270,122,rojo,9)
        lienzo.text(253,99,'Interrupción',22,rojo)
        lienzo.cap('Una vía compartida puede afectar a dos centros')
    elif n==40:
        lienzo.box(72,45,344,173,'none',42,azul,4)
        lienzo.box(285,45,363,173,'none',42,morado,4)
        lienzo.text(178,94,'Inundación',25,azul)
        lienzo.text(533,94,'Movimiento',25,morado)
        lienzo.text(178,161,'A',32)
        lienzo.text(350,102,'B',31)
        lienzo.text(350,176,'C',31)
        lienzo.text(533,161,'D     E',32)
        lienzo.cap('Simulación  ·  B y C pertenecen a ambos grupos')
    elif n==43:_bloques(lienzo,('Simulacro  ·  Tres preguntas para la clase',[('Fuente','¿Quién invita?'),('Objetivo','¿Qué se ensaya?'),('Revisión','¿Qué mejorar?')],'Una fecha de práctica no predice un sismo'))
    else:raise ValueError(f'Esquema geográfico inexistente {n}')
