"""Esquemas para interpretar fuentes, celebraciones y derechos en el Perú."""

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


def _semana(lienzo, titulo, cierre, inicio, total, destacado, nota):
    _marco(lienzo, titulo, cierre)
    anchura = 620 / total
    for orden in range(total):
        dia = inicio + orden
        x = 50 + anchura * orden
        color = morado if dia == destacado else azul
        lienzo.box(x+3, 83, anchura-6, 71, color, 10)
        lienzo.text(x+anchura/2, 130, dia, 31, blanco, w=anchura-12)
    lienzo.text(360, 207, nota, 24, morado, w=616)


def _puente(lienzo):
    _marco(lienzo, 'Renovación anual de Q’eswachaka en Quehue',
           'Cuatro comunidades • tejido y protección ritual')
    for i, nombre in enumerate(('Saberes de tejido', 'Ritos de protección')):
        x = 172 + 376*i
        lienzo.text(x, 94, nombre, 23, _tonos[i], w=235)
        lienzo.box(x-123, 132, 246, 89, _fondos[i], 10)
    lienzo.path('M220 132 Q360 189 500 132', 'none', '#965e38', 10)
    lienzo.path('M220 98 Q360 143 500 98', 'none', '#965e38', 4)
    for i in range(11):
        t = i/10
        x = 220 + 280*t
        lienzo.line(x, 98+90*t*(1-t), x, 132+114*t*(1-t), '#965e38', 3)
    lienzo.box(274, 184, 172, 40, '#e0f2ff', 9)
    lienzo.text(360, 212, 'Río Apurímac', 21, azul)
    _figura(lienzo, 158, 181, '🧵', 57)
    _figura(lienzo, 562, 181, '⛰️', 57)


def _censo(lienzo):
    _marco(lienzo, 'INEI • Censo de 2017 • personas de 12 años o más',
           'Perú • cuadro 2.75 • porcentaje por categoría')
    for i, (categoria, porcentaje) in enumerate((
            ('Católica', 76.0), ('Evangélica', 14.1),
            ('Otra religión', 4.8), ('Ninguna', 5.1))):
        y = 87+41*i
        lienzo.text(187, y+7, categoria, 21, tinta, w=145, align='end')
        lienzo.box(211, y-13, porcentaje*4.65, 26, _tonos[i], 4)
        valor = f'{porcentaje:.1f}'.replace('.', ',')+' %'
        lienzo.text(625, y+7, valor, 22, _tonos[i], w=95)
    lienzo.line(209, 64, 209, 231, tinta, 2)


def _mesas(lienzo):
    _marco(lienzo, 'Seis mesas de diálogo • ejercicio ficticio',
           'La asistencia y la comprensión tienen recuentos distintos')
    for i in range(6):
        x = 101+103*i
        color = verde if i < 4 else morado
        lienzo.box(x-37, 84, 74, 66, color, 14)
        lienzo.text(x, 126, i+1, 29, blanco)
    for izquierda, derecha, rotulo, color in [
            (64, 447, '4 resúmenes precisos', verde), (476, 653, '2 por revisar', morado)]:
        lienzo.path(f'M{izquierda} 163 v13 H{derecha} v-13', 'none', color, 4)
        lienzo.text((izquierda+derecha)/2, 214, rotulo, 23, color,
                     w=derecha-izquierda)


_comparaciones = {
    2: ('Dos tradiciones de Huánuco', 'Ambas honran al Niño Jesús',
        ('🏘️', 'San Francisco de Mosca', 'Cambio de autoridades comunales'),
        ('🤝', 'Negritos de Huánuco', 'Transmisión por cofradías')),
    3: ('Visitas a los nacimientos de Ica', 'Las familias agradecen la visita con alimentos',
        ('🎻', 'Hatajo de Negritos', 'Zapateo acompañado por violín'),
        ('🎸', 'Hatajo de Pallitas', 'Zapateo acompañado por guitarra')),
    4: ('Dos formas de presentar un nacimiento', 'Verificar título, técnica y autoría de cada pieza',
        ('🧵', 'Caserío de Huánuco', 'Arpillería de Zoila Calderón Hilario'),
        ('🪵', 'Arcón cusqueño', 'Mendívil y Palomino • madera pintada')),
    5: ('La Huayligía en Junín', 'Del 24 de diciembre al 15 de enero • fechas variables',
        ('🎄', 'Calendario regional', 'Navidad, Año Nuevo y Bajada de Reyes'),
        ('🎨', 'Organización local', 'Barrios, intérpretes y colores propios')),
    7: ('Santuario de Pampacucho • Paruro, Cusco', 'Cuyahuani es un lugar de paso de la peregrinación',
        ('🗓️', 'Del 1 al 3 de enero', 'Fiesta del Dulce Nombre de Jesús'),
        ('🚶', 'Del 15 al 17 de agosto', 'Peregrinación al santuario')),
    10: ('El terremoto de 2007 y el Señor de Luren', 'En 2019 se inauguró el santuario reconstruido',
         ('🖼️', 'Imagen', 'Cultura señala que quedó intacta'),
         ('⛪', 'Edificio', 'El templo sufrió daños graves')),
    11: ('Dos noticias sobre el Señor de los Temblores', 'Conocer la duración exige el informe del proyecto',
         ('📋', 'Febrero de 2023', 'Anuncio de mantenimiento por Semana Santa'),
         ('🔎', 'Mayo de 2026', 'Entrega en Tipón de tres imágenes')),
    12: ('Una fiesta y una exposición', 'Pilar Pedraza retrata la víspera de la festividad',
         ('⛪', 'Paucartambo, Cusco', 'El templo acoge a la Virgen del Carmen'),
         ('📷', 'Chicago, 2026', 'Fotografías y máscaras en una sala')),
    14: ('Dos registros de Qoyllur Riti', 'Para comparar imágenes, verifica fecha y lugar',
         ('📷', 'Cultura, 2016', 'Tres fotógrafos en cinco años de trabajo'),
         ('📚', 'Cancillería, 2026', '155 fotos de Migue Mejía Castro')),
    15: ('San Isidro Labrador y el ciclo agrícola', 'Mismo patrono • distintas etapas del cultivo',
         ('🌽', 'Ichocán • Cajamarca', 'Mayo y cosecha de maíz'),
         ('🌱', 'Cancha Cancha • Ayacucho', 'Agosto e inicio de siembra')),
    17: ('La memoria del arrieraje en Moquegua', 'El humor representa antiguas relaciones de trabajo',
         ('🗓️', 'Matalaque • octubre', 'Virgen del Rosario'),
         ('⛪', 'Ubinas • diciembre', 'Inmaculada Concepción')),
    22: ('La autoridad en la Huaconada de Mito', 'El contexto permite interpretar el título de alcalde',
         ('🎭', 'Papel ritual', 'Autoridad moral del 1 al 3 de enero'),
         ('📜', 'Cargo municipal', 'Se acredita con documentos oficiales')),
    24: ('El bosque en un registro yanesha', 'Atribuir la interpretación a la fuente consultada',
         ('🌳', 'Uso material', 'Recursos del entorno'),
         ('💬', 'Relación espiritual', 'Comunicación con seres del bosque')),
    25: ('Una narración kukama kukamiria', 'La foto del río da contexto al relato',
         ('🛶', 'Ini Yara', 'Gran pescador que recorre ríos y lagunas'),
         ('💧', 'Marañón', 'Una de las cuencas que registra Cultura')),
    26: ('Dos espacios de reunión y culto en el Perú', 'Consultar las condiciones de visita de cada lugar',
         ('🕌', 'Mezquita Bab ul Islam', 'Comunidad musulmana en Tacna'),
         ('🕍', 'Sinagoga 1870', 'Comunidad judía en Miraflores, Lima')),
    28: ('Dos experiencias de educación en el Perú', 'La accesibilidad empieza al planificar el mensaje',
         ('🏫', 'Iglesia Metodista', 'Docentes comparten propuestas de aula'),
         ('🤟', 'Sociedad Bíblica Peruana', 'Traductores sordos y especialistas')),
    30: ('Tribunal Constitucional • expediente 02430-2012', 'Planificar el calendario y atender las solicitudes',
         ('📚', 'Asignatura • fund. 41', 'Considerar una fecha alternativa'),
         ('🎓', 'Admisión • fund. 42', 'Proteger la evaluación simultánea')),
    31: ('Descanso religioso • expediente 00895-2001', 'Los dos votos singulares explican el desacuerdo',
         ('⚖️', 'Fallo de mayoría', 'Descanso y medidas de compensación'),
         ('📄', 'Discrepancia', 'Preocupación por el servicio de salud')),
    32: ('Dos centros multirreligiosos en Lima, 2019', 'Asistencia voluntaria con personas acreditadas',
         ('🏟️', 'Una sede', 'Villa Panamericana y Parapanamericana'),
         ('📍', 'Otra sede', 'Escuela Naval')),
    37: ('Plaza de la Democracia • diciembre de 2020', 'Municipalidad de Lima y Consejo Interreligioso',
         ('🪧', 'Placa', 'Homenaje a jóvenes del bicentenario'),
         ('🌳', 'Dos árboles', 'Un gesto de memoria compartida')),
}

_secuencias = {
    9: ('La Capilla • organización de la festividad', 'La devoción es anterior a la creación de la asociación',
        ('Hasta los años 1960', 'Familias devotantes'), ('Intervalo', 'Faltan datos de organización'),
        ('2012', 'Creación de la asociación')),
    13: ('Candelaria • tres registros en Puno', 'El concurso y la veneración tienen fines distintos',
         ('2025', 'Anuncio de concierto'), ('2026', 'Concurso en trajes de luces'),
         ('2026', 'Parada y Veneración')),
    20: ('Hermandad del Señor de los Milagros en Milán', 'Treinta años desde la fundación hasta la muestra',
         ('1996', 'Fundación de la hermandad'), ('2008', 'Reconocimiento eclesial'),
         ('2026', 'Exposición de aniversario')),
    33: ('Revisar una crónica antes de difundirla', 'La asistencia no revela una convicción',
         ('Imagen', '¿Quién resulta identificable?'), ('Texto', '¿Qué atribuye el pie de foto?'),
         ('Conjunto', '¿Qué datos se pueden omitir?')),
    38: ('Prevención y protección en el Perú', 'Pedir ayuda sin exponer experiencias privadas',
         ('2019', 'Compromiso público'), ('2024', 'Reunión de coordinación'),
         ('Caso escolar', 'Orientación adulta y segura')),
    39: ('Leer una noticia sobre una emergencia', 'Una comunicación de archivo tiene fecha y contexto',
         ('2020', 'Reunión de ministerios y comunidades'), ('Archivo', 'Conservar la fecha original'),
         ('Hoy', 'Consultar la norma vigente')),
    40: ('Capilla del Milagro • etapas previstas', 'La noticia de setiembre de 2026 informa del acuerdo',
         ('Acuerdo', 'Coordinación franciscana y municipal'), ('Preparación', 'Diagnóstico y expediente'),
         ('Proyecto', 'Futura restauración')),
}

_lecturas = {
    6: ('Gualamita • una memoria de Lámud', 'Distinguir lo contado de lo comprobado',
        ('Relato local', 'Una caja con una imagen se vuelve difícil de mover'),
        ('Interpretación', 'Una señal para permanecer allí'), ('Calendario', 'Fiesta patronal en setiembre')),
    16: ('Señor Ánimas de Paca • Jauja', 'La fiesta se realiza antes del Miércoles de Ceniza',
         ('Mayordomía', 'Organización voluntaria'), ('Pachahuara', 'Cuadrillas y expresión local'),
         ('Puchero y pan', 'Prácticas de hospitalidad')),
    18: ('San Pedro Apóstol de Andahuaylillas', 'Verificar aparte las condiciones actuales de acceso',
         ('Cultura, 2024', 'Daños en la torre del campanario'),
         ('MINCETUR, 2025', 'Reconocimiento turístico'), ('Ruta del Barroco', 'Comedores y bibliotecas')),
    19: ('Santa Rosa de Lima en una colección', 'Un atributo orienta la identificación del personaje',
         ('¿Qué figura?', 'Corona de rosas y hábito dominico'),
         ('¿Qué pieza?', 'Escena completa y procedencia'), ('¿Qué registro?', 'Inventario de la colección')),
    21: ('Fiesta de San Juan en Cantagallo', 'El programa de 2025 anunció talleres y muestras',
         ('Lugar', 'Rímac, Lima'), ('Referencia', 'San Juan Bautista'),
         ('Protagonistas', 'Mujeres artistas shipibo-konibo')),
    27: ('Feria Interreligiosa de Miraflores, 2025', 'Las organizaciones y las personas se cuentan aparte',
         ('Participación', 'Catorce entidades presentes'), ('Comparación', 'Identidad de cada organización'),
         ('Alcance', 'Datos de una feria en particular')),
    29: ('Ley 29635 • artículo 8', 'Distinguir exoneración, estudio cultural y culto',
         ('Garantía', 'Exoneración del curso de religión'), ('Menores', 'Lo expresan sus padres o tutor'),
         ('Evaluación', 'Preservar el promedio académico')),
    35: ('Ley 29635 • contribuciones voluntarias', 'El artículo 9 protege la libertad de decidir',
         ('Dinero', 'Aporte económico'), ('Bienes', 'Aporte en especie'),
         ('Transparencia', 'Informar cantidades y destino')),
    36: ('Ayuda humanitaria en el Perú', 'Evaluar la atención según necesidades y acceso',
         ('ADRA Perú', 'Agencia de origen adventista'),
         ('Capacidad', 'Unidad móvil con especialistas'), ('Evidencia', 'Reporte de atención por sector')),
    41: ('Una propuesta sobre un río amazónico', 'El diálogo puede cambiar la propuesta inicial',
         ('Motivación', 'Cuidado de la casa común'), ('Interlocutores', 'Comunidades del territorio'),
         ('Revisión', 'Comprobar necesidades y efectos')),
}


def dialogo_dos(clave):
    numero = int(clave)
    lienzo = Lienzo(numero % 5)
    if numero in _comparaciones:
        _doble(lienzo, *_comparaciones[numero])
    elif numero in _secuencias:
        _secuencia(lienzo, *_secuencias[numero])
    elif numero in _lecturas:
        _preguntas(lienzo, *_lecturas[numero])
    elif numero == 1:
        _semana(lienzo, 'Niño Jesús de Totora-Oropesa • diciembre',
                'El mayordomo convoca a la comparsa meses antes',
                22, 7, 25, 'El 25 es el día central de la celebración')
    elif numero == 8:
        _semana(lienzo, 'Semana Santa de Ayacucho • días centrales',
                'Las fechas se mueven entre marzo y abril',
                1, 11, None, 'Los números indican el orden de los once días')
    elif numero == 23:
        _puente(lienzo)
    elif numero == 34:
        _censo(lienzo)
    elif numero == 42:
        _mesas(lienzo)
    else:
        raise ValueError('Esquema de diálogo de segundo sin registrar')
    return lienzo.out()
