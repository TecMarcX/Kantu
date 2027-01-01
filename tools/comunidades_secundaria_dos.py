"""Esquemas para interpretar fuentes digitales y participar en comunidades virtuales."""

from figures import SVG as Lienzo, drawicon as pictograma
from figures import blue as azul, ink as tinta, mint as verde, violet as morado, white as blanco

_tonos = (azul, verde, morado, '#a34a22')
_fondos = ('#e3efff', '#d8f5ed', '#f1e8ff', '#ffe9d2')


def _figura(lienzo, x, y, simbolo, ancho):
    if not pictograma(lienzo, x, y, simbolo, ancho):
        raise ValueError('No hay pictograma para ' + simbolo)


def _marco(lienzo, titulo, cierre):
    lienzo.box(17, 12, 686, 235, blanco, 20)
    lienzo.text(360, 48, titulo, 27, tinta, w=635)
    lienzo.cap(cierre)


def _doble(lienzo, titulo, cierre, izquierda, derecha):
    _marco(lienzo, titulo, cierre)
    for indice, (icono, nombre, descripcion) in enumerate((izquierda, derecha)):
        centro = 198 + indice * 324
        lienzo.box(centro-157, 65, 314, 166, _fondos[indice], 17)
        _figura(lienzo, centro, 100, icono, 52)
        lienzo.text(centro, 155, nombre, 25, _tonos[indice], w=285)
        lienzo.lines(centro, 191, descripcion, 286, 61, 23, tinta, n=2)


def _secuencia(lienzo, titulo, cierre, *hitos):
    _marco(lienzo, titulo, cierre)
    lienzo.line(145, 125, 575, 125, '#a9bfd3', 7)
    for i, (fecha, accion) in enumerate(hitos):
        centro = 145 + 215*i
        lienzo.text(centro, 92, fecha, 25, _tonos[i], w=196)
        lienzo.dot(centro, 125, 13, _tonos[i])
        lienzo.dot(centro, 125, 5, blanco)
        lienzo.box(centro-103, 150, 206, 80, _fondos[i], 12)
        lienzo.lines(centro, 190, accion, 188, 72, 22, tinta, n=3)


def _preguntas(lienzo, titulo, cierre, *filas):
    _marco(lienzo, titulo, cierre)
    for indice, (etiqueta, contenido) in enumerate(filas):
        y = 63 + 58 * indice
        lienzo.box(44, y, 190, 52, _fondos[indice], 11)
        lienzo.text(139, y+34, etiqueta, 22, _tonos[indice], w=176)
        lienzo.arrow(247, y+26, 282, y+26, _tonos[indice], 4)
        lienzo.lines(484, y+26, contenido, 391, 50, 22, tinta, n=2)


def _conjuntos(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, nombre in enumerate(('12 489 atenciones en total',
                                 '11 142 de acceso a internet',
                                 '8292 accesos de estudiantes')):
        margen = 46 + i*65
        lienzo.box(margen, 65 + 54*i, 720 - margen*2, 170 - 59*i, _fondos[i], 15)
        lienzo.text(360, 99 + 54*i, nombre, 24, _tonos[i], w=665 - margen*2)


def _tasas(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    lienzo.text(370, 90, '2025', 23, azul)
    lienzo.text(580, 90, '2026', 23, verde)
    for i, (trimestre, previo, actual) in enumerate((('Primer trimestre', '58,2', '62,7'),
                                                    ('Segundo trimestre', '60,7', '64,5'),
                                                    ('Tercer trimestre', '59,8', '64,9'))):
        y = 100 + 46*i
        lienzo.text(151, y+27, trimestre, 21, tinta, w=219)
        for j, valor in enumerate((previo, actual)):
            x = 370 + 210*j
            lienzo.box(x-87, y, 174, 39, _fondos[j], 9)
            lienzo.text(x, y+28, valor+' %', 23, _tonos[j])


def _foros(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, rotulo in enumerate(('Asunto público', 'Participación')):
        lienzo.text(320+232*i, 87, rotulo, 21, _tonos[i], w=205)
    for i, (codigo, valor) in enumerate((('A', 2), ('B', 1), ('C', 1), ('D', 0))):
        y = 97+35*i
        lienzo.text(111, y+22, 'Código '+codigo, 20, tinta)
        for j in range(2):
            x = 320 + j*232
            lienzo.box(x-102, y, 204, 29, _fondos[j if valor else 3], 7)
            cantidad = ('Sin aporte', '1 mensaje', '2 mensajes')[valor]
            lienzo.text(x, y+21, cantidad, 19, _tonos[j if valor else 3])


def _copias(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, (etiqueta, dato, x, y) in enumerate((('Base V1', 'Lectura libre el martes', 135, 145),
                                                ('Copia A', 'Dos relatos', 355, 101),
                                                ('Copia B', 'El jueves', 355, 195),
                                                ('Versión V2', 'Dos relatos el jueves', 580, 145))):
        lienzo.box(x-93, y-42, 186, 84, _fondos[i], 12)
        lienzo.text(x, y-14, etiqueta, 22, _tonos[i], w=171)
        lienzo.lines(x, y+17, dato, 167, 46, 20, tinta, n=2)
    for y in (101, 195):
        lienzo.arrow(232, 145+(y-145)*.36, 257, y, azul, 3)
        lienzo.arrow(453, y, 482, 145+(y-145)*.36, verde, 3)


def _estados(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, (color, estado, accion) in enumerate((('#138464', 'Listo', 'Incluir en la síntesis'),
                                                 ('#f1b634', 'En revisión', 'Esperar la comprobación'),
                                                 ('#c64840', 'Falta fuente', 'Añadir la referencia'))):
        y = 92+56*i
        lienzo.box(50, y-25, 620, 49, '#f1f6fa', 12)
        lienzo.dot(87, y, 16, color)
        lienzo.text(210, y+7, estado, 20, tinta, w=174)
        lienzo.arrow(310, y, 344, y, tinta, 3)
        lienzo.text(505, y+7, accion, 21, tinta, w=284)


def _parejas(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, pais in enumerate(('Perú', 'Ecuador')):
        y = 100+92*i
        lienzo.text(100, y+8, pais, 24, _tonos[i], w=119)
        for j in range(8):
            x = 202 + j*62
            lienzo.dot(x, y, 21, _tonos[i])
            lienzo.text(x, y+7, j+1, 21, blanco)
            if i:
                lienzo.line(x, 124, x, 168, morado, 4)
                lienzo.dot(x, 146, 7, morado)


def _rios(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    lienzo.path('M 64 104 H 211 C 271 104 273 150 341 150', 'none', azul, 15)
    lienzo.path('M 64 194 H 211 C 271 194 273 150 341 150', 'none', '#2f9489', 15)
    lienzo.path('M 341 150 H 651', 'none', '#1b7297', 21)
    lienzo.arrow(568, 150, 631, 150, blanco, 4)
    lienzo.text(136, 86, 'Manu', 23, azul)
    lienzo.text(156, 231, 'Alto Madre de Dios', 21, verde)
    lienzo.text(500, 120, 'Madre de Dios', 26, tinta)
    lienzo.text(500, 200, 'Después de la unión', 20, tinta)


def _circuito(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    lienzo.box(45, 88, 234, 124, _fondos[0], 12)
    lienzo.text(162, 144, 'Equipo que', 23, tinta)
    lienzo.text(162, 174, 'coordina', 23, tinta)
    for i, via in enumerate(('Foro', 'Cartelera')):
        y = 102+87*i
        lienzo.box(490, y-27, 170, 68, _fondos[i+1], 12)
        lienzo.text(575, y+14, via, 24, _tonos[i+1])
        lienzo.arrow(291, y-4, 478, y-4, azul, 4)
        lienzo.arrow(478, y+23, 291, y+23, verde, 4)
    lienzo.text(384, 154, 'Aviso y consulta', 19, tinta, w=182)


def _pruebas(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, (nombre, exitos) in enumerate((('Antes', 3), ('Después', 5))):
        y = 103 + 78*i
        lienzo.text(112, y+9, nombre, 24, tinta, w=129)
        for j in range(6):
            x = 215 + j*63
            logrado = j < exitos
            lienzo.box(x-25, y-25, 50, 50, _tonos[i] if logrado else '#e1e7ed', 10)
            if logrado:
                lienzo.path(f'M{x-13} {y} l 9 9 l 16 -19', 'none', blanco, 5)
            else:
                lienzo.line(x-9, y, x+9, y, tinta, 4)
        lienzo.text(618, y+9, f'{exitos} de 6', 22, _tonos[i], w=94)


def _atenciones(lienzo, titulo, cierre):
    _marco(lienzo, titulo, cierre)
    for i, (mes, total) in enumerate((('Setiembre', 10132), ('Noviembre', 12489))):
        y = 100 + i*61
        lienzo.text(186, y+8, mes, 23, tinta, w=150, align='end')
        lienzo.box(205, y-17, 360*total/12489, 34, _tonos[i], 3)
        lienzo.text(625, y+8, f'{total:,}'.replace(',', ' '), 23, _tonos[i], w=101)
    lienzo.line(204, 75, 204, 187, tinta, 3)
    lienzo.text(360, 222, 'Diferencia de 2357 atenciones', 24, morado)


def comunidades_dos(codigo):
    numero = int(codigo)
    lienzo = Lienzo(numero % 5)
    if numero == 1:
        _preguntas(lienzo, 'Beca 18 de 2027 • tres documentos',
            'Pronabec • revisa qué artículo cambió en cada norma.',
            ('Bases iniciales', 'La primera fecha es el 16 de octubre de 2026.'),
            ('RDE 180', 'Revisa un requisito documental.'),
            ('RDE 182', 'El cierre pasa al 18 de octubre de 2026.'))
    elif numero == 2:
        _doble(lienzo, 'Una jornada de aves en dos fechas de publicación',
            'Dos anuncios sobre el 9 de mayo de 2026.',
            ('🗞️', 'MINAM • 8 de mayo', 'La jornada será mañana.'),
            ('📣', 'SERNANP • 9 de mayo', 'La jornada es hoy.'))
    elif numero == 3:
        _preguntas(lienzo, 'Tres comprobaciones para una captura',
            'La fecha de reenvío puede diferir de la edición.',
            ('Entidad', '¿Qué institución publicó el aviso?'),
            ('Vigencia', '¿A qué edición y día se refiere?'),
            ('Contenido', '¿Existe una precisión posterior?'))
    elif numero == 4:
        _conjuntos(lienzo, 'Pronatel • centros de acceso digital en noviembre de 2026',
            'Los accesos escolares ya figuran dentro del total.')
    elif numero == 5:
        _preguntas(lienzo, 'Qué responde cada consulta sobre conectividad',
            '¿Qué falta saber para organizar una sesión en vivo?',
            ('Localidad', 'Área reportada para una tecnología.'),
            ('Servicio', 'Desempeño agregado del mes.'),
            ('Plan del aula', 'Una alternativa de participación diferida.'))
    elif numero == 6:
        _doble(lienzo, 'INEI • segundo trimestre de 2026',
            'El grupo y la condición cambian de una nota a otra.',
            ('🏘️', '64,5 % de hogares', 'Conexión en el hogar.'),
            ('👥', '80,9 % del grupo', 'Uso individual de 6 a 17 años.'))
    elif numero == 7:
        _secuencia(lienzo, 'Del índice al trabajo original',
            'Dos registros pueden llevar al mismo trabajo.',
            ('Colección', 'Agrupa recursos sobre un tema.'),
            ('Registro', 'Permite identificar título, autor y fecha.'),
            ('Obra', 'Contiene el método y los resultados.'))
    elif numero == 8:
        _doble(lienzo, 'Usos de internet en empresas en 2024',
            'INEI • se podía declarar más de un uso de internet.',
            ('📨', 'Correo electrónico', '76,1 % de empresas usuarias de internet.'),
            ('💬', 'Redes sociales', '65,1 % de empresas usuarias de internet.'))
    elif numero == 9:
        _tasas(lienzo, 'Hogares con internet en el Perú • 2026',
            'INEI • identifica los extremos de cada comparación.')
    elif numero == 10:
        _doble(lienzo, 'Dos iniciativas para acercar la lectura',
            'La previsión de atención y el balance son datos distintos.',
            ('🏛️', 'El Carmen', 'Más de 2000 posibles beneficiarios.'),
            ('📚', 'Libros Viajeros', '6081 usuarios atendidos en 2026.'))
    elif numero == 11:
        _preguntas(lienzo, '¿Qué fuente respalda cada frase?',
            'Medir radiación y medir temperatura son tareas distintas.',
            ('IGP', 'Mediciones de radiación UV en Huancayo.'),
            ('MINEDU', 'Orientaciones de protección solar.'),
            ('Temperatura', 'Otra variable que requiere su propio registro.'))
    elif numero == 12:
        _preguntas(lienzo, 'Tinkuy 2026 • del llamado al balance',
            'Revisa el año, el verbo y la unidad de cada cifra.',
            ('Agosto', 'Se invita a presentar proyectos.'),
            ('Noviembre', 'Se informan 330 proyectos recibidos.'),
            ('Participación', 'Más de 30 000 estudiantes participaron.'))
    elif numero == 13:
        _preguntas(lienzo, 'Registro de aves del 10 de octubre de 2026',
            'SERNANP • Bosque de Protección Alto Mayo.',
            ('Cobertura', 'Nueve puntos del Bosque de Protección Alto Mayo.'),
            ('Resultado', '229 especies registradas durante la jornada.'),
            ('Alcance', 'El dato se refiere a un área y un día.'))
    elif numero == 14:
        _preguntas(lienzo, 'La misma fuente en dos espacios digitales',
            'Una pregunta de investigación todavía no es un resultado.',
            ('Repositorio', 'Identifica entidad y contenido.'),
            ('Foro escolar', 'Explica para qué sirve un conjunto.'),
            ('Ficha técnica', 'Conserva lugar, periodo y condiciones.'))
    elif numero == 15:
        _doble(lienzo, 'De la ficha de Chincha al informe del aula',
            'La ficha de la pieza precisa el material utilizado.',
            ('🧺', 'Canasta de Chincha', 'Está elaborada con caña.'),
            ('📄', 'Modelo del aula', 'Se propone usar cartulina.'))
    elif numero == 16:
        _secuencia(lienzo, 'Del fragmento a la interpretación',
            'Distingue la afirmación citada de tu hipótesis.',
            ('Cita', 'Palabras exactas de la fuente.'),
            ('Ubicación', 'Club Horizonte, 2026, página 6.'),
            ('Hipótesis', '¿Influyó el ruido en el uso de mesas?'))
    elif numero == 17:
        _preguntas(lienzo, 'Quién aparece en El viaje de la montaña',
            'Museo de Artes y Tradiciones Populares de la PUCP.',
            ('Obra artística', 'Les Egusquiza.'),
            ('Curaduría', 'Luisa Fernanda Lindo.'),
            ('Pieza citada', 'Retorno II en su referencia diurna.'))
    elif numero == 18:
        _preguntas(lienzo, 'Distinguir referencias del mismo autor y año',
            'El orden de la lista se conserva en las citas.',
            ('2026a', 'Acceso a la sala.'),
            ('2026b', 'Préstamos a domicilio.'),
            ('2026c', 'Visitas por distrito.'))
    elif numero == 19:
        _preguntas(lienzo, 'Tres acciones distintas con un libro digital',
            'Consultar un libro y alojar otra copia son usos distintos.',
            ('Consultar', 'Leer en la plataforma autorizada.'),
            ('Orientar', 'Compartir la referencia y el enlace público.'),
            ('Redistribuir', 'Revisar si esa forma de uso está permitida.'))
    elif numero == 20:
        _secuencia(lienzo, 'Qué permite afirmar la nota de Indecopi',
            'Indecopi • segunda instancia administrativa en 2026.',
            ('Solicitud', 'Registro de tres imágenes.'),
            ('Verificación', '¿Hay intervención creativa humana?'),
            ('Decisión', 'Tres solicitudes rechazadas.'))
    elif numero == 21:
        _doble(lienzo, 'Dos noticias de Indecopi en un documento',
            'Comprueba el lugar, la cantidad y la etapa del registro.',
            ('📚', 'Amazonas • julio', '31 escolares solicitaron el registro.'),
            ('📜', 'Madre de Dios • octubre', 'Ocho escolares recibieron certificados.'))
    elif numero == 22:
        _foros(lienzo, 'Una pauta de Ideas en Acción 2026',
            'Cada persona debe intervenir en ambos espacios.')
    elif numero == 23:
        _preguntas(lienzo, 'Cómo devolver una propuesta al hilo',
            '«Siempre que» introduce la condición del acuerdo.',
            ('Propuesta', 'Abrir el intercambio por las tardes.'),
            ('Condición', 'Solo si queda una vía escrita.'),
            ('Devolución', 'Confirmar que se conservó la condición.'))
    elif numero == 24:
        _copias(lienzo, 'Cómo reunir cambios sin perder trabajo',
            'Los dos cambios son compatibles en este ejercicio.')
    elif numero == 25:
        _estados(lienzo, 'Un estado legible en más de una forma',
            'Prueba si el texto se comprende sin ver los colores.')
    elif numero == 26:
        _preguntas(lienzo, 'Participación con conexión intermitente',
            '¿Es posible responder sin descargar el anexo?',
            ('Mensaje inicial', 'Pregunta, plazo y datos mínimos.'),
            ('Anexo', 'Ofrece información adicional.'),
            ('Respuesta', 'Admite un aporte con fundamento.'))
    elif numero == 27:
        _secuencia(lienzo, 'Tres estados de una entrega simulada',
            'Una pregunta de cierre todavía requiere una decisión.',
            ('Guardado', 'El contenido permanece en el borrador.'),
            ('Confirmación', 'Se solicita una decisión de cierre.'),
            ('Entrega', 'Se comprueba el resultado del proceso.'))
    elif numero == 28:
        _preguntas(lienzo, 'Un encargo con la referencia completa',
            '¿Qué fuente necesita el equipo para revisar los textos?',
            ('Objetivo', 'Facilitar la lectura de relatos.'),
            ('Actividad', 'Seleccionar dos textos de acceso autorizado.'),
            ('Tarea', 'Comprobar la referencia de cada texto.'))
    elif numero == 29:
        _parejas(lienzo, 'Intercambio escolar entre Perú y Ecuador',
            'Ensayo • cada delegación pregunta y responde.')
    elif numero == 30:
        _doble(lienzo, 'Dos aportes en una conversación sobre Puno',
            'Distintos sectores y momentos requieren más contexto.',
            ('📊', 'Dato técnico', 'Promedio mensual del valle.'),
            ('🌄', 'Aporte local', 'Recuerdo de mañanas frías en la ladera.'))
    elif numero == 31:
        _preguntas(lienzo, 'Una biografía digital con tiempos distintos',
            'Las fechas biográficas no determinan la edad de la pieza.',
            ('Vida', 'Alicia Maguiña vivió de 1938 a 2020.'),
            ('Duración', 'Dirigió el baile por más de treinta años.'),
            ('Confección', 'La fecha exacta del traje queda pendiente.'))
    elif numero == 32:
        _rios(lienzo, 'El encuentro de los ríos en una ficha digital',
            'Esquema de relaciones • sin escala cartográfica.')
    elif numero == 33:
        _doble(lienzo, 'Dos perspectivas sobre un patrimonio',
            'La huaca y el museo tienen fichas propias.',
            ('🌳', 'Bosque de Pómac', 'Huaca El Oro y entorno natural.'),
            ('🏛️', 'Museo Nacional de Sicán', 'Institución en Lambayeque.'))
    elif numero == 34:
        _doble(lienzo, 'Una categoría amplia y dos fichas locales',
            'Una etiqueta general conserva los nombres específicos.',
            ('🎭', 'Puno', 'Diablo Caporal en hojalata policromada.'),
            ('🎨', 'Cusco', 'Saqra en pasta policromada.'))
    elif numero == 35:
        _preguntas(lienzo, 'Una pregunta sobre el proyecto de Áncash',
            'Caniasbamba • proyecto presentado en Tinkuy 2025.',
            ('Dato presentado', 'Lana de oveja y harina de maíz.'),
            ('Procedencia', 'Proyecto escolar de Caniasbamba.'),
            ('Pregunta', '¿Qué decidieron mostrar y por qué?'))
    elif numero == 36:
        _circuito(lienzo, 'Cómo llega un aviso a una red dispersa',
            'El aviso de práctica debe volver a ambos canales.')
    elif numero == 37:
        _preguntas(lienzo, 'Afirmación concreta y respuesta pertinente',
            'Una respuesta puede aclarar solo parte del mensaje.',
            ('Mensaje', 'Asegura que cambió el plazo.'),
            ('Documento', 'Aclara solamente quién organiza.'),
            ('Estado', 'El cambio de plazo sigue sin comprobarse.'))
    elif numero == 38:
        _preguntas(lienzo, 'Corregir el dato y cuidar la conversación',
            'Busca apoyo adulto sin reenviar contenido privado.',
            ('Dato público', 'Horario autorizado del taller.'),
            ('Contenido privado', 'Conversación ajena que no debe circular.'),
            ('Mensaje nuevo', 'Corrección con fuente institucional.'))
    elif numero == 39:
        _preguntas(lienzo, 'Una pregunta de servicio antes de elegir datos',
            'Cruza el directorio y el horario con el código de sede.',
            ('Necesidad', 'Contar con una sala de lectura por la tarde.'),
            ('Directorio', 'Identifica dónde hay bibliotecas.'),
            ('Horarios', 'Permiten comprobar cuándo abren.'))
    elif numero == 40:
        _preguntas(lienzo, 'Revisión del detalle antes de compartir',
            'La pregunta pública solo requiere el total de consultas.',
            ('Conjunto', 'Doce mensajes de práctica.'),
            ('Subgrupo', 'Una categoría reúne un solo caso.'),
            ('Publicación', 'Conservar únicamente el total necesario.'))
    elif numero == 41:
        _pruebas(lienzo, 'Del cambio propuesto a la evidencia',
            'Práctica en papel • búsqueda de un aviso del club.')
    elif numero == 42:
        _atenciones(lienzo, 'Dos reportes mensuales de Pronatel en 2026',
            'Pronatel • no se conoce el dato intermedio en esta ficha.')
    else:
        raise ValueError("Ficha de comunidades desconocida")
    return lienzo.out()
