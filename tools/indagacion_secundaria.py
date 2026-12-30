"""Esquemas de lectura de instrumentos y evidencia para primero de secundaria."""
from figures import SVG as Lienzo, ink as tinta, blue as azul, mint as verde, red as rojo, violet as morado, white as blanco, gold as amarillo
from math import sin as seno, cos as coseno, radians as radianes

suave = '#e8f1f8'
gris = '#526679'
linea = '#c3d6e1'


def _formato(valor):
    return str(valor).replace('-', '−').replace('.', ',')


def _tiras(lienzo, numero):
    if numero == 3:
        lienzo.text(360, 56, 'La misma tira con dos perfiles posibles', 28)
        lienzo.line(89, 141, 253, 141, azul, 9)
        lienzo.line(450, 111, 521, 152, verde, 9)
        lienzo.line(521, 152, 592, 111, verde, 9)
        lienzo.text(171, 213, 'Plana', 28, azul)
        lienzo.text(521, 213, 'Pliegue en V', 28, verde)
        lienzo.cap('Cambia la forma  ·  Conserva la longitud libre')
        return
    if numero == 1:
        for indice, largo in enumerate((6,10)):
            y = 86 + indice*109
            lienzo.box(44, y+6, 160, 39, suave, 4)
            lienzo.line(55, y, 204+largo*37, y, (azul,verde)[indice], 7)
            for borde in (204,204+largo*37):
                lienzo.line(borde, y-18, borde, y+17, tinta, 3)
            lienzo.text(204+largo*18.5, y-15, f'{largo} cm libres', 25)
            lienzo.text(124, y+34, 'Apoyo', 24, gris)
        lienzo.cap('La longitud libre se fija antes de soltar la tira')
        return
    if numero == 4:
        lienzo.box(55,58,170,159,suave,3)
        lienzo.text(140,138,'Apoyo',26,gris)
        lienzo.line(225,58,609,58,gris,2)
        lienzo.line(83,55,225,55,azul,7)
        lienzo.path('M225 55 Q400 55 520 100',l=azul,lw=7)
        lienzo.line(520,102.52,608,102.52,verde,3)
        lienzo.line(56,217,614,217,tinta,3)
        for x,y,dato in [(332,58,25),(572,102.52,18)]:
            lienzo.line(x,y,x,217,morado,3)
            for extremo in (y,217):
                lienzo.line(x-8,extremo,x+8,extremo,morado,3)
            lienzo.text(x+14,164,f'{dato} mm',24,morado,align='start')
        lienzo.cap('Descenso desde el apoyo  ·  25 − 18 = 7 mm')
        return
    if numero == 15:
        for fila in range(9):
            lugar=53+fila*18
            lienzo.box(74,lugar,362,17,azul if fila%2==0 else suave,3)
        lienzo.box(115,97,277,73,blanco)
        lienzo.text(253,145,'80 hojas',33,azul)
        lienzo.line(460,53,460,214,tinta,4)
        for y in [53,214]:
            lienzo.line(446,y,475,y,tinta,4)
        lienzo.text(558,126,'8 mm',32,morado)
        lienzo.text(558,166,'en total',24)
        lienzo.cap('Promedio  ·  8 mm ÷ 80 = 0,1 mm por hoja')
        return
    for indice, base in enumerate((12,16)):
        x=185+350*indice
        y=196
        alto=8 if base==12 else 6
        tinte=(azul,verde)[indice]
        lienzo.line(x-base*8,y,x+base*8,y,gris,3)
        lienzo.line(x,y,x,y-alto*16,morado,3)
        lienzo.text(x+11,y-11,str(alto)+' cm',22,morado,align='start')
        lienzo.line(x-base*8,y,x,y-alto*16,tinte,6)
        lienzo.line(x+base*8,y,x,y-alto*16,tinte,6)
        lienzo.text(x,233,'Base '+str(base)+' cm',25)
    lienzo.cap('Modelo ideal  ·  Dos lados de 10 cm por perfil')


def _regla(lienzo,numero):
    desde,hasta,pares,titulo,pie = {
        11:(0,90,[(12,84)],'Dos lecturas en milímetros','Longitud  ·  84 mm − 12 mm = 72 mm'),
        12:(37,43,[(39.5,40.5)],'Lectura redondeada de 40 mm','Límites por redondeo  ·  39,5 mm y 40,5 mm'),
        13:(95,105,[(100,102)],'Referencia y lectura en milímetros','Error con signo  ·  102 − 100 = +2 mm'),
        14:(98,106,[(99,100,101),(104,104,104)],'Dos series en mm  ·  Referencia 100 mm','Azul cerca de 100  ·  Verde coincide en 104')
    }[numero]
    lienzo.text(360,54,titulo,28)
    def lugar(valor):
        return 70+580*(valor-desde)/(hasta-desde)
    lienzo.box(47,162,626,72,suave,9)
    lienzo.line(70,163,650,163,tinta,3)
    for valor in range(desde,hasta+1):
        mayor=numero!=11 or valor%10==0
        x=lugar(valor)
        lienzo.line(x,163,x,190 if mayor else 176,tinta,2)
        if mayor:lienzo.text(x,220,valor,22)
    if numero==14:
        for indice, fila in enumerate(pares):
            for j,v in enumerate(fila):
                lienzo.dot(lugar(v),139-(24*j if indice else 0),10,(azul,verde)[indice])
        lienzo.line(lugar(100),80,lugar(100),118,rojo,4)
        return lienzo.cap(pie)
    inicio,fin=pares[0]
    lienzo.line(lugar(inicio),124,lugar(fin),124,azul,7)
    for i,dato in enumerate((inicio,fin)):
        x=lugar(dato)
        color=(azul,verde)[i]
        lienzo.line(x,107,x,161,color,4)
        margen= (-26 if i==0 else 26) if numero==12 else 0
        lienzo.text(x+margen,97,_formato(dato),26,color)
    lienzo.cap(pie)


def _lista(lienzo,numero):
    titulo,filas,pie={
        7:('Dos bloques con orden invertido',[('1.º',['A','B']),('2.º',['B','A'])],'Cada condición va una vez antes y otra después'),
        8:('Dos observadores, cuatro muestras',[('Ana',['Recto','Curvo','Recto','Curvo']),('Raúl',['Recto','Curvo','Curvo','Curvo'])],'Coinciden en 3 de 4 registros'),
        10:('Tres hojas y tres lecturas de cada una',[('Hoja A',['20','21','20']),('Hoja B',['18','18','19']),('Hoja C',['22','22','22'])],'Nueve lecturas en mm  ·  Tres hojas distintas'),
        16:('Una misma unidad antes de comparar',[('Origen',['3,1 cm','30 mm','3,2 cm']),('En mm',['31','30','32'])],'Promedio  ·  93 ÷ 3 = 31 mm'),
        17:('Descenso en mm por pareja de tiras',[('Plana',['4','5','3','4']),('En V',['0','1','SD','2'])],'Cero es un valor  ·  SD indica dato ausente'),
        18:('Conservar el original y explicar la corrección',[('Cuaderno',['70','71','72']),('Copia',['70','17','72'])],'El segundo valor se transcribió al revés'),
        19:('Seis lecturas en mm ya ordenadas',[('Menor a mayor',['3','4','4','8','10','14'])],'Mediana  ·  (4 + 8) ÷ 2 = 6 mm'),
        21:('Cinco lecturas de descenso en mm',[('Valores',['4','4','5','5','32'])],'Mediana 5 mm  ·  Media 10 mm'),
        27:('Descenso de la punta en milímetros',[('Serie A',['5','6','7']),('Serie B',['6','7','8'])],'Se repiten 6 y 7 en ambos grupos'),
        28:('Diferencias en las mismas tres muestras',[('Antes',['8','4','9']),('Después',['6','5','4']),('Reducción',['2','−1','5'])],'Antes menos después  ·  Valores en mm'),
        33:('Dos aulas, la misma comparación en mm',[('Aula 1',['12','5','7']),('Aula 2',['11','6','5'])],'Plana   ·   Plegada   ·   Diferencia de medianas'),
        35:('Resumen para la feria  ·  Descenso en mm',[('Plana',['9','10','11']),('Plegada',['5','6','7'])],'Medianas de 10 y 6 mm  ·  Tres tiras por grupo')
    }[numero]
    lienzo.text(360,54,titulo,29)
    for i,(nombre,valores) in enumerate(filas):
        y=149+(i-(len(filas)-1)/2)*65
        lienzo.lines(112,y,nombre,143,54,24,tinta,True,2)
        paso=487/len(valores)
        for j,v in enumerate(valores):
            x=192+(j+.5)*paso
            color=(azul,verde,morado)[i]
            if ((numero==8 and j==2)or(numero==17 and v=='SD')or(numero==18 and v=='17')or(numero==21 and j==4)):color=rojo
            if numero==19 and j in (2,3):color=morado
            if numero==7:color=azul if v=='A'else verde
            lienzo.box(x-paso/2+4,y-26,paso-8,52,color,10)
            lienzo.text(x,y+10,v,29,blanco,w=paso-14)
    lienzo.cap(pie)


def _barras(lienzo,numero):
    titulo,etiquetas,valores,maximo,pie={
        20:('Perfiles de diez tiras  ·  Frecuencia',['Plano','Curvo','Mixto'],[4,4,2],5,'Dos categorías empatan en la frecuencia máxima'),
        22:('Proporción de aciertos en cada diseño',['A    8 de 10','B    9 de 15'],[80,60],100,'La proporción mayor corresponde a A'),
        23:('Altura de dos soportes de papel en mm',['Modelo A','Modelo B'],[47,50],50,'Diferencia  ·  3 mm sobre una base común de cero'),
        26:('Longitud libre y descenso de la punta en mm',['4 cm','6 cm','8 cm','10 cm'],[2,5,8,13],15,'Hasta 10 mm  ·  Cumplen 4, 6 y 8 cm'),
        30:('Déficit de lluvia en noviembre de 2026 (%)',['La Oroya','Pisac','Urubamba'],[71.1,69.6,35.1],100,'Magnitud del déficit respecto de cada referencia'),
        32:('Inventario de 2026  ·  Veinte cordilleras',['Crítica','En alerta','Estable'],[12,7,1],15,'12 de 20 cordilleras en condición crítica')
    }[numero]
    lienzo.text(360,45,titulo,26)
    def altura(v):
        return 207-v*126/maximo
    for i in range(6):
        valor=int(i*maximo/5)
        y=altura(valor)
        lienzo.line(99,y,660,y,linea if i else tinta,2)
        lienzo.text(85,y+6,valor,20,gris,align='end')
    paso=554/len(valores)
    for i,(etiqueta,valor)in enumerate(zip(etiquetas,valores)):
        x=100+paso*(i+.5)
        y=altura(valor)
        color=(azul,verde,morado,rojo)[i]
        lienzo.box(x-43,y,86,207-y,color,2)
        lienzo.text(x,y-7,_formato(valor)+(' %'if numero in (22,30)else ''),22,tinta)
        lienzo.text(x,235,etiqueta,22,tinta,w=paso-5)
    if numero==26:
        for inicio,fin in [(98,412),(483,658)]:lienzo.line(inicio,altura(10),fin,altura(10),rojo,3)
    lienzo.cap(pie)


def _puntos(lienzo,numero):
    es_area=numero==25
    tope=4 if es_area else 12
    paso=1 if es_area else 2
    techo=16 if es_area else 12
    lienzo.text(360,44,'Lado en cm y área en cm²' if es_area else 'Rectángulos de 24 cm²',27)
    def punto(x,y):
        return 74+388*x/tope,206-140*y/techo
    for i in range(0,tope+1,paso):
        lienzo.line(*punto(i,0),*punto(i,techo),linea if i else tinta,2)
        lienzo.text(punto(i,0)[0],235,i,21)
    for j in range(0,techo+1,4 if es_area else 2):
        lienzo.line(*punto(0,j),*punto(tope,j),linea if j else tinta,2)
        lienzo.text(53,punto(0,j)[1]+7,j,20,gris,align='end')
    for x in ([1,2,3,4] if es_area else [2,3,4,6,8,12]):
        lienzo.dot(*punto(x,x*x if es_area else 24/x),8,morado)
    lienzo.text(578,110,'Horizontal',24,azul)
    lienzo.text(578,137,'Lado (cm)'if es_area else 'Base (cm)',22)
    lienzo.text(578,182,'Vertical',24,verde)
    lienzo.text(578,209,'Área (cm²)'if es_area else 'Altura (cm)',22)
    lienzo.cap('Duplicar el lado cuadruplica el área' if es_area else 'Al crecer la base, la altura disminuye')


def _reflejo(lienzo):
    lienzo.line(79,222,642,222,tinta,6)
    lienzo.line(360,32,360,222,gris,3)
    x=176*seno(radianes(30))
    y=222-176*coseno(radianes(30))
    lienzo.arrow(360-x,y,360,222,azul,5)
    lienzo.arrow(360,222,360+x,y,verde,5)
    lienzo.text(173,98,'Incidente',26,azul)
    lienzo.text(547,98,'Reflejado',26,verde)
    lienzo.text(321,96,'30°',20,azul)
    lienzo.text(399,96,'30°',20,verde)
    lienzo.text(360,31,'Normal',22,gris)
    lienzo.cap('Simulación  ·  Ambos ángulos se miden desde la normal')


def _sector(lienzo):
    lienzo.text(360,59,'Zonas identificadas y puntos priorizados',28)
    ancho=612
    elegido=ancho*536/1700
    lienzo.box(54,90,ancho,72,suave,0)
    lienzo.box(54,90,elegido,72,azul,0)
    lienzo.text(54+elegido/2,137,'536',33,blanco)
    lienzo.text(54+(ancho+elegido)/2,137,'1 164',33,tinta)
    lienzo.text(54+elegido/2,202,'Prioridad',23,azul)
    lienzo.text(54+(ancho+elegido)/2,202,'Resto del conjunto',23,tinta)
    lienzo.cap('CONIDA 2026  ·  Total informado de 1 700 zonas')


def indaga7(clave):
    numero=int(clave)
    lienzo=Lienzo(numero%5)
    lienzo.box(17,12,686,236,blanco,18)
    if numero in (1,3,4,15,36):_tiras(lienzo,numero)
    elif numero in (11,12,13,14):_regla(lienzo,numero)
    elif numero in (20,22,23,26,30,32):_barras(lienzo,numero)
    elif numero in (24,25):_puntos(lienzo,numero)
    elif numero==29:_reflejo(lienzo)
    elif numero==31:_sector(lienzo)
    else:_lista(lienzo,numero)
    return lienzo.out()
