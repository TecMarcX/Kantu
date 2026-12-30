"""Modelos gráficos propios, sin cuentas ni interfaces reales, para 4.º de primaria."""
from figures import SVG,A,B,ink as tinta,blue as azul,gold as oro,gray as gris,green as verde,mint as menta,red as rojo,violet as violeta,white as blanco,orange as naranja

def carpeta(s,x,y,nombre,ancho_caja=170):
    s.box(x,y+11,ancho_caja,63,'#f1af28',9)
    s.box(x+3,y,ancho_caja*.47,27,'#f1af28',6)
    s.box(x,y+20,ancho_caja,57,'#ffdf8c',9)
    s.text(x+ancho_caja/2,y+57,nombre,25,tinta,True,ancho_caja-8)

def archivo(s,x,y,v,ancho_caja=190,c=azul):
    s.box(x,y,ancho_caja,49,blanco,10,c,2.5)
    s.box(x+10,y+10,23,28,c,3)
    for t in (18,24,30):s.line(x+15,y+t,x+28,y+t,blanco,2)
    s.text(x+(ancho_caja+34)/2,y+33,v,22,tinta,True,ancho_caja-48)

def fila_lista(s,n,v,etiqueta,resaltar=False):
    y=70+n*58
    s.box(54,y,610,49,'#ffedb4' if resaltar else blanco,8)
    s.dot(83,y+25,13,menta if resaltar else gris)
    if resaltar:s.path('M76 '+str(y+24)+' l5 6 l9 -11','none',blanco,3)
    s.text(121,y+33,v,24,tinta,True,340,'start')
    s.text(558,y+33,etiqueta,22,menta if resaltar else gris,True,200)

def linea_tiempo(s,partes,inicio=51,ancho=618,y=96):
    total=sum(z[0] for z in partes)
    x=inicio
    for n,(duracion,t) in enumerate(partes):
        ancho_caja=ancho*duracion/total
        s.box(x+1,y,ancho_caja-2,88,A[n%5],11)
        s.text(x+ancho_caja/2,y+35,t,24,blanco,True,ancho_caja-16)
        s.text(x+ancho_caja/2,y+69,str(duracion)+' s',24,blanco)
        x+=ancho_caja
    for n in range(total+1):
        x=inicio+ancho*n/total
        s.line(x,y+92,x,y+104,tinta,3)
        s.text(x,y+130,n,21,tinta)

def onda(s,x,y,r,color):
    for i in range(22):
        t=(3+(i*19)%13)*r
        s.line(x+i*9,y-t,x+i*9,y+t,color,4)

def bloque(s,x,y,titulo,tipo,ancho_caja=296,alto_caja=43):
    c=(menta,azul,violeta,'#a34828','#84521a')[tipo]
    s.box(x,y,ancho_caja,alto_caja,c,7)
    s.box(x+23,y+alto_caja-4,29,9,c,3)
    s.text(x+ancho_caja/2,y+alto_caja*.68,titulo,22,blanco,True,ancho_caja-18)

def programa(s,lineas,x=31):
    for j,z in enumerate(lineas):
        t,c,*sangria=z
        jx=23 if sangria else 0
        separacion=28 if j>=2 and lineas[2][1]==0 else 0
        bloque(s,x+jx,19+j*47+separacion,t,c,296-jx)
    if any(len(z)>2 for z in lineas):
        for j,z in enumerate(lineas):
            if len(z)>2:
                y=19+j*47
                s.line(x+10,y-4,x+10,y+41,'#a34828',10)
                s.line(x+10,y+41,x+18,y+41,'#a34828',8)

def fila(s,y,cantidad,p=None,estrellas=(),marcas=(),x=364,ancho_caja=316):
    a=ancho_caja/cantidad
    for i in range(cantidad):
        u=x+a*i
        s.box(u+2,y,a-4,48, '#ffe19b' if i+1 in marcas else blanco,5,gris,1.5)
        if i+1==p:
            s.dot(u+a/2,y+24,min(16,a/3),menta)
            s.dot(u+a/2+5,y+20,3,blanco)
        elif i+1 in estrellas:s.star(u+a/2,y+24,min(18,a/2-4))
        s.text(u+a/2,y+72,i+1,22,tinta)

def tablero(s,tres_lados=False):
    for j in range(3):
        for i in range(3):
            x=412+67*i;y=18+j*67
            s.box(x,y,64,64,blanco,7)
            if i==0:s.text(390,y+42,j+1,21,gris)
            if j==2:s.text(x+32,243,'ABC'[i],22,tinta)
    puntos=[(444,184),(578,184),(578,117 if not tres_lados else 50)]
    if tres_lados:puntos.append((444,50))
    for a,b in zip(puntos,puntos[1:]):s.arrow(*a,*b,azul,6)
    s.dot(444,184,14,menta);s.dot(*puntos[-1],11,rojo)

def tic4(codigo):
    n=int(codigo);s=SVG((n-1)%5)
    texto,caja,trazo,pie=s.text,s.box,s.line,s.cap
    if n==1:
        carpeta(s,46,88,'Feria')
        for yy,t in [(24,'Relatos'),(145,'Mapas')]:
            carpeta(s,289,yy,t,151)
            trazo(216,130,250,130,gris,4);trazo(250,yy+45,250,130,gris,4);s.arrow(250,yy+45,280,yy+45,gris,4)
            s.arrow(442,yy+44,486,yy+44,gris,4);archivo(s,495,yy+18,'Costa',170,menta if yy<50 else azul)
        pie('Dos archivos Costa en rutas diferentes')
    elif n==2:
        for j,accion in enumerate(['Copiar','Mover']):
            x=22+349*j;caja(x,18,327,224,blanco,15);texto(x+164,55,accion,26,A[j])
            texto(x+84,100,'Origen',21,gris);texto(x+244,100,'Destino',21,gris)
            if not j:archivo(s,x+14,133,'Río',124)
            else:caja(x+14,133,124,49,B[0],6);texto(x+76,165,'Vacío',20)
            s.arrow(x+143,157,x+182,157,gris,4)
            archivo(s,x+190,133,'Río',124,menta)
            texto(x+164,222,('Dos ejemplares','Un ejemplar')[j],23)
        pie('Dónde queda el dibujo tras cada acción')
    elif n==3:
        texto(357,48,'Nombre de archivo · orden ascendente',27)
        for i,(v,t) in enumerate([('01_Carátula','Inicio'),('02_Relato','Desarrollo'),('10_Créditos','Cierre')]): fila_lista(s,i,v,t,i==1)
        pie('La misma cantidad de cifras al inicio')
    elif n==4:
        texto(360,49,'Buscar «río» y elegir Imágenes',27)
        for i,(v,t) in enumerate([('Río al amanecer','Imagen'),('Río al amanecer','Audio'),('Nubes bajas','Imagen')]):fila_lista(s,i,v,t,i==0)
        pie('Dos condiciones, un resultado')
    elif n==5:
        for j in range(2):
            x=30+j*345;caja(x,20,308,178,blanco,10)
            for i in range(1,6):trazo(x+i*50,22,x+i*50,196,'#c1d7e9',2)
            for i in range(1,4):trazo(x+4,20+i*50,x+304,20+i*50,'#c1d7e9',2)
            for i in (0,1,2):
                dx,dy=((13,14),(-8,-17),(9,11))[i] if not j else (0,0)
                s.dot(x+50+100*i+dx,120+dy,19,A[i]);s.dot(x+50+100*i+dx,120+dy,4,blanco)
            texto(x+154,233,('Posición libre','Ajuste a la cuadrícula')[j],23,tinta,True,315)
        pie('Los tres centros quedan en la misma fila')
    elif n==6:
        for j in range(2):
            x=37+j*339
            caja(x,22,307,213,(blanco,tinta)[j],17)
            texto(x+153,59,('Tema claro','Tema oscuro')[j],24,(tinta,blanco)[j])
            caja(x+30,84,247,119,'#d9ebf5',7)
            s.dot(x+221,117,21,oro)
            s.path(f'M{x+30} 203 l74 -52 l39 23 l45 -33 l89 62 Z',menta)
            texto(x+150,125,'Valle',26,tinta)
        pie('Cambia la aplicación, se conserva el dibujo')
    elif n==7:
        texto(360,57,'Guion del video · El río',29)
        linea_tiempo(s,[(2,'Título'),(4,'Recorrido'),(3,'Cierre')])
        pie('Los tiempos se suman en la línea de edición')
    elif n==8:
        texto(360,46,'Relato de 8 segundos',27)
        caja(51,73,618,109,blanco,8)
        caja(205.5,73,386.25,109,'#c7efe3',2)
        trazo(51,126,669,126,gris,2)
        for i in range(42):
            x=211+9*i;z=7+(i*19)%33;trazo(x,126-z,x,126+z,menta,5)
        for i in (2,7):trazo(51+618*i/8,65,51+618*i/8,187,rojo,5)
        for i in range(9):texto(51+618*i/8,213,i,22)
        texto(397,242,'Fragmento elegido',20,tinta)
        pie('Conservar desde el segundo 2 hasta el 7')
    elif n==9:
        for j in range(2):
            y=29+113*j;caja(32,y,656,101,blanco,16)
            texto(147,y+59,['Voz','Lluvia'][j],26)
            onda(s,245,y+50,2 if not j else .67,A[j])
            trazo(489,y+50,658,y+50,gris,6);s.dot([622,530][j],y+50,13,A[j])
        pie('Escucha de prueba · la voz debe entenderse')
    elif n==10:
        for j in range(5):
            x=28+135*j;caja(x,35,121,150,blanco,12)
            y=(148,104,65,104,148)[j];s.dot(x+60,y,24,rojo);s.dot(x+53,y-8,6,blanco)
            trazo(x+16,173,x+105,173,menta,4);texto(x+60,225,'ABCBA'[j],27)
        pie('Tres imágenes forman cinco cuadros')
    elif n==11:
        texto(360,45,'Voz y subtítulos del recorrido',27)
        for j,nombre in enumerate(['Voz','Texto']):
            y=65+82*j;texto(90,y+36,nombre,24)
            for k,(titulo,color) in enumerate([('Río',azul),('Bosque',menta)]):
                caja(155+264*k,y,261,53,color if not j else blanco,8)
                texto(285+264*k,y+36,titulo,25,blanco if not j else color)
        for j in range(3):texto(166+249*j,235,str(j*3)+' s',22,gris)
        trazo(417,63,417,206,violeta,4)
        pie('La voz y el texto cambian en el segundo 3')
    elif n==12:
        texto(355,43,'Orden de aparición al pulsar',27)
        for j,t in enumerate(['Cerro','Río','Puente']):
            x=25+228*j;caja(x,66,210,129,blanco,9)
            s.path(f'M{x+16} 164 l72 -82 l61 82 Z',verde)
            if j>=1:s.path(f'M{x+55} 183 q51 -49 139 -25','none',azul,13)
            if j>=2:
                trazo(x+141,114,x+141,182,'#8e4c30',21)
                for yy in [125,139,153,167]:trazo(x+129,yy,x+153,yy,'#f0bc76',4)
            texto(x+105,230,f'{j+1}. {t}',23)
        pie('Cada elemento se suma al anterior')
    elif n==13:
        for j,(v,detalle) in enumerate([('Proyecto','Todavía editable'),('Video','Voz e imágenes')]):
            x=32+362*j;caja(x,26,292,203,blanco,15)
            texto(x+146,66,v,26,tinta)
            if j==0:
                for k,c in enumerate([azul,violeta,menta]):
                    ancho=[177,84,121][k];caja(x+40,84+30*k,ancho,23,c,4)
                    caja(x+45+ancho,84+30*k,210-ancho,23,B[k],4)
            else:
                s.dot(x+146,127,47,menta)
                s.path(f'M{x+131} 101 v52 l45 -26 Z',blanco)
            texto(x+146,207,detalle,22,gris)
        s.arrow(331,130,383,130,menta,5)
        pie('Exportar y comprobar el video resultante')
    elif n==14:
        programa(s,[('Al tocar la flor',0),('Decir «Hola»',2),('Al tocar el sol',0),('Decir «Buenos días»',2)])
        s.flower(443,108,55)
        for dx,dy in [(0,-65),(0,65),(65,0),(-65,0),(46,46),(-46,46),(46,-46),(-46,-46)]:
            trazo(608+dx*.72,108+dy*.72,608+dx,108+dy,naranja,6)
        s.dot(608,108,38,oro)
        texto(443,220,'Flor',23);texto(608,220,'Sol',23)
        pie('Cada toque inicia una secuencia distinta')
    elif n==15:
        programa(s,[('Al iniciar',0),('Ir a 1',1),('Repetir 3 veces',3),('Avanzar 2',1,1)])
        fila(s,47,7,1)
        fila(s,161,7,7,(),[3,5])
        texto(520,34,'Inicio',21);texto(520,149,'Pasos por parejas',21)
        pie('Pasa por 3 y 5 antes de llegar a 7')
    elif n==16:
        programa(s,[('Al iniciar',0),('Mostrar luna',2),('Esperar 2 s',3),('Mostrar sol',2),('Esperar 3 s',3)])
        linea_tiempo(s,[(2,'Luna'),(3,'Sol')],365,317,75)
        texto(522,48,'Hasta el fin de la espera',21)
        pie('El cambio de imagen ocurre a los 2 s')
    elif n==17:
        programa(s,[('Mirar a la derecha',0),('Avanzar 2',1),('Girar a la izquierda',1),('Avanzar 1',1)])
        tablero(s)
        pie('De A3 a C2 con un cuarto de vuelta')
    elif n==18:
        programa(s,[('Mirar a la derecha',0),('Repetir 3 veces',3),('Avanzar 2',1,1),('Girar a la izquierda',1,1)])
        tablero(s,True)
        pie('Meta · cerrar el cuadrado que empieza en A3')
    elif n==19:
        programa(s,[('¿Hay estrella aquí?',3),('Si hay, decir «Hallé»',2,1),('Si no hay',3),('Decir «Sigo»',2,1)])
        fila(s,50,5,None,[3]);texto(516,34,'Tablero',22)
        texto(517,162,'Probar en 2 y en 3',23)
        texto(517,204,'¿Qué dirá cada vez?',23)
        pie('Una decisión con dos caminos')
    elif n==20:
        programa(s,[('Ir a 1',0),('¿Hay estrella aquí?',3),('Si hay, decir «Hallé»',2,1),('Avanzar 2',1)])
        texto(524,41,'Orden para revisar',22)
        fila(s,63,5,1,[3]);s.arrow(396,176,524,176,azul)
        texto(523,224,'La revisión sucede en 1',21)
        pie('Meta · revisar después de llegar a 3')
    elif n==21:
        programa(s,[('Ir a 1',0),('Repetir 3 veces',3),('Avanzar 1',1,1),('Pintar',2,1)])
        texto(525,52,'Casillas pintadas',23)
        fila(s,84,5,None,(),[2,3,4])
        texto(524,203,'Inicio en 1',22)
        pie('Avanzar y pintar forman una sola pareja')
    elif n==22:
        programa(s,[('Prueba A',0),('Avanzar 2',1),('Prueba B',0),('Avanzar 2',1)])
        fila(s,20,6,1,[4]);fila(s,153,6,2,[4])
        texto(523,130,'Meta fija en 4',22)
        pie('Dos inicios distintos para la misma meta')
    else:
        raise ValueError(f'Simulación digital de cuarto desconocida {codigo}')
    return s.out()
