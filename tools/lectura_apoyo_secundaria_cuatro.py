"""Esquemas de lectura en castellano para cuarto de secundaria."""
from figures import SVG as Lienzo, blue as azul, mint as verde, violet as morado, white as blanco, ink as tinta
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo, _comparar as comparar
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


def mate(hoja):
    titulo(hoja, 'Un recorrido por las escenas del mate')
    for x, y, texto, color in [(72, 72, 'Bolsa de granos', azul), (438, 72, 'Brotes', verde), (438, 175, 'Cosecha', morado), (72, 175, 'Olla', azul)]:
        hoja.box(x, y, 209, 47, color, 12)
        hoja.text(x + 104, y + 31, texto, 22, blanco, w=197)
    hoja.arrow(292, 95, 426, 95, azul, 4)
    hoja.arrow(542, 127, 542, 166, verde, 4)
    hoja.arrow(426, 198, 292, 198, morado, 4)
    hoja.arrow(459, 169, 263, 125, tinta, 3)
    hoja.text(158, 153, 'Parte reservada', 18, tinta, w=160)
    hoja.cap('Una parte de la cosecha vuelve a la bolsa')


def espera(hoja):
    titulo(hoja, 'La radio, la banda y el recado')
    for y, inicio, final, color in [(76, 'La radio', 'a la banda', azul), (166, 'La banda', 'a la radio', morado)]:
        hoja.box(57, y, 608, 63, '#eef5fa', 10)
        hoja.text(149, y + 39, inicio, 23, color)
        hoja.arrow(235, y + 39, 451, y + 39, color, 4)
        hoja.text(335, y + 28, 'espera', 20, tinta)
        hoja.text(549, y + 39, final, 23, color)
    hoja.cap('El mensaje intercambia quién espera y a quién')


def aviso(hoja):
    titulo(hoja, 'Dos vistas de la puerta de vidrio')
    for x, lado in [(73, 'Desde el pasillo'), (397, 'Desde la sala')]:
        hoja.text(x + 124, 83, lado, 22, tinta)
        hoja.box(x, 93, 248, 144, '#bed6e4', 8)
        hoja.box(x + 8, 101, 232, 136, '#e7f2f9', 3)
        hoja.box(x + 30, 118, 178, 96, blanco, 4)
        hoja.dot(x + 118, 118, 6, morado)
        hoja.dot(x + 222, 193, 8, tinta)
    hoja.lines(516, 169, 'La entrada se trasladó al patio', w=168, h=88, sz=21, n=3)
    hoja.cap('La visitante solo ve el reverso de la hoja')


def dos_grupos(hoja):
    titulo(hoja, 'Uso de presupuesto siempre o casi siempre')
    for i, (periodo, a, b) in enumerate([('2024', 53.7, 62), ('2025 · julio', 59.5, 57.1)]):
        y = 66 + i * 89
        hoja.text(106, y + 40, periodo, 21, tinta, w=140)
        for j, (grupo, num, color) in enumerate([('Hombres', a, azul), ('Mujeres', b, verde)]):
            linea_y = y + j * 35
            hoja.text(273, linea_y + 21, grupo, 19, color, align='end')
            hoja.box(290, linea_y, 281, 28, '#edf1f5', 5)
            hoja.box(290, linea_y, 2.81 * num, 28, color, 5)
            hoja.text(623, linea_y + 22, f'{num:.1f} %'.replace('.', ','), 21, color)
    hoja.cap('Reporte de inclusión financiera · gráfico 22')


def lectura_apoyo_cuatro(clave):
    n = int(clave)
    hoja = Lienzo((n - 1) % 5)
    hoja.box(19, 12, 682, 235, blanco, 18)
    if n == 1:
        tramos(hoja, 'Cajamarca · el destino de 50 empanadas', [('Vendidas', 33), ('Devueltas', 17)], 'Dos salidas explican por qué la bandeja quedó vacía')
    elif n == 2:
        linea(hoja, 'Tres momentos en el terminal', [('Vendedora', 'Ve subir al muchacho'), ('Encargado', 'El joven recoge su chalina y baja'), ('Conductor', 'Regresa sin pasajeros')], 'Subir al carro y hacer el viaje son hechos distintos')
    elif n == 3:
        matriz(hoja, 'Dos relatos de una espera', ['Abuela', 'Comisión'], [('Duración', ['Dos horas', 'Dos horas']), ('Palabra clave', ['Apenas', 'Completas']), ('Propósito', ['Tranquilizar', 'Prevenir'])], 'La valoración cambia con el destinatario')
    elif n == 4:
        mate(hoja)
    elif n == 5:
        espera(hoja)
    elif n == 6:
        aviso(hoja)
    elif n == 7:
        linea(hoja, 'El hilo que une dos generaciones', [('Mi infancia', 'Mamá dobla el delantal'), ('Ayer', 'Encuentro el hilo guardado'), ('Hoy', 'Repito el gesto con mi hija')], 'Tres dobleces al inicio y tres al final')
    elif n == 8:
        fichas(hoja, 'La tertulia · dos registros distintos', [('Pregunta oral', '8 de 12', 'Asistentes'), ('Por escrito', '4 finales', 'Desenlaces'), ('En el muelle', '1 reencuentro', 'Entre 4 finales')], 'Las propuestas escritas no son votos por un lugar')
    elif n == 9:
        tarjetas(hoja, 'Paco Yunque · el sonido de dos espacios', [('👥', 'Patio', 'Se superponen las voces'), ('🏠', 'En familia', 'Se habla por turnos'), ('👂', 'Contraste', 'Cuesta distinguir palabras')], 'La forma de narrar reproduce la experiencia de oír')
    elif n == 10:
        linea(hoja, 'La conversación que cambió de tema', [('Inicio', 'La vida de los peces'), ('En voz alta', 'El dinero de las familias'), ('En silencio', 'Paco sigue pensando en peces')], 'El narrador permite conocer dos líneas de atención')
    elif n == 11:
        linea(hoja, 'Pisco · las pistas del convite', [('Casa', 'La familia oye ruido'), ('Puerta', 'Los niños miran la calle'), ('Calle', 'Pasan los artistas')], 'El recorrido anuncia la función')
    elif n == 12:
        tarjetas(hoja, 'Una mirada sobre el agua', [('🌊', 'Superficie', 'El agua se mueve'), ('🐕', 'Reflejos', 'El niño y sus perros'), ('👁️', 'Impresión', 'Los ojos parecen multiplicarse')], 'La imagen literaria intensifica la experiencia')
    elif n == 13:
        fichas(hoja, 'Marcela · palabras alrededor de la moneda', [('Recuento', 'Cantidad', 'Cuánto recibe'), ('Metal', 'Ley', 'Calidad'), ('Después', 'Vuelto', 'Pedido pendiente')], 'El contexto de la moneda aclara el término')
    elif n == 14:
        matriz(hoja, 'Aves sin nido · documentos en tensión', ['Circular', 'Recibos'], [('Contenido', ['Equidad', 'Cobro forzoso']), ('Tiempo', ['Nueva gestión', 'Huellas previas'])], 'La cercanía en el relato invita a comparar')
    elif n == 15:
        linea(hoja, 'El alacrán · ida y vuelta de una prenda', [('Empeño', 'Garantía de un préstamo'), ('A los seis meses', 'Recuperación del objeto'), ('Devolución', 'Regreso a su dueño')], 'El sentido de prenda se reconoce por las acciones')
    elif n == 16:
        fichas(hoja, 'Una conversación enmarca otra historia', [('Marco', 'Quien escucha', 'Elige un relato'), ('Relato', 'Una diosa', 'Palacio de hielo'), ('Aclaración', 'La emperatriz', 'Responde la voz')], 'La pregunta interrumpe brevemente la narración')
    elif n == 17:
        matriz(hoja, 'La casa de Pisco · antes y ahora', ['Antes', 'Ahora'], [('La vid', ['Subía', 'Ya no sube']), ('El panadero', ['Se detenía', 'Ya no se detiene']), ('El hogar', ['Vida familiar', 'Abandono'])], 'Las ausencias se perciben a través de las rutinas')
    elif n == 18:
        tarjetas(hoja, 'Una voz de vendedor dentro del poema', [('📣', 'Oferta', 'Lenguaje comercial'), ('📚', 'Patrimonio', 'Memoria del país'), ('💭', 'Lectura', 'La exageración abre la crítica')], 'El poema pone en duda qué puede venderse')
    elif n == 19:
        matriz(hoja, 'Garcilaso · dos ciudades de referencia', ['Toledo', 'Roma'], [('Aspecto', ['Emplazamiento', 'Función política']), ('Relación', ['Diferencia', 'Semejanza']), ('Indicio', ['Río que ciñe', 'Centro imperial'])], 'Dos criterios para pensar el Cusco')
    elif n == 20:
        linea(hoja, 'Cómo viaja la noticia de un racimo', [('Acosta', 'Una noticia sobre plátanos'), ('Garcilaso', 'Recoge el recuento de 300'), ('Lector', 'Distingue un caso y un promedio')], 'Un caso llamativo no define la producción típica')
    elif n == 21:
        matriz(hoja, 'Participación · dos géneros', ['Ensayo', 'Política pública'], [('Observa', ['Tribuna y juego', 'Barreras']), ('Finalidad', ['Cuestionar', 'Proponer acción'])], 'Se comparan miradas, no se establece una causa')
    elif n == 22:
        matriz(hoja, 'Dos luces y dos estados de ánimo', ['Vallejo', 'Valdelomar'], [('Luz', ['Sol flavo', 'Luz rubia']), ('Sabor', ['Dulce', 'De miel']), ('Afecto', ['Incomodidad', 'Melancolía'])], 'El contexto amplía lo que sugiere el color')
    elif n == 23:
        tarjetas(hoja, 'Una lectura que coincide y discrepa', [('📢', 'Convocatoria', 'Fundar centros de instrucción'), ('📖', 'Acuerdo', 'Defender la educación'), ('💬', 'Objeción', 'Cuestionar un carácter impuesto')], 'La lectora razona por separado cada afirmación')
    elif n == 24:
        fichas(hoja, 'La carta que abre un libro', [('En los versos', 'Una amiga', 'Destinataria'), ('En el libro', 'Muchos lectores', 'Público de la obra')], 'La publicación permite leer una conversación íntima')
    elif n == 25:
        linea(hoja, 'Mariátegui · dos envíos y una edición', [('24 ene. 1920', 'Carta desde Roma'), ('29 ago. 1920', 'Postal desde Venecia'), ('2024', 'Selección de correspondencia')], 'La fecha escrita no indica cuándo llegó la carta')
    elif n == 26:
        linea(hoja, 'Tres tiempos de una travesía', [('Suceso', 'El viaje narrado'), ('Representación', 'Dibujo de Guaman Poma'), ('Lectura actual', 'Preguntas de la bitácora')], 'Quien representa un hecho pudo conocerlo después')
    elif n == 27:
        fichas(hoja, 'Pachacamac · del hallazgo a la hipótesis', [('Objeto', 'Dos botellas', 'Descripción'), ('Hallazgo', 'Pirámide con Rampa 3', 'Contexto'), ('Lectura', 'Dualidad', 'Interpretación')], 'El verbo representarían conserva el matiz')
    elif n == 28:
        tarjetas(hoja, 'Una talla y varias maneras de contar', [('🏺', 'Una pieza', 'El objeto registrado'), ('📷', 'Dos vistas', 'Ángulos de la pieza'), ('🔎', 'Tres secciones', 'Zonas de la misma talla')], 'Cada recuento responde a una pregunta diferente')
    elif n == 29:
        linea(hoja, 'Un traje en tres momentos', [('Confección', 'Taller de Pelayo García Ramos'), ('Obsequio', 'Agripina Castro'), ('Interpretación', 'Alicia Maguiña')], 'El verbo de la ficha atribuye cada función')
    elif n == 30:
        matriz(hoja, 'Catálogo · las dos vistas del tocado', ['Frente', 'Reverso'], [('Material', ['Plumas', 'Hilos de algodón']), ('Función', ['Diseño visible', 'Soporte'])], 'El adorno lateral cuenta con una entrada distinta')
    elif n == 31:
        tarjetas(hoja, 'Paucartambo · de la máscara a la escena', [('🎨', 'Objeto', 'Pasta de varios colores'), ('🎭', 'Personaje', 'Combina rasgos humanos y animales'), ('💬', 'Intérprete', 'Su voz requiere otra fuente')], 'El personaje se interpreta en un contexto festivo')
    elif n == 32:
        matriz(hoja, 'Aguaje · cambiar de campo especializado', ['Catálogo', 'Guía agraria'], [('Objeto', ['Traje', 'Aceite']), ('Fibra', ['Vegetal', 'Dietaria']), ('Lectura', ['Confección', 'Composición'])], 'El encabezado identifica el producto analizado')
    elif n == 33:
        linea(hoja, 'Lluvia · el corte de la planilla escolar', [('Martes 7 h', '6 mm para cerrar el lunes'), ('Martes 19 h', '4 mm para el martes'), ('Miércoles 7 h', '3 mm para cerrar el martes')], 'El cálculo del martes reúne 4 mm y 3 mm')
    elif n == 34:
        matriz(hoja, 'Una feria en Áncash · dos escalas', ['Pronóstico', 'Pregunta local'], [('Lugar', ['Zona regional', 'Plaza']), ('Periodo', ['Tres meses', 'Dos horas']), ('Variable', ['Acumulado', 'Lluvia puntual'])], 'Una tendencia regional admite días diferentes')
    elif n == 35:
        barras(hoja, 'Noviembre de 2026 · anomalía de la mínima', [('Reque', 9), ('Trujillo', 8.2)], 'Diferencia positiva respecto de cada referencia', ' °C', 10)
    elif n == 36:
        tarjetas(hoja, 'Taricaya · tres fuentes de significado', [('📷', 'En la imagen', 'Cercanía de las mariposas'), ('📝', 'En la leyenda', 'La cocha Yarana'), ('💭', 'En el cuento', 'Una tristeza imaginada')], '¿De dónde sale cada afirmación?')
    elif n == 37:
        titulo(hoja, 'Paracas · prueba de una indicación ambigua')
        hoja.box(60, 68, 600, 166, '#e4f3ff', 12)
        hoja.box(60, 68, 600, 87, '#ffefc4', 8)
        hoja.text(360, 106, 'Desierto', 23, tinta)
        hoja.text(360, 213, 'Mar', 23, azul)
        for x, nombre in [(192, 'A'), (528, 'B')]:
            hoja.dot(x, 155, 23, morado)
            hoja.text(x, 163, nombre, 23, blanco)
        hoja.cap('Croquis ficticio · ambos puntos tocan la costa')
    elif n == 38:
        tarjetas(hoja, 'Las lomas El Mirador · cambia el grupo', [('👥', 'Dos voces', 'Giannina y Jorman'), ('🏘️', 'El distrito', 'Las familias de la zona'), ('📖', 'Invitación', 'Quien lee puede sumarse')], 'El posesivo expresa una responsabilidad común')
    elif n == 39:
        comparar(hoja, 'Cultivos de alimentos y polinización', [('Referencia', 4, '4 de cada 4'), ('Dependencia', 3, '3 de cada 4')], 4, 'El matiz clave es la dependencia en cierta medida')
    elif n == 40:
        matriz(hoja, 'Eureka 2026 · dos rutas de análisis', ['A', 'B'], [('Indagación', ['Experimental', 'Descriptiva']), ('Revisar', ['Hipótesis', 'Pregunta guía']), ('Conclusión', ['Resultados', 'Respuesta'])], 'Las dos rutas piden contrastar con fuentes científicas')
    elif n == 41:
        barras(hoja, 'San Borja · tercer trimestre de 2026', [('Usuarios', 5264), ('Visitas', 19784), ('Consultas', 14109), ('Préstamos', 11699)], 'Biblioteca Nacional del Perú · cuatro recuentos')
    elif n == 42:
        barras(hoja, 'Impresión en braille · 114 solicitudes', [('Académica', 76), ('Entretenimiento', 34), ('Laboral', 4)], 'Finalidad declarada · segundo trimestre de 2026', '', 114)
    elif n == 43:
        barras(hoja, 'Atención · tiempos promedio percibidos', [('Antes de entrar', 3.9), ('Hasta el turno', 7.6), ('En ventanilla', 10.9)], 'La atención en ventanilla sigue a la espera', ' min')
    elif n == 44:
        barras(hoja, 'INEI · comprensión de publicaciones digitales', [('Sí', 594), ('Regular', 353), ('No', 28)], 'La pregunta la respondieron 975 personas', '', 975)
    elif n == 45:
        fichas(hoja, 'Solicitudes de información · Perú 2025', [('Atendidas', '404 686', 'Con atención'), ('En trámite', '2641', 'Proceso abierto'), ('No atendidas', '3631', 'Sin respuesta')], 'Total registrado por las entidades · 410 958')
    elif n == 46:
        barras(hoja, 'Distritos con algún punto de atención', [('Dic. 2019', 85), ('Dic. 2024', 94)], 'La cobertura se mide por distrito', ' %', 100)
    elif n == 47:
        dos_grupos(hoja)
    elif n == 48:
        matriz(hoja, 'Catálogo · leer el aviso sin color', ['Antes', 'Después'], [('Lugar', ['Encabezado', 'Junto al campo']), ('Referencia', ['Lo indicado', 'Código del libro']), ('Condición', ['Sin precisar', 'Cuatro cifras'])], 'La corrección se entiende al leerla en voz alta')
    elif n == 49:
        matriz(hoja, 'Huancayo · dos maneras de devolver', ['Compra', 'Alquiler'], [('Propiedad', ['Cliente', 'Taller']), ('Retorno', ['Voluntario', 'Obligatorio']), ('Plazo', ['Sin día fijo', 'El lunes'])], 'El verbo se interpreta dentro del acuerdo')
    elif n == 50:
        fichas(hoja, 'Consumo de agua · de enero a junio de 2026', [('Suma', '4335 m³', 'Seis registros'), ('Dividir entre 6', '722,5 m³', 'Media observada'), ('Dividir entre 12', '361,25 m³', 'Cifra impresa')], 'La hoja deja en blanco los seis meses posteriores')
    elif n == 51:
        fichas(hoja, 'El programa local de recuperación', [('Caja de cartón', 'Admitida', 'Limpia y separada'), ('Tapa', 'Excluida', 'Otro material')], 'La palabra empaque abarca ambas partes')
    elif n == 52:
        matriz(hoja, 'Origen y transformación en las etiquetas', ['Ingrediente', 'Producto final'], [('Cacao', ['Cacao con origen', 'Chocolate']), ('Café', ['Grano con origen', 'Café tostado'])], 'La procedencia del ingrediente tiene alcance propio')
    elif n == 53:
        linea(hoja, 'La publicación de viajes y el acuerdo', [('Agencia', 'Cubre el traslado'), ('Autora', 'Invita a reservar'), ('Público', 'Necesita conocer el acuerdo')], 'La experiencia personal puede acompañar una promoción')
    elif n == 54:
        tarjetas(hoja, 'Cómo contar el logro de una feria', [('📄', 'Finalidad', 'Explicar el proyecto'), ('🏠', 'Maqueta', 'Una vista autorizada del trabajo'), ('🔍', 'Revisión', 'Cuidar los datos personales')], 'La leyenda y la imagen se revisan juntas')
    elif n == 55:
        fichas(hoja, 'Un reporte de atención en Cusco', [('Testimonio', 'Trato recibido', 'Familia'), ('Interpretación', 'Forma de hablar', 'Según el relato'), ('Sanción', 'Por verificar', 'Otra fuente')], 'Un titular debe conservar la atribución de cada idea')
    elif n == 56:
        linea(hoja, 'La reunión y el contenido del acta', [('Ingreso', 'Se firma la lista de asistencia'), ('Asamblea', 'Quedan preguntas pendientes'), ('Acuerdo', 'Se retomará el diálogo')], 'La firma de asistencia acredita presencia')
    else:
        raise ValueError(clave)
    return hoja.out()
