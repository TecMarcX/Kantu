"""Esquemas de producción escolar para primero de secundaria. Datos ficticios."""
from figures import SVG as Lienzo, mint as verde, blue as azul, gray as gris
from figures import ink as tinta, white as blanco, violet as morado, gold as amarillo

_colores = (azul, verde, morado, '#985324', gris)
_fondos = ('#e2edff', '#d8f5ed', '#f0eaff', '#fff0c8', '#edf2f5')


def _reparto(dibujo, titulo, valores, cierre):
    """Representa un total con bandas proporcionales y una leyenda numérica."""
    dibujo.text(360, 54, titulo, 28)
    x = 45
    total = sum(valor for valor, _ in valores)
    for indice, (valor, nombre) in enumerate(valores):
        ancho = valor * 630 / total
        color = _colores[indice]
        dibujo.box(x, 83, ancho, 62, color, 0)
        dibujo.text(x + ancho / 2, 125, valor, 31, blanco, w=ancho - 6)
        x += ancho
        celda = 650 / len(valores)
        centro = 35 + celda * (indice + .5)
        dibujo.box(centro - celda / 2 + 4, 163, celda - 8, 70, _fondos[indice], 12)
        dibujo.lines(centro, 198, f'{valor} {nombre}', w=celda - 20, h=64, sz=23, c=color, n=2)
    dibujo.cap(cierre)


def _cuadro(dibujo, titulo, filas, cierre):
    dibujo.text(360, 50, titulo, 28)
    ancho = 652 / len(filas[0])
    alto = 176 / len(filas)
    for fila, datos in enumerate(filas):
        for columna, valor in enumerate(datos):
            x, y = 34 + columna * ancho, 65 + fila * alto
            fondo = azul if fila == 0 else _fondos[(fila - 1) % 3]
            dibujo.box(x + 2, y, ancho - 4, alto - 4, fondo, 8)
            dibujo.text(x + ancho / 2, y + alto / 2 + 6, valor, 23,
                         blanco if fila == 0 else tinta, w=ancho - 17)
    dibujo.cap(cierre)


def _tiempos(dibujo, titulo, escala, filas, cierre):
    dibujo.text(360, 50, titulo, 28)
    total = escala[-1][0]
    origen = 138
    def posicion(valor):
        return origen + valor * 524 / total
    for valor, texto in escala:
        x = posicion(valor)
        dibujo.line(x, 100, x, 227, '#c5d2dd', 2)
        dibujo.text(x, 89, texto, 21, gris, w=75)
    for indice, (responsable, operaciones) in enumerate(filas):
        centro = 133 + 62 * indice
        dibujo.text(79, centro + 8, responsable, 22, tinta, w=102)
        for inicio, fin, texto, color in operaciones:
            x = posicion(inicio)
            ancho = posicion(fin) - x
            dibujo.box(x + 1, centro - 24, ancho - 2, 48, _colores[color], 7)
            dibujo.text(x + ancho / 2, centro + 8, texto, 22, blanco, w=ancho - 10)
    dibujo.cap(cierre)


def _pasos(dibujo, titulo, etiquetas, cierre):
    dibujo.text(360, 54, titulo, 29)
    for indice, (etiqueta, valor, nota) in enumerate(etiquetas):
        centro = 360 + (indice - (len(etiquetas) - 1) / 2) * (649 / len(etiquetas))
        ancho = 649 / len(etiquetas) - 30
        dibujo.box(centro - ancho / 2, 73, ancho, 155, _fondos[indice], 13)
        dibujo.text(centro, 109, etiqueta, 23, _colores[indice], w=ancho - 12)
        dibujo.text(centro, 168, valor, 36, tinta, w=ancho - 10)
        dibujo.text(centro, 208, nota, 22, gris, w=ancho - 16)
        if indice + 1 < len(etiquetas):
            dibujo.arrow(centro + ancho / 2, 150, centro + ancho / 2 + 25, 150, azul, 3)
    dibujo.cap(cierre)


def produccion_uno(clave):
    """Traza los recursos, operaciones, turnos y resultados del ejemplo resuelto."""
    numero = int(clave)
    dibujo = Lienzo(numero % 5)
    dibujo.box(17, 12, 686, 236, blanco, 18)
    repartos = {
        3: ('38 cartulinas en el inventario', [(6, 'reservadas'), (3, 'excluidas aparte'), (29, 'disponibles')],
            'Dos con datos privados ya estaban reservadas.'),
        7: ('Destino de las 22 tiras reunidas', [(20, 'separadores'), (1, 'ensayo'), (1, 'devuelta')],
            'Se solicitó la diferencia entre 22 y 16.'),
        10: ('¿Dónde están las 24 fundas solicitadas?',
             [(16, 'recibidas'), (4, 'por llegar'), (4, 'por confirmar')],
             '20 autorizadas = 16 recibidas + 4 por llegar'),
        12: ('Entre las 25 tarjetas pedidas',
             [(20, 'aptas'), (3, 'de otra medida'), (2, 'sin entregar')],
             'Se recibieron 23 y se pueden usar 20.'),
        19: ('Plan alternativo de 10:00 a 10:20',
             [(15, 'min de preparación'), (5, 'min de revisión')],
             'Activar a más tardar a las 10:00.'),
        21: ('Plan de una sesión de 32 minutos',
             [(12, 'min de rótulos'), (3, 'min de pausa'), (12, 'min de orden'), (5, 'min de cierre')],
             '12 + 3 + 12 + 5 = 32 minutos'),
        35: ('Estado de nueve consultas en el relevo',
             [(5, 'cerradas'), (1, 'en curso'), (3, 'sin iniciar')],
             'Quedan cuatro pendientes, una ya iniciada.'),
        40: ('Revisión de seis guías pendientes',
             [(2, 'para la persona A'), (2, 'para la persona B'), (2, 'por reprogramar')],
             'Cada persona dispone de ocho minutos.'),
    }
    cuadros = {
        5: ('Tres lotes con ocho carpetas por lote',
            [('Recurso', 'Cálculo', 'Total'), ('Carpetas', '3 × 8', '24'),
             ('Etiquetas', '24 × 2', '48'), ('Hojas', '3 + 1', '4')],
            'Dos etiquetas por carpeta y una hoja común extra.'),
        11: ('Calendario de un pedido escolar',
             [('Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes'),
              ('Pedido', 'Preparar', 'Cerrado', 'Preparar', 'Retiro'),
              ('Límite', 'Día 1', 'Sin atención', 'Día 2', 'Al abrir')],
             'Dos jornadas completas después de solicitarlo.'),
        27: ('Tres parejas de contenido propio',
             [('Tarjeta', 'Pista para el dibujo', 'Dorso'),
              ('Cuenco', 'Ancho y bajo', 'Liso'), ('Cántaro', 'Cuello y asa', 'Liso'),
              ('Sandalia', 'Se usa en el pie', 'Liso')],
             'Seis tarjetas sin señales externas de la pareja.'),
        30: ('El código identifica y la ubicación orienta',
             [('Código', 'Material', 'Lugar'), ('M03', 'Mapa del bosque', 'Bandeja A'),
              ('M06', 'Mapa de la plaza', 'Bandeja B'), ('C03', 'Cuento de la lluvia', 'Bandeja B')],
             'La letra distingue las colecciones de mapas y cuentos.'),
        36: ('Práctica y relevo en el registro',
             [('Turno', 'Orienta', 'Registra', 'Apoyo'),
              ('Primero', 'Leo', 'Ada', 'Sol practica'), ('Segundo', 'Leo', 'Sol', 'Ada acompaña')],
             'Sol practica antes de asumir la responsabilidad.'),
    }
    if numero in repartos:
        _reparto(dibujo, *repartos[numero])
    elif numero in cuadros:
        _cuadro(dibujo, *cuadros[numero])
    elif numero == 2:
        dibujo.text(360, 51, 'Para dos papeles de un metro cuadrado', 28)
        for indice, (valor, uso) in enumerate([(80, 'Plegado'), (160, 'Soporte firme')]):
            y = 84 + 77 * indice
            dibujo.text(142, y + 33, uso, 24, w=199)
            dibujo.box(254, y, 2.55 * valor, 50, _colores[indice], 8)
            dibujo.text(254 + 1.275 * valor, y + 34, f'{valor} g', 26, blanco)
        dibujo.cap('La masa no basta para conocer la flexibilidad.')
    elif numero == 4:
        dibujo.text(360, 45, 'Una tarjeta con cuatro márgenes', 28)
        dibujo.box(75, 61, 238, 170, amarillo, 0, tinta, 2)
        dibujo.box(92, 69.5, 204, 153, '#e2edff', 0, azul, 2)
        dibujo.text(194, 140, 'Zona útil', 24, azul)
        dibujo.text(194, 175, '12 × 9 cm', 26)
        for i, rotulo in enumerate(('Tarjeta de 14 × 10 cm', 'A los lados, 1 cm', 'Arriba y abajo, 0,5 cm')):
            dibujo.text(504, 96 + 55 * i, rotulo, 25, _colores[i], w=343)
        dibujo.cap('Ancho útil de 12 cm y alto útil de 9 cm.')
    elif numero == 6:
        dibujo.text(360, 47, 'Juegos completos según cada componente', 27)
        for fila, (nombre, cantidad) in enumerate([('Tarjetas', 4), ('Sobres', 5), ('Guías', 3)]):
            y = 71 + fila * 55
            dibujo.text(115, y + 31, nombre, 24)
            for j in range(cantidad):
                dibujo.box(220 + j * 88, y, 76, 43, _colores[fila], 8)
                dibujo.text(258 + j * 88, y + 30, j + 1, 23, blanco)
        dibujo.cap('Tres guías limitan la entrega a tres juegos.')
    elif numero == 8:
        _pasos(dibujo, 'Paquetes enteros de diez hojas',
               [('Faltan', '26', '39 menos 13'), ('Tres paquetes', '30', '3 por 10'),
                ('Devolver', '4', '30 menos 26')], 'Dos paquetes solo aportarían veinte hojas.')
    elif numero == 13:
        _pasos(dibujo, 'Carpetas disponibles en el fondo',
               [('Inicio', '18', 'En el fondo'), ('Llegan 6', '24', '18 + 6'),
                ('Salen 12', '12', '24 − 12'), ('Vuelven 5', '17', '12 + 5')],
               '17 disponibles y 7 en préstamo suman 24.')
    elif numero == 15:
        dibujo.text(360, 48, 'Dos ramas para preparar diez carpetas', 28)
        for x, y, ancho, rotulo, color in [(41, 78, 389, 'Contar los soportes', azul),
                                            (41, 164, 389, 'Aprobar, escribir y cotejar títulos', morado)]:
            dibujo.box(x, y, ancho, 54, color, 12)
            dibujo.text(x + ancho / 2, y + 35, rotulo, 23, blanco, w=ancho - 16)
            dibujo.arrow(437, y + 27, 476, 149, gris, 4)
        dibujo.box(489, 91, 188, 115, '#d8f5ed', 18)
        dibujo.lines(583, 149, 'Reunir carpetas y rótulos', w=176, h=105, sz=22, n=3)
        dibujo.cap('Ambos resultados son necesarios para el cierre.')
    elif numero == 16:
        _tiempos(dibujo, 'Dos mesas con útiles propios · minutos',
                 [(i, str(i))for i in (0, 4, 12, 16, 21)],
                 [('Mesa A', [(0, 4, 'Inicio', 2), (4, 12, 'Tarjetas', 0), (16, 21, 'Empaque', 1)]),
                  ('Mesa B', [(0, 4, 'Inicio', 2), (4, 16, 'Sobres', 0), (16, 21, 'Empaque', 1)])],
                 '4 min de inicio + 12 en paralelo + 5 de cierre')
    elif numero == 17:
        dibujo.text(360, 47, 'Un cronograma de cuatro jornadas', 28)
        for i, dia in enumerate(('Lunes', 'Martes', 'Miércoles', 'Jueves')):
            dibujo.text(243 + 124 * i, 84, dia, 22, gris, w=120)
        for i, (nombre, inicio, dias) in enumerate([('Fichas', 0, 2), ('Fundas', 1, 2), ('Reunión', 3, 1)]):
            y = 99 + 45 * i
            dibujo.text(103, y + 27, nombre, 22)
            for j in range(4):
                dibujo.box(183 + j * 124, y, 120, 38, _colores[i] if inicio <= j < inicio + dias else '#eaf0f3', 7)
        dibujo.cap('El martes coinciden dos tareas independientes.')
    elif numero == 18:
        _tiempos(dibujo, 'Turnos de la plantilla · minutos',
                 [(i, str(i)) for i in (0, 5, 6, 11, 12)],
                 [('Equipo A', [(0, 6, 'Plantilla', 0), (6, 11, 'Numerar', 2)]),
                  ('Equipo B', [(0, 5, 'Numerar', 2), (6, 12, 'Plantilla', 0)])],
                 'La misma plantilla pasa de A a B al minuto 6.')
    elif numero == 20:
        dibujo.text(360, 48, 'Organización propuesta en un plano ficticio', 27)
        dibujo.box(61, 68, 598, 159, '#edf2f5', 10, gris, 2)
        dibujo.box(70, 124, 580, 50, '#d8f5ed', 5)
        dibujo.arrow(91, 149, 175, 149, verde, 5)
        dibujo.arrow(547, 149, 631, 149, verde, 5)
        dibujo.text(360, 157, 'Paso despejado', 24, tinta)
        for x, y, rotulo in [(86, 78, 'Mesa A'), (86, 181, 'Mesa B'), (462, 78, 'Depósito')]:
            dibujo.box(x, y, 174, 37, azul if x == 86 else morado, 8)
            dibujo.text(x + 87, y + 26, rotulo, 22, blanco)
        dibujo.cap('El adulto confirma el espacio y los materiales.')
    elif numero == 23:
        dibujo.text(360, 46, 'Dos acomodos sobre una zona de 24 × 18 cm', 27)
        for indice, (ancho, alto) in enumerate([(8, 6), (6, 8)]):
            x = 64 + 340 * indice
            dibujo.box(x, 59, 240, 180, '#fff0c8', 0, tinta, 2)
            for columna in range(24 // ancho):
                for fila in range(18 // alto):
                    dibujo.box(x + columna * 10 * ancho, 59 + fila * 10 * alto,
                               ancho * 10, alto * 10, _fondos[indice], 0, _colores[indice], 2)
                    dibujo.text(x + (columna + .5) * 10 * ancho, 67 + (fila + .5) * 10 * alto,
                                fila * (24 // ancho) + columna + 1, 24, _colores[indice])
        dibujo.cap('9 tarjetas de 8 × 6 cm u 8 tarjetas de 6 × 8 cm')
    elif numero == 24:
        dibujo.text(360, 48, 'Una tira de 24 cm con cuatro paneles', 28)
        for indice in range(4):
            dibujo.box(76 + 142 * indice, 79, 142, 75, _fondos[indice % 2], 0, tinta, 2)
            dibujo.text(147 + 142 * indice, 126, '6 cm', 24)
        for indice, marca in enumerate((0, 6, 12, 18, 24)):
            x = 76 + indice * 142
            dibujo.text(x, 188, marca, 24, gris)
            if 0 < indice < 4:
                dibujo.text(x, 224, 'Dentro' if indice % 2 else 'Fuera', 22, _colores[indice % 2])
        dibujo.cap('Tres pliegues interiores en sentidos alternos.')
    elif numero == 25:
        dibujo.text(360, 46, 'Letrero de mesa · hoja extendida', 28)
        dibujo.box(81, 62, 210, 168, '#e2edff', 0, azul, 2)
        dibujo.line(81, 146, 291, 146, morado, 4)
        dibujo.arrow(186, 76, 186, 132, azul, 4)
        dibujo.arrow(186, 217, 186, 160, azul, 4)
        for y, texto in [(96, 'Cara de 20 × 8 cm'), (154, 'Pliegue central'), (211, 'Cara de 20 × 8 cm')]:
            dibujo.text(487, y, texto, 24, morado if y == 154 else tinta)
        dibujo.line(299, 146, 358, 146, morado, 4)
        dibujo.cap('Los dos textos se orientan hacia el pliegue.')
    elif numero == 26:
        dibujo.text(360, 46, 'Una trama de cuatro columnas y tres filas', 27)
        for fila in range(3):
            for columna in range(4):
                x, y = 62 + 71 * columna, 66 + 57 * fila
                posicion = (fila + columna) % 2
                dibujo.box(x, y, 66, 52, _colores[posicion], 6)
                dibujo.text(x + 33, y + 36, 'AB'[posicion], 27, blanco)
        for indice, texto in enumerate(('A · Horizontal arriba', 'B · Horizontal abajo')):
            dibujo.text(515, 110 + indice * 54, texto, 24, _colores[indice], w=290)
        dibujo.text(515, 215, '4 × 3 = 12 cruces', 24)
        dibujo.cap('La fila siguiente empieza en la posición contraria.')
    elif numero == 28:
        dibujo.text(360, 47, 'Paginación de una guía de cuatro páginas', 28)
        for indice, caras in enumerate([[(4, 'Créditos'), (1, 'Portada')], [(2, 'Horario'), (3, 'Mapa')]]):
            centro = 196 + 328 * indice
            dibujo.text(centro, 82, ('Exterior', 'Interior')[indice], 23, _colores[indice])
            for lado, (pagina, texto) in enumerate(caras):
                x = centro + (lado - 1) * 140
                dibujo.box(x, 97, 140, 128, _fondos[indice], 0, _colores[indice], 2)
                dibujo.text(x + 70, 156, pagina, 35, _colores[indice])
                dibujo.text(x + 70, 197, texto, 22, w=124)
        dibujo.cap('La portada se abre con el lomo a la izquierda.')
    elif numero == 29:
        dibujo.text(360, 51, 'Cuatro cajas retornables para 22 guías', 28)
        for indice, carga in enumerate((6, 6, 6, 4)):
            x = 56 + 157 * indice
            dibujo.box(x, 71, 137, 105, '#e2edff', 10, azul, 3)
            for j in range(6):
                dibujo.box(x + 13 + 39 * (j % 3), 83 + 44 * (j // 3), 33, 36,
                           azul if j < carga else blanco, 5, azul, 1)
            dibujo.text(x + 68, 216, f'C{indice + 1} · {carga} guías', 22, tinta, w=141)
        dibujo.cap('Quedan dos espacios libres en la caja C4.')
    elif numero == 31:
        dibujo.text(360, 53, 'Agenda de una mesa de lectura · 30 minutos', 27)
        for i in range(5):
            x = 60 + i * 120
            dibujo.box(x, 84, 120, 71, verde if i == 4 else _colores[i % 2 * 2], 0, blanco, 2)
            dibujo.text(x + 60, 127, f'Turno {i + 1}' if i < 4 else 'Cierre', 24, blanco, w=111)
        for i in range(6):
            dibujo.text(60 + 120 * i, 192, i * 6, 24, gris)
        dibujo.text(360, 229, 'Cada turno ocupa 4 min de lectura y 2 min de orden.', 22)
        dibujo.cap('Cuatro turnos y seis minutos para el cierre.')
    elif numero == 32:
        _tiempos(dibujo, 'Una sola fila para dos mesas',
                 [(0, '9:00'), (5, '9:05'), (10, '9:10'), (15, '9:15')],
                 [('Mesa A', [(0, 5, 'Turno 1', 0), (5, 10, 'Turno 2', 2), (10, 15, 'Turno 4', 1)]),
                  ('Mesa B', [(0, 5, 'Cerrada', 4), (5, 10, 'Turno 3', 2), (10, 15, 'Turno 5', 1)])],
                 'El turno 5 comienza a las 9:10 en la mesa B.')
    elif numero == 34:
        dibujo.text(360, 54, 'Registro interno tras el retorno de C01', 26)
        for i in range(6):
            x = 55 + 103 * i
            color = 2 if i == 1 else 3 if i == 2 else 1
            dibujo.box(x, 73, 95, 96, _colores[color], 10)
            dibujo.text(x + 47, 129, f'C0{i + 1}', 26, blanco)
            dibujo.text(x + 47, 204, ('Prestado' if i == 1 else 'Reservado' if i == 2 else 'Libre'),
                        21, _colores[color], w=97)
        dibujo.cap('Pueden ofrecerse C01, C04, C05 y C06.')
    elif numero == 38:
        _tiempos(dibujo, 'Un reparto posible en 16 minutos',
                 [(0, '0'), (4, '4'), (12, '12'), (16, '16')],
                 [('Rol A', [(0, 12, 'Encargo de 12 min', 0), (12, 16, '4 min', 1)]),
                  ('Rol B', [(0, 4, '4 min', 1), (4, 16, 'Encargo de 12 min', 0)])],
                 'Dos tareas por persona, con tiempos equilibrados.')
    elif numero == 39:
        dibujo.text(360, 46, 'Revisar las marcas desde el mismo borde', 28)
        for indice, marcas in enumerate([(0, 5, 11, 16, 20), (0, 5, 10, 15, 20)]):
            y = 92 + indice * 83
            dibujo.text(84, y + 8, ('Antes', 'Después')[indice], 23, _colores[indice], w=107)
            dibujo.line(162, y, 662, y, _colores[indice], 4)
            for marca in marcas:
                x = 162 + marca * 25
                dibujo.line(x, y - 12, x, y + 12, _colores[indice], 4)
                dibujo.text(x, y + 43, marca, 23, tinta)
        dibujo.cap('Marcas en centímetros para paneles de 5 cm.')
    else:
        raise ValueError('El ejemplo no tiene un esquema de producción asignado.')
    return dibujo.out()
