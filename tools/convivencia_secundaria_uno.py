"""Apoyos originales para analizar situaciones ficticias de convivencia escolar."""

from figures import SVG as Lienzo, ink as tinta, blue as azul, mint as verde
from figures import violet as morado, white as blanco, gray as gris


def _contraste(lienzo, titulo, izquierda, derecha, cierre):
    lienzo.text(360, 49, titulo, 29)
    for indice, (etiqueta, detalle) in enumerate((izquierda, derecha)):
        centro = 192 + 336 * indice
        color = (azul, verde)[indice]
        lienzo.box(centro - 155, 66, 310, 166, ('#e2edff', '#d8f5ed')[indice], 16)
        lienzo.box(centro - 155, 66, 310, 44, color, 14)
        lienzo.text(centro, 96, etiqueta, 24, blanco, w=278)
        lienzo.lines(centro, 171, detalle, w=279, h=106, sz=25, n=3)
    lienzo.cap(cierre)


def _secuencia(lienzo, titulo, partes, cierre):
    lienzo.text(360, 53, titulo, 29)
    for indice, (accion, frase) in enumerate(partes):
        centro = 144 + 216 * indice
        color = (azul, morado, verde)[indice]
        lienzo.dot(centro, 96, 23, color)
        lienzo.text(centro, 104, indice + 1, 24, blanco)
        if indice < 2:
            lienzo.arrow(centro + 43, 96, centro + 173, 96, gris, 4)
        lienzo.text(centro, 153, accion, 24, color, w=203)
        lienzo.lines(centro, 197, frase, w=202, h=66, sz=22, n=2)
    lienzo.cap(cierre)


def _franja(lienzo, y, partes):
    total = sum(cantidad for cantidad, _, _ in partes)
    x = 47
    for cantidad, texto, color in partes:
        ancho = 626 * cantidad / total
        lienzo.box(x, y, ancho, 42, color, 0)
        lienzo.text(x + ancho / 2, y + 29, texto, 23, blanco, w=ancho - 8)
        x += ancho


def convivencia_uno(clave):
    """El ejemplo resuelto de cada ficha determina las cifras y las frases."""
    numero = int(clave)
    lienzo = Lienzo(numero % 5)
    lienzo.box(17, 12, 686, 236, blanco, 18)
    contrastes = {
        1: ('Revisar una cifra del afiche',
            ('Observación', 'No encuentro la fuente de esta cifra.'),
            ('Pregunta', '¿Podemos añadir la fuente y el año?'),
            'El comentario se refiere al trabajo.'),
        4: ('¿Qué uso se autorizó?',
            ('Equipo de biblioteca', 'Lectura del relato en el grupo acordado.'),
            ('Feria escolar', 'La exhibición pública requiere otra consulta.'),
            'Cambiar el público cambia el alcance.'),
        9: ('Una voz para la radio escolar',
            ('Criterio a descartar', 'Hablar con el mismo acento que el jurado.'),
            ('Criterio pertinente', 'Los oyentes identifican la fecha y el lugar.'),
            'Comprobar qué entendió la audiencia.'),
        12: ('El alcance del mural',
             ('Selección', 'Seis trayectorias afroperuanas en el deporte.'),
             ('Título posible', 'Deportistas afroperuanos y sus aportes'),
             'Un tema más amplio exige otras fuentes.'),
        17: ('Dos expresiones de Semana Santa',
             ('Ayacucho', 'La cerería emplea figuras de cera.'),
             ('Junín', 'La Maqtada se expresa en una danza.'),
             'Coinciden en la ocasión y difieren en el medio.'),
        19: ('Un pasillo por donde todos puedan pasar',
             ('Lema general', 'Sean considerados.'),
             ('Acción concreta', 'Al entrar, dejamos las mochilas en su lugar.'),
             '¿Alcanza el espacio y queda libre el paso?'),
        25: ('Las condiciones del diálogo cambian',
             ('Hay desacuerdo', 'Ambos equipos pueden explicar su propuesta.'),
             ('Aparece una amenaza', 'Detener la negociación y pedir ayuda adulta.'),
             'La seguridad tiene prioridad.'),
        26: ('Dos necesidades detrás del mismo pedido',
             ('Extender un plano', 'Probar si cabe sobre las dos mesas del fondo.'),
             ('Comparar colores', 'Usar la mesa que recibe luz de la ventana.'),
             'Verificar con ambos equipos si les sirve.'),
        27: ('Martes a las diez, ¿quién tiene la reserva?',
             ('Horario provisional', 'El primer aviso asignó el turno al equipo A.'),
             ('Horario definitivo', 'La actualización indica que le toca al equipo B.'),
             'Consultar el cambio con el responsable.'),
        29: ('Una preocupación por el ensayo',
             ('Lo que se dijo', 'Aún no practicamos la explicación del mapa.'),
             ('Pregunta de control', '¿Te preocupa que falte tiempo para ensayar?'),
             'Confirmar antes de suponer que se retira el mapa.'),
        31: ('Un intercambio sujeto a confirmación',
             ('Propuesta', 'Cambiar el turno del martes por el jueves.'),
             ('Condición', 'Que el profesor confirme el proyector.'),
             'Falta que ambos acepten y se valide el cambio.'),
        32: ('Una guía para la feria escolar',
             ('Edición', 'Revisar los doce títulos para el martes.'),
             ('Diseño', 'Ordenar las doce ilustraciones para el martes.'),
             'Al cierre del martes, cotejar los doce pares.'),
        35: ('Comunicar lo ocurrido en privado',
             ('Dato directo', 'Escuché una amenaza al terminar el taller.'),
             ('Límite de lo que sé', 'Desconozco el motivo de lo que ocurrió.'),
             'Pedir ayuda adulta ahora, sin investigar por cuenta propia.'),
        36: ('Después de pedir ayuda',
             ('Señal a atender', 'La estudiante todavía siente temor.'),
             ('Seguimiento', 'Pedir a un adulto seguro que revise la protección.'),
             'Evitar reuniones o disculpas forzadas.'),
    }
    secuencias = {
        7: ('Cómo se llegó a una exclusión',
            [('Estereotipo', 'Generalizar por origen'), ('Prejuicio', 'Suponer que fallará'), ('Discriminación', 'Negarle el turno')],
            'Revisar la decisión y restituir el turno.'),
        23: ('Reparar el desorden en los préstamos',
             [('Escuchar', 'Aclarar lo ocurrido'), ('Reordenar', 'Con apoyo docente'), ('Comprobar', '¿Funciona el servicio?')],
             'Reparar y prevenir sin humillar.'),
        28: ('Encontrar una alternativa para la muestra',
             [('Hecho', 'Fotos ordenadas por color'), ('Efecto', 'Pierdo el orden de las fechas'), ('Pedido', '¿Podemos numerarlas?')],
             'Ensayar el relato con la nueva numeración.'),
    }
    if numero in contrastes:
        _contraste(lienzo, *contrastes[numero])
    elif numero in secuencias:
        _secuencia(lienzo, *secuencias[numero])
    elif numero == 13:
        lienzo.text(360, 54, 'Veinte minutos para dos colegios', 29)
        lienzo.text(360, 96, 'Cada colegio presenta 6 minutos y pregunta 3.', 23, gris)
        _franja(lienzo, 119, [(6, 'A · 6', azul), (3, 'A · 3', morado), (6, 'B · 6', azul),
                              (3, 'B · 3', morado), (2, '2', verde)])
        for x, texto, color in [(124, 'Presentación', azul), (362, 'Preguntas', morado), (579, 'Cierre', verde)]:
            lienzo.dot(x - 72, 204, 9, color)
            lienzo.text(x + 17, 212, texto, 22, color)
        lienzo.cap('9 min por colegio y 2 min de cierre común.')
    elif numero == 18:
        lienzo.text(360, 49, '¿Cuántas personas juegan en ocho rondas?', 27)
        for fila, rondas in enumerate([1, 2]):
            color = (azul, verde)[fila]
            y = 70 + 87 * fila
            lienzo.text(110, y + 37, ('A', 'B')[fila], 24, color)
            for turno in range(8 // rondas):
                ancho = 64 * rondas
                x = 154 + turno * ancho
                lienzo.box(x, y, ancho - 5, 55, color, 10)
                lienzo.text(x + (ancho - 5) / 2, y + 37, turno + 1, 25, blanco)
        lienzo.cap('Cada bloque representa a una persona distinta.')
    elif numero == 21:
        lienzo.text(360, 53, '¿Qué sabemos de treinta estudiantes?', 28)
        for indice in range(30):
            lienzo.dot(73 + (indice % 15) * 41, 95 + indice // 15 * 49, 15,
                       azul if indice < 22 else blanco, azul, 2)
        lienzo.text(360, 195, '22 a favor de la restricción', 25, azul)
        lienzo.text(360, 226, '8 sin posición especificada', 22, gris)
        lienzo.cap('La mayoría no anula el derecho a opinar.')
    elif numero == 24:
        for fila, (tarde, total) in enumerate([(6, 20), (4, 40)]):
            y = 55 + 105 * fila
            lienzo.text(360, y, ('Antes' if fila == 0 else 'Después') + f' · {tarde} atrasos de {total} préstamos', 26)
            _franja(lienzo, y + 16, [(tarde, f'{tarde * 100 // total} %', morado),
                                    (total - tarde, 'A tiempo', verde)])
        lienzo.cap('La tasa de atraso bajó 20 puntos porcentuales.')
    elif numero == 30:
        lienzo.text(360, 47, 'Mínimos de uso de la grabadora', 27)
        lienzo.text(360, 79, 'Relato de 12 min y efectos de 8 min', 22, gris)
        for fila, relato in enumerate([10, 12, 14]):
            _franja(lienzo, 91 + fila * 50, [(relato, f'Relato · {relato}', verde if relato >= 12 else morado),
                                           (20 - relato, f'Efectos · {20 - relato}', verde if 20 - relato >= 8 else morado)])
        lienzo.cap('Solo con 12 y 8 se cubren los dos mínimos.')
    elif numero == 33:
        lienzo.text(360, 46, 'La sala está disponible durante 30 minutos', 27)
        lienzo.text(360, 94, 'Antes de entrar, cada equipo se prepara 8 minutos.', 23, gris)
        _franja(lienzo, 122, [(12, 'Equipo A · 12', azul), (12, 'Equipo B · 12', verde), (6, '6', morado)])
        lienzo.text(360, 212, '6 minutos disponibles para cambios y revisión', 23, morado)
        lienzo.cap('Comprobar que ambos puedan prepararse antes.')
    else:
        raise ValueError('No hay esquema de convivencia para esta ficha.')
    return lienzo.out()
