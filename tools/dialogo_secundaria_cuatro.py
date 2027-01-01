"""Diálogo, ciencia y libertad de conciencia en cuarto de secundaria."""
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


def intercambio(hoja):
    titulo(hoja, 'Zaña · el encuentro según el visitante')
    for centro, texto, color in [(129, 'Visitante', azul), (591, 'Familias', morado)]:
        hoja.box(centro - 80, 113, 160, 68, color, 15)
        hoja.text(centro, 155, texto, 23, blanco, w=150)
    hoja.text(360, 97, 'Mensaje que lleva', 21, azul)
    hoja.arrow(225, 124, 492, 124, azul, 5)
    hoja.arrow(492, 170, 225, 170, morado, 5)
    hoja.text(360, 210, 'Aprendizaje que relata', 21, morado)
    hoja.cap('Para conocer otras miradas falta la voz de las familias')


def sanmarkos(hoja):
    titulo(hoja, 'Cajón de sanmarkos · disposición de ámbitos')
    madera = '#935129'
    hoja.box(180, 63, 360, 172, madera, 6)
    for centro in (124, 596):
        hoja.box(centro - 49, 66, 98, 166, '#f9cf92', 7, madera, 3)
        for y in (112, 186):
            for paso in (-1, 1):
                hoja.line(centro - 16, y + paso * 16, centro + 16, y - paso * 16, madera, 3)
            hoja.dot(centro, y, 11, '#ac403b')
    for indice, (nombre, asunto, fondo) in enumerate([('Superior', 'Ámbito divino', '#ddecfe'), ('Inferior', 'Escenas rurales', '#dbf5e8')]):
        y = 71 + 82 * indice
        hoja.box(189, y, 342, 74, fondo, 3)
        hoja.text(360, y + 27, nombre, 19, madera)
        hoja.text(360, y + 56, asunto, 24, tinta)
    hoja.cap('Esquema de lectura de un tipo de retablo ayacuchano')


def confluencia(hoja):
    titulo(hoja, 'Confluencia de dos cursos de agua')
    hoja.text(165, 88, 'Manu', 22, azul)
    hoja.text(528, 88, 'Alto Madre de Dios', 22, morado)
    hoja.arrow(165, 110, 339, 157, azul, 7)
    hoja.arrow(533, 110, 381, 157, morado, 7)
    hoja.dot(360, 163, 10, verde)
    hoja.arrow(360, 163, 360, 223, verde, 7)
    hoja.text(492, 205, 'Madre de Dios', 23, verde)
    hoja.cap('Esquema sin escala · las flechas señalan el flujo')


def franja(hoja):
    titulo(hoja, 'Copal Sacha · cambio de precipitación anual')
    hoja.text(360, 91, 'Escenario centrado en 2050', 21, azul)
    hoja.box(160, 118, 400, 32, '#c8ebdf', 4)
    hoja.line(72, 134, 648, 134, tinta, 3)
    for valor in (-5, 0, 5):
        x = 360 + valor * 40
        hoja.line(x, 112, x, 155, tinta, 3)
        hoja.text(x, 186, {0:'0 %', 5:'+5 %', -5:'−5 %'}[valor], 23, tinta)
    hoja.text(360, 223, 'Intervalo de la leyenda del mapa', 21, verde)
    hoja.cap('La franja anual admite aumentos y disminuciones')


def turnos(hoja):
    titulo(hoja, 'Huamanga · ejemplo de inscripción accesible')
    for i, (hora, condicion, texto, color) in enumerate([('9 a. m.', 'Turno completo', 'Elige otro horario', '#eae1f8'), ('11 a. m.', 'Hay vacantes', 'Puedes elegirlo', '#ddf5e3')]):
        y = 77 + i * 78
        hoja.box(52, y, 616, 64, color, 10)
        hoja.text(125, y + 39, hora, 21, tinta)
        hoja.text(298, y + 39, condicion, 22, tinta)
        hoja.text(535, y + 39, texto, 20, tinta)
    hoja.cap('La indicación se entiende incluso en una copia en gris')


def dialogo_cuatro(clave):
    n = int(clave)
    hoja = Lienzo((n - 1) % 5)
    hoja.box(19, 12, 682, 235, blanco, 18)
    if n == 1:
        fichas(hoja, 'Lima · noviembre de 2026', [('Índice', 'Jueves 12', 'Compilación'), ('Encabezado', 'Jueves 11', 'Página 18'), ('Santa Sede', 'Jueves 12', 'Discurso')], 'La nota editorial conserva la discrepancia')
    elif n == 2:
        comparar(hoja, 'Chiclayo · lectores de la fila delantera', [('Consultados', 10, '10 lectores'), ('Entendieron', 9, '9 de 10')], 10, 'Falta conocer la experiencia de las filas del fondo')
    elif n == 3:
        tramos(hoja, 'Lambayeque · 90 visitas en el registro', [('Visitas únicas', 66), ('12 familias × 2 visitas', 24)], 'Familias distintas · 66 + 12 = 78')
    elif n == 4:
        matriz(hoja, 'Auditorio · subtítulos y precio de entrada', ['Subtítulos', 'Acceso'], [('Zona costosa', ['Disponibles', 'Con apoyo']), ('Otras zonas', ['Ausentes', 'Con barrera'])], 'Comprobar la experiencia en todas las ubicaciones')
    elif n == 5:
        linea(hoja, 'Toribio de Mogrovejo · hechos y memoria', [('1579', 'Nombramiento como arzobispo'), ('1726', 'Canonización'), ('2026', 'Tres siglos después')], 'La conmemoración parte de 1726')
    elif n == 6:
        intercambio(hoja)
    elif n == 7:
        comparar(hoja, 'Rímac · prueba del sistema de solicitudes', [('En papel', 20, '20 registros'), ('Admitidas', 16, '16 de 20'), ('Omitidas', 4, '4 de 20')], 20, 'El programa dejó fuera al 20 % de las solicitudes')
    elif n == 8:
        fichas(hoja, 'Pueblo Libre · tres preguntas al informe', [('¿Quiénes?', '67 grupos', 'Representación'), ('¿Cuántos?', 'Cerca de 400', 'Participantes'), ('¿Qué tema?', 'Juventud', 'Debate')], 'La noticia no aporta un registro de votación')
    elif n == 9:
        linea(hoja, 'Plan de 2026 · el año anterior también cuenta', [('22 nov. 2025', 'Presentación del plan'), ('6 a 8 ene. 2026', 'Asamblea programada'), ('Después', 'Revisión de resultados')], 'La programación debe contrastarse con lo realizado')
    elif n == 10:
        matriz(hoja, 'Biblioteca Nacional · dos noticias de 2026', ['Lugar', 'Etapa'], [('Abril', ['Ocopa', 'Declaratoria']), ('Mayo', ['San Francisco', 'Evaluación'])], 'El reconocimiento de 46 unidades corresponde a Ocopa')
    elif n == 11:
        fichas(hoja, 'Santo Domingo · alcances de la investigación', [('Revisión', '71 unidades', '70 volúmenes'), ('Identificación', '13 ejemplares', 'Con marcas'), ('Restitución', '2 unidades', 'Al convento')], 'Las marcas pertenecían a distintas instituciones')
    elif n == 12:
        matriz(hoja, 'La Quebrada · tres bienes y dos figuras', ['Escultura', 'Pintura'], [('Santa Efigenia', ['1', '1']), ('Del Tránsito', ['1', '0'])], 'Las piezas se conservan en San Luis de Cañete')
    elif n == 13:
        matriz(hoja, 'Nacimiento · dos tradiciones representadas', ['Referencia', 'Recurso'], [('Paita', ['Costa piurana', 'Conchas']), ('Quinua', ['Ayacucho', 'Cerámica'])], 'La exposición familiar de veinte obras es la de Quinua')
    elif n == 14:
        sanmarkos(hoja)
    elif n == 15:
        tarjetas(hoja, 'Genoveva Núñez · una atribución completa', [('✏️', '1984', 'Formación en el taller'), ('🎨', 'Voz propia', 'Color y naturaleza'), ('📚', 'Relatos', 'Historias rurales del Cusco')], 'El aprendizaje en un taller no borra la autoría')
    elif n == 16:
        linea(hoja, 'Huancarpata · fechas anteriores a la declaratoria', [('1668', 'Cofradía de María Magdalena'), ('1670', 'Construcción de la capilla'), ('1750 a 1779', 'Intervenciones posteriores')], 'En 2023 se reconoció el valor patrimonial del conjunto')
    elif n == 17:
        tarjetas(hoja, 'Barranco · acceso al entorno de la Ermita', [('📐', 'Proyecto', 'Rampa prevista'), ('🔎', 'Verificación', 'Obra y trayecto completo'), ('♿', 'Uso', 'Experiencia de visitantes')], 'El diseño documenta una intención de mejora')
    elif n == 18:
        matriz(hoja, 'Roma · celebraciones peruanas de 2026', ['Devoción', 'Actividad'], [('Mayo', ['Virgen de Chapi', 'Veinte años']), ('Octubre', ['Señor de los Milagros', 'Recorrido'])], 'El aniversario recuerda la devoción a Chapi en Roma')
    elif n == 19:
        fichas(hoja, 'Loreto · dos preguntas sobre el agua', [('En la ceremonia', 'Significado', 'Voces locales'), ('En un informe', 'Calidad', 'Datos medidos')], 'Cada pregunta requiere una evidencia apropiada')
    elif n == 20:
        confluencia(hoja)
    elif n == 21:
        barras(hoja, 'Modelo · área de dos bofedales', [('Bofedal A', 60), ('Bofedal B', 60)], 'La extensión no mide la función hídrica', ' ha', 80)
    elif n == 22:
        barras(hoja, 'Nor Yauyos Cochas · miles de soles previstos', [('Carania', 400), ('Tomas', 400), ('Laraos', 400)], 'Total anunciado · S/ 1 200 000', '', 500)
    elif n == 23:
        franja(hoja)
    elif n == 24:
        barras(hoja, 'Ilave · precipitación en noviembre', [('Histórico', 41.5), ('2025', 10.5), ('2026 preliminar', 72.9)], 'La variación cambia al elegir otra referencia', ' mm', 80)
    elif n == 25:
        linea(hoja, 'Dos instituciones ante la incertidumbre', [('Noviembre', 'Senamhi analiza las lluvias'), ('28 dic. 2026', 'Obispos anuncian postergación'), ('Enero 2027', 'Mes previsto para la asamblea')], 'Un cambio de agenda no predice el clima')
    elif n == 26:
        tarjetas(hoja, 'Centro Arenal · alcance de una actividad', [('👥', 'Participación', 'Asistencia a una charla'), ('📜', 'Derecho', 'Conocimiento colectivo'), ('🔎', 'Otro uso', 'Verificar autorización')], 'La asistencia no acredita permiso de uso posterior')
    elif n == 27:
        tramos(hoja, 'Rioja · dieciocho preguntas recibidas', [('Respondidas', 12), ('Pendientes', 6)], 'Los 30 ejemplares distribuidos son otro indicador')
    elif n == 28:
        matriz(hoja, 'Trujillo · revisión de un anuncio radial', ['Estado', 'Edición'], [('Domingo', ['Confirmado', 'Publicar fecha']), ('Lugar', ['Pendiente', 'Esperar aviso']), ('Voz', ['Sin verificar', 'Evitar atribución'])], 'La confirmación de la feria no garantiza la sede')
    elif n == 29:
        matriz(hoja, 'Chiclayo · comprobar una frase atribuida', ['En el pasaje', 'Decisión'], [('Bien común', ['Sí consta', 'Parafrasear']), ('Tres colores', ['Sin respaldo', 'Retirar la cita'])], 'La propuesta de aula puede rotularse como propia')
    elif n == 30:
        tarjetas(hoja, 'Ayacucho · estudiar la simetría de una alfombra', [('🔎', 'Propósito', 'Reconocer el patrón'), ('✏️', 'Alternativa', 'Dibujo de las formas'), ('📷', 'Privacidad', 'Omitir rostros y nombres')], 'La geometría puede explicarse sin exponer personas')
    elif n == 31:
        matriz(hoja, 'Tres piezas para una muestra sobre Chapi', ['Procedencia', 'Alcance'], [('Fotografía', ['Arequipa', 'Escena local']), ('Noticia', ['Roma', 'Acto descrito']), ('Dibujo', ['Aula', 'Recreación'])], 'El rótulo conserva el contexto de cada pieza')
    elif n == 32:
        fichas(hoja, 'Una evaluación respetuosa de la conciencia', [('Conexión', '40 minutos', 'Tiempo registrado'), ('Trabajo', '2 argumentos', 'Texto en papel'), ('Creencias', 'Ámbito privado', 'Sin calificación')], 'La rúbrica puede evaluar razones y evidencias')
    elif n == 33:
        comparar(hoja, 'Programa de aula · opciones de participación', [('Actos', 6, '6 en total'), ('Con alternativa', 4, '4 de 6'), ('Por revisar', 2, '2 de 6')], 6, 'Se revisan las opciones ofrecidas y se cuida la reserva')
    elif n == 34:
        barras(hoja, 'Cusco · consultas en una revisión de aula', [('Por grupos', 24), ('En conjunto', 6)], '18 consultas de diferencia · gasto de agua desconocido')
    elif n == 35:
        turnos(hoja)
    elif n == 36:
        linea(hoja, 'Un tutor digital que acompaña la reflexión', [('Lectura', 'Fundamentar una interpretación'), ('Diálogo', 'Examinar una objeción'), ('Revisión', 'Mejorar el argumento propio')], 'Se evalúa el razonamiento con respeto a la conciencia')
    elif n == 37:
        fichas(hoja, 'Lima · tres reuniones con fines distintos', [('Ecuménica', 'Unidad cristiana', 'Entre cristianos'), ('Interreligiosa', 'Diálogo', 'Varias religiones'), ('Vecinal', 'Accesibilidad', 'Abierta a todos')], 'El propósito y los participantes orientan el título')
    elif n == 38:
        matriz(hoja, 'CONEP · el alcance de un directorio', ['Filial', 'Apoyo al taller'], [('Junín', ['En el directorio', 'Sin verificar']), ('Ucayali', ['En el directorio', 'Sin verificar'])], 'Una filial no expresa la opinión de toda una región')
    elif n == 39:
        matriz(hoja, 'Feria interreligiosa · participantes y fuentes', ['Participación', 'Voz propia'], [('Sotoshu', ['Documentada', 'Por consultar']), ('Soka Gakkai', ['Documentada', 'Por consultar'])], 'Una reflexión católica se atribuye a su fuente')
    elif n == 40:
        fichas(hoja, 'Una jornada por la paz con ingreso libre', [('Expresión religiosa', 'Oración voluntaria', 'Elección personal'), ('Espacio cívico', 'Mesa abierta', 'Ingreso directo'), ('Compromiso', 'Acuerdo', 'Adhesión expresa')], 'La participación en la mesa no requiere asistir al rito')
    elif n == 41:
        matriz(hoja, 'Midis · cooperación en 2026', ['Documento', 'Alcance'], [('Febrero', ['Nota de reunión', 'Coordinación']), ('Julio', ['Convenio PAIS', '22 regiones'])], 'La ejecución se verifica con informes posteriores')
    elif n == 42:
        tarjetas(hoja, 'Señor de los Milagros · alcance del fallo', [('📜', 'Ley 29602', 'Símbolo popular'), ('🏛️', 'Laicidad', 'Arraigo cultural'), ('⚖️', 'Elección', 'Libertad para abstenerse')], 'La declaración reconoce una expresión religiosa')
    elif n == 43:
        matriz(hoja, 'Una bonificación que genera presión', ['Desempeño', 'Bono del caso'], [('Participa', ['Equivalente', '2 puntos']), ('Se abstiene', ['Equivalente', '0 puntos'])], 'Caso ficticio · el criterio añadido produce desigualdad')
    elif n == 44:
        matriz(hoja, 'Asistencia espiritual · dos pedidos en 2007', ['Decisión', 'Alcance'], [('Visita', ['Fundada', 'Resolver pedido']), ('Traslado', ['Infundada', 'No concedido'])], 'Falta un registro posterior para acreditar la visita')
    elif n == 45:
        fichas(hoja, 'Despedida digna · dos barreras opuestas', [('Impedir', 'Rito elegido', 'Se bloquea'), ('Imponer', 'Rito no pedido', 'Se exige'), ('Respetar', 'Elección libre', 'Con o sin rito')], 'La posibilidad de elegir protege la diversidad')
    elif n == 46:
        matriz(hoja, 'Biblioteca · del diagnóstico al nuevo turno', ['Jornada escolar', 'Tarde'], [('Libros', ['Disponibles', 'Mismos libros']), ('Local', ['Turno inicial', 'Turno propuesto']), ('Acceso', ['Cruce de horario', 'Por evaluar'])], 'La propuesta de las familias cambia el plan')
    elif n == 47:
        tarjetas(hoja, 'Jornada abierta · una red con tres actores', [('🏠', 'Una sede', 'Presta el local'), ('📝', 'Otra sede', 'Adapta las guías'), ('🏛️', 'Municipalidad', 'Resuelve el trámite')], 'Cada participante aporta algo distinto')
    elif n == 48:
        linea(hoja, 'Perú · tres encuentros de 2026', [('16 nov.', 'Visita papal en el Callao'), ('2 a 10 dic.', 'Donaciones de la asociación'), ('11 a 17 dic.', 'Celebraciones en el centro Jinnai')], 'Las fuentes muestran cuidado y participación cultural')
    elif n == 49:
        fichas(hoja, 'Feria · condiciones de atención autónoma', [('Información', 'Letra grande', 'Legibilidad'), ('Mostrador', 'Espacio libre', 'Aproximación'), ('Decisiones', 'Voz de usuarios', 'Participación')], 'Un aporte material inicia una revisión más amplia')
    elif n == 50:
        linea(hoja, 'Huancayo · lo informado en mayo de 2023', [('Graduación', 'Exclusión por deuda familiar'), ('Indecopi', 'Sanción en primera instancia'), ('Apelación', 'Resultado por verificar')], 'El informe describe una actuación concreta')
    elif n == 51:
        fichas(hoja, 'PIAS · balance del Midis en 2026', [('11 plataformas', '31 campañas', '308 comunidades'), ('Atenciones', 'Más de 1,6 millones', 'Prestaciones'), ('Personas', 'Más de cien mil', 'Usuarios')], 'Loreto, Ucayali y Puno · una persona puede recibir varias')
    elif n == 52:
        fichas(hoja, 'Libros Viajeros · balance de la BNP en 2026', [('Alcance', '6081', 'Personas'), ('Presencia', '9', 'Regiones'), ('Coordinación', '12', 'Tambos del Midis')], 'Falta conocer cómo participan en la selección de libros')
    elif n == 53:
        linea(hoja, 'San Gabán · alcances del apoyo en 2026', [('22 dic.', 'Convocatoria por dos regiones'), ('28 dic.', 'Noticia de ayuda en San Gabán'), ('Después', 'Necesidades por revisar')], 'Las fechas corresponden a las noticias de diciembre')
    elif n == 54:
        barras(hoja, 'Asamblea · proporción de propuestas respondidas', [('Papel · 18 de 30', 60), ('Digital · 32 de 40', 80)], 'La brecha es de 20 puntos porcentuales', ' %', 100)
    else:
        raise ValueError(clave)
    return hoja.out()
