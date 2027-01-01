"""Esquemas originales de hábitos saludables para segundo de secundaria."""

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


def _cuadro(lienzo, titulo, filas, pie):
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


def _bandas(lienzo, titulo, filas, pie):
    _rotulo(lienzo, titulo)
    altura = 165 / len(filas)
    for indice, (rotulo, partes) in enumerate(filas):
        y = 66 + altura * (indice + .5)
        lienzo.text(164, y + 8, rotulo, 22, tinta, True, 122, 'end')
        total = sum(valor for valor, _, _ in partes)
        x = 183
        for valor, nombre, tono in partes:
            ancho = 483 * valor / total
            lienzo.box(x, y - 25, ancho - 1, 50, _tonos[tono], 5)
            if nombre:
                lienzo.text(x + ancho / 2, y + 7, nombre, 20, blanco, w=ancho - 8)
            x += ancho
    lienzo.cap(pie)


def _comparar(lienzo, titulo, medidas, pie, unidad='', limite=None):
    _rotulo(lienzo, titulo)
    techo = limite or max(valor for etiqueta, valor in medidas)
    paso = 170 / len(medidas)
    for indice, (etiqueta, valor) in enumerate(medidas):
        y = 63 + paso * (indice + .5)
        lienzo.text(212, y + 7, etiqueta, 20, tinta, True, 165, 'end')
        lienzo.box(225, y - 19, 311 * valor / techo, 38, _tonos[indice], 6)
        lienzo.text(557, y + 7, str(valor).replace('.', ',') + unidad, 21, _tonos[indice], True, 118, 'start')
    lienzo.line(224, 66, 224, 230, tinta, 2)
    lienzo.cap(pie)


def _escala(lienzo):
    _rotulo(lienzo, 'Percepción del esfuerzo en una escala orientativa')
    for valor in range(11):
        x = 75 + 57 * valor
        color = azul if valor in (5, 6) else morado if valor in (7, 8) else gris
        lienzo.dot(x, 109, 22, color)
        lienzo.text(x, 116, valor, 21, blanco)
    for inicio, texto, tono, y in [(5, 'Moderada', azul, 166), (7, 'Vigorosa', morado, 214)]:
        x = 75 + inicio * 57
        lienzo.path(f'M{x} 136 V{y - 9} H{x + 57} V136', 'none', tono, 3)
        lienzo.text(x - 21, y - 2, texto + '  ' + str(inicio) + ' y ' + str(inicio + 1), 23, tono, True, 275, 'end')
    lienzo.cap('Las cifras orientan y no son metas individuales')


def _recuperacion(lienzo):
    _rotulo(lienzo, 'Recuperación simulada en dos momentos')
    for indice, (etiqueta, datos) in enumerate((
            ('Latidos por minuto', [(104, 90), (102, 92)]),
            ('Ciclos por minuto', [(24, 18), (22, 18)]))):
        x = 193 + 332 * indice
        lienzo.box(x - 155, 62, 310, 175, _fondos[indice], 11)
        lienzo.text(x, 87, etiqueta, 21, tinta)
        for k, (antes, despues) in enumerate(datos):
            y = 116 + k * 46
            tono = (azul, morado)[k]
            lienzo.text(x - 120, y + 7, ('A', 'B')[k], 21, tono)
            lienzo.box(x - 86, y - 16, 64, 35, blanco, 6)
            lienzo.text(x - 54, y + 8, antes, 21, tono)
            lienzo.arrow(x - 12, y, x + 34, y, gris, 3)
            lienzo.box(x + 51, y - 16, 64, 35, blanco, 6)
            lienzo.text(x + 83, y + 8, despues, 21, tono)
        lienzo.text(x - 54, 214, 'Minuto 1', 19, tinta)
        lienzo.text(x + 83, 214, 'Minuto 3', 19, tinta)
    lienzo.cap('Compara la misma variable en el mismo instante')


def _horario(lienzo):
    _rotulo(lienzo, 'Práctica prevista durante una ola de calor')
    for x, valor in [(54, '9:40'), (326, '10:00'), (666, '10:25')]:
        lienzo.text(x, 98, valor, 23, tinta)
        lienzo.line(x, 107, x, 198, gris, 2)
    lienzo.box(55, 116, 270, 62, azul, 6)
    lienzo.box(327, 116, 338, 62, _tonos[3], 6)
    lienzo.text(190, 155, '20 min antes', 22, blanco)
    lienzo.text(496, 155, '25 min de coincidencia', 22, blanco, w=307)
    lienzo.text(360, 222, 'Franja de exposición que se debe evitar de 10 a. m. a 4 p. m.', 20, tinta, w=605)
    lienzo.cap('Revisar todo el horario con el docente')


def _esquina(lienzo):
    _rotulo(lienzo, 'Un aviso antes de cambiar de dirección')
    for indice, titulo in enumerate(('Aviso en la esquina', 'Aviso anticipado')):
        x = 197 + indice * 326
        lienzo.box(x - 155, 65, 310, 168, _fondos[indice], 16)
        lienzo.text(x, 95, titulo, 21, tinta, w=280)
        lienzo.line(x - 116, 193, x + 81, 193, blanco, 31)
        lienzo.line(x + 81, 193, x + 81, 127, blanco, 31)
        lienzo.arrow(x - 111, 193, x - 71, 193, gris, 4)
        lienzo.arrow(x + 81, 180, x + 81, 121, gris, 4)
        lugar = x + 81 if not indice else x - 43
        lienzo.dot(lugar, 193, 11, morado)
        if indice:
            lienzo.line(lugar + 16, 193, x + 58, 193, verde, 6)
            lienzo.text(x, 154, 'Margen', 19, verde)
    lienzo.cap('El punto morado marca la señal de giro')


def _llegada(lienzo):
    _rotulo(lienzo, 'Zona de llegada en un plano de papel')
    lienzo.box(47, 109, 161, 85, _fondos[0], 12)
    lienzo.text(128, 141, 'Espera', 22, azul)
    for dx in (-32, 0, 32):
        lienzo.dot(128 + dx, 170, 10, azul)
    lienzo.arrow(222, 152, 275, 152, gris, 5)
    lienzo.box(287, 70, 196, 156, _fondos[1], 12)
    lienzo.text(385, 108, 'Llegada', 23, verde)
    lienzo.dot(385, 148, 20, verde)
    lienzo.text(385, 201, 'Área reservada', 19, tinta)
    lienzo.arrow(496, 152, 545, 152, gris, 5)
    lienzo.box(558, 109, 120, 85, _fondos[2], 12)
    lienzo.text(618, 158, 'Salida', 22, morado)
    lienzo.cap('Otra figura espera hasta la autorización docente')


def _alcance(lienzo):
    _rotulo(lienzo, 'El material antes de un pase • vista superior')
    for indice, titulo in enumerate(('Fuera del alcance', 'Al frente con apoyo')):
        x = 196 + 328 * indice
        lienzo.box(x - 153, 63, 306, 172, _fondos[indice], 15)
        lienzo.text(x, 93, titulo, 20, tinta, w=286)
        lienzo.box(x - 56, 150, 112, 38, _tonos[indice], 15)
        lienzo.dot(x, 164, 24, tinta)
        lienzo.path(f'M{x - 10} 146 l10 -13 l10 13 Z', tinta)
        lienzo.line(x - 43, 202, x + 43, 202, gris, 8)
        lugar = (x, 115) if indice else (x - 113, 217)
        lienzo.dot(*lugar, 13, morado, blanco, 3)
    lienzo.cap('La figura mira hacia arriba • el círculo es el material')


def _variedades(lienzo):
    _rotulo(lienzo, 'Muestras y variedades de papas en una feria')
    for indice, serie in enumerate(('AAAAAAAAA', 'AABBCC')):
        y = 110 + 79 * indice
        lienzo.text(139, y + 7, 'Puesto ' + ('A', 'B')[indice], 20, tinta, True, 101, 'end')
        for k, letra in enumerate(serie):
            x = 179 + 50 * k
            lienzo.oval(x, y, 21, 19, _tonos['ABC'.index(letra)])
            lienzo.text(x, y + 7, letra, 19, blanco)
        lienzo.text(632, y + 7, str(len(set(serie))) + (' tipo' if not indice else ' tipos'), 19, tinta, w=82)
    lienzo.cap('Cada letra indica una variedad documentada')


def _minerales(lienzo):
    _rotulo(lienzo, 'Dos minerales por 100 g • registros del INS de 2017')
    for indice, (titulo, serie) in enumerate([('Calcio en mg', (236, 171)), ('Hierro en mg', (7.32, 15))]):
        x = 194 + 332 * indice
        lienzo.box(x - 154, 64, 308, 170, _fondos[indice], 15)
        lienzo.text(x, 94, titulo, 21, tinta)
        for fila, valor in enumerate(serie):
            y = 135 + 57 * fila
            lienzo.text(x - 115, y + 6, ('A 1', 'A 11')[fila], 18, tinta, w=45)
            lienzo.box(x - 82, y - 16, 157 * valor / max(serie), 32, (azul, morado)[fila], 5)
            lienzo.text(x + 112, y + 7, str(valor).replace('.', ','), 19, tinta, w=56)
    lienzo.cap('A 1 = kiwicha  •  A 11 = cañihua parda')


def _lavado(lienzo):
    _rotulo(lienzo, 'Puntos de lavado y tres condiciones necesarias')
    for indice, titulo in enumerate(('Punto', 'Agua', 'Jabón', 'Acceso libre', 'Cumple')):
        lienzo.text(105 + 127 * indice, 87, titulo, 19, tinta, w=112)
    for fila, valores in enumerate([(1, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1)]):
        y = 111 + 34 * fila
        lienzo.text(105, y + 7, 'ABCD'[fila], 20, tinta)
        for k, valor in enumerate([*valores, all(valores)]):
            x = 232 + 127 * k
            tono = 1 if valor else 3
            lienzo.box(x - 54, y - 14, 108, 29, _fondos[tono], 6)
            lienzo.text(x, y + 7, 'Sí' if valor else 'No', 19, _tonos[tono])
    lienzo.cap('Cumplen dos de cuatro puntos en esta simulación')


def salud_dos(clave):
    """Material de análisis en papel. Los registros corporales son ficticios."""
    numero = int(clave)
    lienzo = Lienzo((numero + 3) % 5)
    lienzo.box(19, 12, 682, 236, blanco, 18)
    tarjetas = {
        1: ('El propósito del movimiento', [('🚶', 'Traslado', 'Llegar a una muestra'), ('📋', 'Ejercicio', 'Práctica planificada'), ('🏐', 'Deporte', 'Juego con reglas')], 'Las tres situaciones implican actividad física'),
        2: ('Tres demandas de una actividad', [('💪', 'Fuerza', 'Producir tensión muscular'), ('🫁', 'Resistencia', 'Mantener una tarea'), ('⚡', 'Velocidad', 'Responder en poco tiempo')], 'Una tarea puede combinar las tres capacidades'),
        3: ('Una carpeta ligera en dos viñetas', [('📂', 'Mantener', 'Codo quieto y tensión'), ('↗️', 'Acercar', 'Cambia el ángulo del codo'), ('🔍', 'Comparar', 'Estabilizar y mover')], 'Puede haber tensión sin desplazamiento visible'),
        7: ('Una experiencia deportiva inclusiva', [('🚪', 'Acceso', 'Entrada y señales útiles'), ('👥', 'Elección', 'Opciones de práctica'), ('💬', 'Seguimiento', 'Comentar la participación')], 'Elegir una actividad también importa'),
        12: ('Preparar una respuesta precisa', [('👁️', 'Reconocer', 'Distinguir dos símbolos'), ('✋', 'Ensayar', 'Gesto cómodo y sin prisa'), ('🛑', 'Revisar', 'Pausa o ajuste de alcance')], 'Separar comprensión y ejecución'),
        13: ('Un cierre ficticio de seis minutos', [('↘️', '2 minutos', 'Reducir el ritmo'), ('🪑', '2 minutos', 'Descanso con apoyo'), ('📝', '2 minutos', 'Revisar opciones')], 'Ante malestar, detenerse y avisar al adulto'),
        15: ('Dos rutas pendientes de revisión', [('💧', 'Ruta de 18 m', 'Tramo de piso mojado'), ('🚧', 'Ruta de 24 m', 'Salida bloqueada'), ('📋', 'Decisión', 'Verificación adulta')], 'Comprobar la seguridad antes de elegir la ruta'),
        17: ('Recepción de un salto en una ilustración', [('👣', 'Contacto', 'Apoyos en el suelo'), ('↘️', 'Amortiguación', 'Flexión controlada'), ('🧍', 'Estabilidad', 'Equilibrio al finalizar')], 'La posición final no muestra toda la transición'),
        20: ('Orden para recoger el material', [('🛑', 'Alto', 'Detener todas las estaciones'), ('🔍', 'Verificación', 'Zona libre y material quieto'), ('✅', 'Autorización', 'El adulto indica el momento')], 'Una señal de alto aún no autoriza la entrada'),
        22: ('Comensalidad y convivencia en una feria', [('🍽️', 'Encuentro', 'Conocer preparaciones'), ('📄', 'Información', 'Fichas de ingredientes'), ('🤝', 'Elección', 'Participación voluntaria')], 'Compartir la mesa admite distintas elecciones'),
        24: ('Prácticas que conservan la diversidad', [('📍', 'Paymakis', 'Trabajo comunal en Apurímac'), ('⛰️', 'Cuyocuyo', 'Andenes en Puno'), ('🌱', 'Cultivos', 'Diversidad y saberes')], 'Estudiar el acceso requiere datos adicionales'),
        26: ('Distintas preparaciones de papa y tarwi', [('🍽️', 'Puno', 'Picante con maní'), ('🥣', 'La Libertad', 'Chupe con habas'), ('🥔', 'Huánuco', 'Crema de tarwi')], 'Tres ejemplos del recetario del MINAM'),
        27: ('Una noticia de pesca con límites definidos', [('🐟', 'Especie', 'Anchoveta'), ('🌊', 'Zona', 'Norte y centro del litoral'), ('📄', 'Periodo', 'Segunda temporada de 2026')], 'Consultar la disposición vigente para cada caso'),
        32: ('La castaña peruana en la tabla del INS', [('🌰', 'Código D 13', '100 g de base comestible'), ('📊', 'Grasa total', '69,0 g en esa referencia'), ('🔍', 'Tipo de grasa', 'Requiere otro dato')], 'El total no indica la proporción de cada tipo'),
        36: ('Una jornada libre de alcohol', [('👀', 'Percepción', 'Reconocer riesgos'), ('⏱️', 'Reacción', 'Responder al aviso'), ('🤝', 'Apoyo', 'Acudir al adulto a cargo')], 'El alcohol puede alterar las decisiones del juego'),
        37: ('Proteger el aire en todo el recorrido', [('🚪', 'Acceso', 'Ingreso y salida'), ('🏫', 'Actividad', 'Cancha y graderías'), ('👥', 'Espera', 'Filas y descanso')], 'Ambientes libres de humo también fuera de la cancha'),
        39: ('Una salida segura ante la presión', [('💬', 'Decisión', 'Negativa breve y clara'), ('🚶', 'Salida', 'Apartarse con apoyo'), ('🤝', 'Ayuda', 'Hablar con un adulto')], 'La situación puede comunicarse en privado'),
        40: ('Un aviso de higiene bucal basado en el MINSA', [('🪥', 'Acción', 'Cepillado con pasta con flúor'), ('⏰', 'Frecuencia', 'Al menos dos veces al día'), ('💬', 'Acceso', 'Símbolos y explicación')], 'Comprobar la claridad del mensaje sin inspecciones'),
        41: ('Objetos de higiene y organización personal', [('👕', 'Muda', 'Ropa limpia y seca'), ('🧺', 'Ropa usada', 'Separar para su lavado'), ('🔐', 'Privacidad', 'Apoyo sin inspecciones')], 'Cada toalla de aseo es de uso individual')
    }
    cuadros = {
        9: ('Dos conteos cardiacos ficticios', [('Tarjeta', 'Conversión a 60 s', 'Latidos por minuto'), ('A • 15 s', '24 × 4', '96 estimados'), ('B • 30 s', '45 × 2', '90 estimados')], 'La comparación usa un mismo intervalo'),
        10: ('El efecto de un ciclo dudoso', [('Intervalo', 'Conteo posible', 'Ciclos por minuto'), ('15 segundos', '5 o 6 ciclos', '20 o 24'), ('30 segundos', '10 u 11 ciclos', '20 o 22')], 'Datos simulados • la primera diferencia es mayor'),
        21: ('Una tarea repetida en dos horarios ficticios', [('Momento', 'Bloques', 'Qué revisar'), ('Mañana', '3 con uso del brazo', 'Esfuerzo y duración'), ('Tarde', '4 con uso del brazo', 'Recuperación')], 'El recuento no establece un límite personal'),
        28: ('Descartables en dos jornadas simuladas', [('Jornada', 'Envases y asistentes', 'Promedio'), ('A', '60 ÷ 40', '1,5 por persona'), ('B', '60 ÷ 60', '1 por persona')], 'Igual cantidad total con diferente asistencia'),
        29: ('La leyenda de las tablas del INS de 2017', [('Registro', 'Significado', 'Lectura'), ('0,0', 'Ausencia o trazas', 'Valor numérico'), ('•', 'Dato no reportado', 'No sustituir por 0')], 'Un dato desconocido impide calcular la diferencia'),
        31: ('Proteína en dos masas de referencia • INS 2017', [('Registro', 'Base de 100 g', 'Cálculo para 50 g'), ('T 37', '11,6 g', '5,8 g'), ('T 53', '6,4 g', '3,2 g')], 'T 37 = tarwi cocido  •  T 53 = lentejas chicas cocidas'),
        33: ('Vitamina C por 100 g • registros del INS de 2017', [('Fruta', 'Miligramos', 'Gramos'), ('Camu camu', '2 780 mg', '2,78 g'), ('Aguaymanto', '43,3 mg', '0,0433 g')], 'Para expresar los miligramos en gramos, divide entre 1 000')
    }
    if numero in tarjetas:
        _tarjetas(lienzo, *tarjetas[numero])
    elif numero in cuadros:
        _cuadro(lienzo, *cuadros[numero])
    elif numero == 4:
        _bandas(lienzo, 'Respuesta simulada de 1,5 segundos', [
            ('Tiempo', [(0.6, 'Reacción • 0,6 s', 0), (0.9, 'Movimiento • 0,9 s', 1)])],
            'Señal en 2,0 s • inicio en 2,6 s • final en 3,5 s')
    elif numero == 5:
        _cronograma(lienzo, 'Tiempo activo y pausas en dos modelos • minutos', 17, [0, 4, 8, 12, 14, 17],
                    [('A', [(k * 5, k * 5 + 4, '4', 0) for k in range(3)]),
                     ('B', [(k * 3, k * 3 + 2, '2', 1) for k in range(6)])],
                    '12 minutos activos en cada fila • pausas en blanco')
    elif numero == 6:
        _bandas(lienzo, 'Jornada ficticia • tiempo activo en minutos', [
            ('Actividad', [(15, 'Mañana 15', 0), (20, 'Escuela 20', 2), (25, 'Tarde 25', 1)])],
            'Suma de periodos sin superposición = 60 minutos')
    elif numero == 8:
        _escala(lienzo)
    elif numero == 11:
        _recuperacion(lienzo)
    elif numero == 14:
        _horario(lienzo)
    elif numero == 16:
        _esquina(lienzo)
    elif numero == 18:
        _llegada(lienzo)
    elif numero == 19:
        _alcance(lienzo)
    elif numero == 23:
        _variedades(lienzo)
    elif numero == 25:
        _bandas(lienzo, 'Producción de granos andinos en 2025 • MIDAGRI', [
            ('Estimación', [(80, 'Quinua • cerca del 80 %', 0), (20, 'Otros', 2)])],
            'El porcentaje se refiere a producción, no a consumo')
    elif numero == 30:
        _bandas(lienzo, 'Yuca sancochada • fila U 37 del INS de 2017', [
            ('Por 100 g', [(34.6, 'Disponibles 34,6 g', 0), (1.8, '', 2)])],
            '34,6 g disponibles + 1,8 g de fibra = 36,4 g totales')
        lienzo.text(430, 216, 'El segmento morado representa la fibra', 19, morado, w=469)
    elif numero == 34:
        _minerales(lienzo)
    elif numero == 35:
        _bandas(lienzo, 'Agua por 100 g de quinua • INS de 2017', [
            ('A 54', [(11.5, '', 0), (88.5, '88,5 g de materia seca', 2)]),
            ('A 53 cocida', [(79, '79 g de agua', 0), (21, '21 g', 2)])],
            'En azul, agua • A 54 registra 11,5 g y A 53 registra 79 g')
    elif numero == 38:
        _comparar(lienzo, 'Consumo declarado en el último año • estudio 2024',
                  [('Cigarrillos electrónicos', 10.8), ('Tabaco convencional', 9.0)],
                  'DEVIDA • 1,8 puntos porcentuales de diferencia', ' %')
    elif numero == 42:
        _lavado(lienzo)
    else:
        raise ValueError('Esquema de vida saludable no registrado')
    return lienzo.out()
