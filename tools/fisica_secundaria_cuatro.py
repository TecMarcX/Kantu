"""Modelos de cadenas, materiales y transferencia térmica de cuarto de secundaria."""
from tecnologia_quinto import blanco, tinta, gris, cielo, lila, menta, agua, arena, madera, rosa, azul, verde, violeta, rojo, linea, oro
from fisica_secundaria_tres import Esquema, circulo, dividir, filas, etiquetas
from fisica_secundaria_uno import rotulo, tarjeta, grafica

calido = '#AF3B22'
frio = '#145C95'
bosque = '#126448'


def fisica10(codigo):
    n = int(codigo)
    d = Esquema(n % 5)
    d.box(18, 12, 684, 243, blanco, 18)
    grupo = (n - 1) // 6
    [carbono, familias, cadenas, cambios, ambiente, calor, fases, muros, fluidos, energia, peru][grupo](d, n)
    d.cap(titulos[n - 1])
    return d.out()


def vinculo(d, x, y, fin, orden=1, tono=gris):
    for i in range(orden):
        alto = y + (i - (orden - 1) / 2) * 10
        d.line(x, alto, fin, alto, tono, 4)


def grupos(d, x, y, nombres, paso=90, ancho=70):
    for i, nombre in enumerate(nombres):
        a = x + (i - (len(nombres) - 1)/2) * paso
        if i:
            d.line(a - paso + ancho/2-3, y, a - ancho/2+3, y, gris, 4)
        tono = rosa if 'O' in nombre else cielo
        tarjeta(d, a, y, ancho, 46, nombre, tono)


def rotulos(d, pares):
    for x, titulo, valor in pares:
        rotulo(d, x, 49, titulo, 290, gris, 21)
        rotulo(d, x, 229, valor, 295, tinta, 21)


def carbono(d, n):
    if n == 1:
        for y in (66,184):
            d.line(114,y,233,125,azul,5)
            circulo(d,114,y,'H',verde)
        vinculo(d,233,125,382,2,calido)
        circulo(d,233,125,'C',azul,28)
        circulo(d,382,125,'O',calido,28)
        for x in (374,391):
            for y in (84,166):d.dot(x,y,4,calido)
        tarjeta(d,550,95,204,51,'2 enlaces C–H',cielo)
        tarjeta(d,550,165,204,51,'1 doble C=O',rosa)
        rotulo(d,350,232,'Cada raya representa un par compartido.',555)
    elif n == 2:
        grupos(d,360,122,['CH₃','CH₂','CH₂','CH₂','CH₂','CH₃'],105,76)
        rotulo(d,360,53,'Cinco conexiones C–C ocupan diez lugares',590)
        tarjeta(d,360,205,480,48,'2 × 3 H + 4 × 2 H = 14 H',menta)
    elif n == 3:
        for i, (nombre,valor) in enumerate([('Simple','H₃C–CH₃'),('Doble','H₂C=CH₂'),('Triple','HC≡CH')]):
            x = 141 + i * 220
            d.box(x-99,28,198,206,[cielo,lila,menta][i],12)
            rotulo(d,x,65,nombre,172)
            vinculo(d,x-47,123,x+47,i+1)
            for z in [-47,47]:circulo(d,x+z,123,'C',azul)
            rotulo(d,x,202,valor,168,tinta,26)
    elif n == 4:
        for i in range(4):
            d.line(90+135*i,145-80*(i%2),225+135*i,65+80*(i%2),tinta,5)
        for i in range(5):
            x=90+135*i
            d.dot(x,145-80*(i%2),8,verde if i in [0,4]else azul)
            rotulo(d,x,179-139*(i%2),i+1,60)
        grupos(d,360,217,['CH₃','CH₂','CH₂','CH₂','CH₃'],125,82)
    elif n == 5:
        puntos=[(103,67),(251,67),(399,67),(547,67),(399,139),(399,211)]
        for i,j in [(0,1),(1,2),(2,4),(4,5),(2,3)]:d.line(*puntos[i],*puntos[j],gris if j==3 else verde,6)
        for i,(x,y) in enumerate(puntos):circulo(d,x,y,'ABCDEF'[i],gris if i==3 else verde)
        tarjeta(d,187,156,242,54,'Cinco en la ruta',menta)
        rotulo(d,187,219,'Seis C en total',248)
        rotulo(d,552,143,'Rama en C',203,gris)
    elif n == 6:
        puntos=[(105,91),(241,91),(241,174),(105,174)]
        d.box(105,91,136,83,'none',0,gris,4)
        for x,y in puntos:tarjeta(d,x,y,70,42,'CH₂')
        rotulos(d,[(173,'Un ciclo','C₄H₈'),(505,'Un doble enlace','C₄H₈')])
        tarjeta(d,505,133,338,76,'CH₂=CH–CH₂–CH₃',lila)


def familias(d, n):
    if n == 7:
        grupos(d,186,128,['CH₃','CH₂','CH₂','CH₃'],79,61)
        d.line(524,118,524,177,gris,4)
        grupos(d,524,110,['CH₃','CH','CH₃'],94,65)
        tarjeta(d,524,172,66,45,'CH₃')
        rotulos(d,[(186,'Butano','Ningún C con tres vecinos C'),(524,'2-metilpropano','Un C con tres vecinos C')])
    elif n == 8:
        for i in range(2):
            y=89+99*i
            for a in range(3):
                x=261+a*111
                vinculo(d,x,y,x+111,2 if a==i else 1,calido if i==a else gris)
            for a in range(4):
                x=261+a*111
                if i==0:rotulo(d,x,45,a+1,70,gris)
                circulo(d,x,y,'C',azul)
            rotulo(d,128,y+7,['But-1-eno','But-2-eno'][i],168)
    elif n == 9:
        for x in (218,360,502):
            d.line(x,88,x,160,gris,4)
            tarjeta(d,x,66,88,46,'OH',rosa)
        grupos(d,360,157,['CH₂','CH','CH₂'],142,89)
        rotulo(d,360,227,'Tres H en los OH y cinco H unidos a carbonos',597)
    elif n == 10:
        grupos(d,360,94,['CH₃','CH₂','O','H'],134,79)
        grupos(d,360,202,['CH₃','O','CH₃'],134,79)
        rotulo(d,360,48,'Alcohol · el O se une a un C y un H',492)
        rotulo(d,360,161,'Éter · el O se une a dos carbonos',492)
    else:
        izq,der=(('Propanal','Propanona')if n==11 else ('Ácido','Éster'))
        for i,x in enumerate([184,520]):
            for a in (x-5,x+5):d.line(a,101,a,166,calido,4)
            tarjeta(d,x,86,58,43,'O',rosa)
            rotulo(d,x,47,[izq,der][i],299,gris)
            if n==11:
                grupos(d,x,166,['CH₂','C','H']if not i else['CH₃','C','CH₃'],80,57)
                if not i:
                    d.line(x-80,146,x-80,111,gris,4)
                    tarjeta(d,x-80,99,61,40,'CH₃')
            else:
                grupos(d,x,166,['CH₃','C','OH']if not i else['H','C','O'],80,57)
                if i:
                    d.line(x+80,146,x+80,111,gris,4)
                    tarjeta(d,x+80,99,61,40,'CH₃')
            rotulo(d,x,232,'C₃H₆O'if n==11 else 'C₂H₄O₂',200)


def hilera(d,y,cantidad,puntos=(),x=87,ancho=546):
    paso=ancho/(cantidad-1)
    for j in range(cantidad-1):
        if j in puntos:
            a=x+(j+.5)*paso
            d.line(a-7,y+12,a+7,y-12,rojo,5)
        else:d.line(x+j*paso,y,x+(j+1)*paso,y,gris,6)
    for j in range(cantidad):d.dot(x+j*paso,y,15,azul)


def cadenas(d,n):
    if n==13:
        tarjeta(d,165,85,245,65,'CH₂=CH₂',cielo)
        d.arrow(306,85,384,85,verde,5)
        tarjeta(d,538,85,264,65,'[–CH₂–CH₂–]ₙ',menta)
        for i in range(3):d.box(47+210*i,146,204,79,[menta,cielo,lila][i],10)
        vinculo(d,43,186,65)
        vinculo(d,653,186,676)
        grupos(d,359,186,['CH₂']*6,105,73)
    elif n==14:
        etiquetas(d,['Unidad','Masa media','Longitud media'],['28 g/mol','28 000 g/mol','1000'],['Dos C y cuatro H','Por cadena','Repeticiones'])
    elif n==15:
        rotulo(d,360,56,'Una conexión nueva por cada par contiguo',621)
        hilera(d,112,6)
        for i in range(5):
            a=87+109.2*(i+.5)
            d.arrow(a,128,a,167,verde,3)
            tarjeta(d,a,203,78,46,'H₂O',cielo)
    elif n==16:
        for i in range(8):
            d.line(65+18*i,67,65+18*i,190,violeta,10)
            d.line(60,66+17*i,196,66+17*i,azul,9)
        for i in range(0,8,2):
            for j in range(0,8,2):
                d.line(65+18*i,61+17*j,65+18*i,70+17*j,violeta,10)
        d.arrow(215,132,253,132,verde)
        for i in range(6):
            y=82+18*i
            d.path(f'M276 {y} q32 -14 69 0 t72 0','none',madera,5)
        d.arrow(437,132,474,132,verde)
        tarjeta(d,586,132,186,79,'C₆H₁₀O₅',menta)
        for x,t in [(128,'Tejido'),(350,'Fibras'),(586,'Repetición')]:rotulo(d,x,230,t,200)
    elif n==17:
        for i,x in enumerate((195,525)):
            d.box(x-132,64,264,132,cielo,8)
            for j in range(6 if not i else 4):
                y=80+j*(20 if not i else 31)
                d.line(x-111,y,x+111,y,azul,5)
                if i:
                    for k in range(4):
                        a=x-96+k*52
                        d.line(a,y,a+17,y+15,violeta,4)
        rotulos(d,[(195,'Menos ramas','240 g en 250 cm³'),(525,'Más ramas','230 g en 250 cm³')])
    else:
        for i,(nombre,v,tono) in enumerate([('Inicial',10,gris),('Máxima',15,violeta),('Final de A',11,verde),('Final de B',13,azul)]):
            y = 52 + 54*i
            rotulo(d,119,y+7,nombre,163)
            d.box(222,y-21,v*29,42,tono,5)
            rotulo(d,222+v*14.5,y+7,f'{v} cm',163,blanco)


def cambios(d,n):
    if n==19:
        for y,t,a,b in [(91,'A',100,65),(186,'B',80,60)]:
            rotulo(d,82,y+6,t,70)
            dividir(d,y,[(b,str(b)+' N',azul),(a-b,str(a-b)+' N',calido)],148,a*5,49)
        rotulo(d,353,41,'Fuerza retenida en azul y reducción en rojo',610)
    elif n==20:
        hilera(d,70,8)
        hilera(d,182,8,(1,4))
        for j in (1,4):rotulo(d,87+78*(j+.5),139,'H₂O',95,calido)
        rotulo(d,360,233,'Cada marca roja indica una unión hidrolizada.',606)
    elif n==21:
        rotulo(d,360,48,'Ejemplo con dos rupturas en la cadena de 30',625)
        dividir(d,94,[(12,'12',azul),(18,'18',verde),(30,'30',violeta)])
        dividir(d,176,[(12,'12',azul),(18,'18',verde),(10,'10',violeta),(10,'10',calido),(10,'10',madera)])
        rotulo(d,360,235,'Las medias cambian de 20 a 12 unidades.',620)
    elif n==22:
        def cubo(x,y,a):
            h=a*.27
            d.box(x,y,a,a,cielo,0,azul,2)
            d.path(f'M{x} {y} l{h} {-h} h{a} l{-h} {h} Z',menta,azul,2)
            d.path(f'M{x+a} {y} l{h} {-h} v{a} l{-h} {h} Z',agua,azul,2)
        cubo(101,72,113)
        d.arrow(270,126,335,126,verde)
        for i in range(8):cubo(365+(i%4)*80,54+83*(i//4),54)
        rotulo(d,166,228,'Un cubo de 4 cm',232)
        rotulo(d,513,228,'Ocho cubos de 2 cm',320)
    elif n==23:
        dividir(d,90,[(35,'35 g de origen vegetal',verde),(15,'15 g restantes',gris)])
        rotulo(d,360,44,'A · Masa total de 50 g',450)
        tarjeta(d,360,172,548,54,'B · Ensayo de compostaje industrial',lila)
        rotulo(d,360,232,'¿Cuál cambia antes en una playa?',515)
    else:
        rotulo(d,360,52,'Balance ficticio del carbono inicial',552)
        dividir(d,115,[(6,'6 g asignados',verde),(14,'14 g por identificar',gris)])
        tarjeta(d,360,205,563,47,'El registro real de Lima duró 45 días.',cielo)


def ambiente(d,n):
    if n==25:filas(d,[('Pariñas',380,azul),('Lobitos',220,violeta),('Los Órganos',588,verde)],'ítems/kg',193)
    elif n==26:filas(d,[('Conchán',117,verde),('Pescadores',60,azul)],'ítems/m²')
    elif n==27:
        dividir(d,129,[(2,'Madera · 2 kg',madera),(1.5,'Nuevo · 1,5 kg',violeta),(1.5,'Reciclado · 1,5 kg',verde)])
        rotulo(d,360,66,'Masa del panel completo',553)
        rotulo(d,482,210,'3 kg de matriz plástica',360)
        d.path('M299 164 v11 h367 v-11','none',gris,3)
    elif n==28:filas(d,[('Recepción',200,gris),('PET',160,azul),('Fibra apta',136,verde)],'kg')
    elif n==29:
        dividir(d,125,[(33,'33 % de plásticos',azul),(67,'67 % de otros inorgánicos',gris)])
        rotulo(d,360,61,'Residuos inorgánicos aprovechables',584)
        tarjeta(d,360,206,565,48,'Plásticos · cerca de 1794 t al día',cielo)
    else:
        filas(d,[('12 usos',10,calido),('15 usos',8,azul),('16 usos',7.5,verde)],'g por uso')
        x=203+.8*455
        d.line(x,25,x,242,tinta,3)


def balance(d, izquierda, centro, derecha, sentido='sale'):
    for i,(x,(titulo,dato,detalle),tono) in enumerate(zip([135,360,585],[izquierda,centro,derecha],[rosa,lila,cielo])):
        d.box(x-88,30,176,205,tono,13)
        d.lines(x,71,titulo,160,64,21,tinta,True,2)
        tarjeta(d,x,135,158,55,dato,blanco,[calido,violeta,frio][i])
        d.lines(x,198,detalle,155,64,20,tinta,True,2)
    d.arrow(230,135,265,135,calido,5)
    if sentido=='sale':d.arrow(455,135,490,135,frio,5)
    else:d.arrow(490,135,455,135,frio,5)


def vaso(d,x,nivel,tono,texto,detalle):
    d.box(x-90,189-nivel,180,nivel,tono,0)
    d.path(f'M{x-90} 49 v140 h180 v-140','none',gris,4)
    rotulo(d,x,177,texto,161)
    rotulo(d,x,229,detalle,218)


def calor(d,n):
    if n==31:
        vaso(d,190,40,agua,'250 g','22 °C')
        vaso(d,530,120,agua,'750 g','22 °C')
        rotulo(d,360,44,'Equilibrio térmico',340)
        rotulo(d,360,143,'0 J netos',140,verde)
    elif n==32:
        for y,a,b in [(82,'25,0 °C','32,6 °C'),(173,'298,15 K','305,75 K')]:
            tarjeta(d,149,y,188,59,a,cielo)
            tarjeta(d,572,y,188,59,b,rosa)
            d.arrow(264,y,457,y,verde,5)
            rotulo(d,357,y-14,'+7,6 °C' if y==82 else '+7,6 K',149,bosque)
        rotulo(d,360,238,'El cambio conserva el valor numérico.',569)
    elif n==33:
        vaso(d,174,104,rosa,'36 °C','Inicio · 500 g')
        vaso(d,546,104,cielo,'28 °C','Final · 500 g')
        d.arrow(293,118,429,118,azul)
        rotulo(d,360,80,'−8 K',123)
        rotulo(d,360,175,'−16,8 kJ',143)
    elif n==34:
        rotulo(d,360,46,'Capacidad térmica de cada pieza',573)
        filas(d,[('A',1600,azul),('B',2000,verde)],'J/K',151)
        rotulo(d,360,234,'Con 8000 J, A aumenta 5 K y B aumenta 4 K.',605)
    elif n==35:
        grafica(d,[0,1,2,3,4],[0,6,12,18,22,26],[([(0,18),(2,22),(4,26)],azul,'')],'Energía recibida (kJ)','Temperatura (°C)')
    else:balance(d,('Agua caliente','48 °C','100 g'),('Equilibrio','27 °C','400 g'),('Agua fría','20 °C','300 g'),'juntas')


def fases(d,n):
    if n==37:
        rotulo(d,360,48,'El líquido caliente cede 4000 J',558)
        dividir(d,103,[(4,'4000 J',calido)])
        dividir(d,180,[(3,'3000 J al líquido frío',azul),(1,'1000 J al vaso',verde)])
        rotulo(d,360,240,'Los otros dos componentes reciben 4000 J.',555)
    elif n==38:
        rotulo(d,360,52,'Masa inicial de hielo a 0 °C',591)
        dividir(d,99,[(2.5,'2,5 kg',frio)])
        dividir(d,177,[(2,'2 kg de hielo',frio),(.5,'0,5 kg',verde)])
        rotulo(d,360,234,'En verde, agua líquida después de absorber 167 kJ.',625)
    elif n==39:
        grafica(d,[0,100,200,300,397],[-10,-5,0,5,10],[([(0,-10),(21,0),(355,0),(397,10)],azul,'')],'Energía acumulada (kJ)','Temperatura (°C)')
        tarjeta(d,324,93,344,42,'Meseta de 21 a 355 kJ',menta)
    elif n==40:
        filas(d,[('Disponibles',42,verde),('Necesarios',66.8,frio)],'kJ')
        rotulo(d,360,50,'Para fundir los 200 g de hielo',516)
        rotulo(d,360,232,'Queda una parte de hielo a 0 °C.',498)
    elif n==41:
        balance(d,('Entorno','24 kJ','Aporte externo'),('Evaporación','36 kJ','15 g de agua'),('Paño y agua','12 kJ','Aporte restante'),'juntas')
    else:
        for x,t,tono in [(185,'18 °C',cielo),(535,'25 °C',menta)]:
            d.box(x-63,59,126,140,tono,14,gris,3)
            d.box(x-67,49,134,24,gris,5)
            rotulo(d,x,143,t,111)
        for i in range(6):
            x=106 if i%2==0 else 264
            y=99+(i//2)*38
            d.path(f'M{x} {y-13} q-19 27 0 24 q19 3 0 -24Z',azul)
        rotulo(d,360,231,'Punto de rocío del aire · 22 °C',523)


def muro(d,izq,der,capas,leyenda):
    total=sum(v for v,_,_ in capas)
    x=188
    for v,tono,dato in capas:
        ancho=344*v/total
        d.box(x,54,ancho,123,tono,0,gris,2)
        rotulo(d,x+ancho/2,91,dato,ancho-7,tinta,21)
        x+=ancho
    d.arrow(123,135,590,135,calido,6)
    rotulo(d,108,98,izq,137,calido)
    rotulo(d,611,98,der,137,frio)
    tarjeta(d,360,221,563,47,leyenda,cielo)


def muros(d,n):
    if n==43:muro(d,'18 °C','8 °C',[(1,arena,'Espesor de 0,20 m')],'150 W hacia la cara más fría')
    elif n in (44,45):
        for i,x in enumerate((192,530)):
            ancho,valor,dato=([(51,'3 cm','A · 40 W'),(136,'8 cm','B · 20 W')]if n==44 else[(136,'8 cm','6 W'),(68,'4 cm','18 W')])[i]
            d.box(x-ancho/2,67,ancho,114,arena,3,madera,2)
            if n==45:
                for j in range(7):
                    a=x-ancho*.40+j*ancho*.8/6
                    d.path(f'M{a} 76 q8 24 0 48 t0 48','none',madera,3)
            d.arrow(x-112,137,x+112,137,calido,4)
            rotulo(d,x,49,valor,148)
            tarjeta(d,x,219,212,43,dato,cielo if not i else lila)
    elif n==46:
        muro(d,'24 °C','9 °C',[(1,arena,'0,20 K/W'),(1,menta,'0,30 K/W')],'30 W en las dos capas en serie')
        rotulo(d,360,40,'Contacto a 18 °C',326)
    elif n==47:
        d.box(66,48,324,162,arena,0,madera,3)
        d.box(93,75,81,108,agua,0,frio,3)
        d.line(133,75,133,183,frio,3)
        d.line(93,129,174,129,frio,3)
        rotulo(d,277,119,'Muro',146)
        rotulo(d,277,154,'10 m²',146)
        tarjeta(d,540,76,226,54,'Ventana · 2 m²',cielo)
        tarjeta(d,540,145,226,54,'100 W por vía',lila)
        rotulo(d,540,219,'Total de 200 W',251)
        rotulo(d,224,237,'Fachada de 12 m²',345)
    else:balance(d,('Entrada','130 W','Durante 15 min'),('Pared','+36 kJ','Acumulación'),('Salida','90 W','Durante 15 min'))


def fluidos(d,n):
    if n==49:
        for x,c,t,v in [(196,cielo,'Patio fresco','1,2 kg/m³'),(524,rosa,'Patio cálido','1 kg/m³')]:
            d.box(x-143,38,286,174,c,12)
            rotulo(d,x,75,t,201)
            rotulo(d,x,183,v,169)
        d.arrow(195,127,531,127,verde,5)
        d.arrow(615,163,615,83,calido,5)
        d.arrow(111,83,111,163,frio,5)
        rotulo(d,360,239,'Circulación posible con una conexión baja',587)
    elif n==50:
        d.box(50,105,620,66,cielo,4,frio,3)
        for i in range(6):d.arrow(76+99*i,138,136+99*i,138,frio if i<3 else calido,5)
        rotulo(d,153,83,'Entra a 20 °C',208)
        rotulo(d,563,83,'Sale a 25 °C',209)
        d.arrow(360,45,360,98,calido,5)
        rotulo(d,240,48,'4,2 kW',165,calido)
        tarjeta(d,360,218,411,54,'Caudal de agua de 0,2 kg/s',menta)
    elif n==51:filas(d,[('Natural · 10 K',30,gris),('Forzada · 10 K',90,azul),('Forzada · 5 K',45,verde)],'W',218)
    elif n==52:
        d.dot(128,67,23,oro)
        d.arrow(170,73,352,158,madera,7)
        d.arrow(367,158,548,71,azul,5)
        d.box(60,166,600,24,arena,2,madera,3)
        d.arrow(360,188,360,236,calido,6)
        rotulo(d,292,75,'6000 W',142)
        rotulo(d,585,50,'2400 W reflejados',210,frio,20)
        rotulo(d,518,225,'3600 W absorbidos',277,calido)
    elif n==53:
        d.box(40,182,640,55,arena,9)
        for i,(titulo,valor) in enumerate([('Emite',360),('Absorbe',290),('Aire aporta',20)]):
            x=146+i*214
            rotulo(d,x,52,titulo,190)
            rotulo(d,x,90,f'{valor} W/m²',185)
            d.arrow(x,176 if not i else 111,x,111 if not i else 176,calido if not i else azul,6)
        rotulo(d,360,218,'El suelo pierde 50 W/m²',443)
    else:
        d.box(250,63,180,145,arena,20,gris,4)
        d.box(270,75,140,121,rosa,13,calido,3)
        d.box(243,49,194,29,gris,6)
        d.arrow(323,111,195,41,calido,5)
        d.arrow(410,143,520,143,violeta,5)
        d.arrow(281,177,184,208,azul,5)
        rotulo(d,115,47,'Tapa · 4 W',148)
        rotulo(d,594,111,'Radiación',158)
        rotulo(d,594,151,'3 W',110)
        rotulo(d,141,235,'Soporte · 2 W',203)


def energia(d,n):
    if n==55:balance(d,('Calor','900 J','Entrada'),('Cámara','+650 J','Cambio en U'),('Trabajo','250 J','Salida'))
    elif n==56:balance(d,('Trabajo','3600 J','Recibido'),('Fluido','+2 K','Temperatura'),('Calor','0 J','Aislamiento'),'juntas')
    elif n==57:
        dividir(d,81,[(1,'Calor recibido · 1500 J',calido)])
        d.arrow(360,119,360,146,gris,5)
        dividir(d,184,[(450,'Trabajo · 450 J',verde),(1050,'Calor cedido · 1050 J',frio)])
        rotulo(d,360,242,'El trabajo representa el 30 % del aporte.',576)
    elif n==58:balance(d,('Trabajo','300 J','Entrada'),('Al ambiente','1200 J','Calor total'),('Del interior','900 J','Calor extraído'),'juntas')
    elif n==59:
        for x,tono,t,v in [(159,rosa,'60 °C','Cede 2 kJ'),(561,cielo,'20 °C','Gana 2 kJ')]:
            d.box(x-99,39,198,134,tono,10)
            rotulo(d,x,87,t,179)
            rotulo(d,x,139,v,179)
        d.arrow(277,113,443,113,calido)
        rotulo(d,360,88,'2000 J',147)
        tarjeta(d,360,216,530,47,'Al final ambos están a 40 °C',menta)
    else:
        for x,tono,t,v in [(159,rosa,'400 K','−3 J/K'),(561,cielo,'300 K','+4 J/K')]:
            d.box(x-99,39,198,134,tono,10)
            rotulo(d,x,87,t,179)
            rotulo(d,x,139,v,179)
        d.arrow(277,113,443,113,verde)
        rotulo(d,360,88,'1200 J',147)
        tarjeta(d,360,216,530,47,'Cambio total de entropía de +1 J/K',menta)


def peru(d,n):
    if n==61:
        for i,(a,b)in enumerate([(60,120),(80,90)]):
            y=76+i*95
            rotulo(d,95,y+9,'Panel '+('B'if i else 'A'),119)
            for j,v in enumerate([a,b]):
                d.box(165,y-36+39*j,v*4,34,azul if not j else violeta,4)
                rotulo(d,228,y-12+39*j,str(v)+' W',94,blanco,19)
        d.line(565,26,565,213,calido,4)
        rotulo(d,350,238,'Azul en seco · Violeta con humedad · Límite de 100 W',617,tinta,20)
    elif n==62:
        etiquetas(d,['Salinas','Chuapalca','Interior ideal'],['−9,2 °C','−11,2 °C','18 °C'],['544 W de pérdida','584 W de pérdida','20 W/K'])
    elif n==63:
        d.box(350,103,282,131,arena,6,madera,3)
        d.path('M312 106 L491 28 L670 106 Z',rosa,madera,4)
        d.box(387,137,80,95,blanco,1,madera,3)
        d.arrow(143,182,425,182,frio,8)
        rotulo(d,179,91,'Entran 30 kg de aire',283)
        rotulo(d,179,135,'8 °C',139,frio)
        rotulo(d,549,160,'18 °C',133,calido)
        rotulo(d,549,206,'300 kJ',133)
    elif n==64:
        rotulo(d,360,50,'Dos zonas iguales de 20 m²',579)
        filas(d,[('Zona A',8400,calido),('Zona B',2520,verde)],'W',176)
        rotulo(d,360,237,'Diferencia de potencia absorbida de 5880 W',605)
    elif n==65:
        dividir(d,82,[(1,'Incidente · 1800 kJ',madera)])
        dividir(d,169,[(1260,'Agua · 1260 kJ',frio),(540,'Saldo · 540 kJ',gris)])
        rotulo(d,360,233,'El agua recibe el 70 % de la energía incidente.',610)
    else:
        for i,(titulo,v,u)in enumerate([('Cubierta A','120 kWh','16 kg de material nuevo'),('Cubierta B','150 kWh','11 kg de material nuevo')]):
            x=194+i*331
            d.box(x-154,31,308,161,[cielo,menta][i],13)
            rotulo(d,x,70,titulo,266)
            tarjeta(d,x,112,217,48,v,blanco)
            rotulo(d,x,170,u,278,tinta,20)
        rotulo(d,360,233,'Ambas cumplen el límite de 160 kWh.',540)

titulos = ['Un carbono, tres vecinos y cuatro pares',
 'Seis carbonos unidos en fila',
 'Dos carbonos, tres uniones posibles',
 'Cuatro tramos necesitan cinco posiciones',
 'Ruta A–B–C–E–F',
 'C₄H₈ en dos estructuras',
 'El esqueleto distingue dos C₄H₁₀',
 'Dos posiciones en una cadena de cuatro',
 'El glicerol tiene tres hidroxilos',
 'La posición del oxígeno cambia la familia',
 'Dos entornos para C=O',
 'Los vecinos del oxígeno simple',
 'De eteno a polietileno',
 'Estimar repeticiones de polietileno',
 'Seis piezas en una cadena abierta',
 'Escalas de un tejido de algodón',
 'Dos piezas de 250 cm³',
 'Recuperación de un alargamiento de 5 cm',
 'Cuánto conserva cada tela',
 'Dos hidrólisis en una cadena abierta',
 'Sesenta unidades antes y después',
 'El volumen se reparte y aparecen caras',
 'Dos etiquetas, dos preguntas',
 'La duración limita la conclusión',
 'Supralitoral de Piura en febrero de 2024',
 'Dos bases para contar partículas',
 'Un panel modelo de 5 kg',
 'De la recepción a la fibra apta',
 'MINAM, estimación para 2024',
 'Masa inicial por traslado',
 'Agua a la misma temperatura',
 'Dos escalas, el mismo intervalo',
 'El agua entrega energía al entorno',
 'Las piezas reciben 8000 J cada una',
 'Ocho kelvin en cuatro kilojoules',
 'Un intercambio de 8820 J',
 'Las tres partes llegan a 30 °C',
 'Fusión parcial de 2,5 kg de hielo',
 'Un kilogramo de −10 a 10 °C',
 'El agua no puede fundir todo el hielo',
 'Balance de 15 g que pasan a vapor',
 'Un mismo aire con punto de rocío de 22 °C',
 'Conducción estable en un muro',
 'Dos espesores y dos materiales',
 'Un cambio en los espacios de la capa',
 'La unión de las capas queda a 18 °C',
 'Una ventana pequeña también cuenta',
 'El muro acumula energía durante 15 minutos',
 'Dos porciones de aire de 1,2 kg',
 'Un flujo recibe 21 kJ por kilogramo',
 'La potencia depende del flujo y de ΔT',
 'Un techo opaco de 12 m²',
 'Balance nocturno por metro cuadrado',
 'Tres vías independientes suman 9 W',
 'Una entrada de 900 J',
 'Trabajo de entrada en un fluido',
 'Cada ciclo recibe 1500 J',
 'El balance de un ciclo frigorífico',
 'Los cuerpos intercambian 2000 J',
 'El calor va de 400 K a 300 K',
 'Un límite de 100 W en ambos estados',
 'Heladas de noviembre de 2026',
 'Balance para el aire que entra',
 'Mismo pavimento, distinta exposición',
 'Media hora de captación solar',
 'Dos criterios en 1000 horas']
