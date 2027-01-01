"""Esquemas de lectura y revisión de textos en castellano para el cuarto grado."""
from tecnologia_quinto import SVG, blanco, tinta, gris, cielo, arena, linea, menta, texto

azul, morado, verde = '#175888', '#873968', '#075e53'
tonos = [azul, morado, verde]
fondos = ['#deedff', '#ffe5ed', '#d6f6ec']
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
        d.lines(x, 163, fragmento, 181, 93, 23, tinta, True, 4)
        if i:
            d.line(x-128, 164, x-101, 164, gris, 4)
            d.dot(x-115, 164, 8, gris)


def preguntas(d, partes):
    for i, (etiqueta, valor) in enumerate(partes):
        y = 55 + i*77
        d.box(40, y-31, 641, 63, fondos[i], 12)
        d.dot(80, y, 21, tonos[i])
        texto(d, 80, y+7, i+1, 37, blanco, 22)
        d.lines(192, y, etiqueta, 165, 48, 20, tonos[i], True, 2)
        d.line(290, y-17, 290, y+17, tonos[i], 2)
        d.lines(485, y, valor, 365, 57, 23, tinta, True, 2)


def cantidades(d, n):
    datos = {
        7: (('Falta de interés', 'Falta de tiempo', 'Sin aviso oportuno'), [52.5, 25.3, 3.9], 60, ' %'),
        8: (('Cola exterior', 'Espera interior', 'Atención'), [3.9, 7.6, 10.9], 12, ' min'),
        20: (('Material fotográfico', 'Mapas', 'Partituras'), [2, 27, 21], 30, ''),
    }
    rotulos, cifras, limite, unidad = datos[n]
    for i, v in enumerate(cifras):
        y = 63 + i*69
        d.lines(140, y, rotulos[i], 198, 52, 21, tinta, True, 2)
        d.box(258, y-16, 300, 32, fondos[i], 5)
        d.box(258, y-16, 300*v/limite, 32, tonos[i], 5)
        texto(d, 616, y+9, str(v).replace('.', ',')+unidad, 108, tonos[i], 22)
    d.line(258, 33, 258, 222, tinta, 2)
    for j in range(4):
        x = 258+100*j
        d.line(x, 219, x, 225, gris, 2)
        texto(d, x, 244, j*limite//3, 62, gris, 18)


def envio(d):
    for i, nombre in enumerate(('Río', 'Valle', 'Cerro')):
        x = 150+i*210
        d.box(x-84, 26, 168, 48, tonos[i], 9)
        texto(d, x, 58, nombre, 135, blanco, 25)
        d.arrow(x, 80, x, 103, tonos[i], 4)
        d.box(x-85, 110, 170, 57, fondos[i], 12)
        for j in range(5):
            d.line(x-68+6*j, 122, x-68+6*j, 152, tonos[i], 4)
        texto(d, x+19, 145, '1 muestra', 110, tinta, 21)
    d.box(65, 185, 590, 49, papel, 12)
    texto(d, 360, 218, 'Un solo catálogo para los tres talleres', 565, ocre, 24)


def comparar(d, n):
    if n == 16:
        for i, (tipo, cantidad) in enumerate((('Consultas', 35), ('Préstamos', 27))):
            x = 138 + i*148
            y = 193 - 4*cantidad
            d.box(x-44, y, 88, 193-y, tonos[i], 5)
            texto(d, x, y-9, cantidad, 110, tonos[i], 22)
            texto(d, x, 224, tipo, 140, tinta, 21)
        d.line(51, 194, 375, 194, tinta, 2)
        d.box(388, 49, 273, 170, menta, 18)
        texto(d, 525, 92, 'Diferencia', 225, verde, 24)
        texto(d, 525, 146, '35 − 27 = 8', 226, tinta, 32)
        texto(d, 525, 187, 'operaciones', 208, verde, 23)
    elif n == 52:
        for i, (rotulo, aciertos) in enumerate((('Servicios', 1), ('Fechas de préstamo y devolución', 3))):
            x = 194 + i*333
            d.box(x-152, 26, 304, 210, fondos[i], 15)
            d.lines(x, 72, rotulo, 281, 61, 23, tonos[i], True, 2)
            for j in range(4):
                d.dot(x+(j-1.5)*62, 137, 24, tonos[i] if j < aciertos else blanco)
                if j < aciertos:
                    u = x+(j-1.5)*62
                    d.line(u-11, 136, u-3, 144, blanco, 4)
                    d.line(u-3, 144, u+10, 129, blanco, 4)
            texto(d, x, 204, f'{aciertos} de 4 lectores', 257, tinta, 25)
    else:
        for i, (nombre, minutos, x) in enumerate([('Leer', 15, 57), ('Conversar', 10, 357), ('Dudas', 5, 557)]):
            d.box(x, 88, 20*minutos-3, 75, tonos[i], 5)
            texto(d, x+10*minutos, 134, f'{minutos} min', 20*minutos-14, blanco, 24)
            texto(d, x+10*minutos, 194, nombre, 20*minutos-3, tonos[i], 22)
        texto(d, 353, 58, 'Propuesta para revisar entre los grupos', 565, tinta, 24)


def menu(d, n):
    d.box(55, 21, 611, 221, '#edf2f8', 15)
    d.box(55, 21, 611, 39, azul, 10)
    for j in range(3):
        d.dot(84+j*24, 41, 6, blanco)
    texto(d, 355, 48, 'Pantalla de práctica', 389, blanco, 21)
    if n == 37:
        for i, rotulo in enumerate(('Índice', 'Materiales', 'Mapas', 'Mapa de Puno')):
            y = 86+i*41
            x = 101+i*83
            if i:
                d.line(x-51, y-24, x-51, y, gris, 3)
                d.arrow(x-51, y, x-11, y, gris, 3)
            d.box(x, y-17, 244, 34, tonos[i%3], 5)
            texto(d, x+122, y+7, rotulo, 225, blanco, 21)
    else:
        texto(d, 354, 91, 'Título breve', 318, azul, 24)
        d.box(95, 106, 531, 50, blanco, 5, morado, 2)
        texto(d, 360, 139, 'El pequeño bote de mi viejo puerto', 506, tinta, 23)
        texto(d, 360, 184, 'Siete palabras. Usa entre dos y cinco.', 550, morado, 22)
        texto(d, 360, 217, 'Ejemplo válido · El bote del puerto', 555, verde, 22)


def apoyo10(codigo):
    numero = int(codigo)
    titulo, partes, modo = esquemas[numero]
    d = SVG((numero+3) % 5)
    d.box(18, 12, 684, 239, blanco, 18)
    formatos = {'carta': carta, 'dialogo': dialogo, 'revision': revision, 'fuentes': fuentes,
                'ruta': ruta, 'doble': contraste, 'enlace': enlace, 'mapa': contraste,
                'prueba': preguntas, 'ficha': preguntas}
    if numero in (7, 8, 20):
        cantidades(d, numero)
    elif numero == 19:
        envio(d)
    elif numero in (16, 52, 53):
        comparar(d, numero)
    elif numero in (37, 38):
        menu(d, numero)
    else:
        formatos[modo](d, partes)
    d.box(25, 263, 670, 62, blanco, 18)
    d.lines(360, 294, titulo, 636, 58, 25, tinta, True, 2)
    return d.out()

esquemas = {1: ('De una duda a un documento localizable',
     [['Objeto', 'Horario semanal de la sala'], ['Alcance', 'Sede central, abril'], ['Formato', 'Una copia en papel']],
     'carta'),
 2: ('La fecha cambia solo si se acepta',
     [['Acuerdo', 'Miércoles con dibujo'], ['Pedido', 'Plazo hasta el viernes'], ['Si se deniega', 'Mantener el miércoles']],
     'ruta'),
 3: ('Dos funciones en un mismo envío',
     [['Acción', 'Adjuntamos fotografías.'], ['Descripción', 'Las fotos adjuntas'], ['Pendiente', 'Plano para el viernes']],
     'revision'),
 4: ('Conversar tiene un alcance preciso',
     [['Club', '¿Les interesaría participar?'], ['Asociación', '¿Qué nos proponen tratar?'], ['Límite', 'Sin grabación ni difusión']],
     'dialogo'),
 5: ('Dos registros conservan el hecho',
     [['Familias', 'Se suspende el martes 6.'], ['Compañeros', 'El 7 y el 8 seguimos.'], ['Por anunciar', 'Fecha de reposición']],
     'doble'),
 6: ('Del acuerdo a la nota pública',
     [['Intercambio', 'Dos cuadernos por una mención'],
      ['Prueba', 'Una hoja de cada cuaderno'],
      ['Apertura', 'Publicidad. La tienda entregó dos cuadernos.']],
     'fuentes'),
 7: ('Danza en el Perú, tres razones de inasistencia en 2024',
     [['Interés', 'Falta de interés, 52,5 %'], ['Tiempo', 'Falta de tiempo, 25,3 %'], ['Información', 'Falta de aviso oportuno, 3,9 %']],
     'barras'),
 8: ('Tiempos percibidos por etapa en la encuesta de la PCM',
     [['Antes de entrar', '3,9 minutos de cola'], ['Dentro del local', '7,6 minutos de espera'], ['En el módulo', '10,9 minutos de atención']],
     'tramos'),
 9: ('Una entrada en dos fuentes',
     [['Plano', 'La rampa está señalada.'], ['Visita', 'El sábado había cajas.'], ['Verificación', '¿Está libre hoy todo el recorrido?']],
     'fuentes'),
 10: ('Una valoración y un obstáculo distinto',
      [['Comentario', 'La entrada parecía cara.'], ['Motivo', 'El horario impidió asistir.'], ['Registro', 'Priorizar lo que la persona señaló.']],
      'dialogo'),
 11: ('Del coche antiguo a la estación eléctrica',
      [['Fotografía', 'Coche 121 de tracción animal'], ['1903', 'Entrega del local'], ['1904', 'Inauguración de la estación']],
      'ruta'),
 12: ('Noviembre de 2026, dos situaciones recogidas por el Senamhi',
      [['Costa norte', 'Exceso de lluvia'],
       ['Sierra central oriental', 'Déficit en algunos sectores'],
       ['Titular', 'Contrastes entre zonas del Perú']],
      'mapa'),
 13: ('Qué hacemos y para quién',
      [['Equipo', 'Revisamos los títulos'],
       ['Mismo actor', 'A fin de corregir errores'],
       ['Otro actor', 'A fin de que las familias los identifiquen']],
      'enlace'),
 14: ('El patio y su alternativa',
      [['Regla', 'Patio cubierto'], ['Excepción', 'El personal lo cierra'], ['Destino', 'Aula 4 si hay cierre']],
      'prueba'),
 15: ('Un tema y una señal de tiempo',
      [['Asunto', 'En cuanto al reparto'], ['Momento', 'En cuanto llegue el vehículo'], ['Comprobación', 'Respecto de / tan pronto como']],
      'doble'),
 16: ('Una hipótesis ante los registros de mapas',
      [['Previsión', 'Mismo número de operaciones'], ['Reporte', '35 consultas y 27 préstamos'], ['Lectura', '8 consultas más que préstamos']],
      'revision'),
 17: ('Preparar un solo turno de la muestra',
      [['Antes', 'Bolsas desechables'], ['En su lugar', 'Cajas que se devuelven'], ['Se mantiene', 'La etiqueta de papel']],
      'doble'),
 18: ('De la palabra nueva al caso conocido',
      [['Término', 'Mediateca escolar'], ['Aclaración', 'Lugar para consultar audio y video'], ['Ejemplo', 'Entrevistas a artesanas']],
      'enlace'),
 19: ('Tres talleres y un catálogo común',
      [['Talleres', 'Río, Valle y Cerro'], ['Sendas muestras', 'Una para cada taller'], ['Catálogo', 'Uno para los tres']],
      'reparto'),
 20: ('Préstamos efectivos en San Borja, tercer trimestre de 2026',
      [['Material fotográfico', '2 préstamos'], ['Mapas', '27 préstamos'], ['Partituras', '21 préstamos']],
      'parejas'),
 21: ('De la oración simple al recorrido',
      [['Acción', 'Pasamos por la galería.'], ['Recorrido', 'La galería por la que pasamos'], ['Actividad', 'La sala en la que dibujamos']],
      'enlace'),
 22: ('Dos pronombres y dos funciones',
      [['Destinatarias', 'Les enviamos el plano.'], ['Objeto', 'El plano se recupera con «lo».'], ['Respuesta', 'Se lo enviamos.']],
      'enlace'),
 23: ('El nombre permite reconocer el acuerdo',
      [['Borrador', 'Eso se aprobó.'], ['Decisión', 'Uso del patio los sábados'], ['Propuesta', 'Más vacantes, aún en debate']],
      'revision'),
 24: ('Dos maneras de retomar un aplazamiento',
      [['Hecho', 'Se aplazó el cierre tres días.'],
       ['Enlace', 'Lo cual permitió otra revisión'],
       ['En dos oraciones', 'Este aplazamiento dio más tiempo.']],
      'revision'),
 25: ('Tres lecturas de un taller',
      [['Pregunta', '¿Con qué hilo?'], ['Referencia', 'El hilo con que trabajaron'], ['Consecuencia', 'Ya llegó, conque empecemos.']],
      'prueba'),
 26: ('Dos resultados de un ensayo',
      [['Negación', 'La mesa B tampoco recibió preguntas.'], ['Cantidad', 'Quedó tan poco tiempo.'], ['Efecto', 'Cierre de una frase']],
      'doble'),
 27: ('Un humedal en dos frases',
      [['Lugar', 'El entorno del bofedal'], ['Tema', 'En torno a su cuidado'], ['Posición', 'Dibujos alrededor del mapa']],
      'revision'),
 28: ('El destino pasa de incógnita a referencia',
      [['Pregunta', '¿Adónde iremos?'], ['Encargo', 'Pregunta a dónde iremos.'], ['Lugar', 'La sala adonde iremos']],
      'ruta'),
 29: ('Dos notas para una consulta',
      [['Inventario', 'Los atlas se hallan en C.'], ['Deseo', 'Espero que haya ejemplares.'], ['Comprobación', 'Preguntemos en el módulo.']],
      'dialogo'),
 30: ('Una indicación junto al jardín',
      [['Acción', 'Vaya hasta el panel.'], ['Barrera', 'La valla es blanca.'], ['Fruto', 'La uva es una baya.']],
      'ficha'),
 31: ('Una respuesta conduce a la siguiente pregunta',
      [['Apunte', 'Averiguar el criterio'], ['Respuesta', 'Comparamos con la colección.'], ['Nueva pregunta', '¿Podría dar un ejemplo?']],
      'dialogo'),
 32: ('Preguntar a María o por María',
      [['A María', 'María, ¿comentas el final?'], ['Sobre María', '¿María comenta el final?'], ['Pista', '¿Quién debe responder?']],
      'doble'),
 33: ('Dos pausas para un contraste',
      [['Dentro', 'Entendió el título, pero no la escala.'],
       ['Entre frases', 'En cambio, Sol entendió ambos.'],
       ['Revisión', 'Nombra los dos elementos.']],
      'revision'),
 34: ('Una postal y dos momentos documentados',
      [['Encabezado', 'Tacna, 5 de octubre de 2026'], ['Recepción', 'Moquegua, 9 de octubre'], ['Envío', 'Fecha sin confirmar']],
      'carta'),
 35: ('Una presentación que evita adivinar',
      [['Nombre', 'Biblioteca Nacional del Perú'], ['Sigla', 'BNP'], ['Mención posterior', 'La BNP informó sobre sus servicios.']],
      'ficha'),
 36: ('Separar el registro de la interpretación',
      [['Fuente', 'Volví a preguntar.'], ['Paráfrasis', 'Pidió orientación otra vez.'], ['Sin respaldo', 'Nadie quiso orientarla.']],
      'revision'),
 37: ('Una ruta probada y una falla aparte',
      [['Acceso', 'Índice'], ['Recorrido', 'Materiales y luego Mapas'], ['Destino', 'Mapa de Puno']],
      'menu'),
 38: ('Un mensaje útil junto al título',
      [['Entrada', 'Siete palabras'], ['Regla', 'De dos a cinco'], ['Ejemplo', 'El bote del puerto']],
      'pantalla'),
 39: ('Lo autorizado y lo que aún debe consultarse',
      [['Uso citado', 'Muestra de aula'], ['Nuevo uso', 'Boletín público'], ['Alternativa', 'Dibujo de materiales']],
      'dialogo'),
 40: ('Un producto, dos etapas',
      [['Grano', 'Café Villa Rica'], ['Proceso', 'Tostado en Huancayo'], ['Revisión', 'A cada lugar le corresponde una etapa.']],
      'ficha'),
 41: ('El alcance de un aviso de recepción',
      [['Cartón limpio', 'Figura en la lista.'], ['Ventana y cinta', 'No se reciben aquí.'], ['Cartel', 'Indica el componente admitido.']],
      'revision'),
 42: ('Del taller al equipo y de vuelta',
      [['Identificación', 'Chullo T4 del taller'], ['Uso', 'Exhibición del miércoles'], ['Devolución', 'Jueves a las diez en la mesa']],
      'carta'),
 43: ('Un cambio en la manera de leer',
      [['Antes', 'Omitía los mapas.'], ['Giro', 'Confundí los dos puertos.'], ['Ahora', 'Compruebo la ruta en el mapa.']],
      'ruta'),
 44: ('El caso de San Pedro de Casta en tres ideas',
      [['Fuente', 'Historieta del MINAM'], ['Práctica', 'Recuperación de amunas'], ['Propósito', 'Favorecer la infiltración del agua']],
      'enlace'),
 45: ('Lo visible y la pregunta histórica',
      [['Imagen', 'Rieles junto al puente Balta'], ['Libro', 'Estación del parque en 1904'], ['Por verificar', '¿Hay una ruta común documentada?']],
      'fuentes'),
 46: ('Un rasgo del personaje a través de una escena',
      [['Observación', 'Alba separa dos fotografías.'], ['Voz', 'Prefiero dejar un espacio.'], ['Lectura', 'La fecha sigue pendiente.']],
      'dialogo'),
 47: ('Dos planos de una ficha de observación',
      [['Visible', 'Pico curvo y dos colores'], ['Fuente', 'El pico ayuda a abrir frutos.'], ['Pregunta', '¿Con qué frecuencia lo hace?']],
      'ficha'),
 48: ('Una invitación en la cubierta trasera',
      [['Entrada', '¿Qué guarda una llave?'], ['Contenido', 'Tres testimonios de ficción'], ['Público', 'Quienes empiezan secundaria']],
      'carta'),
 49: ('Una entrada para consultar al leer',
      [['Término', 'Segregación en la fuente'], ['Explicación', 'Separar donde se produce el residuo'], ['Escena', 'Recortes de papel en el aula']],
      'ficha'),
 50: ('Tres niveles de una noticia',
      [['Título', 'El tema y la sede'], ['Bajada', '5264 usuarios y un trimestre'], ['Entrada', 'Qué registra la fuente']],
      'carta'),
 51: ('Del lugar a las voces de un puente',
      [['Descripción', 'Imaginar el lugar'], ['Recuerdo', 'Seguir a una viajera'], ['Diálogo', 'Oír a quienes lo cruzan']],
      'ruta'),
 52: ('Lectores que ubicaron la fecha al primer intento',
      [['Título general', '1 de 4 lectores'], ['Título preciso', '3 de otros 4 lectores'], ['Decisión', 'Repetir la prueba']],
      'prueba'),
 53: ('Un ensayo de treinta minutos aún por discutir',
      [['Carta A', 'Más tiempo de lectura silenciosa'],
       ['Carta B', 'Conversar tras cada página'],
       ['Propuesta', '15 para leer, 10 para hablar y 5 para dudas']],
      'fuentes'),
 54: ('Una guía que permite respuestas distintas',
      [['Texto', 'Rita deja el libro en una silla.'],
       ['Consigna', 'Explica tu idea con una acción.'],
       ['Revisión', 'Evita imponer un parentesco.']],
      'ruta')}
