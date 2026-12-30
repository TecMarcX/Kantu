"""Modelos originales de proyectos, datos y programación de sexto de primaria."""
from figures import SVG, ink as tinta, white as blanco, blue as azul, mint as verde
from figures import gray as gris, violet as violeta, gold as oro
from tecnologia_quinto import cielo, menta, lila, arena, oscuro, linea, texto, tabla
from tic_cuarto import archivo, bloque
from tic_quinto import hoja, lago


def tarjeta(d, x, y, ancho, titulo, detalle, color=cielo):
    d.box(x, y, ancho, 80, color, 12)
    texto(d, x + ancho/2, y + 31, titulo, ancho-18, oscuro, 23)
    texto(d, x + ancho/2, y + 62, detalle, ancho-18, tinta, 21)


def barra(d, x, y, ancho, titulo, color=azul):
    d.box(x, y, ancho, 43, color, 9)
    texto(d, x+ancho/2, y+29, titulo, ancho-16, blanco, 22)


def reticula(d, x, y, columnas, filas, lado, color=cielo, borde=azul):
    for j in range(filas):
        for i in range(columnas):
            d.box(x+lado*i, y+lado*j, lado-1, lado-1, color, 1, borde, 2)


def programa(d, ordenes):
    alto=min(45, 209/len(ordenes))
    for i,(nombre,tipo,nivel) in enumerate(ordenes):
        y=23+i*(alto+1)
        bloque(d,33+21*nivel,y,nombre,tipo,333-21*nivel,alto)
        if nivel:
            d.line(43,y,43,y+alto-3,'#a34828',7)
            d.line(43,y+alto-4,52,y+alto-4,'#a34828',6)


def tic6(codigo):
    numero=int(codigo)
    d=SVG((numero+2)%5)
    d.box(18,12,684,238,blanco,19)
    if numero==1:
        for i,(nombre,uso) in enumerate([('Navegador','Abrir un recurso'),('Hoja de cálculo','Comparar conteos'),('Presentador','Explicar resultados')]):
            x=142+218*i
            d.dot(x,83,46,(azul,verde,violeta)[i])
            if i==0:
                d.dot(x,83,32,'none',blanco,3)
                d.line(x-29,83,x+29,83,blanco,3)
                d.path(f'M{x} 51 q-29 32 0 64 q29 -32 0 -64 Z','none',blanco,3)
            if i==1:
                for k in range(4):
                    d.line(x-28+k*18,61,x-28+k*18,106,blanco,3)
                    d.line(x-28,61+k*15,x+26,61+k*15,blanco,3)
            if i==2:
                d.box(x-29,59,58,41,blanco,4)
                d.line(x-19,113,x+19,113,blanco,4)
                for k in range(3):d.box(x-20+16*k,84-k*7,9,10+k*7,verde,2)
            tarjeta(d,x-102,145,204,nombre,uso,(cielo,menta,lila)[i])
        d.cap('Una herramienta para cada tarea')
    elif numero==2:
        d.box(37,27,647,208,cielo,13)
        barra(d,49,38,171,'Biblioteca')
        barra(d,229,38,170,'Mapa',gris)
        d.box(49,92,622,130,blanco,9)
        archivo(d,65,104,'Relatos',175,azul)
        texto(d,153,190,'Página abierta',190)
        d.arrow(260,152,387,152,verde,5)
        d.star(592,61,24)
        tarjeta(d,404,115,247,'Marcador','Biblioteca del aula',arena)
        d.cap('Pestañas abiertas y enlace guardado')
    elif numero==3:
        barra(d,39,30,261,'Índice del portafolio')
        for i,(nombre,producto) in enumerate([('Pregunta','¿Qué leemos?'),('Resultados','Gráfico de lecturas'),('Decisión','Propuesta de sexto')]):
            y=79+i*55
            barra(d,39,y,261,nombre,[verde,azul,violeta][i])
            d.arrow(318,y+22,401,y+22,[verde,azul,violeta][i],4)
            archivo(d,417,y-2,producto,256,[verde,azul,violeta][i])
        texto(d,542,58,'Destino del enlace',267)
        d.cap('Tres rutas para volver al trabajo')
    elif numero==4:
        tabla(d,[['Fecha','Contenido','Estado'],['8 de junio','Dibujo inicial','Borrador'],['11 de junio','Texto y dibujo','Revisado'],['13 de junio','Falta el dibujo','En edición']],636,42,52,27)
        d.cap('Historial del afiche de la muestra')
    elif numero==5:
        barra(d,39,26,642,'Vista previa del boletín de sexto',oscuro)
        lago(d,47,83,228,131)
        texto(d,473,108,'15 de agosto',330,violeta,20)
        texto(d,473,147,'Una vuelta por la laguna',376,tinta,25)
        texto(d,473,182,'El mapa explica el recorrido.',386,gris,21)
        barra(d,331,194,280,'Ver el mapa completo',verde)
        d.cap('Revisar el borrador antes de difundirlo')
    elif numero==6:
        for i,(titulo,detalle) in enumerate([('Ventana A','Guion del equipo'),('Ventana B','Gráfico del aula')]):
            x=43+i*329
            d.box(x,29,303,173,blanco,9,[linea,verde][i],4)
            barra(d,x+3,32,297,titulo,[gris,verde][i])
            if i==0:
                for j in range(4):d.line(x+31,96+j*25,x+260-(j%2)*67,96+j*25,linea,7)
            else:
                for j,h in enumerate([46,93,69]):d.box(x+45+77*j,184-h,52,h,(azul,verde,violeta)[j],5)
            texto(d,x+151,232,detalle,290,[gris,verde][i])
        d.cap('Videollamada · se comparte la ventana B')
    elif numero==7:
        tabla(d,[['Diapositiva','Tema','Pase breve'],['1','Pregunta','Sí'],['2','Procedimiento','No'],['3','Hallazgo','Sí'],['4','Conclusión','Sí']],626,47,42,25)
        d.cap('Dos presentaciones con el mismo archivo')
    elif numero==8:
        barra(d,50,31,205,'Recolección')
        barra(d,452,31,221,'Clasificación',verde)
        d.arrow(260,52,444,52,oscuro,4)
        texto(d,173,119,'Después de mover',280,gris,20)
        barra(d,50,144,205,'Recolección')
        barra(d,452,188,221,'Clasificación',verde)
        d.line(260,165,355,165,oscuro,4)
        d.line(355,165,355,209,oscuro,4)
        d.arrow(355,209,444,209,oscuro,4)
        d.cap('El conector sigue unido a las formas')
    elif numero==9:
        for i,(tipo,rotulo) in enumerate([('Voz','Pasamos la isla'),('Subtítulo','Pasamos la isla')]):
            y=47+i*72
            texto(d,108,y+33,tipo,144,gris,23)
            d.box(184,y,480,49,cielo,4)
            barra(d,184+60*(2+i),y+3,240,rotulo,[azul,violeta][i])
        for i in range(9):
            d.line(184+i*60,183,184+i*60,195,tinta,2)
            texto(d,184+i*60,223,i,49,gris,20)
        d.cap('Dos pistas sobre una escala de segundos')
    elif numero==10:
        for i,(nombre,color) in enumerate([('Título',lila),('Bote',arena),('Fondo',cielo)]):
            d.box(47,27+i*72,232,60,color,9)
            texto(d,162,65+i*72,nombre,205)
        d.arrow(313,46,313,214,gris,4)
        lago(d,347,39,317,179)
        barra(d,366,51,189,'De paseo',violeta)
        d.cap('Tres capas · la superior queda delante')
    elif numero==11:
        for i in range(2):
            x=47+336*i
            d.box(x,28,288,163,blanco,7,linea,2)
            lago(d,x+16,45,101,79)
            for j in range(5):
                if i==0 and j<3:continue
                d.line(x+(132 if j<3 else 17),53+j*29,x+265,53+j*29,gris,7)
            texto(d,x+144,225,['Solo debajo','También al costado'][i],299)
        d.cap('Ajuste del texto alrededor de una imagen')
    elif numero==12:
        reticula(d,62,76,6,2,40)
        reticula(d,407,55,4,3,40,menta,verde)
        texto(d,182,210,'A · 6 columnas y 2 filas',305,azul)
        texto(d,493,210,'B · 4 columnas y 3 filas',310,verde)
        d.cap('El simulador conserva 12 cuadrados')
    elif numero==13:
        for i,partes in enumerate((4,8)):
            y=42+i*95
            texto(d,88,y+42,['3 de 4','6 de 8'][i],126)
            for j in range(partes):
                ancho=512/partes
                d.box(157+j*ancho,y,ancho-2,71,(menta if i else cielo) if j<partes*3//4 else blanco,1,(verde if i else azul),2)
        d.cap('Dos particiones de una misma unidad')
    elif numero==14:
        d.line(72,82,648,82,gris,5)
        for i in range(7):
            x=72+i*96
            d.line(x,71,x,93,tinta,3)
            texto(d,x,123,i*2,75,gris,19)
        d.dot(360,82,12,violeta)
        d.arrow(81,48,350,48,violeta,5)
        tarjeta(d,51,147,180,'Rapidez','2 m por segundo',cielo)
        tarjeta(d,269,147,180,'Reloj','3 segundos',lila)
        tarjeta(d,488,147,180,'Escala','Metros',menta)
        d.cap('Carrito virtual desde la marca cero')
    elif numero==15:
        hoja(d,[['Tipo','Cantidad'],['Mapa','3'],['Guía','2'],['Mapas','4']],'Validación · revisar antes de reunir los datos',('A4',),['Lista permitida','Mapa','Guía'])
    elif numero==16:
        hoja(d,[['Taller','Cupos','Ocupados'],['Dibujo','20','15'],['Teatro','10','8']],'Ocupación · dividir los lugares usados entre el total',('B2','C2'),['Para D2','=C2/B2','Porcentaje'])
    elif numero==17:
        hoja(d,[['Día','Libros'],['Lunes','8'],['Martes','13'],['Miércoles','9']],'Préstamos de la sala infantil',('B2','B3','B4'),['Media diaria','=PROMEDIO(B2:B4)'])
    elif numero==18:
        hoja(d,[['Grupo','Votos'],['Teatro','14'],['Dibujo','17'],['Lectura','17']],'Un valor máximo puede aparecer más de una vez',('B2','B3','B4'),['Mayor valor','=MAX(B2:B4)'])
    elif numero==19:
        hoja(d,[['Zona','Cajas','Fichas','Por caja'],['Norte','3','=B2*$D$2','8'],['Centro','5','?',''],['Sur','2','?','']],'Copiar hacia abajo · D2 se mantiene fija',('C2','D2'),ancho=596)
    elif numero==20:
        for j in range(5):
            y=196-j*38
            d.line(388,y,662,y,linea,1)
            texto(d,369,y+7,j*2,35,gris,17)
        for i,(nombre,valor) in enumerate([('Río',6),('Mar',8),('Lago',4)]):
            x=438+87*i
            d.box(x-26,196-valor*19,52,valor*19,[azul,verde,violeta][i],5)
            texto(d,x,224,nombre,83,tinta,18)
        tabla(d,[['Tema','Votos'],['Río','6'],['Mar','8'],['Lago','4']],254,50,47,38)
        d.cap('La tabla y el gráfico comparten el orden')
    elif numero==21:
        hoja(d,[['Día','Visitas'],['Martes','6'],['Miércoles','0'],['Jueves','']],'Cero registrado y una celda sin dato',('B3','B4'),['Jueves','Registro','pendiente'])
    elif numero==22:
        programa(d,[('Al iniciar',0,0),('Repetir 3 veces',3,0),('Dibujar un círculo',1,1),('Dibujar un triángulo',2,1)])
        for i in range(3):
            x=428+93*i
            d.dot(x,105,17,azul)
            d.path(f'M{x+44} 86 l20 38 h-40 Z',violeta)
            d.line(x-20,145,x+62,145,gris,2)
            texto(d,x+21,181,i+1,65)
        d.cap('Un patrón con dos instrucciones por vuelta')
    elif numero==23:
        programa(d,[('Al pulsar Inicio',0,0),('Poner altura en 12',1,0),('Repetir hasta altura = 0',3,0),('Bajar 3 unidades',2,1)])
        for i in range(5):
            y=42+i*44
            texto(d,440,y+6,12-i*3,55,gris)
            d.line(467,y,659,y,linea,2)
            d.dot(548,y,12,azul if i==0 else verde if i==4 else linea)
            if i<4:d.arrow(594,y+7,594,y+36,azul,3)
        d.cap('Cada vuelta acerca la ficha al suelo')
    elif numero==24:
        programa(d,[('Al pulsar Inicio',0,0),('Mostrar la pregunta',1,0),('Esperar 3 segundos',2,0),('Enviar PISTA',3,0)])
        bloque(d,414,116,'Al recibir PISTA',0,250)
        bloque(d,414,162,'Mostrar el mapa',1,250)
        texto(d,535,71,'Segunda escena',279,violeta,23)
        d.arrow(378,184,401,140,verde,4)
        d.cap('Dos escenas enlazadas por un mensaje')
    elif numero==25:
        programa(d,[('Al elegir recorrido',0,0),('Si elijo Río',3,0),('Mostrar el bote',1,1),('Si no',3,0),('Mostrar el sendero',2,1)])
        lago(d,402,28,261,94)
        d.box(402,132,261,103,menta,4)
        d.path('M447 235 Q620 189 524 166 Q502 151 572 132 L551 132 Q474 150 498 169 Q558 195 419 235 Z',oro)
        barra(d,415,67,84,'Río')
        barra(d,543,183,110,'Loma',verde)
        d.cap('Dos opciones para una visita virtual')
    elif numero==26:
        programa(d,[('Al iniciar la visita',0,0),('Poner sellos en 0',1,0)])
        bloque(d,33,139,'Al resolver una pista nueva',0,333)
        bloque(d,33,185,'Sumar 2 a sellos',2,333)
        for i in range(3):
            x=433+i*94
            d.star(x,72,28)
            texto(d,x,129,'Pista '+str(i+1),84,gris,18)
            d.dot(x,185,29,menta)
            texto(d,x,194,['2','4','?'][i],60,verde,28)
        d.cap('Actualizar un contador de sellos')
    elif numero==27:
        programa(d,[('Al recibir una altura',0,0),('Si altura > 10',3,0),('Mostrar «Alcanzó»',1,1),('Si no',3,0),('Mostrar «Falta»',2,1)])
        tabla(d,[['Altura','Se espera'],['9','Falta'],['10','Alcanzó'],['11','Alcanzó']],289,391,46,40)
        d.cap('Revisar el bloque con tres casos de prueba')
    elif numero==28:
        barra(d,39,95,146,'Portada')
        for i,etiqueta in enumerate(('Mirador','Laguna')):
            y=37+i*119
            d.arrow(192,112+i*8,259,y+23,gris,4)
            barra(d,269,y,174,etiqueta,[verde,violeta][i])
            d.arrow(452,y+21,535,111+i*14,gris,4)
        barra(d,546,95,132,'Cierre')
        d.path('M613 146 V226 H110 V164','none',azul,4)
        d.arrow(110,179,110,149,azul,4)
        texto(d,370,218,'Volver a la portada',267,azul,19)
        d.cap('Historieta · dos recorridos y un reinicio')
    else:
        raise ValueError('Esquema de sexto fuera del conjunto')
    return d.out()
