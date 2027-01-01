"""Lectura de datos y sucesos para quinto de secundaria."""
from math import pi, sin as seno, cos as coseno
from figures import SVG, ink as tinta, mint as verde, blue as azul, violet as violeta
from figures import gray as gris, white as blanco

ocre = '#945314'
claro = '#ecf3fb'
suave = '#d6f4ed'
rejilla = '#cad8e7'
colores = (azul, verde, violeta, ocre, '#a53c5e')


def cifra(valor):
    return str(valor).replace('.', ',').replace('-', '−')


def valores(cadena):
    return [float(numero) for numero in cadena.split(',')]


def serie(cadena):
    return [entrada.split('=') for entrada in cadena.split(';')]


def casilla(d, x, y, ancho, alto, rotulo, color, texto=tinta, tam=22):
    d.box(x-ancho/2, y-alto/2, ancho, alto, color, 7)
    d.text(x, y+tam*0.33, rotulo, tam, texto, True, ancho-12)


def barras(d, filas, tope):
    limite = float(tope) if tope else max(float(n) for _, n in filas)
    alto = 188/len(filas)
    for i, (nombre, dato) in enumerate(filas):
        y = 61+(i+0.5)*alto
        grosor = min(34, 0.7*alto)
        d.text(202, y+7, nombre, 21, tinta, True, 164, 'end')
        d.box(218, y-grosor/2, 367, grosor, claro, 4)
        d.box(218, y-grosor/2, 367*float(dato)/limite, grosor, colores[i%5], 4)
        d.text(600, y+7, cifra(dato), 22, tinta, True, 82, 'start')
    d.line(218, 60, 218, 250, gris, 2)


def contribuciones(d, filas):
    total = sum(float(n) for _, n in filas)
    x = 50
    for i, (_, n) in enumerate(filas):
        ancho = float(n)*620/total
        d.box(x, 76, ancho, 54, colores[i], 0)
        if ancho >= 52:
            d.text(x+ancho/2, 111, cifra(n), 23, blanco, True, ancho-6)
        x += ancho
    columnas = 3 if len(filas) in (3, 5) else 2
    ancho = 630/columnas
    for i, (k, n) in enumerate(filas):
        x = 47+(i%columnas)*ancho
        y = (187 if len(filas)<=3 else 161)+48*(i//columnas)
        d.dot(x+11, y+11, 8, colores[i])
        d.text(x+28, y+18, k+' · '+cifra(n), 20, tinta, True, ancho-41, 'start')


def comparar(d, filas, series):
    for j, nombre in enumerate(series.split(';')):
        x = 167+258*j
        d.box(x, 61, 17, 17, colores[j], 4)
        d.text(x+27, 76, nombre, 19, tinta, True, 202, 'start')
    tope = max(max(valores(n)) for _, n in filas)
    paso = 634/len(filas)
    ancho = min(paso*0.395, 67)
    d.line(41, 214, 679, 214, gris, 2)
    for i, (nombre, par) in enumerate(filas):
        centro = 43+(i+0.5)*paso
        for j, n in enumerate(par.split(',')):
            x = centro + (ancho+6)*(j-0.5)
            alto = 102*float(n)/tope
            if alto:
                d.box(x-ancho/2, 214-alto, ancho, alto, colores[j], 2)
            d.text(x, 207-alto, cifra(n), 18, colores[j], True, ancho+4)
        d.text(centro, 242, nombre, 19, tinta, True, paso-6)


def variaciones(d, filas):
    limite = max(abs(float(n)) for _, n in filas)
    paso = 192/len(filas)
    d.line(380, 57, 380, 251, gris, 2)
    for i, (nombre, n) in enumerate(filas):
        y = 59+(i+0.5)*paso
        v = float(n)
        longitud = 199*abs(v)/limite
        color = verde if v>=0 else violeta
        d.text(95, y+7, nombre, 20, tinta, True, 110)
        if v:
            d.box(380-longitud if v<0 else 380, y-12, longitud, 24, color, 3)
        else:
            d.dot(380, y, 5, color)
        d.text(658, y+7, ('+' if v>0 else '') + cifra(n), 21, color, True, 73)


def filas_ordenadas(d, lista, puestos):
    datos = lista.split(',')
    marcas = set(int(p) for p in puestos.split(','))
    paso = 633/len(datos)
    d.text(360, 85, 'Posición en la lista', 19, gris)
    for i, n in enumerate(datos, 1):
        x = 43.5+(i-0.5)*paso
        elegido = i in marcas
        d.text(x, 122, i, 18, violeta if elegido else gris, True, paso-4)
        casilla(d, x, 169, paso-4, 59, cifra(n), violeta if elegido else claro, blanco if elegido else tinta, 23)
        if elegido:
            d.line(x, 202, x, 220, violeta, 3)
            d.dot(x, 226, 6, violeta)


def tabla(d, filas, columna):
    celdas = [[etiqueta, *contenido.split(',')] for etiqueta, contenido in filas]
    ancho = 642/len(celdas[0])
    alto = 192/len(celdas)
    for i, fila in enumerate(celdas):
        for j, valor in enumerate(fila):
            color = azul if not i else suave if j==columna else claro
            if i == 0 and j == columna:
                color = verde
            casilla(d, 39+(j+0.5)*ancho, 57+(i+0.5)*alto, ancho-4, alto-4,
                    cifra(valor), color, tinta if i else blanco, 20)


def rutas(d, filas):
    for x, nombre in ((121,'Ruta'), (306,'Inicio'), (456,'Condición'), (608,'Aporte')):
        d.text(x, 85, nombre, 18, gris)
    paso = 159/len(filas)
    for i, (ruta, fracciones) in enumerate(filas):
        y = 93+(i+0.5)*paso
        a, b, total = fracciones.split(',')
        casilla(d, 121, y, 175, 42, ruta, claro, tinta, 19)
        d.line(210, y, 248, y, rejilla, 3)
        casilla(d, 306, y, 114, 42, a, azul, blanco)
        d.text(381, y+8, '×', 24, gris)
        casilla(d, 456, y, 111, 42, b, violeta, blanco)
        d.text(531, y+8, '=', 24, gris)
        casilla(d, 608, y, 115, 42, total, verde, blanco)


def interior(d, datos, texto):
    a, b, p = valores(datos)
    d.line(80, 140, 640, 140, rejilla, 13)
    d.line(80, 140, 80+560*p, 140, azul, 13)
    for x, v in [(80, a), (640, b)]:
        d.line(x, 121, x, 159, tinta, 3)
        d.text(x, 188, cifra(int(v)), 22)
    x = 80+560*p
    d.line(x, 107, x, 169, verde, 4)
    d.dot(x, 140, 10, verde, blanco, 3)
    d.text(x, 95, cifra(f'{a+(b-a)*p:g}'), 23, verde)
    d.text(360, 231, texto, 21, tinta)


def histograma(d, limites, alturas, marcas):
    bordes, datos, cortes = map(valores, (limites, alturas, marcas))
    escala = 588/(bordes[-1]-bordes[0])
    for i, (a, b, f) in enumerate(zip(bordes, bordes[1:], datos)):
        x = 65+escala*(a-bordes[0])
        ancho = escala*(b-a)
        alto = 106*f/max(datos)
        d.box(x, 220-alto, ancho, alto, claro if i%2==0 else suave, 0, azul, 1.8)
        corte_central = any(abs(v-(a+b)/2)<(b-a)/4 for v in cortes)
        margen = ancho/5 if corte_central and len(cortes)==1 else 0
        numero = int(f) if f.is_integer() else '≈ '+cifra(f'{f:.2f}')
        d.text(x+ancho/2+margen, 209-alto, cifra(numero), 17, tinta, True, ancho-4)
    for b in bordes:
        d.text(65+escala*(b-bordes[0]), 245, cifra(f'{b:g}'), 17, gris)
    for m in cortes:
        x = 65+escala*(m-bordes[0])
        i = next(j for j,z in enumerate(bordes) if z>m)
        d.line(x, 220-106*datos[i-1]/max(datos), x, 220, violeta, 3)
        d.dot(x, 220, 5, violeta)
        d.text(x, 74, cifra(f'{m:g}'), 19, violeta)


def curva(d, cadena_x, cadena_y, cortes, extra):
    lista_x, lista_y = valores(cadena_x), valores(cadena_y)
    discreta = extra=='enteros'
    xx = lambda v: 86+550*v/lista_x[-1]
    yy = lambda v: 218-139*v/lista_y[-1]
    d.line(86, 68, 86, 218, gris, 2)
    d.line(86, 218, 650, 218, gris, 2)
    for i, (x,y) in enumerate(zip(lista_x, lista_y)):
        d.text(xx(x), 245, cifra(f'{x:g}'), 18, gris)
        if y and (not discreta or i in (1,5)) and not (lista_y==[0,20,60,80,90] and y==60):
            d.text(xx(x)+(20 if i==len(lista_x)-1 else -1), yy(y)-11, cifra(f'{y:g}'), 16, azul)
        if i:
            d.line(xx(lista_x[i-1]),yy(lista_y[i-1]),xx(x),yy(y),azul,3)
        d.dot(xx(x),yy(y),5,azul)
    if extra and not discreta:
        x0, x1 = valores(extra)
        d.elem('line',x1=xx(x0),x2=xx(x1),y1=yy(lista_y[lista_x.index(x0)]),y2=yy(lista_y[lista_x.index(x1)]),stroke=ocre,stroke_width=3,stroke_dasharray='8 6')
    for m in valores(cortes):
        i = next(j for j, x in enumerate(lista_x) if x>=m)
        f = (m-lista_x[i-1])/(lista_x[i]-lista_x[i-1])
        y = round(lista_y[i-1]+f*(lista_y[i]-lista_y[i-1]),3)
        color = violeta
        d.line(xx(m), yy(y), xx(m), 218, color, 2)
        d.line(86, yy(y), xx(m), yy(y), color, 1.6)
        d.dot(xx(m), yy(y), 6, color)
        d.text(77, yy(y)+6, cifra(f'{y:g}'), 16, color, True, 54, 'end')
        if m not in lista_x:
            d.text(xx(m)-6, 213 if y/lista_y[-1]<0.3 else 197, cifra(f'{m:.2f}'.rstrip('0').rstrip('.')), 17, color, True, 73, 'end')


def matriz(d, letras, numeros, casos):
    for i, letra in enumerate(letras.split(',')):
        for j, numero in enumerate(numeros.split(',')):
            valor = letra+numero
            acierto = valor in casos.split(',')
            casilla(d, 186+174*j, 83+47*i, 162, 40, valor,
                    verde if acierto else claro, blanco if acierto else tinta)


def rueda(d, cantidad, fijo, vecinos):
    posiciones = []
    for i in range(int(cantidad)):
        angulo = 2*pi*i/int(cantidad)
        posiciones.append((244+132*seno(angulo),155-79*coseno(angulo)))
    for inicio,fin in zip(posiciones,posiciones[1:]+posiciones[:1]):
        d.line(*inicio,*fin,rejilla,4)
    for i, (x,y) in enumerate(posiciones,1):
        color = azul if str(i)==fijo else verde if str(i) in vecinos.split(',') else claro
        d.dot(x,y,19,color)
        d.text(x,y+7,i,20,tinta if color==claro else blanco)
    for i, (color, etiqueta) in enumerate(((azul,'Puesto fijo'),(verde,'Vecinos'),(rejilla,'Otros lugares'))):
        d.dot(485,100+54*i,9,color)
        d.text(505,107+54*i,etiqueta,19,tinta,True,159,'start')


def datos_cinco(numero):
    tipo, titulo, serie_datos, *resto = esquemas[int(numero)].split('|')
    grafico = SVG((int(numero)-1)%3)
    grafico.box(19, 15, 682, 245, blanco, 18)
    grafico.text(360, 45, titulo, 22, tinta, True, 645)
    if tipo=='B':
        nota, *tope = resto
        barras(grafico, serie(serie_datos), tope[0] if tope else None)
    elif tipo=='C':
        alturas, marcas, nota, *extras = resto
        curva(grafico, serie_datos, alturas, marcas, extras[0] if extras else '')
    else:
        nota = resto.pop()
        if tipo in ('D','M','T','P','R'):
            argumentos = [serie(serie_datos),*resto]
            if tipo=='M':
                argumentos[-1]=int(argumentos[-1])
        else:
            argumentos = [serie_datos,*resto]
        {'D':comparar,'M':tabla,'T':rutas,'P':variaciones,'R':contribuciones,
         'I':interior,'S':filas_ordenadas,'H':histograma,'G':matriz,'O':rueda}[tipo](grafico,*argumentos)
    grafico.box(19, 270, 682, 57, blanco, 18)
    grafico.lines(360,299,nota,646,48,20,tinta,True,2)
    return grafico.out()


esquemas = {
    1: 'B|Encuestas por tipo de entidad, PCM 2025|Ministerios=924;Gob. regional=930;Empresa pública=360;Gob. local=312|Selección de cuatro categorías • Total general 5166',
    2: 'R|Informantes de la encuesta del INEI|Fácil=594;Regular=353;Difícil=28;Fuera del filtro=225|Las tres valoraciones suman 975 de 1200',
    3: 'D|Peso de cada turno en porcentaje|Mañana=75,50;Tarde=25,50|Padrón;Muestra|Seleccionar 60 por turno altera su peso relativo',
    4: 'T|Rutas hacia una persona específica|20 socios=20/100,1/20,1/100;30 socios=30/100,1/30,1/100;50 socios=50/100,1/50,1/100|Pertenecer a un grupo grande no reduce la opción individual',
    5: 'M|Tres ciclos consecutivos del padrón|Fila=Textil,Cerámica,Madera;Ciclo 1=1,2,3;Ciclo 2=4,5,6;Ciclo 3=7,8,9|2|El arranque 2 visita siempre la columna central',
    6: 'B|Apoyo observado entre cien personas por versión|Con adjetivo=68;Sin adjetivo=52|Diferencia de 16 puntos porcentuales|100',
    7: 'R|Estado de la consulta de 240 integrantes|Apoyo=113;Pendiente=36;En contra=91|Bastan 8 de los 36 pendientes para superar 120',
    8: 'P|Cambio de tiempo en cada ruta, en minutos|A=18;B=-3;C=-1;D=-5|Un aumento basta para cambiar el signo del promedio',
    9: 'S|Esperas ordenadas de menor a mayor|9,11,12,14,16,19,21,24,26,28,30,35|4,8|Lugares 4 y 8 • Los valores están en minutos',
    10: 'S|Longitudes en centímetros|6,8,9,12,13,17,18,20,21,24,28,31,40|3,6,8,11|Cortes de quintil a los 9, 17, 20 y 28 cm',
    11: 'R|Puntajes alrededor del cuarto corte|Menos de 18=9;Igual a 18=4;Más de 18=2|El lugar 12 pertenece al bloque empatado',
    12: 'B|Cantidad de pedidos acumulados|Hasta 1 paquete=5;Hasta 2=15;Hasta 3=23;Hasta 4=30|Los rangos 18 y 20 se alcanzan al incluir tres paquetes|30',
    13: 'I|Del tercer al cuarto tiempo|9,14,0.8|9 + 0,8 × 5 = 13 min|El tramo señalado es el 80 % del salto de cinco minutos',
    14: 'M|Dos extremos de la tabla de frecuencias|Préstamos=4,7,10;Mínimo x=12,8,10;Máximo x=18,8,4|2|Ambas filas suman 30 y ubican el dato 20 en siete préstamos',
    15: 'R|Peso de cada tiempo en la muestra|10 min=2;14 min=4;18 min=9;25 min=7;40 min=8|Los puestos 10 y 20 corresponden a tiempos distintos',
    16: 'B|Piezas producidas por cada tercio de jornadas|Inferior=9;Central=21;Superior=60|Cada barra corresponde a tres jornadas • Total de 90 piezas',
    17: 'S|Puntajes ordenados de menor a mayor|20,23,26,29,30,32,36,37,39,41|8|El octavo puntaje procede del tercer tiempo más corto',
    18: 'S|Horas de los diez envíos en orden|4,6,7,9,11,14,15,16,18,20|2|El segundo dato de la lista reunida fija el primer quintil',
    19: 'H|Entregas por intervalo de minutos|0,10,20,30,40|12,20,18,10|14|El tercil estimado cae en la segunda clase',
    20: 'H|Densidad de tiras por centímetro|0,10,25,40|1,2,0.6666667|15,20|Área central = 15 × 2 = 30 tiras',
    21: 'H|Recorridos por kilómetro de amplitud|0,2,4,10,14|5,10,3.3333333,2.5|3,7|Igual área central • Los dos cortes están a mitad de clase',
    22: 'C|Atenciones acumuladas por límite en minutos|0,5,10,15,20,25|0,8,16,16,28,40|10,18.3333|Primer cruce de 16 atenciones a los 10 minutos',
    23: 'I|Reconstruir el tramo de 4 a 8 km|4,8,0.75|Se recorren 3/4 de la clase al llegar a 7 km|18 casos en ese tramo corresponden a 24 en toda la clase',
    24: 'D|Turnos según intervalo de espera en minutos|0 a menos de 10=24,12;10 a menos de 20=6,34;20 a menos de 30=10,14|Oficina A;Oficina B|Suma las dos barras de cada franja antes de localizar el 40 %',
    25: 'R|Tiempo de traslado de 45 registros|Menos de 10=8;De 10 a <20=12;De 20 a <30=13;30 o más=12|La clase abierta incluye el puesto 36 y deja fuera al 30',
    26: 'C|Registros acumulados por minuto de permanencia|0,10,20,30|0,24,64,80|16|A los 16 minutos se estiman 48 de 80 registros',
    27: 'C|Acumulados antes y después de unir clases|0,10,20,30|0,10,40,50|10|La línea discontinua une los extremos del tramo de 0 a 20 kg|0,20',
    28: 'C|Recorridos acumulados por límite en minutos|0,10,20,30,40|0,20,60,80,90|9,26|Entre 9 y 26 minutos se estiman 54 recorridos',
    29: 'P|Aportes de cada clase a la suma de diferencias|95 mm=-10;100 mm=0;105 mm=30|Total de 20 mm entre 20 piezas • Desplazamiento medio de 1 mm',
    30: 'B|Paquetes por marca de clase|8 g=3;12 g=18;16 g=3|Las seis observaciones extremas aportan toda la dispersión',
    31: 'B|Suma de cuadrados respecto a 50 cm|Lote A=100;Lote B=1200|1300 cm² repartidos entre 100 observaciones',
    32: 'R|Componentes de la varianza global en min²|Dentro de rutas=9;Entre rutas=16|Varianza de 25 min² • Desviación de 5 minutos',
    33: 'B|Varianza según el propósito, en s²|Descripción=4;Corrección=5|La suma de cuadrados es 20 s² en ambas cuentas',
    34: 'M|Cambio de escala de una serie de lecturas|Medida=Media,Desviación,Varianza;Original=40,6,36;Corregida=56,9,81|2|La distancia al centro cambia por el factor 1,5',
    35: 'S|Medidas originales y marcas que las representan|6,7,8,12,13,14|2,5|7 y 13 cm son las marcas y también los promedios locales',
    36: 'M|Comparación de dos ubicaciones posibles|Lugar=km 2,km 4;Suma en km=16,20;Suma en km²=150,130|1|Cada criterio elige una ubicación diferente',
    37: 'D|Frecuencia de piezas por longitud|8 cm=0,1;9 cm=4,0;10 cm=0,6;11 cm=4,0;12 cm=0,1|Lote A;Lote B|Ambos lotes tienen ocho piezas y centro en diez',
    38: 'B|Suma de cuadrados requerida, en min²|Disponible=540;Para 15 casos=540;Para 16 casos=576|Cada tiempo extremo exige por lo menos 36 min²',
    39: 'D|Asistencia a educación inicial por quintil, en %|I=80.5,77.8;II=80.9,77.6;III=82.9,79.8;IV=83,89.6;V=83.7,87.7|2024;2025|INEI • Cuadro 2.2 • Eje desde cero',
    40: 'D|Tasas de asistencia de 12 a 16 años, en %|2019=76.6,91.2;2024=82.8,88.9;2025=85.3,88.5|Quintil I;Quintil V|INEI • Cuadro 2.5 • Tres años seleccionados',
    41: 'P|Brecha hombres menos mujeres por quintil, 2025|I=-10.5;II=0.5;III=4.6;IV=7.1;V=6.4|INEI • Cuadro 6.26 • Puntos porcentuales',
    42: 'M|Dos registros para el mismo año|Procedencia=I (%),V (%),Brecha;Texto p. 44=15.4,52.0,36.6;Cuadro p. 45=15.6,52.3,36.7|3|La brecha se expresa en puntos porcentuales',
    43: 'B|Turbiedad del Rímac en setiembre de 2026, en UNT|Mínimo=20;Promedio=36.6;Umbral=60;Máximo=70.7|INEI • El umbral es una referencia propuesta para el ejercicio',
    44: 'B|Precipitación registrada en noviembre de 2026, en mm|Ilave=72.9;Crucero=49.4;Chuquibambilla=206.3;Isla Suana=48.8|INEI y Senamhi • Cuatro estaciones • Datos preliminares',
    45: 'S|Días con helada en las quince estaciones|1,2,6,7,9,11,16,17,18,19,21,22,23,23,24|3,6,9,12|INEI y Senamhi • Noviembre de 2026 • Orden ascendente',
    46: 'D|Errores absolutos de caudal en m³/s|Chancay-Huaral=0.54,0.98;Rímac=3.67,1.02;Chillón=0.80,0.31;Mala=5.33,6.63|Histórico;Noviembre 2025|INEI y Senamhi • Comparación con noviembre de 2026',
    47: 'G|Doce pares equiprobables|A,B,C,D|1,2,3|A1,B2,C3|Tres pares destacados llevan al archivo',
    48: 'R|Diez parejas sin distinguir el orden|Dos verdes=1;Mixta=6;Dos azules=3|Cada pareja de boletos tiene probabilidad 1/10',
    49: 'B|Parejas válidas según quién rotula|Ana=3;Beto=3;Ciro=3;Diana=3;Eva=4|Las cinco cantidades suman 16 asignaciones',
    50: 'O|Una posición fija en un anillo de ocho|8|1|2,8|De los siete lugares restantes, dos son vecinos',
    51: 'M|Seis repartos y sus coincidencias|Aciertos=0,1,3;Ejemplos=BCA,ACB,ABC;Repartos=2,3,1|2|Los órdenes con algún acierto son tres más uno',
    52: 'R|Los 24 programas posibles|B antes de A=12;A antes, lejos=6;Bloque AB=6|De los doce con A antes de B, seis forman un bloque',
    53: 'R|Inscripciones en cine y radio|Solo cine=16;Ambos=12;Solo radio=10;Ninguno=12|Los dos tramos exclusivos reúnen 26 de 50 personas',
    54: 'B|Usuarios por canal y límites del cruce|Web=985;Redes=808;Cruce mínimo=593;Cruce máximo=808|INEI • Sobre 1200 informantes de la encuesta de 2025|1200',
    55: 'M|Cara al inicio, cara al final e igualdad|Suceso=Casos,Peso;A=CC CS,1/2;B=CC SC,1/2;D=CC SS,1/2|1|La única coincidencia de los tres sucesos es CC',
    56: 'M|Qué admite una respuesta afirmativa|Protocolo=Secuencias,Dos caras;Alguna cara=CC CS SC,1/3;Primera cara=CC CS,1/2|1|Una pista más precisa cambia el conjunto compatible',
    57: 'T|Cómo se llega al resultado final|Directa=3/5,1,3/5;Espera y éxito=2/5,1/2,1/5;Espera y falla=2/5,1/2,1/5|Las dos rutas de éxito suman cuatro quintos',
    58: 'R|Veinticinco pares posibles si se prevén dos sorteos|Éxito inicial=10;Éxito al repetir=6;Dos fallos=9|En diez pares se ignora el segundo resultado',
    59: 'C|Probabilidad de una o más estrellas, en %|0,1,2,3,4,5|0,50,75,87.5,93.75,96.875|5|El objetivo se comprueba en rondas enteras|enteros',
    60: 'T|Apertura y disponibilidad de salas|Abre y hay sala=4/5,3/4,3/5;Abre y no hay=4/5,1/4,1/5;Cerrada=1/5,1,1/5|Una única condición común controla ambos servicios',
    61: 'M|Coincidencias en rondas vecinas|A y B=B sí,B no;A sí=2,2;A no=2,2|1|Las ocho secuencias se distribuyen en cuatro celdas iguales',
    62: 'T|Contribuciones a la puntualidad total|Ruta A=7/10,3/4,21/40;Ruta B=3/10,1/4,3/40|Los aportes reúnen 24 de 40 partes de probabilidad',
    63: 'B|Códigos antes del descarte por estación|1=17;2=17;3=17;4=17;5=16;6=16|Tras descartar del 96 al 99 quedan dieciséis por estación',
    64: 'S|Inicio de la secuencia observada|C,S,C,S,C,S,C,S,C,S,C,S|2,4,6,8,10,12|En doce símbolos alternados aparecen once cambios',
    65: 'M|Qué se cuenta en cada ruta|Resultado=Rondas,Intentos,Aciertos;Éxito directo=50,50,50;Fallo y éxito=25,50,25;Dos fallos=25,50,0|2|Cien rondas completas representan ciento cincuenta intentos',
    66: 'D|Aporte al total de entregas puntuales, en puntos|Ruta A=72,36;Ruta B=12,36;Total=84,72|Antes;Proyección|Dos tasas constantes y un nuevo reparto de envíos',
    67: 'M|Dos tablas compatibles con los mismos totales|Escenario=Ambos,Solo uno,Ninguno;Cruce mínimo=150,50,0;Cruce máximo=170,10,20|1|La meta de 160 queda entre los dos cruces posibles',
    68: 'C|Atenciones acumuladas según minutos|0,10,20,30|0,20,45,50|18,20|18 min • Estimación y 20 min • Conteo registrado',
}
