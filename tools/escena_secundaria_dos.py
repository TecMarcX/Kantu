"""Esquemas de apreciación y creación de artes escénicas, segundo de secundaria."""

from math import cos as coseno, sin as seno, pi
from figures import SVG as Lienzo, drawicon as pictograma
from figures import ink as tinta, blue as azul, mint as verde, violet as morado, white as blanco, gray as gris

_tonos = (azul, verde, morado, '#a45525', '#763e6e', '#345c72')
_fondos = ('#e2edff', '#d8f5ed', '#f0eaff', '#ffebd6', '#ffedf8', '#e2eff6')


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
    techo = 10 if unidad == ' de 10' else max(valor for _, valor in serie)
    altura = 174 / len(serie)
    grosor = min(34, altura * .61)
    for indice, (nombre, valor) in enumerate(serie):
        y = 61 + (indice + .5) * altura
        lienzo.text(202, y + 7, nombre, 21, tinta, True, 158, 'end')
        if unidad != ' %':
            lienzo.box(219, y - grosor / 2, 318, grosor, _fondos[indice], 4)
        lienzo.box(219, y - grosor / 2, 318 * valor / techo, grosor, _tonos[indice], 4)
        lienzo.text(550, y + 7, str(valor).replace('.', ',') + unidad, 22, _tonos[indice], True, 125, 'start')
    lienzo.line(218, 60, 218, 235, tinta, 2)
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


def _comparar(lienzo, tema, grupos, pie):
    _rotulo(lienzo, tema)
    for indice, (icono, lugar, rasgo, detalle) in enumerate(grupos):
        x = 197 + indice * 326
        lienzo.box(x - 157, 63, 314, 173, _fondos[indice], 14)
        if icono == '🎸':
            lienzo.oval(x - 17, 100, 17, 20, '#bf6625')
            lienzo.oval(x + 2, 100, 13, 15, '#bf6625')
            lienzo.line(x + 6, 100, x + 32, 100, '#563222', 7)
            lienzo.box(x + 29, 94, 14, 12, '#6b432b', 3)
            lienzo.dot(x - 8, 100, 6, '#452419')
            for alto in (98, 102):
                lienzo.line(x - 24, alto, x + 31, alto, '#ffe4b8', 1)
        else:
            pictograma(lienzo, x, 100, icono, 51)
        lienzo.text(x, 155, lugar, 24, _tonos[indice], w=292)
        lienzo.text(x, 189, rasgo, 21, tinta, w=284)
        lienzo.text(x, 217, detalle, 19, gris, False, 284)
    lienzo.cap(pie)


def _distribucion(lienzo, numero):
    if numero == 2:
        _rotulo(lienzo, 'Puestos de dos agrupaciones de cámara')
        for indice, (titulo, cantidad, puntos) in enumerate((
                ('Dúo', 2, [(-42, 0), (42, 0)]),
                ('Cuarteto', 4, [(-74, -14), (74, -14), (-35, 28), (35, 28)]))):
            x = 196 + 328 * indice
            lienzo.box(x - 153, 64, 306, 170, _fondos[indice], 16)
            lienzo.text(x, 96, titulo, 24, tinta)
            for orden, (dx, dy) in enumerate(puntos, 1):
                lienzo.dot(x + dx, 143 + dy, 20, _tonos[indice])
                lienzo.text(x + dx, 150 + dy, orden, 19, blanco)
            lienzo.text(x, 221, str(cantidad) + ' puestos', 20, tinta)
        lienzo.cap('Se cuentan intervenciones, no personas únicas')
        return
    if numero == 3:
        _rotulo(lienzo, 'Textura coral en un caso imaginario')
        for indice, titulo in enumerate(('Unísono', 'Polifonía')):
            x = 195 + 330 * indice
            lienzo.box(x - 151, 63, 302, 171, _fondos[indice], 14)
            lienzo.text(x, 94, titulo, 24, tinta)
            for k in range(20):
                px = x - 106 + 23.5 * (k % 10)
                py = 122 + 33 * (k // 10)
                if indice == 0 or k < 10:
                    lienzo.dot(px, py, 9, azul)
                else:
                    lienzo.box(px - 8, py - 8, 16, 16, morado, 2)
            lienzo.text(x, 195, '20 voces', 19, tinta)
            lienzo.text(x, 220, ('1 línea compartida', '2 líneas independientes')[indice], 20, tinta, w=280)
        lienzo.cap('Un símbolo por voz y una forma por línea')
        return
    _rotulo(lienzo, 'Dos formas posibles de escuchar')
    for indice, titulo in enumerate(('En torno al ensamble', 'Frente al escenario')):
        x = 197 + indice * 326
        lienzo.box(x - 156, 62, 312, 174, _fondos[indice], 16)
        lienzo.text(x, 92, titulo, 23, tinta, w=288)
        pictograma(lienzo, x, 166 if not indice else 126, '🎻', 44)
        for k in range(12):
            angulo = k * pi / 6
            px = x + (103 * coseno(angulo) if not indice else 34 * (k % 6 - 2.5))
            py = 166 + 51 * seno(angulo) if not indice else 173 + 30 * (k // 6)
            lienzo.dot(px, py, 9, _tonos[indice])
    lienzo.cap('Esquema de ubicaciones posibles del público')


def _trayecto(lienzo):
    _rotulo(lienzo, 'Arrieros en la memoria de Paucartambo')
    lienzo.box(45, 68, 208, 158, _fondos[0])
    lienzo.box(467, 68, 208, 158, _fondos[2])
    for x, tono, ciudad, region in ((149, azul, 'Majes', 'Arequipa'), (571, morado, 'Paucartambo', 'Cusco')):
        pictograma(lienzo, x, 111, '📍', 50)
        lienzo.text(x, 169, ciudad, 26, tono, w=190)
        lienzo.text(x, 203, region, 23, tinta)
    pictograma(lienzo, 360, 109, '👢', 62)
    lienzo.arrow(272, 160, 446, 160)
    lienzo.text(360, 198, 'Viaje evocado', 19, gris, w=180)
    lienzo.cap('Esquema de la relación cultural sin escala')


def _inversion(lienzo):
    _rotulo(lienzo, 'Un mismo trayecto en sentidos opuestos')
    for fila, titulo in enumerate(('Ida', 'Regreso')):
        y = 106 + 86 * fila
        lienzo.text(157, y + 8, titulo, 23, tinta, True, 115, 'end')
        for indice, marca in enumerate('ABCD'):
            x = 233 + 126 * indice
            lienzo.dot(x, y, 30, _tonos[indice])
            lienzo.text(x, y + 9, marca, 25, blanco)
            if indice < 3:
                inicio, final = (x + 39, x + 87) if not fila else (x + 87, x + 39)
                lienzo.arrow(inicio, y, final, y, tinta, 5)
    lienzo.cap('En el regreso se pasa por C antes que por B')


def _acuerdo(lienzo):
    _rotulo(lienzo, 'Del contraste al unísono')
    for indice, titulo in enumerate(('Desacuerdo', 'Pausa', 'Cooperación')):
        x = 146 + 214 * indice
        lienzo.box(x - 99, 68, 198, 164, _fondos[indice], 14)
        lienzo.text(x, 98, titulo, 21, tinta, w=178)
        for grupo in range(2):
            y = 137 + 55 * grupo
            lugar = x if indice == 1 else x + (58 if not indice and grupo else -58)
            if grupo:
                lienzo.box(lugar - 14, y - 14, 28, 28, morado, 2)
            else:
                lienzo.dot(lugar, y, 15, azul)
            if indice != 1:
                sentido = -1 if not indice and grupo else 1
                lienzo.arrow(lugar + 26 * sentido, y, lugar + 117 * sentido, y, tinta, 5)
    lienzo.cap('Dos figuras comparten la dirección al final')


def _abertura(lienzo):
    _rotulo(lienzo, 'El espacio vacío también comunica')
    for indice, titulo in enumerate(('Fila cerrada', 'Paso disponible')):
        x = 198 + 324 * indice
        lienzo.box(x - 154, 61, 308, 178, _fondos[indice], 14)
        lienzo.text(x, 89, titulo, 22, tinta)
        for pos in (-1.5, -.5, .5, 1.5):
            px = x + 36 * pos + (45 if pos > 0 else -45) * indice
            lienzo.box(px - 18, 124, 36, 36, azul, 5, blanco, 2)
        lienzo.dot(x, 200, 27, morado)
        if indice:
            lienzo.arrow(x, 167, x, 105, tinta, 4)
            for lado in (-1, 1):
                lienzo.line(x + 45 * lado, 113, x + 45 * lado, 223, verde, 2)
    lienzo.cap('Abertura de 5 y figura de 3 • margen de 1 por lado')


def _ruta_museo(lienzo):
    _rotulo(lienzo, 'Visita imaginaria inspirada en un plano')
    lienzo.box(40, 68, 187, 163, _fondos[0])
    lienzo.box(266, 68, 191, 163, _fondos[1])
    lienzo.box(491, 68, 189, 163, _fondos[2])
    pictograma(lienzo, 133, 123, '🚪', 64)
    pictograma(lienzo, 361, 123, '🧺', 59)
    for x in [552, 585, 618]:
        lienzo.dot(x, 123, 12, morado)
    lienzo.arrow(162, 155, 313, 155, tinta, 4)
    lienzo.dot(330, 155, 8, tinta)
    lienzo.arrow(391, 156, 501, 156, tinta, 4)
    lienzo.path('M512 156 Q509 88 583 89 Q654 89 658 154', 'none', tinta, 4)
    lienzo.path('M646 144 L658 156 L668 143', 'none', tinta, 4)
    for x, titulo, detalle in ((133, 'Ingreso', 'Empezar'), (361, 'Cestería', 'Ver el detalle'), (585, 'Juguetería', 'Ver el conjunto')):
        lienzo.text(x, 191, titulo, 21, tinta)
        lienzo.text(x, 217, detalle, 18, gris, w=167)
    lienzo.cap('Recorrido inventado para la escena de mesa')


def _instantes(lienzo, titulo, filas, pie):
    _rotulo(lienzo, titulo)
    for fila, datos in enumerate(filas):
        y = 63 + 58 * fila
        for columna, texto in enumerate(datos):
            ancho = (156, 227, 227)[columna]
            x = (47, 213, 450)[columna]
            lienzo.box(x, y, ancho, 52, _fondos[columna], 8)
            lienzo.lines(x + ancho / 2, y + 26, texto, w=ancho - 14, h=46, sz=20,
                         c=tinta if columna else _tonos[fila], n=2)
    lienzo.cap(pie)


def _maqueta(lienzo):
    _rotulo(lienzo, 'Una relación cambia en la miniatura')
    for indice, titulo in enumerate(('Objeto en la mesa', 'Objeto compartido')):
        x = 196 + 328 * indice
        lienzo.box(x - 153, 62, 306, 172, _fondos[indice], 14)
        lienzo.text(x, 91, titulo, 21, tinta)
        lienzo.box(x - 98, 140, 100, 54, blanco, 9, gris, 2)
        for dx, dy in [(-120, 166), (-49, 118), (-49, 215)]:
            lienzo.dot(x + dx, dy, 13, azul)
        lienzo.dot(x + 116, 166, 15, morado)
        if indice:
            lienzo.arrow(x - 63, 166, x + 30, 166, verde, 4)
        pictograma(lienzo, x + (62 if indice else -48), 166, '📕', 38)
    lienzo.cap('Observa qué cambia al acercar el libro')


def _orientaciones(lienzo):
    _rotulo(lienzo, 'El público rodea tres lados de una mesa')
    lienzo.box(185, 79, 350, 105, _fondos[0], 12, azul, 3)
    lienzo.text(360, 109, 'Mesa', 23, tinta)
    for centro, y, destino, final in [(224, 135, 131, 135), (496, 135, 589, 135), (360, 149, 360, 199)]:
        lienzo.dot(centro, y, 18, morado)
        lienzo.arrow(centro, y, destino, final, tinta, 5)
    for k in (-1, 0, 1):
        lienzo.dot(103, 135 + 39 * k, 12, verde)
        lienzo.dot(617, 135 + 39 * k, 12, verde)
        lienzo.dot(360 + 50 * k, 221, 12, verde)
    lienzo.cap('Una tarjeta orientada hacia cada zona')


def escena_dos(clave):
    """Devuelve la representación visual propia del caso de cada ficha."""
    numero = int(clave)
    lienzo = Lienzo((numero + 2) % 5)
    lienzo.box(19, 12, 682, 236, blanco, 18)
    tarjetas = {
        4: ('El programa de una presentación coral', [('🖊️', 'Julia', 'Composición de la obra'), ('🗂️', 'Elena', 'Arreglo para voces'), ('👥', 'Coro', 'Interpretación en conjunto')], 'Ejemplo ficticio con Pilar en la dirección'),
        6: ('Formas de compartir la música criolla', [('🏠', 'Jarana', 'Encuentro cotidiano'), ('🏛️', 'Centro musical', 'Práctica organizada'), ('🎭', 'Escenario', 'Selección de momentos')], 'Cada espacio revela una parte de la tradición'),
        7: ('El traje de Coya de Sapallanga', [('🧵', 'Confección', 'Taller de Pelayo García Ramos'), ('🎁', 'Obsequio', 'Agripina Castro'), ('🎭', 'Uso escénico', 'Alicia Maguiña')], 'La procedencia permite distinguir los aportes'),
        8: ('Tres pistas para interpretar el wititi', [('⛰️', 'Paisaje', 'Valle del Colca'), ('🌧️', 'Calendario', 'Estación lluviosa'), ('👥', 'Formación', 'Grupos de parejas')], 'Encuentro, cortejo y ciclo agrícola'),
        9: ('K’ajchas en el calendario de Urinsaya', [('🌧️', 'Nov. y dic.', 'Taripakuy antes de las lluvias'), ('📍', '20 de enero', 'Fiesta de San Sebastián'), ('🌾', 'Mayo y junio', 'Liwacuy por la cosecha')], 'Una danza en distintas ocasiones de Carabaya'),
        12: ('La sátira en Mercedes Achachi', [('🎭', 'Recurso', 'Máscaras y pelucas'), ('🏛️', 'Personajes', 'Autoridades coloniales'), ('💬', 'Lectura', 'Crítica de sus actitudes')], 'Vilquechico, provincia de Huancané'),
        14: ('Cómo se construye la parodia en la chonguinada', [('👞', 'Modelo', 'Baile de salón'), ('🧵', 'Exageración', 'Paso afectado y adornos'), ('🎭', 'Efecto posible', 'Humor sobre el prestigio')], 'Una interpretación con evidencias de Junín'),
        16: ('Materiales de tres ejemplares del museo', [('🎭', 'Bufón o clon', 'Malla metálica de Cajamarca'), ('🌳', 'Huacón', 'Madera de aliso en Junín'), ('🎨', 'Diablo caporal', 'Hojalata pintada en Puno')], 'Distingue el soporte del acabado superficial'),
        17: ('Danza de las tijeras y trabajo compartido', [('👥', 'Danza', 'Sonia Rosa López Ancco'), ('🎻', 'Violín', 'Mauro Gamboa García'), ('🗣️', 'Arpa y docencia', 'Adrián Berrocal Arango')], 'Tres trayectorias destacadas por Cultura'),
        18: ('Un texto admite varias puestas', [('📝', 'Dramaturgia', 'Acciones y diálogos'), ('🎬', 'Dirección', 'Decisiones de montaje'), ('🎭', 'Interpretación', 'Cuerpo y voz')], '¿Quién decidió la posición de los personajes?'),
        19: ('Una obra llega a otra comunidad', [('📍', 'Contexto', 'Una faena comunal'), ('📄', 'Programa', 'Explica la tarea compartida'), ('💬', 'Recepción', 'El público interpreta')], 'Una nota puede orientar sin revelar el final'),
        22: ('Un motivo para invitar a participar', [('🗂️', 'Acercar', 'Una tarjeta al centro'), ('🕒', 'Esperar', 'Tiempo para responder'), ('👥', 'Recibir', 'Otra figura se acerca')], 'La relación puede conservarse al cambiar el color'),
        25: ('Tres medios para dar la bienvenida', [('✋', 'Gesto', 'Señalar el lugar'), ('📄', 'Tarjeta', 'Abrir un espacio'), ('💬', 'Palabra', 'Invitar a pasar')], 'Un criterio común para valorar la intención'),
        29: ('Una mesa y dos necesidades', [('📚', 'Lectura', 'Exponer libros'), ('🖼️', 'Arte', 'Mostrar dibujos'), ('🕒', 'Propuesta', 'Probar dos turnos')], 'La decisión transforma el conflicto inicial'),
        31: ('Un recuerdo explica el cambio', [('📘', 'Hoy', 'Cubierta reparada'), ('📄', 'Una semana antes', 'Hoja suelta'), ('📘', 'Hoy', 'Comparte el cuaderno')], 'El objeto une el recuerdo y el presente'),
        32: ('Una acción que sucede fuera de escena', [('🚪', 'Puerta', 'Retiran el afiche'), ('🪟', 'Ventana', 'Aparece en otro panel'), ('🔍', 'Pista común', 'Una cometa de tres colas')], 'La marca exclusiva permite conectar las versiones'),
        34: ('La reportera pasa a presentar la feria', [('📝', 'Antes', 'Anota en una libreta'), ('⭐', 'Se conserva', 'Insignia con estrella'), ('🎤', 'Después', 'Se dirige al público')], 'Cambia la tarea de un mismo personaje'),
        35: ('Una obra contiene otra representación', [('🏫', 'Marco', 'Preparan una función'), ('🎭', 'Escena interna', 'Representan un viaje'), ('💬', 'Regreso', 'Revisan el ensayo')], 'Dos niveles de ficción conectados'),
        36: ('Del documento público a la escena propia', [('📖', 'Fuente', 'Plano de una sala'), ('🔍', 'Observación', 'Ingreso y secciones'), ('📝', 'Decisión propia', 'Una feria con dos accesos')], 'Registra lo consultado y lo inventado')
    }
    pares = {
        1: ('Dos cajoneadas peruanas de 2026', [('📣', 'Marzo', 'Contra el racismo', 'Acción colectiva'), ('🪘', 'Agosto', 'Legado afroperuano', '25 años de la declaratoria')], 'Un instrumento compartido en dos convocatorias'),
        10: ('Canto y zapateo con dos acompañamientos', [('🎻', 'Hatajo de Negritos', 'Violín', 'Instrumento de cuerda'), ('🎸', 'Pallitas', 'Guitarra', 'Instrumento de cuerda')], 'Dos fuentes de timbre en la costa central'),
        11: ('Abuelitos de dos localidades', [('🏘️', 'Huaribamba', 'Huancavelica', 'Cambio de voz y máscara'), ('📍', 'Quipán', 'Lima', 'Arpa y contraste de gestos')], 'Calendarios y recursos de cada comunidad'),
        15: ('Objetivos en los Diablicos de Huancabamba', [('🎭', 'Diablicos', 'Quieren tomar la imagen', 'Figuras fantásticas'), ('🛡️', 'Arcángel Miguel', 'Busca proteger la imagen', 'Recurre a la astucia')], 'Conflicto dramático en una representación de Piura'),
        42: ('Lo que cambia en la siguiente prueba', [('⏱️', 'Ensayo inicial', '4 segundos de lectura', '¿Se lee desde cada lugar?'), ('⏱️', 'Nueva prueba', '7 segundos de lectura', 'Misma orientación')], 'Tres segundos más para evaluar la lectura')
    }
    cuadros = {
        28: ('Tres versiones de una espera', [('Prueba inicial', 'Sin pausa', 'Avance continuo'), ('Variante 1', 'Pausa de 6 s', 'Grupo quieto'), ('Variante 2', 'Pausa de 6 s', 'Grupo se acerca')], 'Compara las dos variantes de igual duración'),
        30: ('Dos espacios en el mismo momento', [('Instante', 'En el aula', 'En la entrada'), ('1', 'Se muestra el aviso', 'La figura espera'), ('2', 'Se mantiene el aviso', 'La figura reacciona')], 'El aviso aparece antes de la reacción'),
        40: ('Señales para coordinar la función', [('Caja lista', 'Apoyo visual', 'Muestra el dibujo'), ('Dibujo visible', 'Narración', 'Describe el cambio'), ('Fin de frase', 'Coordinación', 'Señala el cierre')], 'Cada acción depende de una señal anterior')
    }
    if numero in tarjetas:
        _tarjetas(lienzo, *tarjetas[numero])
    elif numero in pares:
        _comparar(lienzo, *pares[numero])
    elif numero in cuadros:
        _instantes(lienzo, *cuadros[numero])
    elif numero in (2, 3, 5):
        _distribucion(lienzo, numero)
    elif numero == 13:
        _trayecto(lienzo)
    elif numero == 20:
        _barras(lienzo, 'Asistencia al teatro en el Perú • 14 años a más',
                [('2019', 9.7), ('2021', 2.0), ('2024', 8.6)],
                'Al menos una vez en doce meses • ENAPRES', ' %')
    elif numero == 21:
        _barras(lienzo, 'Tres razones de inasistencia al teatro en 2024',
                [('Falta de interés', 50.5), ('Falta de tiempo', 24.6), ('Falta de dinero', 9.0)],
                'Porcentaje de no asistentes • 14 años a más', ' %')
    elif numero == 23:
        _inversion(lienzo)
    elif numero == 24:
        _acuerdo(lienzo)
    elif numero == 26:
        _abertura(lienzo)
    elif numero == 27:
        _ruta_museo(lienzo)
    elif numero == 33:
        _maqueta(lienzo)
    elif numero == 37:
        _cronograma(lienzo, 'Un mensaje en el momento previsto • segundos', 16, [0, 4, 8, 13, 16],
                    [('Acción', [(0, 8, 'Revisar la caja', 0)]), ('Voz', [(8, 13, 'Dar la noticia', 1)]),
                     ('Sobretítulo', [(8, 13, 'Texto visible', 2)])], 'Voz y texto coinciden durante 5 segundos')
    elif numero == 38:
        _cronograma(lienzo, 'Audiodescripción en una pausa • segundos', 9, [0, 3, 6, 9],
                    [('Diálogo', [(0, 9, 'Pausa de 9 s', 0)]), ('Descripción', [(0, 6, 'Frase de 6 s', 1),
                                                                                      (6, 9, '3 s libres', 2)])],
                    'La descripción termina antes del siguiente diálogo')
    elif numero == 39:
        _orientaciones(lienzo)
    elif numero == 41:
        _barras(lienzo, 'Reconocen el relevo en dos pruebas ficticias',
                [('Inicial', 4), ('Con entrega', 8)], 'Diez observadores distintos en cada prueba', ' de 10')
    else:
        raise ValueError('Esquema escénico no registrado')
    return lienzo.out()
