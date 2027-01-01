"""Controles, señales e incertidumbre para indagaciones de cuarto de secundaria."""
from math import cos as coseno, pi, radians as radianes, tan as tangente
from figures import SVG as Lienzo, ink as tinta, gray as gris, blue as azul, white as blanco

verde = '#087760'
rojo = '#b23d30'
morado = '#704aa9'
claro = '#d9e5ed'
tonos = (azul, verde, morado, rojo)
fondos = ('#e4f0ff', '#dcf5ef', '#f1eaff', '#fff0e9')


def cifra(valor):
    return f'{valor:g}'.replace('.', ',').replace('-', '−')


def iniciar(hoja, encabezado, nota):
    hoja.text(360, 46, encabezado, 24, tinta, w=632)
    hoja.cap(nota)


def barras(hoja, encabezado, filas, nota, umbral=None):
    """Barras desde cero, con longitud a escala y cifra en columna propia."""
    iniciar(hoja, encabezado, nota)
    bajo = min(0, *(v for _, v in filas))
    alto = max(0, *(v for _, v in filas))
    paso = 171 / len(filas)

    def sitio(valor):
        return 229 + 354 * (valor-bajo)/(alto-bajo)

    for indice, (nombre, valor) in enumerate(filas):
        y = 63 + paso*(indice+.5)
        color = rojo if valor < 0 else tonos[indice % 3]
        hoja.text(210, y+7, nombre, 21, tinta, w=172, align='end')
        hoja.line(229, y, 583, y, claro, 2)
        alto_barra = min(32, paso*.64)
        if valor:
            hoja.box(min(sitio(0), sitio(valor)), y-alto_barra/2, abs(sitio(valor)-sitio(0)), alto_barra, color, 3)
        else:
            hoja.dot(sitio(0), y, 5, color)
        hoja.text(636, y+7, cifra(valor), 21, color, w=80)
    hoja.line(sitio(0), 63, sitio(0), 230, gris, 2)
    if umbral is not None:
        x = sitio(umbral)
        for y in range(63, 229, 11):
            hoja.line(x, y, x, y+5, tinta, 3)


def bandas(hoja, encabezado, intervalos, nota, umbral=None):
    """Rangos horizontales proporcionales. El punto señala el centro."""
    iniciar(hoja, encabezado, nota)
    bajo = min(a for _, a, _ in intervalos)
    alto = max(b for _, _, b in intervalos)

    def posicion(valor):
        return 224 + (valor-bajo)*395/(alto-bajo)

    paso = 166/len(intervalos)
    if umbral is not None:
        x = posicion(umbral)
        for y in range(63, 230, 10):
            hoja.line(x, y, x, y+4, rojo, 2)
    for indice, (nombre, a, b) in enumerate(intervalos):
        y = 75 + paso*(indice+.5)
        color = tonos[indice]
        hoja.text(161, y+7, nombre, 21, tinta, w=130, align='end')
        hoja.line(184, y, 666, y, claro, 2)
        hoja.line(posicion(a), y, posicion(b), y, color, 6)
        for valor in (a, b):
            x = posicion(valor)
            hoja.line(x, y-6, x, y+6, color, 3)
            hoja.box(x-36, y-31, 72, 22, blanco, 4)
            hoja.text(x, y-12, cifra(valor), 19, tinta, w=84)
        hoja.dot(posicion((a+b)/2), y, 7, color, blanco, 2)
        if len(intervalos) == 1:
            etiqueta = 'Centro ' + cifra((a+b)/2) + ' ± ' + cifra((b-a)/2)
            hoja.text(posicion((a+b)/2), y+41, etiqueta, 22, tinta)


def pares(hoja, encabezado, registros, nota):
    """Dos lecturas por categoría con escala común y leyenda al pie."""
    iniciar(hoja, encabezado, nota)
    paso = 175 / len(registros)
    escala = 350 / max(max(a, b) for _, a, b in registros)
    for indice, (nombre, a, b) in enumerate(registros):
        medio = 62 + paso*(indice+.5)
        hoja.text(188, medio+7, nombre, 21, tinta, w=152, align='end')
        for j, valor in enumerate((a, b)):
            y = medio + (2*j-1)*12
            hoja.line(211, y, 565, y, claro, 2)
            if valor:
                hoja.box(211, y-8, valor*escala, 16, tonos[j], 2)
            hoja.text(623, y+6, cifra(valor), 19, tonos[j], w=95)
    hoja.line(211, 63, 211, 232, gris, 2)


def tarjetas(hoja, encabezado, datos, nota):
    iniciar(hoja, encabezado, nota)
    paso = 644 / len(datos)
    for indice, (titulo, valor, explicacion) in enumerate(datos):
        x = 38 + paso*(indice+.5)
        hoja.box(x-paso/2+6, 65, paso-12, 161, fondos[indice], 16)
        hoja.text(x, 101, titulo, 23, tinta, w=paso-28)
        hoja.text(x, 153, valor, 32, tonos[indice], w=paso-27)
        hoja.text(x, 198, explicacion, 21, gris, w=paso-28)


def curva(hoja, encabezado, datos, maximo, nota, formas=None):
    """Ejes métricos para una o dos series. Los puntos son las observaciones."""
    iniciar(hoja, encabezado, nota)
    desde, hasta = datos[0][0], datos[-1][0]

    def x(valor):
        return 136 + 468*(valor-desde)/(hasta-desde)

    def y(valor):
        return 189 - 115*valor/maximo

    for marca in (0, maximo/2, maximo):
        hoja.line(99, y(marca), 639, y(marca), claro, 2)
        hoja.text(84, y(marca)+6, cifra(marca), 19, gris, w=54, align='end')
    for fila in datos:
        hoja.line(x(fila[0]), 70, x(fila[0]), 192, claro, 2)
        hoja.text(x(fila[0]), 222, cifra(fila[0]), 19, gris, w=80)
    hoja.line(99, 66, 99, 189, gris, 2)
    hoja.line(99, 189, 640, 189, gris, 2)
    for indice in reversed(range(len(datos[0])-1)):
        nuevos = [(x(f[0]), y(f[indice+1])) for f in datos]
        trazado = nuevos
        if formas:
            tramos = [desde + (hasta-desde)*i/60 for i in range(61)]
            trazado = [(x(t), y(formas[indice](t))) for t in tramos]
        for (a, b), (c, d) in zip(trazado, trazado[1:]):
            hoja.line(a, b, c, d, tonos[indice], 4)
        for a, b in nuevos:
            if indice:
                hoja.box(a-7, b-7, 14, 14, verde, 1, blanco, 1)
            else:
                hoja.dot(a, b, 6, azul, blanco, 1)


def oscilaciones(hoja, caso):
    if caso == 22:
        iniciar(hoja, 'Seis crestas en una sola captura · cm', '5 espacios en 40 cm · longitud media de 8 cm')
        hoja.line(71, 144, 649, 144, gris, 2)
        for paso in range(300):
            hoja.line(80+560*paso/300, 144-43*coseno(pi*paso/30),
                      80+560*(paso+1)/300, 144-43*coseno(pi*(paso+1)/30), azul, 4)
        for i in range(6):
            x = 80 + 112*i
            hoja.dot(x, 101, 6, verde, blanco, 1)
            hoja.text(x, 83, str(3+8*i), 21, tinta)
            if i:
                hoja.line(x-106, 217, x-6, 217, verde, 3)
                for extremo in (x-106, x-6):
                    hoja.line(extremo, 211, extremo, 223, verde, 3)
    else:
        iniciar(hoja, 'Dos desplazamientos opuestos en P · mm', 'A + B se mantiene en 0 en esta simulación')
        for i, etiqueta in enumerate(('A', 'B', 'A + B')):
            y = 87+58*i
            hoja.text(87, y+7, etiqueta, 21, tinta, w=94)
            hoja.line(167, y, 638, y, claro, 2)
            for paso in range(120):
                hoja.line(170+3.8*paso, y-(1 if not i else -1 if i == 1 else 0)*20*coseno(pi*paso/120),
                          170+3.8*(paso+1), y-(1 if not i else -1 if i == 1 else 0)*20*coseno(pi*(paso+1)/120), tonos[i], 4)
            for j in range(3):
                valor = ((4, 0, -4), (-4, 0, 4), (0, 0, 0))[i][j]
                x = 170+228*j
                hoja.dot(x, y-5*valor, 5, tonos[i])
                hoja.box(x+8, y-5*valor-12, 37, 25, blanco, 5)
                hoja.text(x+26, y-5*valor+6, cifra(valor), 18, tinta)


def indagacion_cuatro(clave):
    caso = int(clave)
    hoja = Lienzo((caso-1) % 5)
    hoja.box(19, 12, 682, 235, blanco, 18)
    if caso == 1:
        iniciar(hoja, 'Flecha media · carga común en ambos modelos', 'Reducción de la flecha media · 14 − 5 = 9 mm')
        for i, (nombre, valor) in enumerate((('Papel plano', 14), ('Con pliegues', 5))):
            x = 195+330*i
            caida = 5*valor
            hoja.text(x, 86, nombre, 21)
            for extremo in (x-123, x+123):
                hoja.box(extremo-13, 112, 26, 104, claro, 4)
            hoja.line(x-123, 112, x+123, 112, gris, 2)
            hoja.path(f'M{x-123} 112 Q{x} {112+2*caida} {x+123} 112', 'none', tonos[i], 5)
            hoja.line(x, 112, x, 112+caida, rojo, 3)
            hoja.text(x, 212, f'{valor} mm', 23, tonos[i])
    elif caso == 2:
        barras(hoja, 'Luz recibida por el sensor virtual · lx', [('Libre', 500), ('Marco vacío', 460), ('Con filtro', 345)], 'El filtro deja pasar 345 de 460 lx · 75 %')
    elif caso == 3:
        pares(hoja, 'Temperatura interior del aula · °C', [('Control', 24, 18), ('Aislada', 26, 23)], 'Arriba, inicio · abajo, cierre a los 30 min')
    elif caso == 4:
        pares(hoja, 'Deformación en cada lote · mm', [('Delgado', 12, 8), ('Grueso', 7, 5)], 'Arriba, habitual · abajo, pieza girada')
    elif caso == 5:
        barras(hoja, 'Ventaja de B sobre A según el turno · cm', [('A primero', 9), ('B primero', 1), ('Media', 5)], 'Misma resta en los dos órdenes · B − A')
    elif caso == 6:
        pares(hoja, 'Verificación del contador · pulsos conocidos', [('Bloque A', 10, 10), ('Bloque B', 10, 0)], 'Arriba, enviados · abajo, detectados')
    elif caso == 7:
        iniciar(hoja, 'Tiempo de uso del simulador · 45 min', 'Quedan seis pares nuevos de cinco minutos')
        x = 67
        for i, (nombre, minutos) in enumerate((('Preparar', 6), ('Ensayos', 30), ('Reserva', 5), ('Cierre', 4))):
            hoja.box(x, 76, 13*minutos, 48, tonos[i], 1)
            if i == 1:
                for j in range(1, 6):
                    hoja.line(x+65*j, 76, x+65*j, 124, blanco, 2)
            x += 13*minutos
            hoja.text(122+159*i, 171, nombre, 20, tonos[i], w=142)
            hoja.text(122+159*i, 211, f'{minutos} min', 24, tinta)
    elif caso == 8:
        iniciar(hoja, 'Posiciones compatibles con la lectura de 8,4 cm', 'Paso de 0,2 cm · cota de redondeo de 0,1 cm')
        hoja.box(222, 88, 276, 82, fondos[1], 7)
        hoja.line(56, 130, 664, 130, tinta, 3)
        for i in range(5):
            x = 84+138*i
            color = verde if i % 2 else azul
            hoja.line(x, 109, x, 151, color, 4)
            hoja.text(x, 202, cifra(8.2+i*.1), 22, color)
        hoja.text(360, 81, 'Límites conservadores', 19, verde)
    elif caso == 9:
        tarjetas(hoja, 'Longitud compatible al cambiar ambos bordes · mm', [('Mínima', '78 − 19', '59 mm'), ('Centro', '79 − 18', '61 mm'), ('Máxima', '80 − 17', '63 mm')], 'Dos bordes con ±1 mm · cota conjunta de 2 mm')
    elif caso == 10:
        bandas(hoja, 'Lecturas ante una marca de 100 mm', [('Originales', 101, 103), ('Corregidas', 99, 101)], 'El centro baja 2 mm y el rango se conserva', 100)
    elif caso == 11:
        curva(hoja, 'Visor en mm frente al patrón en mm', [(20, 22), (60, 66), (80, 88)], 100, 'Visor = 1,1 × patrón · resta variable')
    elif caso == 12:
        barras(hoja, 'Margen por periodo de oscilación · s', [('1 ciclo', .2), ('5 ciclos', .04), ('10 ciclos', .02)], 'Una ventana de inicio a cierre · margen de 0,2 s')
    elif caso == 13:
        bandas(hoja, 'Dos centros para cubrir la serie de 10 a 14 cm', [('11 ± 2', 9, 13), ('12 ± 2', 10, 14), ('11 ± 3', 8, 14)], 'La marca de 14 cm queda fuera de la primera banda', 14)
    elif caso == 14:
        bandas(hoja, 'Ventaja de B sobre A · extremos en cm', [('B menos A', 2, 8)], 'La cota inferior es 2 cm, no más de 2 cm', 2)
    elif caso == 15:
        bandas(hoja, 'Rapidez al cruzar la meta · m/s', [('Pista A', 5.9, 6.1), ('Pista B', 6, 6.2)], 'Los intervalos coinciden entre 6 y 6,1 m/s')
    elif caso == 16:
        iniciar(hoja, 'Balance de energía · 120 J en ambas pistas', '22 J pasan de energía mecánica a térmica')
        for i, fila in enumerate(((30, 90), (30, 68, 22))):
            x = 159
            y = 97 + 56*i
            hoja.text(148, y+6, ('Sin roce', 'Con roce')[i], 19, tinta, w=108, align='end')
            for j, valor in enumerate(fila):
                hoja.box(x, y-19, 4.2*valor, 38, tonos[j], 2)
                hoja.text(x+2.1*valor, y+7, str(valor), 22, blanco)
                x += 4.2*valor
        for j, nombre in enumerate(('Altura', 'Movimiento', 'Térmica')):
            hoja.text(155+202*j, 216, nombre, 20, tonos[j])
    elif caso == 17:
        tarjetas(hoja, 'Energía cinética dividida entre la masa', [('Móvil de 2 kg', '36 ÷ 2', '18 J/kg'), ('Móvil de 5 kg', '90 ÷ 5', '18 J/kg')], 'Con 18 J/kg ambos llegan a 6 m/s')
    elif caso == 18:
        curva(hoja, 'Velocidad en m/s frente al tiempo en s', [(0, 3, 0), (2, 5, 4), (4, 7, 8)], 8, 'Círculos A · cuadrados B · se cruzan a los 3 s')
    elif caso == 19:
        iniciar(hoja, 'Inicio de movimiento · modelo de caja virtual', 'El umbral es mayor de 16 N y como máximo 18 N')
        hoja.line(68, 147, 654, 147, gris, 3)
        for fuerza in range(10, 23, 2):
            x = 90+45*(fuerza-10)
            hoja.text(x, 194, f'{fuerza} N', 19, tinta)
            if fuerza in (10, 14, 16):
                hoja.box(x-9, 138, 18, 18, azul, 2)
            elif fuerza in (18, 22):
                hoja.dot(x, 147, 10, verde)
            else:
                hoja.dot(x, 147, 7, blanco, gris, 2)
        hoja.text(206, 91, 'Cuadrado · reposo', 19, azul)
        hoja.text(498, 91, 'Punto verde · avance', 19, verde)
        hoja.text(360, 229, 'Círculo vacío · sin ensayo', 18, gris)
    elif caso == 20:
        curva(hoja, 'Frenado en m frente a rapidez inicial en m/s', [(2, 4, 4), (3, 6, 9), (4, 8, 16)], 16, 'Círculos · regla lineal     Cuadrados · cuadrática', (lambda x: 2*x, lambda x: x*x))
    elif caso == 21:
        tarjetas(hoja, 'Comprobación de gravedad por periodo al cuadrado', [('4 m/s²', '4 × 3²', '36 m'), ('16 m/s²', '16 × 1,5²', '36 m')], 'La gravedad se cuadruplica y el periodo se reduce a la mitad')
    elif caso in (22, 24):
        oscilaciones(hoja, caso)
    elif caso == 23:
        tarjetas(hoja, 'Frecuencia por longitud en la misma cuerda', [('2 Hz', '1,5 m', '3 m/s'), ('3 Hz', '1 m', '3 m/s'), ('6 Hz', '0,5 m', '3 m/s')], 'En los tres ensayos una cresta recorre 9 m en 3 s')
    elif caso == 25:
        curva(hoja, 'Tiempo indicado en s frente a distancia en m', [(0, .02), (17, .07), (34, .12), (51, .17)], .2, 'Modelo ajustado · el visor añade 0,02 s')
    elif caso == 26:
        iniciar(hoja, 'Espejo plano · ángulos desde la normal', 'Incidencia de 35° · reflexión leída de 90° − 54° = 36°')
        hoja.line(88, 215, 632, 215, gris, 7)
        hoja.line(360, 63, 360, 215, gris, 2)
        hoja.arrow(360-130*tangente(radianes(35)), 85, 360, 215, azul, 4)
        hoja.arrow(360, 215, 360+130*tangente(radianes(36)), 85, verde, 4)
        hoja.text(184, 120, '35° al entrar', 20, azul)
        hoja.text(544, 120, '36° al salir', 20, verde)
        hoja.text(360, 70, 'Normal', 18, tinta)
        hoja.text(534, 202, '54° al espejo', 19, verde)
    elif caso == 27:
        iniciar(hoja, 'Altura de una flecha respecto del eje · cm', 'Las tres imágenes están invertidas · B conserva el tamaño')
        hoja.line(63, 131, 657, 131, gris, 2)
        for j, (etiqueta, valor) in enumerate((('Objeto', 4), ('A', -8), ('B', -4), ('C', -2))):
            x = 110+j*162
            hoja.text(x, 73, etiqueta, 19, tinta)
            hoja.arrow(x, 131, x, 131-10*valor, tonos[j], 4)
            hoja.text(x+43, 116 if valor > 0 else 165, cifra(valor), 22, tonos[j])
    elif caso == 28:
        bandas(hoja, 'Contraste rojo menos violeta · grados', [('Inicial', -.2, 1.4), ('Fino', .4, .8)], 'La banda fina excluye el cero', 0)
    elif caso == 29:
        barras(hoja, 'Anomalías de máxima · °C · noviembre de 2026', [('Huarmey', 8), ('Camay', 7.6), ('Campo de Marte', 7)], 'Senamhi · diferencia frente al promedio de 1991–2020')
    elif caso == 30:
        pares(hoja, 'Anomalías de temperatura · °C · noviembre de 2026', [('Reque', 7.3, 9), ('Campo de Marte', 7, 6.6)], 'Senamhi · arriba, máxima · abajo, mínima')
    elif caso == 31:
        barras(hoja, 'Anomalía de mínima · °C · noviembre de 2026', [('Reque', 9), ('Chazuta', -2.6), ('Isla Suana', -1.3)], 'Senamhi · hay desviaciones a ambos lados del cero')
    elif caso == 32:
        barras(hoja, 'Lluvia como porcentaje de la referencia local', [('La Oroya', 28.9), ('Pisac', 30.4), ('Urubamba', 64.9)], 'Noviembre de 2026 · cálculo con datos del Senamhi')
    elif caso == 33:
        barras(hoja, 'Total relativo de lluvia · % · noviembre de 2026', [('Jazán', 208.2), ('Chachapoyas', 179.9), ('El Palto', 156.2)], 'La línea marca el doble de la referencia · 200 %', 200)
    elif caso == 34:
        barras(hoja, 'Precipitación en Isla Suana · mm en noviembre', [('Histórico', 63.5), ('2025', 68.7), ('2026', 48.8)], 'INEI y Senamhi · 2026 frente al histórico, −23,1 %')
    elif caso == 35:
        barras(hoja, 'Estaciones de la vertiente del Titicaca · mm', [('Ilave', 72.9), ('Crucero', 49.4), ('Chuquibambilla', 206.3), ('Isla Suana', 48.8)], 'Noviembre de 2026 · media de los cuatro puntos, 94,35 mm', 94.35)
    elif caso == 36:
        pares(hoja, 'Lima · índice de radiación ultravioleta en mayo', [('2025', 4, 6), ('2026', 4, 7)], 'INEI · arriba, promedio · abajo, máximo')
    elif caso == 37:
        iniciar(hoja, 'Días con registro de PM2,5 · noviembre de 2026', 'Hay 11 fechas comunes · gris indica dato ausente')
        for i, nombre in enumerate(('Carabayllo', 'San Martín de Porres')):
            y = 111+i*77
            hoja.text(59, y-17, nombre, 20, tinta, align='start')
            for dia in range(1, 31):
                existe = dia != 2 if i == 0 else dia in (14, 20, 21, 22) or dia >= 24
                x = 60+(dia-1)*20
                hoja.box(x, y-7, 17, 23, tonos[i] if existe else claro, 2)
                if dia == 1 or dia % 5 == 0:
                    hoja.text(x+8.5, y+36, str(dia), 17, gris)
    elif caso == 38:
        bandas(hoja, 'Ozono total · promedios en unidades Dobson', [('Nov. 2025', 244.15, 244.25), ('Nov. 2026', 243.85, 243.95)], 'Marcapomacocha · solo se acota el redondeo')
    elif caso == 39:
        tarjetas(hoja, 'Rímac · variación de turbiedad media en setiembre', [('Valores visibles', '19,1 a 36,6', 'Cálculo · 91,6 %'), ('Ejemplo hipotético', '19,10 a 36,61', 'Cálculo · 91,7 %')], 'Valores en UNT · el segundo par ilustra una posibilidad')
    elif caso == 40:
        iniciar(hoja, 'Inventario de 2026 · 20 cordilleras evaluadas', '12 de 20 cordilleras en condición crítica · 60 %')
        for i in range(20):
            x = 108+56*(i % 10)
            y = 88+49*(i//10)
            color = rojo if i < 12 else morado if i < 19 else verde
            hoja.path(f'M{x-23} {y+16} l23 -34 l23 34 Z', color)
            hoja.path(f'M{x-9} {y-4} l9 -14 l9 14 Z', blanco)
        for j, texto in enumerate(('12 críticas', '7 en alerta', '1 estable')):
            hoja.text(157+j*203, 209, texto, 21, (rojo, morado, verde)[j])
    elif caso == 41:
        iniciar(hoja, 'CONIDA · priorización informada en noviembre de 2026', '536 de 1700 puntos · cerca del 31,53 %')
        hoja.box(62, 89, 596, 51, claro, 2)
        hoja.box(62, 89, 596*536/1700, 51, azul, 2)
        hoja.text(156, 123, '536', 25, blanco)
        hoja.text(453, 123, '1164', 25)
        hoja.text(156, 188, 'Priorizados', 20, azul)
        hoja.text(453, 188, 'Resto de la lista', 20, gris)
    elif caso == 42:
        pares(hoja, 'Lluvia simulada en intervalos de una hora · mm', [('Hora 1', 3, 5), ('Hora 2', 6, 4), ('Hora 3', 5, 5)], 'Arriba, pluviómetro · abajo, radar')
    elif caso == 43:
        pares(hoja, 'Copal Sacha · ejemplo simulado de temperatura en °C', [('7 h', 22, 23), ('13 h', 28, 33), ('19 h', 24, 24)], 'Arriba, con cobertura · abajo, zona despejada')
    elif caso == 44:
        iniciar(hoja, 'Modelo de cobertura · 80 celdas comunes por fecha', 'Verde, cobertura densa · gris, fuera del contraste')
        for j, ocupadas in enumerate((60, 44)):
            for i in range(100):
                color = verde if i < ocupadas else '#f5d69e' if i < 80 else claro
                hoja.box(80+318*j+16*(i % 10), 65+16*(i//10), 14, 14, color, 1)
            hoja.text(298+318*j, 122, ('Inicio', 'Final')[j], 19)
            hoja.text(298+318*j, 166, ('75 %', '55 %')[j], 25, verde)
    elif caso == 45:
        tarjetas(hoja, 'Cambio anual · referencia hipotética de 1600 mm', [('−5 %', '1520 mm', '80 mm menos'), ('Referencia', '1600 mm', 'Ejemplo'), ('+5 %', '1680 mm', '80 mm más')], 'El rango anual no señala la lluvia de una semana')
    elif caso == 46:
        iniciar(hoja, 'Dos equipos clasifican 20 escenas de cielo', 'Diagonal verde · 8 + 7 = 15 coincidencias de 20')
        for i, categoria in enumerate(('Parcial', 'Nublado')):
            hoja.text(339+192*i, 91, 'B · '+categoria, 20, tinta)
            hoja.text(211, 137+58*i, 'A · '+categoria, 20, tinta, align='end', w=175)
            for j in (0, 1):
                color = verde if i == j else morado
                hoja.box(247+192*j, 103+58*i, 184, 50, fondos[1 if i == j else 2], 6)
                hoja.text(339+192*j, 137+58*i, str(((8, 1), (4, 7))[i][j]), 26, color)
    elif caso == 47:
        pares(hoja, 'Semanas acertadas · dos pronósticos simulados', [('Regla simple', 16, 0), ('Modelo', 13, 3)], 'Arriba, secas · abajo, lluviosas · mismo total de 16')
    elif caso == 48:
        iniciar(hoja, 'Dos registros simulados · seis ventanas de tiempo', 'Coincidencias en 2 y 5 · dos de las cuatro ventanas activas')
        for i in range(6):
            x = 175+i*83
            hoja.text(x, 86, str(i+1), 20)
            if i in (1, 4):
                hoja.box(x-34, 97, 68, 128, fondos[2], 9)
            for j, activos in enumerate(((1, 2, 5), (2, 4, 5))):
                y = 130+61*j
                hoja.dot(x, y, 17, tonos[j] if i+1 in activos else claro)
        hoja.text(89, 138, 'A', 23, azul)
        hoja.text(89, 199, 'B', 23, verde)
    elif caso == 49:
        iniciar(hoja, 'Ejemplo de 60 min · franjas blancas sin registro', 'Corte común de 4 min · 43 min con ambas señales')
        for j, (inicio, final) in enumerate(((12, 24), (20, 29))):
            y = 88+56*j
            hoja.text(74, y+23, ('A', 'B')[j], 22, tonos[j])
            for a, b in ((0, inicio), (final, 60)):
                hoja.box(110+9*a, y, 9*(b-a), 31, tonos[j], 2)
            hoja.box(110+9*inicio, y, 9*(final-inicio), 31, blanco, 1, gris, 1)
        for i in (0, 12, 20, 24, 29, 40, 50, 60):
            hoja.line(110+9*i, 184, 110+9*i, 191, gris, 2)
            hoja.text(110+9*i, 215, str(i), 17, tinta)
    elif caso == 50:
        bandas(hoja, 'Contraste entre métodos · mm', [('Tolerancia', -1, 1), ('Inicial', -.1, 1.3), ('Mejorado', .3, .9)], 'La banda mejorada queda dentro de la tolerancia', 1)
    elif caso == 51:
        pares(hoja, 'Aciertos por tipo de imagen · %', [('Nítidas', 90, 100), ('Borrosas', 40, 50), ('Total', 85, 55)], 'Arriba, método A · abajo, método B')
    elif caso == 52:
        bandas(hoja, 'Lecturas de dos equipos · mm', [('Equipo A', 19.9, 20.1), ('Equipo B', 20.7, 20.9)], 'Rangos de 0,2 mm · separación entre medias de 0,8 mm')
    elif caso == 53:
        barras(hoja, 'Media del tiempo con y sin la pausa · s', [('Original', 7), ('Con repetición', 4.5)], '15 s con pausa documentada · 5 s en el nuevo ensayo')
    elif caso == 54:
        barras(hoja, 'Iluminación en lux · barras desde cero', [('A', 98), ('B', 102)], 'Aumento de 4 lx sobre 98 lx · aproximadamente 4,08 %')
    elif caso == 55:
        bandas(hoja, 'Ganancia de sombra y objetivo · m²', [('Ganancia', 21, 29)], 'Hasta en el extremo inferior se supera la meta de 20 m²')
    elif caso == 56:
        bandas(hoja, 'Reducción de la oscilación térmica · °C', [('Reducción', 2.7, 4.1)], 'La línea marca la meta de 3 °C · queda dentro del margen', 3)
    else:
        raise ValueError('Código de indagación no registrado')
    return hoja.out()
