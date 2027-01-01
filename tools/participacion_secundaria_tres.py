"""Debates, decisiones y evaluación de la gestión para tercero de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, verde, violeta, cielo, menta, arena, lila, oscuro, linea, tabla, texto
from participacion_secundaria_dos import secuencia, dos_columnas, relacion, contraste, circulo, colores, fondos
from economia_secundaria_dos import barras, partes, calendario, pares
from fisica_secundaria_uno import tarjeta


def participa9(codigo):
    numero = int(codigo)
    d = SVG((numero + 1) % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    grupos = [intereses, consensos, cooperacion, derechos, servicios, accion, representacion, evaluacion]
    pie = grupos[(numero - 1) // 6](d, numero)
    d.cap(pie, tinta)
    return d.out()


def acuerdo(d, posiciones, conclusion):
    """Dos argumentos desembocan en una propuesta que conserva sus razones."""
    for i, (voz, detalle) in enumerate(posiciones):
        x = 195 + 330 * i
        d.box(x - 153, 24, 306, 103, fondos[i], 14)
        texto(d, x, 57, voz, 282, colores[i], 24)
        d.lines(x, 94, detalle, 279, 53, 21, tinta, True, 2)
        d.arrow(x, 134, 238 + 244 * i, 161, colores[i], 4)
    d.box(44, 169, 632, 71, menta, 10)
    d.lines(360, 204, conclusion, 602, 61, 23, oscuro, True, 2)


def cuadrantes(d, filas):
    for i, (titulo, contenido) in enumerate(filas):
        x = 195 + 330 * (i % 2)
        y = 78 + 112 * (i // 2)
        d.box(x - 155, y - 51, 310, 101, fondos[i], 12)
        texto(d, x, y - 14, titulo, 284, colores[i], 24)
        d.lines(x, y + 19, contenido, 281, 52, 21, tinta, True, 2)


def ruta(d, titulo, grupos):
    texto(d, 360, 47, titulo, 630, tinta, 23)
    for i, (etiqueta, cantidad, detalle) in enumerate(grupos):
        x = 135 + i * 225
        d.box(x - 95, 68, 190, 167, fondos[i], 12)
        texto(d, x, 103, etiqueta, 171, colores[i], 21)
        texto(d, x, 151, cantidad, 170, oscuro, 32)
        d.lines(x, 197, detalle, 173, 57, 19, tinta, True, 2)
        if i < 2:
            d.arrow(x + 101, 146, x + 124, 146, oscuro, 4)


def intereses(d, n):
    if n == 1:
        acuerdo(d, [('Radio', 'Avisar a las zonas alejadas'), ('Panel', 'Volver a consultar el horario')], '¿Qué combinación permite llegar a tiempo y conservar la información?')
        return 'Una pregunta pública puede reunir dos intereses'
    if n == 2:
        tabla(d, [('Actor', 'Atribución', 'Aporte a la mesa'), ('Dirección', 'Decide el horario', 'Evalúa recursos'), ('Orientación', 'Aplica el horario', 'Describe la atención'), ('Familias lejanas', 'Usan el servicio', 'Prueban el acceso')], 642, 39, 52, 31)
        return 'La capacidad de decidir y el impacto son distintos'
    if n == 3:
        contraste(d, [('Declarado', 'Reconocimiento por 300 impresiones'), ('Hipótesis', 'El colaborador podría querer decidir el mensaje'), ('Comprobación', 'Revisar condiciones y acordar quién edita')])
        return 'No se atribuyen intenciones sin evidencia'
    if n == 4:
        secuencia(d, [('Mandato', 'Pedir un espacio por la tarde'), ('Oferta', 'Aceptar solo una mañana al mes'), ('Consulta', '¿Quién puede aprobar el cambio?')])
        return 'El representante debe volver a las tres aulas'
    if n == 5:
        texto(d, 360, 45, 'Los mismos dos proyectos, dos unidades de conteo', 632)
        for i, (nombre, cantidad, total) in enumerate([('Mensajes', 15, 24), ('Personas', 3, 12)]):
            y = 95 + 64 * i
            texto(d, 110, y + 8, nombre, 156)
            x = 203
            for valor, color in [(cantidad, azul), (total - cantidad, violeta)]:
                ancho = 450 * valor / total
                d.box(x, y - 22, ancho, 44, color, 1)
                texto(d, x + ancho / 2, y + 8, valor, ancho - 10, blanco, 22)
                x += ancho
        texto(d, 260, 227, 'Patio', 200, azul)
        texto(d, 500, 227, 'Biblioteca', 200, violeta)
        return 'Cada barra representa el total de su propia fila'
    if n == 6:
        acuerdo(d, [('Comunicado', 'Tres medios citan los mismos 40 envíos'), ('Inventario', '31 señales instaladas al cierre')], 'Dos registros de origen y nueve casos por aclarar')
        return 'Una noticia repetida no crea otra medición'


def consensos(d, n):
    if n == 7:
        dos_columnas(d, [('Dato en discusión', '¿400 o 550 hogares?', 'Contrastar registros y unidades'), ('Prioridad pública', '¿Mayor alcance o menos alternativas?', 'Justificar criterios ante la comunidad')])
        return 'Cada desacuerdo necesita un procedimiento'
    if n == 8:
        acuerdo(d, [('Equipo central', 'Conservar materiales y cupos'), ('Dos barrios', 'Facilitar el regreso seguro')], 'Ensayar cuatro funciones centrales y una en cada barrio')
        return 'Repartir de otra forma las mismas seis funciones'
    if n == 9:
        circulo(d, [('A vence a B por 8 a 4',), ('B vence a C por 8 a 4',), ('C vence a A por 8 a 4',)])
        return 'Un ciclo de mayorías en doce preferencias'
    if n == 10:
        tabla(d, [('Peso de cobertura', 'Proyecto A', 'Proyecto B'), ('70 %', '7,8 puntos', '6,6 puntos'), ('30 %', '6,2 puntos', '7,4 puntos')], 646, 37, 67, 33)
        return 'Al variar el peso cambia el orden de los proyectos'
    if n == 11:
        barras(d, 'Observaciones que recibieron respuesta con razones', [('Orales', 75, '6 de 8', azul), ('Escritas', 25, '3 de 12', violeta), ('Ambos canales', 45, '9 de 20', verde)], 100)
        return '75 % oral frente a 25 % escrito · En conjunto, 45 %'
    if n == 12:
        dos_columnas(d, [('Visitas', '96 frente a un mínimo de 80', 'Se cumple la meta'), ('Cancelaciones', '3 frente a un máximo de 2', 'Falta cumplir el límite')])
        return 'La renovación del ensayo exigía ambos requisitos'


def cooperacion(d, n):
    if n == 13:
        contraste(d, [('Ámbito en Puno', '13 provincias y 94 distritos'), ('Plan peruano', '49 medidas al 2035 según la ANA'), ('Escala bilateral', 'Comprobar los acuerdos entre el Perú y Bolivia')])
        return 'Un lago compartido y responsabilidades verificables'
    if n == 14:
        secuencia(d, [('Declaración', '61 autoridades suman sus voces'), ('Privacidad', 'Proteger a las personas identificables'), ('Aula', 'Analizar casos con tarjetas ficticias')])
        return 'La declaración expresa una posición conjunta'
    if n == 15:
        barras(d, 'Tasas de ascenso entre postulantes del ejercicio', [('Mujeres', 20, '8 de 40', violeta), ('Hombres', 30, '6 de 20', azul)], 30)
        return '20 % y 30 % · La brecha requiere investigar causas'
    if n == 16:
        acuerdo(d, [('Equipo investigador', 'Comparar la misma tarea en cada sede'), ('Personas usuarias', 'Probar diferentes apoyos de lectura')], 'Comprobar si se puede encontrar el horario de inscripción')
        return 'Un objetivo común con apoyos adecuados'
    if n == 17:
        tabla(d, [('Citas', 'Zona cercana', 'Zona distante'), ('Reserva inicial', '20', '20'), ('Según demanda', '50', '10'), ('Total', '70 de 120', '30 de 40')], 640, 40, 52, 30)
        return '100 citas entre 160 solicitudes ficticias'
    if n == 18:
        partes(d, 'Una sesión cultural de sesenta minutos', [('Perú', 20, '20 minutos', azul), ('Brasil', 20, '20 minutos', violeta), ('En conjunto', 20, '20 minutos', verde)], 60)
        return 'La reciprocidad también se observa en las decisiones'


def derechos(d, n):
    if n == 19:
        barras(d, 'Asistencia y compromisos en un encuentro de lectura', [('Asistencia', 60, '60 personas', azul), ('Interés posterior', 18, '18 personas', violeta), ('Organización', 11, '11 personas', verde)], 60)
        return 'Las categorías se superponen y no deben sumarse'
    if n == 20:
        dos_columnas(d, [('Acceso a información', 'Consultar un registro que ya existe', 'Horarios aprobados en 2026'), ('Petición', 'Pedir que se evalúe una decisión', 'Posibilidad de abrir los sábados')])
        return 'Dos solicitudes con resultados esperados distintos'
    if n == 21:
        contraste(d, [('Oficina', 'Presta el servicio y corrige barreras'), ('Defensoría', 'Supervisa derechos y deberes de la entidad'), ('Usuarios', 'Comprueban si el canal permite pedir un turno')])
        return 'El artículo 162 orienta la función de supervisión'
    if n == 22:
        acuerdo(d, [('Actas procesadas', '42 929 menos 42 786 contabilizadas'), ('Actas observadas', '256 menos 113 resueltas')], '143 actas pendientes en el corte del 12 de diciembre')
        return 'ONPE · Segunda Elección Regional de 2026'
    if n == 23:
        dos_columnas(d, [('Voz adolescente', 'Proponer mejoras en un servicio escolar', 'La asamblea escucha y fundamenta'), ('Sufragio nacional', 'Elegir representantes en elecciones', 'Ciudadanía e inscripción electoral')])
        return 'Participar tiene distintas formas según el ámbito'
    if n == 24:
        secuencia(d, [('Apartado 4', 'Plazo de cinco días'), ('Observación', '¿Días hábiles o calendario?'), ('Propuesta', 'Precisar fecha y hora de cierre')])
        return 'Un comentario útil ubica el problema y la mejora'


def servicios(d, n):
    if n == 25:
        partes(d, 'Horas de trabajo pactadas en la simulación', [('Atención', 18, '18 horas', azul), ('Preparación', 6, '6 horas', violeta), ('Cierre', 4, '4 horas', verde)], 28)
        return 'De 28 horas acordadas faltaba reconocer diez'
    if n == 26:
        barras(d, 'Prueba de matrícula con 80 perfiles inventados', [('Hallan el aviso', 74, '74 perfiles', azul), ('Inician', 58, '58 perfiles', violeta), ('Completan', 50, '50 perfiles', verde)], 80)
        return 'La mayor pérdida se da entre el aviso y el inicio'
    if n == 27:
        partes(d, 'Disponibilidad para participar en la orientación', [('Solo mañana', 11, '11 perfiles', azul), ('Ambos turnos', 7, '7 perfiles', violeta), ('Solo tarde', 9, '9 perfiles', verde), ('Sin turno', 3, '3 perfiles', oscuro)], 30)
        return 'Los dos horarios cubren 27 perfiles de 30'
    if n == 28:
        acuerdo(d, [('Recepción de escritos', 'Presentar un documento'), ('Recepción de visitas', 'Registrar la llegada al lugar')], 'Una misma palabra orienta a dos tareas diferentes')
        return 'La ficha de contexto explica la función de cada señal'
    if n == 29:
        ruta(d, 'Seguimiento de un acuerdo ficticio de consulta previa', [('Elaborados', '3', 'informes listos'), ('Recibidos', '2', 'con constancia'), ('Por acreditar', '1', 'recepción pendiente')])
        return 'También se debe comprobar la accesibilidad'
    if n == 30:
        secuencia(d, [('Aviso', 'Se comunica una preocupación'), ('Monitoreo', 'Se registran las mediciones'), ('Informe', 'Se evalúan los resultados')], True)
        return 'Un monitoreo no determina por sí solo una infracción'


def accion(d, n):
    if n == 31:
        contraste(d, [('Elegir', 'Una persona adopta libremente una religión'), ('Cambiar', 'Otra decide revisar sus convicciones'), ('No profesar', 'Otra opta por no seguir una religión')])
        return 'La feria explica el derecho sin pedir creencias'
    if n == 32:
        ruta(d, 'Ensayo de una campaña de orientación', [('Total', '40', 'respuestas'), ('Reconocimiento', '34', 'detectan el trato discriminatorio'), ('Dos pasos', '21', 'también ubican apoyo')])
        return '13 respuestas requieren reforzar el segundo paso'
    if n == 33:
        contraste(d, [('Estudiantes', 'Preparan mensajes educativos en el aula'), ('Docentes', 'Verifican pertinencia y seguridad'), ('Especialistas', 'Evalúan el riesgo en el territorio')])
        return 'La prevención educativa distingue responsabilidades'
    if n == 34:
        partes(d, 'Cobertura real del ejercicio de cien hogares', [('Con apoyo', 88, '88 hogares distintos', azul), ('Sin registro', 12, '12 hogares', violeta)], 100)
        return '96 entregas menos 8 repeticiones adicionales'
    if n == 35:
        pares(d, 'Capacidad, horas asignadas y proporción de esfuerzo', [('Equipo 1', '12 h posibles', '10 h asignadas', '5 de 6'), ('Equipo 2', '24 h posibles', '20 h asignadas', '5 de 6')])
        return 'El reparto proporcional suma treinta horas'
    if n == 36:
        dos_columnas(d, [('Compromisos previos', '84 de 86 cumplidos', '97,7 % en el balance comunicado'), ('Nuevos acuerdos', '27 adoptados en otra sesión', 'Corresponde otro seguimiento')])
        return 'Madre de Dios · Balance de diciembre de 2026'


def representacion(d, n):
    if n == 37:
        secuencia(d, [('Directiva', 'Presenta el horario'), ('Dirección', 'Evalúa el uso del local'), ('Delegados', 'Revisan el turno cuando se pruebe')])
        return 'Una pregunta de seguimiento para cada función'
    if n == 38:
        texto(d, 360, 49, 'Aulas con al menos una propuesta en el bimestre', 620)
        for i, (titulo, cantidad, tono) in enumerate([('Inicio', 3, azul), ('Meta', 6, verde)]):
            y = 104 + 74 * i
            texto(d, 101, y + 7, titulo, 115)
            for j in range(12):
                d.box(168 + j * 34, y - 17, 28, 34, tono if j < cantidad else blanco, 4, tono, 2)
            texto(d, 627, y + 7, f'{cantidad} de 12', 94)
        texto(d, 360, 230, 'Cada casilla representa un aula distinta', 612, oscuro, 21)
        return 'Duplicar la participación equivale a pasar de 25 % a 50 %'
    if n == 39:
        tabla(d, [('Movimiento', 'Dinero', 'En especie'), ('Entrada', 'S/ 80', '10 cartulinas'), ('Uso', 'S/ 55', '10 cartulinas'), ('Saldo', 'S/ 25', '0 cartulinas')], 642, 39, 52, 29)
        return 'El aporte en especie no modifica el saldo de dinero'
    if n == 40:
        tabla(d, [('Categoría', 'Mesa 1', 'Mesa 2', 'Total'), ('Lista A', '35', '21', '56'), ('Lista B', '28', '30', '58'), ('Blancos', '2', '3', '5'), ('Nulos', '1', '2', '3')], 644, 38, 44, 24)
        return 'El total de 122 votos debe cuadrar por categorías'
    if n == 41:
        barras(d, 'Los mismos 84 votos comparados con bases distintas', [('Padrón de 200', 42, '42 %', azul), ('160 votantes', 52.5, '52,5 %', violeta), ('140 válidos', 60, '60 %', verde)], 100)
        return 'El porcentaje siempre debe señalar su denominador'
    if n == 42:
        partes(d, 'Tiempo total del debate de tres listas', [('Exposiciones', 15, '3 turnos de 5 minutos', azul), ('Respuestas', 6, '3 turnos de 2 minutos', verde)], 21)
        return 'La pregunta común permite comparar compromisos'


def evaluacion(d, n):
    if n == 43:
        cuadrantes(d, [('Feria', 'Realizada y documentada'), ('Boletines', 'Solo uno de dos publicados'), ('Consulta', 'Realizada y documentada'), ('Inventario', 'Existe un borrador')])
        return 'Cuatro acciones iniciadas y dos concluidas'
    if n == 44:
        barras(d, 'Participación estudiantil por turno y en conjunto', [('Mañana', 90, '90 %', azul), ('Tarde', 60, '60 %', violeta), ('Conjunto', 75, '75 %', verde)], 100)
        return 'El promedio oculta una brecha de 30 puntos'
    if n == 45:
        calendario(d, 'Dos fechas límite y una feria realizada en agosto', [('Día 8', 'Límite inicial'), ('Día 14', 'Feria realizada'), ('Día 15', 'Límite revisado')])
        return 'Seis días después del primer límite y uno antes del nuevo'
    if n == 46:
        partes(d, 'Estado de 24 propuestas al cierre de la audiencia', [('Sin evaluar', 4, '4 propuestas', azul), ('Sin comunicar', 5, '5 evaluadas', violeta), ('Con respuesta', 15, '15 propuestas', verde)], 24)
        return 'Nueve propuestas todavía requieren devolución'
    if n == 47:
        contraste(d, [('Municipio', 'Reunió aportes y presentó el pedido'), ('Dirección', 'Un formato de dos llegó a tiempo'), ('Asamblea', 'Comprueba el acceso antes de participar')])
        return 'La respuesta se evalúa según cada responsabilidad'
    if n == 48:
        ruta(d, 'Revisión de la cobertura después de la réplica', [('Borrador', '7 de 10', 'aulas acreditadas'), ('Réplica', '3 pruebas', 'dos nuevas y una repetida'), ('Dictamen', '9 de 10', 'aulas acreditadas')])
        return 'Una de diez aulas queda pendiente de comprobación'
