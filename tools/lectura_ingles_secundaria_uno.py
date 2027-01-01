"""Organizadores de lectura en inglés para primero de secundaria de Kantu."""
from figures import SVG as Lienzo, blue as azul, mint as verde, white as blanco
from figures import gray as gris, ink as tinta, violet as morado, gold as amarillo
from figures import drawicon as incluir_icono

_colores = azul, verde, morado
_papel = '#fff9ef'
_fondos = '#e2edff', '#d8f5ed', '#f0eaff'
_ladrillo = '#b14037'


def _icono(dibujo, x, y, simbolo, ancho):
    if not incluir_icono(dibujo, x, y, simbolo, ancho):
        raise ValueError('Falta el pictograma ' + simbolo)


def _tarjetas(dibujo, titulo, cierre, *datos):
    """Agrupa actores, objetos y acciones que deben relacionarse al leer."""
    dibujo.text(360, 47, titulo, 30)
    ancho = 654 / len(datos)
    for indice, (simbolo, rotulo, detalle) in enumerate(datos):
        x = 33 + (indice + .5) * ancho
        color = _colores[indice]
        dibujo.box(x - ancho / 2 + 4, 66, ancho - 8, 181, blanco, 16)
        _icono(dibujo, x, 112, simbolo, 71)
        dibujo.text(x, 178, rotulo, 26, color, w=ancho - 25)
        dibujo.lines(x, 213, detalle, w=ancho - 24, h=56, sz=22, n=2)
    dibujo.cap(cierre)


def _cuadro(dibujo, titulo, cierre, *filas, resaltar=None):
    dibujo.text(360, 48, titulo, 28)
    ancho = 660 / len(filas[0])
    alto = 185 / len(filas)
    for fila, textos in enumerate(filas):
        for columna, texto in enumerate(textos):
            x = 30 + columna * ancho
            y = 65 + fila * alto
            color = tinta if fila else blanco
            fondo = blanco if fila else _colores[columna % 3]
            if (fila, columna) == resaltar:
                fondo = '#ffda89'
            dibujo.box(x + 2, y, ancho - 4, alto - 4, fondo, 10)
            dibujo.text(x + ancho / 2, y + alto / 2 + 6, texto, 25, color, w=ancho - 18)
    dibujo.cap(cierre)


def _mochilas(dibujo):
    dibujo.text(360, 40, 'Both bags have black handles', 28)
    for x in (191, 529):
        dibujo.box(x - 37, 61, 74, 68, 'none', 19, '#181719', 12)
        dibujo.box(x - 97, 83, 194, 161, azul, 43, '#133c81', 5)
        dibujo.line(x - 72, 122, x + 72, 122, '#b2daff', 8)
        dibujo.line(x + 47, 122, x + 47, 138, blanco, 5)
    dibujo.star(191, 181, 45)
    dibujo.box(463, 148, 132, 72, '#33be6f', 16, '#09563d', 5)
    dibujo.line(476, 166, 582, 166, blanco, 4)
    dibujo.box(46, 263, 290, 61, blanco, 17)
    dibujo.box(383, 263, 290, 61, blanco, 17)
    dibujo.text(191, 303, 'A yellow star', 27)
    dibujo.text(528, 303, 'A green pocket', 27)


def _estante(dibujo):
    dibujo.text(360, 43, 'Where are the books?', 29)
    dibujo.box(38, 56, 645, 192, blanco, 20)
    for indice, alto in enumerate((47, 62, 55, 48, 62, 50)):
        x = 173 + 27 * indice
        dibujo.box(x, 140 - alto, 24, alto, (*_colores, _ladrillo, gris, verde)[indice], 4)
        dibujo.box(x + 3, 128, 18, 4, blanco, 1)
    dibujo.box(97, 140, 282, 15, '#995526', 3)
    dibujo.box(86, 189, 310, 17, '#c68641', 4)
    for x in (100, 361):
        dibujo.box(x, 204, 21, 44, '#985420', 2)
    for palabra, y, fin in [('Books', 98, 357), ('Shelf', 147, 397), ('Desk', 199, 411)]:
        dibujo.text(584, y + 9, palabra, 27)
        dibujo.arrow(511, y, fin, y, gris, 4)
    dibujo.cap('The shelf is above the desk.')


def _foto(dibujo):
    """La escena carece de topónimos. El pie aporta la ubicación."""
    from math import pi as semivuelta, sin as seno, cos as coseno
    dibujo.box(28, 22, 294, 220, '#fefdf8', 16)
    for indice in range(8):
        angulo = semivuelta * indice / 4
        x, y = 175 + 106 * coseno(angulo), 124 + 76 * seno(angulo)
        dibujo.box(x - 20, y + 11, 40, 24, _colores[indice % 3], 10)
        dibujo.dot(x, y, 19, ('#fed198', '#af7448', '#e5aa72')[indice % 3])
        for lado in (-1, 1):
            dibujo.dot(x + 6 * lado, y - 2, 1.8, tinta)
        if indice in (0, 4):
            dibujo.path(f'M{x-7} {y+5} q7 9 14 0', 'none', tinta, 2.6)
    dibujo.text(175, 133, 'Picture', 24)
    dibujo.box(338, 22, 355, 220, blanco, 16)
    dibujo.text(515, 63, 'News report', 28, verde)
    _icono(dibujo, 515, 125, '📰', 80)
    dibujo.text(515, 203, 'Games and dance', 25)
    dibujo.cap('Caption: An inclusive festival in Lima')


def _fruta(dibujo):
    dibujo.text(360, 44, 'Compare the same weight', 28)
    for x in (115, 260):
        dibujo.box(x - 45, 83, 90, 84, '#d99844', 5)
        dibujo.path(f'M{x - 22} 94 v-9 q22 -43 44 0 v9', 'none', '#8b551c', 6)
        _icono(dibujo, x, 128, '🥭', 56)
        dibujo.text(x, 198, '½ kg', 25)
        dibujo.text(x, 233, 'S/ 3', 26, azul)
    dibujo.text(188, 132, '+', 38)
    dibujo.line(357, 68, 357, 237, '#b2c6d8', 3)
    dibujo.box(408, 64, 252, 177, blanco, 18)
    _icono(dibujo, 504, 109, '🥭', 68)
    _icono(dibujo, 568, 114, '🥭', 69)
    dibujo.text(534, 180, 'Loose mangoes', 24)
    dibujo.text(534, 218, 'S/ 5 per kilo', 27, verde)
    dibujo.cap('Two small bags weigh one kilo.')


def _puesto(dibujo):
    dibujo.text(360, 40, 'Saturday: square   /   Sunday: park entrance', 29)
    for x, hora, texto in [(197, 11, 'Last basket orders'), (523, 12, 'Stall closes')]:
        dibujo.box(x - 152, 57, 304, 190, blanco, 18)
        dibujo.dot(x, 132, 57, '#fff5d7', tinta, 4)
        for dx, dy in [(0, 50), (0, -50), (-50, 0), (50, 0)]:
            dibujo.dot(x + dx, 132 + dy, 3, tinta)
        dibujo.line(x, 132, x, 88, verde, 6)
        dibujo.line(x, 132, x - 17 if hora == 11 else x, 103 if hora == 11 else 98, azul, 8)
        dibujo.dot(x, 132, 6, tinta)
        dibujo.text(x, 228, texto, 23)
    dibujo.box(44, 263, 305, 62, blanco, 20)
    dibujo.box(371, 263, 305, 62, blanco, 20)
    dibujo.text(196, 304, '11:00 a.m.', 30)
    dibujo.text(524, 304, 'Noon', 30)


def _destinos(dibujo):
    dibujo.text(360, 41, 'Native potato chips from Peru', 30)
    dibujo.box(25, 59, 670, 189, blanco, 15)
    for y, anio, total, color in [(111, 2020, 5, azul), (198, 2025, 14, verde)]:
        dibujo.text(95, y + 9, anio, 26)
        for indice in range(total):
            dibujo.dot(163 + 32 * indice, y, 13, color)
        dibujo.text(646, y + 9, total, 27, color)
    dibujo.cap('One dot = one destination country')


def _comparar_precios(dibujo):
    dibujo.text(360, 44, 'Monday to Friday   /   Soles per kilo', 30)
    for indice, (nombre, inicial, final) in enumerate([('Tomatoes', 5, 4), ('Onions', 3, 4), ('Potatoes', 2, 2)]):
        x = 140 + 220 * indice
        dibujo.box(x - 102, 62, 204, 183, blanco, 16)
        dibujo.text(x, 100, nombre, 26)
        y1 = 252 - 23 * inicial
        y2 = 252 - 23 * final
        dibujo.arrow(x - 33, y1, x + 36, y2, _colores[indice], 5)
        dibujo.text(x - 64, y1 + 8, inicial, 26, tinta)
        dibujo.text(x + 66, y2 + 8, final, 26, tinta)
    dibujo.cap('Cheaper     /     More expensive     /     The same')


def _cordillera(dibujo):
    dibujo.text(360, 39, 'Cordillera Blanca, Áncash', 28)
    dibujo.box(28, 57, 662, 192, '#bfe8ff', 17)
    dibujo.path('M32 197 L176 81 L295 186 L421 66 L514 138 L563 83 L688 197 Z', '#59849c')
    dibujo.path('M126 121 L176 81 L224 123 L189 112 L176 129 L157 110 Z', blanco)
    dibujo.path('M362 122 L421 66 L502 129 L448 116 L431 135 L406 108 L383 127 Z', blanco)
    dibujo.path('M28 192 L144 159 L257 197 L519 157 L690 189 V215 H28 Z', '#5b9669')
    dibujo.box(28, 194, 662, 56, '#4196bf', 5)
    dibujo.box(44, 128, 136, 41, blanco, 12)
    dibujo.text(112, 156, 'Behind', 24)
    dibujo.box(491, 202, 181, 40, blanco, 12)
    dibujo.text(581, 230, 'Foreground', 24)
    dibujo.path('M228 215 L352 215 L325 234 L251 234 Z', '#87451b')
    dibujo.line(288, 179, 288, 214, tinta, 5)
    dibujo.path('M284 181 L242 208 H284 Z', '#fbcd54')
    dibujo.cap('The boat is on the lake.')


def _paracas(dibujo):
    dibujo.text(360, 44, 'Paracas National Reserve', 29)
    dibujo.box(23, 62, 674, 183, '#bceafe', 15)
    dibujo.dot(192, 107, 32, amarillo)
    dibujo.path('M24 153 Q106 91 241 155 Q328 104 459 168 H696 V245 H24 Z', '#f1b963')
    dibujo.path('M24 190 Q121 128 241 178 Q331 163 409 190 L459 245 H24 Z', '#ce814c')
    dibujo.path('M297 165 Q428 183 381 205 Q337 228 488 245 H696 V151 H324 Z', '#2189aa')
    dibujo.path('M309 166 Q431 182 386 207 Q350 228 486 244', 'none', blanco, 5)
    _icono(dibujo, 552, 200, '🐟', 70)
    for x, y in [(411, 108), (590, 88), (637, 113)]:
        dibujo.path(f'M{x-23} {y} q14 -11 23 3 q9 -14 23 -3', 'none', tinta, 4)
    dibujo.text(178, 212, 'Dry land', 26, blanco)
    dibujo.text(540, 143, 'Sea', 25)
    dibujo.cap('The desert is next to the sea.')


def _manu(dibujo):
    dibujo.text(360, 41, 'Two views of Manu', 28)
    for x, color in [(30, '#c0ddf1'), (374, '#c8edfc')]:
        dibujo.box(x, 63, 316, 121, color, 18)
        dibujo.box(x, 162, 316, 83, '#8bca8c', 9)
        for dx, alto in [(37, 75), (114, 118), (210, 90), (265, 101)]:
            _icono(dibujo, x + dx, 192 - alto / 2, '🌳', alto)
    dibujo.box(30, 99, 316, 51, '#e4f0fa', 24)
    dibujo.oval(239, 96, 76, 21, '#e4f0fa')
    dibujo.path('M516 152 Q576 180 504 197 Q446 208 530 245 H628 Q518 210 566 198 Q604 170 516 152', '#208dc7')
    dibujo.text(188, 134, 'Clouds', 26)
    dibujo.box(388, 198, 102, 36, blanco, 15)
    dibujo.text(439, 224, 'River', 23)
    dibujo.cap('Cooler here, warmer by the river')


def _diseno(dibujo):
    dibujo.text(360, 44, 'A card for the classroom', 29)
    for x, tamano, color, texto in ((185, 42, '#9377b2', 'First try'), (535, 105, '#492e84', 'Second try')):
        dibujo.box(x - 148, 66, 296, 182, blanco, 18)
        dibujo.text(x, 103, texto, 24)
        dibujo.text(x - 59, 173 + tamano * .32, 'P', tamano, color)
        _icono(dibujo, x + 56, 176, '🏺', 91)
    dibujo.cap('A bigger, darker letter for “pot”')


def _mapa(dibujo):
    dibujo.text(360, 42, 'The second map', 30)
    for x, fondo, linea, borde in [(36, '#536277', blanco, '#384c62'), (394, blanco, azul, gris)]:
        dibujo.box(x, 65, 289, 179, fondo, 11, borde, 3)
        dibujo.path(f'M{x+16} 133 H{x+272} M{x+97} 80 V228 M{x+185} 80 V184 H{x+272}', 'none', linea, 8)
        dibujo.box(x + 118, 152, 48, 55, '#8bc54b', 3)
        _icono(dibujo, x + 52, 186, '🏠', 60)
    _icono(dibujo, 257, 99, '🌧️', 67)
    dibujo.arrow(339, 159, 380, 159, verde, 5)
    dibujo.cap('Chalk in the yard     /     Paper in class')


_escenas = {
    '02': _mochilas, '07': _estante, '13': _foto, '15': _fruta, '17': _puesto,
    '20': _destinos, '21': _comparar_precios, '22': _cordillera,
    '23': _paracas, '25': _manu, '33': _diseno, '42': _mapa,
}
_cuadros = {
    '04': ('Work on the school paper', 'Today: a map and a list of names',
           ('Who?', 'Regular job', 'Today'),
           ('Leo', 'Sports news', 'Drawing a map'),
           ('The note writer', 'Cartoons', 'Checking names')),
    '06': ('The school library', 'This week is Week B.',
           ('Day', 'Week A', 'Week B'),
           ('Monday', 'Poems', 'Comics'), ('Tuesday', 'Maps', 'Short stories'),
           ('Friday', 'Joint reading', 'Joint reading')),
    '09': ('A close game', 'The Owls won by one point.',
           ('Team', 'First half', 'Second half', 'Total'),
           ('Tigers', '12', '6', '18'), ('Owls', '9', '10', '19')),
    '16': ('The snack table', 'First order: corn without cheese',
           ('Snack', 'Corn', 'Cheese', 'Extra'),
           ('Plaza', 'Yes', 'Yes', 'None'), ('Valle', 'Yes', 'No', 'Avocado'),
           ('Río', 'No', 'Yes', 'Egg')),
    '19': ('A change at the stall', 'Ten pieces of fruit in each order',
           ('Order', 'Pears', 'Oranges', 'Apples'),
           ('First', '6', '0', '4'), ('Final', '0', '6', '4')),
    '30': ('Book events in 2026', 'Planned activities, not exact totals',
           ('Region', 'Dates', 'Activities'),
           ('Lambayeque', '22–27 June', 'Over 90'), ('Tacna', '3–8 November', 'Over 50')),
}
_fichas = {
    '01': ('One page, two cousins', 'They share a page at school.',
           ('🎨', 'Inés', 'She draws old houses.'), ('📝', 'Alba', 'She writes stories.')),
    '03': ('A comic for the wall', 'They check the order together.',
           ('💬', 'Rosa', 'Writes the dialogue'),
           ('✏️', 'Dani', 'Draws the scenes')),
    '05': ('Thursday at three', 'A new place for the drama group',
           ('🎨', 'Art club', 'Room Three'),
           ('🎭', 'Drama group', 'Covered courtyard by the library')),
    '08': ('Basketball after class', 'You can help even if you do not play.',
           ('🏀', 'Tuesday', 'Open practice'),
           ('🏟️', 'Saturday', 'Match for team members'),
           ('📋', 'Two helpers', 'At the score table')),
    '10': ('Beach volleyball in Lima, 2026', 'Sixteen pairs took part.',
           ('🥇', 'Boys from Loreto', 'Gold on the sand'),
           ('🥇', 'Girls from Ucayali', 'Gold on the sand')),
    '11': ('Sitting volleyball in Valledupar', 'Peru won silver at the Games.',
           ('🏐', 'Before the final', 'Wins against Venezuela and Argentina'),
           ('🥈', 'The final', 'Brazil won in three sets')),
    '12': ('A different finish', 'Can I describe the next race too?',
           ('🏃', 'At first', 'No places left'),
           ('🎙️', 'On the radio', 'A quiet voice'),
           ('🏁', 'At the finish', 'A new interest')),
    '14': ('Two views of the sports day', 'Both liked the covered area.',
           ('🏓', 'Emma', 'I could hear my partner.'),
           ('👏', 'Luis', 'The cheering gave me energy.')),
    '18': ('From a family farm to the market', 'The empty boxes go back to the farm.',
           ('🍅', 'Marta', 'Grows tomatoes'),
           ('🚚', 'Diego', 'Drives the boxes to the market'),
           ('📝', 'Irene', 'Records the kilos sold')),
    '24': ('The mangroves of Tumbes', 'Check what each number describes.',
           ('🌳', 'Up to 25 m', 'Tree height'),
           ('🐟', 'About 105', 'Fish species'),
           ('🐦', 'Over 150', 'Bird species')),
    '26': ('Wilcacocha, October 2026', 'A report about one visit',
           ('💧', 'The lake', 'A smaller area of water'),
           ('🐦', 'At the time', 'Birds still had space.'),
           ('📋', 'The plan', 'Keep checking the area.')),
    '27': ('Counting Humboldt penguins', 'The announcement described the start.',
           ('⏳', 'When?', 'January and February'),
           ('🐧', 'Why then?', 'The birds stay on land.'),
           ('📋', 'What for?', 'To plan how to protect them')),
    '28': ('Two places that are home to birds', 'History or migration?',
           ('🌳', 'Pómac', 'Dry forest and adobe pyramids'),
           ('🦆', 'Lagunas de Mejía', 'Wetlands and migrating birds')),
    '29': ('Ways to read', 'Check the format of each title.',
           ('📚', 'In the room', 'Books in braille'),
           ('💻', 'Digital books', 'Stories with pictures'),
           ('🎧', 'Audiobooks', 'Stories to listen to')),
    '31': ('Two site museums in Peru', 'Which guide mentions water for crops?',
           ('🏛️', 'Pachacamac', 'Objects from several cultures'),
           ('💧', 'Chan Chan', 'Irrigation in the Moche Valley')),
    '32': ('The whole reading programme in 2026', 'Five schools in Lima',
           ('📖', '105', 'Sessions'), ('📚', '348', 'Students'),
           ('🏫', '8', 'Teachers')),
    '34': ('An art workshop on Friday', 'Class exhibition next week',
           ('✏️', 'Bring', 'A small drawing'),
           ('📄', 'Provided', 'Paper and stamps'),
           ('📒', 'Make', 'A little art book')),
    '35': ('Young creators in Amazonas', 'The source changes after the heading.',
           ('📰', 'News', 'Indecopi recognised 31 students.'),
           ('💭', 'A reader', 'I would love to read a book.')),
    '36': ('A second artist?', 'What can we infer from these clues?',
           ('🐾', 'On the page', 'A small print'),
           ('🐈', 'Near the table', 'A cat with a wet paw'),
           ('🐾', 'On the floor', 'More prints')),
    '37': ('A notebook and a memory', 'The ticket brings back a memory.',
           ('🚌', 'Last winter', 'A blank page'),
           ('📓', 'Yesterday', 'An old notebook'),
           ('✏️', 'Today', 'Two friends in a drawing')),
    '38': ('Five quiet seconds', 'Two views of one pause on stage',
           ('🎭', 'Nora, on stage', 'I forgot my line.'),
           ('🌙', 'Ben, in the front row', 'I thought she was waiting.')),
    '39': ('One word, two tones', 'A bridge completes the picture.',
           ('😟', '“Great!”', 'A sigh after the spill'),
           ('😊', '“Great!”', 'A smile at the new river')),
    '40': ('A book with a request', 'What happens to the empty card?',
           ('📝', 'Ending A', 'A comment about a funny page'),
           ('💭', 'Ending B', 'Who will read it next?')),
    '41': ('The second tail', 'Two names under the picture',
           ('✏️', 'My picture', 'One artist'),
           ('🎀', 'A bright ribbon', 'A second idea'),
           ('🪁', 'Our kite', 'A shared drawing')),
}


def lectura_ingles_uno(clave):
    """Cada número identifica una lectura y conserva sus referencias visuales."""
    if clave not in _escenas and clave not in _cuadros and clave not in _fichas:
        return None
    dibujo = Lienzo(int(clave) % 3)
    if clave in _escenas:
        _escenas[clave](dibujo)
    elif clave in _cuadros:
        realces = {'06': (2, 2), '09': (2, 3), '16': (2, 0), '19': (2, 3)}
        _cuadro(dibujo, *_cuadros[clave], resaltar=realces.get(clave))
    else:
        _tarjetas(dibujo, *_fichas[clave])
    return dibujo.out()
