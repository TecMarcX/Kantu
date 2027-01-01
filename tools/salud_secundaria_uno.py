"""Esquemas originales de vida saludable para primero."""
from figures import SVG as Lienzo, mint as verde, blue as azul, violet as morado
from figures import gold as amarillo, white as blanco, gray as gris, ink as tinta
from figures import drawicon as ilustrar

_colores = (azul, verde, morado)
_pasteles = ('#d5e7fe', '#d2f3e8', '#f1e7ff')
_naranja = "#b95320"
_palido = "#fff1d5"


def _icono(dibujo, x, y, simbolo, medida):
    if not ilustrar(dibujo, x, y, simbolo, medida):
        raise ValueError('Falta un pictograma para la ficha ' + simbolo)


def _banda(dibujo, titulo, cierre):
    dibujo.text(360, 44, titulo, 29)
    dibujo.box(25, 63, 670, 183, blanco, 17)
    dibujo.cap(cierre)


def _contraste(dibujo, titulo, cierre, *carteles):
    dibujo.text(360, 46, titulo, 28)
    ancho = 670 / len(carteles)
    for i, (simbolo, texto, detalle) in enumerate(carteles):
        centro = 25 + ancho * (i + .5)
        dibujo.box(centro - ancho / 2 + 4, 62, ancho - 8, 184, blanco, 15)
        _icono(dibujo, centro, 106, simbolo, 68)
        dibujo.text(centro, 173, texto, 26, _colores[i], w=ancho-25)
        dibujo.lines(centro, 210, detalle, w=ancho-27, h=55, sz=23, n=2)
    dibujo.cap(cierre)


def _tabla(dibujo, titulo, cierre, *filas):
    dibujo.text(360, 44, titulo, 29)
    ancho = 660 / len(filas[0])
    alto = 190 / len(filas)
    for f, fila in enumerate(filas):
        for c, valor in enumerate(fila):
            x, y = 30 + ancho * c, 61 + alto * f
            fondo = blanco if f else _colores[c % 3]
            color = tinta if f else blanco
            dibujo.box(x + 2, y, ancho - 4, alto - 4, fondo, 8)
            dibujo.text(x + ancho / 2, y + alto / 2 + 6, valor, 24, color, w=ancho-20)
    dibujo.cap(cierre)


def _intervalos(dibujo, titulo, cierre, etiquetas, franjas):
    """Traza horas y minutos a escala para hallar la franja común."""
    _banda(dibujo, titulo, cierre)
    paso = 440 / (len(etiquetas) - 1)
    for i, etiqueta in enumerate(etiquetas):
        x = 214 + paso * i
        dibujo.line(x, 103, x, 232, '#d7e4ef', 2)
        dibujo.text(x, 91, etiqueta, 20, gris, w=paso-3)
    for i, (texto, inicio, fin) in enumerate(franjas):
        y = 124 + i * 43
        dibujo.text(118, y + 7, texto, 22, _colores[i], w=166)
        dibujo.box(214 + inicio * paso, y-14, (fin-inicio)*paso, 28, _colores[i], 6)


def _puntos(dibujo, titulo, cierre, filas):
    _banda(dibujo, titulo, cierre)
    maximo = max(total for _, _, total in filas)
    paso = 378 / maximo
    radio = min(14, paso * .38)
    for i, (texto, activos, total) in enumerate(filas):
        y = 154 + (i - (len(filas)-1)/2) * (75 if len(filas)==2 else 53)
        dibujo.text(125, y+7, texto, 23, tinta, w=175)
        for j in range(total):
            color = _colores[i] if j < activos else '#e6eef6'
            dibujo.dot(220+(j+.5)*paso, y, radio, color, _colores[i] if j < activos else '#9daebd', 2)
        dibujo.text(641, y+7, f'{activos}/{total}', 22, _colores[i], w=78)


def _duraciones(dibujo, titulo, cierre, *partes):
    _banda(dibujo, titulo, cierre)
    total = sum(t for _,t in partes)
    inicio = 53
    for i, (nombre, minutos) in enumerate(partes):
        ancho = 614 * minutos / total
        centro = inicio + ancho/2
        dibujo.box(inicio+2, 106, ancho-4, 84, _colores[i], 12)
        dibujo.text(centro, 140, nombre, 23, blanco, w=ancho-15)
        dibujo.text(centro, 174, str(minutos)+' min', 24, blanco, w=ancho-15)
        dibujo.text(inicio, 224, str(sum(t for _,t in partes[:i])), 22, gris)
        inicio += ancho
    dibujo.text(667, 224, total, 22, gris)


def _angulos(dibujo):
    from math import radians as radianes, sin as seno, cos as coseno
    _banda(dibujo, 'Dos modelos de flexión de codo', 'Ambos parten de 120° · No son metas corporales')
    for i, (nombre, angulo) in enumerate((('A', 90), ('B', 105))):
        centro = 153 + i*324
        dibujo.text(centro+17, 95, nombre, 23, _colores[i])
        dibujo.line(centro, 177, centro+103, 177, gris, 9)
        for grados, color, grosor in ((120, '#afbdcd', 6), (angulo, _colores[i], 9)):
            r = radianes(grados)
            dibujo.line(centro, 177, centro+91*coseno(r), 177-91*seno(r), color, grosor)
        dibujo.dot(centro, 177, 10, amarillo, tinta, 2)
        dibujo.text(centro+54, 143, f'{angulo}°', 23, _colores[i])
        dibujo.text(centro+39, 221, f'Cambio de {120-angulo}°', 23)
    dibujo.line(360, 82, 360, 228, '#d7e4ef', 3)


def _ritmos(dibujo):
    _banda(dibujo, 'Por minuto · Dos escalas distintas', 'I = Inicio · A = Actividad · R = Recuperación')
    for i, (nombre, datos, escala) in enumerate((('Latidos', (78,102,84), 120),
                                                ('Ciclos respiratorios', (16,24,18), 30))):
        x = 62+320*i
        dibujo.text(x+138, 91, nombre, 22, _colores[i])
        dibujo.line(x, 208, x+278, 208, gris, 2)
        for j, valor in enumerate(datos):
            centro = x+47+j*93
            alto = 102*valor/escala
            dibujo.box(centro-27, 208-alto, 54, alto, _colores[i], 4)
            dibujo.text(centro, 201-alto, valor, 21, tinta)
            dibujo.text(centro, 236, 'IAR'[j], 21, _colores[i])
    dibujo.line(360, 82, 360, 228, '#d7e4ef', 3)


def _frecuencia(dibujo):
    _banda(dibujo, 'Semanas con el mismo tiempo total', 'La duración no indica por sí sola la intensidad.')
    for i, repeticiones in enumerate((2,3)):
        y = 119+74*i
        dibujo.text(111, y+9, f'{repeticiones} veces', 23)
        ancho = 391/repeticiones
        for j in range(repeticiones):
            dibujo.box(180+j*ancho, y-23, ancho-4, 46, _colores[i], 8)
            dibujo.text(180+(j+.5)*ancho-2, y+8, f'{24//repeticiones} min', 23, blanco)
        dibujo.text(631, y+8, '24 min', 23, _colores[i])


def _asiento(dibujo):
    _banda(dibujo, 'Los apoyos se adaptan a la persona', 'Posición de ejemplo · Se permite cambiar de postura')
    dibujo.box(134, 102, 32, 94, verde)
    dibujo.box(134, 169, 139, 21, verde)
    dibujo.line(194, 194, 194, 231, gris, 9)
    dibujo.line(167, 231, 223, 231, gris, 8)
    dibujo.box(251, 218, 91, 16, azul, 4)
    dibujo.dot(188, 92, 22, '#cb8954')
    dibujo.line(188, 114, 188, 155, morado, 27)
    dibujo.line(188, 160, 268, 160, tinta, 19)
    dibujo.line(268, 160, 280, 211, tinta, 18)
    dibujo.line(280, 211, 308, 211, tinta, 14)
    dibujo.line(188, 122, 213, 146, '#cb8954', 12)
    dibujo.line(213, 146, 271, 133, '#cb8954', 12)
    dibujo.box(237, 140, 135, 8, _naranja, 4)
    dibujo.line(355, 148, 355, 230, _naranja, 9)
    dibujo.text(530, 108, 'Respaldo cómodo', 23, verde)
    dibujo.text(530, 158, 'Mesa al alcance', 23, _naranja)
    dibujo.text(530, 211, 'Apoyo para los pies', 23, azul)


def _mochila(dibujo):
    _banda(dibujo, 'Útiles del día · Vista lateral de la mochila', 'Se guardan dos libros de 400 g en el colegio.')
    dibujo.box(87, 82, 184, 145, '#dcebf9', 30, azul, 4)
    dibujo.box(77, 83, 24, 143, verde, 10)
    dibujo.box(109, 94, 46, 119, morado, 7)
    dibujo.box(165, 110, 40, 103, azul, 7)
    dibujo.box(212, 149, 46, 64, _naranja, 7)
    for x,y,color,rotulo in ((130,100,morado,'Libro · 400 g'),(187,132,azul,'Cuaderno · 200 g'),
                              (235,177,_naranja,'Estuche · 100 g')):
        dibujo.line(x, y, 357, y, color, 3)
        dibujo.text(494, y+7, rotulo, 22, color)
    dibujo.text(475, 223, 'Total de útiles · 700 g', 23)


def _ubicacion(dibujo):
    _banda(dibujo, 'Vista desde arriba de la sala', 'Pantalla al frente y rótulos que se puedan leer')
    for i, (leyenda, color) in enumerate((('Giro sostenido', _naranja), ('Mirada al frente',verde))):
        x = 183 + i*324
        dibujo.dot(x, 165, 23, color)
        dibujo.line(x-45, 182, x+45, 182, color, 14)
        if not i:
            dibujo.box(x+110, 91, 12, 104, tinta, 3)
            dibujo.arrow(x+33,155,x+94,136,color,4)
        else:
            dibujo.box(x-61, 77, 122, 12, tinta, 3)
            dibujo.arrow(x,133,x,99,color,4)
        dibujo.text(x, 228, leyenda, 23, color)
    dibujo.line(350, 75, 350, 229, '#d7e4ef', 3)
def _puestos(dibujo):
    _banda(dibujo, 'Tres lavamanos para 18 personas', 'Seis tandas · Añadir tiempo para traslado y apoyos')
    for i in range(3):
        x = 168+202*i
        _icono(dibujo, x, 112, '🚰', 72)
        for j in range(6):
            dibujo.dot(x-40+40*(j%3), 170+(j//3)*37, 15, _colores[i])
            dibujo.text(x-40+40*(j%3), 176+(j//3)*37, str(j+1), 18, blanco)


def _pares(dibujo):
    _banda(dibujo, 'Dos parejas de alimentos', 'Frijoles con arroz · Una menestra y un cereal')
    for i,(texto,a,b,nombre1,nombre2) in enumerate((
            ('Dos cereales','🍚','🌽','Arroz','Maíz'),
            ('Dos grupos','🫘','🍚','Frijoles','Arroz'))):
        x = 192 + i*333
        dibujo.text(x, 94, texto, 24, _colores[i])
        _icono(dibujo,x-66,151,a,69)
        _icono(dibujo,x+66,151,b,69)
        dibujo.text(x,161,'+',31,gris)
        dibujo.text(x-66,222,nombre1,21)
        dibujo.text(x+66,222,nombre2,21)
    dibujo.line(360, 80, 360, 228, '#d7e4ef', 3)


def _grano(dibujo):
    _banda(dibujo, 'Quinua · Dos aportes del mismo grano', 'Una red permite mostrar más de una función.')
    dibujo.box(45, 119, 133, 63, morado, 15)
    dibujo.text(112, 160, 'Quinua', 28, blanco)
    for i, (nutriente, funcion) in enumerate((('Carbohidratos','Energía'),('Proteínas','Formar tejidos'))):
        y = 107+91*i
        dibujo.arrow(188, 151, 234, y, _colores[i], 5)
        dibujo.box(243, y-29, 173, 58, _pasteles[i], 13)
        dibujo.text(329, y+7, nutriente, 22, tinta, w=161)
        dibujo.arrow(429, y, 473, y, _colores[i], 5)
        dibujo.box(484, y-29, 179, 58, _colores[i], 13)
        dibujo.text(574, y+7, funcion, 22, blanco, w=161)


def _lectores(dibujo):
    _banda(dibujo, 'Treinta personas en un ejemplo ficticio', '18 de los 20 lectores cambian de decisión.')
    for i in range(3):
        y = 104+50*i
        dibujo.text(132, y+8, ('Lectores · A','Lectores · B','No leen')[i], 22, tinta)
        for j in range(10):
            x = 249+44*j
            if i < 2:
                dibujo.dot(x, y, 15, verde if j<9 else blanco, verde, 3)
                if j<9:dibujo.path(f'M{x-8} {y} l6 6 l10 -12','none',blanco,3)
            else:
                dibujo.box(x-15, y-15, 30, 30, '#dde5ef', 6)
                dibujo.text(x, y+7, '?', 21, gris)


def _giros(dibujo):
    _banda(dibujo, 'El ancho del giro es parte de la tarea', 'Al cambiar el trazado se establece otra referencia.')
    for i, (texto, ancho) in enumerate((('Giro estrecho', 31), ('Giro ampliado', 67))):
        x = 173+i*329
        dibujo.path(f'M{x-76} 181 V124 H{x+79}', 'none', '#d1e3f8' if i==0 else '#baece2', ancho)
        dibujo.arrow(x-76, 181, x-76, 124, _colores[i], 4)
        dibujo.arrow(x-76, 124, x+68, 124, _colores[i], 4)
        dibujo.text(x, 232, texto, 22, _colores[i])
    dibujo.line(342, 80, 342, 228, '#d7e4ef', 3)


def _tramos(dibujo):
    _banda(dibujo, 'Cada tramo representa doce metros', 'Un tramo más equivale a doce metros adicionales.')
    for i, tramos in enumerate((6,7)):
        y = 114+80*i
        dibujo.text(98,y+7,('Antes','Después')[i],22)
        for j in range(tramos):
            dibujo.box(161+j*59,y-23,55,46,_colores[i],5)
            dibujo.text(188+j*59,y+7,'12',21,blanco)
        dibujo.text(631,y+7,f'{tramos*12} m',22,_colores[i])


def _alineacion(dibujo):
    _banda(dibujo, 'Posición del teclado respecto de la mano', 'Acercar el teclado favorece una alineación cómoda.')
    for i, (nombre, color) in enumerate((('Hacia un lado', _naranja), ('Al frente',verde))):
        x = 181+i*327
        centro = x+63 if i==0 else x
        dibujo.line(x,195,x,151,color,28)
        dibujo.line(x,151,centro,113,color,20)
        dibujo.dot(x,151,8,blanco)
        dibujo.box(centro-66,74,132,42,gris,7)
        for fila in range(2):
            for columna in range(7):
                dibujo.box(centro-57+17*columna,81+16*fila,12,11,blanco,2)
        dibujo.text(x,232,nombre,22,color)
    dibujo.line(361,78,361,231,'#d7e4ef',3)


_figuras = {
    '10': _angulos, '12': _ritmos, '14': _frecuencia, '17': _asiento, '18': _mochila,
    '19': _alineacion, '20': _ubicacion, '22': _tramos, '24': _giros, '30': _puestos,
    '35': _grano, '36': _pares, '38': _lectores,
}

_tablas = {
    '06': ('Vida Saludable · Reporte del IPD', 'La cifra describe el alcance acumulado del programa.',
           ('Ámbito', 'Estudiantes'), ('Lima Metropolitana y Callao', '46 018'),
           ('Regiones', '97 148'), ('Total al 3 de agosto de 2026', '143 166')),
    '23': ('Una ronda tuvo menos tiempo', 'El promedio de cinco incluye la interrupción.',
           ('Ronda', 'Recorridos', 'Situación'), ('1', '6', 'Completa'),
           ('2', '2', 'Interrumpida'), ('3', '7', 'Completa')),
    '27': ('Ica · Informe del SENAMHI de 2026', 'El índice ultravioleta se expresa sin grados.',
           ('Dato', 'Lectura'), ('Índice UV', '18 · Extremadamente alto'),
           ('Registro', '21 de diciembre'), ('Publicación', '22 de diciembre')),
    '29': ('Dos servicios, dos barreras', 'Se necesitan acceso y privacidad a la vez.',
           ('Servicio', 'Dificultad', 'Medida del colegio'),
           ('A', 'Falla el pestillo', 'Gestionar el arreglo'),
           ('B', 'Paso bloqueado', 'Liberar la ruta')),
    '31': ('¿Cuántas pelotas están disponibles?', 'Solo cinco están listas para el turno siguiente.',
           ('Estado', 'Cantidad', 'Acción'), ('Revisadas', '5', 'Usar con guía'),
           ('Pendientes', '5', 'Separar'), ('Dañadas', '2', 'Informar')),
}

_carteles = {
    '01': ('¿Se puede asistir al taller?', 'Revisar el horario antes de atribuir desinterés.',
           ('🚌','3 de la tarde','Sale el transporte escolar.'),
           ('🏫','4 de la tarde','Se abre el local del taller.')),
    '02': ('Dos escalas de tiempo', 'Un esfuerzo aislado no prueba una mejora duradera.',
           ('🌬️','Durante la actividad','Puede variar la respiración.'),
           ('🔁','Con práctica regular','Puede mejorar la resistencia.')),
    '04': ('El grupo reconoce cada señal', 'La guía puede darse de pie o desde un asiento.',
           ('🪑','Elegir','Una posición cómoda'),
           ('✋','Avisar','Señal visible o verbal'),
           ('👥','Responder','El grupo cambia de gesto')),
    '05': ('Dos metas para un juego', 'El equipo puede cuidar cómo participa.',
           ('🏆','Resultado','Terminar en un puesto'),
           ('✋','Proceso','Respetar una pausa')),
    '08': ('Cómo se afianza un movimiento', 'Dejar tiempo entre la práctica y el nuevo intento.',
           ('👀','Atención','Reconocer el orden'),
           ('🌙','Descanso','Afianzar lo aprendido'),
           ('📝','Recuerdo','Retomar con apoyo')),
    '09': ('Antes de dirigir una pelota', 'Preparar el gesto antes de exigir precisión.',
           ('👐','General','Movimientos suaves'),
           ('⚪','Específica','Un envío corto'),
           ('✅','Verificación','Alcance cómodo')),
    '13': ('Vuelta a la calma después de un juego', 'El cierre admite distintas posturas.',
           ('📉','Reducir el ritmo','Gestos pausados'),
           ('🖐️','Soltar','Dejar la tarjeta'),
           ('🪑','Descansar','Apoyar los brazos')),
    '15': ('Si aparece malestar durante la práctica', 'La señal de ayuda tiene prioridad sobre el reloj.',
           ('🛑','Detenerse','Interrumpir ahora'),
           ('🙋','Avisar','Pedir ayuda adulta'),
           ('🛡️','Acompañar','Cuidar la privacidad')),
    '21': ('Identificar un peligro en la ruta', 'Un obstáculo puede afectar distintos apoyos.',
           ('🔍','Observación','Borde levantado'),
           ('🚧','Cuidado','Suspender el paso'),
           ('🧑‍🏫','Responsable','Verificar otra ruta')),
    '26': ('Alerta, hidratación y descanso', 'Un estimulante no sustituye el agua ni el sueño.',
           ('⚡','Estimulación','Alerta temporal'), ('💧','Hidratación','Reponer agua'),
           ('🌙','Descanso','Tiempo para dormir')),
    '28': ('Dos tipos de glándulas en la piel', 'El aspecto de la piel no revela los hábitos de aseo.',
           ('💧','Sudoríparas','El sudor ayuda a disipar calor.'),
           ('🛡️','Sebáceas','El sebo ayuda a proteger la piel.')),
    '32': ('Una fecha futura no resuelve toda la duda', 'El adulto verifica la conservación antes de ofrecerlo.',
           ('🏷️','Vencimiento','Día 20 · Evento el día 18'),
           ('❄️','Refrigeración','Falta comprobar el traslado')),
    '33': ('Anuncio del INS · Setiembre de 2026', 'Son datos del estudio previsto, no resultados clínicos.',
           ('👥','1769','Adolescentes'), ('🏫','200','Instituciones'),
           ('📋','12 a 17 años','Edades previstas')),
    '34': ('Momentos de una mañana escolar', 'El refrigerio complementa las comidas principales.',
           ('🌅','Desayuno','Inicio del día'), ('🧺','Refrigerio','Media mañana'),
           ('🍽️','Almuerzo','Comida de mediodía')),
    '37': ('La fruta entera y el jugo colado', 'Sin azúcar añadida puede haber azúcares de la fruta.',
           ('🍊','Fruta entera','Mantiene la fibra de la pulpa.'),
           ('🥤','Jugo colado','Puede perder parte de la fibra.')),
    '39': ('Una amistad que acompaña', 'Proteger la privacidad permite buscar ayuda.',
           ('👂','Escuchar','Evitar juicios'),
           ('💬','Responder','Agradecer la confianza'),
           ('🤝','Acompañar','Acudir a un adulto')),
    '40': ('Un plan para la feria de Iquitos', 'Elegir una alternativa si cambian las condiciones.',
           ('💧','Preparación','Acceso a agua segura'),
           ('👐','Participación','Gestos y pausas'),
           ('🧼','Cierre','Recuperación y aseo')),
}


def salud_uno(clave):
    """Dibuja el esquema correspondiente al caso o al concepto de la ficha."""
    if not clave.isdigit() or not 1 <= int(clave) <= 40:
        return None
    clave = clave.zfill(2)
    dibujo = Lienzo(int(clave) % 3)
    if clave in _figuras:
        _figuras[clave](dibujo)
    elif clave in _tablas:
        _tabla(dibujo, *_tablas[clave])
    elif clave in _carteles:
        _contraste(dibujo, *_carteles[clave])
    elif clave == '03':
        _puntos(dibujo, 'Mesas que siguieron los dos pasos', 'En la segunda tarea también se añadieron dibujos.',
                [('Antes',5,8), ('Después',7,8)])
    elif clave == '07':
        _intervalos(dibujo, 'Taller de la tarde · Horario de ejemplo', 'Coinciden de 3:20 a 3:50 · 30 minutos',
                    ('3:00','3:10','3:20','3:30','3:40','3:50','4:00','4:10'),
                    [('Patio',0,6),('Docente',2,7),('Coincidencia',2,5)])
    elif clave == '11':
        _duraciones(dibujo, 'Reorganizar los 14 minutos disponibles', 'El tramo central reserva tiempo para las pausas.',
                    ('Reinicio',4),('Tarea central',7),('Cierre',3))
    elif clave == '16':
        _duraciones(dibujo, 'Diez minutos en un salón pequeño', 'Ejemplo de distribución · Gestos en el propio lugar',
                    ('Inicio',2),('Señal y movimiento',6),('Cierre',2))
    elif clave == '25':
        _intervalos(dibujo, 'Acceso a agua segura durante el juego', 'También falta prever agua para la recuperación.',
                    ('9:00','9:10','9:20','9:30','9:40'),
                    [('Acceso al agua',0,2),('Juego',1,4),('Sin cobertura',2,4)])
    else:
        return None
    return dibujo.out()
