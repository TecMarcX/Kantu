"""Ensayos escénicos, planes de función y evaluación en cuarto de secundaria."""
from figures import SVG as Lienzo, blue as azul, mint as verde, violet as morado, white as blanco, ink as tinta
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo, _comparar as comparar, _duraciones as duraciones
from geografia_secundaria_dos import _barras as barras, _fichas as fichas, _tramos as tramos
from geografia_secundaria_tres import matriz


def linea(hoja, nombre, sucesos, pie):
    titulo(hoja, nombre)
    puntos = [360 + (i - (len(sucesos) - 1) / 2) * (624 / len(sucesos)) for i in range(len(sucesos))]
    hoja.line(puntos[0], 121, puntos[-1], 121, '#8ca9c0', 4)
    for x, (fecha, texto), color in zip(puntos, sucesos, (azul, verde, morado)):
        hoja.dot(x, 121, 12, color)
        hoja.text(x, 91, fecha, 23, color, w=186)
        hoja.lines(x, 189, texto, w=196, h=91, sz=22, n=3)
    hoja.cap(pie)


def figura(hoja, x, y, color, mirada=1):
    hoja.dot(x, y - 24, 15, color)
    hoja.dot(x + 7 * mirada, y - 26, 3, blanco)
    hoja.box(x - 18, y - 6, 36, 43, color, 13)


def sobre(hoja, x, y):
    hoja.box(x - 29, y - 18, 58, 36, '#fff1b8', 4, tinta, 2)
    hoja.line(x - 28, y - 17, x, y + 3, tinta, 3)
    hoja.line(x, y + 3, x + 28, y - 17, tinta, 3)


def ciclo(hoja, nombre, textos, pie):
    titulo(hoja, nombre)
    for i, (x, y) in enumerate(((360, 89), (536, 192), (184, 192))):
        hoja.box(x - 116, y - 28, 232, 56, ('#e2edff', '#daf5ef', '#efe7ff')[i], 14)
        hoja.text(x, y + 7, textos[i], 22, (azul, verde, morado)[i], w=215)
    hoja.arrow(483, 90, 537, 151, azul, 5)
    hoja.arrow(399, 192, 322, 192, verde, 5)
    hoja.arrow(184, 151, 238, 90, morado, 5)
    hoja.cap(pie)


def caminos(hoja):
    titulo(hoja, 'Cruce de trayectorias sobre el papel')
    hoja.box(92, 124, 248, 34, '#ddeaff', 5)
    hoja.box(198, 71, 34, 156, '#ffe2b2', 5)
    hoja.arrow(112, 141, 321, 141, azul, 5)
    hoja.arrow(215, 81, 215, 212, '#9b4e02', 5)
    hoja.dot(215, 141, 10, blanco, tinta, 4)
    for i, (texto, color) in enumerate((('Azul en el cruce', azul), ('4 a 6 segundos', tinta), ('Ocre en el cruce', '#9b4e02'), ('Entra a los 7 s', tinta))):
        hoja.text(511, 91 + i * 41, texto, 22, color, w=290)
    hoja.cap('Una pausa de 3 s desplaza la llegada de 4 a 7')


def cuadrados(hoja):
    titulo(hoja, 'Dos giros de un cuarto en sentido horario')
    for i, (dx, dy) in enumerate(((-1, -1), (1, -1), (1, 1))):
        x = 142 + 218 * i
        hoja.box(x - 59, 68, 118, 118, '#deebfc', 5, azul, 3)
        hoja.dot(x + dx * 45, 127 + dy * 45, 10, morado)
        hoja.text(x, 224, ('Inicio', 'Un cuarto', 'Media vuelta')[i], 21, tinta)
        if i < 2:
            hoja.arrow(x + 79, 128, x + 136, 128, verde, 5)
    hoja.cap('La marca termina en la esquina opuesta')


def cestas(hoja):
    titulo(hoja, 'El centro permanece en el mismo lugar')
    for i, radio in enumerate((72, 120)):
        x = 190 + 340 * i
        hoja.path(f'M{x-radio} 116 L{x-41} 192 H{x+41} L{x+radio} 116 Z', '#ffedd0', '#986227', 4)
        hoja.line(x, 106, x, 205, azul, 3)
        for sentido in (-1, 1):
            hoja.dot(x + sentido * radio, 116, 7, morado)
            if i:
                hoja.arrow(x + 75 * sentido, 85, x + 120 * sentido, 85, verde, 4)
        hoja.text(x, 232, ('Abertura de 12 cm', 'Abertura de 20 cm')[i], 21, tinta)
    hoja.cap('Diferencia de 8 cm · 4 cm por cada lado')


def peces(hoja):
    titulo(hoja, 'Ficción de aula · una orientación se invierte')
    for fila, texto in enumerate(('Inicio', 'Aviso', 'Reacción')):
        y = 96 + 56 * fila
        hoja.text(117, y + 7, texto, 21, tinta, w=133)
        for i in range(6):
            x = 230 + 80 * i
            lado = -1 if fila == 2 or (fila == 1 and i == 2) else 1
            color = azul if lado > 0 else morado
            hoja.oval(x, y, 20, 13, color)
            hoja.path(f'M{x-15*lado} {y} L{x-32*lado} {y-13} v26 Z', color)
            hoja.dot(x + lado * 10, y - 3, 3, blanco)
    hoja.cap('La excepción precede a la respuesta del grupo')


def cuerpos(hoja, n):
    if n == 2:
        titulo(hoja, 'La carta se descubre en dos momentos')
        for i, x in enumerate((195, 525)):
            hoja.box(x - 135, 69, 270, 121, '#fff1d7', 15)
            sobre(hoja, x - 79, 132)
            figura(hoja, x + 46, 131, morado, -1 if i else 1)
            hoja.arrow(x + (22 if i else 69), 106, x + (-36 if i else 115), 106, verde, 4)
            hoja.text(x, 223, ('6 s · Busca al otro lado', '16 s · Ve la carta')[i], 21, tinta, w=294)
        hoja.cap('El público tiene 10 segundos de ventaja')
    elif n == 3:
        titulo(hoja, 'Tres intérpretes animan un personaje')
        for y, texto, color in ((88, 'Rostro · reconoce', azul), (144, 'Manos · ofrecen', verde), (205, 'Base · retrocede', morado)):
            hoja.line(279, y, 360, y, color, 3)
            hoja.text(376, y + 7, texto, 23, tinta, w=282, align='start')
        hoja.dot(173, 88, 23, azul)
        hoja.dot(184, 82, 4, blanco)
        hoja.line(154, 148, 228, 148, verde, 14)
        hoja.dot(230, 148, 13, verde)
        hoja.box(111, 187, 125, 32, morado, 14)
        hoja.arrow(202, 169, 114, 169, morado, 4)
        hoja.cap('Cada parte expresa un momento de la duda')
    elif n == 8:
        titulo(hoja, 'Los indicios apuntan a una puerta exterior')
        hoja.box(210, 69, 429, 156, '#e1efff', 18)
        hoja.line(210, 75, 210, 221, azul, 6)
        hoja.text(112, 113, 'Puerta', 22, tinta)
        hoja.text(112, 144, 'imaginada', 22, tinta)
        sobre(hoja, 228, 149)
        for x, y in ((396, 119), (570, 170)):
            figura(hoja, x, y, morado, -1)
            hoja.arrow(x - 24, y - 24, 277, 134 + (y - 117) * .6, verde, 4)
        hoja.cap('Las dos miradas convergen en el borde izquierdo')
    elif n == 14:
        titulo(hoja, 'Dos mangas para un gesto de entrega')
        for i, x in enumerate((144, 472)):
            figura(hoja, x, 128, morado)
            hoja.line(x, 146, x + 97, 117, '#b76a30', 14)
            hoja.box(x + 90, 95, 64, 41, '#ffe687', 3, tinta, 2)
            extremo = x + (158 if not i else 74)
            hoja.path(f'M{x} 129 L{extremo} 81 V158 L{x} 157 Z', azul)
            hoja.text(x + 44, 217, ('El mapa se oculta', 'El mapa se distingue')[i], 21, tinta)
        hoja.cap('Se modifica el contorno y se conserva el gesto')
    elif n == 17:
        titulo(hoja, 'Una banca común entre dos épocas')
        hoja.line(119, 110, 233, 110, azul, 5)
        hoja.arrow(233, 110, 325, 154, azul, 5)
        hoja.line(593, 206, 477, 206, verde, 5)
        hoja.arrow(477, 206, 397, 164, verde, 5)
        for y in (125, 144, 168):
            hoja.box(326, y, 69, 12, '#ab663b', 3)
        for x in (337, 384):
            hoja.line(x, 180, x, 196, tinta, 5)
        hoja.text(158, 91, 'Ruta anterior', 21, azul)
        hoja.text(551, 178, 'Ruta actual', 21, verde)
        hoja.cap('El mismo pueblo se reconoce por un lugar estable')
    elif n == 21:
        titulo(hoja, 'El roce deja espacio a la palabra · segundos')
        for i, rotulo in enumerate(('Fondo', 'Voz')):
            hoja.text(102, 110 + 81 * i, rotulo, 21, tinta)
        for a, b, nivel, tono in ((0, 3, 0, azul), (10, 12, 0, azul), (4, 9, 1, verde)):
            hoja.box(152 + a * 43, 90 + nivel * 81, (b - a) * 43, 32, tono, 5)
        for t in (0, 3, 4, 9, 10, 12):
            x = 152 + t * 43
            hoja.line(x, 79, x, 210, '#a9b9c9', 2)
            hoja.text(x, 235, t, 20, tinta)
        hoja.text(431, 114, 'Sin roce', 22, azul)
        hoja.cap('El fondo se retira entre los segundos 3 y 10')
    elif n == 31:
        titulo(hoja, 'Preparación paralela · minutos')
        for i, (rotulo, a, b) in enumerate((('Guion', 0, 8), ('Objetos', 8, 20), ('Descripciones', 8, 17), ('Ensayo', 20, 26))):
            y = 80 + i * 39
            hoja.text(185, y + 6, rotulo, 20, tinta, w=141, align='end')
            hoja.box(200 + a * 18, y - 15, (b - a) * 18, 32, (azul, verde, verde, morado)[i], 6)
            hoja.text(200 + (a + b) * 9, y + 7, f'{a} a {b}', 20, blanco)
        hoja.cap('El ensayo empieza cuando están listas ambas tareas')
    elif n in (34, 44):
        cambio = n == 34
        titulo(hoja, 'La flecha en dos momentos del viaje' if cambio else 'La narración sigue la clave del plano')
        hoja.dot(159, 124, 37, morado)
        hoja.box(522, 86, 76, 76, azul, 4)
        hoja.arrow(218, 100 if cambio else 124, 500, 100 if cambio else 124, verde, 5)
        if cambio:
            hoja.arrow(500, 152, 218, 152, morado, 5)
        hoja.text(159, 211, 'Mercado' if cambio else 'Biblioteca', 23, tinta)
        hoja.text(560, 211, 'Escuela' if cambio else 'Patio', 23, tinta)
        hoja.cap('Ida hacia la escuela y regreso hacia el mercado' if cambio else 'Salida en el círculo y llegada al cuadrado')
    else:
        raise ValueError(n)


def escena_cuatro(clave):
    n = int(clave)
    hoja = Lienzo((n - 1) % 5)
    hoja.box(19, 12, 682, 235, blanco, 18)
    if n in (2, 3, 8, 14, 17, 21, 31, 34, 44):
        cuerpos(hoja, n)
    elif n == 1:
        tarjetas(hoja, 'Paita · dos deseos en el muelle', [('📚', 'Biblioteca', 'Espera una caja de libros'), ('📦', 'Giro', 'La caja llega vacía'), ('🗓️', 'Feria', 'Reserva espacio para reunir libros')], 'La feria ayuda a resolver la espera')
    elif n == 4:
        matriz(hoja, 'Una plaza en dos momentos', ['Primera vista', 'Regreso'], [('Persona', ['Niña', 'Adulta']), ('Planta', ['Semilla', 'Árbol']), ('Lugar', ['Banca marcada', 'Misma banca'])], 'El crecimiento se reconstruye entre imágenes')
    elif n == 5:
        ciclo(hoja, 'Tres entradas al mismo relato de agua', ['Nueva lluvia', 'Se llena la reserva', 'Se riega el jardín'], 'El cuidado de la reserva prepara otra vuelta')
    elif n == 6:
        fichas(hoja, 'La vasija en tres registros', [('Se observa', 'Asa', 'Referencia'), ('Se pregunta', '¿Quién la llevó?', 'Dato ausente'), ('Se imagina', 'Vasija que habla', 'Escena creada')], 'Una pregunta no es todavía una afirmación')
    elif n == 7:
        linea(hoja, 'Orden de presentación en San Martín', [('Futuro', 'Una plaza con sombra'), ('Presente', 'Dos planes para el terreno'), ('Futuro', 'Se entiende el acuerdo')], 'La causa del cambio se reserva para el desenlace')
    elif n == 9:
        matriz(hoja, 'La misma frase y dos posibilidades', ['Destino', 'Lectura posible'], [('Versión A', ['Entrega la llave', 'Confianza']), ('Versión B', ['Guarda la llave', 'Control'])], 'El destino del objeto cambia el sentido')
    elif n == 10:
        caminos(hoja)
    elif n == 11:
        cuadrados(hoja)
    elif n == 12:
        cestas(hoja)
    elif n == 13:
        peces(hoja)
    elif n == 15:
        matriz(hoja, 'Propuestas que cambian el rumbo', ['Antes', 'Transferencia', 'Después'], [('Sol', ['5', 'Cede 2', '3']), ('Mar', ['1', 'Recibe 2', '3']), ('Total', ['6', 'Sin cambio', '6'])], 'Ambas figuras proponen y responden')
    elif n == 16:
        ciclo(hoja, 'Moquegua · intercambio escolar ficticio', ['Valle', 'Loma', 'Río'], 'Cada escuela entrega un mapa y recibe otro')
    elif n == 18:
        fichas(hoja, 'Una visita con dos entradas posibles', [('Entradas', 'Izquierda o derecha', 'Desde el público'), ('Elección', 'Una flecha', 'Indica el lado'), ('Respuesta', 'El grupo mira', 'Sigue la señal')], 'Una decisión que transforma al conjunto')
    elif n == 19:
        tarjetas(hoja, 'Pachacamac · los límites de una imagen', [('🐦', 'Dibujo', 'Forma de ave'), ('❓', 'Duda', '¿Cómo sonaba el silbato?'), ('📄', 'Invención', 'Un papel evoca las alas')], 'La escena distingue observación y propuesta')
    elif n == 20:
        linea(hoja, 'Museo Brüning · registro y memoria', [('1910 a 1925', 'Grabaciones históricas'), ('2025', 'Anuncio de la muestra'), ('Taller', 'Comentario escolar')], 'De 1925 a 2025 transcurren cien años')
    elif n == 22:
        matriz(hoja, 'El roce y el sobre en dos ensayos', ['Efecto', 'Gesto', 'Relación'], [('Misterio', ['5 s', '7 s', 'Se anticipa']), ('Cotidiano', ['7 s', '7 s', 'Coincide'])], 'La diferencia de 2 s cambia la causa aparente')
    elif n == 23:
        barras(hoja, 'Cantidades inventadas · duración de las pausas', [('2 fichas', 4), ('5 fichas', 10), ('3 fichas', 6)], 'La regla asigna 2 segundos por cada ficha', ' s')
    elif n == 24:
        matriz(hoja, 'Reparto conceptual para una sala', ['Al aparecer', 'Al explicar'], [('Ambiente', ['De fondo', 'De fondo']), ('Novedad', ['Destaca', 'En reserva']), ('Voz', ['En reserva', 'Destaca'])], 'La función cambia según la intención')
    elif n == 25:
        tarjetas(hoja, 'El cajón en un encuentro público', [('📚', 'Contexto', 'Legado cultural afroperuano'), ('👥', 'Jornada', 'Músicos, familias y estudiantes'), ('🎭', 'Ficción', 'Dos personajes organizan la sala')], 'Se acredita el referente y se inventa el diálogo')
    elif n == 26:
        matriz(hoja, 'Un bofedal imaginado en doce segundos', ['De 0 a 8 s', 'De 8 a 12 s'], [('Agua', ['Visible', 'Permanece']), ('Vegetación', ['Roce de papel', 'Se retira'])], 'Cuatro segundos de atención exclusiva al agua')
    elif n == 27:
        linea(hoja, 'Información que acompaña al relato', [('Inicio', 'Roce breve bajo la puerta'), ('Hallazgo', 'Se observa un sobre cerrado'), ('Apertura', 'Aparece una invitación')], 'Cada tarjeta comunica lo conocido hasta allí')
    elif n == 28:
        comparar(hoja, 'El puerto y el mercado · prueba de aula', [('Nombran', 8, '8 de 10'), ('Explican', 3, '3 de 10')], 10, 'El reto consiste en mostrar el intercambio')
    elif n == 29:
        fichas(hoja, 'Una carta conecta dos referencias', [('Tacna', 'Vista publicada', '1901'), ('Lima', 'Dos frentes', 'Otro teatro'), ('Ficción', 'Una carta', 'Dos entradas')], 'El año identifica a la publicación')
    elif n == 30:
        matriz(hoja, 'Antes de sumar se comprueba el acceso', ['Apoyo', 'Cálculo', 'Resultado'], [('Río', ['Sí', '2 × 3 + 1', '7']), ('Puente', ['Sí', '2 × 2 + 2', '6']), ('Nube', ['Falta', 'Pendiente', 'Revisar'])], 'La claridad recibe el doble de peso')
    elif n == 32:
        titulo(hoja, 'Plano de entrega · vista desde el público')
        hoja.box(125, 72, 470, 105, '#e1f3f9', 16)
        hoja.arrow(650, 123, 439, 123, morado, 5)
        figura(hoja, 390, 128, azul, -1)
        hoja.text(256, 133, 'Escena', 23, tinta)
        hoja.text(134, 222, 'Izquierda', 21, tinta)
        hoja.text(360, 222, 'Público', 22, verde)
        hoja.text(586, 222, 'Derecha', 21, tinta)
        hoja.cap('La visita entra por la derecha del público')
    elif n == 33:
        fichas(hoja, 'Estación de Huancayo · asesoría simulada', [('Problema', 'Saludo ambiguo', '¿Llega o se va?'), ('Consejo', 'Explicación', 'Requiere tiempo'), ('Decisión', 'Equipaje', 'Se recibe o entrega')], 'El elenco decide cómo aclarar el saludo')
    elif n == 35:
        tramos(hoja, 'Programa de 34 minutos · tiempo por actividad', [('Obras', 21), ('Cambios', 4), ('Conversación', 6), ('Reserva y extra', 3)], '2 minutos de reserva y 1 minuto libre')
    elif n == 36:
        matriz(hoja, 'Instantes de aparición del mapa', ['Objeto', 'Descripción'], [('Versión 2', ['18 s', '18 s']), ('En revisión', ['13 s', '18 s']), ('Versión 3', ['13 s', '13 s'])], 'Ambas áreas confirman el adelanto de 5 s')
    elif n == 37:
        linea(hoja, 'La apertura independiente resuelve la demora', [('Minuto 0', 'Se abre con Vitrina'), ('Minuto 5', 'Carta queda lista'), ('Minuto 6', 'Se presenta Carta')], 'Respuesta mantiene su lugar después de Carta')
    elif n == 38:
        matriz(hoja, 'Comprobar rutas antes de usar el espacio', ['Butacas', 'Actuación'], [('Auditorio', ['Ruta indicada', 'Solo gradas']), ('Sala alterna', ['Mismo nivel', 'Mismo nivel'])], 'La sede debe confirmar la opción accesible')
    elif n == 39:
        matriz(hoja, 'Entrega de textos en la mesa B', ['Antes', 'Después'], [('Mensaje oral', ['Sala A', 'Mesa B']), ('Cartel', ['Mesa B', 'Mesa B']), ('Coordinación', ['Mesa B', 'Mesa B'])], 'Ambos canales indican el lugar confirmado')
    elif n == 40:
        barras(hoja, 'Contraste con el fondo · razón respecto de 1', [('Inicial', 3), ('Claro', 4), ('Meta', 4.5), ('Alternativo', 6)], 'La opción de 6 a 1 supera la meta de 4,5 a 1', ' a 1')
    elif n == 41:
        titulo(hoja, 'Crónica con dibujos · vista de la mesa')
        for i, (texto, distancia) in enumerate((('Antes', 86), ('Después', 39))):
            x = 199 + 320 * i
            hoja.box(x - 141, 68, 282, 129, '#e0edf7', 8)
            figura(hoja, x - distancia, 131, azul)
            figura(hoja, x + distancia, 131, morado, -1)
            hoja.text(x, 229, texto, 21, tinta)
        hoja.cap('Los títeres se acercan · la escala se conserva')
    elif n == 42:
        duraciones(hoja, 'Feria del libro de Pasco · tres paradas', [(5, 'Libro perdido'), (5, 'Reparación'), (5, 'Regreso')], ['0', '5', '10', '15'], 'Cada parada combina 1 min de guía y 4 de escena')
    elif n == 43:
        matriz(hoja, 'Razón de no asistencia en el Perú · 2024', ['Danza', 'Teatro'], [('Falta de tiempo', ['25,3 %', '24,6 %']), ('Falta de interés', ['52,5 %', '50,5 %'])], 'Cada columna corresponde a su grupo de no asistentes')
    elif n == 45:
        fichas(hoja, 'Dos lecturas posibles para una taza', [('Pista', 'Taza ofrecida', 'Bienvenida'), ('Pista', 'Mano retirada', 'Despedida'), ('Pregunta', '¿Qué cambió?', 'Revisar el gesto')], 'Primero se escuchan las interpretaciones')
    elif n == 46:
        barras(hoja, 'Perú · asistencia a danza desde los 14 años', [('2021', 2.9), ('2022', 8.7), ('2023', 13.6), ('2024', 15.7)], 'Fuente · Ministerio de Cultura a partir de la ENAPRES', ' %', 20)
    elif n == 47:
        comparar(hoja, 'El mismo criterio en dos momentos de aula', [('Antes', 7, '7 de 20'), ('Después', 15, '15 de 20')], 20, 'De 35 % a 75 % · aumento de 40 puntos porcentuales')
    elif n == 48:
        tramos(hoja, 'Consulta tras una función · 40 visitantes', [('Destacan final', 12), ('Otras respuestas', 4), ('No responden', 24)], 'Respondieron 16 de 40 · cobertura del 40 %')
    elif n == 49:
        fichas(hoja, 'Rúbrica · esperar una carta', [('Inicial', 'Sin pista', 'Falta la espera'), ('En proceso', 'Consulta', 'Una acción'), ('Logrado', 'Hay cambio', 'Acciones vinculadas')], 'La devolución se apoya en gestos observables')
    elif n == 50:
        comparar(hoja, 'Los rótulos de una muestra en Lima', [('Valoran apoyo', 10, '10 de 12'), ('Ubican destino', 5, '5 de 12')], 12, 'La opinión y el uso aportan datos distintos')
    elif n == 51:
        fichas(hoja, 'Una nueva habilidad al cambiar de rol', [('Inicio', 'Una caja', 'Nombra el objeto'), ('Revisión', 'Se acerca', 'Indica la acción'), ('Destino', 'A la puerta', 'Ubica el gesto')], 'Falta probar la descripción con otro objeto')
    elif n == 52:
        linea(hoja, 'Portafolio de una escuela del Callao', [('Marzo', 'Dos llegadas posibles'), ('Julio', 'Muelle marcado en el plano'), ('Noviembre', 'Prueba de interpretación')], 'Cada registro explica una decisión del año')
    elif n == 53:
        matriz(hoja, 'Tres barrios comparten el mismo patio', ['Tiempo', 'Aporte'], [('Personaje 1', ['1 minuto', 'Ofrece horario']), ('Personaje 2', ['1 minuto', 'Propone un uso']), ('Personaje 3', ['1 minuto', 'Alterna turnos'])], 'La iniciativa se reconoce por sus consecuencias')
    elif n == 54:
        barras(hoja, 'Ayacucho · intercambio en una obra de aula', [('Respuestas', 24), ('Ven intercambio', 18), ('Explican retorno', 9)], 'El siguiente ensayo aclara el motivo del regreso')
    else:
        raise ValueError(clave)
    return hoja.out()
