"""Cartografía de práctica, paisajes y registros escolares de quinto de primaria."""
from figures import SVG,ink as tinta,blue as azul,mint as verde,red as rojo,white as blanco,gray as gris,violet as violeta,orange as naranja,gold as oro
from tecnologia_quinto import texto,tabla,flechas,cielo,agua,arena,rosa,lila,menta,oscuro,madera

def norte(d,x,y):
    d.arrow(x,y+70,x,y+32,tinta,4)
    texto(d,x,y+22,'N',40,tinta,20)

def rotulo(d,x,y,frase,ancho=190,color=tinta):
    d.box(x-ancho/2,y-22,ancho,31,blanco,6)
    texto(d,x,y,frase,ancho-9,color,19)

def arbol(d,x,y,r=22):
    d.line(x,y,x,y+r*1.55,madera,6)
    d.dot(x,y,r,verde)
    d.dot(x-r*.3,y-r*.3,r*.48,'#4cb181')

def casa(d,x,y,r=22,color=madera):
    d.box(x-r,y-r*.9,r*2,r*1.8,blanco,1,color,2)
    d.path(f'M{x-1.25*r} {y-r*.85} L{x} {y-1.65*r} L{x+r*1.25} {y-r*.85} Z',color)
    d.box(x-r*.25,y,r*.5,r*.9,color,1)

def cuadricula(d,x,y,relleno,marcas,tono=agua,lado=54):
    for i,columna in enumerate('ABC'):
        texto(d,x+(i+.5)*lado,y-7,columna,40,gris,17)
        for j in range(2):
            clave=columna+str(j+1)
            a=x+i*lado;b=y+j*lado
            if i==0:texto(d,x-20,b+.5*lado+6,j+1,25,gris,17)
            d.box(a,b,lado,lado,tono if clave in relleno else blanco,0,gris,2)
            if clave in marcas:d.dot(a+.5*lado,b+.5*lado,10,rojo,blanco,2)

def esp5(codigo):
    n=int(codigo)
    d=SVG((n+1)%5)
    d.box(19,12,682,239,blanco,19)
    pie=d.cap
    if n==1:
        tabla(d,[['Mapa','Tema','Registro','Publicación'],['A','Embarcaderos','2019','2025'],['B','Caminos','2024','2025']],644,38,61,39)
        pie('Loreto · fichas de práctica')
    elif n==2:
        for i in range(4):
            x=80+140*i
            d.box(x,89,140,62,[cielo,menta][i%2],0,tinta,2)
            texto(d,x+70,128,'1 cm',126)
            texto(d,x+70,194,'50 m',126,verde)
        texto(d,360,59,'Medida en el plano original',580)
        texto(d,360,230,'Equivalencia en el terreno',580,verde)
        pie('Escala 1 a 5000 · dibujo ampliado')
    elif n==3:
        for a,paso,nombre in [(60,50,'A'),(382,112,'B')]:
            d.box(a-12,32,292,169,'#f7f2db',12)
            for i in range(3):
                x=a+133+paso*(i-1)
                d.path(f'M{x-10} 42 q35 40 0 70 t5 79','none',[verde,madera,violeta][i],5)
                rotulo(d,x,126,[2200,2250,2300][i],49,[verde,madera,violeta][i])
            texto(d,a+134,233,'Ladera '+nombre)
        pie('Curvas de nivel · alturas en metros')
    elif n==4:
        for j,nombre in enumerate(['Humedal','Viviendas','Ambas capas']):
            x=65+218*j
            cuadricula(d,x,72,['A1','B1','B2'] if j!=1 else [],['B1','B2','C2'] if j!=0 else [])
            texto(d,x+81,221,nombre,195)
        pie('Celeste para humedales y puntos para viviendas')
    elif n==5:
        d.box(49,35,347,183,menta,16)
        d.path('M65 188 Q190 60 380 121','none',azul,8)
        for x,y,r,letra in [(122,87,15,'Sol'),(256,164,15,'Río'),(318,80,23,'Cerro')]:
            d.dot(x,y,r,violeta,blanco,2)
            rotulo(d,x,y+r+21,letra,77)
        texto(d,545,53,'Habitantes',214)
        for j,(r,valor) in enumerate([(8,'1 a 100'),(15,'101 a 300'),(23,'301 a 500')]):
            d.dot(455,88+53*j,r,violeta)
            texto(d,571,96+53*j,valor,168)
        pie('Centros poblados ficticios · Áncash')
    elif n==6:
        d.box(65,65,590,161,'#fbf2df',9)
        d.path('M149 108 Q321 37 467 95 Q548 208 316 203 Q134 217 149 108 Z',menta,verde,5)
        d.line(360,29,360,235,gris,4)
        texto(d,218,49,'Distrito Oeste',251)
        texto(d,508,49,'Distrito Este',251)
        for x,y,t in [(233,136,'A'),(431,128,'B'),(572,166,'C')]:
            d.dot(x,y,16,violeta)
            texto(d,x,y+7,t,28,blanco,19)
        texto(d,255,180,'Reserva',150,verde,21)
        norte(d,617,74)
        pie('Dos distritos y una reserva ficticia')
    elif n==7:
        d.box(47,36,626,166,cielo,15)
        d.box(47,118,626,83,agua,10)
        for x in [90,150,211,500,559,624]:
            for dx in [-29,0,29]:
                d.path(f'M{x} 98 Q{x} 141 {x+dx} 156','none',madera,5)
            arbol(d,x,81,30)
        d.path('M267 121 h173 l-31 33 h-111 Z',madera)
        d.line(358,71,358,120,madera,5)
        d.path('M365 72 l53 40 h-53 Z',blanco,azul,2)
        for x,v in [(150,'Raíces'),(353,'Canal'),(554,'Manglar')]:texto(d,x,233,v,160)
        pie('Tumbes · navegar sin dañar las raíces')
    elif n==8:
        d.oval(297,133,147,103,cielo);d.oval(425,133,147,103,menta)
        d.path('M361 40.3 A147 103 0 0 1 361 225.7 A147 103 0 0 1 361 40.3 Z',lila)
        for x,y,s,t in [(226,109,'Solo muestra','5'),(361,109,'Ambas','3'),(500,109,'Solo recepción','2')]:
            texto(d,x,y,s,120,tinta,20)
            texto(d,x,y+56,t,82,violeta,44)
        pie('Taquile · personas por tarea en el ejemplo')
    elif n==9:
        texto(d,360,54,'Meses del año',480)
        for j,mes in enumerate('Ene Feb Mar Abr May Jun Jul Ago Set Oct Nov Dic'.split()):
            x=53+51.5*j
            d.box(x,84,49,56,menta if 5<=j<=10 else cielo,5)
            texto(d,x+24,119,mes,43,tinta,18)
            if j in [3,7,9]:d.dot(x+24,158,8,violeta)
        d.box(102,191,24,24,menta,3)
        texto(d,262,211,'Temporada sugerida',240,tinta,21)
        d.dot(424,203,9,violeta);texto(d,537,211,'Fechas del aula',190,tinta,21)
        pie('Lachay · calendario de práctica')
    elif n==10:
        d.box(49,35,623,183,menta,14)
        d.oval(191,130,123,71,agua)
        texto(d,191,132,'Humedal',151)
        d.path('M411 35 V218 M433 35 V218','none',gris,5)
        for x in [492,554,616]:casa(d,x,84,17)
        for x,v in [(321,'A'),(549,'B')]:
            d.dot(x,151,24,violeta,blanco,3)
            texto(d,x,159,v,29,blanco)
        rotulo(d,554,201,'Sala',110)
        rotulo(d,321,201,'Orilla',110)
        pie('Pantanos de Villa · lugares ficticios para conversar')
    elif n==11:
        flechas(d,[('Bote','30 minutos'),('Caminata','3 km · 60 minutos'),('Espera','15 minutos')])
        texto(d,360,228,'La caminata y la espera tienen tiempos simulados.',610,gris,20)
        pie('Sandoval · duración y distancia')
    elif n==12:
        d.box(48,48,625,171,menta,15)
        d.oval(357,132,242,65,agua)
        d.line(358,49,358,219,violeta,4)
        for x,v,numero in [(214,'Sector A','12'),(504,'Sector B','9')]:
            rotulo(d,x,83,v,136)
            texto(d,x,159,numero,113,tinta,37)
        d.arrow(294,144,417,144,azul)
        texto(d,361,40,'Lago · esquema de práctica',400,gris,18)
        pie('Avistamientos en dos sectores vecinos')
    elif n==13:
        tabla(d,[['Registro','Cacao','Cultivo','Bosque'],['Inicial','30 sacos','8 ha','12 ha'],['Final','36 sacos','8 ha','12 ha']],630,45,57,27)
        texto(d,360,230,'ha significa hectárea',465,gris,20)
        pie('Cosecha y superficie · ejemplo de San Martín')
    elif n==14:
        for x,t,patron in [(68,'Plano A','11110'),(404,'Plano B','11011')]:
            for j in range(2):
                for i,c in enumerate(patron):
                    d.box(x+49*i,60+49*j,49,49,menta if c=='1' else arena,0,tinta,2)
                    if c=='1':arbol(d,x+49*i+24,81+49*j,12)
            texto(d,x+122,200,t,196)
        texto(d,360,232,'Cada casilla verde equivale a una hectárea de bosque.',610,gris,19)
        pie('Igual extensión y distinta distribución')
    elif n==15:
        flechas(d,[('Denuncia','Posible descarga'),('Monitoreo','Puntos de control'),('Informe','Datos y análisis')])
        texto(d,360,225,'La noticia inicial confirma el monitoreo.',621,tinta,21)
        pie('Pimentel · distinguir una alerta de un resultado')
    elif n==16:
        tabla(d,[['Época','Sector 1','Sector 2','Sector 3'],['Año seco','Menos plantas','Menos plantas','Menos plantas'],['Vuelven lluvias','Se recupera','Se recupera','Sigue la pérdida']],640,40,57,33)
        texto(d,360,230,'Observaciones en la misma temporada',570,gris,19)
        pie('Zona seca de Piura · caso ficticio')
    elif n==17:
        d.box(44,31,628,195,cielo,12)
        d.path('M44 68 Q167 55 299 122 T560 172 L671 172 V226 H44 Z',arena)
        d.path('M49 68 Q167 55 299 122 T560 172','none',madera,8)
        d.path('M498 172 h45 l20 36 h61 l19 -36 h26 v54 H498 Z',arena)
        d.path('M544 177 L563 209 H624 L643 177 Z',agua,azul,3)
        for x,y in [(530,192),(582,201),(606,201),(598,193),(618,194)]:d.dot(x,y,4,madera)
        for i in range(4):d.arrow(185+i*65,54+28*i,230+i*65,75+28*i,azul,4)
        rotulo(d,147,142,'Parcela alta',169)
        rotulo(d,555,121,'Canal',109)
        pie('Hipótesis · el agua arrastra suelo hacia el canal')
    elif n==18:
        tabla(d,[['Periodo','Cola inicial','Llegan','Pasan'],['Primeros 5 min','0','18','12'],['Otros 5 min','6','8','12']],650,35,57,28)
        texto(d,360,229,'Cola final = cola inicial + llegadas − salidas',630,gris,21)
        pie('Ejemplo de Trujillo · vehículos en espera')
    elif n==19:
        for j in range(2):
            x=72+333*j
            d.box(x,36,235,132,arena,3,madera,4)
            for i in range(3):
                for k in range(6):
                    d.box(x+17+34*k,48+i*42,23,28,[verde,azul,violeta][(k+i)%3],2)
                d.line(x,77+i*42,x+235,77+i*42,madera,4)
            if j==0:
                for a in [x+22,x+213]:
                    d.box(a-11,20,22,33,gris,4)
                    d.dot(a,30,5,blanco)
            texto(d,x+118,200,['A · asegurado','B · por revisar'][j],243)
            texto(d,x+118,232,'20 escolares',229,gris,20)
        pie('La revisión de los estantes corresponde a adultos')
    elif n==20:
        cuadricula(d,110,64,['A2','B2','C2'],['A1','B2','C2'],agua,78)
        d.box(410,57,35,35,agua,3)
        texto(d,552,82,'Zona inundable',201)
        d.dot(428,134,11,rojo)
        texto(d,551,142,'Escuela',194)
        norte(d,553,158)
        pie('Piura · escenario ficticio de inundación')
    elif n==21:
        tabla(d,[['Fenómeno','Sector A','Sector B','Sector C'],['Ceniza','Sí','Sí','—'],['Lodo','—','Sí','Sí']],610,55,59,29)
        texto(d,360,232,'Simulación escolar sin valor de alerta',616,gris,21)
        pie('Dos escenarios volcánicos · sectores ficticios')
    elif n==22:
        for i,(lugar,valor,detalle) in enumerate([('Puno','0 °C','Localidad altoandina'),('Madre de Dios','28 °C a 18 °C','Entra aire frío en la selva')]):
            x=198+324*i
            d.box(x-150,35,300,181,[cielo,menta][i],15)
            texto(d,x,83,lugar,270)
            texto(d,x,141,valor,262,[azul,verde][i],35)
            texto(d,x,188,detalle,272,gris,21)
        pie('Dos reportes simulados de temperatura')
    elif n==23:
        flechas(d,[('Consulta','¿Qué dificulta leer?'),('Acción','Ampliar el plano'),('Prueba','Reconocer señales')])
        texto(d,360,226,'Participan usuarios y personal responsable.',630,gris,21)
        pie('Un apoyo de lectura se revisa con sus usuarios')
    elif n==24:
        tabla(d,[['Recurso','Uso en el colegio','Reposición natural'],['Luz del día','Iluminación','Renovable'],['Agua','Higiene','Renovable'],['Gas natural','Cocción de alimentos','No renovable']],646,37,50,33)
        pie('Recursos en una escuela imaginaria')
    elif n==25:
        for i,(cantidad,nombre,color) in enumerate([(15,'Plan inicial',azul),(11,'Tras reducir',verde),(4,'Tras reusar',violeta)]):
            y=65+67*i
            texto(d,118,y+8,nombre,156)
            for j in range(cantidad):d.box(210+27*j,y-19,23,38,color,3)
            texto(d,648,y+9,cantidad,61,color,28)
        pie('Soportes nuevos que se necesitan en cada etapa')
    elif n==26:
        for i,(uso,prioridad) in enumerate([('Agua para beber','Esencial'),('Lavado de manos','Esencial'),('Limpieza decorativa','Reprogramable')]):
            y=28+i*71
            d.box(72,y,576,59,[cielo,menta,arena][i],11)
            texto(d,218,y+37,uso,265)
            texto(d,511,y+37,prioridad,242,oscuro)
            d.line(368,y+11,368,y+47,blanco,3)
        pie('Usos del agua durante una interrupción')
    elif n==27:
        tabla(d,[['Llegada','Escolares','Vehículos de motor'],['Movilidad escolar','12','3'],['Auto','5','5'],['A pie','8','0']],630,45,50,33)
        pie('Chiclayo · conteo de práctica en la entrada')
    elif n==28:
        for j,v in enumerate([0,3,6,9]):
            y=200-v*17
            d.line(48,y,461,y,rojo if v==3 else '#dce4e8',3)
            texto(d,34,y+6,v,21,tinta,17)
        for i,(antes,durante) in enumerate([(7,3),(8,4),(6,2)]):
            x=121+132*i
            for j,v in enumerate([antes,durante]):
                a=x-38+41*j;y=200-v*17
                d.box(a,y,36,v*17,[azul,verde][j],3)
                texto(d,a+18,y+23,v,32,blanco,18)
            texto(d,x,231,'Día '+str(i+1),117,tinta,20)
        for j,(v,color) in enumerate([('Antes',azul),('En prueba',verde),('Meta diaria',rojo)]):
            d.box(490,47+57*j,25,21,color,2)
            texto(d,599,65+57*j,v,150,tinta,21)
        texto(d,580,221,'Máximo 3',201,rojo,22)
        pie('Envolturas visibles en el patio')
    else:raise ValueError('Número de esquema desconocido')
    return d.out()
