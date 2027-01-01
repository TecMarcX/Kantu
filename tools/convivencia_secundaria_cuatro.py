"""Casos, líneas de tiempo y gráficos para la convivencia en cuarto de secundaria."""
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


def paradero(hoja):
    titulo(hoja, 'Maqueta de aula · destinos reconocibles sin color')
    for i, (clave, destino, tono) in enumerate((('A', 'Biblioteca', azul), ('V', 'Mercado', verde))):
        x = 56 + i * 316
        hoja.box(x, 73, 292, 152, '#e6f0f7', 14)
        hoja.dot(x + 54, 122, 31, tono)
        hoja.text(x + 54, 133, clave, 32, blanco)
        hoja.text(x + 185, 131, destino, 25, tinta, w=179)
        hoja.line(x + 36, 178, x + 251, 178, tinta, 4)
        for k in range(3):
            hoja.dot(x + 36 + 107.5 * k, 178, 9, blanco, tinta, 4)
    hoja.cap('Cada ruta conserva una letra y su destino')


def continuidad(hoja):
    titulo(hoja, 'Plano simulado · acceso escolar')
    for fila, nombre in enumerate(('Con depósito', 'Paso libre')):
        y = 106 + fila * 82
        hoja.text(132, y + 7, nombre, 22, tinta, w=155)
        hoja.box(237, y - 30, 428, 60, '#ddf4eb', 12)
        hoja.text(292, y + 7, 'Inicio', 22, azul)
        hoja.text(606, y + 7, 'Puerta', 22, azul)
        if fila:
            hoja.arrow(359, y, 540, y, verde, 5)
        else:
            hoja.box(374, y - 27, 146, 54, '#fff0ce', 6)
            hoja.text(447, y + 7, 'Materiales', 21, '#914512')
    hoja.cap('La continuidad exige conectar los tres tramos')


def jerarquia(hoja):
    titulo(hoja, 'Artículo 51 · jerarquía y mensajes públicos')
    for i, (nombre, ancho, tono) in enumerate((('Constitución', 231, azul), ('Ley', 344, verde), ('Normas de inferior jerarquía', 524, morado))):
        y = 69 + i * 54
        hoja.box(360 - ancho / 2, y, ancho, 47, tono, 7)
        hoja.text(360, y + 31, nombre, 23, blanco)
    hoja.cap('Un cartel debe comunicar la norma con fidelidad')


def convivencia_cuatro(clave):
    n = int(clave)
    hoja = Lienzo((n - 1) % 5)
    hoja.box(19, 12, 682, 235, blanco, 18)
    if n == 1:
        tarjetas(hoja, 'Ludoteca · cómo influye una opinión infantil', [('📚', 'Propuesta', 'Estante alto'), ('✏️', 'Observación', 'No alcanzo a elegir'), ('📖', 'Respuesta', 'Libros de uso diario al alcance')], 'Explicar a la niñez qué cambió y por qué')
    elif n == 2:
        matriz(hoja, 'Caso simulado · clases que se perderían', ['Martes', 'Jueves', 'Total'], [('Semana 1', ['2', '2', '4']), ('Semana 2', ['2', '2', '4']), ('Dos semanas', ['4', '4', '8'])], 'La oferta interfiere con la asistencia')
    elif n == 3:
        fichas(hoja, 'Museo escolar · evaluar la explicación causal', [('Acceso', 'Texto ampliable', 'Consultar datos'), ('Expresión', 'Audio propio', 'Presentar razones'), ('Criterio', 'Dos causas', 'Usar evidencias')], 'El formato cambia y la meta se conserva')
    elif n == 4:
        tarjetas(hoja, 'Atención a una persona adulta mayor', [('💬', 'Preguntar', '¿Qué horario prefiere?'), ('📄', 'Ofrecer', '¿Desea que le lea las opciones?'), ('📝', 'Confirmar', 'Verificar la elección')], 'Un apoyo puede facilitar una decisión propia')
    elif n == 5:
        matriz(hoja, 'Dos barreras en un mismo trámite', ['Dificultad', 'Respuesta'], [('Comunicación', ['Idioma', 'Intérprete']), ('Trato', ['Burla', 'Atención digna'])], 'Una respuesta por cada derecho afectado')
    elif n == 6:
        comparar(hoja, 'Simulación · 24 turnos con requisitos comunes', [('Paso adicional', 6, '6 de 24'), ('Sin ese paso', 18, '18 de 24')], 24, 'La diferencia requiere investigar el criterio')
    elif n == 7:
        matriz(hoja, 'Prácticas de edición · dos turnos por sesión', ['Turno 1', 'Turno 2'], [('Práctica 1', ['A', 'B']), ('Práctica 2', ['C', 'D']), ('Práctica 3', ['A', 'C']), ('Práctica 4', ['B', 'D'])], 'A, B, C y D editan dos veces cada uno')
    elif n == 8:
        tarjetas(hoja, 'Cuidar a quien sufrió una humillación', [('🔒', 'Privacidad', 'Evitar reenvíos'), ('💬', 'Acompañar', 'Escucha reservada'), ('🏫', 'Ayuda', 'Pedir protección adulta')], 'La solidaridad protege la privacidad')
    elif n == 9:
        fichas(hoja, 'Ayuda segura ante violencia familiar', [('Escucha', 'Sin culpar', 'Sin interrogatorio'), ('Apoyo', 'Adulto seguro', 'Ajeno al daño'), ('Orientación', 'Línea 100', 'Servicio del MIMP')], 'Peligro inmediato · ayuda de emergencia')
    elif n == 10:
        linea(hoja, 'Club de Tacna · información accesible a tiempo', [('Inicio', 'Solo se publica la nota de voz'), ('Miércoles', 'Cierre de inscripciones'), ('Jueves', 'Aparece la transcripción')], 'La reparación requiere tiempo para participar')
    elif n == 11:
        fichas(hoja, 'Balance de una comunidad campesina', [('Directiva', 'Presenta', 'Balance anual'), ('Asamblea', 'Examina', 'Aprueba o rechaza'), ('Acta', 'Registra', 'Decisión adoptada')], 'Ley 24656 · artículos 16 a 19')
    elif n == 12:
        linea(hoja, 'Lectura histórica de la representación awajún', [('1974', 'Marco de las comunidades nativas'), ('1984', 'Estudio citado sobre el Alto Mayo'), ('Actualidad', 'Verificar cambios en la localidad')], 'Una descripción situada tiene límites')
    elif n == 13:
        fichas(hoja, 'Fuentes para conocer un cargo comunal', [('Vara', 'Símbolo', 'Reconocimiento local'), ('Testimonio', 'Práctica', 'Tarea descrita'), ('Estatuto', 'Atribución', 'Regla de organización')], 'Comparar el símbolo, la función y la regla')
    elif n == 14:
        fichas(hoja, 'Artículo 149 · jurisdicción comunal', [('Autoridad', 'Comunal', 'Ámbito territorial'), ('Fundamento', 'Costumbre', 'Valor normativo'), ('Límite', 'Derechos', 'Fundamentales')], 'La Constitución prevé coordinación judicial')
    elif n == 15:
        matriz(hoja, 'Consulta previa · siete etapas de la Ley 29785', ['Orden', 'Contenido'], [('Identificar', ['1 y 2', 'Medida y pueblos']), ('Dar a conocer', ['3 y 4', 'Difusión e información']), ('Valorar', ['5', 'Evaluación interna']), ('Resolver', ['6 y 7', 'Diálogo y decisión'])], 'Informar es una etapa del proceso')
    elif n == 16:
        tramos(hoja, 'Ausangate · cinco comunidades en el diálogo', [('Quedar fuera', 3), ('Inclusión total', 1), ('Más información', 1)], 'Acuerdos diferenciados · marzo de 2018')
    elif n == 17:
        matriz(hoja, 'Loreto · comprobar compromisos diferentes', ['Materia', 'Evidencia'], [('Denominación', ['Nombre', 'Documento oficial']), ('Zonificación', ['Uso del área', 'Mapa y descripción']), ('Participación', ['Gestión', 'Actas del comité'])], 'Maijuna Kichwa · diálogo de octubre de 2013')
    elif n == 18:
        linea(hoja, 'Área de conservación regional Imiria · Ucayali', [('Junio de 2016', 'Firma del acta con acuerdos'), ('Octubre de 2019', 'Publicación de la ordenanza'), ('2019 a 2023', 'Periodo del Plan Maestro')], 'Los resultados requieren otras evidencias')
    elif n == 19:
        tramos(hoja, 'Doce observaciones a una norma escolar', [('Cambios', 7), ('Descarte motivado', 3), ('Sin respuesta', 2)], 'Dos aportes aún requieren una respuesta')
    elif n == 20:
        tarjetas(hoja, 'Archivo escolar · reparar y aprender', [('📋', 'Reconstruir', 'Escuchar versiones'), ('📚', 'Recuperar', 'Tarjetas y sesión'), ('🔎', 'Comprobar', 'Devolución completa')], 'La medida se relaciona con el perjuicio')
    elif n == 21:
        matriz(hoja, 'Refuerzo · alternativas de igual eficacia', ['Concentración', 'Dudas'], [('Silencio total', ['Alta', 'Sin consultas']), ('Canal escrito', ['Alta', 'Con consultas'])], 'Hay una opción que restringe menos')
    elif n == 22:
        fichas(hoja, 'Patrimonio y libertad de conciencia', [('Meta', 'Historia local', 'Análisis de fuentes'), ('Productos', 'A elegir', 'Esfuerzo comparable'), ('Privacidad', 'Reserva', 'Convicciones')], 'Se evalúa el aprendizaje demostrado')
    elif n == 23:
        linea(hoja, 'Registro de uso · qué falta comprobar', [('Inicio', 'Código que abre el turno'), ('Relevo', 'Cambio de responsable'), ('Cierre', 'Verificar devolución')], 'Abrir un turno no prueba quién hizo la entrega')
    elif n == 24:
        barras(hoja, 'Sala de estudio · porcentaje de acceso por turno', [('Mañana antes', 50), ('Mañana ahora', 75), ('Tarde antes', 75), ('Tarde ahora', 50)], 'El total sube del 55 % al 70 %', ' %', 100)
    elif n == 25:
        fichas(hoja, 'Boletín del MTC · Lima Este', [('Territorio', '8 distritos', 'Mancomunidad'), ('Periodo', '2025', 'Siniestros registrados'), ('Carácter', 'Preliminar', 'Revisar actualización')], 'El alcance del dato limita la conclusión')
    elif n == 26:
        matriz(hoja, 'San Martín · dificultades simuladas por ruta', ['Reportes', 'Viajes', 'Por mil'], [('Ruta A', ['12', '6 000', '2']), ('Ruta B', ['8', '2 000', '4'])], 'B tiene menos reportes y mayor tasa')
    elif n == 27:
        fichas(hoja, 'MTC · leer las unidades del anuncio de 2026', [('2024 y 2025', '893', 'Zonas escolares'), ('Previsto en 2026', '252', 'Municipalidades'), ('Techo previsto', '4 440', 'Intervenciones')], 'Separar metas y resultados informados')
    elif n == 28:
        paradero(hoja)
    elif n == 29:
        continuidad(hoja)
    elif n == 30:
        linea(hoja, 'Interrupción vial · respuesta escolar simulada', [('Aviso', 'Validar fecha y zona afectada'), ('Atención', 'Material para recuperar clases'), ('Revisión', 'Verificar información actual')], 'Evitar pruebas que exijan exponerse')
    elif n == 31:
        tramos(hoja, 'Cajamarca · 60 comentarios simulados', [('Adolescentes', 24), ('Otros grupos', 36)], 'La edad de quien informa no indica culpa')
    elif n == 32:
        matriz(hoja, 'Visita de estudio · comprobaciones previas', ['Estado', 'Alcance'], [('Permisos', ['Listos', 'Autorización']), ('Accesibilidad', ['Pendiente', 'Confirmar servicio']), ('Decisión', ['Por revisar', 'Dirección escolar'])], 'El plazo no sustituye una condición necesaria')
    elif n == 33:
        titulo(hoja, 'Una ordenanza vigente atraviesa dos gestiones')
        for i, (nombre, tono) in enumerate((('Gestión anterior', azul), ('Nueva gestión', morado))):
            x = 68 + i * 294
            hoja.box(x, 78, 289, 48, tono, 8)
            hoja.text(x + 144, 109, nombre, 22, blanco)
        hoja.line(359, 133, 359, 170, tinta, 3)
        hoja.box(68, 172, 583, 49, verde, 9)
        hoja.text(360, 204, 'Ordenanza vigente en ambos periodos', 23, blanco)
        hoja.cap('El relevo de autoridades no deroga la regla')
    elif n == 34:
        tarjetas(hoja, 'Artículo 45 · del respaldo a la actuación válida', [('👥', 'Petición', 'Expresa apoyo'), ('📜', 'Atribución', 'Delimita facultades'), ('📋', 'Trámite', 'Órgano competente')], 'Las firmas no crean una atribución legal')
    elif n == 35:
        jerarquia(hoja)
    elif n == 36:
        matriz(hoja, 'Distinguir funciones constitucionales', ['Función', 'Ejemplo'], [('Defensoría', ['Supervisar', 'Recomendación']), ('Poder Judicial', ['Juzgar', 'Sentencia'])], 'Artículos 162 y 138 de la Constitución')
    elif n == 37:
        fichas(hoja, 'Defensa nacional en un Estado de derecho', [('Artículo 44', 'Deberes', 'Protección y derechos'), ('Artículo 163', 'Continuidad', 'Integral y permanente'), ('Artículo 45', 'Límites', 'Legalidad')], 'La finalidad pública exige base legal')
    elif n == 38:
        matriz(hoja, 'Marco constitucional · artículos 164 y 169', ['Referencia', 'Alcance'], [('Dirección', ['Presidencia', 'Sistema de defensa']), ('Organización', ['Ley', 'Funciones']), ('Subordinación', ['Art. 169', 'Poder constitucional'])], 'La autoridad actúa dentro del marco jurídico')
    elif n == 39:
        barras(hoja, 'Radio escolar · una sola cabina para dos equipos', [('Equipo A', 20), ('Equipo B', 20), ('Necesidad total', 40), ('Tiempo disponible', 30)], 'Diez minutos de preparación fuera de cabina', ' min')
    elif n == 40:
        fichas(hoja, 'Dos situaciones que exigen respuestas diferentes', [('Preferencias sobre un cartel', 'Desacuerdo', 'Diálogo voluntario'), ('Temor a represalias', 'Intimidación', 'Protección y ayuda adulta')], 'El temor impide una decisión libre')
    elif n == 41:
        matriz(hoja, 'Uso del local · mapa de actores del caso', ['Interés', 'Atribución'], [('Talleres', ['Horario', 'Proponer']), ('Asociaciones', ['Acceso', 'Representar con aval']), ('Municipio', ['Gestión', 'Administrar el local'])], 'Definir quién puede comprometer cada recurso')
    elif n == 42:
        tramos(hoja, 'Defensoría · 192 casos en octubre de 2026', [('Activos en diálogo', 76), ('Otros activos', 74), ('Latentes', 42)], '76 + 74 = 150 conflictos activos')
    elif n == 43:
        duraciones(hoja, 'Mesa compartida · tarde de estudio', [(25, 'Videollamada'), (30, 'Dibujo')], ['5:00', '5:25', '5:55'], 'Quedan cinco minutos antes de las seis')
    elif n == 44:
        tarjetas(hoja, 'Dos clubes buscan una mediación imparcial', [('🔎', 'Examinar', '¿Quién se beneficia?'), ('💬', 'Consultar', '¿Ambas partes aceptan?'), ('🤝', 'Facilitar', 'Los clubes deciden')], 'Un interés directo puede afectar la confianza')
    elif n == 45:
        tramos(hoja, 'Revista escolar · original de 360 palabras', [('Extensión final', 300), ('Reducción', 60)], 'Acordar el contenido y verificar los créditos')
    elif n == 46:
        duraciones(hoja, 'Losa compartida · setenta minutos en total', [(30, 'Grupo A'), (10, 'Pausa'), (30, 'Grupo B')], ['3:00', '3:30', '3:40', '4:10'], 'Revisar tiempo efectivo tras dos jornadas')
    elif n == 47:
        fichas(hoja, 'Abancay · conciliación extrajudicial simulada', [('Materia', 'Saldo civil', 'Entre adultos'), ('Centro', 'Facilita', 'Diálogo imparcial'), ('Partes', 'Deciden', 'Aceptar o rechazar')], 'Solicitar la audiencia no implica acuerdo')
    elif n == 48:
        matriz(hoja, 'Saldo simulado · dos formas de pagar S/ 600', ['Cuotas', 'Cada una', 'Total'], [('Plan A', ['3', 'S/ 200', 'S/ 600']), ('Plan B', ['2', 'S/ 300', 'S/ 600'])], 'El total coincide y las fechas requieren acuerdo')
    elif n == 49:
        fichas(hoja, 'Acuerdo parcial · tres asuntos económicos', [('Cajas', 'Devolver 12', 'Aceptado'), ('Traslado', 'S/ 80', 'Aceptado'), ('Servicio extra', 'Sin monto', 'Pendiente')], 'Dos puntos resueltos y uno abierto')
    elif n == 50:
        fichas(hoja, 'Primero hay que identificar la materia', [('Saldo civil disponible', 'Evaluar procedencia', 'Centro autorizado'), ('Violencia familiar', 'Protección', 'Ayuda especializada')], 'La protección no se intercambia por dinero')
    elif n == 51:
        matriz(hoja, 'Acuerdos en contextos distintos', ['Facilitación', 'Registro'], [('Mediación', ['Tutora aceptada', 'Acuerdo escolar']), ('Conciliación', ['Persona acreditada', 'Acta conforme a ley'])], 'En los dos ejemplos deciden las partes')
    elif n == 52:
        fichas(hoja, 'Cláusula limitada al envío de cuadernos', [('Diferencia sobre cantidades', 'Dentro del alcance', 'Entrega de cuadernos'), ('Diferencia sobre alquiler', 'Otra relación', 'Revisar por separado')], 'Leer materia y relación jurídica pactadas')
    elif n == 53:
        tarjetas(hoja, 'Arbitraje · dos condiciones para revisar', [('⚖️', 'Independencia', 'Revelar vínculos relevantes'), ('📄', 'Igualdad', 'Oportunidad de responder')], 'Aclarar un vínculo no asegura el acceso a datos')
    elif n == 54:
        tramos(hoja, 'Laudo simulado · completar 120 paquetes', [('Recepción acreditada', 105), ('Entrega pendiente', 15)], 'La decisión notificada obliga a las partes')
    elif n == 55:
        barras(hoja, 'Cuatro cajas a S/ 35 · revisar el producto', [('Total escrito', 150), ('Total correcto', 140)], 'Diferencia de S/ 10 · error de cálculo', ' soles')
    elif n == 56:
        matriz(hoja, '¿Quién decide la salida en cada caso?', ['Tercero', 'Decisión'], [('Negociación', ['Sin facilitador', 'Las partes']), ('Mediación', ['Facilita', 'Las partes']), ('Conciliación', ['Puede proponer', 'Las partes']), ('Arbitraje', ['Tribunal arbitral', 'Laudo vinculante'])], 'Antes de elegir, verificar materia y seguridad')
    else:
        raise ValueError(clave)
    return hoja.out()
