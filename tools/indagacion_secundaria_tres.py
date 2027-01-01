"""Representaciones de contrastes, mediciones y registros de indagación de tercer grado."""
from figures import SVG as Lienzo, ink as tinta, blue as azul, white as blanco, gray as gris
from figures import mint as verde, violet as morado

rojo = '#b5402c'
claro = '#d9e6ef'
tonos = (azul, verde, morado, rojo)
fondos = ('#e5efff', '#dcf6ef', '#efe9ff', '#ffebe5')


def cifra(valor):
    return f'{valor:g}'.replace('.', ',').replace('-', '−')


def titulo(lamina, frase):
    lamina.text(360, 46, frase, 24, tinta, w=625)


def trazado(lamina, nombre, coordenadas, series, limites, pie, curva=None):
    """Coordenadas en intervalos lineales. Los símbolos identifican cada serie."""
    titulo(lamina, nombre)
    inferior, superior = limites
    inicio = min(coordenadas)
    amplitud = max(coordenadas) - inicio

    def x(valor):
        return 108 + 517 * (valor - inicio) / amplitud

    def y(valor):
        return 192 - 111 * (valor - inferior) / (superior - inferior)

    for valor in (inferior, (inferior + superior) / 2, superior):
        lamina.line(91, y(valor), 645, y(valor), claro, 2)
        lamina.text(80, y(valor)+6, cifra(valor), 18, gris, w=53, align='end')
    for valor in coordenadas:
        lamina.line(x(valor), 81, x(valor), 192, claro, 1)
        lamina.text(x(valor), 225, cifra(valor), 19, gris, w=88)
    lamina.line(91, 73, 91, 195, gris, 2)
    lamina.line(91, 195, 645, 195, gris, 2)
    for indice in reversed(range(len(series))):
        valores = series[indice]
        color = tonos[indice]
        pares = [(x(a), y(b)) for a, b in zip(coordenadas, valores)]
        trazo = pares
        if curva:
            muestras = [inicio + amplitud * i / 64 for i in range(65)]
            trazo = [(x(v), y(curva(v))) for v in muestras]
        for (a, b), (c, d) in zip(trazo, trazo[1:]):
            lamina.line(a, b, c, d, color, 4)
        for a, b in pares:
            if indice:
                lamina.box(a-7, b-7, 14, 14, color, 1, blanco, 1)
            else:
                lamina.dot(a, b, 6, color, blanco, 1)
        if len(series) > 1:
            etiqueta = {2: ('A','B'), 4: ('Total','Neta'), 13: ('P','Q')}.get(
                getattr(lamina, 'caso', 0), ('A','B'))
            lamina.text(667, pares[-1][1]+6, etiqueta[indice], 17, color, w=47)
        elif len(pares) <= 5:
            for (a,b), v in zip(pares,valores):
                lamina.text(a, b-11, cifra(v), 18, azul, w=80)
    lamina.cap(pie)


def tarjetas(lamina, nombre, filas, pie):
    titulo(lamina, nombre)
    paso = 639 / len(filas)
    for i,(cabeza, dato, nota) in enumerate(filas):
        x = 40 + paso*(i+.5)
        lamina.box(x-paso/2+5, 64, paso-10, 163, fondos[i], 14)
        lamina.text(x, 100, cabeza, 22, tinta, w=paso-27)
        lamina.text(x, 152, dato, 32, tonos[i], w=paso-24)
        lamina.text(x, 201, nota, 21, gris, w=paso-28)
    lamina.cap(pie)


def barras(lamina, nombre, datos, pie):
    titulo(lamina, nombre)
    paso = 170 / len(datos)
    minimo = min(0, min(v for e,v in datos))
    maximo = max(0, max(v for e,v in datos))
    escala = 366 / (maximo-minimo)
    origen = 215 - escala * minimo
    for i, (etiqueta, v) in enumerate(datos):
        y = 62 + (i + .5)*paso
        lamina.text(191, y+6, etiqueta, 20, tinta, w=157, align='end')
        alto = min(28,paso*.65)
        color = rojo if v<0 else tonos[i%3]
        lamina.line(215, y, 581, y, claro, 2)
        lamina.box(min(origen, origen+v*escala), y-alto/2, abs(v*escala), alto, color, 3)
        lamina.text(636, y+7, ('+' if v>0 and minimo<0 else '')+cifra(v), 20, color, w=86)
    lamina.line(origen, 60, origen, 228, gris, 2)
    lamina.cap(pie)


def bandas(lamina, nombre, filas, pie):
    titulo(lamina, nombre)
    bajo = min(min(valores) for etiqueta,valores in filas)
    alto = max(max(valores) for etiqueta,valores in filas)
    paso = 175 / len(filas)
    for i,(etiqueta, valores) in enumerate(filas):
        y = 66 + paso*(i+.5)
        lamina.text(173, y+5, etiqueta, 20, tinta, w=139, align='end')
        lamina.line(200, y, 659, y, claro, 2)
        sitios = [225+408*(v-bajo)/(alto-bajo) for v in valores]
        lamina.line(sitios[0], y, sitios[-1], y, tonos[i], 6)
        for j,(x, medida) in enumerate(zip(sitios,valores)):
            es_media = len(valores)==3 and j==1
            lamina.dot(x,y,8,rojo if es_media else tonos[i],blanco,2)
            lamina.text(x, y+29 if es_media else y-13, cifra(medida), 18, tinta, w=75)
    lamina.cap(pie)


def vasos(lamina, nombre, anchos, alturas, pie, dibujar):
    titulo(lamina, nombre)
    paso = 642 / len(anchos)
    for i,(ancho, alto) in enumerate(zip(anchos,alturas)):
        x = 39+paso*(i+.5)
        lamina.box(x-ancho/2,200-alto,ancho,alto,'#cbe9fe',1)
        lamina.path(f'M{x-ancho/2} 61 V200 H{x+ancho/2} V61', 'none', gris, 3)
        lamina.line(x-ancho/2,200-alto,x+ancho/2,200-alto,azul,2)
        dibujar(i, x, 200-alto)
    lamina.cap(pie)


def indagacion_tres(clave):
    caso = int(clave)
    hoja = Lienzo((caso-1)%5)
    hoja.caso = caso
    hoja.box(19, 12, 682, 235, blanco, 18)
    if caso == 1:
        trazado(hoja,'Masa (g) según volumen (cm³)',[4,8,12],[[10,20,30]],(0,30),'Masa por volumen · 2,5 g/cm³')
    elif caso == 2:
        trazado(hoja,'Dos materiales · masa (g) según volumen (cm³)',[5,10,15],[[6,12,18],[10,20,30]],(0,30),'La diferencia crece de 4 a 12 g')
    elif caso == 3:
        def niveles(i, x, y):
            inicio, fin = [(35,47),(42,55),(50,61)][i]
            linea = 200-inicio*2
            hoja.line(x-66,linea,x+66,linea,morado,3)
            hoja.text(x, y-8, f'{fin} mL',18,azul)
            hoja.text(x, linea+24, f'{inicio} mL',18,morado)
            hoja.text(x,229,f'{fin-inicio} mL más',20,tinta)
        vasos(hoja,'Nivel final arriba y nivel inicial debajo',[132]*3,[94,110,122],'Volumen medio desplazado · 12 mL',niveles)
    elif caso == 4:
        trazado(hoja,'Masa (g) según volumen (cm³) · con y sin bandeja',[0,3,6,9],[[5,11,17,23],[0,6,12,18]],(0,24),'La bandeja aporta siempre 5 g')
    elif caso == 5:
        bandas(hoja,'Densidades compatibles · g/cm³',[('Muestra',[2.3,2.7]),('A',[2.2,2.4]),('B',[2.6,2.9]),('C',[3,3.2])],'A y B comparten valores con la muestra')
    elif caso == 6:
        def situacion(i,x,y):
            alto = (y-20,148,117)[i]
            hoja.box(x-31, alto, 62,50,tonos[i],4)
            hoja.text(x,alto+32,'ABC'[i],22,blanco)
            hoja.text(x,229,['Sobresale','Fondo','Suspendido'][i],20,tinta)
        vasos(hoja,'Bloques en equilibrio · dibujo sin escala',[142]*3,[103]*3,'Líquido de 1 g/cm³ · comparar densidades',situacion)
    elif caso == 7:
        def franjas(i,x,y):
            n = (9,8,6)[i]
            inicio = y-(12-n)*8
            for j in range(12):
                hoja.box(x-23, inicio+j*8, 46, 7, azul if j>=12-n else morado, 1)
            hoja.text(x+56,156,f'{n}/12',19,tinta)
            hoja.text(x,229,['0,8','0,9','1,2'][i]+' g/cm³',19,tinta)
        vasos(hoja,'Doce franjas · azul bajo la superficie',[169]*3,[94,94,94],'El prisma flota más alto en el líquido denso',franjas)
    elif caso == 8:
        trazado(hoja,'Presión (kPa) según profundidad (m)',[0,1,2],[[100,110,120],[80,90,100]],(80,120),'Dos referencias · igual aumento por metro')
    elif caso == 9:
        def par(i,x,y):
            for avance,v in [(25,105),(75,115)]:
                hoja.dot(x-23,y+avance,5,morado)
                hoja.text(x+12,y+avance+7,str(v),19,tinta)
            hoja.text(x,229,['Angosto','Ancho'][i],20,tinta)
        vasos(hoja,'Presión (kPa) a 0,5 y 1,5 m bajo el agua',[112,248],[111,111],'A igual profundidad, las lecturas coinciden',par)
    elif caso == 10:
        def alturas(i,x,y):
            h = (3,3,2)[i]
            hoja.dot(x-13,y+24*h,7,morado)
            hoja.line(x-13,y,x-13,y+24*h,morado,3)
            hoja.text(x+21,y+12*h+7,f'{h} m',19,tinta)
            hoja.text(x,229,'Escena '+'ABC'[i],20,tinta)
        vasos(hoja,'Profundidad vertical desde la superficie',[133]*3,[120,96,96],'A y B · distinta altura y misma profundidad',alturas)
    elif caso == 11:
        trazado(hoja,'Dos visores · presión (kPa) por profundidad (m)',[0,1,2,3],[[100,110,120,120],[100,110,120,130]],(100,130),'A se detiene en 120 kPa · B llega a 130')
    elif caso == 12:
        tarjetas(hoja,'Orden de lectura con deriva de 1 kPa/min',[('0 min · A','100 kPa','Inicio'),('1 min · B','105 kPa','Centro'),('2 min · B','106 kPa','Centro'),('3 min · A','103 kPa','Cierre')],'Tiempo medio compartido · 1,5 min')
    elif caso == 13:
        trazado(hoja,'Aporte del líquido (kPa) por profundidad (m)',[1,2],[[8,16],[12,24]],(0,24),'P aporta 8 kPa/m y Q aporta 12 kPa/m')
    elif caso == 14:
        trazado(hoja,'Volumen acumulado (L) según tiempo (s)',[0,2,6,10],[[0,12,20,40]],(0,40),'El tramo de 0 a 2 s es el más inclinado')
    elif caso == 15:
        trazado(hoja,'Presión (kPa) y volumen (L) · curva del modelo',[2,3,4,6],[[180,120,90,60]],(0,180),'Presión por volumen · 360 kPa·L',lambda v:360/v)
    elif caso == 16:
        trazado(hoja,'Presión (kPa) según inverso del volumen (1/L)',[.125,.25,.5],[[50,100,200]],(0,200),'Al duplicar 1/V se duplica la presión')
    elif caso == 17:
        trazado(hoja,'Presión (kPa) según temperatura absoluta (K)',[280,300,320],[[140,150,160]],(140,160),'Con volumen y cantidad de gas constantes')
    elif caso == 18:
        tarjetas(hoja,'El mismo gas a temperatura constante',[('A · 4 L','120 kPa','200 partículas'),('B · 8 L','72 kPa','240 partículas'),('C · 8 L','60 kPa','200 partículas')],'A y C permiten comparar volúmenes')
    elif caso == 19:
        bandas(hoja,'Choques por segundo · extremos y media central',[('Serie A',[18,20,22]),('Serie B',[12,20,28])],'Igual media · rangos de 4 y 16')
    elif caso == 20:
        barras(hoja,'Presión a 4 L · kPa',[('Recta',120),('Inversa',90),('Lectura',92)],'Errores absolutos · 28 kPa y 2 kPa')
    elif caso == 21:
        bandas(hoja,'Longitud inicial y final de cada resorte (cm)',[('Resorte A',[16,22]),('Resorte B',[10,19])],'A cambia 6 cm y B cambia 9 cm')
    elif caso == 22:
        trazado(hoja,'Fuerza (N) según alargamiento (cm)',[2,4,6],[[4,8,12],[6,12,18]],(0,18),'Rigidez de A · 2 N/cm y de B · 3 N/cm')
    elif caso == 23:
        trazado(hoja,'Longitud (cm) en cada segundo de la grabación',[1,2,3,4,5],[[14,11,12.2,12,12.1]],(11,14),'Entre 3 y 5 s el rango es 0,2 cm')
    elif caso == 24:
        trazado(hoja,'Alargamiento (cm) y fuerza (N) · ida y vuelta iguales',[0,1,2,3],[[0,2,4,7]],(0,8),'Al volver a 0 N ya no hay alargamiento')
    elif caso == 25:
        tarjetas(hoja,'Capturas agrupadas por ejecución · alargamiento',[('A · 3 lecturas','6 cm','5, 6 y 7 cm'),('B · 3 lecturas','7 cm','6, 7 y 8 cm'),('C · 3 lecturas','5 cm','4, 5 y 6 cm')],'Tres medias de ejecuciones independientes')
    elif caso == 26:
        barras(hoja,'Plan de trabajo · minutos por etapa',[('Preparar',2),('Ejecutar',9),('Revisar',3),('Margen',1)],'14 min de trabajo y 1 min adicional')
    elif caso == 27:
        tarjetas(hoja,'Índice ultravioleta en Lima · Senamhi e INEI',[('Mayo de 2025','Promedio 4','Máximo 6'),('Mayo de 2026','Promedio 4','Máximo 7')],'El máximo aumentó una unidad')
    elif caso == 28:
        bandas(hoja,'Rímac en 2026 · mínimo, media y máximo en UNT',[('Agosto',[15.7,34.7,53.5]),('Setiembre',[20,36.6,70.7])],'La marca central de cada fila indica la media')
    elif caso == 29:
        tarjetas(hoja,'Producción de agua potable · miles de m³',[('Lima','65 622','Nov. 2025'),('Lima','69 375','Nov. 2026'),('Perú','133 802','Set. 2026')],'El total nacional corresponde a otro mes')
    elif caso == 30:
        barras(hoja,'Santo Domingo · caudal medio en noviembre (m³/s)',[('Histórico',7.38),('2025',8.9),('2026',7.92)],'7,38 < 7,92 < 8,90')
    elif caso == 31:
        tarjetas(hoja,'Cambios entre noviembre de 2025 y noviembre de 2026',[('Nivel del Titicaca','−0,27 m','Altura del agua'),('Caudal del Coata','+5,99 m³/s','Volumen por tiempo')],'Dos magnitudes que no se suman')
    elif caso == 32:
        barras(hoja,'Cambio de precipitación (mm) · nov. 2026 frente a 2025',[('Crucero',-1.9),('Chuquibambilla',176),('Isla Suana',-19.9)],'En la vertiente del Titicaca hay signos distintos')
    elif caso == 33:
        tarjetas(hoja,'Heladas en noviembre de 2026 · días y extremo térmico',[('Salinas','−9,2 °C','24 días'),('Crucero Alto','−5,0 °C','23 días'),('Chuapalca','−11,2 °C','23 días')],'Dos estaciones con 23 días y distinto extremo')
    elif caso == 34:
        barras(hoja,'Caudal de noviembre · cambio de 2025 a 2026 (m³/s)',[('Ilave',1.08),('Huancané',-.42),('Coata',5.99)],'El aumento medio no describe a los tres ríos')
    elif caso == 35:
        titulo(hoja,'Ceplan · energía en punta y fuera de punta (kWh)')
        for i, (mes, punta, resto) in enumerate([('Enero',872,4564),('Febrero',144,7250),('Marzo',994,5163)]):
            y = 86 + 46*i
            hoja.text(152,y+7,mes,20,tinta,align='end')
            hoja.box(167,y-12,punta/19,24,morado,1)
            hoja.box(167+punta/19,y-12,resto/19,24,verde,1)
            hoja.text(622,y+7,str(punta+resto),21,tinta)
        hoja.text(360,229,'Desde el origen · punta en morado, resto en verde',19,gris)
        hoja.cap('Enero a marzo de 2024 · sede central')
    elif caso == 36:
        barras(hoja,'Ceplan · papel bond registrado en 2024 (kg)',[('Enero',10),('Febrero',35),('Marzo',42.5),('Abril',20),('Mayo',10),('Junio',5)],'Mediana 15 kg · media aproximada 20,42 kg')
    elif caso == 37:
        tarjetas(hoja,'Caudal medio de noviembre · de 2025 a 2026',[('El Tigre · Tumbes','30,68 a 385,37','m³/s'),('Yonán · Jequetepeque','29,15 a 34,10','m³/s')],'En Yonán, el índice pasa de 100 a 117')
    elif caso == 38:
        titulo(hoja,'Doce escenas · dos pendientes de clasificar')
        for i in range(12):
            grupo = 0 if i<6 else 1 if i<10 else 2
            x = 85 + 50*i
            hoja.box(x-20,79,40,49,fondos[grupo],9)
            hoja.text(x,112,('S','N','?')[grupo],24,tonos[grupo])
        hoja.text(360,166,'S · sobresale      N · no sobresale      ? · dudosa',21,tinta)
        hoja.text(360,213,'Mínimo 6 de 12     /     Máximo 8 de 12',22,gris)
        hoja.cap('La mayoría estricta exige 7 casos o más')
    elif caso == 39:
        tarjetas(hoja,'Auditoría de la tercera lectura de volumen',[('Copia inicial','120 mL','Media 39 mL'),('Imagen original','12,0 mL','Media revisada 12 mL')],'El cambio de media es de 27 mL')
    elif caso == 40:
        titulo(hoja,'Caudal virtual (L/s) por segundo · dos ciclos')
        for i,v in enumerate([2,4,8,6]*2):
            x = 84+i*79
            color = morado if i%4==2 else azul
            hoja.box(x-20,191-13*v,40,13*v,color,3)
            hoja.text(x,181-13*v,str(v),19,color)
            hoja.text(x,223,f'{i+1} s',19,gris)
        hoja.line(47,192,673,192,gris,2)
        hoja.cap('Leer solo 3 y 7 s selecciona los dos máximos')
    elif caso == 41:
        tarjetas(hoja,'Consumo simulado de papel · antes y después',[('A · regla nueva','120 a 78','42 hojas menos'),('B · sin cambio','110 a 88','22 hojas menos')],'Diferencia entre reducciones · 20 hojas')
    elif caso == 42:
        tarjetas(hoja,'Diferencias absolutas · tolerancia de 0,2 cm',[('Archivo A','0,1 cm','Cumple'),('Archivo B','0,2 cm','Cumple'),('Archivo C','0,4 cm','Revisar')],'El límite acordado incluye la igualdad')
    elif caso == 43:
        tarjetas(hoja,'La misma masa y dos expresiones del volumen',[('300 g entre 0,15 L','2 000 g/L','Litros'),('300 g entre 150 cm³','2 g/cm³','Centímetros cúbicos')],'La unidad del divisor cambia el resultado escrito')
    elif caso == 44:
        bandas(hoja,'Desplazamiento de agua estimado · mL',[('Método A',[19,20,21]),('Método B',[18,20,22])],'Misma media de 20 mL · distintos rangos')
    else:
        raise ValueError('Ficha de indagación desconocida')
    return hoja.out()
