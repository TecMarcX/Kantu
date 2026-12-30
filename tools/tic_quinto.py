"""Ejemplos de documentos, edición de imágenes, hojas de cálculo y rutas de quinto."""
from figures import SVG,ink as tinta,gray as gris,white as blanco,blue as azul,mint as verde,red as rojo,violet as violeta,gold as oro
from tecnologia_quinto import cielo,arena,menta,lila,rosa,oscuro,linea,agua,texto,tabla
from tic_cuarto import carpeta,archivo,bloque

def pagina(d,x,y,ancho=125,alto=178,marca=''):
    d.box(x,y,ancho,alto,blanco,6,gris,2)
    for i in range(4):
        d.line(x+13,y+49+i*20,x+ancho-(13 if i%2 else 28),y+49+i*20,linea,7)
    if marca:texto(d,x+ancho/2,y+29,marca,ancho-13,azul,21)

def pantalla(d,x,y,ancho,alto,titulo,detalle):
    d.box(x+ancho/2-16,y+alto,32,23,gris,0)
    d.box(x+ancho/2-53,y+alto+18,106,9,oscuro,4)
    d.box(x,y,ancho,alto,tinta,11)
    d.box(x+8,y+8,ancho-16,alto-16,cielo,6)
    texto(d,x+ancho/2,y+45,titulo,ancho-28,azul,25)
    texto(d,x+ancho/2,y+88,detalle,ancho-28,tinta,23)

def lago(d,x,y,ancho,alto):
    d.box(x,y,ancho,alto,cielo,0)
    d.dot(x+.75*ancho,y+.19*alto,alto*.11,oro)
    d.path(f'M{x} {y+alto*.66} l{ancho*.33} {-alto*.5} l{ancho*.25} {alto*.33} l{ancho*.22} {-alto*.19} l{ancho*.2} {alto*.36}Z',verde)
    d.box(x,y+.65*alto,ancho,.35*alto,agua,0)
    d.path(f'M{x+.34*ancho} {y+.74*alto} h{.32*ancho} l{-.07*ancho} {.13*alto} h{-.18*ancho}Z','#984726')
    d.line(x+.5*ancho,y+.74*alto,x+.5*ancho,y+.4*alto,oscuro,max(2,alto*.015))
    d.path(f'M{x+.51*ancho} {y+.4*alto} l{ancho*.13} {alto*.29} h{-ancho*.13} Z',blanco)
    d.box(x,y,ancho,alto,'none',0,gris,2)

def bandera(d,x,y,giro):
    def ubicar(u,v):
        i,j=[(u,v),(-v,u),(-u,v)][giro]
        return (x+i,y+j)
    d.box(x-74,y-74,148,148,cielo,7)
    d.line(*ubicar(-31,58),*ubicar(-31,-54),oscuro,7)
    d.line(*ubicar(-54,58),*ubicar(-7,58),oscuro,7)
    d.path('M'+' L'.join(f'{a} {b}' for a,b in [ubicar(-27,-53),ubicar(56,-30),ubicar(-27,-7)])+' Z',rojo)
    d.dot(*ubicar(-6,-30),9,blanco)

def hoja(d,filas,pie,resaltar=(),nota=None,ancho=568):
    paso=min(42,209/(len(filas)+1))
    x=360-ancho/2+18
    y=26
    if nota:ancho=399;x=76
    col=ancho/len(filas[0])
    for f,fila in enumerate([list('ABCDE'[:len(filas[0])])]+filas):
        for c,v in enumerate((['' if not f else str(f)]+list(fila))):
            izq=x+(c-1)*col if c else x-46
            sup=y+paso*f
            ancho_celda=(col if c else 46)
            elegida=bool(c and f and 'ABCDE'[c-1]+str(f) in resaltar)
            color=oscuro if not f or not c else arena if elegida else cielo if f==1 else blanco
            d.box(izq+1,sup+1,ancho_celda-2,paso-2,color,2,'#ba582b' if elegida else linea,2 if elegida else 1)
            texto(d,izq+ancho_celda/2,sup+paso/2+7,v,ancho_celda-11,blanco if not f or not c else tinta,22)
    if nota:
        for i,renglon in enumerate(nota):texto(d,584,136+(i-(len(nota)-1)/2)*45,renglon,198,[gris,azul,verde][i],24)
    d.cap(pie)

planos=[
    ['..#..','..#.F','..#..','I....'],
    ['..#.F','..#..','...#.','I#...'],
    ['I...#','##..#','...##','.#..F'],
    ['#..#F','..#..','I...#','..C..'],
    ['I.#.F','.#..#','..C..','##...']
]

def chasqui(d,n):
    plano=planos[n-1]
    for j,fila in enumerate(plano):
        for i,c in enumerate(fila):
            x=96+i*54
            y=62+j*51
            if i==0:texto(d,45,y+8,j+1,29,gris,22)
            if j==0:texto(d,x,31,i+1,35,gris,21)
            d.box(x-25,y-23,50,46,{'I':menta,'F':rosa,'C':arena}.get(c,'#edf4fb'),6,linea,1)
            if c=='#':
                d.path(f'M{x-20} {y+15} l18 -32 l21 32Z',gris)
                d.path(f'M{x-9} {y-4} l7 -13 l9 13 l-8 -3 l-4 4Z',blanco)
            elif c=='F':
                d.box(x-14,y-4,28,21,'#edaf51',1)
                d.box(x-4,y+3,8,14,tinta,1)
                d.path(f'M{x-21} {y} l21 -17 l21 17Z','#b84436')
            elif c=='C':
                d.box(x-17,y-12,34,24,blanco,3,'#975a19',2)
                d.path(f'M{x-16} {y-11} l16 13 l16 -13','none','#975a19',3)
            elif c=='I':
                d.dot(x,y,19,verde);texto(d,x,y+8,'K',31,blanco,23)
    ejemplos=[
        ['Derecha × 4','Arriba × 2'],
        ['Arriba × 1','Derecha × 3','¿En qué paso falla?'],
        ['Derecha × 2','Abajo × 1','Arriba × 1','Abajo × 3','Derecha × 2'],
        ['Derecha × 3','Arriba × 1','Derecha × 1','Arriba × 1'],
        ['A     ↓↓→→↑→↑→','B     ↓↓→→→↑↑→']
    ]
    lista=ejemplos[n-1]
    for i,t in enumerate(lista):
        y=(112 if n==3 else 107)+(i-(len(lista)-1)*.5)*(38 if n==3 else 45)
        if n==2 and i==2:texto(d,524,y+7,t,296,'#9e3d2a',23)
        elif n==5:
            texto(d,389,y+9,t[0],48,azul if not i else verde,26)
            for j,p in enumerate(t[-8:]):
                x=427+j*32
                u,v={'↑':(0,-9),'↓':(0,9),'→':(9,0)}[p]
                d.box(x-15,y-19,30,38,cielo if not i else menta,5)
                d.line(x-u,y-v,x+u,y+v,oscuro,3)
                for s in (-1,1):d.line(x+u,y+v,x+.31*u+s*.58*v,y+.31*v-s*.58*u,oscuro,3)
        else:bloque(d,372,y-(16 if n==3 else 19),t,1 if i%2==0 else 0,297,31 if n==3 else 37)
    texto(d,522,232,'K = inicio    ·    Casa = tambo',318,gris,20)
    d.cap('Ruta '+str(n)+' · '+['Bloques y pasos','Localiza el primer tropiezo','Elimina una ida y vuelta','¿Dónde queda el mensaje?','Compara los dos programas'][n-1])

def tic5(codigo):
    n=int(codigo)
    d=SVG((n-1)%5);d.box(19,12,682,239,blanco,19)
    if n==1:
        carpeta(d,54,38,'Mapa del aula',234)
        archivo(d,54,135,'Plano',234)
        d.box(413,51,227,137,menta,15)
        texto(d,525,87,'Inicio',188,tinta,26)
        archivo(d,435,112,'Plano',181,verde)
        d.arrow(433,139,305,158,verde,6)
        texto(d,170,225,'Original',228);texto(d,525,225,'Acceso directo',246)
        d.cap('Dos entradas al mismo plano')
    elif n==2:
        for j,(etiqueta,valor) in enumerate([('Fuentes','Croquis'),('Cálculos','Conteos'),('Muestra','Informe')]):
            x=54+213*j
            carpeta(d,x,34,etiqueta,187)
            d.arrow(x+94,118,x+94,153,gris,4)
            archivo(d,x,171,valor,187,[azul,verde,violeta][j])
        d.cap('Proyecto del humedal · Carpetas por función')
    elif n==3:
        tabla(d,[['Material','¿Qué aporta?'],['Plano del patio','Lugar del estanque'],['Registro de visita','Seis aves observadas'],['Guía de aves','Rasgos de las garzas']],622,49)
        d.cap('Tres materiales para una explicación')
    elif n==4:
        for i,nombre in enumerate(['Río','Lomas','Bosque']):
            x=42+i*220
            d.box(x,47,198,155,blanco,7,gris,2)
            d.box(x,47,198,43,azul,5)
            texto(d,x+99,76,'Paisajes',179,blanco,22)
            if not i:lago(d,x+51,99,97,62)
            elif i==1:d.path(f'M{x+40} 159 q60 -114 120 0Z',verde)
            else:
                for a in [72,100,128]:d.box(x+a-4,129,8,31,oscuro,2);d.dot(x+a,126,20,verde)
            texto(d,x+99,191,nombre,177,tinta,22)
        d.cap('Una franja de patrón, tres contenidos')
    elif n==5:
        pantalla(d,46,47,292,121,'La laguna','Tres garzas')
        pantalla(d,385,47,289,121,'Notas','Preguntar dónde están')
        texto(d,191,227,'Público',240);texto(d,530,227,'Expositora',258)
        d.cap('Dos vistas en un ensayo simulado')
    elif n==6:
        pagina(d,47,35,153,188,'El lago');texto(d,123,210,'Fauna',120,rojo,23)
        d.arrow(229,133,304,133,verde)
        pagina(d,337,35,153,188,'El lago');pagina(d,517,35,153,188,'Fauna')
        d.cap('El subtítulo pasa a la página siguiente')
    elif n==7:
        lago(d,42,40,252,168)
        d.box(84,40,168,168,'none',0,rojo,5)
        lago(d,417,40,252,168)
        d.box(414,37,45,174,blanco,0)
        d.box(627,37,44,174,blanco,0)
        d.box(459,40,168,168,'none',0,gris,2)
        d.arrow(320,124,407,124,verde,5)
        texto(d,166,236,'Marco de recorte',243);texto(d,543,236,'Resultado',197)
        d.cap('Recortar conserva solo el área elegida')
    elif n==8:
        lago(d,61,31,252,168);lago(d,486,73,126,84)
        d.arrow(348,114,450,114,verde,5)
        texto(d,187,234,'600 × 400 píxeles',262)
        texto(d,547,234,'300 × 200 píxeles',270)
        d.cap('Escalar ambas medidas a la mitad')
    elif n==9:
        for i,v in enumerate(['Inicial','Giro a la derecha','Reflejo horizontal']):
            x=138+222*i
            bandera(d,x,110,i)
            texto(d,x,228,v,205)
        d.cap('Sigue la punta de la bandera y su base')
    elif n==10:
        lago(d,73,36,160,160)
        d.arrow(269,116,364,116,verde,5)
        d.box(404,36,240,160,lila,0,violeta,2)
        lago(d,404,36,160,160)
        texto(d,604,122,'Nota',70)
        texto(d,153,232,'200 × 200',212);texto(d,524,232,'300 × 200',250)
        d.cap('Más lienzo a la derecha, mismo dibujo')
    elif n==11:
        for i,(x,y) in enumerate([(49,43),(130,75),(251,26),(400,54),(495,54),(590,54)]):
            d.box(x,y,70,103,[cielo,menta,arena][i%3],7,gris,2)
            d.flower(x+35,y+50,27)
        d.line(389,50,670,50,azul,3)
        d.arrow(336,110,380,110,verde,5)
        texto(d,184,226,'Antes',243);texto(d,533,226,'Alineadas y distribuidas',300)
        d.cap('Un mismo borde y espacios regulares')
    elif n==12:
        for i,(x,c,fondo) in enumerate([(41,'#a4b4aa','#83988c'),(261,'#efefea','#153729'),(481,'#ffffff','#ffffff')]):
            d.box(x,45,196,142,c,9,linea,2)
            d.path(f'M{x+20} 150 q24 -123 157 -67 q-25 111 -157 67Z',fondo)
            d.line(x+24,151,x+151,96,c,4)
            texto(d,x+98,226,['A','B','C'][i],175)
        d.cap('En C se perdieron los detalles de la hoja')
    elif n==13:
        hoja(d,[['Día','Cuentos','Revistas'],['Lunes','9','5'],['Martes','14','6'],['Miércoles','8','4']],'Ubica el cruce de columna y fila',['B3'])
    elif n==14:
        hoja(d,[['Grupo','Libros'],['A','4'],['B','6'],['C','3'],['D','7'],['Total','?']],'Un rango continuo de cuatro cantidades',['B2','B3','B4','B5'],['Fórmula en B6','=SUMA(B2:B5)'])
    elif n==15:
        hoja(d,[['Turno 1','Turno 2','Total'],['8','2','=A2+B2'],['6','7','?']],'Copiar la fórmula de C2 a C3',['C2','C3'])
    elif n==16:
        hoja(d,[['Bolsas','Por bolsa','Semillas'],['4','3','=A2*B2'],['6','3','=A3*B3']],'El asterisco representa la multiplicación',['C2','C3'])
    elif n==17:
        hoja(d,[['Equipo','Puntos','Mesa'],['Sol','12','A'],['Río','18','B'],['Luna','15','C']],'Ordena por puntaje sin separar cada fila',['A3','B3','C3'])
    elif n==18:
        hoja(d,[['Imagen','Lugar','Aves'],['1','Lago','3'],['2','Plaza','6'],['3','Lago','4'],['4','Parque','5']],'Filtro de lugar · Mostrar solo el lago',['B2','B4'])
    elif n==19:
        for i in range(5):
            y=22+(4-i)*44
            d.box(64,y,209,41,menta if i==1 else cielo,6,linea,1)
            texto(d,121,y+28,'Piso '+str(i+1),110,tinta,22)
            if i==1:
                d.box(179,y+3,56,35,verde,3)
                d.line(207,y+5,207,y+36,blanco,2)
        for i,t in enumerate(['Inicio en el piso 2','Subir 3 pisos','Bajar 1 piso','Abrir puertas']):
            bloque(d,341,33+49*i,t,[0,1,1,2][i],301,42)
        d.cap('Ascensor virtual · Ejecuta de arriba abajo')
    else:chasqui(d,n-19)
    return d.out()
