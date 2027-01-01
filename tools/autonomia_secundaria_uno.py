"""Estrategias de estudio, registros de progreso y pruebas en el aula."""
from tecnologia_quinto import SVG,blanco,tinta,gris,azul,verde,violeta,cielo,lila,menta,tabla,texto
fondos=(cielo,lila,menta)
colores=('#245385','#61388e','#075c4c')

def muestra(d,partes):
    for i,(rotulo,contenido)in enumerate(partes):
        y=57+75*i
        d.box(34,y-32,652,64,fondos[i],10)
        d.box(42,y-24,164,48,colores[i],9)
        texto(d,124,y+7,rotulo,144,blanco,21)
        d.lines(447,y,contenido,441,58,24,tinta,True,2)

def tarjetas(d,partes):
    for i,(rotulo,contenido)in enumerate(partes[:2]):
        x=194+332*i
        d.box(x-153,24,306,137,fondos[i],13)
        texto(d,x,54,rotulo,281,colores[i],22)
        d.lines(x,105,contenido,275,92,23,tinta,True,3)
        d.arrow(x,160,x,181,gris,3)
    d.box(37,185,646,58,menta,10)
    rotulo,contenido=partes[2]
    texto(d,126,220,rotulo,154,colores[2],22)
    d.lines(440,214,contenido,434,57,23,tinta,True,2)

def secuencia(d,partes):
    for i,(rotulo,contenido)in enumerate(partes):
        x=137+223*i
        d.box(x-96,29,192,206,fondos[i],12)
        d.dot(x,58,20,colores[i])
        texto(d,x,65,i+1,30,blanco,21)
        texto(d,x,110,rotulo,169,colores[i],23)
        d.lines(x,171,contenido,168,109,21,tinta,True,5)
        if i<2:d.arrow(x+99,131,x+124,131,gris,3)

def recta(d):
    paso=lambda valor:360+67*valor
    d.line(70,133,650,133,gris,3)
    for valor in range(-4,5):
        x=paso(valor)
        d.line(x,123,x,143,gris,3)
        texto(d,x,175,str(valor).replace('-','−'),59,tinta,22)
    for inicio,fin,color in [(-2,0,colores[0]),(0,3,colores[2])]:
        x=paso(inicio)
        d.dot(x,133,7,color)
        d.arrow(x,90,paso(fin)-4,90,color,4)
        texto(d,(x+paso(fin))/2,61,f'+{fin-inicio} °C',132,color,21)
    d.dot(paso(3),133,7,colores[2])
    texto(d,paso(-2),222,'Inicio',154,colores[0],20)
    texto(d,paso(3),222,'Llegada',145,colores[2],20)

def murales(d):
    for j in (0,1):
        x=78+332*j
        for i in range(5):
            for k in range(3):
                d.box(x+45*i,62+45*k,43,43,menta if j else '#f0f4fb',1)
        if j==0:
            d.path(f'M{x} 62 h223 v133 h-223 z','none',colores[0],6)
        texto(d,x+111,47,'5 m',112,tinta,20)
        texto(d,x-24,136,'3 m',42,tinta,18)
        texto(d,x+111,227,'Papel · 15 m²'if j else'Cinta · 16 m',267,colores[j*2],22)

def progresion(d):
    for i in range(4):
        x=112+165*i
        texto(d,x,54,f'Figura {i+1}',149,tinta,21)
        for j in range(3+2*i):
            d.box(x-57+39*(j%3),69+39*(j//3),34,34,colores[2] if i and j>=1+2*i else cielo,5)
        texto(d,x,218,f'{3+2*i} piezas',133,tinta,20)
    texto(d,360,243,'En verde se distinguen las dos piezas nuevas',618,colores[2],17)

def turnos(d):
    for j in range(2):
        y=55+j*81
        texto(d,85,y+37,'AB'[j],50,tinta,24)
        for i in range(4):
            x=127+137*i
            usa=(i+j)%2==0
            d.box(x,y,131,64,colores[0]if usa else menta,8)
            texto(d,x+65,y+38,'Catálogo'if usa else'Ficha',115,blanco if usa else colores[2],20)
    for i in range(5):texto(d,124+137*i,42,str(3*i),60,gris,18)
    texto(d,360,233,'Escala en minutos · Cada tramo dura 3 min',613,tinta,20)

def proporcion(d):
    for i,(dia,partes) in enumerate([('Lunes · 6 de 8',18),('Miércoles · 8 de 12',16)]):
        y=30+105*i
        texto(d,360,y+22,f'{dia}   =   {partes} de 24',544,colores[2*i],21)
        for j in range(24):
            d.box(48+26*j,y+38,23,36,colores[2*i] if j<partes else '#e4e9f2',3)

def progreso(d):
    for j in (0,2,4,5):
        y=195-29*j
        texto(d,63,y+6,j,40,tinta,17)
        d.line(88,y,644,y,'#b5ccdb' if j!=4 else '#b85d1c',1.5 if j!=4 else 3)
    texto(d,330,66,'Meta de 4',127,'#91440f',18)
    valores=(2,2,3,4)
    for i in range(1,len(valores)):
        d.line(145+145*(i-1),195-29*valores[i-1],145+145*i,195-29*valores[i],colores[0],4)
    for i,valor in enumerate(valores):
        x=145+145*i
        y=195-29*valor
        d.dot(x,y,17,colores[0])
        texto(d,x,y+7,valor,27,blanco,19)
        texto(d,x,225,f'Ronda {i+1}',127,tinta,19)

def barras(d,numero,datos):
    if numero==20:
        for i in range(2):
            y=72+76*i
            texto(d,123,y+33,f'Ronda {i+1}',153,tinta,20)
            for j in range(8):
                codigo=0 if j<(3,5)[i] else 1 if j<7 else 2
                d.box(224+j*54,y,48,49,colores[codigo],7)
                texto(d,248+j*54,y+32,('S','P','X')[codigo],42,blanco,21)
        texto(d,360,48,'S · Sin pista       P · Con pista       X · Error',591,tinta,22)
    else:
        total=5 if numero==33 else 6
        for i,(nombre,valor,*_)in enumerate(datos[1:]):
            y=41+68*i
            texto(d,166,y+29,nombre,251,tinta,20)
            for j in range(total):
                d.box(310+j*50,y,43,42,colores[i] if j<int(valor)else '#e4eaf4',6)
            texto(d,649,y+28,valor,49,colores[i],22)

def duracion(d,datos):
    colores_tiempo=[colores[0],colores[1],'#9d420e',colores[2],'#49506d']
    x=60
    for i,(nombre,valor)in enumerate(datos[1:]):
        ancho=5*int(valor)
        d.box(x,38,ancho,51,colores_tiempo[i],0)
        texto(d,x+ancho/2,72,valor,ancho-6,blanco,21)
        x+=ancho
        texto(d,107+126*i,130,nombre,120,colores_tiempo[i],19)
        texto(d,107+126*i,165,valor+' s',120,colores_tiempo[i],21)
    texto(d,360,219,'120 segundos en total',524,tinta,24)

def autonomia7(codigo):
    numero=int(codigo)
    partes,titulo,datos=esquemas[numero]
    d=SVG(numero%5)
    d.box(18,12,684,239,blanco,18)
    dibujos={5:progresion,9:turnos,13:murales,15:recta,19:progreso,21:proporcion}
    if numero in dibujos:dibujos[numero](d)
    elif numero in (3,20,33,34):barras(d,numero,datos)
    elif numero==24:duracion(d,datos)
    elif datos:
        alto=min(59,215/len(datos))
        tabla(d,datos,644,38,alto,132-len(datos)*alto/2)
    elif numero in (6,10,28,31):tarjetas(d,partes)
    elif numero in (1,8,16,25,30,36):muestra(d,partes)
    else:secuencia(d,partes)
    d.cap(titulo,tinta)
    return d.out()
esquemas = {1: ([['Producto', 'Postal del bosque'], ['Meta', 'Distinguir elementos'], ['Evidencia', 'Explicar árbol y huaca']],
     'Lo que demuestra una postal de Pómac',
     []),
 2: ([['Sin ayuda', 'Seguir el borde'], ['Con pista', 'Identificar el interior'], ['Por probar', 'Explicar la posición']],
     'Punto de partida para describir dos curvas',
     [['Acción', 'Primer intento', 'Próximo paso'],
      ['Seguir borde', 'Sin ayuda', 'Aprovechar'],
      ['Ubicar interior', 'Con pista', 'Ensayar solo'],
      ['Explicar', 'Sin ensayo', 'Hacer prueba']]),
 3: ([['Previsión', '5 justificadas'], ['Aciertos', '5 elecciones correctas'], ['Evidencia', '3 con fundamento']],
     'Seis preguntas sobre un gráfico',
     [['Registro', 'Cantidad', 'De un total de'], ['Previstas', '5', '6'], ['Correctas', '5', '6'], ['Justificadas', '3', '6']]),
 4: ([['Sé', 'Reconozco la entrada'], ['Dudo', '¿Qué lado es el norte?'], ['Pruebo', 'Uso otro croquis']],
     'Cómo convertir un bloqueo en una pregunta',
     []),
 5: ([['Intentos', 'Se repite la duda'], ['Cambio', 'Marco solo lo nuevo'], ['Control', '7 y 2 forman 9']],
     'Regla de pausa para una serie que crece',
     [['Figura', 'Piezas', 'Aumento'], ['Primera', '3', 'Inicio'], ['Segunda', '5', '2'], ['Tercera', '7', '2'], ['Cuarta', '9', '2']]),
 6: ([['Fotografía', 'Un detalle visible'], ['Texto', 'Un dato con fuente'], ['Pendiente', 'Cambios de población']],
     'Un reto posible con dos fuentes',
     []),
 7: ([['Forma', 'Fotografía ampliada'], ['Origen', 'Ficha de la pieza'], ['Control', 'Mismo código']],
     'Qué recurso responde cada pregunta',
     [['Recurso', 'Dato disponible', 'Para qué sirve'],
      ['Plano', 'Salas', 'Ubicar'],
      ['Imagen', 'Borde', 'Describir'],
      ['Ficha', 'Procedencia', 'Identificar']]),
 8: ([['O · Observo', 'Un asa'], ['L · Leo', 'Fibra de caña'], ['P · Pregunto', '¿Qué piezas usan junco?']],
     'Notas sobre la canasta con tapa de Chincha',
     []),
 9: ([['Consultas', '2 por persona'], ['Acceso', '6 minutos por persona'], ['Total', '12 minutos compartidos']],
     'Cuatro turnos con un solo catálogo',
     [['Minutos', 'Usa catálogo', 'Trabaja en ficha'], ['0 a 3', 'A', 'B'], ['3 a 6', 'B', 'A'], ['6 a 9', 'A', 'B'], ['9 a 12', 'B', 'A']]),
 10: ([['Pantalla', 'Ampliar por zonas'], ['Papel', 'Recorrer la copia'], ['Prueba común', 'Ubicar dos elementos']],
      'Dos rutas para describir una escena',
      []),
 11: ([['Escuchar', 'Código y altura'], ['Ordenar', '9, 12 y 14 cm'], ['Explicar', 'B va antes que C']],
      'Datos accesibles para ordenar las piezas',
      [['Código', 'Altura en cm', 'Posición final'], ['A', '14', 'Tercera'], ['B', '9', 'Primera'], ['C', '12', 'Segunda']]),
 12: ([['Dato', 'Forma semejante'], ['Duda', '¿Coincidía el uso?'], ['Siguiente paso', 'Buscar fichas ampliadas']],
      'De una observación a una nueva consulta',
      []),
 13: ([['Borde', '16 m de cinta'], ['Superficie', '15 m² de papel'], ['Control', '¿Qué se cubre?']],
      'Dos encargos para un mural de 5 m por 3 m',
      [['Encargo', 'Decisión', 'Resultado'], ['Rodear', 'Perímetro', '16 m'], ['Cubrir', 'Área', '15 m²']]),
 14: ([['Observar', '6 a 10 suma 4'], ['Reconstruir', '14 más 4 da 18'], ['Transferir', '5, 8, 11 y 14']],
      'Retiro gradual de una solución modelo',
      []),
 15: ([['Inicio', '−2 °C'], ['Hasta cero', 'Suben 2 grados'], ['Final', 'Suben otros 3 grados']], 'Cinco unidades de subida desde −2 °C', []),
 16: ([['Sin mirar', 'Frutos y árboles'], ['Contraste', 'Faltan las bromelias'], ['Otra prueba', '¿Qué alimentos cita?']],
      'Preguntas para recordar lo que dice la fuente',
      []),
 17: ([['Lunes', 'Preparar preguntas'], ['Miércoles', 'Responder y contrastar'], ['Viernes', 'Revisar qué permanece']],
      'Tres encuentros con el mismo relato',
      [['Día', 'Tiempo', 'Acción central'],
       ['Lunes', '8 minutos', 'Leer y preguntar'],
       ['Miércoles', '8 minutos', 'Recuperar'],
       ['Viernes', '8 minutos', 'Contrastar']]),
 18: ([['Subrayar', '3 minutos y 2 aciertos'], ['Preguntar', '8 minutos y 4 aciertos'], ['Repetir', 'Igualar el tiempo']],
      'Comparación inicial con tiempos desiguales',
      [['Estrategia', 'Minutos', 'Aciertos'], ['Subrayado', '3', '2 de 4'], ['Preguntas', '8', '4 de 4']]),
 19: ([['Control', '2 y 2 al inicio'], ['Ajuste', 'Revisar la escala'], ['Después', '3 y 4 justificadas']],
      'Respuestas justificadas en rondas de cinco',
      [['Ronda', 'Justificadas', 'Meta por ronda'], ['1', '2', '4'], ['2', '2', '4'], ['3', '3', '4'], ['4', '4', '4']]),
 20: ([['Primera', '3 sin pista y 4 con pista'], ['Segunda', '5 sin pista y 2 con pista'], ['Cambio', '2 más sin pista']],
      'Aciertos con y sin pista de procedimiento',
      [['Resultado', 'Ronda 1', 'Ronda 2'], ['Sin pista', '3', '5'], ['Con pista', '4', '2'], ['Incorrectas', '1', '1']]),
 21: ([['Lunes', '6 de 8 equivalen a 18 de 24'], ['Miércoles', '8 de 12 equivalen a 16 de 24'], ['Lectura', 'Mayor proporción el lunes']],
      'La misma escala para dos proporciones',
      [['Práctica', 'Aciertos', 'Equivalencia'], ['Lunes', '6 de 8', '18 de 24'], ['Miércoles', '8 de 12', '16 de 24']]),
 22: ([['Dato correcto', 'Ancho de 3 m'], ['Área', '8 por 3 da 24 m²'], ['Perímetro', 'Dos veces 11 da 22 m']],
      'Del ancho copiado a los dos resultados',
      [['Dato', 'Borrador', 'Revisión'], ['Ancho', '5 m', '3 m'], ['Área', '40 m²', '24 m²'], ['Perímetro', '26 m', '22 m']]),
 23: ([['Logrado', 'Identifica el tema'], ['En proceso', 'Falta una razón'], ['Sin evidencia', 'Falta una pregunta']],
      'Una acción diferente para cada estado',
      [['Criterio', 'Estado', 'Acción'],
       ['Presentar', 'Logrado', 'Conservar'],
       ['Justificar', 'En proceso', 'Dar una razón'],
       ['Responder', 'Sin evidencia', 'Hacer pregunta']]),
 24: ([['Decisión', '20 segundos'], ['Dos ejemplos', '70 segundos'], ['Cierre y pausas', '20 y 10 segundos']],
      'Distribución de dos minutos de exposición',
      [['Parte', 'Segundos'], ['Decisión', '20'], ['Ejemplo 1', '35'], ['Ejemplo 2', '35'], ['Cierre', '20'], ['Pausas', '10']]),
 25: ([['Intención', 'Juntar bordes cortos'], ['Pregunta', '¿Qué bordes eliges?'], ['Revisión', 'Nombrarlos con precisión']],
      'Una consulta útil para revisar instrucciones',
      []),
 26: ([['Problema', 'CIE y CUE se confunden'], ['Ajuste', 'Añadir la clave'], ['Comprobación', 'Ubicar otro cuento']],
      'Seleccionar una mejora para la guía',
      [['Sugerencia', 'Atiende los códigos'],
       ['Otra paleta', 'No los explica'],
       ['Clave breve', 'Sí los explica'],
       ['Reseñas', 'Explican libros']]),
 27: ([['Inicio', '88 segundos'], ['Reemplazo', 'Retirar 20 y añadir 16'], ['Nueva versión', '84 segundos']],
      'Sustituir una repetición por un caso breve',
      [['Cambio', 'Tiempo resultante'], ['Versión inicial', '88 segundos'], ['Sin repetición', '68 segundos'], ['Con el caso', '84 segundos']]),
 28: ([['Al revisar', '¿Qué acción lo muestra?'], ['Al escribir', '¿Qué escena elegí?'], ['Al comprobar', '¿Se entiende el vínculo?']],
      'Una pregunta que vuelve a mi propio texto',
      []),
 29: ([['Nivel 1', 'Identifica la necesidad'], ['Nivel 2', 'Añade una solución'], ['Nivel 3', 'Añade una prueba']],
      'Rúbrica creada para el ejercicio del aula',
      [['Nivel', 'Condición nueva'], ['1', 'Necesidad'], ['2', 'Solución relacionada'], ['3', 'Prueba del resultado']]),
 30: ([['Borrador', 'Ponla al centro'], ['Comentario', '¿La azul o la roja?'], ['Decisión', 'Nombrar la tarjeta roja']],
      'Un cambio que puedo explicar',
      []),
 31: ([['Equipo', 'Ordenar tarjetas de libros'], ['Aporte', 'Definir los criterios'], ['Meta propia', 'Explicar tres elecciones']],
      'Dos resultados en un proyecto de lectura',
      []),
 32: ([['Cara A', 'Orden por tipo de texto'], ['Cara B', 'Orden por duración'], ['Prueba', 'Elegir hasta 10 minutos']],
      'Dos propuestas en una sola hoja',
      [['Versión', 'Agrupación', 'Títulos'], ['Cara A', 'Tipo de texto', 'Los mismos 6'], ['Cara B', 'Duración', 'Los mismos 6']]),
 33: ([['Mínimo', '4 aciertos sin pista'], ['Observado', '3 aciertos sin pista'], ['Decisión', 'Revisar las dificultades']],
      'Regla para cinco consultas al organizador',
      [['Resultado', 'Consultas'], ['Acierto sin pista', '3'], ['Acierto con pista', '1'], ['Destino errado', '1']]),
 34: ([['Inicio', '5 con nombres completos'], ['Predicción', '6 con abreviaturas'], ['Resultado', '3 con abreviaturas']],
      'Aciertos en seis búsquedas de lectura',
      [['Registro', 'Aciertos', 'Consultas'], ['Inicial', '5', '6'], ['Esperado', '6', '6'], ['Observado', '3', '6']]),
 35: ([['Antes', 'Registro inicial'], ['Motivo', 'Dudas sobre categorías'], ['Después', 'Nueva prueba de búsqueda']],
      'Tres evidencias para explicar una decisión',
      []),
 36: ([['Conservo', 'Probar con casos nuevos'], ['Adapto', 'Datos o preferencias'], ['Verifico', 'Explicar qué dato usaría']],
      'Del organizador de libros a las preguntas de ciencia',
      [])}
