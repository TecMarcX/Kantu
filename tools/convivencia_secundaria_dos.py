"""Esquemas para contrastar casos, analizar planos y ensayar acuerdos de convivencia."""

from figures import SVG as Lienzo, drawicon as pictograma
from figures import ink as tinta, blue as azul, mint as verde, violet as morado, white as blanco, gray as gris

_tonos = (azul, verde, morado)
_fondos = ('#e2edff', '#d8f5ed', '#f0eaff')
_aviso = '#97501a'
_claro = '#fff0c8'


def _titulo(lienzo, texto):
    lienzo.text(360, 50, texto, 26, tinta, w=625)


def _tarjetas(lienzo, titulo, datos, pie):
    _titulo(lienzo, titulo)
    paso = 646 / len(datos)
    for i, (icono, rotulo, detalle) in enumerate(datos):
        x = 37 + paso * (i + .5)
        lienzo.box(x - paso / 2 + 5, 66, paso - 10, 165, _fondos[i], 14)
        pictograma(lienzo, x, 99, icono, 46)
        lienzo.text(x, 154, rotulo, 22, _tonos[i], w=paso - 26)
        lienzo.lines(x, 193, detalle, w=paso - 25, h=60, sz=21, n=3)
    lienzo.cap(pie)


def _comparar(lienzo, titulo, datos, base, pie):
    _titulo(lienzo, titulo)
    for i, (rotulo, valor, frase) in enumerate(datos):
        y = 64 + (i + .5) * (169 / len(datos))
        lienzo.text(195, y + 7, rotulo, 21, tinta, w=156, align='end')
        for j in range(base):
            paso = 289 / base
            lienzo.box(213 + paso * j, y - 17, paso - 3, 34, _tonos[i] if j < valor else '#dee6ed', 3)
        lienzo.text(519, y + 7, frase, 21, _tonos[i], w=158, align='start')
    lienzo.cap(pie)


def _duraciones(lienzo, titulo, lapsos, marcas, pie):
    _titulo(lienzo, titulo)
    paso = 568 / sum(duracion for duracion, _ in lapsos)
    x = 76
    for i, (duracion, nombre) in enumerate(lapsos):
        ancho = duracion * paso
        lienzo.text(x, 99, marcas[i], 20, tinta)
        lienzo.box(x, 112, ancho - 2, 49, _tonos[i], 3)
        lienzo.text(x + ancho / 2, 145, f'{duracion} min', 23, blanco, w=ancho - 11)
        lienzo.lines(x + ancho / 2, 198, nombre, w=ancho - 3, h=63, sz=21, n=2)
        x += ancho
    lienzo.text(x, 99, marcas[-1], 20, tinta)
    lienzo.cap(pie)


def _personas(lienzo, x, y, cantidad, color):
    for i in range(cantidad):
        cx = x + i * 39
        lienzo.dot(cx, y - 13, 8, color)
        lienzo.box(cx - 12, y - 2, 24, 23, color, 7)


def _planos(lienzo, n):
    if n == 22:
        _titulo(lienzo, 'Feria simulada · dos turnos separados en el patio')
        for i in range(2):
            x = 53 + 317 * i
            lienzo.box(x, 65, 295, 100, _fondos[i], 11)
            lienzo.text(x + 148, 92, 'Turno ' + str(i + 1) + ' · 15 de 20', 22, _tonos[i])
            for j in range(20):
                lienzo.dot(x + 28 + j % 10 * 26, 115 + j // 10 * 28, 10, _tonos[i] if j < 15 else blanco)
        lienzo.box(53, 174, 612, 56, '#e6edef', 7)
        lienzo.arrow(84, 202, 204, 202, verde, 5)
        lienzo.text(357, 210, 'Vereda libre', 23, tinta)
        lienzo.arrow(516, 202, 637, 202, verde, 5)
        lienzo.cap('15 + 15 = 30 visitantes · un punto por lugar')
    elif n == 23:
        _titulo(lienzo, 'Viñeta de aula · la indicación peatonal es de espera')
        lienzo.box(265, 65, 191, 165, gris, 4)
        for j in range(6):
            lienzo.box(276 + 29 * j, 120, 18, 78, blanco, 2)
        lienzo.box(177, 69, 79, 42, '#ad3434', 7)
        lienzo.text(216, 97, 'ROJO', 20, blanco)
        _personas(lienzo, 119, 155, 4, azul)
        _personas(lienzo, 492, 155, 3, verde)
        lienzo.text(150, 215, 'Esperan con su adulto', 19, azul, w=205)
        lienzo.text(570, 215, 'Ya cruzaron', 20, verde)
        lienzo.cap('El grupo que espera no corre para alcanzar al otro')
    elif n == 24:
        _titulo(lienzo, 'Planos ficticios · intercambio de franjas')
        for i, etapa in enumerate(('Inicial', 'Posterior')):
            x = 43 + i * 321
            lienzo.text(x + 150, 87, etapa, 22, tinta)
            for j in range(2):
                y = 98 + 66 * j
                uso = (i + j) % 2
                lienzo.box(x, y, 304, 57, _fondos[uso], 8)
                lienzo.text(x + 27, y + 36, 'AB'[j], 22, tinta)
                pictograma(lienzo, x + 83, y + 29, ('🚶', '🚲')[uso], 42)
                lienzo.text(x + 202, y + 36, ('Peatones', 'Ciclovía')[uso], 23, _tonos[uso])
        lienzo.cap('Comprobar la función de cada zona y su vigencia')
    elif n == 25:
        _titulo(lienzo, 'Paradero de papel · zonas de espera y descenso')
        lienzo.box(64, 64, 591, 56, azul, 10)
        lienzo.text(248, 101, 'Bus detenido', 24, blanco)
        lienzo.box(507, 76, 115, 44, _fondos[0], 5)
        lienzo.text(565, 104, 'Puerta', 18, tinta)
        lienzo.box(64, 129, 591, 106, '#e6edef', 9)
        _personas(lienzo, 108, 163, 6, morado)
        lienzo.text(208, 219, 'Espera lateral', 21, morado)
        lienzo.arrow(565, 125, 565, 203, verde, 6)
        lienzo.text(448, 181, 'Descenso', 20, verde)
        lienzo.cap('Dejar libre la salida antes de abordar')
    elif n == 26:
        _titulo(lienzo, 'Ruta simulada · comprobar los tres tramos')
        for i, etiqueta in enumerate(('Entrada', 'Piso táctil', 'Rampa')):
            lienzo.text(221 + i * 174, 86, etiqueta, 19, tinta)
        for i in range(2):
            y = 98 + 72 * i
            lienzo.text(88, y + 32, ('Antes', 'Ajuste')[i], 20, tinta)
            lienzo.box(138, y, 514, 53, _fondos[1], 8)
            lienzo.arrow(160, y + 25, 622, y + 25, verde, 5)
            for j in range(7):
                lienzo.box(317 + j * 23, y + 6, 13, 41, '#e8ac33', 3)
            if i == 0:
                lienzo.box(306, y, 176, 53, _aviso, 6)
                lienzo.text(394, y + 35, 'Exhibidor', 21, blanco)
        lienzo.cap('Un solo obstáculo puede cortar la ruta accesible')
    elif n == 33:
        _titulo(lienzo, 'Doce minutos para presentar dos planes')
        for i, (etiqueta, a) in enumerate((('Por portavoz', 9), ('Por equipo', 6))):
            y = 79 + 81 * i
            lienzo.text(123, y + 35, etiqueta, 22, tinta, w=153)
            for j, (inicio, duracion) in enumerate(((0, a), (a, 12 - a))):
                x = 216 + inicio * 38
                ancho = duracion * 38
                lienzo.box(x, y, ancho - 2, 55, _tonos[j], 4)
                lienzo.text(x + ancho / 2, y + 36, 'AB'[j] + f' · {duracion} min', 22, blanco, w=ancho - 10)
        lienzo.cap('A tiene tres portavoces y B uno')
    elif n == 39:
        _titulo(lienzo, 'Una sala y dos ensayos · minutos')
        for i, (rotulo, tramos) in enumerate((('Solicitan', (25, 25)), ('Alternativa', (20, 20)))):
            y = 85 + 70 * i
            x = 166
            lienzo.text(97, y + 28, rotulo, 19, tinta, w=122)
            for j, largo in enumerate(tramos):
                lienzo.box(x, y, 10 * largo - 2, 41, _tonos[j], 2)
                lienzo.text(x + 5 * largo, y + 28, 'AB'[j] + f' · {largo}', 22, blanco)
                x += largo * 10
        lienzo.line(566, 63, 566, 84, _aviso, 4)
        lienzo.line(566, 127, 566, 210, _aviso, 4)
        lienzo.text(561, 230, 'Límite de 40 min', 20, _aviso)
        lienzo.cap('La primera propuesta invade 10 min del club')
    else:
        raise ValueError(f'Sin esquema para {n}')


def convivencia_dos(clave):
    """Los croquis y tiempos corresponden a los casos imaginarios de segundo."""
    n = int(clave)
    lienzo = Lienzo((n + 1) % 5)
    lienzo.box(19, 12, 682, 236, blanco, 18)
    tarjetas = {
        1: ('Una exposición en Huamanga', [('🗂️', 'Suposición', 'Elegir por apellido'), ('📍', 'Interés común', 'Investigar caminos'), ('🗺️', 'Oportunidad', 'Compartir los mapas')], 'El apellido no demuestra una especialidad'),
        2: ('Aplicar el mismo criterio en un foro', [('🎙️', 'Andrés', 'Un pedido de turno y ninguna interrupción.'), ('🎙️', 'Sara', 'Un pedido de turno y ninguna interrupción.')], 'Ambos respetaron el turno de la otra persona'),
        3: ('Una biblioteca sonora entre generaciones', [('🧓', 'Invitación', '¿Qué te gustaría aportar?'), ('🎛️', 'Opciones', 'Narrar, editar o revisar.'), ('🤝', 'Apoyo', 'A elección de quien participa.')], 'La edad no define el papel de cada participante'),
        4: ('Una observación sobre el servicio de consulta', [('🕒', 'A las tres', 'Termina el taller.'), ('📚', 'A las tres', 'Cierra la sala.'), ('📋', 'Revisión', '¿Hay otro turno con atención?')], 'Considerar el dato y explicar la respuesta'),
        5: ('Cine accesible · dos pistas de un relato inventado', [('✉️', 'Se ve una carta', 'La audiodescripción narra el gesto.'), ('🚌', 'Se oye partir un bus', 'El subtítulo descriptivo indica el sonido.')], 'La interpretación queda en manos del público'),
        6: ('Una entrada después de la pausa', [('🔊', 'Indicación oral', 'Se anuncia el turno.'), ('🔷', 'Indicación visual', 'Se muestra un símbolo.')], 'Elegir o combinar apoyos para la misma tarea'),
        7: ('Interrumpir la difusión de una humillación', [('📱', 'Detener', 'No reenviar el video.'), ('🛡️', 'Proteger', 'Pedir ayuda adulta en privado.'), ('🤝', 'Acompañar', 'Evitar una exposición pública.')], 'La atención le corresponde a la escuela'),
        8: ('Una silla deteriorada en la biblioteca', [('🪑', 'Lo observado', 'La silla está rota.'), ('🔍', 'Lo desconocido', 'Cómo se dañó.'), ('💬', 'Deber de cuidado', 'Evitar su uso y avisar al personal.')], 'Informar el problema sin acusar'),
        9: ('Una publicación con quince referentes afroperuanos', [('📗', 'Selección', 'Trayectorias de distintos ámbitos.'), ('💬', 'Conversación', '¿Qué aporte quieres investigar?')], 'Una biografía no representa a todo un pueblo'),
        10: ('Marinera · dos voces imaginarias', [('🏡', 'Una experiencia', 'Aprendí en encuentros familiares.'), ('💃', 'Otra experiencia', 'Aprendí en un taller.')], 'Las dos formas de aprender pueden coexistir'),
        11: ('Huacón de Mito · dos fuentes complementarias', [('🎭', 'Museo de la PUCP', 'La máscara es de madera de aliso.'), ('📍', 'Ministerio de Cultura', 'Mito, provincia de Concepción, Junín.')], 'La comunidad aporta el sentido de la celebración'),
        12: ('Noticias de carnaval en el Perú', [('🗞️', 'Iquitos · 2023', 'La nota informa una declaratoria patrimonial.'), ('🏘️', 'Cantagallo · 2026', 'El anuncio invita a un festival intercultural.')], 'Dos lugares, dos fechas y dos propósitos'),
        13: ('El crédito de una obra textil', [('🧵', 'Creación', '¿Quién realizó la pieza?'), ('📷', 'Fotografía', '¿Quién captó la imagen?'), ('📚', 'Verificación', '¿Qué registra el catálogo?')], 'Una atribución debe identificar la obra concreta'),
        16: ('Participar en una actividad de registro', [('📔', 'Meta común', 'Comparar datos.'), ('📄', 'Soportes', 'Hojas o tablero compartido.'), ('🤝', 'Acceso', 'Todas las personas registran.')], 'La meta no exige una compra individual'),
        17: ('Revisar una norma antes de su aprobación', [('📝', 'Borrador', 'Consultas los viernes.'), ('⚠️', 'Observación', '¿Y las urgencias?'), ('💬', 'Ajuste', 'Pedir ayuda sin demora.')], 'El aula revisa la propuesta con tutoría'),
        18: ('Un archivo de fichas que perdió su orden', [('🗂️', 'Reparación', 'Reordenar con apoyo y comprender el criterio.'), ('📖', 'Prevención general', 'Mostrar el procedimiento a todo el salón.')], 'Proteger la dignidad en cada etapa'),
        19: ('Cambio aprobado · jueves desde la semana 5', [('📃', 'Cartel', 'Día e inicio correctos.'), ('🔊', 'Audio', 'Cambiar el viernes por jueves.'), ('📋', 'Hoja', 'Agregar la semana de inicio.')], 'La misma norma debe orientar en cada formato'),
        21: ('Dos responsabilidades frente al colegio', [('🏫', 'Escuela', 'Ordenar la espera dentro del patio.'), ('🚦', 'Autoridad vial', 'Evaluar una señal oficial en la vía pública.')], 'La clase puede proponer y pedir evaluación'),
        27: ('El trayecto requiere confirmación oficial', [('📰', 'Captura antigua', 'Falta comprobar la vigencia.'), ('💬', 'Mensaje reciente', 'Falta identificar la fuente.')], 'Esperar en un lugar seguro con el adulto responsable'),
        29: ('Cómo facilitar la elección de un titular', [('📰', 'Dos autores', 'Plantean sus motivos.'), ('💬', 'Mediadora', 'Organiza los turnos.'), ('🤝', 'Dos autores', 'Evalúan las opciones.')], 'La mediadora no impone el titular'),
        30: ('Decisiones independientes', [('💬', 'Comenzar', '¿Aceptan conversar?'), ('📋', 'Examinar', '¿Quieren revisar esta idea?'), ('✍️', 'Acordar', '¿Aceptan el compromiso?')], 'Aceptar dialogar no obliga a firmar'),
        31: ('Una vitrina y un interés directo', [('🗃️', 'Resultado posible', 'El club de la mediadora recibiría más espacio.'), ('🔁', 'Relevo', 'Buscar a alguien sin beneficio propio.')], 'Declarar el interés protege la confianza'),
        32: ('Límites de la reserva ante un riesgo', [('🔒', 'Privacidad', 'No difundir rumores.'), ('🛑', 'Temor', 'Detener la mediación.'), ('🛡️', 'Protección', 'Acudir a un adulto seguro.')], 'La ayuda no debe esperar al fin de la reunión'),
        34: ('Una pausa admite más de una explicación', [('👀', 'Se observa', 'Jorge mira la hoja.'), ('💭', 'Se supone', 'Quizás está molesto.'), ('💬', 'Él aclara', 'Revisa un dato.')], 'Corregir la interpretación antes de continuar'),
        35: ('Dos versiones de una invitación', [('❓', 'Pregunta con acusación', '¿Por qué borraste mi corrección?'), ('🔎', 'Pregunta de verificación', '¿Qué versión usaste para preparar el texto?')], 'Consultar el documento común y su fecha'),
        36: ('Organizar una agenda de ensayo', [('🎭', 'Pueden negociar', 'El reparto del guion en el tiempo disponible.'), ('🏫', 'Requiere consulta', 'Una ampliación del horario escolar.')], 'Un pedido de permiso no equivale a una autorización'),
        40: ('Un cierre parcial de la conversación', [('🏷️', 'Aceptado', 'Rotular el martes.'), ('🗣️', 'Aceptado', 'Consultar el espacio.'), ('⏳', 'Pendiente', 'Exhibir el viernes.')], 'Confirmar tareas sin anunciar una fecha no acordada'),
    }
    comparaciones = {
        14: ('Encuentro ficticio · una casilla por mesa', [('Instaladas', 8, '8 mesas'), ('Con diálogo', 5, '5 de 8'), ('Con devolución', 3, '3 de 8')], 8, 'Tres mesas completaron la devolución'),
        15: ('Cambios de hora con obstrucciones · caso simulado', [('Con reparto', 6, '6 de 8 · 75 %'), ('Sin reparto', 1, '1 de 8 · 12,5 %')], 8, 'La coincidencia orienta la revisión del reparto'),
        20: ('Acceso al taller · cada casilla representa un estudiante', [('Lunes', 16, '16 de 20'), ('Martes', 20, '20 de 20')], 20, 'Llegaron puntuales 16 de 20 en ambas jornadas'),
        28: ('Jornadas simuladas con la ruta libre', [('A · 6 minutos', 7, '7 de 10 días'), ('B · 8 minutos', 10, '10 de 10 días')], 10, 'Conservar el paso libre antes de valorar la rapidez'),
    }
    if n in tarjetas:
        _tarjetas(lienzo, *tarjetas[n])
    elif n in comparaciones:
        _comparar(lienzo, *comparaciones[n])
    elif n == 37:
        _duraciones(lienzo, 'Una sesión de quince minutos', [(8, 'Conversación'), (2, 'Pausa'), (5, 'Posible retorno')], ['0', '8', '10', '15'], 'Confirmar si ambas partes desean continuar')
    elif n == 38:
        _duraciones(lienzo, 'Una mesa disponible desde las diez', [(8, 'Fotografiar maquetas'), (4, 'Guardar'), (3, 'Margen')], ['10:00', '10:08', '10:12', '10:15'], 'La mesa se desocupa tres minutos antes del límite')
    else:
        _planos(lienzo, n)
    return lienzo.out()
