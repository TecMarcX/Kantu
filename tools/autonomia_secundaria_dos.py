"""Planes, testimonios de avance y comprobaciones para segundo de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, azul, violeta, menta, cielo, lila, arena, rosa, oscuro, madera, texto

fondos=(cielo,lila,menta,arena,rosa)
tintas=('#21558c','#573a8c','#165e4c','#8b4a16','#a03534')


def rotulo(d,x,y,ancho,alto,frase,i=0,tamano=23,invertido=False):
    d.box(x-ancho/2,y-alto/2,ancho,alto,tintas[i]if invertido else fondos[i],10)
    d.lines(x,y,frase,ancho-16,alto-5,tamano,blanco if invertido else tintas[i],True,3)


def pie(d,frase,i=2):
    rotulo(d,360,212,644,55,frase,i,22)


def matriz(d,datos,anchos=None,arriba=23,alto=217):
    columnas=len(datos[0])
    anchos=anchos or [650/columnas]*columnas
    paso=alto/len(datos)
    for j,fila in enumerate(datos):
        x=35
        for k,frase in enumerate(fila):
            color=0 if j==0 else (j-1)%3
            rotulo(d,x+anchos[k]/2,arriba+(j+.5)*paso,anchos[k]-4,paso-4,frase,color,22,j==0)
            x+=anchos[k]


def calendario(d,partes):
    for j,(etiqueta,frase) in enumerate(partes):
        x=140+220*j
        d.box(x-95,41,190,186,blanco,12,tintas[j],2)
        d.box(x-95,41,190,55,tintas[j],11)
        for lado in (-1,1):
            d.box(x+lado*55-8,26,16,28,blanco,7,tintas[j],3)
        texto(d,x,80,etiqueta,161,blanco,25)
        d.lines(x,157,frase,171,114,23,tinta,True,4)
        if j<2:d.arrow(x+99,141,x+121,141,oscuro,3)


def tres(d,partes):
    for j,(etiqueta,frase) in enumerate(partes):
        x=138+j*222
        d.box(x-96,31,192,202,fondos[j],14)
        d.dot(x,62,22,tintas[j])
        texto(d,x,70,j+1,40,blanco)
        texto(d,x,115,etiqueta,176,tintas[j])
        d.lines(x,173,frase,172,98,22,tinta,True,4)
        if j<2:d.arrow(x+99,136,x+122,136,oscuro,3)


def dos(d,partes,bifurcar=False):
    espacios=partes[1:] if bifurcar else partes[:2]
    comun=partes[0] if bifurcar else partes[2]
    y=102 if bifurcar else 25
    for j,(titulo,frase) in enumerate(espacios):
        x=195+j*330
        d.box(x-154,y,308,134,fondos[j],16)
        texto(d,x,y+36,titulo,275,tintas[j],25)
        d.lines(x,y+87,frase,279,83,24,tinta,True,3)
        if bifurcar:d.arrow(x,74,x,99,oscuro,3)
        else:d.arrow(x,158,x,187,oscuro,3)
    rotulo(d,360,49 if bifurcar else 214,652,56,comun[0]+' · '+comun[1],2,22)


def duraciones(d,n,datos):
    nombres={3:['Tarjeta','Ensayo','Escucha','Cotejo'],8:['Comentario','Adelanto','Margen'],18:['Inicio','3 tarjetas','5 más'],48:['Observar','Escribir','Opinión','Ajustar','Probar']}[n]
    total=sum(datos)
    texto(d,360,53,f'Sesión de {total} minutos',620,tinta,27)
    x=46
    for j,v in enumerate(datos):
        ancho=628*v/total
        d.box(x,76,ancho,53,tintas[j],0)
        texto(d,x+ancho/2,111,str(v),ancho-6,blanco,26)
        x+=ancho
    paso=650/len(datos)
    for j,(nombre,v)in enumerate(zip(nombres,datos)):
        x=35+paso*(j+.5)
        d.box(x-paso/2+3,148,paso-6,84,fondos[j],11)
        texto(d,x,181,nombre,paso-22,tintas[j],23)
        texto(d,x,214,f'{v} min',paso-16,tinta,22)


def fichas(d,valores,colores,leyenda):
    paso=min(119,622/len(valores))
    for i,(valor,j)in enumerate(zip(valores,colores)):
        x=360+(i-(len(valores)-1)/2)*paso
        d.box(x-paso*.42,75,paso*.84,70,fondos[j],13,tintas[j],2)
        texto(d,x,121,valor,paso*.7,tintas[j],32)
    pie(d,leyenda)


def segmentos(d,etiquetas,datos,tope,unidad='min'):
    for j,(nombre,valor)in enumerate(zip(etiquetas,datos)):
        y=63+67*j
        texto(d,123,y+8,nombre,165,tinta,23)
        d.box(215,y-19,357,38,fondos[j],4)
        d.box(215,y-19,357*valor/tope,38,tintas[j],4)
        texto(d,628,y+8,f'{valor} {unidad}',100,tintas[j],23)


def marcas(d,n,partes):
    rotulos,tabla,grupos,final={
        2:(['Conclusión','Pista'],['ABDF','BCDF'],'ABCDEF','B, D y F reúnen las dos condiciones'),
        5:(['Segura','Con pista'],['ABC','ACD'],'ABCDE','B sin respaldo y D con un logro inesperado'),
        25:(['Antes','Después'],['ABC','ACDE'],'ABCDEF','Mejoran D y E. Revisar B y atender F.'),
        31:(['Rosa','Pedro'],['ABD','ACD'],'ABCDE','Las decisiones difieren en B y C'),
        39:(['Norte','Sur'],['1234','345'],'12345','Los códigos 3 y 4 aparecen en ambos sectores')
    }[n]
    ancho=459/len(grupos)
    for j,letra in enumerate(grupos):
        x=211+ancho*(j+.5)
        compartida=all(letra in grupo for grupo in tabla)
        if compartida:d.box(x-ancho/2+2,21,ancho-4,156,menta,12)
        texto(d,x,54,letra,ancho-6,tinta,25)
        for i,grupo in enumerate(tabla):
            y=88+58*i
            if letra in grupo:
                d.dot(x,y,18,tintas[i])
                d.path(f'M{x-9} {y}l6 7l12 -14','none',blanco,4)
            else:d.line(x-8,y,x+8,y,tinta,3)
    for i,rot in enumerate(rotulos):
        rotulo(d,119,88+58*i,163,49,rot,i,22)
    pie(d,final)


def rectangulos(d):
    u=36
    for j,(a,b)in enumerate([(6,2),(5,3)]):
        x=198+326*j
        xx=x-a*u/2
        yy=119-b*u/2
        d.box(xx,yy,a*u,b*u,fondos[j],0,tintas[j],3)
        for k in range(1,a):d.line(xx+k*u,yy,xx+k*u,yy+u*b,tintas[j],1.5)
        for k in range(1,b):d.line(xx,yy+k*u,xx+a*u,yy+k*u,tintas[j],1.5)
        texto(d,x,yy-14,f'{a} cm',172,tintas[j])
        texto(d,xx-34,126,f'{b} cm',60,tintas[j],21)
        rotulo(d,x,211,259,52,f'{a*b} cm² de área',j,23)


def autonomia8(codigo):
    n=int(codigo)
    cadena,titulo,partes=datos[n]
    modo,*valores=cadena.split()
    valores=list(map(int,valores))
    d=SVG((n+2)%5)
    d.box(18,12,684,239,blanco,18)
    if modo=='tiempo':
        duraciones(d,n,valores)
    elif modo=='barras':
        maxima,*cantidades=valores
        for j,cantidad in enumerate(cantidades):
            y=65+j*72
            texto(d,126,y+8,partes[j][0],188,tinta,23)
            paso=328/maxima
            for k in range(maxima):
                d.box(233+k*paso,y-23,paso-7,46,tintas[j]if k<cantidad else fondos[j],6)
            texto(d,625,y+8,str(cantidad)+(' de 4'if n==1 else ' guías'),114,tintas[j])
        pie(d,partes[2][0]+' · '+partes[2][1])
    elif modo in ('cruce','confianza','parejas','revisores','codigos'):
        marcas(d,n,partes)
    elif modo=='agenda':
        calendario(d,partes)
    elif modo in ('doble','ruta','pares','saldos','union'):
        dos(d,partes,modo=='doble')
    elif modo in ('flecha','organizador','proceso'):
        tres(d,partes)
    elif modo=='ramas':
        rotulo(d,118,128,154,104,'Lista en 6 min',0)
        rotulo(d,356,67,222,73,'Programa de 14 min',1)
        rotulo(d,356,191,222,73,'Señales de 9 min',2)
        rotulo(d,607,128,162,104,'Revisión de 5 min',3)
        for y in [67,191]:
            d.arrow(196,128,241,y,oscuro,3)
            d.arrow(470,y,523,128,oscuro,3)
        texto(d,356,136,'A la vez',193,tinta,23)
    elif modo=='causa':
        rotulo(d,360,50,503,52,'Revisar la unidad toma 4 minutos',0)
        for j in range(3):
            x=146+214*j
            d.arrow(360+(j-1)*132,78,x,114,oscuro,3)
            d.box(x-88,119,176,72,fondos[j],9)
            for k,v in enumerate((2,4,3)):
                d.box(x-46+33*k,180-v*13,26,v*13,tintas[j],1)
            texto(d,x,225,'Rehacer en 7 min',185,tintas[j],21)
    elif modo=='lote':
        texto(d,360,48,'Dibujo y revisión de cuatro piezas',610,tinta,25)
        for j,(r,k)in enumerate([('D',0),('R',1),('D',0),('D',0),('D',0),('R',1),('R',1),('R',1)]):
            x=80+80*j
            rotulo(d,x,113,54,73,r+str([1,1,2,3,4,2,3,4][j]),k,26)
            if j in [0,1,4]:d.arrow(x+29,113,x+51,113,oscuro,3)
        pie(d,'D = dibujar y R = revisar. Tres cambios de puesto.')
    elif modo=='mediana':
        texto(d,360,54,'Duración de cada reseña en minutos',620,tinta,25)
        fichas(d,[12,14,15,16,18],[0,0,2,1,1],'Mediana de 15 minutos y margen de 3 hasta el mayor')
    elif modo=='intervalo':
        for j,(a,b)in enumerate([(24,31),(32,39)]):
            y=88+j*76
            texto(d,116,y+6,['Base','Con variante'][j],155,tinta,23)
            d.line(224,y,651,y,arena,5)
            x=lambda v:224+(v-20)*21.35
            d.line(x(a),y,x(b),y,tintas[j],14)
            for v in [a,b]:
                d.dot(x(v),y,10,tintas[j])
                texto(d,x(v),y-23,v,57,tintas[j],22)
        d.line(x(35),36,x(35),185,tintas[4],4)
        pie(d,'La línea roja marca el límite de 35 minutos',4)
    elif modo=='tramos':
        texto(d,360,52,'Tiempo usado y tiempo libre en cada tramo',625,tinta,25)
        x=56
        for k,(uso,resto)in enumerate([(8,0),(15,2),(6,1)]):
            d.box(x,82,17*uso,53,tintas[k],3)
            if resto:d.box(x+17*uso,82,17*resto,53,arena,3)
            texto(d,x+17*uso/2,117,f'{uso} min',17*uso-9,blanco)
            texto(d,x+17*(uso+resto)/2,167,partes[k][0],(uso+resto)*17,tinta,21)
            x+=17*(uso+resto)+31
        pie(d,'Sobran 2 minutos y 1 minuto en tramos separados',3)
    elif modo=='saldo':
        matriz(d,[['Día','Inicio','Llegan','Listas','Saldo'],['Lunes','2','4','3','3'],['Martes','3','3','4','2'],['Miércoles','2','3','5','0']],[162,116,124,124,124])
    elif modo=='coinciden':
        for j,(a,b,nombre)in enumerate([(5,30,'Rosa'),(15,35,'Alba'),(15,30,'Ambas')]):
            y=73+j*64
            texto(d,100,y+7,nombre,108,tintas[j],23)
            d.box(90+a*16,y-19,(b-a)*16,38,fondos[j],4)
            texto(d,90+(b+a)*8,y+8,f'{b-a} min',(b-a)*16-9,tintas[j])
        for minuto in [5,15,30,35]:
            x=90+minuto*16
            texto(d,x,43,f'11:{minuto:02}',68,tinta,20)
            d.line(x,52,x,223,oscuro,2)
    elif modo=='rectangulos':
        rectangulos(d)
    elif modo=='saltos':
        for j,v in enumerate([5,8,11,14]):
            x=117+j*162
            texto(d,x,58,'Hilera '+str(j+1),137,tinta)
            d.dot(x,121,37,tintas[j])
            texto(d,x,130,v,56,blanco,27)
            if j<3:
                d.arrow(x+41,126,x+120,126,oscuro,3)
                texto(d,x+80,107,'+3',62,tinta,22)
        pie(d,'Desde 5 se suman tres aumentos de 3 para llegar a 14.')
    elif modo=='inversa':
        rotulo(d,359,63,548,61,'S/ 427,57 − S/ 421,07 = S/ 6,50',0,27)
        d.arrow(360,97,360,150,oscuro,4)
        texto(d,488,132,'Prueba inversa',206,tinta,21)
        rotulo(d,359,194,548,73,'S/ 421,07 + S/ 6,50 = S/ 427,57',2,27)
    elif modo in ('composicion','fracciones'):
        for j,(longitud,aciertos)in enumerate([(8,8),(2,0)]if n==26 else [(8,7),(10,7)]):
            y=69+65*j
            texto(d,116,y+7,partes[j][0],145,tinta,22)
            for k in range(longitud):
                d.box(202+k*38,y-20,32,40,tintas[j]if k<aciertos else fondos[j],4,tintas[j],1)
            texto(d,633,y+8,f'{aciertos} de {longitud}',100,tintas[j],22)
        pie(d,'Cada casilla oscura representa un acierto.')
    elif modo=='serie':
        texto(d,360,51,'Secuencia de cinco intentos',612,tinta,26)
        fichas(d,['Sí','Sí','Error','Sí','Sí'],[0,0,4,2,2],'Después del error hay dos aciertos consecutivos.')
    elif modo=='compensan':
        matriz(d,[['Registro','Inicio','Retiro','Entrada'],['Correcto','30','30 − 8 = 22','22 + 5 = 27'],['Anotado','30','30 − 6 = 24','24 + 3 = 27']],[157,96,195,202])
    elif modo=='celdas':
        matriz(d,[['Planta','3 de mayo','10 de mayo'],['A','Floración','Sin dato'],['B','Sin dato','Fructificación']],[158,246,246])
    elif modo=='rutas':
        texto(d,360,53,'Leyenda de la guía de talleres',573,tinta,26)
        for j,(letra,nombre)in enumerate([('P','Poesía'),('N','Narración')]):
            y=106+j*72
            d.dot(113,y,25,tinta)
            texto(d,113,y+8,letra,43,blanco)
            if not j:d.line(164,y,412,y,tinta,6)
            else:
                for x in range(164,410,42):d.line(x,y,x+25,y,tinta,6)
            texto(d,547,y+8,nombre,218,tinta,26)
    elif modo=='metas':
        matriz(d,[['Opción','Libros','Duración'],['Meta','4 de 5','Hasta 120 s'],['Método A','3 de 5','70 s'],['Método B','4 de 5','110 s']])
    elif modo=='plazo':
        segmentos(d,['Disponible','Reparar','Reorganizar'],valores,28)
    elif modo=='versiones':
        matriz(d,[['Versión','Letra','Orden'],['Inicial','Original','Original'],['Segunda','Grande','Modificado'],['De prueba','Grande','Original']])
    elif modo=='reparto':
        texto(d,360,52,'Cada casilla representa una elección',620,tinta,25)
        for k in range(8):
            j=0 if k<4 else 1 if k<6 else 2
            rotulo(d,80+k*80,105,65,65,str(k+1),[2,3,4][j],26)
        for k,(x,v)in enumerate([(199,'4 con sustento'),(438,'2 sin razón'),(598,'2 con error')]):
            rotulo(d,x,193,[300,148,148][k],77,v,[2,3,4][k],22)
    elif modo=='ganancia':
        matriz(d,[['Usos','Sin índice','Con índice','Saldo'],['4','20 min','24 min','4 min extra'],['6','30 min','30 min','Igual'],['8','40 min','36 min','Ahorra 4 min']],[103,173,172,202])
    elif modo=='rios':
        for j,nombre in enumerate(['Río Manu','Alto Madre de Dios']):
            y=62+128*j
            rotulo(d,179,y,285,73,nombre,j,24)
            d.arrow(327,y,395,126,tintas[j],5)
        d.dot(400,126,10,tintas[2])
        d.arrow(414,126,477,126,tintas[2],5)
        rotulo(d,583,126,193,98,'Río Madre de Dios',2,25)
        texto(d,422,229,'Esquema sin escala',196,tinta,18)
    elif modo=='costos':
        for j,(cantidad,variable)in enumerate([(12,6),(24,12)]):
            y=64+j*73
            texto(d,100,y+7,f'{cantidad} hojas',123,tinta,22)
            for k,(x,unidades)in enumerate([(171,4),(267,variable)]):
                d.box(x,y-24,24*unidades,48,tintas[k],1)
                texto(d,x+12*unidades,y+8,f'S/ {unidades}',24*unidades-8,blanco)
            texto(d,625,y+8,f'S/ {4+variable}',110,tinta)
        pie(d,'La parte inicial de S/ 4 se cobra una sola vez.')
    elif modo=='vista':
        for j,anio in enumerate([1999,2024]):
            x=162+396*j
            rotulo(d,x,81,205,70,str(anio),j,29)
            texto(d,x,149,['Página 4','Página 16'][j],188,tintas[j])
        d.arrow(270,85,452,85,oscuro,4)
        texto(d,359,65,'25 años',164,tinta,24)
        pie(d,'Verificar si se observa el mismo sector en ambas vistas.')
    else:
        raise ValueError(modo)
    d.cap(titulo)
    return d.out()


datos = {1: ('barras 4 4 1',
     'La exigencia que cambia en los planos',
     [['Con escala', '4 aciertos de 4'], ['Al elegirla', '1 acierto de 4'], ['Práctica', 'Elegir y justificar']]),
 2: ('cruce', 'Qué comentarios ya están completos', [['Conclusión', 'A, B, D y F'], ['Pista', 'B, C, D y F'], ['Ambas', 'B, D y F']]),
 3: ('tiempo 3 1 2 2',
     'Una prueba de ocho minutos',
     [['Preparar', 'Tarjeta con preguntas'], ['Ensayar', 'Explicar la ruta'], ['Contrastar', 'Escuchar y revisar']]),
 4: ('ruta',
     'Dos condiciones para ampliar el diseño',
     [['Meta', '2 personas reconocen el motivo'], ['Tiempo', '8 minutos para variar'], ['Resultado', 'Lo reconoció 1 de 2. Ajustar']]),
 5: ('confianza',
     'Cuando la seguridad y la evidencia difieren',
     [['Coinciden', 'A y C tienen respaldo'], ['Revisar', 'B parecía segura'], ['Reconocer', 'D tenía fundamento']]),
 6: ('doble',
     'El límite de la página disponible',
     [['Lo disponible', 'Cuatro instrumentos'], ['Hoy', 'Elegir según la variable'], ['Después', 'Buscar registros de lluvia']]),
 7: ('ramas',
     'Dos equipos después de una lista común',
     [['Primero', 'Confirmar en 6 min'], ['En paralelo', 'Programa 14 y señales 9 min'], ['Cierre', 'Revisar del minuto 20 al 25']]),
 8: ('tiempo 15 15 5',
     'Los 35 minutos de hoy',
     [['Comentario', '15 minutos'], ['Adelanto', '15 minutos de comparación'], ['Margen', '5 minutos']]),
 9: ('causa',
     'Una unidad para tres gráficos',
     [['Dato común', '¿Milímetros o centímetros?'], ['Comprobación', '4 min para revisar la fuente'], ['Riesgo', '3 dibujos de 7 min cada uno']]),
 10: ('agenda',
      'El turno empieza a las 10 h 20',
      [['10 h 07', 'Último inicio para observar'], ['10 h 16', 'Escribir la pregunta'], ['10 h 20', 'Consultar con el boceto']]),
 11: ('lote',
      'Cuatro fanzines y tres cambios de mesa',
      [['Prueba', 'Dibujar y revisar uno'], ['Lote', 'Dibujar los otros tres'], ['Control', 'Revisar las tres piezas']]),
 12: ('saldos',
      '¿Qué cabe y qué aporta?',
      [['Tiempo', '14 minutos disponibles'], ['Espacio', '2 páginas disponibles'], ['Elegir', 'Prueba de 12 min y 2 páginas']]),
 13: ('mediana',
      'Cinco ensayos de redacción comparables',
      [['Orden', '12, 14, 15, 16 y 18 min'], ['Mediana', '15 minutos'], ['Margen', '3 minutos hasta el mayor']]),
 14: ('intervalo',
      'Si varía el tiempo de ajuste',
      [['Trabajo base', 'De 24 a 31 minutos'], ['Con variante', 'De 32 a 39 minutos'], ['Límite', 'Sesión de 35 minutos']]),
 15: ('tramos',
      'El ensayo necesita quince minutos seguidos',
      [['Primer tramo', '8 minutos para tarjetas'],
       ['Segundo tramo', '15 de 17 para el ensayo'],
       ['Tercer tramo', '6 de 7 para anotar cambios']]),
 16: ('saldo',
      'Un saldo que pasa de un día al siguiente',
      [['Lunes', '2 + 4 − 3 = 3'], ['Martes', '3 + 3 − 4 = 2'], ['Miércoles', '2 + 3 − 5 = 0']]),
 17: ('coinciden',
      'Tiempo de Rosa y Alba en la prueba',
      [['Rosa', '11 h 05 a 11 h 30'], ['Alba', '11 h 15 a 11 h 35'], ['En común', '15 minutos de prueba y diálogo']]),
 18: ('tiempo 6 9 15',
      'Cómo repartir treinta minutos de revisión',
      [['Inicio', '6 min para preparar'], ['Primer lote', '3 tarjetas en 9 min'], ['Proyección', '5 más en 15 min']]),
 19: ('rectangulos',
      'Un mismo perímetro con áreas distintas',
      [['6 cm por 2 cm', 'Área de 12 cm²'], ['5 cm por 3 cm', 'Área de 15 cm²'], ['Ambos', 'Perímetro de 16 cm']]),
 20: ('doble',
      'Dos escalas de tiempo en las fuentes',
      [['Pregunta', '¿A qué periodo se refiere?'], ['Cuaderno', 'Mes o trimestre'], ['Atlas', 'Cambio anual hacia 2050']]),
 21: ('saltos',
      'Cuatro hileras tienen tres aumentos',
      [['Inicio', '5 figuras'], ['Cambios', '3 aumentos de 3'], ['Cuarta hilera', '14 figuras']]),
 22: ('union',
      'Una sola pieza vista por ambos lados',
      [['Frente', 'Plumas'], ['Reverso', 'Base de hilo de algodón'], ['Enlace', 'Las plumas se sujetan a la base']]),
 23: ('flecha', 'Leer un enlace de izquierda a derecha', [['Agente', 'Abejas'], ['Acción', 'Recolectan'], ['Objeto', 'Néctar de las flores']]),
 24: ('inversa',
      'Dos formas de comprobar una diferencia',
      [['Mayo', 'S/ 427,57'], ['Junio', 'S/ 421,07'], ['Control', '421,07 + 6,50 = 427,57']]),
 25: ('parejas',
      'Seis decisiones, dos momentos',
      [['Se mantienen', 'A y C correctas, F pendiente'], ['Mejoran', 'D y E'], ['Revisar', 'B cambia a pendiente']]),
 26: ('composicion',
      'El ocho de diez visto por habilidades',
      [['Localizar', '8 de 8'], ['Inferir', '0 de 2'], ['Nueva prueba', '4 de cada tipo']]),
 27: ('serie',
      'Cuatro aciertos, dos grupos separados',
      [['Inicio', '2 aciertos'], ['Interrupción', 'Error en el tercer caso'], ['Serie actual', '2 aciertos seguidos']]),
 28: ('barras 3 2 3',
      'Guías útiles por cada diez minutos',
      [['Método A', '2 guías listas'], ['Método B', '3 guías listas'], ['Repetir', 'Probar con otra tanda']]),
 29: ('compensan',
      'Dos recorridos que terminan en 27',
      [['Inicio', '30 tarjetas'], ['Tras retirar', '22 correctas, 24 anotadas'], ['Al agregar', 'Ambas cuentas dan 27']]),
 30: ('celdas',
      'No confundir dos plantas con dos momentos de A',
      [['3 de mayo', 'A en floración'], ['10 de mayo', 'B en fructificación'], ['Falta', 'Registro de A el 10 de mayo']]),
 31: ('revisores', 'Dos listas con tres marcas cada una', [['Rosa', 'A, B y D'], ['Pedro', 'A, C y D'], ['Dialogar', 'Difieren B y C']]),
 32: ('proceso',
      'De la bienvenida a la orientación',
      [['Propósito', 'Ubicar la biblioteca'], ['Cambio', 'Incluir un croquis de entrada'], ['Prueba', 'Señalar el destino en el plano']]),
 33: ('rutas',
      'Dos rutas distinguibles sin color',
      [['Poesía', 'P y línea continua'], ['Narración', 'N y línea discontinua'], ['Prueba', 'Seguir ambas en una copia']]),
 34: ('agenda',
      'La hora sigue pendiente en la versión B',
      [['Martes', 'Se pide incluir la hora'], ['Miércoles', 'El aviso B añade el día'], ['Jueves', 'Se recibe el comentario']]),
 35: ('pares',
      'Dos lecturas compatibles de una plaza ficticia',
      [['Grupo que corre', 'Podría haber apuro'],
       ['Figura con plano', 'Podría buscar orientación'],
       ['Lugar', 'Una estación no está confirmada']]),
 36: ('metas',
      'Aciertos y tiempo se comprueban juntos',
      [['Meta', '4 de 5 en 120 s o menos'], ['Método A', '3 de 5 en 70 s'], ['Método B', '4 de 5 en 110 s']]),
 37: ('plazo 25 28 21',
      'Solo cuentan aquí los minutos que faltan',
      [['Disponible', '25 minutos'], ['Reparar', '28 con comprobación'], ['Reorganizar', '21 con comprobación']]),
 38: ('versiones',
      'Tres versiones para estudiar una diferencia',
      [['Inicial', 'Letra y orden originales'], ['Conjunta', 'Letra grande y nuevo orden'], ['De prueba', 'Letra grande y orden inicial']]),
 39: ('codigos', 'Aves de papel, datos de práctica', [['Norte', '1, 2, 3 y 4'], ['Sur', '3, 4 y 5'], ['Sin repetir', '5 códigos distintos']]),
 40: ('reparto',
      'Ocho elecciones con distintos niveles de evidencia',
      [['4 correctas', 'Con justificación'], ['2 correctas', 'Falta justificar'], ['2 incorrectas', 'Volver al fragmento']]),
 41: ('fracciones',
      'Los mismos siete aciertos con dos referencias',
      [['Intentadas', '7 de 8 dan 87,5 %'], ['Previstas', '7 de 10 dan 70 %'], ['Pendientes', '2 sin iniciar']]),
 42: ('ganancia',
      'El índice se prepara una vez por semana',
      [['4 consultas', '4 minutos adicionales'], ['6 consultas', 'Igual tiempo total'], ['8 consultas', '4 minutos ahorrados']]),
 43: ('rios',
      'Dos cursos llegan a una confluencia',
      [['Entrada', 'Río Manu'], ['Entrada', 'Alto Madre de Dios'], ['Salida', 'Río Madre de Dios']]),
 44: ('costos',
      'Un solo cobro fijo por pedido',
      [['12 hojas', 'S/ 4 + S/ 6 = S/ 10'], ['24 hojas', 'S/ 4 + S/ 12 = S/ 16'], ['Se duplica', 'Solo el costo de las hojas']]),
 45: ('vista',
      'Lo que se compara en San José de Sisa',
      [['Página 4', 'Setiembre de 1999'], ['Página 16', 'Setiembre de 2024'], ['Verificación', 'Reconocer el mismo sector']]),
 46: ('pares',
      'La relación permanece al cambiar de público',
      [['Alimento', 'Frutos y bromelias'], ['Refugio', 'Árboles'], ['Prueba común', '¿Qué come y dónde se protege?']]),
 47: ('organizador',
      'Una representación según la pregunta',
      [['Qué pasó antes', 'Secuencia temporal'], ['Qué comparten', 'Cuadro comparativo'], ['Cómo llegar', 'Plano del museo']]),
 48: ('tiempo 10 12 6 8 4',
      'Cuarenta minutos para observar y revisar',
      [['Primera versión', '10 min de mirada y 12 de escritura'],
       ['Opinión', '6 minutos para contrastar'],
       ['Revisión', '8 minutos para ajustar y 4 para probar']])}
