"""Organizadores de textos y pistas de lectura en inglés de tercero de secundaria."""
from figures import SVG as Lienzo, blue as azul, mint as verde, white as blanco
from figures import gray as gris, ink as tinta, violet as morado
from lectura_ingles_secundaria_dos import _tarjetas as tarjetas, _cuadro as cuadro
from geografia_secundaria_dos import _barras as barras


def _tiempo(hoja, titulo, datos, pie):
    hoja.text(360,45,titulo,28,tinta,w=635)
    hoja.box(24,65,672,180,blanco,18)
    hoja.arrow(84,141,642,141,gris,3)
    for i,(fecha,accion) in enumerate(datos):
        x = 144+432*i/(len(datos)-1)
        color=(azul,verde,morado,azul)[i]
        ancho = 191 if len(datos)==3 else 139
        hoja.dot(x,141,13,color)
        hoja.text(x,111,fecha,22,color,w=ancho)
        hoja.lines(x,198,accion,w=ancho,h=68,sz=22,n=3)
    hoja.cap(pie)


def _conexion(hoja):
    hoja.text(360,44,'After nine · minutes at the terminal',28,tinta,w=660)
    hoja.box(22,60,676,188,blanco,18)
    hoja.box(104,123,240,42,'#d4e7ff',0)
    hoja.text(224,151,'10 min',23,azul)
    hoja.arrow(79,166,647,166,tinta,3)
    for minuto,etiqueta,tono in ((20,'Arrival',azul),(25,'A',gris),(30,'B',verde),(40,'C',morado)):
        x=104+(minuto-20)*24
        hoja.line(x,166,x,180,tinta,3)
        hoja.text(x,106,etiqueta,23,tono)
        hoja.text(x,211,'9:'+str(minuto),23,tono)
        hoja.dot(x,166,8,tono)
    hoja.cap('B leaves first after the ten-minute transfer.')


def _nudos(hoja):
    hoja.text(360,46,'A classroom sketch of cords and knots',28,tinta,w=646)
    hoja.box(27,60,666,183,blanco,15)
    hoja.line(67,83,324,83,tinta,8)
    for i,(longitud,nudos) in enumerate(((94,(37,61)),(135,(48,)),(87,(66,)),(111,(25,55,74)),(136,(60,74)))):
        x=96+i*50
        color=(azul,verde,morado)[i%3]
        hoja.line(x,83,x,83+longitud,color,5)
        for nudo in nudos:
            hoja.box(x-8,78+nudo,16,10,color,5)
    hoja.text(505,104,'What can we see?',23,azul)
    hoja.text(505,145,'Cords and knots',23,tinta)
    hoja.text(505,198,'No total is given.',22,gris)
    hoja.cap('The museum card explains a use for a quipu.')


def lectura_ingles_tres(clave):
    n=int(clave)
    h=Lienzo((n-1)%5)
    if n==1:
        tarjetas(h,'A school radio team','Several people shape the interview.',('🎙️','Luis','Hosts the show'),('📒','Renata','Plans the order'),('💬','A listener','Asks about wheels'))
    elif n==2:
        _tiempo(h,'Watching a practice match',[('At first','A possible mistake'),('On the bench','An empty corner'),('By half time','A question for the team')],'A different view reveals a pattern.')
    elif n==3:
        cuadro(h,'A notebook in Corani','Rosa keeps drawing during the group project.',('When','Who','What'),('Saturday','Rosa','Draws'),('Monday','Classmates','Add words'),('Month end','Group','Shows pages'))
    elif n==4:
        cuadro(h,'One stall, two visits','The maker changed the display after lunch.',('Visitor','Time','Order'),('Sara','Morning','By size'),('Joel','Afternoon','By use'))
    elif n==5:
        tarjetas(h,'The bird notebook','A possible match needs more evidence.',('📔','For years','Drawings of tails'),('🎧','Since April','Notes on sounds'),('❓','Together','Check the match'))
    elif n==6:
        cuadro(h,'Choosing how to read','The task helps Mar choose a format.',('Situation','Need','Format'),('On the bus','Follow a story','Audio'),('Preparing a talk','Find a quote','Text'))
    elif n==7:
        _tiempo(h,'A school election in Tacna',[('Last term','One shelf'),('Now','A book record'),('If elected','More classes could join')],'A campaign picture shows a goal.')
    elif n==8:
        tarjetas(h,'The travelling box','The conversation continues in each classroom.',('📕','First class','Adds a question'),('📦','Travelling box','Carries the card'),('💬','Next class','Adds an answer'))
    elif n==9:
        _conexion(h)
    elif n==10:
        cuadro(h,'A message for travelling groups','No departure time has been confirmed.',('Item','Status'),('Morning boat','Postponed'),('Afternoon boat','Under review'),('Update at noon','Confirmed'))
    elif n==11:
        tarjetas(h,'One exhibition pass','A picture of a bus illustrates the theme.',('🏛️','Guided tour','Included'),('🚌','Transport','Arranged separately'),('📓','Booklet','Free and optional'))
    elif n==12:
        cuadro(h,'Reading a road report','A possible cause is not a confirmed cause.',('Detail','Status'),('Road closure','Reported'),('School bus delay','Reported'),('Rain as a cause','Unconfirmed'))
    elif n==13:
        cuadro(h,'Two entrances to one hall','The class needs a route without steps.',('Gate','Distance','Steps'),('Front','Shorter','Several'),('Side','Longer','None'),resaltar=(2,2))
    elif n==14:
        _tiempo(h,'A journey to Iquitos',[('On board','A river drawing'),('On arrival','A missing notebook'),('Next morning','The fish is still inside')],'A paper fish brings back a family memory.')
    elif n==15:
        cuadro(h,'A school parking proposal','The meeting is planned. The site is undecided.',('Source','Location','Next week'),('Notice','Two options','Discussion'),('Draft','One chosen','Work starts'))
    elif n==16:
        tarjetas(h,'A postcard from Lake Paca','A drawing adds what the picture leaves out.',('📷','Photograph','Hills in the water'),('💬','Story','Distant bells'),('✍️','Postcard','A small bell'))
    elif n==17:
        cuadro(h,'Chess results · points per game','Two different results lead to one point each.',('Player','Game one','Game two','Total'),('Julia','1','0','1'),('Luis','0.5','0.5','1'))
    elif n==18:
        _tiempo(h,'National school games · October and November 2026',[('23 October','News of qualification'),('26 October','Scheduled start'),('6 November','Scheduled end')],'A place in the competition is not a medal.')
    elif n==19:
        tarjetas(h,'Sports projects in Maynas','Expected reach is different from attendance.',('👥','118 promoters','Trained'),('📋','13 projects','Designed'),('🏀','Over 1,000','Young people expected'))
    elif n==20:
        cuadro(h,'Comparing two images of dogs','A common subject does not prove a direct link.',('Image','Context'),('Huan','School sports'),('Ceramic vessel','Museum activity'))
    elif n==21:
        cuadro(h,'One play on three afternoons','Only Thursday offers both services.',('Day','Captions','Audio description'),('Tuesday','Yes','No'),('Thursday','Yes','Yes'),('Friday','No','Yes'))
    elif n==22:
        tarjetas(h,'How the cloth bird waits','The pause stays with the reviewer.',('🗣️','One student','Gives the bird a voice'),('🧤','A partner','Moves the wings'),('🎭','Both','Pause together'))
    elif n==23:
        cuadro(h,'A volleyball final in Piura','Valley won the match after losing the first set.',('When','Team','Detail'),('Friday','Coast','Expected to win'),('First set','Coast','Won'),('Next two sets','Valley','Won both'))
    elif n==24:
        h.box(19,12,682,235,blanco,18)
        barras(h,'Theatre attendance · ages 14 and over',[('2019',9.7),('2021',2),('2024',8.6)],'At least once in the previous twelve months','%',10)
    elif n==25:
        tarjetas(h,'The bridge and its communities','The practice is older than both reports.',('🧶','Generations','Knowledge is shared'),('📜','2013','Recognition'),('🌉','June 2025','Another renewal'))
    elif n==26:
        cuadro(h,'The library station in Comas','The service began long before the event.',('Year','Event'),('1959','Library service begins'),('2026','Anniversary activities'))
    elif n==27:
        tarjetas(h,'Looking for the coast in a scene','Small details suggest the setting.',('⚓','The port','Paita'),('🐚','One clue','Shells'),('🌊','Another clue','A seahorse'))
    elif n==28:
        tarjetas(h,'A basket from Chincha','Eggs are one example of delicate items.',('🌿','Material','Cane'),('🧺','Function','Storage and transport'),('🥚','Example','Eggs'))
    elif n==29:
        cuadro(h,'From an object to a character','A description adds action to appearance.',('Source','Clue'),('Museum picture','Animal features'),('Written account','People below'),('Reader','Imagines surprise'))
    elif n==30:
        _nudos(h)
    elif n==31:
        tarjetas(h,'Who added the question?','The class created a voice for the figure.',('🏺','Vessel','A face with ornaments'),('💭','Worksheet','An empty bubble'),('✍️','Student','An imagined voice'))
    elif n==32:
        cuadro(h,'Painted doors from Ayacucho','Visitors may notice different details first.',('Position','Detail'),('Left pair','Flowers by the centre'),('Right pair','A bright shape below'))
    elif n==33:
        tarjetas(h,'A bird list from Alto Mayo','The list counts species rather than birds.',('🌅','One day','10 October 2026'),('📍','Nine sites','In the forest'),('🐦','229 species','On the list'))
    elif n==34:
        tarjetas(h,'An art competition in Aymaraes','The aim is to encourage care for the bear.',('🐻','Subject','An Andean bear'),('🎨','Activity','Painting'),('💬','Another task','Suggest a name'))
    elif n==35:
        cuadro(h,'An underwater forest in Peru','A small share can have a large effect.',('Question','What the study describes'),('How much?','15.1% of total biomass'),('What role?','Influence on other species'))
    elif n==36:
        h.box(19,12,682,235,blanco,18)
        barras(h,'Paper cover · weight in grams',[('Old cover',20),('New cover',10)],'The paper inside stayed the same.','g',20)
    elif n==37:
        tarjetas(h,'A project from Amazonas','The headline needs the word simulated.',('🤖','Project','A robot'),('🔍','Purpose','Identify obstacles'),('🏫','Setting','A simulated space'))
    elif n==38:
        cuadro(h,'At Huaca San Borja','The tactile models are replicas.',('Resource','What it offers'),('Replicas','Shapes to explore'),('Braille','Written information'))
    elif n==39:
        tarjetas(h,'A school library in Raquina','The delivery is only one part of the story.',('🏫','Opening','A library'),('📚','Delivery','Over 250 books'),('❓','Entire collection','Total unknown'))
    elif n==40:
        cuadro(h,'A heritage meeting in Zaña','Later actions need their own evidence.',('Detail','Status'),('January meeting','Reported'),('Protect heritage','Aim'),('Completed repairs','Not stated'))
    elif n==41:
        cuadro(h,'One published entrance rule','The letter was an extra requirement.',('Group','Valid pass','Extra letter'),('First','Yes','Not requested'),('Second','Yes','Requested'),resaltar=(2,2))
    elif n==42:
        _tiempo(h,'A reading club needs a guide',[('Wednesday','Text offered'),('Thursday','Deadline'),('Friday','Practice'),('Monday','New audio')],'The written version could arrive in time.')
    elif n==43:
        cuadro(h,'Giving credit for a school story','A separate line identifies the illustrator.',('Contribution','By whom?'),('Story','Rosa'),('Illustrations','Gabriel'),('Colour choices','Both'))
    elif n==44:
        titulo='Four copies on the shelf'
        h.text(360,46,titulo,28,tinta)
        h.box(24,65,672,176,blanco,16)
        for i,nombre in enumerate(('Pair A','Pair B','Pair C','Still free')):
            x=122+158*i
            color=azul if i<3 else verde
            h.box(x-33,80,66,92,color,5)
            h.line(x-21,84,x-21,166,blanco,3)
            h.text(x+5,134,str(i+1),24,blanco)
            h.text(x,209,nombre,21,color)
        h.cap('Three pairs would need three copies.')
    elif n==45:
        tarjetas(h,'A school story festival','The comments focus on the story.',('✍️','Team','Invented name'),('📖','Board','Story pages'),('💬','Readers','A favourite scene'))
    elif n==46:
        cuadro(h,'One film, two ways of following it','Leo also values the names of places.',('Reader','Clue','What changes?'),('Eva','Narration','Season'),('Leo','Colour of water','Season'))
    elif n==47:
        cuadro(h,'Check the place beside each number','These reports cover two groups of writers.',('Region','Schoolchildren'),('Madre de Dios','8'),('Amazonas','31'))
    elif n==48:
        tarjetas(h,'A shared story for every class','The story stays the same. The format can change.',('📱','Editorial','One digital pack'),('💌','Reader','Paper can help'),('📚','Revision','Several formats'))
    else:
        raise ValueError(clave)
    salida = h.out()
    if n == 24:
        salida = salida.replace('9,7%', '9.7%').replace('8,6%', '8.6%')
    return salida
