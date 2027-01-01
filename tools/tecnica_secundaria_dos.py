"""Esquemas de los casos escolares de producción y servicios de segundo de secundaria."""

from math import cos as coseno, sin as seno, pi
from figures import SVG as Lienzo, drawicon as pictograma
from figures import ink as tinta, blue as azul, mint as verde, violet as morado, white as blanco, gray as gris

_tonos = (azul, verde, morado, '#a45525', '#763e6e', '#345c72')
_fondos = ('#e2edff', '#d8f5ed', '#f0eaff', '#ffebd6', '#ffedf8', '#e2eff6')
_ocre = '#99500f'


def _rotulo(lienzo, texto):
    lienzo.text(360, 47, texto, 25, tinta, w=623)


def _tarjetas(lienzo, titulo, datos, pie):
    _rotulo(lienzo, titulo)
    for indice, (icono, rotulo, detalle) in enumerate(datos):
        x = 148 + 212 * indice
        lienzo.box(x - 102, 63, 204, 171, _fondos[indice], 16)
        pictograma(lienzo, x, 97, icono, 48)
        lienzo.text(x, 151, rotulo, 22, _tonos[indice], w=183)
        lienzo.lines(x, 191, detalle, w=182, h=70, sz=21, n=3)
    lienzo.cap(pie)


def _barras(lienzo, titulo, serie, pie, unidad=''):
    _rotulo(lienzo, titulo)
    techo = max(valor for _, valor in serie)
    altura = 174 / len(serie)
    grosor = min(34, altura * .61)
    for indice, (nombre, valor) in enumerate(serie):
        y = 61 + (indice + .5) * altura
        lienzo.text(202, y + 7, nombre, 21, tinta, True, 158, 'end')
        lienzo.box(219, y - grosor / 2, 318, grosor, _fondos[indice], 4)
        lienzo.box(219, y - grosor / 2, 318 * valor / techo, grosor, _tonos[indice], 4)
        lienzo.text(550, y + 7, str(valor) + unidad, 22, _tonos[indice], True, 125, 'start')
    lienzo.line(218, 60, 218, 235, tinta, 2)
    lienzo.cap(pie)


def _partes(lienzo, titulo, serie, pie):
    _rotulo(lienzo, titulo)
    x = 55
    total = sum(valor for _, valor in serie)
    paso = 634 / len(serie)
    for indice, (nombre, valor) in enumerate(serie):
        ancho = 610 * valor / total
        lienzo.box(x, 83, ancho, 61, _tonos[indice], 1)
        texto = str(valor).replace('.', ',')
        lienzo.text(x + ancho / 2, 123, texto, 26, blanco, w=ancho - 5)
        centro = 43 + paso * (indice + .5)
        lienzo.dot(centro, 168, 7, _tonos[indice])
        lienzo.lines(centro, 205, nombre, w=paso - 12, h=53, sz=22, n=2)
        x += ancho
    lienzo.cap(pie)


def _cronograma(lienzo, titulo, limite, marcas, filas, pie):
    _rotulo(lienzo, titulo)
    paso = 478 / limite
    alto = 141 / len(filas)
    for marca in marcas:
        x = 188 + marca * paso
        lienzo.text(x, 83, marca, 19, gris, w=40)
        lienzo.line(x, 90, x, 230, '#d4dfea', 2)
    for indice, (nombre, tramos) in enumerate(filas):
        y = 90 + (indice + .5) * alto
        lienzo.text(171, y + 6, nombre, 21, tinta, True, 132, 'end')
        for inicio, fin, texto, tono in tramos:
            ancho = (fin - inicio) * paso
            lienzo.box(189 + inicio * paso, y - alto * .39, ancho - 2, alto * .78, _tonos[tono], 4)
            lienzo.text(188 + (inicio + fin) * paso / 2, y + 6, texto, 19, blanco, w=ancho - 9)
    lienzo.cap(pie)


def _anillo(lienzo):
    _rotulo(lienzo, 'Doce sectores en sentido horario')
    for indice in range(12):
        angulo = pi * (indice / 6 - .5)
        lienzo.line(208, 151, 208 + 92 * coseno(angulo), 151 + 92 * seno(angulo), '#b7cada', 2)
        centro = angulo + pi / 12
        x = 208 + 68 * coseno(centro)
        y = 151 + 68 * seno(centro)
        if indice % 3 == 0:
            lienzo.dot(x, y, 10, azul)
        elif indice % 3 == 1:
            lienzo.path(f'M{x} {y - 11}l11 20h-22Z', verde)
        else:
            lienzo.box(x - 10, y - 10, 20, 20, morado, 2)
    lienzo.dot(208, 151, 92, 'none', tinta, 2)
    lienzo.dot(208, 151, 42, blanco, tinta, 2)
    lienzo.text(208, 158, '× 4', 24, tinta)
    lienzo.text(473, 103, 'Un módulo', 23, tinta)
    lienzo.dot(401, 145, 14, azul)
    lienzo.path('M473 130l15 28h-30Z', verde)
    lienzo.box(531, 131, 28, 28, morado, 2)
    lienzo.text(473, 204, '4 grupos de 3 formas', 22, gris, w=280)
    lienzo.cap('Tras el último cuadrado vuelve el círculo')


def _plano(lienzo):
    _rotulo(lienzo, 'El paso reservado es la columna 6')
    for plano in (0, 1):
        izquierda = 79 + 323 * plano
        for columna in range(1, 7):
            x = izquierda + 41 * (columna - 1)
            lienzo.text(x + 19, 78, columna, 17, gris)
            for fila in range(1, 5):
                y = 85 + 29 * (fila - 1)
                if columna == 1:
                    lienzo.text(x - 16, y + 19, fila, 16, gris)
                tono, marca = '#edf2f7', ''
                if columna == 6:
                    tono, marca = verde, 'P'
                if fila in (2, 3):
                    if columna + plano in (3, 4):
                        tono, marca = azul, 'M'
                    elif columna + plano in (5, 6):
                        tono, marca = (_ocre, 'X') if columna == 6 else (morado, 'A')
                lienzo.box(x, y, 38, 26, tono, 3)
                if marca:
                    lienzo.text(x + 19, y + 19, marca, 17, blanco)
        lienzo.text(izquierda + 121, 230, ('Antes · 2 cruces', 'Propuesta · sin cruces')[plano], 19, tinta)
    lienzo.cap('M mesa · A atención · P paso · X cruce')


def tecnica_dos(clave):
    """Representaciones propias de ejemplos ficticios en papel."""
    numero = int(clave)
    lienzo = Lienzo((numero + 1) % 5)
    lienzo.box(19, 12, 682, 236, blanco, 18)
    tarjetas = {
        1: ('Materiales para 18 juegos de lectura', [('📖', '11 sencillos', '11 × 2 fichas'), ('📚', '7 ampliados', '7 × 3 fichas'), ('📂', '18 fundas', 'Una por juego')], '22 + 21 = 43 fichas en 18 fundas'),
        4: ('Treinta tarjetas de doble cara', [('📄', 'Lote A', '45 dejan ver la respuesta.'), ('📘', 'Lote B', '24 tarjetas útiles'), ('📗', 'Lote C', 'Se usan 6 de las 10 disponibles.')], 'B y C cumplen la función prevista'),
        5: ('Reprogramar una entrega de trece carpetas', [('📁', 'Inicio', '7 carpetas en la mesa'), ('🕒', 'Martes', 'Adelantar 5 para entregar 12.'), ('📅', 'Jueves', 'Las otras 8 se usan el viernes.')], 'Se cambia la fecha sin aumentar la cantidad'),
        6: ('Dos turnos con las mismas bandejas', [('📥', 'Turno 1', '10 en uso y 2 libres'), ('🔄', 'Retorno', '6 vuelven listas a tiempo.'), ('📤', 'Turno 2', '2 + 6 = 8 listas al comenzar.')], '12 bandejas para 18 usos en la jornada'),
        8: ('Conservar el ejemplar aprobado', [('📌', 'Modelo', '1 hoja de referencia'), ('📂', 'Entrega', '24 guías de una hoja'), ('📋', 'Reserva', '0 hojas para imprevistos')], 'La primera guía permanece en la mesa'),
        14: ('Contar hacia atrás desde la sesión 8', [('📅', 'Sesiones 3 y 4', 'Primer tramo de armado'), ('🕒', 'Sesiones 5 y 6', 'La 5 está ocupada. Se arma en la 6.'), ('✅', 'Sesión 7', 'Revisión antes de presentar')], 'El inicio más tardío es la sesión 3'),
        18: ('Controles de una secuencia de plegado', [('📄', 'Dibujo 3', 'Última posición confirmada'), ('🔍', 'Dibujo 6', 'Revisar la orientación de la punta.'), ('🐟', 'Dibujo 9', 'Verificar forma y cara visible.')], 'Entre los controles 3 y 6 hay tres cambios'),
        22: ('¿Una novela o un estudio sobre la novela?', [('💬', 'Consulta', 'Precisar el tipo de lectura.'), ('📚', 'Preparación', 'Buscar entre los estudios.'), ('📑', 'Respuesta', 'Explicar qué obra analiza.')], 'La categoría elegida orienta la búsqueda'),
        23: ('Atención con cuatro cupos por ronda', [('🕐', 'Ronda 1', '1 llega y 1 se resuelve.'), ('🕑', 'Ronda 2', '6 llegan y quedan 2.'), ('🕒', 'Ronda 3', '2 esperan y llegan 5 más.')], 'La última ronda atiende 4 de 7 consultas'),
        24: ('Reposición de un comprobante de turno', [('🎫', 'R7', 'Un pedido en espera'), ('📝', 'Cambio', 'Anular R7 y vincular R7B.'), ('📋', 'R7B', 'Conservar el turno inicial.')], 'Seis pedidos y solo seis códigos válidos'),
        25: ('Comprobar el servicio cuando hay una fila', [('🚪', 'Ingreso', 'Encontrar la orientación.'), ('👣', 'Acceso', 'Mantener el paso libre.'), ('📢', 'Turno', 'Sincronizar la voz y el panel.')], 'Revisar el recorrido durante la atención'),
        26: ('Dos consultas a la guía del Museo Larco', [('🗺️', 'Página 2', 'Plano y leyenda de servicios'), ('📖', 'Página 3', 'Manto del Dragón'), ('🔍', 'Referencia', 'Vitrina 52 en esa edición')], 'Se debe confirmar la ubicación vigente'),
        27: ('Recuperar los pedidos de dos hojas', [('📁', 'Principal', 'De A1 a A6'), ('📂', 'Auxiliar', 'De A5 a A8'), ('🔍', 'Coincidencias', 'A5 y A6 figuran en ambas.')], '6 + 4 − 2 = 8 solicitudes distintas'),
        32: ('Decisión con acompañamiento docente', [('✅', 'Aprobados', '6 juegos disponibles'), ('⚠️', 'En revisión', '4 advertencias ilegibles'), ('📄', 'Alternativa', '3 actividades en papel')], 'Seis juegos y tres alternativas autorizadas'),
        35: ('Tras la interrupción de la actividad', [('📢', 'Alerta', 'Seguir el plan escolar.'), ('👩‍🏫', 'Retorno', 'Solo con autorización'), ('📋', 'Reinicio', 'Verificar el último avance.')], 'La seguridad tiene prioridad sobre el pedido'),
        36: ('Integrar ahorro y acceso a la lectura', [('📑', 'A una cara', '24 hojas para 12 guías'), ('📚', 'A doble cara', '12 hojas con la misma letra'), ('👁️', 'Condición', 'Confirmar que se lee bien.')], 'La alternativa requiere comprobar la lectura'),
        37: ('Revisar un pedido de nueve juegos', [('📦', 'Inicio', '6 juegos completos'), ('🔎', 'Contraste', '2 guías repuestas y verificadas'), ('🗺️', 'Pendiente', '1 mapa sin actualizar')], 'Después del control se pueden cerrar 8 juegos'),
        41: ('Dos relatos, cuatro tarjetas por relato', [('📖', 'Relato R1', 'R1-1 a R1-4'), ('📚', 'Relato R2', 'R2-1 a R2-4'), ('🔄', 'Ensayo', 'Mover las pilas y reagrupar.')], 'Verificar el relato y la serie completa'),
    }
    barras = {
        2: ('Masa de 40 hojas de 20 × 25 cm', [('100 g/m²', 200), ('Límite', 210), ('120 g/m²', 240)], 'Superficie acumulada de 2 m²', ' g'),
        7: ('Consumo de cuatro fichas por sesión', [('Al solicitar', 14), ('Sesión 1', 10), ('Sesión 2', 6), ('Sesión 3', 2)], 'Después de tres sesiones quedan dos de reserva'),
        9: ('Capacidad por bloque de las tres etapas', [('Rotulado', 12), ('Orden', 8), ('Control', 10)], 'La etapa de orden limita el ritmo a 8'),
        29: ('Ocho folletos de cinco páginas cada uno', [('Una cara', 40), ('Dos caras', 24)], 'Cada folleto separado necesita tres hojas como mínimo', ' hojas'),
        30: ('Cinco calendarios durante cuatro periodos', [('Base nueva', 20), ('Con módulos', 6)], 'Se necesitan 14 bases menos que en el primer plan', ' bases'),
        39: ('Diecisiete mapas al cambiar de versión', [('V1 de A', 8), ('V1 de B', 5), ('V2 de B', 4)], 'Se sustituyen 13 mapas y se conservan las bases'),
        42: ('Tiempo de atención, cambios y cierre', [('Tres rondas', 33), ('Límite', 27), ('Dos rondas', 23)], 'Dos rondas completas dejan 4 minutos de margen', ' min'),
    }
    partes = {
        3: ('Ocho milímetros de profundidad interior', [('Hojas', 7), ('Holgura', 1)], 'A 0,2 mm por hoja caben 35 en el modelo'),
        15: ('Desarrollo de la faja en centímetros', [('Cara 1', 9), ('Canto 1', 1), ('Cara 2', 9), ('Canto 2', 1), ('Unión', 2)], '20 cm de contorno + 2 cm de unión = 22 cm'),
        19: ('Ancho de la pieza plana en centímetros', [('Pestaña', 1.5), ('Frente visible', 8), ('Pestaña', 1.5)], 'La pieza necesita 11 cm antes de doblarla'),
        21: ('Composición declarada de T4 en porcentajes', [('Algodón', 70), ('Lana', 30)], 'La mezcla no indica el lugar de origen'),
        28: ('Recorrido de 45 minutos con dos aulas', [('Preparar', 6), ('Aula A', 14), ('Cambio', 3), ('Aula B', 14), ('Retorno', 5), ('Margen', 3)], 'Una demora de cuatro minutos supera el margen'),
        31: ('Veinte fichas, cuatro grupos separados', [('Aptas', 13), ('Solo deterioro', 3), ('Solo reserva', 2), ('Ambos motivos', 2)], 'Siete fichas quedan fuera por uno o dos motivos'),
        33: ('Repartir los 36 minutos de la sesión', [('Inicio', 5), ('Trabajo 1', 12), ('Pausa', 4), ('Trabajo 2', 12), ('Cierre', 3)], 'Se preservan la pausa y el cierre'),
        38: ('Nueve minutos por pareja en simultáneo', [('Demostración', 2), ('Ensayo con apoyo', 4), ('Caso autónomo', 3)], 'El último caso se resuelve sin anticipar la respuesta'),
    }
    if numero in tarjetas:
        _tarjetas(lienzo, *tarjetas[numero])
    elif numero in barras:
        _barras(lienzo, *barras[numero])
    elif numero in partes:
        _partes(lienzo, *partes[numero])
    elif numero == 10:
        _cronograma(lienzo, 'Cuatro fichas en dos mesas · minutos', 14, range(0, 15, 2), [
            ('Preparar', [(2 * i, 2 * i + 2, f'F{i + 1}', i) for i in range(4)]),
            ('Revisar', [(2 + 3 * i, 5 + 3 * i, f'F{i + 1}', i) for i in range(4)]),
        ], 'Las fichas salen en los minutos 5, 8, 11 y 14')
    elif numero == 11:
        _cronograma(lienzo, 'Entrega por lotes · tiempo en minutos', 24, range(0, 25, 4), [
            ('Un lote', [(0, 12, 'Preparar 12', 0), (12, 24, 'Revisar 12', 1)]),
            ('Preparación', [(i * 4, i * 4 + 4, f'G{i + 1}', i) for i in range(3)]),
            ('Revisión', [(4 + i * 4, 8 + i * 4, f'G{i + 1}', i) for i in range(3)]),
        ], 'Tres grupos de cuatro terminan en 16 minutos')
    elif numero == 12:
        _rotulo(lienzo, 'Una bandeja con ocho posiciones')
        for fila, (etiqueta, cantidad) in enumerate((('Inicio', 5), ('Retirar 3', 2), ('Añadir 6', 8))):
            y = 73 + 57 * fila
            lienzo.text(178, y + 26, etiqueta, 21, tinta, True, 134, 'end')
            for lugar in range(8):
                lienzo.box(202 + 56 * lugar, y, 49, 38, _tonos[fila] if lugar < cantidad else '#dce5ed', 6)
        lienzo.cap('Si se agregaran seis al inicio faltarían tres lugares')
    elif numero == 13:
        _cronograma(lienzo, 'Sesiones transcurridas desde el inicio', 9, range(10), [
            ('Preparar', [(0, 2, '2', 0)]), ('Textos', [(2, 5, '3', 1)]),
            ('Soportes', [(2, 7, '5', 2)]), ('Cierre', [(7, 9, '2', 3)]),
        ], 'El cierre espera a que ambas ramas terminen')
    elif numero == 16:
        _rotulo(lienzo, 'Alinear las primeras marcas de ambas hojas')
        for indice, (titulo, valor) in enumerate((('Base', 120), ('Copia', 114))):
            y = 115 + indice * 76
            lienzo.text(98, y + 7, titulo, 20, tinta)
            lienzo.line(158, y, 158 + 4 * valor, y, _tonos[indice], 4)
            for extremo in (158, 158 + 4 * valor):
                lienzo.line(extremo, y - 16, extremo, y + 16, _tonos[indice], 5)
            lienzo.text(158 + 2 * valor, y - 12, f'{valor} mm', 22, _tonos[indice])
        lienzo.line(638, 144, 638, 215, gris, 2)
        lienzo.cap('La copia queda 6 mm por debajo de la medida')
    elif numero == 17:
        _rotulo(lienzo, 'Cinco posiciones con pasos de 4 cm')
        for indice in range(5):
            x = 65 + indice * 118
            lienzo.box(x, 89, 118, 88, _fondos[indice], 1, gris, 1)
            lienzo.dot(x + 59, 131, 7, _tonos[indice])
            lienzo.text(x + 59, 210, f'{2 + 4 * indice} cm', 21, tinta)
        lienzo.text(65, 80, '0', 18, gris)
        lienzo.text(655, 80, '20 cm', 18, gris)
        lienzo.cap('El visor recorre 16 cm entre los centros extremos')
    elif numero == 20:
        _anillo(lienzo)
    elif numero == 34:
        _plano(lienzo)
    elif numero == 40:
        _rotulo(lienzo, 'Una persona por función en cada ronda')
        for columna, titulo in enumerate(('Recursos', 'Mediación', 'Control')):
            x = 261 + 156 * columna
            lienzo.text(x, 83, titulo, 21, tinta)
            for fila in range(3):
                y = 109 + fila * 48
                indice = (columna + fila) % 3
                lienzo.box(x - 73, y - 18, 146, 41, _fondos[indice], 8)
                lienzo.text(x, y + 10, 'ABC'[indice], 24, _tonos[indice])
                if columna == 0:
                    lienzo.text(104, y + 10, f'Ronda {fila + 1}', 20, tinta)
        lienzo.cap('A, B y C pasan una vez por cada función')
    else:
        raise ValueError('Código de producción sin esquema')
    return lienzo.out()
