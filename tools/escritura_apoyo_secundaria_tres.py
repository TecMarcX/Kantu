"""Esquemas de lectura y revisión de textos en castellano para el tercer grado."""
from tecnologia_quinto import SVG, blanco, tinta, gris, cielo, arena, linea, menta, texto

azul, morado, verde = '#235588', '#784189', '#075e53'
tonos = [azul, morado, verde]
fondos = ['#deedff', '#f7e8fb', '#d6f6ec']
papel = '#fcf4dc'
ocre = '#915029'


def carta(d, partes):
    d.box(39, 28, 637, 211, papel, 12)
    d.line(91, 34, 91, 234, '#e5ae8e', 2)
    for i, (nombre, fragmento) in enumerate(partes):
        y = 69+64*i
        d.dot(65, y, 17, tonos[i])
        texto(d, 65, y+6, i+1, 27, blanco, 19)
        d.lines(198, y, nombre, 185, 52, 22, tonos[i], True, 2)
        d.lines(473, y, fragmento, 349, 56, 22, tinta, True, 2)
        if i < 2:
            d.line(105, y+32, 659, y+32, linea, 2)


def dialogo(d, partes):
    for i, (nombre, fragmento) in enumerate(partes):
        y = 54+i*79
        d.box(44, y-28, 171, 56, tonos[i], 23)
        d.lines(130, y, nombre, 149, 48, 20, blanco, True, 2)
        d.path(f'M246 {y-11} L224 {y+4} L246 {y+10} Z', fondos[i])
        d.box(242, y-33, 435, 66, fondos[i], 12)
        d.lines(460, y, fragmento, 405, 59, 23, tinta, True, 2)


def revision(d, partes):
    for i, (nombre, fragmento) in enumerate(partes):
        y = 56+77*i
        if i < 2:
            d.line(56, y, 56, y+77, linea, 3)
        d.dot(56, y, 16, tonos[i])
        texto(d, 56, y+6, i+1, 24, blanco, 19)
        d.lines(171, y, nombre, 170, 57, 22, tonos[i], True, 2)
        d.box(275, y-33, 403, 66, fondos[i], 8)
        d.box(275, y-33, 7, 66, tonos[i], 3)
        d.lines(478, y, fragmento, 374, 58, 23, tinta, True, 2)


def fuentes(d, partes):
    for i, (nombre, fragmento) in enumerate(partes[:2]):
        y = 75+114*i
        d.box(36, y-50, 314, 100, fondos[i], 11)
        d.box(36, y-50, 7, 100, tonos[i], 3)
        texto(d, 197, y-18, nombre, 277, tonos[i], 21)
        d.lines(197, y+15, fragmento, 284, 58, 22, tinta, True, 2)
        d.arrow(356, y, 394, 132+(i*2-1)*19, gris, 3)
    nombre, fragmento = partes[2]
    d.box(400, 30, 279, 204, menta, 18)
    d.lines(540, 73, nombre, 250, 61, 24, verde, True, 2)
    d.line(452, 105, 630, 105, verde, 2)
    d.lines(540, 165, fragmento, 252, 106, 24, tinta, True, 4)


def ruta(d, partes):
    for i, (nombre, fragmento) in enumerate(partes):
        x = 136+224*i
        d.box(x-96, 41, 192, 199, fondos[i], 14)
        d.dot(x, 47, 20, tonos[i])
        texto(d, x, 54, i+1, 36, blanco, 22)
        d.lines(x, 98, nombre, 172, 55, 23, tonos[i], True, 2)
        d.line(x-55, 128, x+55, 128, tonos[i], 2)
        d.lines(x, 181, fragmento, 172, 98, 22, tinta, True, 4)
        if i < 2:
            d.arrow(x+100, 140, x+124, 140, gris, 3)


def contraste(d, partes):
    for i, (nombre, fragmento) in enumerate(partes[:2]):
        x = 196+328*i
        d.box(x-155, 22, 310, 134, fondos[i], 14)
        d.box(x-147, 29, 294, 38, tonos[i], 10)
        texto(d, x, 55, nombre, 275, blanco, 22)
        d.lines(x, 110, fragmento, 284, 80, 23, tinta, True, 3)
        d.line(x, 157, x, 169, gris, 2.5)
        d.line(x, 169, 360, 169, gris, 2.5)
    d.arrow(360, 169, 360, 188, gris, 3)
    d.box(40, 191, 640, 53, fondos[2], 10)
    nombre, fragmento = partes[2]
    d.lines(141, 217, nombre, 186, 50, 21, verde, True, 2)
    d.line(245, 197, 245, 238, verde, 2)
    d.lines(458, 217, fragmento, 408, 49, 22, tinta, True, 2)


def enlace(d, partes):
    for i, (nombre, fragmento) in enumerate(partes):
        x = 131+i*229
        d.lines(x, 62, nombre, 194, 63, 24, tonos[i], True, 2)
        d.line(x, 94, x, 115, tonos[i], 3)
        d.box(x-98, 114, 196, 98, fondos[i], 10)
        d.lines(x, 163, fragmento, 181, 92, 24, tinta, True, 3)
        if i:
            d.line(x-128, 164, x-101, 164, gris, 4)
            d.dot(x-115, 164, 8, gris)


def escena(d, partes):
    for i, (nombre, fragmento) in enumerate(partes):
        x = 136+224*i
        d.box(x-92, 23, 184, 207, fondos[i], 16)
        d.box(x-91, 23, 182, 48, tonos[i], 12)
        texto(d, x, 55, nombre, 167, blanco, 22)
        d.lines(x, 117, fragmento, 164, 86, 22, tinta, True, 3)
        if i == 1:
            for v in [-1, 1]:
                d.box(x+11*v-6, 172, 12, 39, tonos[i], 4)
        else:
            d.path(f'M{x-11} 170 l28 21 l-28 21 Z', tonos[i])
        if i < 2:
            d.line(x+98, 124, x+126, 124, gris, 3)


def respuestas(d):
    for i in range(10):
        c = azul if i < 6 else morado if i < 8 else gris
        d.dot(79+i*62, 64, 23, c)
        texto(d, 79+i*62, 71, i+1, 38, blanco, 21)
    for i, (cantidad, efecto) in enumerate([(6, 'Conocer el final'), (2, 'Conservar la sorpresa'), (2, 'Sin respuesta')]):
        x = 140+i*220
        color = [azul, morado, gris][i]
        d.box(x-99, 110, 198, 122, fondos[i] if i < 2 else '#ecf0f4', 14)
        texto(d, x, 158, cantidad, 150, color, 38)
        d.lines(x, 195, efecto, 174, 59, 21, tinta, True, 2)


def versiones(d):
    for i, (notas, terminos) in enumerate([(4, 2), (7, 3), (10, 5)]):
        x = 153+i*207
        for j, v in enumerate([notas, terminos]):
            y = 180-11*v
            c = tonos[j]
            xx = x-24+j*48
            d.box(xx-18, y, 36, 180-y, c, 3)
            texto(d, xx, y-7, v, 38, c, 21)
        texto(d, x, 213, f'Versión {i+1}', 178, tinta, 20)
    d.line(72, 181, 646, 181, gris, 2)
    for j, rotulo in enumerate(['Notas', 'Términos']):
        d.box(226+j*153, 19, 17, 17, tonos[j], 3)
        texto(d, 295+j*153, 35, rotulo, 99, tinta, 19)


def asistencia(d):
    for j, (nombre, cifra, valor) in enumerate([('Selva', '9,7 %', 9.7), ('Sierra', '7,6 %', 7.6)]):
        y = 87+j*66
        texto(d, 102, y+7, nombre, 112, tonos[j], 23)
        d.box(179, y-17, 360, 34, fondos[j], 4)
        d.box(179, y-17, 36*valor, 34, tonos[j], 4)
        texto(d, 615, y+9, cifra, 122, tonos[j], 27)
    texto(d, 357, 42, 'Personas de 14 años a más', 540, tinta, 23)
    for j in range(6):
        x = 179+j*72
        d.line(x, 185, x, 194, gris, 2)
        texto(d, x, 218, f'{2*j} %', 64, gris, 17)
    d.line(179, 187, 539, 187, gris, 2)


def tasas(d):
    d.box(43, 30, 625, 70, cielo, 12)
    texto(d, 355, 74, 'Tasa nacional de 2025 · 87,7 %', 580, azul, 26)
    for i, (nombre, calculo, medida) in enumerate([('De 2024 a 2025', '87,7 − 86,6 = 1,1', 'puntos de aumento'), ('Urbana y rural en 2025', '88,2 − 86,2 = 2', 'puntos de diferencia')]):
        x = 201+312*i
        d.box(x-147, 110, 294, 126, fondos[i+1], 14)
        texto(d, x, 142, nombre, 274, tonos[i+1], 21)
        texto(d, x, 181, calculo, 271, tinta, 28)
        texto(d, x, 213, medida, 275, gris, 19)


def prestamos(d):
    for i, (nombre, v) in enumerate([('Lunes', 4), ('Martes', 5), ('Miércoles', 12)]):
        x = 116+130*i
        y = 183-11*v
        d.box(x-36, y, 72, 183-y, tonos[i], 4)
        texto(d, x, y-7, v, 65, tonos[i], 23)
        texto(d, x, 211, nombre, 116, tinta, 19)
    d.line(51, 184, 435, 184, gris, 2)
    d.line(51, 106, 221, 106, ocre, 3)
    d.line(271, 106, 435, 106, ocre, 3)
    d.box(457, 35, 203, 175, papel, 12)
    texto(d, 559, 76, 'Promedio', 175, ocre, 23)
    texto(d, 559, 124, '21 ÷ 3 = 7', 168, tinta, 26)
    texto(d, 559, 168, 'préstamos al día', 175, ocre, 21)


def escrituraapoyo9(codigo):
    numero = int(codigo)
    titulo, partes, modo = esquemas[numero]
    d = SVG(numero % 5)
    d.box(18, 12, 684, 239, blanco, 18)
    graficos = {12: respuestas, 14: versiones, 17: asistencia, 31: tasas, 32: prestamos}
    formatos = {'carta': carta, 'dialogo': dialogo, 'revision': revision, 'fuentes': fuentes,
                'ruta': ruta, 'contraste': contraste, 'enlace': enlace, 'escena': escena}
    if numero in graficos:
        graficos[numero](d)
    else:
        formatos[modo](d, partes)
    d.box(25, 263, 670, 62, blanco, 18)
    d.lines(360, 294, titulo, 636, 58, 25, tinta, True, 2)
    return d.out()


esquemas = {1: ('Una cita que necesita respuesta',
     [['Petición', 'Quince minutos de reunión'], ['Motivo', 'Intercambio de libros'], ['Opciones', 'Miércoles o viernes']],
     'carta'),
 2: ('Dos tratos posibles para una invitación',
     [['Cercano', '¿Traes tu cuaderno?'], ['Formal', '¿Podría traer su cuaderno?'], ['Constante', 'Mostrar cómo nace la ilustración']],
     'dialogo'),
 3: ('Tres verbos de una entrega',
     [['Recibir', 'Llegaron tres fichas.'], ['Revisar', 'Las leerán el viernes.'], ['Aprobar', 'Falta una decisión.']],
     'revision'),
 4: ('Una disculpa que repara la atribución',
     [['Error', 'Firma de tercero A'], ['Reconocimiento', 'Obra de tercero B'], ['Reparación', 'Nuevo rótulo y aclaración']],
     'carta'),
 5: ('Lo reservado y lo pendiente',
     [['Biblioteca', 'Veinte sillas hasta el jueves a las 12'],
      ['Dirección', 'Patio sin autorización'],
      ['Equipo', 'Gestionar el permiso a tiempo']],
     'fuentes'),
 6: ('Una guía con una ruta posible',
     [['Objetivo', 'Conocer la elección del libro'], ['Pregunta', '¿Cómo lo eligió?'], ['Si hubo cambio', '¿Qué le hizo elegir otro?']],
     'ruta'),
 7: ('Tres alcances de una información',
     [['Ana', 'Asistió por la mañana.'], ['Lino', 'Recibió un comentario.'], ['Redacción', 'Queda por confirmar la tarde.']],
     'fuentes'),
 8: ('La fecha de una carta y sus límites',
     [['Recuerdo', 'Se menciona Lima.'], ['Pie de imagen', 'Roma, 24 de enero de 1920.'], ['Catálogo', 'Recepción sin fecha conocida.']],
     'contraste'),
 9: ('Cómo se cuenta una asistencia',
     [['Testimonio', 'Cuatro visitas en doce meses'], ['Indicador', 'Al menos una visita'], ['Unidad', 'Una persona que asistió']],
     'fuentes'),
 10: ('Dos preguntas de distinto alcance',
      [['Patio', '¿Llovía a las siete?'], ['Distrito', '¿Qué climas muestra el mapa?'], ['Revisión', 'Cambian la escala y el periodo.']],
      'contraste'),
 11: ('Cuatro turnos para dos propósitos',
      [['Razón del patio', 'Conversar entre grados'], ['Ajuste', 'Tres visitas y un encuentro'], ['Pregunta', '¿Cuándo pueden coincidir?']],
      'dialogo'),
 12: ('Diez asistentes y ocho respuestas',
      [['Seis', 'Conocer el final para ensayar'], ['Dos', 'Conservar la sorpresa'], ['Dos más', 'Sin respuesta']],
      'revision'),
 13: ('De una observación a una decisión', [['Enlace', 'Como'], ['Causa', 'la flecha confunde,'], ['Decisión', 'la moveremos.']], 'enlace'),
 14: ('Cambios observados en tres versiones',
      [['Primera', '4 notas y 2 términos'], ['Segunda', '7 notas y 3 términos'], ['Tercera', '10 notas y 5 términos']],
      'ruta'),
 15: ('Dos momentos del mismo recorrido',
      [['Plan', 'Una vez que termine la visita'], ['Memoria', 'Una vez que terminó la visita'], ['Cantidad', 'Dos previstos y tres comparados']],
      'contraste'),
 16: ('Dos sujetos y un verbo en plural', [['Tanto', 'el Manu'], ['Como', 'el Alto Madre de Dios'], ['Verbo', 'aparecen en el pie.']], 'enlace'),
 17: ('Asistencia al teatro en 2024', [['Selva', '9,7 %'], ['Sierra', '7,6 %'], ['Población', 'De 14 años a más']], 'contraste'),
 18: ('Dos lecturas de una misma expresión',
      [['Rutina', 'Siempre que termina la sesión'], ['Regla', 'Siempre que haya un docente'], ['Prueba', 'Cada vez que o con tal de que']],
      'dialogo'),
 19: ('Una pieza y una de sus partes', [['Antecedente', 'un recipiente'], ['Relativo', 'cuya'], ['Parte', 'tapa encaja bien']], 'enlace'),
 20: ('Tres responsabilidades en la ficha del traje',
      [['Obsequió', 'Agripina Castro'], ['Recibió', 'Alicia Maguiña'], ['Confección', 'Taller de Pelayo García Ramos']],
      'revision'),
 21: ('Una palabra que puede recuperarse',
      [['Primera mención', 'La puerta de una escena'], ['Segunda mención', 'La de otra escena'], ['Prueba', '¿Se entiende «puerta»?']],
      'contraste'),
 22: ('Qué parte del registro se repite',
      [['Noa', 'Ubica cerámica y dibuja.'], ['Joel', 'Ubica cestería.'], ['En común', 'Localizar una sección']],
      'fuentes'),
 23: ('Una distribución y un total', [['Conjunto', 'Tres copias'], ['Por pieza', 'Dos etiquetas'], ['En total', 'Seis etiquetas']], 'enlace'),
 24: ('Dos usos de «se» en un folleto',
      [['Sujeto plural', 'Se muestran dos imágenes.'], ['Personas', 'Se recibe a los visitantes.'], ['Revisión', '¿Hay un sujeto plural?']],
      'revision'),
 25: ('Una letra distingue dos sentidos',
      [['Gobierno local', 'concejo municipal'], ['Recomendación', 'consejo de la tutora'], ['Comprobación', 'Leer el nombre oficial']],
      'contraste'),
 26: ('La tarea anterior y la nueva',
      [['Anterior', 'Has ordenado las páginas.'], ['Nueva', 'Haz una lista.'], ['Prueba', 'Realiza una lista.']],
      'revision'),
 27: ('Una tilde en el registro de visita',
      [['Acción', 'Hacía un plano.'], ['Dirección', 'Miré hacia la sala.'], ['Límite', 'No se afirma que entré.']],
      'dialogo'),
 28: ('De la entrevista a la nota',
      [['Pregunta', '¿Por qué cambiaron?'], ['Informe', 'Preguntamos por qué.'], ['Causa', 'Porque faltaban libros.']],
      'enlace'),
 29: ('Dos pruebas antes de escribir la tilde',
      [['Continúa', 'Aún faltan dos textos.'], ['Incluye', 'Aun los descartados.'], ['Sustitución', 'Todavía o incluso']],
      'contraste'),
 30: ('Una hache y dos tareas del revisor',
      [['Falta', 'Echo de menos dos fechas.'], ['Listo', 'El plano está hecho.'], ['Listas', 'Las fichas están hechas.']],
      'dialogo'),
 31: ('Dos medidas que no deben intercambiarse',
      [['En 2025', '87,7 % nacional'], ['En un año', '1,1 puntos de aumento'], ['Entre áreas', '2 puntos de diferencia']],
      'cifras'),
 32: ('Qué resumen necesita el lector',
      [['Promedio', '7 préstamos por día'], ['Máximo', '12 el miércoles'], ['Periodo', 'Tres jornadas simuladas']],
      'contraste'),
 33: ('Una lista que admite otros ejemplos',
      [['Grupo', 'Oleaginosas'], ['Selección', 'Castaña, almendra y pecana'], ['Otro ejemplo', 'Semillas de ajonjolí']],
      'ruta'),
 34: ('Un caso dentro de una idea más amplia',
      [['Concepto', 'Prolongar el uso de materiales'], ['Ejemplo', 'Se reusaron 9 de 12 paneles.'], ['Pendiente', '¿Qué pasó con los otros 3?']],
      'fuentes'),
 35: ('Dos ambientes descritos en el libro',
      [['Oso', 'Laderas altoandinas'], ['Zorro', 'Ambientes áridos'], ['Criterio', 'Ambiente de cada ejemplo']],
      'contraste'),
 36: ('Del anuncio al dato situado',
      [['Exceso', 'El mejor del mundo'], ['Fuente', 'Un caso del Alto Mayo'], ['Redacción', 'Se destaca su calidad.']],
      'revision'),
 37: ('Lo observado se convierte en conversación',
      [['Paisaje', 'Mar junto al desierto'], ['Recuerdo', 'Dibujos de los primos'], ['Respuesta', '¿Qué colores elegirías?']],
      'carta'),
 38: ('Una voz descubre qué faltaba',
      [['Inicio', 'Voy a guardar el cuaderno.'], ['Hallazgo', 'La sombra bajo la flor'], ['Cambio', 'Voy a probar otra vez.']],
      'dialogo'),
 39: ('Una escena que reparte la información',
      [['Joel', 'Ya encontré mi entrada.'], ['Acción', 'Muestra el dibujo.'], ['Tania', '¿Y tu entrada?']],
      'escena'),
 40: ('Tres tiempos de una imagen',
      [['Documento', 'Publicación de 1901'], ['Recuerdo', 'El año pasado dibujé la plaza.'], ['Presente', 'Ahora completo una copia.']],
      'ruta'),
 41: ('Una descripción para escuchar',
      [['Primera voz', 'Parque Nacional Huascarán'], ['Pausa', 'Separar dos ideas'], ['Segunda voz', 'La laguna entre dos nevados']],
      'escena'),
 42: ('Una pista y dos desenlaces',
      [['Final cerrado', 'Olga devuelve la llave.'], ['Final abierto', 'La llave aparece en la sala.'], ['Pregunta', '¿Quién la había retirado?']],
      'contraste'),
 43: ('De «todos» a dos relatos concretos',
      [['Borrador', 'Todos aprenden en casa.'], ['Contraste', 'Hay un taller comunal.'], ['Edición', 'Dos caminos para aprender.']],
      'revision'),
 44: ('Una respuesta para cada aspecto',
      [['Acceso', 'Encontré la sala.'], ['Duración', 'Me faltó tiempo.'], ['Formulario', 'Dos respuestas distintas']],
      'dialogo'),
 45: ('Un aviso independiente del afiche',
      [['Traslado', 'Del patio a la biblioteca'], ['Momento', '12 de junio a las 15 horas'], ['Material', 'Un cuaderno']],
      'carta'),
 46: ('Dos acciones con exigencias distintas',
      [['Puede', 'Modificar el título'], ['Debe', 'Guardar la ficha'], ['Prueba', '¿Se admite dejar el título?']],
      'contraste'),
 47: ('Una devolución en tres movimientos',
      [['Ubicación', 'Cronograma'], ['Duda', '¿Afiche o informe?'], ['Ajuste', 'Nombrar documento y responsable']],
      'revision'),
 48: ('Dos textos nacen de las mismas fuentes',
      [['Acta', 'A las 10 en Huaraz'], ['Solicitud', 'Evaluar el inicio a las 11'], ['Aviso vigente', 'Se mantiene la hora de las 10']],
      'ruta')}
