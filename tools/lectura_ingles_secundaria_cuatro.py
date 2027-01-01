"""Esquemas bilingües para interpretar textos en inglés de 4.º de secundaria."""
from figures import SVG as Lienzo, blue as azul, mint as verde, white as blanco, ink as tinta, violet as morado
from lectura_ingles_secundaria_dos import _tarjetas as tarjetas, _cuadro as cuadro
from lectura_ingles_secundaria_tres import _tiempo as linea
from geografia_secundaria_dos import _barras as barras


def sala(hoja):
    hoja.text(360, 44, 'A speaker and an audience in Cusco', 29, tinta)
    hoja.box(20, 63, 680, 184, blanco, 16)
    hoja.box(218, 71, 284, 54, '#e8e2ff', 9)
    hoja.text(360, 106, 'Speaker', 26, morado)
    hoja.text(116, 140, 'Reading', 21, azul)
    hoja.text(116, 167, 'corner', 21, azul)
    hoja.text(602, 152, 'Piano', 24, verde)
    hoja.arrow(320, 129, 320, 183, morado, 5)
    hoja.arrow(400, 183, 400, 129, azul, 5)
    hoja.box(218, 188, 284, 51, '#ddecff', 10)
    hoja.text(360, 221, 'Audience', 26, azul)
    hoja.cap('The piano is on the left of the speaker.')


def muestras(hoja):
    hoja.text(360, 42, 'Which model has both features?', 29, tinta)
    for i, (nombre, tono) in enumerate((('River', blanco), ('Hill', blanco), ('Lake', azul))):
        x = 139 + i * 221
        hoja.box(x - 104, 62, 208, 181, '#cfdee9', 18)
        if i == 1:
            hoja.box(x - 48, 80, 96, 96, morado, 2)
        else:
            hoja.dot(x, 128, 52, morado)
        hoja.box(x - 15, 94, 30, 68, tono, 9)
        hoja.text(x, 219, nombre, 25, tinta)
    hoja.cap('A round base and a white handle point to River.')


def lectura_ingles_cuatro(clave):
    n = int(clave)
    h = Lienzo((n - 1) % 5)
    if n == 1:
        cuadro(h, 'Sharing the table on Thursday', 'Whoever finishes last puts the books away.', ('Thursday', 'First hour', 'Second hour'), ('Usually', 'Eva', 'Tom'), ('This week', 'Tom', 'Eva'), resaltar=(2, 2))
    elif n == 2:
        linea(h, 'Saturday mornings in Tacna', [('Before', 'Reading alone'), ('At first', 'Losing my place'), ('Now', 'Time to imagine each scene')], 'Quiet moments return in a different way.')
    elif n == 3:
        cuadro(h, 'A loan in Piura', 'The book is due before class on Monday.', ('Condition', 'Effect'), ('Another request', 'No renewal'), ('School closed', 'Return on Monday'))
    elif n == 4:
        tarjetas(h, 'Work in progress', 'Photographs can show a work in progress.', ('📆', 'Six afternoons', 'Time spent'), ('🎭', 'Two scenes', 'Ready to show'), ('📋', 'Opening', 'Still under review'))
    elif n == 5:
        linea(h, 'When a seed becomes a question', [('Notebook', 'A real seed'), ('Photograph', 'An unexplained shadow'), ('Album', 'More questions')], 'A roof might also explain the shadow.')
    elif n == 6:
        cuadro(h, 'Choosing how to read', 'Ana combines listening and reading.', ('Task', 'Preferred format'), ('First impressions', 'Audio'), ('Exact wording', 'Text'), ('Discussion', 'Either'))
    elif n == 7:
        linea(h, 'Participation in a reading club', [('Friday', 'Choose a story'), ('Saturday', 'Read the choice aloud')], 'The younger readers can choose in advance.')
    elif n == 8:
        linea(h, 'A story for Thursday?', [('Monday', 'Drawings promised'), ('Tuesday', 'Pictures arrive'), ('Wednesday', 'The ending is still unconfirmed')], 'A finished story needs a final page.')
    elif n == 9:
        tarjetas(h, 'A room on paper', 'The family plans to sort the books on Sunday.', ('💭', 'If we had', 'A bigger room'), ('🏠', 'For now', 'One kitchen shelf'), ('📚', 'Sunday', 'A real plan'))
    elif n == 10:
        cuadro(h, 'Evidence for a public display', 'The teacher checks the drawings first.', ('Item', 'Class guide'), ('Self-portrait', 'Optional for the project'), ('Class photos', 'Keep off the public board'), ('Object drawings', 'Review before display'))
    elif n == 11:
        cuadro(h, 'Boccia in Lima · 2026 programme', 'Saturday was reserved for pairs.', ('Day', 'Event', 'Per side'), ('Thursday', 'Individual', 'One'), ('Friday', 'Individual', 'One'), ('Saturday', 'Pairs', 'Two'))
    elif n == 12:
        linea(h, 'From an invitation to an exhibition', [('Open call', 'Every year'), ('Requirement', 'Explain sources'), ('Selection', 'Twelve places in the hall')], 'A proposal does not guarantee a place.')
    elif n == 13:
        cuadro(h, 'Links without their paragraphs', 'The revised labels identify their destinations.', ('Before', 'After'), ('Read more', 'View the timetable'), ('Read more', 'Request materials'), ('Read more', 'Download the map'))
    elif n == 14:
        sala(h)
    elif n == 15:
        tarjetas(h, 'A national reading final in Peru', 'There were three students per team on average.', ('📚', '54 students', 'People'), ('👥', '18 teams', 'Groups'), ('🗺️', '16 regions', 'Places of origin'))
    elif n == 16:
        cuadro(h, 'Two conditions for indoor practice', 'The group can discuss the plan in class.', ('Condition', 'Update'), ('Teacher approval', 'Confirmed'), ('Hall available', 'Still in use'), ('Indoor session', 'Not confirmed'))
    elif n == 17:
        tarjetas(h, 'Stories from Madre de Dios', 'The young authors deserve a place on the label.', ('✍️', 'Written by', 'Matsigenka children'), ('📖', 'Collection', 'Young voices'), ('🏫', 'Delivered to', 'Education office'))
    elif n == 18:
        cuadro(h, 'Two countries at a science fair', 'The opening audience may include team members.', ('Count', 'Who or what?'), ('8 + 8', 'Delegations'), ('32 + 16', 'Students and teachers'), ('Over 200', 'Opening audience'))
    elif n == 19:
        linea(h, 'A shirt in chronological order', [('First', 'Cotton fibres'), ('Then', 'Thread'), ('Next', 'Cloth'), ('Finally', 'A shirt with a label')], 'The narrator starts with the finished product.')
    elif n == 20:
        cuadro(h, 'Two meanings in a museum', 'The visitor hurries past a basket made of rush.', ('Word', 'Context', 'Meaning'), ('Rush', 'Long stems', 'A plant'), ('Rushed', 'Past the case', 'Moved quickly'))
    elif n == 21:
        tarjetas(h, 'Three coats are back', 'The other coat is due tomorrow.', ('🧥', 'Two coats', 'Ready to use'), ('🔍', 'One coat', 'Needs a label'), ('📦', 'Total here', 'Three coats'))
    elif n == 22:
        cuadro(h, 'Two offers for a school show', 'Check the opening time before choosing B.', ('Offer', 'Use', 'Return'), ('A', 'Keep it', 'Not required'), ('B', 'Hire it', 'Monday'))
    elif n == 23:
        linea(h, 'Two places on one coffee bag', [('Villa Rica', 'Where the beans were grown'), ('Lima', 'Where they were roasted')], 'Each place belongs to a different stage.')
    elif n == 24:
        cuadro(h, 'A school example about shoe sizes', 'A certificate does not measure waiting time.', ('Statement', 'Evidence'), ('Save time', 'A design goal'), ('Receive an award', 'A certificate'), ('Cut time in half', 'No measurements'))
    elif n == 25:
        cuadro(h, 'The former and the latter', 'Two makers received national recognition.', ('Maker', 'Region', 'Profile detail'), ('Solano', 'Piura', 'Straw hats'), ('Gómez', 'Puno', 'Weaving'))
    elif n == 26:
        cuadro(h, 'Which way do the birds face?', 'The order requires every bird to face up.', ('Layout', 'Pockets', 'Upside down'), ('A', '6', '0'), ('B', '8', '2'), resaltar=(1, 2))
    elif n == 27:
        tarjetas(h, 'The small print under the advertisement', 'The middle size still needs a comparison.', ('📦', 'Old range', 'Largest box'), ('📦', 'New range', 'Smallest box'), ('🚚', 'Transport', 'Outside the study'))
    elif n == 28:
        linea(h, 'Where do readers need directions?', [('Entrance', 'Room names are clear'), ('Corner', 'Two arrows point one way'), ('Proposal', 'Map or labelled arrows')], 'The interview changes the design question.')
    elif n == 29:
        barras(h, 'Map trial · successful readers out of ten', [('Original map', 6), ('Revised map', 9)], 'Two features changed at the same time.', '', 10)
    elif n == 30:
        cuadro(h, 'Navigation test · who finished?', 'Two keyboard users could not open the new menu.', ('Menu', 'Mean time', 'Keyboard pair'), ('Old', '15 seconds', 'Both finished'), ('New', '12 seconds', 'Neither finished'))
    elif n == 31:
        cuadro(h, 'Contrast against the same background', 'The heading passes. The smaller line needs work.', ('Text', 'Observed', 'Minimum'), ('Large heading', '3.6 to 1', '3 to 1'), ('Regular line', '3.6 to 1', '4.5 to 1'), resaltar=(2, 2))
    elif n == 32:
        tarjetas(h, 'Weather radar · December 2026', 'Moving the equipment is only one stage.', ('📍', 'Confirmed', 'Move to Lima'), ('🌧️', 'Purpose', 'Observe rain'), ('📋', 'First report', 'No date given'))
    elif n == 33:
        cuadro(h, 'The paper stand and the two desks', 'A different desk was measured after the display.', ('Object', 'Evidence'), ('Wide desk', 'Model tested'), ('Narrow desk', 'Too short for the base'), ('New drawing', 'Not tested yet'))
    elif n == 34:
        muestras(h)
    elif n == 35:
        linea(h, 'A library and a design club', [('Before', 'Explore an idea'), ('Meeting', 'Agree to review the drawing'), ('Next week', 'Send measurements')], 'The meeting ended without an order.')
    elif n == 36:
        barras(h, 'A paper ruler · length in centimetres', [('Reference', 10), ('Reading 1', 11), ('Reading 2', 11), ('Reading 3', 11)], 'The readings agree but miss the reference.', ' cm')
    elif n == 37:
        cuadro(h, 'Senamhi · November 2026', 'These are differences from local reference values.', ('Station', 'High temperature anomaly'), ('Lambayeque', '+7.5 °C'), ('Reque', '+7.3 °C'))
    elif n == 38:
        cuadro(h, 'Reading two rainfall records', 'A total and a relative change use different units.', ('Place', 'Measure', 'Reported'), ('El Salto', 'Monthly total', '110.3 mm'), ('La Oroya', 'Anomaly', '−71.1 %'))
    elif n == 39:
        barras(h, 'Minam · water use in the second quarter of 2026', [('April', 557), ('May', 814), ('June', 502)], 'The final figure is 55 cubic metres below April.', ' m³')
    elif n == 40:
        tarjetas(h, 'Listening to Sabancaya', 'Looking back at ten years of volcanic activity.', ('🌋', 'Subject', 'A volcano'), ('📋', 'Evidence', 'Recorded changes'), ('👂', 'Image', 'Listening closely'))
    elif n == 41:
        cuadro(h, 'An inventory of glaciers in Peru', 'The update gives no date for the formation of ice.', ('Item', 'Meaning'), ('December 2026', 'Inventory presented'), ('4,518', 'Glaciers identified'), ('13', 'Departments'))
    elif n == 42:
        tarjetas(h, 'A wetland and a sponge', 'A comparison can explain how water is stored.', ('💧', 'Similarity', 'Holding water'), ('🌱', 'Wetland', 'Living plants'), ('🌧️', 'Limit', 'Rainfall varies'))
    elif n == 43:
        cuadro(h, 'Two different sources about a cat', 'The classroom photographs are imaginary.', ('Source', 'Period', 'Status'), ('Project', 'Nine months', 'Planned'), ('Class folder', 'One week', 'No cat shown'))
    elif n == 44:
        tarjetas(h, 'Two ways to read about Pómac', 'The leaflet asks readers to imagine the scene.', ('🌳', 'Dry forest', 'Algarrobo trees'), ('🏛️', 'History', 'Sicán pyramids'), ('💬', 'Invitation', 'What do you see?'))
    elif n == 45:
        cuadro(h, 'A booklet about the Ballestas Islands', 'The cover shows an editorial choice.', ('Detail', 'What it tells us'), ('Three islands', 'A geographical count'), ('Penguin on the cover', 'A point of interest'), ('Animal population', 'No count given'))
    elif n == 46:
        linea(h, 'Reading the curved surface of a gourd', [('Horse', 'A visible figure'), ('Edge', 'The picture ends'), ('Possible path', 'The story continues')], 'The narrator imagines what lies beyond the edge.')
    elif n == 47:
        cuadro(h, 'Ceramic figures in Puno', 'A cultural meaning needs context.', ('Source', 'What it adds'), ('Roof photograph', 'Where figures appear'), ('Fair report', 'What makers displayed'), ('Cultural note', 'A local interpretation'))
    elif n == 48:
        linea(h, 'A puppet at a closed door', [('Pause', 'Nothing moves'), ('Shadow', 'A clue on the floor'), ('Reaction', 'Suspense or a long wait?')], 'The same detail leads to different opinions.')
    elif n == 49:
        tarjetas(h, 'A temporary exhibition at Pachacamac', 'One exhibition connects different perspectives.', ('🌊', 'Science', 'Research findings'), ('🖼️', 'Art', 'Contemporary work'), ('💬', 'Local voices', 'Fishing knowledge'))
    elif n == 50:
        cuadro(h, 'A coastal discovery at Áspero', 'The proposed use remains an interpretation.', ('Claim', 'Degree of certainty'), ('A structure was found', 'Reported discovery'), ('People watched the sky', 'Possible use'), ('Only one purpose', 'Not established'))
    elif n == 51:
        cuadro(h, 'Ruraq maki · July 2026', 'One edition celebrated a longer history.', ('Calendar note', 'Meaning'), ('17 to 29 July', 'Scheduled dates'), ('20 years', 'History of the initiative'), ('210 groups', 'Peruvian groups'))
    elif n == 52:
        tarjetas(h, 'Library preservation · April and May', 'The exact figure fits the rounded headline.', ('📰', 'Headline', 'Over 6,600 books'), ('📚', 'Detailed count', '6,614 books'), ('⏳', 'Period', 'Two months'))
    elif n == 53:
        cuadro(h, 'Applications for literary works', 'Compare full years with full years.', ('Year', 'Applications', 'Coverage'), ('2024', '1,853', 'Full year'), ('2025', '2,308', 'Full year'), ('2026', '773', 'First quarter'), resaltar=(3, 2))
    elif n == 54:
        cuadro(h, 'National Library · a figure to check', 'The yearly sum differs from the summary by one.', ('Source', 'Titles', 'Scope'), ('Summary', '70', 'Two years'), ('Breakdown', '21 + 48', '2025 and 2026'), ('Main paragraph', '69', 'Two years'), resaltar=(3, 1))
    else:
        raise ValueError(clave)
    return h.out()
