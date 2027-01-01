"""Mapas de decisiones públicas y control ciudadano para cuarto de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, verde, violeta, cielo, menta, rosa, lila, oscuro, linea, texto
from participacion_secundaria_dos import secuencia, dos_columnas, relacion, contraste
from participacion_secundaria_tres import acuerdo, cuadrantes
from economia_secundaria_dos import barras, partes, recorrido, calendario
from economia_secundaria_tres import comparar
from economia_secundaria_cuatro import cuadro


def participa10(codigo):
    numero = int(codigo)
    d = SVG(numero % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    grupos = (poder, informacion, inclusion, territorio, garantias)
    grupos[(numero - 1) // 12](d, numero)
    d.cap(titulos[numero - 1], tinta)
    return d.out()


def pasos_en_paralelo(d, titulo, filas, etapas):
    """Dos recorridos con cinco controles cada uno. El color se refuerza con símbolos."""
    texto(d, 360, 47, titulo, 632)
    for j, nombre in enumerate(etapas):
        texto(d, 190 + 111 * j, 88, nombre, 100, tinta, 19)
    for i, (via, barrera) in enumerate(filas):
        y = 137 + i * 73
        texto(d, 82, y + 8, via, 98, tinta, 20)
        d.line(190, y, 634, y, linea, 7)
        for j in range(5):
            x = 190 + 111 * j
            d.dot(x, y, 24, rojo if j == barrera else verde)
            if j == barrera:
                d.line(x - 9, y - 9, x + 9, y + 9, blanco, 5)
                d.line(x - 9, y + 9, x + 9, y - 9, blanco, 5)
            else:
                d.line(x - 11, y, x - 2, y + 9, blanco, 5)
                d.line(x - 2, y + 9, x + 11, y - 10, blanco, 5)


def turnos(d):
    """Ocho turnos por semana, uno por círculo. Las letras distinguen los estados."""
    texto(d, 360, 48, 'A = con acceso · B = con barrera · C = cierre', 620)
    for i, estados in enumerate(('AAAAABBC', 'AAAAAAAB')):
        y = 111 + i * 73
        texto(d, 98, y + 6, f'Semana {i + 1}', 126, tinta, 20)
        for j, estado in enumerate(estados):
            x = 183 + 68 * j
            d.dot(x, y, 24, {'A': verde, 'B': violeta, 'C': rojo}[estado])
            texto(d, x, y + 8, estado, 35, blanco, 22)
    texto(d, 360, 239, 'De 5 a 7 turnos con acceso completo', 604, oscuro, 21)


def poder(d, n):
    if n == 1:
        calendario(d, 'Reparto de puestos de la feria', [('Día 1', 'Publicar criterios'), ('Días 2 y 3', 'Revisar cada pedido'), ('Días 4 y 5', 'Escuchar y fundamentar')])
    elif n == 2:
        partes(d, '¿Qué respaldan los documentos?', [('Con constancia', 8, '8 recibidos', azul), ('En ejecución', 2, '2 pendientes', violeta), ('Sin dato', 2, '2 por revisar', oscuro)], 12)
    elif n == 3:
        acuerdo(d, [('Para localizar el acta', 'Asunto y periodo'), ('Requisito cuestionable', 'Explicar el motivo familiar')], 'Conservar los datos que permiten ubicar el documento público')
    elif n == 4:
        calendario(d, 'La fecha de vigencia está en el texto', [('Día 3', 'Aprobación'), ('Día 7', 'Publicación oficial'), ('Día 12', 'Inicio de vigencia')])
    elif n == 5:
        secuencia(d, [('Día 9', 'Recepción acreditada'), ('Día 10', 'Termina el plazo'), ('Día 11', 'Clasificación interna')], True)
    elif n == 6:
        contraste(d, [('Reniec', 'Prepara y actualiza el padrón electoral'), ('ONPE', 'Organiza los procesos electorales'), ('JNE', 'Administra justicia electoral')])
    elif n == 7:
        acuerdo(d, [('Primera explanada', 'Ocupa el paso accesible'), ('Segunda explanada', 'Deja libre el recorrido')], 'Verificar que se pueda participar en la reunión y circular con autonomía')
    elif n == 8:
        recorrido(d, 'Tres propuestas en una misma clasificación', [('Interés', 'Contrato con una postulante'), ('Riesgo', 'Las notas alteran el orden'), ('Resguardo', 'Revisión imparcial')])
    elif n == 9:
        cuadro(d, 'Contenido del anuncio municipal', [('Horario', 'Cuándo atiende'), ('Dirección', 'Dónde atiende'), ('Vía alternativa', 'Cómo solicitar atención'), ('Apoyo a una lista', 'Separar del aviso oficial')])
    elif n == 10:
        comparar(d, 'A bordo + caminata + espera, en minutos', [('Ruta actual', '34 + 6 + 5', '45 min'), ('Propuesta', '27 + 13 + 7', '47 min')])
    elif n == 11:
        barras(d, 'Loreto, consulta de 2026 con dos preguntas', [('Apoyo familiar', 86.6, '86,6 %', azul), ('Violencia observada', 83.9, '83,9 %', violeta)], 100)
    elif n == 12:
        relacion(d, [('Acuerdo', 'Sala gratuita y accesible'), ('Reserva', 'Falta definir la sede final'), ('Prueba de cuatro semanas', 'Dos tardes por semana, ocho en total')])


def informacion(d, n):
    if n == 13:
        comparar(d, 'Municipalidades que reportaron', [('Provinciales', '91 de 196', '46,4 %'), ('Distritales', '330 de 1696', '19,5 %')])
    elif n == 14:
        contraste(d, [('Atendidas', '404 686 solicitudes'), ('En trámite', '2641 solicitudes'), ('No atendidas', '3631 solicitudes')])
    elif n == 15:
        comparar(d, '395 entidades publicaron la designación', [('Entre las que designaron', '395 de 467', '84,6 %'), ('Entre las que reportaron', '395 de 539', '73,3 %')])
    elif n == 16:
        calendario(d, 'Aviso de prórroga en el ejemplo', [('Martes', 'Día hábil 1'), ('Miércoles', 'Día 2, límite del aviso'), ('Jueves', 'Día 3, aviso tardío')], True)
    elif n == 17:
        texto(d, 360, 49, 'Un documento con acceso parcial', 595)
        for i in range(10):
            x = 66 + 65 * i
            d.box(x - 25, 74, 50, 93, cielo if i < 8 else rosa, 6)
            texto(d, x, 111, str(i + 1), 45, tinta, 23)
            for j in (132, 145):
                d.line(x - 13, j, x + 13, j, azul if i < 8 else rojo, 5)
        texto(d, 275, 216, '8 páginas públicas', 392, azul)
        texto(d, 607, 216, '2 privadas', 146, tinta, 22)
    elif n == 18:
        dos_columnas(d, [('Duda sobre una regla', 'Solicitar orientación', 'Consulta a la ANTAIP'), ('Denegatoria concreta', 'Pedir revisión de la decisión', 'Apelación ante el TTAIP')])
    elif n == 19:
        cuadrantes(d, [('Jardines', 'Revisar los otros requisitos'), ('Tributo', 'Materia excluida'), ('Presupuesto', 'Materia excluida'), ('Derecho de reunión', 'No se puede suprimir')])
    elif n == 20:
        comparar(d, 'Ejercicio con dos padrones distintos', [('Nacional', '0,3 % de 2 000 000', '6000'), ('Local', 'Más de 1 % de 20 000', 'Mínimo 201')])
    elif n == 21:
        contraste(d, [('Revocatoria', 'Consulta de control ciudadano'), ('Vacancia', 'Cargo libre por una causal legal'), ('Suspensión', 'Interrupción temporal del ejercicio')])
    elif n == 22:
        partes(d, '¿Qué respaldo tiene cada importe al corte?', [('Ejecutado', 31200, 'S/ 31 200', azul), ('Diferencia', 16800, 'S/ 16 800', violeta)], 48000)
    elif n == 23:
        contraste(d, [('Cabildo abierto', 'Consultar sobre el uso de la losa'), ('Junta vecinal', 'Supervisar el mantenimiento'), ('Comité de gestión', 'Coordinar aportes autorizados')])
    elif n == 24:
        comparar(d, 'Mínimo de votos en la simulación', [('Comisión', '25 % de 10 = 2,5', '3 votos'), ('Información', 'Un tercio de 9 = 3', '3 votos')])


def inclusion(d, n):
    if n == 25:
        texto(d, 360, 52, 'Edad de las cinco personas solicitantes', 611)
        for i, edad in enumerate((58, 60, 62, 64, 71)):
            x = 104 + 128 * i
            d.dot(x, 126, 47, lila if i == 0 else menta)
            texto(d, x, 137, edad, 78, violeta if i == 0 else oscuro, 31)
            texto(d, x, 218, 'Menor de 60' if i == 0 else 'Cumple', 121, tinta, 19)
    elif n == 26:
        calendario(d, 'Agenda participativa del CIAM', [('Sesión 1', 'Recibir propuestas'), ('Sesiones 2 y 3', 'Comparar y acordar'), ('Sesión 4', 'Comunicar y revisar')])
    elif n == 27:
        comparar(d, 'Espera para el turno y en ventanilla', [('Antes', '9 + 16 minutos', '25 min'), ('Después', '20 + 6 minutos', '26 min')])
    elif n == 28:
        barras(d, 'Cobertura sobre las personas de cada zona', [('Zona 1', 90, '45 de 50', azul), ('Zona 2', 60, '24 de 40', violeta), ('Zona 3', 90, '9 de 10', verde)], 100)
    elif n == 29:
        relacion(d, [('Enseñaron', '15 personas mayores'), ('Participaron', '90 escolares'), ('Promedio del taller', '6 escolares por docente')])
    elif n == 30:
        partes(d, '64 personas distintas en la consulta', [('Solo en línea', 36, '36 personas', azul), ('Ambos canales', 6, '6 personas', violeta), ('Solo papel', 22, '22 personas', oscuro)], 64)
    elif n == 31:
        calendario(d, 'Los comentarios llegan después de aprobar', [('Día 18', 'Se aprueba el plan'), ('Día 20', 'Texto accesible'), ('Día 21', 'Empiezan los comentarios')], True)
    elif n == 32:
        cuadro(d, 'Miradas que hablan, diciembre de 2026', [('Participantes', '11 personas'), ('Becas gestionadas', '3 integrantes del grupo'), ('Comunicación', '2 intérpretes'), ('Vocabulario', 'Glosario fotográfico')])
    elif n == 33:
        secuencia(d, [('Omaped', 'Recoge las barreras de cada sede'), ('Oredis', 'Coordina una alternativa común'), ('Biblioteca', 'Comprueba el uso del formulario')])
    elif n == 34:
        pasos_en_paralelo(d, 'Un paso bloqueado interrumpe toda la ruta', [('Ruta A', 2), ('Ruta B', None)], ['Llegada', 'Entrada', 'Puerta', 'Sala', 'Salida'])
    elif n == 35:
        barras(d, 'Montos propuestos frente al valor de referencia', [('Accesibilidad', 160000, 'S/ 160 000', azul), ('Referencia por rubro', 100000, 'S/ 100 000', oscuro), ('Servicios', 40000, 'S/ 40 000', violeta)], 160000)
    elif n == 36:
        comparar(d, 'Dos indicadores con bases distintas', [('Recursos', '90 000 de 100 000 soles', '90 %'), ('Metas logradas', '35 de 50 personas', '70 %')])


def territorio(d, n):
    if n == 37:
        acuerdo(d, [('Audiencia abierta', '144 a favor de 180 opiniones'), ('Derecho colectivo', 'Hay posible afectación directa')], 'El 80 % favorable entre asistentes no reemplaza la consulta previa')
    elif n == 38:
        partes(d, 'Acceso a recursos en cinco localidades', [('También tierra y territorio', 3, '3 localidades', azul), ('Solo acceso en la ficha', 2, '2 localidades', violeta)], 5)
    elif n == 39:
        contraste(d, [('6 pueblos', 'Titulares de derechos colectivos'), ('13 comunidades', 'En el ámbito de la propuesta'), ('23 personas', 'Representantes en la pasantía')])
    elif n == 40:
        secuencia(d, [('Etapa 4', 'Información comprensible'), ('Etapa 5', 'Evaluación interna de los pueblos'), ('Etapas 6 y 7', 'Diálogo y decisión')], True)
    elif n == 41:
        contraste(d, [('Convenio', 'Apoyo privado para becas'), ('Acta de consulta', '4 acuerdos y 2 puntos pendientes'), ('Cumplimiento', 'Se necesitan pruebas de ejecución')])
    elif n == 42:
        recorrido(d, 'Proteger la autonomía de los PIACI', [('Material', 'Definiciones oficiales'), ('Resguardo', 'Evitar datos sensibles'), ('Propósito', 'Explicar el derecho a decidir')])
    elif n == 43:
        contraste(d, [('Consulta', 'Obtener orientación'), ('Queja', 'Investigar una posible vulneración'), ('Petitorio', 'Buenos oficios ante indefensión')])
    elif n == 44:
        secuencia(d, [('Prestador', 'Constancia del reclamo'), ('Susalud', 'Recepción de la denuncia'), ('Seguimiento', 'Comprobar la respuesta y su alcance')])
    elif n == 45:
        dos_columnas(d, [('Servicio Alegra', 'Asesoría legal gratuita', 'Verificar condiciones'), ('Autoridad competente', 'Decide según el caso', 'Sin promesa de éxito')])
    elif n == 46:
        partes(d, 'Reportes por sector y organismo regulador', [('Internet móvil', 8, '8 · Osiptel', azul), ('Agua potable', 12, '12 · Sunass', violeta)], 20)
    elif n == 47:
        barras(d, 'Reportes con distinta posibilidad de reclamar', [('Canal abierto', 8, '8 reportes', azul), ('Cierre presencial', 2, '2 reportes', violeta)], 8)
    elif n == 48:
        partes(d, '24 materiales y un plazo de entrega', [('Acceso oportuno', 18, '18 entregados', verde), ('Después de evaluar', 6, '6 pendientes', violeta)], 24)


def garantias(d, n):
    if n == 49:
        dos_columnas(d, [('Impedimento de salida', 'Libertad individual', 'Hábeas corpus'), ('Dato propio incorrecto', 'Control de datos personales', 'Hábeas data')])
    elif n == 50:
        acuerdo(d, [('Derecho afectado', 'Exclusión educativa por origen'), ('Urgencia', 'Riesgo de perder un periodo')], '¿La otra vía de protección sería igual de eficaz y oportuna?')
    elif n == 51:
        relacion(d, [('Hábeas data', 'Dos dimensiones de protección'), ('Acceso público', 'Conocer el gasto en libros'), ('Control de datos propios', 'Rectificar información falsa')], True)
    elif n == 52:
        calendario(d, 'Mandato del numeral 2 de la sentencia', [('Beneficio', 'Educación gratuita'), ('Notificación', 'Referencia del plazo'), ('Cumplimiento', 'Hasta 10 días hábiles')])
    elif n == 53:
        contraste(d, [('Ordenanza', 'Inconstitucionalidad'), ('Reglamento general', 'Acción popular si es de rango inferior'), ('Acto individual', 'Revisar la vía del caso concreto')])
    elif n == 54:
        barras(d, '66 procesos constitucionales al voto', [('Amparo', 47, '47', azul), ('Hábeas corpus', 16, '16', violeta), ('Cumplimiento', 2, '2', verde), ('Hábeas data', 1, '1', oscuro)], 47)
    elif n == 55:
        partes(d, 'Cumplimiento de apoyos para las sesiones', [('Con apoyos', 7, '7 sesiones', verde), ('Sin apoyos', 3, '3 sesiones', violeta), ('Sin realizar', 2, '2 sesiones', oscuro)], 12)
    elif n == 56:
        partes(d, 'Obras por S/ 900 millones según el comunicado', [('71 % ejecutado', 639, 'S/ 639 millones', azul), ('29 % restante', 261, 'S/ 261 millones', violeta)], 900)
    elif n == 57:
        barras(d, 'Costo estimado de cada par de propuestas', [('Sala y módulos', 100, 'S/ 100 000', violeta), ('Sala y punto', 110, 'S/ 110 000', azul), ('Módulos y punto', 90, 'S/ 90 000', verde)], 110)
    elif n == 58:
        contraste(d, [('Presupuesto', 'Más de S/ 52 millones para la obra'), ('Perjuicio', 'S/ 1 963 483 según la auditoría'), ('Seguimiento', 'Verificar las actuaciones posteriores')])
    elif n == 59:
        contraste(d, [('Por persona', 'S/ 1665 de diferencia mensual'), ('Once personas', 'S/ 18 315 en un mes completo'), ('Informe de control', 'S/ 311 355 en el periodo analizado')])
    elif n == 60:
        turnos(d)

titulos = ['Una decisión en cinco días',
 'Doce paraderos en el informe',
 'Un pedido de información pública',
 'La regla del caso empieza el día 12',
 'Una constancia y dos fechas',
 'Organismos del sistema electoral',
 'Dos lugares para el encuentro',
 'Una calificación puede alterar todo el orden',
 'Un aviso bajo revisión',
 'Tiempo completo de viaje en la simulación',
 'Dos respuestas que pueden superponerse',
 'Una prueba sin decisión de alquiler',
 'Cobertura del informe de 2025',
 'Solicitudes declaradas para 2025',
 'Dos bases para una misma publicación',
 'El calendario ya señala el inicio',
 'El informe de diez páginas',
 'Dos finalidades distintas',
 'Filtro de materia del artículo 32',
 'Dos umbrales en padrones inventados',
 'Tres conceptos para leer una noticia',
 'Una partida de S/ 48 000',
 'Tres tareas en una losa vecinal',
 'Dos reglas y el mismo resultado',
 'Una convocatoria desde los 60 años',
 'Cuatro reuniones con decisión vecinal',
 'Las dos colas forman una espera',
 'Cobertura en tres zonas simuladas',
 'Taller documentado en Otuzco',
 'Una consulta por dos canales',
 'El momento de influir en una norma',
 'Los datos de la exposición',
 'Tres sedes con un formulario compartido',
 'Dos rutas a la audiencia',
 'Dos referencias de S/ 100 000',
 'Un programa ficticio y dos resultados',
 'Qué acredita un acta de audiencia',
 'Posibles efectos en Caylloma',
 'Bajo Putumayo en tres unidades',
 'Después de difundir la propuesta',
 'Tres registros de un caso ficticio',
 'Una muestra escolar responsable',
 'Tres motivos para pedir intervención',
 'Seguimiento de atención en salud',
 'Del acceso formal a la orientación',
 'Veinte reportes simulados en un barrio',
 'Un descenso que exige contraste',
 'Acceso en el momento necesario',
 'Dos hechos y dos objetos de protección',
 'Qué puede resolver cada vía',
 'Una garantía con dos finalidades',
 'Expediente 01434-2025-PC/TC',
 'Rango y alcance de tres documentos',
 'Sala Segunda el 16 de diciembre de 2026',
 'Una meta ficticia de doce sesiones',
 'Ayacucho según la nota de agosto de 2026',
 'Pares de proyectos con un techo de S/ 90 000',
 'Lectura del informe 076-2026-2-5342-AC',
 'Diferencias mensuales y periodo evaluado',
 'Ocho turnos por semana en el proyecto']
