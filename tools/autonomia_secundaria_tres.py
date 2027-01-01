"""Planes, comparaciones y tableros de aprendizaje para tercero de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, gris, texto

tonos = ['#20538b', '#724383', '#006358', '#9d4e19', '#46566c', '#8e2945']
fondos = ['#e1efff', '#f4e8fa', '#cbf6e6', '#fff1ce', '#e7edf1', '#ffe0e9']
borde = '#8fa9bb'


def rotulo(d, x, y, ancho, alto, frase, j=0, fondo=False, letra=23):
    d.box(x-ancho/2, y-alto/2, ancho, alto, tonos[j] if fondo else fondos[j], 10)
    d.lines(x, y, frase, ancho-13, alto-4, letra, blanco if fondo else tonos[j], True, 4)


def ruta(d, partes, agenda=False):
    for i, (titulo, detalle) in enumerate(partes):
        x=139+i*221
        d.box(x-96, 33, 192, 195, fondos[i], 14)
        if agenda:
            d.box(x-96, 33, 192, 63, tonos[i], 10)
            for lado in (-1, 1):
                d.box(x+lado*59-7, 23, 14, 26, blanco, 6, tonos[i], 3)
            d.lines(x, 70, titulo, 175, 47, 22, blanco, True, 2)
        else:
            d.dot(x, 50, 22, tonos[i])
            texto(d, x, 58, i+1, 36, blanco, 22)
            d.lines(x, 99, titulo, 173, 52, 23, tonos[i], True, 2)
        d.lines(x, 161 if agenda else 168, detalle, 174, 117 if agenda else 104, 23, tinta, True, 4)
        if i<2:
            d.arrow(x+99, 139, x+122, 139, gris, 3)


def contraste(d, partes):
    for j,(nombre,detalle) in enumerate(partes[:2]):
        x=195+330*j
        d.box(x-156, 21, 312, 143, fondos[j], 14)
        d.lines(x, 50, nombre, 285, 49, 24, tonos[j], True, 2)
        d.line(x-75, 77, x+75, 77, tonos[j], 2)
        d.lines(x, 119, detalle, 282, 76, 23, tinta, True, 3)
        d.line(x, 166, x, 178, gris, 2)
    d.line(195, 178, 525, 178, gris, 2)
    d.line(360, 179, 360, 192, gris, 3)
    rotulo(d, 360, 216, 648, 52, ' · '.join(partes[2]), 2, False, 22)


def comparar(d, partes):
    for i, (nombre, detalle) in enumerate(partes):
        y=53+78*i
        rotulo(d, 145, y, 206, 61, nombre, i, True)
        d.arrow(259, y, 285, y, gris, 3)
        rotulo(d, 486, y, 373, 65, detalle, i)


def bitacora(d, partes):
    d.box(51, 22, 617, 217, '#fffaeb', 10)
    d.line(91, 29, 91, 229, '#cfa47a', 2)
    for i, (nombre, detalle) in enumerate(partes):
        y=61+70*i
        d.dot(57, y, 15, blanco, tonos[i], 3)
        d.line(31, y, 55, y, tonos[i], 7)
        d.lines(184, y, nombre, 169, 61, 23, tonos[i], True, 2)
        d.lines(463, y, detalle, 385, 61, 23, tinta, True, 2)
        if i!=2:
            d.line(102, y+34, 648, y+34, borde, 1.8)


def decision(d, partes, a_la_derecha):
    x=227 if a_la_derecha else 493
    for i, (nombre, detalle) in enumerate(partes[:2]):
        y=74+i*111
        d.box(x-183, y-49, 366, 98, fondos[i], 12)
        d.box(x-183, y-48, 6, 96, tonos[i], 3)
        texto(d, x, y-19, nombre, 313, tonos[i], 21)
        d.lines(x, y+15, detalle, 340, 59, 22, tinta, True, 2)
        d.arrow(416 if a_la_derecha else 306, y, 454 if a_la_derecha else 266, 112+36*i, gris, 3)
    x=568 if a_la_derecha else 152
    d.box(x-108, 28, 216, 204, fondos[2], 15)
    d.lines(x, 68, partes[2][0], 202, 67, 23, tonos[2], True, 2)
    d.line(x-75, 103, x+75, 103, tonos[2], 2)
    d.lines(x, 165, partes[2][1], 191, 109, 22, tinta, True, 4)


def columnas(d, etiquetas, filas, nombres, tope):
    colores=[0,1]
    for j,nombre in enumerate(nombres):
        x=83+j*310
        d.box(x, 23, 17, 17, tonos[colores[j]], 3)
        texto(d, x+141, 39, nombre, 245, tinta, 20)
    for i,nombre in enumerate(etiquetas):
        x=45+629*(i+.5)/len(etiquetas)
        for j,fila in enumerate(filas):
            v=fila[i]
            y=191-111*v/tope
            d.box(x-45+49*j, y, 41, 191-y, tonos[colores[j]], 3)
            texto(d, x-25+49*j, y-7, v, 53, tonos[colores[j]], 22)
        d.lines(x, 217, nombre, 593/len(etiquetas), 41, 20, tinta, True, 2)
    d.line(53, 191, 667, 191, gris, 2)


def tiempo(d, elementos):
    total=sum(v for k,v in elementos)
    texto(d, 360, 53, f'Sesión de {total} minutos', 633, tinta, 25)
    x=41
    for i, (nombre, valor) in enumerate(elementos):
        ancho=638*valor/total
        d.box(x, 72, ancho, 51, tonos[i], 0)
        texto(d, x+ancho/2, 104, valor, ancho-6, blanco, 23)
        x+=ancho
        paso=648/len(elementos)
        x2=36+(i+.5)*paso
        d.box(x2-paso/2+3, 138, paso-6, 92, fondos[i], 7)
        d.lines(x2, 165, nombre, paso-12, 48, 20, tonos[i], True, 2)
        texto(d, x2, 214, f'{valor} min', paso-14, tinta, 21)


def horario(d, n):
    if n==13:
        series=[('Eva',[(0,5,4,'Acuerdo'),(5,19,0,'Dibujo'),(19,25,2,'Prueba')]),
                ('Roy',[(0,5,4,'Acuerdo'),(5,14,1,'Texto'),(14,19,3,'Cotejo'),(19,25,2,'Prueba')])]
        fin=27
        marcas=[0,5,14,19,25,27]
    else:
        series=[('A',[(0,5,0,'Uso'),(5,10,2,'Anotar')]),
                ('B',[(5,10,0,'Uso'),(10,23,2,'Anotar')]),
                ('C',[(10,15,0,'Uso'),(15,16,2,'')])]
        fin=24
        marcas=[0,5,10,15,23,24]
    paso=534/fin
    for v in marcas:
        x=132+paso*v
        d.line(x, 28, x, 181, borde, 1.3)
        texto(d, x, 188 if n==15 and v==24 else 207, v, 27, gris, 17)
    texto(d, 82, 206, 'Minutos', 90, gris, 19)
    for i,(nombre,partes) in enumerate(series):
        y=97+(i-(len(series)-1)/2)*51
        texto(d, 81, y+7, nombre, 79, tinta, 24)
        for desde,hasta,color,rotulo_etapa in partes:
            x=132+paso*desde
            ancho=paso*(hasta-desde)
            d.box(x, y-21, ancho, 42, tonos[color], 1)
            if rotulo_etapa:
                texto(d, x+ancho/2, y+6, rotulo_etapa, ancho-6, blanco, 19)
    texto(d, 360, 235, 'El cierre común es a los 25 min. Hay 2 de margen.' if n==13 else 'Una plantilla por turno. C registra de 15 a 16.', 640, tinta, 20)


def trayecto(d):
    for x,y,nombre in [(101,130,'L'),(225,56,'A'),(226,208,'B')]:
        d.line(x, y, 225, 130, gris, 6)
        d.dot(x, y, 27, tonos[0])
        texto(d, x, y+8, nombre, 50, blanco, 25)
    d.dot(225, 130, 28, tonos[1])
    texto(d, 225, 138, 'C', 50, blanco, 26)
    for j,frase in enumerate(['C → L → C → A → C → B → C', '6 tramos de 2 min', '3 consultas de 3 min']):
        rotulo(d, 488, 60+70*j, 375, 55, frase, j)


def recorrido(d, n):
    nombre,valores,tope,leyenda={
        25:('Fichas al cierre de cada semana',[4,10,15,17],20,'Aumentos de 4, 6, 5 y 2 fichas'),
        28:('Logros por ronda, de cinco posibles',[3,4,3,2,5],5,'Menos de 4 en las rondas 3 y 4. Revisar.'),
        33:('Duración de cada sesión en minutos',[12,14,13,31,15],35,'La cuarta sesión incluyó 18 minutos de espera')
    }[n]
    texto(d, 360, 41, nombre, 641, tinta, 22)
    puntos=[]
    for i,v in enumerate(valores):
        x=109+i*502/(len(valores)-1)
        y=177-v/tope*101
        puntos.append((x,y,v))
        d.line(x, y, x, 181, borde, 1.4)
        texto(d, x, 202, i+1, 72, gris, 18)
    d.line(72, 179, 649, 179, gris, 2)
    for (x0,y0,_),(x,y,_) in zip(puntos,puntos[1:]):
        d.line(x0,y0,x,y,tonos[0],4)
    for i,(x,y,v) in enumerate(puntos):
        color=tonos[3] if n==28 and v<4 or n==33 and i==3 else tonos[0]
        d.dot(x,y,9,color,blanco,2)
        texto(d,x,y-14,v,65,color,21)
    texto(d,360,235,leyenda,648,tonos[2],20)


def matriz(d,filas,anchos):
    alto=217/len(filas)
    for j,fila in enumerate(filas):
        x=35
        for texto_celda,ancho in zip(fila,anchos):
            rotulo(d,x+ancho/2,23+(j+.5)*alto,ancho-5,alto-5,texto_celda,0 if not j else (j-1)%3,not j,22)
            x+=ancho


def marcas(d):
    for i in range(12):
        x=75+(i%6)*114
        y=67+(i//6)*73
        j=0 if i<7 else 2 if i<10 else 4
        d.box(x-34, y-28, 68, 56, tonos[j] if i<10 else fondos[j],10)
        texto(d,x,y+8,i+1,52,blanco if i<10 else gris,23)
    for j,v in enumerate(['7 completos','3 por mejorar','2 restantes']):
        rotulo(d,139+j*221,213,204,43,v,[0,2,4][j])


def intervalo(d):
    d.box(85,77,550,86,fondos[2],13)
    d.line(85,120,635,120,tonos[2],5)
    for i in range(-5,6):
        x=360+i*55
        d.line(x,110,x,130,tonos[2],3)
        if i in [-5,-2,0,3,5]:
            sufijo=' %'
            prefijo='+' if i>0 else '−' if i<0 else ''
            texto(d,x,59 if i in [-5,0,5] else 190,prefijo+str(abs(i))+sufijo,124,tinta,23)
            d.dot(x,120,10,tonos[3] if i in [-2,3] else tonos[0],blanco,2)
    texto(d,360,229,'−2 % y +3 % pertenecen al mismo intervalo',611,tonos[2],21)


def repeticiones(d):
    for i in range(6):
        x=208+80*i
        texto(d,x,49,i+1,64,tinta,24)
        if i+1 in [3,4,5]:
            d.box(x-35,61,70,128,fondos[2],9)
    for j,(titulo,codigos) in enumerate([('A',[1,2,3,4]),('B',[3,4,5]),('C',[4,5,6])]):
        y=81+44*j
        texto(d,116,y+7,titulo,52,tonos[j],22)
        for v in codigos:
            d.dot(208+(v-1)*80,y,16,tonos[j])
    rotulo(d,360,217,622,46,'3 y 5 aparecen dos veces. El 4 aparece tres.',2,False,21)


def tablero(d,n):
    datos={
        49: [('Inicio', 12,0,'12 en sectores'),('Aporte',10,2,'10 y 2'),('Prueba',10,2,'12 en total')],
        53: [('Antes',12,0,'12 en sectores'),('Aporte',7,5,'7 y 5'),('Cierre',7,5,'12 en total')],
        54: [('Inicio',15,0,'15 en sectores'),('Traslado',12,3,'12 y 3'),('Apoyo',12,5,'12 y 5')]
    }[n]
    for j,(titulo,sectores,fondo,detalle) in enumerate(datos):
        x=137+223*j
        d.box(x-99,22,198,210,'#f2f6fc',13)
        texto(d,x,54,titulo,165,tinta,22)
        d.line(x-86,151,x+86,151,borde,2)
        for k in range(sectores):
            d.dot(x-65+(k%5)*32.5,82+(k//5)*27,10,tonos[0])
        for k in range(fondo):
            d.dot(x-65+k*32.5,174,10,tonos[2] if n!=54 or k<3 else tonos[3])
        texto(d,x,216,detalle,178,tinta,22)
    texto(d,360,250,'Arriba, sectores. Abajo, fondo común.' if n!=54 else 'Arriba, sectores. Abajo, fondo. Naranja indica el apoyo.',634,gris,17)


def autonomia9(codigo):
    n=int(codigo)
    titulo,partes,modo=esquemas[n]
    d=SVG(n%5)
    d.box(17,11,686,245,blanco,18)
    if n==2:
        tiempo(d,[('Conversar',3),('Escribir',5),('Ensayar',4)])
    elif n==4:
        columnas(d,['Primera','Segunda','Tercera'],[[7,6,5],[4,5,6]],['Previsión','Aciertos'],8)
    elif n==9:
        marcas(d)
    elif n in (13,15):
        horario(d,n)
    elif n==17:
        trayecto(d)
    elif n==18:
        tiempo(d,[('Fuentes',8),('Título',7),('Datos',12),('Texto',13)])
    elif n==20:
        tiempo(d,[('Verificar',3),('Cotejar',8),('Acordar',7)])
    elif n==23:
        columnas(d,['Azul','Verde'],[[5,4],[2,4]],['Nombres correctos','Relaciones válidas'],6)
    elif n in (25,28,33):
        recorrido(d,n)
    elif n==27:
        columnas(d,['Al escribir','Al releer','Con aviso'],[[1,2,3],[3,2,1]],['Ejercicio 1','Ejercicio 2'],3)
    elif n==29:
        columnas(d,['Semana 1','Semana 2'],[[4,8],[8,4]],['Ejercicios directos','Con datos extra'],8)
    elif n==32:
        tiempo(d,[('Fechas',9),('Ordenar',8),('Explicar',14),('Portada',4),('Control',1)])
    elif n==37:
        matriz(d,[['Sección','Ana','Luis'],['Objetivo','5 min','5 min'],['Recursos','7 min','Sin encargo'],['Cronograma','Sin encargo','6 min']],[249,200,201])
    elif n==39:
        matriz(d,[['Casos','Primero','Después'],['A y B','Guía azul','Guía verde'],['C y D','Guía verde','Guía azul']],[171,239,240])
    elif n==45:
        intervalo(d)
    elif n==46:
        repeticiones(d)
    elif n==47:
        matriz(d,[['Ronda','1','2','3','4'],['Propone','A','B','C','D'],['Revisa','B','C','D','A']],[210,110,110,110,110])
    elif n in (49,53,54):
        tablero(d,n)
    elif n==50:
        tiempo(d,[('Preparar',11),('Probar',8),('Aporte',4),('Ajustar',6),('Repetir',8),('Cierre',5)])
    elif n==51:
        matriz(d,[['Fuente','Alta','Media','Baja','Fondo','Total'],['Acta','3','4','2','4','13'],['Dibujo','3','3','2','4','12']],[148,96,104,96,107,99])
    elif modo in ('ruta','calendario'):
        ruta(d,partes,modo=='calendario')
    elif modo=='comparar':
        comparar(d,partes)
    elif modo=='contraste':
        contraste(d,partes)
    elif modo=='bitacora':
        bitacora(d,partes)
    elif modo in ('decision','pares'):
        decision(d,partes,modo=='decision')
    else:
        raise ValueError(f'Esquema pendiente {n}')
    d.box(23,263,674,62,blanco,18)
    d.lines(360,294,titulo,635,58,26,tinta,True,2)
    return d.out()

esquemas = {1: ('De la pista a la explicación',
     [['Conocido', 'Explica cuatro motivos'], ['Nuevo', 'Relaciona dos de cuatro'], ['Reto', 'Justificar tres en otro relato']],
     'contraste'),
 2: ('Una destreza pasa al papel',
     [['Conversar', 'Dos respuestas en 3 min'], ['Escribir', 'Dos caminos en 5 min'], ['Probar', 'Dos ensayos de 2 min']],
     'ruta'),
 3: ('Dos ensayos con acceso garantizado',
     [['Audio', 'Dos contrastes de tres'], ['Lectura', 'Tres contrastes de tres'], ['En ambos', 'Texto ampliado disponible']],
     'comparar'),
 4: ('Previsión y resultado en ocho problemas',
     [['Primera', 'Previó 7 y logró 4'], ['Segunda', 'Previó 6 y logró 5'], ['Tercera', 'Previó 5 y logró 6']],
     'barras'),
 5: ('Una consulta que permite continuar',
     [['Logro', 'Obtuve 600'], ['Duda', '¿Metros o centímetros?'], ['Prueba', '4 cm representan 8 m']],
     'decision'),
 6: ('Escuchar, probar y justificar',
     [['Comentario', 'No encuentro el inicio'], ['Ensayo', 'Reordenar tres escenas'], ['Control', 'Dos lectores señalan el inicio']],
     'bitacora'),
 7: ('Tres responsabilidades diferentes',
     [['Equipo', 'Dar a conocer la sala'], ['Diana', 'Diseñar el plano'], ['Aprendizaje', 'Justificar dos señales']],
     'pares'),
 8: ('La longitud que permite elegir',
     [['Estuche A', '9 cm, falta 1 cm'], ['Estuche B', '12 cm, sobran 2 cm'], ['Necesidad', 'Guardar una tarjeta de 10 cm']],
     'contraste'),
 9: ('Doce casos para un mínimo del 80 %',
     [['Completos', '7 interpretaciones'], ['Por mejorar', '3 para llegar a 10'], ['Otros', '2 aún pendientes']],
     'marcas'),
 10: ('Tres preguntas para un solo registro',
      [['Inicio', '¿Qué hora compararé?'], ['En la fila', '¿Qué columna estoy leyendo?'], ['Al cerrar', '¿De qué hora habla mi texto?']],
      'bitacora'),
 11: ('Lo que permite afirmar un juego',
      [['Inicio', '5 aciertos de 8'], ['Repetición', '7 aciertos de 8'], ['Pendiente', 'Una prueba con tarjetas nuevas']],
      'decision'),
 12: ('Cómo se unen lectura y composición',
      [['Imagen', 'Contorno observado'], ['Catálogo', 'Saqra, Cusco'], ['Prueba', '¿Qué título aclara el origen?']],
      'ruta'),
 13: ('Del acuerdo a la prueba común',
      [['Acuerdo', '5 min'], ['En paralelo', 'Eva 14 min y Roy 9 min'], ['Revisión', '6 min desde el minuto 19']],
      'paralelo'),
 14: ('Cuatro turnos antes del viernes',
      [['Lun. y mar.', 'Preparar borrador'], ['Miércoles', 'Recibir comentario al cierre'], ['Jueves', 'Revisar y dejar listo']],
      'calendario'),
 15: ('Una plantilla para tres parejas',
      [['A', 'Uso de 0 a 5 y cierre en 10'], ['B', 'Uso de 5 a 10 y cierre en 23'], ['C', 'Uso de 10 a 15 y cierre en 16']],
      'horario'),
 16: ('Dos páginas con cuatro datos',
      [['A', 'Ubicación y fecha'], ['C', 'Método y resultado'], ['Control', 'Ningún dato queda fuera']],
      'decision'),
 17: ('Un museo inventado con tres ramales',
      [['Leyenda', 'C a L y regreso'], ['Piezas', 'C a A y C a B con retorno'], ['Total', '12 min de ruta y 9 de estudio']],
      'trayecto'),
 18: ('Tres sesiones sin fraccionar la tarea',
      [['Sesión 1', '8 min de fuentes y 7 de título'], ['Sesión 2', 'Revisar datos en 12 min'], ['Sesión 3', 'Interpretar en 13 min']],
      'bloques'),
 19: ('Una pregunta válida para otros ríos',
      [['Santa', 'Salida al océano'], ['Ramis', 'Llega al lago Titicaca'], ['Criterio', 'Destino final de las aguas']],
      'pares'),
 20: ('Dieciocho minutos para revisar dos imágenes',
      [['Inicio', '3 min para ubicar fechas'], ['Comparación', '8 min para cotejar sectores'], ['Acuerdo', '7 min para redactar límites']],
      'calendario'),
 21: ('La idea que cambió al conversar',
      [['Antes', 'Solo abejas'], ['En pareja', 'También hay otros insectos'], ['Al aula', '¿Cuántas visitas hizo cada grupo?']],
      'ruta'),
 22: ('Qué pedir y qué reservar',
      [['Ayuda', 'Preguntar por el hecho central'], ['Mi parte', 'Dos títulos y una razón'], ['Control', 'Volver al texto original']],
      'bitacora'),
 23: ('Dos formas de puntuar las mismas rondas',
      [['Azul', '5 nombres y 2 relaciones'], ['Verde', '4 nombres y 4 relaciones'], ['Meta', 'Explicar qué mide el instrumento']],
      'marcas'),
 24: ('Seis tareas con tres estados',
      [['Resueltas', '2 con explicación'], ['Confusión', '2 entre frente y planta'], ['Pendientes', '2 requieren copias claras']],
      'comparar'),
 25: ('Diecisiete fichas al cuarto cierre',
      [['Inicio', '4 en la primera semana'], ['Avance', '6 y 5 en las siguientes'], ['Última', '2 nuevas y 5 para la meta']],
      'linea'),
 26: ('Dos formas de reunir las sesiones',
      [['Lunes', '3 de 4, equivalente a 75 %'], ['Martes', '4 de 8, equivalente a 50 %'], ['Conjunto', '7 de 12, cerca de 58,3 %']],
      'comparar'),
 27: ('Cada error ocupa una sola casilla',
      [['Al escribir', 'Pasa de 1 a 3'], ['Al releer', 'Se mantiene en 2'], ['Con aviso', 'Baja de 3 a 1']],
      'marcas'),
 28: ('Primera pareja de alertas',
      [['Rondas 1 y 2', '3 y 4, se corta la serie'], ['Rondas 3 y 4', '3 y 2, revisar'], ['Ronda 5', '5 logros, seguir observando']],
      'linea'),
 29: ('La dificultad cambió de peso',
      [['Semana 1', '4 directos y 8 con datos extra'], ['Semana 2', '8 directos y 4 con datos extra'], ['Por tipo', '100 % y 50 % en ambas']],
      'barras'),
 30: ('Una carpeta sin atribuciones inventadas',
      [['Lunes', 'Se pide precisar el lugar'], ['Jueves', 'El texto menciona Tumbes'], ['Recuerdo', 'No sustituye el original']],
      'bitacora'),
 31: ('Dos preguntas para elegir una prioridad',
      [['Ejes', '5 errores de 20, un cuarto'], ['Unidades', '3 de 6, la mitad'], ['Decisión', '¿Corregir hoy o practicar?']],
      'comparar'),
 32: ('La portada ayuda a recuperar tiempo',
      [['Antes', '14 min de portada'], ['Cambio', '4 min y 10 liberados'], ['Uso', '9 de control y 1 de margen']],
      'decision'),
 33: ('Cinco duraciones con una espera',
      [['Centro', 'Mediana de 14 min'], ['Promedio', '85 entre 5 da 17 min'], ['Escenario', '28 min más una espera de 18']],
      'linea'),
 34: ('Una pregunta cambia el orden de dos zonas',
      [['Zona A', '2 mil de 10 mil dan el 20 %'], ['Zona B', '3 mil de 30 mil dan el 10 %'], ['Ajuste', 'Usar tasas para comparar proporciones']],
      'pares'),
 35: ('Dos controles al sustituir una herramienta',
      [['Antes', '12, 8 y 15 sumaban 35'], ['Cambio', '15 pasa a 19'], ['Revisión', '8, 12 y 19 suman 39']],
      'contraste'),
 36: ('Lo que una referencia sí respalda',
      [['Fechas', '1999 y 2024'], ['Intervalo', '25 años'], ['Sin respaldo', 'Áreas de 3 y 6 km²']],
      'decision'),
 37: ('Dos lecturas del objetivo y cobertura completa',
      [['Ana', '5 min de objetivo y 7 de recursos'], ['Luis', '5 min de objetivo y 6 de fechas'], ['Reunión', 'Contrastar las dos lecturas']],
      'pares'),
 38: ('Cada imagen junto a su lugar',
      [['Taricaya', 'Allpahuayo Mishana'], ['Puya', 'Calipuy'], ['Oyente', '¿Qué frase enlaza cada pareja?']],
      'ruta'),
 39: ('Dos órdenes para las mismas guías',
      [['Casos A y B', 'Azul y luego verde'], ['Casos C y D', 'Verde y luego azul'], ['Control', 'Acierto y tiempo por intento']],
      'horario'),
 40: ('Dos recomendaciones y un límite',
      [['Disponibles', '50 segundos'], ['Por separado', '65 s, exceden en 15'], ['Integradas', '45 s, quedan 5']],
      'contraste'),
 41: ('Del comentario a una prueba justa',
      [['Registro', 'Buscó a la izquierda'], ['Hipótesis', 'Esperaba otro orden'], ['Prueba', 'Cambiar solo la ubicación']],
      'bitacora'),
 42: ('Una exigencia que no estaba en la consigna',
      [['Planes A y C', 'Prevén alternativas'], ['Plan B', 'Solo nombra la impresora'], ['Aprendizaje', 'Revisar mis tres juicios']],
      'comparar'),
 43: ('Una cronología con dos precisiones',
      [['Nacimiento', '4 de junio de 1925'], ['Vista aérea', 'Hacia 1935'], ['Revisión', '¿En cuál consta el día?']],
      'contraste'),
 44: ('Dos recorridos por los documentos del MEF',
      [['Guía', 'Formulación para 2027'], ['Pulso MEF', 'Ejecución a octubre de 2026'], ['Alerta', 'Asignar y gastar son distintos']],
      'decision'),
 45: ('Una clase que incluye el cero', [['Límite bajo', '−5 %'], ['Interior', '−2 %, 0 % y +3 %'], ['Límite alto', '+5 %']], 'intervalo'),
 46: ('Diez registros de seis tarjetas', [['Lista A', '1, 2, 3 y 4'], ['Lista B', '3, 4 y 5'], ['Lista C', '4, 5 y 6']], 'marcas'),
 47: ('Cuatro rondas con roles que cambian',
      [['Proponen', 'A, B, C y D'], ['Revisan', 'B, C, D y A'], ['Control', 'Dos funciones por persona']],
      'ruta'),
 48: ('Tres obras, tres atribuciones',
      [['Techado de casa', 'Florentino Jiménez Toma'], ['Nacimiento', 'Claudio Jiménez'], ['Feria escolar', 'Boceto ficticio de Pilar']],
      'pares'),
 49: ('El punto de partida de Paula',
      [['Inicio', '3 sectores con 4 fichas'], ['Traslado', '2 pasan al fondo común'], ['Prueba', '10 locales y 2 comunes']],
      'ruta'),
 50: ('Una sesión que permite corregir',
      [['Preparar', '11 min de tablero'], ['Probar', '8, 4, 6 y 8 min'], ['Cerrar', '5 min de reflexión']],
      'bloques'),
 51: ('Un total imposible y una segunda evidencia',
      [['Acta', '3, 4, 2 y 4 suman 13'], ['Dibujo', '3, 3, 2 y 4 suman 12'], ['Verificación', 'Revisar la zona media']],
      'marcas'),
 52: ('Una mejora ahora y una variante después',
      [['Duda', 'Una ficha se anotó dos veces'], ['Ensayo', 'Indicar que sale del sobre'], ['Otra versión', 'Crear fichas cambia la pregunta']],
      'decision'),
 53: ('Tres piezas para una defensa breve',
      [['Inicio', 'Una ficha duplicada'], ['Decisión', 'Aclarar el traslado'], ['Prueba', '7 locales y 5 comunes dan 12']],
      'bitacora'),
 54: ('Una regla que se puede revisar',
      [['Inicio', '15 fichas'], ['Traslado', '12 locales y 3 comunes'], ['Entrada', '2 externas elevan el total a 17']],
      'comparar')}
