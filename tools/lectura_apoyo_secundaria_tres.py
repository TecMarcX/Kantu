"""Apoyos visuales de lectura en castellano para tercero de secundaria."""
from figures import SVG as Lienzo, ink as tinta, white as blanco, blue as azul, mint as verde, violet as morado
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo
from geografia_secundaria_dos import _fichas as fichas, _tramos as franjas
from geografia_secundaria_tres import matriz

cielo = '#e3efff'
menta = '#d8f5ed'
lila = '#efe7ff'


def reloj(h):
    titulo(h,'Huamanga · lo que el reloj no cuenta')
    for i,momento in enumerate(('Discurso','Recorrido','Regreso')):
        x=142+218*i
        h.dot(x,130,54,cielo,azul,3)
        h.line(x,130,x,88,tinta,5)
        h.line(x,130,x,159,tinta,7)
        h.dot(x,130,6,morado)
        h.dot(x,80,3,azul)
        h.dot(x,180,3,azul)
        h.dot(x-50,130,3,azul)
        h.dot(x+50,130,3,azul)
        h.text(x,218,momento,22,tinta)
    h.cap('Pasan varias actividades y las agujas siguen en las seis')


def costura(h):
    titulo(h,'El Titicaca en la imagen del telar')
    for i,rotulo in enumerate(('Sobre el agua','Entre los hilos')):
        x=43+321*i
        h.box(x,68,310,125,[cielo,lila][i],15)
        for paso in range(5):
            if i:
                h.line(x+30+62*paso,80,x+30+62*paso,179,morado,3)
                h.line(x+17,89+21*paso,x+291,89+21*paso,verde,6)
            else:
                h.line(x+17,89+21*paso,x+291,173-21*paso,azul,3)
        h.text(x+155,224,rotulo,23,tinta)
    h.cap('La estela se borra con el viento y la franja tejida permanece')


def intervalo(h):
    titulo(h,'Copal Sacha · una franja de variación anual')
    h.box(114,96,246,46,cielo,7)
    h.box(360,96,246,46,menta,7)
    h.line(114,141,606,141,tinta,3)
    for i,porcentaje in enumerate(('−5 %','0 %','+5 %')):
        x=114+246*i
        h.line(x,90,x,151,tinta,3)
        h.text(x,182,porcentaje,24,tinta)
    h.text(237,129,'Disminución',22,azul)
    h.text(483,129,'Aumento',22,verde)
    h.text(360,222,'Horizonte indicado en el mapa · 2030 a 2065',21,tinta)
    h.cap('El intervalo admite el cero · no es un pronóstico diario')


def lectura_apoyo_tres(clave):
    n=int(clave)
    h=Lienzo((n-1)%5)
    h.box(19,12,682,235,blanco,18)
    if n==1:
        reloj(h)
    elif n==2:
        tarjetas(h,'Una palabra en el recado de la directora',[('🪙','Tesorera','Piensa en monedas'),('🪑','Carpintera','Busca el asiento'),('📝','Reverso','Pide cuatro piezas')],'«Depositar» recuerda el equívoco cuando ya se ha aclarado')
    elif n==3:
        matriz(h,'La caja oculta en el cajón de la escena',['¿Ve a Mara?','¿Sabe dónde está?'],[('Público',['Sí','Desde el inicio']),('Tomás y Nelly',['Entran después','Aún la buscan'])],'El público puede anticipar el hallazgo')
    elif n==4:
        matriz(h,'Cajabamba · pistas de una carta',['Marca de libreta','Indicio personal'],[('Rosa',['Elástico negro','Visitante']),('Elvira',['Cinta verde','Lavó los pinceles'])],'La firma identifica a quien escribe «yo»')
    elif n==5:
        tarjetas(h,'Juliaca · una regla cada vez más exagerada',[('💬','Conversación','Bajar la voz'),('✏️','Lápiz','Silenciar la viruta'),('💭','Pensamiento','Lo oye el inspector')],'El último pedido hace visible la sátira')
    elif n==6:
        fichas(h,'Monsefú · las partes del aviso aclarado',[('Objeto','Seis cajas','Cantidad y nombre'),('Característica','Tapas azules','Junto a las cajas'),('Destinatarias','Artesanas','Al final del aviso')],'El orden de los grupos de palabras ayuda a evitar una confusión')
    elif n==7:
        matriz(h,'La casaca antes y después del viaje',['Mangas','Marco de la puerta'],[('Partida',['Dos dobleces','Una marca azul']),('Regreso',['No cubren la muñeca','Cinco marcas más'])],'La frecuencia de las marcas no se especifica')
    elif n==8:
        fichas(h,'El concurso de lectura en Moyobamba',[('Finalidad','Prestar libros','Animar a leer'),('Criterio aplicado','Sin arrugas','Gana el armario cerrado')],'Un ejemplar sin uso también puede quedar intacto')
    elif n==9:
        costura(h)
    elif n==10:
        matriz(h,'Puerto Maldonado · dos voces y una ausencia',['Crónica','Acta'],[('Transporte',['Los remos','Dos personas']),('Escuela',['Los cuadernos','Tres delegados']),('Otra ribera',['Se habla de ella','Sin asistentes'])],'¿Quiénes aún no han explicado su punto de vista?')
    elif n==11:
        tarjetas(h,'La ventana de Chimbote · un patio distinto',[('⚽','Antes','Golpes de pelota'),('👂','Ahora','Escoba y pasos'),('✉️','Explicación','El amigo se mudó')],'Se vuelve perceptible el sonido que antes pasaba inadvertido')
    elif n==12:
        matriz(h,'Huancayo · la petición que cambia de sentido',['Palabra inicial','Qué se pide'],[('Compra',['Guárdeme','Dos choclos']),('Olvido',['Guárdeme','La bolsa']),('Reunión',['Guárdeme','Un sitio para hablar'])],'La fórmula se repite y el propósito se transforma')
    elif n==13:
        titulo(h,'Barranco · el corte del verso crea una espera')
        h.box(52,72,616,67,cielo,15)
        h.box(52,150,616,67,lila,15)
        h.text(82,116,'Después dejé pasar',29,azul,True,535,'start')
        h.text(82,194,'el miedo de no reconocer la calle.',28,morado,True,535,'start')
        h.cap('El complemento cambia de un peatón a una emoción')
    elif n==14:
        fichas(h,'Dos sentidos del título «Reservado»',[('En la sala','Una butaca','Se cede a la niña'),('En la libreta','Una página','Se espera una respuesta')],'El espacio cambia y la conversación con el hermano continúa')
    elif n==15:
        matriz(h,'Tarma · tres versiones imaginadas',['Acción del zorro','Motivo'],[('Abuelo',['Devuelve el objeto','Dormir']),('Hermana',['Devuelve el objeto','Ocultarse']),('Primo',['Devuelve el objeto','Recibir tunas'])],'El mismo desenlace admite intenciones diferentes')
    elif n==16:
        tarjetas(h,'La invitación que regresa al muelle',[('🛶','Presente','Una mujer invita'),('🎨','Hace tres años','Dibujo mojado'),('🤝','Presente','La pasajera invita')],'«Todavía hay sitio» cambia de voz después del recuerdo')
    elif n==17:
        fichas(h,'El bofedal explicado en dos fuentes',[('Descripción','Suelo saturado','Vegetación en cojines'),('Analogía','Una esponja','Retiene y libera agua')],'Cada fuente aporta un aspecto del mismo ambiente')
    elif n==18:
        fichas(h,'Inventario comunicado por el INAIGEM en 2026',[('Cantidad','4518','Glaciares'),('Superficie','1103,46 km²','Extensión'),('Volumen','26,11 km³','Hielo estimado')],'Los exponentes distinguen superficie y volumen')
    elif n==19:
        matriz(h,'Río Tumbes · caudal citado en m³/s',['03:00','08:00'],[('Cabo Inga',['2127,09','Sin dato aquí']),('El Tigre',['Sin dato aquí','1964,50'])],'El fragmento compara lugares y horas diferentes')
    elif n==20:
        matriz(h,'Moquegua · cada dato con su unidad',['Número','Magnitud'],[('Reservorios',['8','Cantidad']),('Canales',['0,25 km','Longitud']),('Praderas',['200 ha','Superficie'])],'«Cosecha de agua» alude a la gestión de las lluvias')
    elif n==21:
        fichas(h,'Dos sentidos de «nuevo» en notas sobre fauna',[('Pampas del Heath','Registro en el Perú','6 de 44 especies de escarabajos'),('Cuenca del río Tigre','Nueva especie','Descripción de un pez')],'Se informa de avances en el conocimiento de la fauna')
    elif n==22:
        tarjetas(h,'Lago Junín · evidencias de una colonia reproductiva',[('🦩','Adultos','Más de 1500'),('🪺','Nidos','Cientos activos'),('🔍','Polluelos','Más de cien')],'Los nidos y las crías aportan indicios específicos de anidación')
    elif n==23:
        matriz(h,'El sentido de «crucero» en una nota pesquera',['Expresión','Qué indica'],[('Medio',['20 embarcaciones','Flota prevista']),('Propósito',['Estimar biomasa','Masa conjunta']),('Distribución',['Ubicación','Dónde se encuentran'])],'Anunciar la expedición es distinto de presentar sus resultados')
    elif n==24:
        intervalo(h)
    elif n==25:
        franjas(h,'Chiclín · ocho músicos previstos para el 1 de enero de 1951',[('Músicos de viento',5),('Músicos de batería',3)],'El contrato indica una franja de 10:00 a 18:00')
    elif n==26:
        matriz(h,'Moquegua · el verbo aclara el sustantivo',['Acción','Contexto'],[('Recuas',['Transportar botijas','Animales de carga']),('Poderes',['Otorgar autorización','Representación'])],'Las escrituras informan sobre comercio y actos jurídicos')
    elif n==27:
        tarjetas(h,'Francisco Mazuelos en la Moquegua virreinal',[('📜','Trayectoria','Obtuvo la libertad'),('👤','Suposición','La mirada del conde'),('📖','Relato actual','Juicio del autor')],'Distinguir una situación histórica de la creencia de un personaje')
    elif n==28:
        matriz(h,'Dos archivos regionales y un aniversario en 2026',['Creación','Inicio de funciones'],[('Loreto',['Noviembre de 1976','Octubre de 1988']),('Junín',['Noviembre de 1976','Enero de 1988'])],'Los cincuenta años corresponden a la creación institucional')
    elif n==29:
        matriz(h,'Biblioteca Nacional del Perú · enero a octubre de 2026',['Materiales','Finalidad'],[('Prevención',['21 166','Reducir riesgos']),('Digitalización',['1773','Facilitar la consulta']),('Restauración',['66','Estabilizar el original'])],'Un material puede recibir más de una acción')
    elif n==30:
        fichas(h,'Tres tareas en torno al teatro de Victoria Santa Cruz',[('Creación','Victoria Santa Cruz','Material de 1958 a 1990'),('Compilación','Octavio Santa Cruz','Reúne los materiales'),('Difusión','Ministerio de Cultura','Presentación de 2026')],'La fecha de una publicación no fija la fecha de creación')
    elif n==31:
        fichas(h,'El homenaje y la feria del Cusco',[('11 de diciembre','Matasello','Emisión de Serpost en 2026'),('24 de diciembre','Feria artesanal','Fecha de la celebración')],'La marca postal recuerda una tradición sin trasladar la feria')
    elif n==32:
        tarjetas(h,'Dos públicos para un diseño escolar',[('🎨','2025','Dibujo en concurso'),('✉️','2026','Estampilla postal'),('🚦','Mensaje','Educación vial')],'La finalidad del mensaje requiere una evaluación de sus efectos')
    elif n==33:
        fichas(h,'Juegos Florales · fechas de las noticias de octubre de 2026',[('Día 17','Participarán','Previsión'),('Día 19','Participan','Inicio comunicado'),('Día 24','Clausuró','Balance publicado')],'La fecha de una noticia y la fecha del hecho pueden diferir')
    elif n==34:
        franjas(h,'Chan Chan · plazas del ciclo de capacitación',[('Vidrio pintado',50),('Cerámica',50),('Hilado y tejido',20)],'Las 120 plazas corresponden al ciclo y no al aforo del domingo')
    elif n==35:
        franjas(h,'Último acceso al teatro · asistentes de 14 años a más en 2024',[('Compra propia',31.5),('Entrada libre',53),('Pago de terceros',15.5)],'Porcentajes de personas asistentes · Ministerio de Cultura')
    elif n==36:
        matriz(h,'Dos noticias del MTC · diciembre de 2026',['Longitud','Fase comunicada'],[('Huancavelica',['27,43 m','Culminación']),('San Martín',['60 m','Inicio del montaje'])],'Son puentes diferentes y los verbos se refieren a obras distintas')
    elif n==37:
        franjas(h,'Expedientes para siete desembarcaderos pesqueros',[('Tumbes',2),('Piura',5)],'Se anunció financiamiento para preparar los documentos')
    elif n==38:
        fichas(h,'La promesa destacada y la precisión pequeña',[('Titular del ejemplo','Toda la libreta','Afirmación absoluta'),('Detalle','Solo la cubierta','60 % de fibra reciclada')],'Para publicar el dato faltaría comprobar su sustento')
    elif n==39:
        matriz(h,'Verificación de una nota editorial de diciembre de 2026',['Expresión','Resultado'],[('Por años',['21 + 48','69']),('Por públicos',['35 + 23 + 11','69']),('Otra frase',['Total mencionado','70'])],'La diferencia de un título requiere una aclaración')
    elif n==40:
        fichas(h,'Santuario Histórico de Machupicchu · dos fuentes',[('Video','Una osa y su cría','Individuos en la escena'),('Investigaciones','Cerca de 70 osos','Estimación del santuario')],'La cámara registra una escena dentro de un ámbito mayor')
    elif n==41:
        matriz(h,'Llegada a Lima · dos lecturas ficticias',['Detalle observado','Interpretación'],[('Alma',['Cruces y vías','Incertidumbre']),('José',['Cruces y vías','Orientación'])],'Distingue la mirada del visitante de la voz del artista')
    elif n==42:
        tarjetas(h,'Qué puede cambiar en una tradición artesanal',[('🧶','Aprender','Una técnica común'),('🎨','Decidir','Conservar o adaptar'),('💬','Contrastar','Oír a los creadores')],'Un solo ejemplo no describe las decisiones de todos los talleres')
    elif n==43:
        fichas(h,'Dos enfoques de la noticia sobre vicuñas',[('Ambiente','Más de 40 000','Vicuñas en siete áreas'),('Actividad local','25 organizaciones','Salinas y Aguada Blanca')],'Las cantidades se refieren a unidades y ámbitos distintos')
    elif n==44:
        tarjetas(h,'Una situación en Piura · datos que conviene conservar',[('🏢','Ingreso','Otras personas pasan'),('👥','Diferencia','Una usuaria espera'),('💬','Comentario','Alusión a su origen')],'Poder entrar no implica haber recibido el servicio')
    elif n==45:
        matriz(h,'Biblioteca Nacional · dos formas de ampliar el acceso',['Iniciativa','Recursos'],[('Iquitos, 2025',['Guía de servicios','Braille y macrotipo']),('Lima, 2026',['Recorrido','Equipos de lectura'])],'Una aspiración de acceso amplio y dos avances concretos')
    elif n==46:
        fichas(h,'Libros viajeros · cifras de distinta naturaleza',[('Personas','6081','Usuarios atendidos'),('Territorio','9 regiones','Ámbito de atención'),('Actividades','15 sesiones','Mediación virtual')],'La pregunta de Inés pertenece al relato ficticio')
    elif n==47:
        matriz(h,'Un salón para dos actividades · prueba del viernes',['Interés','Horario'],[('Teatro',['Oír los diálogos','15:00 a 16:00']),('Lectura',['Grabar reseñas','16:00 a 17:00'])],'El lunes se revisará si el acuerdo funcionó')
    elif n==48:
        tarjetas(h,'Tres miradas sobre un premio de teatro',[('🏆','Noticia','Logro de un colegio'),('📰','Editorial','Juicio sobre la región'),('💬','Carta','¿A quién se evaluó?')],'Una categoría nacional no mide a toda la población')
    else:
        raise ValueError(clave)
    return h.out()
