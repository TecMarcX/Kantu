"""Organizadores de lectura en inglés para segundo de secundaria de Kantu."""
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
        dibujo.lines(x, 212, detalle, w=ancho - 24, h=60, sz=21, n=3)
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


def _ruta(dibujo):
    dibujo.text(360, 43, 'From the entrance to the story room', 27)
    dibujo.box(27, 57, 666, 192, blanco, 16)
    for inicio, fin in [((146, 224), (146, 104)), ((146, 157), (407, 157)), ((146, 104), (620, 104))]:
        dibujo.line(*inicio, *fin, '#d9e2ef', 21)
    dibujo.arrow(146, 222, 146, 105, azul, 6)
    dibujo.arrow(148, 104, 466, 104, azul, 6)
    dibujo.arrow(466, 104, 466, 76, verde, 5)
    dibujo.text(83, 229, 'Start', 19, tinta)
    dibujo.box(49, 178, 79, 29, azul, 4)
    dibujo.text(88, 199, 'Mural', 17, blanco)
    dibujo.text(260, 146, '1', 18, tinta)
    dibujo.text(260, 89, '2', 18, tinta)
    dibujo.text(328, 185, 'Music room', 19, gris)
    dibujo.text(552, 83, 'Story room', 20, verde, w=123)
    _icono(dibujo, 468, 135, '🕒', 32)
    dibujo.text(521, 142, 'Clock', 18, gris)
    _icono(dibujo, 615, 107, '🌳', 37)
    dibujo.text(615, 147, 'Garden', 18, gris)
    dibujo.text(393, 225, 'Go past the mural. Take the second right.', 21, tinta, w=534)
    dibujo.cap('The room is opposite the clock.')


def _sala(dibujo):
    dibujo.text(360, 46, 'Three stops on a gallery plan', 28)
    dibujo.box(48, 61, 624, 186, blanco, 17)
    dibujo.text(116, 94, 'Entrance', 20, tinta)
    dibujo.arrow(177, 87, 278, 87, azul, 5)
    for x, y, icono, texto in [(214, 141, '🧺', 'Baskets'), (495, 141, '🎭', 'Masks'), (495, 211, '🧸', 'Toys')]:
        _icono(dibujo, x - 54, y, icono, 47)
        dibujo.text(x + 25, y + 8, texto, 21, tinta)
    dibujo.arrow(299, 141, 390, 141, verde, 5)
    dibujo.arrow(389, 141, 298, 141, verde, 5)
    dibujo.text(344, 122, 'across', 17, verde)
    dibujo.arrow(564, 150, 564, 209, morado, 5)
    dibujo.text(201, 217, 'Sketch of selected stops', 17, gris, w=260)
    dibujo.cap('Keep the title at the top of the page.')


def _orientacion(dibujo):
    dibujo.text(360, 46, 'How to read the museum plan', 28)
    dibujo.box(35, 68, 310, 178, blanco, 17)
    dibujo.box(362, 68, 320, 178, blanco, 17)
    dibujo.text(190, 99, 'North arrow', 22, tinta)
    dibujo.text(522, 99, 'Map key', 22, tinta)
    dibujo.text(88, 161, 'N', 30, _ladrillo)
    dibujo.arrow(260, 151, 124, 151, _ladrillo, 7)
    dibujo.text(190, 217, 'Left on this page', 23, tinta)
    for i in range(12):
        x = 425 + i * 14
        dibujo.line(x, 124, x + 35, 174, _ladrillo, 3)
    dibujo.text(522, 217, 'Ramp', 23, tinta)
    dibujo.cap('The arrow and the pattern tell us different things.')


def _barras(dibujo, titulo, datos, limite, pie):
    dibujo.text(360, 45, titulo, 26, tinta)
    dibujo.box(29, 57, 662, 185, blanco, 17)
    for indice, (nombre, cantidad) in enumerate(datos):
        y = 116 + 70 * indice
        dibujo.text(182, y + 7, nombre, 22, tinta, True, 129, 'end')
        paso = 395 / limite
        for j in range(limite):
            dibujo.box(199 + j * paso, y - 19, paso - 2, 38,
                       _colores[indice] if j < cantidad else '#dce4ea', 3)
        dibujo.text(633, y + 8, cantidad, 25, _colores[indice])
    dibujo.cap(pie)


def _tiras(dibujo, titulo, segmentos, pie):
    dibujo.text(360, 49, titulo, 27, tinta)
    dibujo.box(40, 70, 640, 165, blanco, 16)
    for i, (subtitulo, fragmento) in enumerate(segmentos):
        x = 166 + 195 * i
        dibujo.box(x - 92, 84, 184, 130, _fondos[i], 12)
        dibujo.text(x, 118, subtitulo, 22, _colores[i], w=166)
        dibujo.lines(x, 168, fragmento, w=165, h=74, sz=21, n=3)
    dibujo.cap(pie)


def lectura_ingles_dos(clave):
    """Lecturas y datos de los ejemplos de segundo. Los mapas son esquemáticos."""
    n = int(clave)
    dibujo = Lienzo((n + 2) % 5)
    tarjetas = {
        1: ('A favour for the reading club', 'Eva will introduce the story.', ('✉️', 'By Thursday', 'Reply to Eva.'), ('🎤', 'On Friday', 'Read aloud.'), ('📖', 'Which part?', 'Only the ending.')),
        3: ('One show, two possible places', 'The show starts at three in either place.', ('🌤️', 'Outdoors', 'Courtyard'), ('🌧️', 'If it rains', 'Dining hall'), ('📢', 'At noon', 'Read the sign.')),
        5: ('Can Paula help?', 'She can help before the meeting.', ('📅', 'Wednesday', 'A rehearsal'), ('🎨', 'Tuesday', 'Look at the drawings.'), ('📂', 'Blue folder', 'Leave comments.')),
        6: ('Advice for a reader', 'Keep the ending in your own voice.', ('😟', 'Problem', 'Lost my place'), ('🤝', 'Share the task', 'A friend can start.'), ('📝', 'Use a card', 'Three key words')),
        7: ('A second message for Class B', 'Report a change by Wednesday morning.', ('📩', 'First reply', 'One per class'), ('👥', 'Two more', 'The group grows.'), ('🗓️', 'Tuesday', 'Send an update.')),
        8: ('An island on the map', 'Two photos show a change of mood.', ('💧', 'The spill', 'A dark patch'), ('✏️', 'The idea', 'Draw a green line.'), ('🌳', 'The result', 'A tiny island')),
        9: ('Before and after the play', 'How did his feelings change?', ('📝', 'Waiting', 'He folds the script.'), ('🎭', 'On stage', 'The audience laughs.'), ('💬', 'Afterwards', 'He asks to act again.')),
        10: ('The Sunday Page', 'A new garden still appears in every issue.', ('📰', 'Before', 'Weekly pages'), ('✉️', 'After a break', 'A drawing arrives.'), ('📅', 'Now', 'Monthly pages')),
        11: ('A gap in the comic', 'What happened between the pictures?', ('🖼️', 'First guess', 'A lost drawing'), ('✏️', 'Clues', 'A pencil and cards'), ('💬', 'Invitation', 'Draw your answer.')),
        13: ('The woman by the window', 'She was preparing a way to show the voices.', ('📖', 'First meeting', 'She listens.'), ('✍️', 'On the page', 'She makes marks.'), ('🎩', 'Next meeting', 'A hat for each role')),
        14: ('A seat at the table', 'The handwriting links the card and the bag.', ('🚉', 'Postcard', 'A picture of a train'), ('☕', 'Second cup', 'Before the knock'), ('🛍️', 'Paper bag', 'The same message')),
        18: ('An old article in a recent message', 'A new message can contain an old report.', ('🏆', 'In 2020', 'A project won.'), ('🖥️', 'At the time', '25 cultural sites'), ('📅', 'Today', 'Check a new source.')),
        20: ('Who may see the photograph?', 'A new drawing can explain the project.', ('📸', 'The photo', 'Classroom use only'), ('📰', 'The paper', 'A wider audience'), ('✍️', 'An alternative', 'Draw the bridge.')),
        28: ('Two resources at Caral', 'The two resources serve different purposes.', ('👣', 'Path', 'Moving around'), ('✋', 'Tactile model', 'Exploring shapes'), ('🗓️', 'A visit today', 'Check current details.')),
        29: ('How mountain wetlands help', 'An area in hectares tells us about size.', ('💧', 'Water', 'Soil holds it.'), ('⛰️', 'Movement', 'Water moves through soil.'), ('🌿', 'Nearby ground', 'It stays moist.')),
        30: ('A young condor in Arequipa', 'A possible link is not a proven cause.', ('🏔️', 'Seen', 'A young bird'), ('🔎', 'Possible link', 'Changes to its habitat'), ('👀', 'Advice', 'Keep your distance.')),
        31: ('Young creators in Amazonas', 'The number refers to students.', ('🧒', 'Who?', '31 students'), ('📚', 'What?', 'Stories and art'), ('📍', 'Where?', 'Amazonas, Peru')),
        34: ('Changes to bus stops in Lima', 'Check how much each word tells you.', ('🚏', 'Total', '39 stops improved'), ('☀️', 'Several stops', 'Roofs and benches'), ('🪑', 'Some stops', 'Extra supports')),
        35: ('A cultural event in a public square', 'The event came before the report.', ('📅', '21 November', 'A family event'), ('🐾', 'One workshop', 'A book on animals'), ('📗', '22 November', 'A library report')),
        36: ('The Letter with No Street', 'A quiet mystery about ordinary people', ('✉️', 'A mystery', 'No street address'), ('🚪', 'A clue', 'A drawing of a door'), ('🎩', 'People', 'Local crafts')),
        39: ('A Long Road Home', 'A reservation can be part of a positive review.', ('🕒', 'Although', 'A slow start'), ('🖼️', 'Because', 'Different memories'), ('🗺️', 'Especially', 'Fans of local history')),
        41: ('How much should a review tell?', 'The answer can wait until the film.', ('🗝️', 'Start', 'An old key'), ('🚪', 'Problem', 'No door opens.'), ('📅', 'Clue', 'A date on the key')),
    }
    cuadros = {
        2: ('Rules for the design room', 'Bags must stay off the path.', [('Item', 'Wording', 'Meaning'), ('Pass', 'must', 'Required'), ('Notebook', 'should', 'Suggested'), ('Pencil', 'do not have to', 'Optional')], (3, 2)),
        4: ('Free from eleven to noon', 'Check the time and the level.', [('Workshop', 'Time', 'Entry'), ('Posters', '10:30 to 11:20', 'Beginners'), ('Sound', '11:05 to 11:45', 'Experience'), ('Drawing', '11:15 to 11:50', 'Beginners')], (3, 1)),
        12: ('A blue flag at the track', 'The runners finished the race later.', [('Who?', 'What did they know?'), ('Reporter', 'Three people stopped.'), ('Runner', 'We misunderstood.'), ('Coach', 'The next group must get ready.')], (3, 1)),
        15: ('A digital library for schools', 'Potential readers and actual resources', [('What?', 'What does the figure mean?'), ('426', 'Resources at the start'), ('Nearly 5 million', 'Possible student users'), ('Over 396,000', 'Possible teacher users')], (1, 1)),
        19: ('One scene, two details', 'Both details help us understand the story.', [('Support', 'Detail'), ('Captions', 'The sound of cheering'), ('Audio description', 'The key is on the table.')], (2, 1)),
        21: ('A source check in Junín', 'The first meeting took place in 2023.', [('Meeting', 'Place', 'Date'), ('First', 'Huancayo', '20 June 2023'), ('Second', 'Concepción', '13 November 2026')], (1, 2)),
        25: ('From the park to the library', 'A dash means the bus does not stop there.', [('Bus', 'Park', 'Library', 'Market'), ('Return 1', '10:05', '—', '10:18'), ('Return 2', '10:20', '10:28', '10:36')], (2, 2)),
        26: ('Find the right museum entry', 'Decide what you need to study first.', [('Subject', 'Museum', 'Resource'), ('City', 'Chan Chan', 'Model'), ('Object', 'Pachacamac', 'Wooden figure')], (2, 2)),
        27: ('A literary map of Trujillo', 'A route can start at either place.', [('Time', 'Place', 'Activity'), ('1915', 'The square', 'Reading a poem'), ('1916 and 1917', 'The school', 'Teaching children')], (1, 0)),
        33: ('Work from January to October 2026', 'The library published its report in December.', [('Type of work', 'Items'), ('Preventive care', '21,166'), ('Digital copies', '1,773'), ('Restoration', '66')], (3, 1)),
        37: ('Rain on the Roof', 'They heard the same knock.', [('Reviewer', 'Priority', 'Reaction'), ('Sol', 'Sound', 'Listen again'), ('Diego', 'Pace', 'Move on')], None),
        38: ('A screening with captions by three', 'The Green Bridge finishes at three.', [('Film', 'Start', 'End', 'Captions'), ('The Blue Boat', '2:30', '3:10', 'Yes'), ('Paper Stars', '2:05', '2:40', 'No'), ('The Green Bridge', '2:15', '3:00', 'Yes')], (3, 2)),
        42: ('Two memories of one place', 'The discussion needs two points of view.', [('Film', 'Narrators', 'Evidence'), ('The Blue Window', 'One girl', 'Drawings'), ('The Old Bridge', 'Two friends', 'One photo')], (2, 1)),
    }
    if n in tarjetas:
        _tarjetas(dibujo, *tarjetas[n])
    elif n in cuadros:
        titulo, pie, filas, celda = cuadros[n]
        _cuadro(dibujo, titulo, pie, *filas, resaltar=celda)
    elif n == 16:
        _barras(dibujo, 'Twenty readers could select one or both formats', [('Paper', 14), ('Audio', 12)], 20, 'Some people appear in both bars.')
    elif n == 17:
        _barras(dibujo, 'Reviews sent on time by twenty teams', [('First week', 8), ('Next week', 15)], 20, 'A reminder and an extra lesson were added.')
    elif n == 22:
        _ruta(dibujo)
    elif n == 23:
        _sala(dibujo)
    elif n == 24:
        _orientacion(dibujo)
    elif n == 32:
        dibujo.text(360, 49, 'A network of rural libraries', 28)
        dibujo.box(34, 67, 652, 174, blanco, 16)
        for indice in range(9):
            x = 52 + 69 * indice
            dibujo.box(x, 97, 63, 65, _fondos[int(indice >= 7)], 9)
            _icono(dibujo, x + 32, 130, '📚', 45)
        dibujo.text(290, 205, 'Seven before', 22, azul)
        dibujo.text(603, 205, 'Two new', 22, verde)
        dibujo.cap('The network reached nine in July 2026.')
    elif n == 40:
        _tiras(dibujo, 'How much history does the film cover?', [('Poster', 'Every year'), ('Trailer', 'One afternoon'), ('Interviews', 'Three earlier festivals')], 'The first five years are missing.')
    else:
        raise ValueError('No existe ese código de lectura')
    return dibujo.out()
