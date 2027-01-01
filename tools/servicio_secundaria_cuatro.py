"""Esquemas didácticos de discernimiento y servicio para cuarto de secundaria."""
from math import pi, cos, sin
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, rojo, verde, oro, violeta, gris, cielo, agua,
    menta, arena, rosa, lila, madera, oscuro, linea, naranja, texto,
)

papel = '#fff7e4'
marino = '#164565'
terracota = '#af4725'
selva = '#126354'
ocre = '#d69731'
lavanda = '#7253ab'
claro = '#e7edf4'
tonos = [azul, selva, madera, lavanda]


def leyenda(d, valor, y=165, x=100, color=tinta, tamano=18, ancho=182):
    texto(d, x, y, valor, ancho, color, tamano)


def visto(d, x, y, color=selva, r=10):
    d.path(f'M{x-r} {y} l{.7*r} {.7*r} l{1.45*r} {-1.6*r}', 'none', color, max(3, r*.38))


def persona(d, x, y, color=marino, r=13):
    d.dot(x, y-r, r*.78, color)
    d.path(f'M{x-1.3*r} {y+1.6*r} Q{x-r*1.28} {y} {x} {y} T{x+1.3*r} {y+1.6*r} Z', color)


def dialogo(d, palabra, x=100, y=65, w=156, color=cielo, letra=tinta, tamano=21):
    d.path(f'M{x-w*.36} {y+19} l-4 23 l28 -24 Z', color)
    d.box(x-w/2, y-28, w, 55, color, 16)
    leyenda(d, palabra, y+7, x, letra, tamano, w-9)


def personas(d, n, colores=None, y=100, paso=40, r=12):
    for j in range(n):
        persona(d, 100+paso*(j-(n-1)/2), y, colores[j] if colores else tonos[j%4], r)


def serie(d, n, activos, columnas=4, color=selva, extra=0, ancho=155, alto=103, centro=79):
    filas = (n+columnas-1)//columnas
    paso = min(ancho/(columnas-.12), alto/(filas-.12))
    for j in range(n):
        x = 100+(j%columnas-(columnas-1)/2)*paso
        y = centro+(j//columnas-(filas-1)/2)*paso
        c = color if j < activos else (ocre if j < activos+extra else claro)
        d.box(x-paso*.4, y-paso*.4, paso*.8, paso*.8, c, paso*.19)


def ficha(d, numero, mensaje, color=marino, tamano=40):
    d.box(24, 17, 152, 115, papel, 10, color, 3)
    d.box(24, 17, 152, 29, color, 8)
    for x in [52, 148]:
        d.line(x, 11, x, 28, gris, 7)
    leyenda(d, numero, 103, 100, color, tamano, 138)
    leyenda(d, mensaje)


def libro(d, x=100, y=73, cruz=False, ancho=150, alto=81):
    a, b = ancho/2, alto/2
    for s in [-1, 1]:
        d.path(f'M{x} {y-b+9} Q{x+s*a*.6} {y-b-8} {x+s*a} {y-b} v{alto} Q{x+s*a*.6} {y+b-7} {x} {y+b+9} Z', papel, madera, 3)
        for j in range(3):
            if cruz and s < 0:
                continue
            yy = y-b*.47+j*b*.5
            d.line(x+s*a*.22, yy+4, x+s*a*.78, yy, marino, 3)
    if cruz:
        d.line(x-a*.46, y-b*.5, x-a*.46, y+b*.55, terracota, 5)
        d.line(x-a*.68, y-b*.18, x-a*.24, y-b*.18, terracota, 5)


def barras(d, valores, etiquetas, maximo, colores=tonos):
    paso = 177/len(valores)
    for j, (xv, nombre) in enumerate(zip(valores, etiquetas)):
        color = colores[j%len(colores)]
        x = 11.5+paso*(j+.5)
        y = 134-94*xv/maximo
        d.box(x-paso*.32, y, paso*.64, 134-y, color, 5)
        leyenda(d, xv, y-8, x, color, 21)
        leyenda(d, nombre, 160, x, tinta, 16, paso-4)
    d.line(12, 134, 188, 134, linea, 3)


def tiempo(d, cifras, total, etiquetas, colores=tonos, y=90):
    x = 14
    for j, v in enumerate(cifras):
        ancho = 172*v/total
        d.box(x, y-21, ancho-1, 42, colores[j], 4)
        leyenda(d, etiquetas[j], y+7, x+ancho/2, blanco, 20, ancho-4)
        x += ancho


def camino(d, n, activo, y=85, fondo=selva):
    d.line(25, y, 175, y, linea, 4)
    for k in range(n):
        x = 25+150*k/(n-1)
        d.dot(x, y, 12, fondo if k < activo else claro, fondo, 2)
        if k < activo:
            visto(d, x, y, blanco, 6)


def lista(d, textos, fondo=cielo, claves=()):
    cantidad = len(textos)
    paso = min(51, 156/cantidad)
    for j, t in enumerate(textos):
        y = 88+paso*(j-(cantidad-1)/2)
        d.box(9, y-paso*.44, 182, paso*.88, menta if j in claves else fondo, 8)
        if j in claves:
            visto(d, 31, y, selva, 8)
        elif claves:
            d.dot(31, y, 9, blanco, gris, 2)
        leyenda(d, t, y+6, 111 if claves else 100, tinta, 18, 132 if claves else 164)


def aviso(d, t, texto, fondo=arena, color=madera):
    d.box(17, 11, 166, 109, fondo, 5, color, 3)
    d.line(100, 121, 100, 135, color, 6)
    d.line(73, 135, 127, 135, color, 6)
    leyenda(d, t, 78, 100, color, 26, 150)
    leyenda(d, texto)


def charla(d, frase, numero=2, color=cielo):
    dialogo(d, frase, y=52, w=180, color=color)
    personas(d, numero, y=126, paso=53 if numero < 4 else 42, r=14)


def casita(d, nombre, templo=False):
    d.box(45, 77, 110, 55, arena, 3, madera, 2)
    d.path('M24 77 L100 21 L176 77 Z', marino)
    d.box(83, 93, 34, 39, madera, 4)
    if templo:
        d.box(55, 91, 16, 27, blanco, 8)
        d.box(129, 91, 16, 27, blanco, 8)
        d.line(100, 5, 100, 32, terracota, 5)
        d.line(89, 14, 111, 14, terracota, 5)
    leyenda(d, nombre)


def reloj(d, hora, minuto, nombre):
    d.dot(100, 75, 62, papel, marino, 3)
    for k in range(12):
        angulo = k*pi/6
        d.dot(100+53*sin(angulo), 75-53*cos(angulo), 3, marino)
    for a, largo, c in [((hora+minuto/60)*pi/6, 30, marino), (minuto*pi/30, 46, terracota)]:
        d.line(100, 75, 100+largo*sin(a), 75-largo*cos(a), c, 6)
    d.dot(100, 75, 6, marino)
    leyenda(d, nombre)


def reparto(d, total, parte, titulo, columnas=5, color=selva, extra=0):
    serie(d, total, parte, columnas, color, extra)
    leyenda(d, titulo)


def marcador(d, numero, nombre, color=selva):
    d.dot(100, 74, 57, papel, color, 5)
    leyenda(d, numero, 87, 100, color, 38, 97)
    leyenda(d, nombre)


def alternar(d, textos, orden):
    for j, item in enumerate(textos):
        color = (azul, selva, lavanda)[j]
        x = 100+(j-1)*63
        d.box(x-28, 50, 56, 73, color if j == orden else claro, 7)
        leyenda(d, item, 94, x, blanco if j == orden else tinta, 19, 49)
        if j == orden:
            visto(d, x, 25, color)
    leyenda(d, f'Paso {orden+1}')


def criterios(d, n, i):
    if n == 1:
        reparto(d, 19, (19, 16, 16)[i], ('19 solicitudes', '16 lugares', 'Faltan 3')[i], 5, azul if i == 0 else selva, 3 if i == 2 else 0)
    elif n == 2:
        if not i:
            reparto(d, 8, 8, '8 quieren lectura', 4)
        elif i == 1:
            charla(d, 'Cierra antes', 3, arena)
        else:
            ficha(d, '1 tarde', 'Probar el horario', selva)
    elif n == 3:
        if not i:
            marcador(d, 90, 'Minutos por semana')
        else:
            a, b = ((50, 20), (80, 30))[i-1]
            tiempo(d, (a, b), 110, (a, b), (marino, selva if i == 1 else terracota))
            x = 14+172*90/110
            d.line(x, 48, x, 65, tinta, 3)
            d.line(x, 116, x, 130, tinta, 3)
            leyenda(d, '90', 40, x)
            leyenda(d, ('70 min', '110 min')[i-1])
    elif n == 4:
        if i < 2:
            barras(d, (2-i, i), ('Azul', 'Verde'), 2)
        else:
            lista(d, ['Corregir', 'Confirmar', 'Avisar'], claves=(0, 1, 2))
    elif n == 5:
        if i == 2:
            camino(d, 2, 2)
            leyenda(d, 'Dos martes')
        else:
            lista(d, ['Martes', 'Jueves'], claves=((0, 1) if not i else (0,)))
    else:
        reloj(d, 5 if i < 2 else 6, (15, 30, 0)[i], ('5:15 p. m.', '5:30 p. m.', '6:00 p. m.')[i])


def fiesta(d, n, i):
    if n == 7:
        if not i:
            d.box(56, 20, 88, 119, menta, 3, marino, 4)
            d.box(91, 100, 18, 42, blanco, 2)
            d.arrow(100, 145, 100, 43, selva, 6)
        elif i == 1:
            for a in range(3):
                for b in range(4):
                    x, y = 22+42*b, 24+38*a
                    d.box(x, y, 29, 26, cielo if a or b in (0, 3) else blanco, 3, marino, 2)
                    if not a and b in (1, 2):
                        visto(d, x+15, y+13, selva, 7)
            leyenda(d, '2 espacios libres')
        else:
            charla(d, '¿Una pregunta?', 3)
    elif n == 8:
        if not i:
            for j in range(3):
                y = 45+32*j
                d.path(f'M38 {y} H162 l-16 24 H54 Z', (menta, arena, cielo)[j], marino, 3)
            leyenda(d, 'Recipientes')
        elif i == 1:
            charla(d, 'Faltan turnos', 2, arena)
        else:
            lista(d, ['Turno', 'Responsable', 'Confirmación'], menta)
    elif n == 9:
        cifras = ((8, 19, 3), (4, 4, 4), (8, 10, 12))[i]
        tiempo(d, cifras, sum(cifras), cifras, (marino, lavanda, selva))
        leyenda(d, ('3 min libres', '3 mesas', '30 minutos')[i], 39)
        leyenda(d, ('Se requieren 12', '4 min cada una', '12 para escuchar')[i])
    elif n == 10:
        if not i:
            persona(d, 100, 47, marino, 18)
            serie(d, 6, 6, 6, marino, centro=113)
            leyenda(d, '60 minutos')
        elif i == 1:
            for x, c in zip((41, 100, 159), tonos):
                persona(d, x, 50, c, 16)
                for k in [-1, 1]:
                    d.box(x+12*k-10, 92, 20, 20, c, 3)
                leyenda(d, 20, 144, x, c)
        else:
            marcador(d, 40, 'Minutos liberados')
    elif n == 11:
        lista(d, ['Plaza', 'Aviso', 'Objetos'], claves=range(i+1))
    else:
        if not i:
            libro(d, cruz=True)
            leyenda(d, 'Pausa voluntaria')
        elif i == 1:
            for j in range(4):
                dialogo(d, '?', 58+84*(j%2), 39+77*(j//2), 69, (arena, menta, lila, cielo)[j])
        else:
            lista(d, ['Asunto', 'Responsable', 'Plazo'], menta)


def familia(d, n, i):
    if n == 13:
        leyenda(d, ('Lectura', 'Silencio', 'Otra sala')[i], 32)
        for j, hora in enumerate(('3 a 4', '4 a 5', '5 a 6')):
            x = 39+j*61
            color = (azul if not i else selva if i == 2 else lavanda) if j >= 2 or not i else claro
            d.box(x-29, 54, 58, 59, color, 5)
            leyenda(d, hora, 90, x, blanco if color != claro else marino, 17, 54)
        leyenda(d, ('Tres horas', 'Desde las 5', 'Última hora')[i])
    elif n == 14:
        if not i:
            casita(d, 'Reunión aparte')
        else:
            ficha(d, ('Mié.', 'Vie.')[i-1], ('Llamada', 'Visita adulta')[i-1], tonos[i])
    elif n == 15:
        if not i:
            lista(d, ['Noticia A', 'Noticia B', 'Noticia C'], claves=[1])
        elif i == 1:
            libro(d)
            leyenda(d, 'Lectura en voz alta')
        else:
            charla(d, '¿Qué opinan?', 3, menta)
    elif n == 16:
        if not i:
            dialogo(d, 'Gracias', y=53, color=menta)
            personas(d, 3, y=131)
        elif i == 1:
            lista(d, ['Escuela', 'Horario', 'Movilidad'], rosa)
        else:
            for j in range(3):
                libro(d, 100, 29+47*j, ancho=87, alto=29)
            leyenda(d, '3 talleres')
    elif n == 17:
        if not i:
            tiempo(d, [1, 1], 2, ['2 a 3', '3 a 4'])
            leyenda(d, 'Descanso de Elena')
        else:
            dialogo(d, 'Consultas', y=38)
            personas(d, 2, y=121, paso=85)
            d.arrow(100, 73, 67 if i == 1 else 133, 95, terracota if i == 1 else selva, 5)
            for x, nombre in ((57, 'Elena'), (143, 'Mario')):
                leyenda(d, nombre, x=x, tamano=16)
    else:
        reparto(d, 4, (4, 1, 3)[i], ('4 avisos', '1 urgente', '3 esperan')[i], 2, (marino, terracota, selva)[i])


def escuela(d, n, i):
    if n == 19:
        reparto(d, 10, (10, 9, 9)[i], ('10 inicios', '9 terminan', '1 sin terminar')[i], 5, marino if i == 0 else selva, 1 if i == 2 else 0)
    elif n == 20:
        if not i:
            for j in range(2):
                d.dot(60+80*j, 74, 31, (selva, terracota)[j])
            leyenda(d, '¿Qué significa?')
        elif i == 1:
            aviso(d, 'Abierta', 'Biblioteca', menta, selva)
        else:
            aviso(d, 'Suspendido', 'Encuentro de patio', rosa, terracota)
    elif n == 21:
        if not i:
            marcador(d, 76, 'Solicitudes')
        elif i == 1:
            barras(d, (34, 4), ('Recreo', 'Trabajo'), 36)
        else:
            tiempo(d, [76, 38], 114, [76, 38])
            leyenda(d, '114 solicitudes')
            leyenda(d, '2/3 y 1/3', y=38)
    elif n == 22:
        if i < 2:
            reparto(d, 4, 4 if i == 0 else 2, '20 minutos' if i == 0 else '10 minutos', 4, azul if i == 0 else selva)
            leyenda(d, '5 min por bloque', y=32, tamano=16)
        else:
            lista(d, ['Caso', 'Parejas', 'Revisión'], claves=(0, 1, 2))
    elif n == 23:
        if not i:
            libro(d, cruz=True)
            leyenda(d, 'Santiago 1,22')
        elif i == 1:
            ficha(d, 'Feria', 'Propuesta del grupo')
        else:
            lista(d, ['Referencia', 'Idea propia', 'Ayuda usada'], claves=(0, 1, 2))
    else:
        if not i:
            d.dot(100, 77, 61, rosa, terracota, 4)
            d.box(66, 44, 68, 68, terracota, 5)
            leyenda(d, 'Sin reenvíos')
        elif i == 1:
            d.path('M100 16 L168 40 Q167 110 100 143 Q33 110 32 40 Z', menta, selva, 4)
            persona(d, 100, 75, selva, 24)
            leyenda(d, 'Apoyo adulto')
        else:
            charla(d, 'Sin presiones', 2, menta)


def sinodo(d, n, i):
    if n == 25:
        if i < 2:
            for j in range(3):
                c = arena if i and j == 2 else menta
                d.box(14, 14+53*j, 172, 43, c)
                leyenda(d, 'Mensual' if not i else ('Mañana' if j < 2 else 'Revisar'), 42+53*j)
        else:
            charla(d, '¿Qué hora?', 3)
    elif n == 26:
        reparto(d, 20, (20, 12, 8)[i], ('20 invitaciones', '12 recibidas', '8 asistentes')[i], 5, tonos[i])
    elif n == 27:
        if i < 2:
            aviso(d, ('Jueves', 'Viernes')[i], ('Cartel', 'Hoja interna')[i], (cielo, lila)[i], (marino, lavanda)[i])
        else:
            ficha(d, '?', 'Verificar el día', madera)
    elif n == 28:
        lista(d, ['Fecha 1', 'Fecha 2', 'Fecha 3', 'Fecha 4'] if i < 2 else ['Jornada 1', 'Jornada 2'], claves=range(4 if not i else 2))
    elif n == 29:
        valores = (60, 15, 45)
        tiempo(d, valores, 120, valores, [selva if j == i else gris for j in range(3)])
        leyenda(d, ('0 a 60 min', '60 a 75 min', '75 a 120 min')[i])
        leyenda(d, '120 minutos', y=33)
    else:
        camino(d, 3, i+1)
        leyenda(d, ('Consulta', 'Autorización', 'Memoria')[i])
        leyenda(d, ('Se propone', 'Se programa', 'Se realizó')[i], y=35)


def justicia(d, n, i):
    if n == 31:
        if not i:
            aviso(d, 'Recuerdos', 'Primer diseño')
        elif i == 1:
            libro(d)
            leyenda(d, 'Archivo público')
        else:
            charla(d, 'Revisemos', 3, menta)
    elif n == 32:
        if not i:
            ficha(d, '2024', 'Mayo')
        elif i == 1:
            leyenda(d, 'Más de', 39)
            leyenda(d, '50 000', 99, color=selva, tamano=40)
            leyenda(d, 'Personas atendidas', y=146)
        else:
            lista(d, ['Sede', 'Cobertura', 'Vigencia'], arena)
    elif n == 33:
        if i < 2:
            reparto(d, 18, (18, 12)[i], ('18 pedidos', '12 pedidos')[i], 6, tonos[i])
            if i:
                leyenda(d, '2 capacitaciones', y=23)
        else:
            charla(d, '¿Cómo se hace?', 2)
    elif n == 34:
        if i < 2:
            lista(d, ('Fibra', 'Tejido') if not i else ('Confección', 'Venta'), arena, (0, 1) if i else ())
        else:
            reparto(d, 4, 2, '2 de 4 con datos', 4)
    elif n == 35:
        if not i:
            d.dot(104, 78, 31, oro, ocre, 3)
            for j in range(8):
                a = j*pi/4
                d.line(104+42*sin(a), 78-42*cos(a), 104+60*sin(a), 78-60*cos(a), ocre, 5)
            leyenda(d, 'Sin protección')
        elif i == 1:
            casita(d, 'Por revisar')
        else:
            aviso(d, 'Pendiente', 'Esperar autorización')
    else:
        barras(d, ((6, 4), (10, 0), (6, 4))[i], ('A', 'B'), 10, (marino, selva) if not i else (terracota, gris) if i == 1 else (azul, lavanda))


def arbol(d, x, y, r=28):
    d.box(x-r*.17, y, r*.34, 2*r, madera, 3)
    d.dot(x, y, r, selva)
    d.dot(x-r*.61, y+r*.38, r*.65, selva)
    d.dot(x+r*.61, y+r*.38, r*.65, verde)


def casa(d, n, i):
    if n == 37:
        if not i:
            barras(d, [60, 40], ('Papel', 'Panel'), 60)
        else:
            reparto(d, 12, 6, '30 de 60' if i == 1 else '30 + 30 = 60', 6, marino, 6 if i == 2 else 0)
            leyenda(d, '5 por cuadro', y=28, tamano=16)
    elif n == 38:
        ficha(d, ('225', '92,5', '132,5')[i], ('kg en abril', 'kg en mayo', 'kg de diferencia')[i], tonos[i])
    elif n == 39:
        if i < 2:
            reparto(d, 12, 12 if i == 0 else 0, '12 viajes extra' if not i else '0 viajes extra', 4, terracota)
        else:
            d.path('M57 21 L77 13 Q100 43 123 13 L143 21 L185 58 L158 87 L142 73 V140 H58 V73 L42 87 L15 58 Z', cielo, marino, 3)
            visto(d, 100, 78, selva, 21)
            leyenda(d, 'Verificar el uso')
    elif n == 40:
        numeros = ((7, 5, 3), (4, 2), (5, 4, 4, 2))[i]
        tiempo(d, numeros, sum(numeros), numeros)
        leyenda(d, ('Alta y media usan 12', 'Baja y reserva', 'Suman 15 fichas')[i], y=34)
        leyenda(d, ('Quedan 3', 'Se requieren 6', '5 + 4 + 4 + 2')[i])
    elif n == 41:
        if not i:
            charla(d, 'Conversar', 2)
        elif i == 1:
            d.dot(100, 78, 45, 'none', madera, 9)
            d.box(47, 70, 106, 69, arena, 11, madera, 3)
            d.dot(100, 98, 10, marino)
            d.line(100, 98, 100, 115, marino, 8)
            leyenda(d, 'Uso reservado')
        else:
            libro(d)
            leyenda(d, 'Guía pública')
    else:
        if not i:
            d.line(46, 127, 155, 18, selva, 8)
            for x, y in [(71, 100), (104, 68), (136, 38)]:
                d.oval(x-18, y-12, 24, 11, selva)
                d.dot(x+9, y+10, 10, "#64852c")
                d.dot(x+26, y+8, 10, "#8bae41")
            leyenda(d, 'Frutos')
        elif i == 1:
            for x, y, r in [(44, 67, 31), (102, 76, 26), (155, 64, 32)]:
                arbol(d, x, y, r)
            leyenda(d, 'Alto Mayo')
        else:
            charla(d, '¿Quién decide?', 3, menta)


def sociedad(d, n, i):
    if n == 43:
        reparto(d, 30, (14, 12, 4)[i], ('14 preferencias', '12 preferencias', '4 por decidir')[i], 6, tonos[i])
    elif n == 44:
        if not i:
            charla(d, '¿Qué horario?', 2)
        elif i == 1:
            ficha(d, 'Pausa', 'Sin cita confirmada', madera)
        else:
            aviso(d, 'Consultas', 'Canal disponible', menta, selva)
    elif n == 45:
        if i < 2:
            ficha(d, 'S/ 0' if not i else 'S/ 10', 'Comunicado' if not i else 'Cobro inventado', selva if not i else terracota)
        else:
            lista(d, ['No pagar', 'No enviar datos', 'Avisar'], claves=[0, 1, 2])
    elif n == 46:
        if not i:
            ficha(d, 'Hora', 'Verificar programa')
        elif i == 1:
            d.box(19, 19, 162, 119, cielo, 6)
            d.box(127, 28, 45, 48, menta, 6, selva, 2)
            d.path('M37 121 H87 V51', 'none', marino, 6)
            d.arrow(87, 51, 116, 51, marino, 5)
            leyenda(d, 'Sala', 58, 149, tamano=15, ancho=37)
            leyenda(d, 'Indicar ubicación')
        else:
            charla(d, 'Pedir apoyo', 2)
    elif n == 47:
        dialogo(d, ('Si hay apoyo', 'Apoyará', 'Si se confirma')[i], y=46, w=174, color=(cielo, rosa, menta)[i])
        d.box(23, 107, 154, 45, claro, 4)
        leyenda(d, 'Dos tardes', y=136)
    else:
        if not i:
            personas(d, 3, y=78, paso=56, r=17)
            leyenda(d, '3 colectivos')
        elif i == 1:
            ficha(d, 2, 'Tardes de lectura')
        else:
            charla(d, 'A elección', 3, menta)


def proyecto(d, n, i):
    if n == 49:
        v = (9, 6, 3)[i]
        reparto(d, 18, v, f'{v} de 18', 6, tonos[i])
    elif n == 50:
        if not i:
            casita(d, 'Pregunta personal')
        elif i == 1:
            dialogo(d, 'Pausa', 100, 48, 104, lila, tamano=24)
            personas(d, 3, y=122)
            leyenda(d, 'Dejar tiempo')
        else:
            casita(d, 'Compartir la revisión', True)
    elif n == 51:
        if not i:
            reparto(d, 4, 4, '4 fechas deseadas', 4, marino)
        else:
            lista(d, ['Sábado 1', 'Sábado 2', 'Sábado 3', 'Sábado 4'], fondo=claro if i == 1 else arena, claves=[0, 1])
    elif n == 52:
        if i < 2:
            reparto(d, 18, (15, 3)[i], '15 orales' if not i else '3 ilustradas', 6, tonos[i])
        else:
            lista(d, ['Motivo', 'Pista del relato'], claves=[0, 1])
    elif n == 53:
        if i < 2:
            barras(d, ((24, 22), (12, 16))[i], ('Día 1', 'Día 2'), 24 if not i else 18)
        else:
            charla(d, '¿Pude elegir?', 2)
    elif n == 54:
        if i < 2:
            reparto(d, 4, 4-i, ('4 h de sesión', '3 h + 1 h')[i], 4, marino, i)
            leyenda(d, ('Sin seguimiento', 'Una hora de revisión')[i], y=40, tamano=17)
        else:
            for j in range(6):
                x, y = 42+(j%3)*58, 47+(j//3)*59
                d.dot(x, y, 22, cielo, marino, 2)
                leyenda(d, '?', y+7, x, marino, 21)
            leyenda(d, '6 por revisar')


def servicio10(codigo):
    numero = int(codigo)
    rotulos, pie = titulos[numero]
    ilustrar = (criterios, fiesta, familia, escuela, sinodo, justicia, casa, sociedad, proyecto)[(numero-1)//6]
    dibujo = SVG(numero % 5)
    for i, rotulo in enumerate(rotulos):
        x = 25+226*i
        dibujo.box(x, 13, 218, 239, blanco, 14)
        dibujo.add(f'<g transform="translate({x+9} 20)">')
        ilustrar(dibujo, numero, i)
        dibujo.add('</g>')
        dibujo.box(x+8, 203, 202, 41, (cielo, menta, arena)[i], 10)
        texto(dibujo, x+109, 231, rotulo, 183, (marino, selva, madera)[i], 22)
    dibujo.box(25, 263, 670, 62, blanco, 18)
    dibujo.lines(360, 294, pie, 635, 59, 23, tinta, True, 2)
    return dibujo.out()


titulos = {1: (['Demanda', 'Capacidad', 'Solicitud'], 'Una petición que resiste la revisión'),
 2: (['Asistentes', 'Otras voces', 'Prueba'], 'Escuchar antes de atribuir motivos'),
 3: (['Disponible', 'Acogida', 'Jornada'], 'El tiempo completo de dos propuestas'),
 4: (['Anuncio', 'Acta', 'Reparación'], 'Corregir el aviso y el reparto'),
 5: (['Necesidad', 'Posibilidad', 'Revisión'], 'De una invitación a un ensayo supervisado'),
 6: (['Cierre actual', 'Llegada', 'Margen'], 'Una invitación contrastada con el horario'),
 7: (['Ingreso', 'Lugar', 'Palabra'], 'Llegar, ubicarse e intervenir'),
 8: (['Primera idea', 'Voz vecinal', 'Cambio'], 'El apoyo se acuerda con quienes organizan'),
 9: (['Antes', 'Necesidad', 'Nueva agenda'], 'Una bienvenida de treinta minutos'),
 10: (['Carga inicial', 'Acuerdo', 'Tiempo liberado'], 'El descanso también depende del reparto'),
 11: (['Plaza', 'Aviso', 'Objetos'], 'Tres pedidos después de la fiesta'),
 12: (['Recogimiento', 'Preguntas', 'Continuidad'], 'Después de la pausa queda una responsabilidad'),
 13: (['Lectura', 'Descanso', 'Propuesta'], 'La última hora necesita otro acuerdo'),
 14: (['Oración', 'Llamada', 'Visita'], 'Tres decisiones con responsables diferentes'),
 15: (['Rosa elige', 'Apoyo', 'Rosa conduce'], 'Seleccionar, escuchar y conducir'),
 16: (['Propósito', 'Pistas', 'Versión breve'], 'Lo que deja ver el fondo de una imagen'),
 17: (['Acuerdo', 'Dificultad', 'Relevo'], 'Un turno es más que un nombre en el calendario'),
 18: (['Avisos', 'Excepción', 'Reencuentro'], 'Una regla que también alcanza a quien la propone'),
 19: (['Inicio', 'Resultado', 'Barrera'], 'Las diez pruebas importan'),
 20: (['Original', 'Biblioteca', 'Patio'], 'Dos estados que se pueden leer'),
 21: (['Estudio', 'Otros fines', 'Conjunto'], 'Solicitudes de impresión en braille en la BNP'),
 22: (['Idea', 'Condición', 'Incidencia'], 'Una propuesta con efecto visible'),
 23: (['Fuente', 'Aplicación', 'Autoría'], 'Tres responsabilidades en la redacción'),
 24: (['Difusión', 'Protección', 'Después'], 'Un orden de prioridades ante una agresión'),
 25: (['Frecuencia', 'Horario', 'Pendiente'], 'Tres mesas y dos asuntos distintos'),
 26: (['Envíos', 'Recepción', 'Asistencia'], 'El aviso y la asistencia no miden lo mismo'),
 27: (['Cartel', 'Hoja interna', 'Respuesta'], 'Acoger también exige verificar'),
 28: (['Norte', 'Sur', 'Piloto'], 'Dos aportes para una tarea común'),
 29: (['Feria', 'Cambio', 'Taller'], 'Un patio durante ciento veinte minutos'),
 30: (['Boletín', 'Taller', 'Acogida'], 'Tres iniciativas y tres estados distintos'),
 31: (['Vitrina', 'Preferencia', 'Autoría'], 'La diferencia entre aparecer y decidir'),
 32: (['Fecha', 'Alcance', 'Presente'], 'Un dato histórico y tres límites'),
 33: (['Elena', 'Lourdes', 'Revisión'], 'Dos aportes que necesitan registros distintos'),
 34: (['Origen', 'Tramos finales', 'Balance'], 'Hasta dónde llega la evidencia de una prenda'),
 35: (['Patio', 'Alternativa', 'Decisión'], 'Prepararse sin afirmar una seguridad no verificada'),
 36: (['Necesidad', 'Primer plan', 'Corrección'], 'Dos destinos y diez unidades disponibles'),
 37: (['Preferencias', 'Reutilización', 'Producción'], 'De cien programas previstos a treinta impresiones'),
 38: (['Abril', 'Mayo', 'Variación'], 'Papel bond registrado por el MINAM en 2026'),
 39: (['Plan A', 'Plan B', 'Destino'], 'El retorno continúa después de recibir una prenda'),
 40: (['Primer reparto', 'Necesidad final', 'Otra propuesta'], 'Quince fichas y un acuerdo de reserva'),
 41: (['Conversar', 'Difundir', 'Alternativa'], 'Diferentes acciones requieren verificar su alcance'),
 42: (['Imagen', 'Fuente', 'Pregunta'], 'La ilustración, la fuente y la pregunta pendiente'),
 43: (['Reflexión', 'Lectura', 'Reserva'], 'Organizar sin etiquetar a las personas'),
 44: (['Consulta', 'Aplazamiento', 'Posibilidad'], 'La persona decide el alcance del encuentro'),
 45: (['Fuente', 'Mensaje', 'Cuidado'], 'El nombre del aporte y la condición real'),
 46: (['Horario', 'Ubicación', 'Caso personal'], 'Tres consultas en una mesa de orientación'),
 47: (['Original', 'Recorte', 'Revisión'], 'Una condición cambia el sentido de la oferta'),
 48: (['Participantes', 'Acuerdo', 'Libertad'], 'Una tarea compartida y razones propias'),
 49: (['Escuchar', 'Observar', 'Crear'], 'Dieciocho preferencias dan forma al primer ensayo'),
 50: (['Casa', 'Escuela', 'Comunidad'], 'Una inquietud de Mariela en tres lugares'),
 51: (['Deseo', 'Compromiso', 'Pendientes'], 'De la celebración a un calendario confiable'),
 52: (['Voz', 'Dibujo', 'Criterio'], 'Dos maneras de justificar una interpretación'),
 53: (['Intervenciones', 'Voces distintas', 'Pregunta'], 'Dos reuniones de dieciocho lectores'),
 54: (['Plan A', 'Plan B', 'Evaluación'], 'Cuatro horas para responder a una necesidad')}
