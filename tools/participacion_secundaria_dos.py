"""Esquemas escolares para deliberar y ejecutar proyectos de la comunidad."""
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, violeta, oscuro, linea, cielo, menta, arena, rosa, lila, madera, tabla, texto
from fisica_secundaria_uno import tarjeta

fondos = (cielo, lila, menta, arena)
colores = (azul, violeta, oscuro, madera)


def ficha(d, x, y, ancho, alto, encabezado, dato, i):
    d.box(x - ancho / 2, y - alto / 2, ancho, alto, fondos[i], 13)
    texto(d, x, y - alto / 2 + 32, encabezado, ancho - 22, colores[i], 22)
    d.lines(x, y + 17, dato, ancho - 26, alto - 45, 22, tinta, True, 4)


def secuencia(d, campos, tiempo=False):
    if tiempo:
        d.line(125, 100, 595, 100, linea, 7)
    for i, (nombre, dato) in enumerate(campos):
        x = 125 + 235 * i
        if tiempo:
            d.box(x - 101, 127, 202, 104, fondos[i], 16)
            texto(d, x, 67, nombre, 191, colores[i], 24)
            d.dot(x, 100, 14, colores[i])
            d.dot(x, 100, 5, blanco)
            d.lines(x, 180, dato, 179, 89, 22, tinta, True, 3)
        else:
            ficha(d, x, 151, 190, 159, nombre, dato, i)
            d.dot(x, 46, 21, colores[i])
            texto(d, x, 54, i + 1, 33, blanco, 21)
            if i < 2:
                d.arrow(x + 102, 151, x + 132, 151, oscuro, 4)


def dos_columnas(d, campos):
    for i, (nombre, motivo, detalle) in enumerate(campos):
        centro = 191 + i * 338
        d.box(centro - 153, 31, 306, 207, fondos[i], 15)
        d.box(centro - 153, 31, 306, 57, colores[i], 13)
        texto(d, centro, 67, nombre, 285, blanco, 23)
        d.lines(centro, 124, motivo, 277, 63, 23, tinta, True, 2)
        d.line(centro - 116, 163, centro + 116, 163, colores[i], 2)
        d.lines(centro, 198, detalle, 280, 63, 22, colores[i], True, 2)


def relacion(d, campos, divide=False):
    pares = campos[1:] if divide else campos[:2]
    unico = campos[0] if divide else campos[-1]
    for i, (titulo, detalle) in enumerate(pares):
        x = 195 + i * 330
        ficha(d, x, 188 if divide else 78, 298, 110, titulo, detalle, i)
        a, b = 277 + i * 166, 227 + i * 266
        if divide:
            d.arrow(a, 106, b, 128, oscuro, 3)
        else:
            d.arrow(b, 138, a, 162, oscuro, 3)
    ficha(d, 360, 61 if divide else 206, 565, 78, *unico, 2)


def contraste(d, campos):
    for i, (nombre, texto_corto) in enumerate(campos):
        centro = 60 + i * 73
        tarjeta(d, 135, centro, 198, 63, nombre, colores[i], blanco)
        d.box(244, centro - 31, 442, 63, fondos[i], 10)
        d.lines(464, centro, texto_corto, 416, 56, 21, tinta, True, 2)


def circulo(d, campos):
    for i, (x, y) in enumerate(((360, 58), (523, 184), (197, 184))):
        d.box(x - 134, y - 35, 268, 70, fondos[i], 25)
        d.lines(x, y, campos[i][0], 248, 61, 22, colores[i], True, 2)
    d.arrow(456, 100, 517, 142, azul, 4)
    d.arrow(379, 184, 340, 184, violeta, 4)
    d.arrow(203, 142, 264, 100, oscuro, 4)


def columnas(d, campos):
    titulo, *filas = campos
    texto(d, 360, 46, titulo[0], 641, tinta, 24)
    maximo = max(int(v) for _, v in filas)
    paso = 174 / len(filas)
    for i, (nombre, valor) in enumerate(filas):
        y = 62 + paso * (i + .5)
        texto(d, 148, y + 7, nombre, 218, tinta, 21)
        d.box(274, y - 14, 309, 28, '#e9eff5', 4)
        d.box(274, y - 14, 309 * int(valor) / maximo, 28, colores[i], 4)
        texto(d, 633, y + 8, valor, 75, colores[i], 24)
    d.line(274, 62, 274, 236, oscuro, 3)


def reparto(d, campos):
    """Representa segmentos aditivos sin asumir que tengan igual tamaño."""
    total = sum(int(v) for _, v in campos)
    inicio = 50
    for i, (nombre, valor) in enumerate(campos):
        ancho = 620 * int(valor) / total
        d.box(inicio, 38, ancho, 43, colores[i], 0)
        inicio += ancho
        x = 175 + 322 * (i % 2)
        y = 128 + 71 * (i // 2) if len(campos) > 2 else 163
        if len(campos) == 3 and i == 2:
            x = 336
        d.box(x - 126, y - 25, 303, 52, fondos[i], 9)
        d.box(x - 126, y - 25, 11, 52, colores[i], 3)
        texto(d, x - 4, y + 8, nombre, 206, tinta, 21)
        texto(d, x + 135, y + 8, valor, 56, colores[i], 26)


def franjas(d, campos):
    for hora in range(15, 19):
        x = 239 + 133 * (hora - 15)
        texto(d, x, 54, f'{hora} h', 78, tinta, 21)
        d.line(x, 65, x, 218, linea, 2)
    for i, (nombre, inicio, fin) in enumerate(campos):
        y = 104 + 81 * i
        texto(d, 125, y + 7, nombre, 182, tinta, 21)
        x = 239 + 133 * (int(inicio) - 15)
        d.box(x, y - 23, 133 * (int(fin) - int(inicio)), 46, colores[i], 7)
        d.box(372, y - 23, 133, 46, arena, 4)
        texto(d, 439, y + 8, 'Coinciden', 116, madera, 21)
    d.line(372, 65, 372, 224, madera, 2)
    d.line(505, 65, 505, 224, madera, 2)


def rondas(d, campos):
    for j, (nombre, primera, extra) in enumerate(campos):
        y = 76 + 76 * j
        texto(d, 130, y + 8, nombre, 176, tinta, 21)
        for i in range(int(primera) + int(extra)):
            x = 254 + 54 * i
            d.box(x - 22, y - 24, 45, 48, azul if i < int(primera) else violeta, 9)
            numero = 1 + i + 8 * j if i < int(primera) else '+'
            texto(d, x, y + 8, numero, 38, blanco, 23)
    texto(d, 259, 224, 'Azul · Primera oportunidad', 296, azul, 22)
    texto(d, 556, 224, 'Violeta · Cupo libre', 252, violeta, 22)


def posiciones(d, campos):
    titulo, total, apoyos = campos[0]
    texto(d, 360, 51, titulo, 610, tinta, 24)
    for i in range(int(total)):
        x = 80 + 80 * i
        tono = azul if i < int(apoyos) else violeta
        d.dot(x, 108, 28, tono)
        texto(d, x, 117, i + 1, 45, blanco, 24)
    for i, (nombre, valor) in enumerate(campos[1:]):
        centro = 193 + i * 334
        tarjeta(d, centro, 197, 307, 64, valor + ' · ' + nombre, fondos[i], colores[i])


def plaza(d, campos):
    d.box(44, 31, 632, 204, menta, 19)
    d.box(60, 47, 281, 111, cielo, 12)
    d.box(379, 47, 281, 111, lila, 12)
    for i in range(2):
        x = 201 + 319 * i
        for j in range(3):
            d.box(x - 91 + j * 67, 62, 48, 28, colores[i], 4)
        texto(d, x, 132, campos[i][0], 265, colores[i], 24)
    d.box(50, 169, 620, 53, blanco, 7)
    d.arrow(74, 195, 249, 195, oscuro, 4)
    d.arrow(647, 195, 472, 195, oscuro, 4)
    texto(d, 360, 203, campos[2][0], 194, oscuro, 23)


def conexiones(d, campos):
    puntos = [(137, 130), (360, 58), (360, 207), (583, 130)]
    for a, b, tono in [(0, 1, gris_suave), (1, 3, gris_suave), (0, 2, azul), (2, 3, azul)]:
        d.line(*puntos[a], *puntos[b], tono, 7)
    d.line(456, 78, 482, 109, rojo, 7)
    d.line(456, 109, 482, 78, rojo, 7)
    for i, (x, y) in enumerate(puntos):
        tarjeta(d, x, y, 157, 56, chr(65 + i) + ' · ' + campos[i][0], [cielo, arena, cielo, menta][i])


def cuadricula(d):
    for j, estado in enumerate(('Inicio', 'Corrección')):
        centro = 191 + 336 * j
        texto(d, centro, 46, estado, 244, tinta, 23)
        for columna in range(4):
            x = centro - 103 + columna * 67
            texto(d, x + 11, 76, columna + 1, 54, tinta, 18)
            for fila in range(3):
                y = 106 + fila * 52
                if not columna:
                    texto(d, x - 40, y + 6, 'ABC'[fila], 24, tinta, 19)
                d.box(x - 20, y - 23, 63, 47, menta if fila == 1 else cielo, 6)
                banca = columna == 1 and fila == 1 - j
                arbol = columna == 3 and fila == 1 + j
                if banca or arbol:
                    d.box(x - 19, y - 22, 61, 45, rosa if not j else arena, 5)
                    texto(d, x + 11, y + 6, 'Banca' if banca else 'Árbol', 54, madera, 17)
        if j:
            d.arrow(401, 158, 640, 158, oscuro, 4)


gris_suave = '#8ba6b3'


def participa8(codigo):
    numero = int(codigo)
    tipo, campos, pie = esquemas[numero]
    d = SVG(numero % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    if tipo == 'cuadro':
        alto = min(58, 219 / len(campos))
        tabla(d, campos, 646, 37, alto, 135 - len(campos) * alto / 2)
    elif tipo in ('ruta', 'tiempo'):
        secuencia(d, campos, tipo == 'tiempo')
    elif tipo in ('union', 'bifurca'):
        relacion(d, campos, tipo == 'bifurca')
    elif tipo == 'tablero':
        cuadricula(d)
    else:
        {'doble': dos_columnas, 'prueba': contraste, 'ciclo': circulo, 'barras': columnas,
         'reparto': reparto, 'horas': franjas, 'turnos': rondas, 'votos': posiciones,
         'plaza': plaza, 'mapa': conexiones}[tipo](d, campos)
    d.cap(pie, tinta)
    return d.out()

esquemas = {1: ['tiempo',
     [['Lunes', 'Traslado del buzón'], ['Martes', 'Menos aportes'], ['Viernes', 'Recreo más corto']],
     '¿Qué cambio pudo afectar los aportes del martes?'],
 2: ['doble',
     [['Hoy', 'El archivo no abre', 'Resumen y plazo adicional'], ['Próxima vez', 'Un formato único excluye', 'Dos vías desde el inicio']],
     'Cada nivel de la causa exige una respuesta'],
 3: ['cuadro',
     [['Día', 'Salida habitual', 'Salida adelantada'], ['Seco', '24', '14'], ['Lluvioso', '23', '13']],
     'Asistentes de un grupo de 30 en cada jornada'],
 4: ['ruta',
     [['Entrega', 'Se posterga el envío'], ['Reserva', '24 copias disponibles'], ['Organización', '20 grupos de tres']],
     'Una adaptación permite continuar el aprendizaje'],
 5: ['ciclo', [['Menos respuestas'], ['Menor confianza'], ['Menos propuestas']], 'La devolución periódica puede interrumpir el ciclo'],
 6: ['plaza', [['Exposición'], ['Cajas al cierre'], ['Paso libre']], 'La circulación debe mantenerse en todas las etapas'],
 7: ['union',
     [['Sala fija', 'Facilita la búsqueda'],
      ['Cajas viajeras', 'Acercan la lectura'],
      ['Propuesta mixta', 'Reserva de consulta y registro de cajas']],
     'La respuesta conserva la razón de cada equipo'],
 8: ['barras',
     [['Posibilidades de 80 tarjetas simuladas'], ['Recibir un aviso', '80'], ['Enviar formulario', '60'], ['Solo leer avisos', '20']],
     'Un aviso recibido no asegura la posibilidad de responder'],
 9: ['ruta',
     [['Conocer', 'Agenda accesible'], ['Expresar', 'Medio adecuado'], ['Devolución', 'Respuesta a la idea']],
     'Las tres oportunidades se revisan por separado'],
 10: ['prueba',
      [['Afirmación', 'Ninguna propuesta logra cambios'],
       ['Evidencia', 'El acta vincula una propuesta con el nuevo horario'],
       ['Revisión', 'Al menos una llegó a aplicarse']],
      'Un caso descarta el «nunca» y deja abierta la frecuencia'],
 11: ['tiempo',
      [['Ronda 1', 'Primera y segunda'], ['Ronda 2', 'Tercera y cuarta'], ['Ronda 3', 'Estación 5']],
      'Cinco estaciones con solo dos activas a la vez'],
 12: ['cuadro',
      [['Medio', 'Recibieron', 'Comprendieron'], ['Altavoz', '100', '60 de 100'], ['Texto', '80', '72 de 80']],
      'Llegar a más personas y lograr comprensión son metas distintas'],
 13: ['doble',
      [['Problema registrado', 'Un sector del patio', '10 minutos'], ['Medida propuesta', 'Los tres sectores', '30 minutos']],
      'Busca una medida eficaz que limite menos oportunidades'],
 14: ['union',
      [['Hacer visible', 'Criterios y resultados'],
       ['Mantener en reserva', 'Identidades y motivos'],
       ['Versión para el mural', 'Totales agrupados y canal de revisión']],
      'Quitar el nombre puede ser insuficiente'],
 15: ['ruta',
      [['Declarar', 'Participó en el proyecto K'], ['Sustituir', 'Una persona sin ese vínculo'], ['Comprobar', 'Cuatro evaluaciones']],
      'Prevenir un riesgo evita acusar sin pruebas'],
 16: ['union',
      [['Punto común', 'Consulta mensual'],
       ['Condición de acceso', 'Recibir preguntas antes'],
       ['Nueva propuesta', 'Mesa presencial y caja de preguntas']],
      'Falta confirmar el texto con los tres equipos'],
 17: ['votos',
      [['Equipos del foro', '8', '6'], ['Respaldan el formato', '6'], ['Mantienen una objeción', '2']],
      'La mayoría permite decidir y el disenso orienta la revisión'],
 18: ['doble',
      [['Encuesta escolar', 'Opiniones estudiantiles', '120 respuestas favorables'],
       ['Consulta previa', 'Derecho colectivo', 'Procedimiento estatal']],
      'La cantidad de respuestas no cambia el tipo de proceso'],
 19: ['horas', [['Sala escolar', '15', '17'], ['Capacitación', '16', '18']], 'De 16 a 17 horas coinciden los dos usos previstos'],
 20: ['tiempo',
      [['26 dic. 2026', 'Se anuncia la campaña'], ['27 dic. 2026', 'Atención prevista'], ['8 ene. 2027', 'El aviso ya venció']],
      'La campaña termina y el derecho permanece'],
 21: ['cuadro',
      [['Comunidad', 'Traslado difícil', 'Material por adaptar'], ['A', 'Sí', 'No'], ['B', 'Sí', 'Sí'], ['C', 'No', 'Sí']],
      'B conserva una barrera aun después de mejorar el traslado'],
 22: ['reparto', [['Exposiciones', '40'], ['Transición y preguntas', '8']], 'Cinco grupos con ocho minutos por intervención'],
 23: ['bifurca',
      [['Recepción adulta', 'Revisión inicial reservada'],
       ['Propuesta general', 'Comisión sin nombres'],
       ['Solicitud de ayuda', 'Atención adulta inmediata']],
      'Un pedido de protección no se somete a votación'],
 24: ['prueba',
      [['Frase inicial', 'Todas las familias celebran igual'],
       ['Fuente', 'Una experiencia de una localidad'],
       ['Revisión', 'Una forma de celebrar entre varias']],
      'La diversidad también existe dentro de una comunidad'],
 25: ['doble',
      [['Foro del asunto', '¿Dónde hay demora?', 'Comparar las fechas'],
       ['Foro de participación', '¿Cómo contribuimos?', 'Ensayar la ruta del aviso']],
      'La responsabilidad debe responder al problema encontrado'],
 26: ['ruta',
      [['Producto', '60 trípticos'], ['Mecanismo', 'Información comprensible'], ['Resultado', 'Elegir un servicio y explicarlo']],
      'Un producto terminado aún necesita una prueba de uso'],
 27: ['cuadro',
      [['Instancia', 'Solicitud', 'Estado'],
       ['Biblioteca', 'Revisión', 'Confirmada'],
       ['Dirección', 'Ensayo escolar', 'Autorizado'],
       ['Local comunal', 'Uso del espacio', 'Pendiente']],
      'Solo se anuncia lo que se ha confirmado expresamente'],
 28: ['barras',
      [['Hojas requeridas para 36 estudiantes'], ['Copias individuales', '144'], ['Seis juegos grupales', '24'], ['Disponibles en el aula', '24']],
      'Ahorro de material con acceso efectivo para todos'],
 29: ['reparto', [['Acabado', '10'], ['Prueba', '12'], ['Corrección', '18'], ['Margen', '2']], 'Plan revisado para los 42 minutos disponibles'],
 30: ['tiempo',
      [['Miércoles', 'Recibir preguntas'], ['Jueves', 'Organizar aportes'], ['Viernes', 'Responder en la sesión']],
      'Primero se escuchan los aportes y luego se decide'],
 31: ['bifurca',
      [['Veinte tarjetas', 'Necesidades ficticias'],
       ['Doce sobre el horario', 'Dos franjas de atención'],
       ['Ocho sobre distancia', 'Otro punto en el plano']],
      'Cada barrera orienta una prueba diferente'],
 32: ['barras',
      [['Tarjetas que alcanzan cada paso'], ['Inicio', '24'], ['Entrada', '22'], ['Libro localizado', '14'], ['Devolución ubicada', '12']],
      'Ocho tarjetas se detienen en la búsqueda del título'],
 33: ['reparto', [['En préstamo', '10'], ['Reservados', '6'], ['Disponibles', '14']], 'Los tres estados suman 30 libros diferentes'],
 34: ['turnos', [['Primera ronda', '8', '0'], ['Segunda ronda', '6', '2']], 'Primero se atienden los catorce códigos diferentes'],
 35: ['bifurca',
      [['Diferencia de tres', 'Revisar inventario'], ['Asignación de títulos', 'Pausa y corrección'], ['Lectura independiente', 'Puede continuar']],
      'La pausa afecta a la tarea que depende del dato dudoso'],
 36: ['reparto', [['Problema', '25'], ['Ensayo', '65'], ['Corrección', '55'], ['Cierre', '35']], 'Guion en papel de 180 segundos sin grabaciones'],
 37: ['mapa', [['Ingreso'], ['Banca'], ['Jardín'], ['Juegos']], 'El camino A, C, D queda conectado en el plano'],
 38: ['prueba',
      [['Plano', 'Hay una interrupción entre B y D'],
       ['Finalidad', 'Proteger el acceso al lugar de juego'],
       ['Pedido', 'Identificar al equipo que puede evaluar la barrera']],
      'Una petición precisa permite revisar la respuesta'],
 39: ['doble',
      [['Acceso con peso triple', 'B obtiene 10', 'C obtiene 9'], ['Pesos iguales', 'B obtiene 4', 'C obtiene 5']],
      'Solo se califican opciones que conservan el paso'],
 40: ['tablero', [['Banca'], ['Árbol']], 'La fila B debe quedar libre de extremo a extremo'],
 41: ['cuadro',
      [['Grupo', 'Estado', 'Cantidad'],
       ['Previo', 'Cumplido', '84'],
       ['Previo', 'En ejecución', '2'],
       ['Nuevo', 'Adoptado', '27'],
       ['Acumulado', 'Todos', '113']],
      'El 97,7 % corresponde al grupo de 86 acuerdos anteriores'],
 42: ['ruta',
      [['Elegir', 'Plano respaldado por el acta'], ['Ensayar', 'Recorrer toda la fila B'], ['Transferir', 'Otro equipo repite y explica']],
      'La continuidad se demuestra con una ejecución independiente']}
