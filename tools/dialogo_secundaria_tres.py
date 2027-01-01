"""Lectura crítica de fuentes peruanas en tercero de secundaria."""
from figures import SVG as Lienzo, ink as tinta, white as blanco, blue as azul, mint as verde, violet as morado
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo
from geografia_secundaria_dos import _barras as barras, _fichas as fichas, _tramos as franjas, _cuadros as filas
from geografia_secundaria_tres import matriz
from tecnica_secundaria_dos import _cronograma as horario

cielo = '#e3efff'
menta = '#d8f5ed'
lila = '#efe7ff'


def torres(h):
    titulo(h,'Chankillo · trece referencias en el horizonte')
    h.box(47,66,626,132,cielo,13)
    for i,altura in enumerate((38,42,48,53,56,58,60,57,53,49,45,42,40)):
        x=84+46*i
        h.box(x-15,196-altura,30,altura,'#9e6045',2)
        h.text(x,226,i+1,19,tinta)
    for x,y in ((84,112),(360,96),(636,112)):
        h.dot(x,y,19,'#ffbe38','#d7840a',2)
    h.line(51,197,669,197,tinta,3)
    h.cap('Posiciones del Sol en fechas distintas · esquema sin escala')


def mes(h):
    titulo(h,'Ejemplo · la luna llena pascual cae jueves 10')
    for i,dia in enumerate(('Jueves','Viernes','Sábado','Domingo')):
        x=126+156*i
        h.box(x-70,69,140,148,[lila,cielo,cielo,menta][i],15)
        h.text(x,103,dia,22,tinta)
        h.text(x,159,10+i,42,[morado,azul,azul,verde][i])
        h.text(x,197,['Referencia','+1 día','+2 días','+3 días'][i],20,tinta)
    h.cap('El siguiente domingo es 13 en este calendario ficticio')


def consulta(h):
    titulo(h,'Una norma y un estudio pueden cumplir tareas distintas')
    h.box(45,67,290,160,cielo,14)
    h.box(385,67,290,160,menta,14)
    for x,anio,verbo,texto,c in [(190,2010,'Reconoce','Expresiones de pueblos',azul),(530,2021,'Propone','Separar el párrafo',verde)]:
        h.text(x,106,anio,24,tinta)
        h.text(x,154,verbo,31,c)
        h.text(x,197,texto,21,tinta,w=271)
    h.cap('Para afirmar una reforma hay que verificar su aprobación')


def dialogo_tres(clave):
    n=int(clave)
    h=Lienzo((n-1)%5)
    h.box(19,12,682,235,blanco,18)
    if n==1:
        torres(h)
    elif n==2:
        tarjetas(h,'Chankillo · una vasija y dos hipótesis',[('🏺','Hallazgo','Pieza fragmentada'),('🔍','Hipótesis A','Una ofrenda ritual'),('📖','Hipótesis B','Un conflicto')],'El contexto permite examinar explicaciones alternativas')
    elif n==3:
        fichas(h,'Dos fechas distintas en junio de 2024',[('Informe del IGP','20 de junio','Solsticio en hora peruana'),('Conmemoración','21 de junio','Jornada internacional')],'Una fecha de calendario y una efeméride astronómica')
    elif n==4:
        mes(h)
    elif n==5:
        matriz(h,'Eclipse de Luna · 5 de mayo de 2023',['Pregunta','Respuesta del IGP'],[('Fenómeno',['¿Ocurrió?','Sí, penumbral']),('Visibilidad',['¿Desde el Perú?','No era visible'])],'La crónica de Piura combina un dato y una metáfora')
    elif n==6:
        tarjetas(h,'Pachacámac · preguntas sobre el oráculo',[('🏛️','Lugar','Santuario'),('👥','Visitas','Pedir consejo'),('📖','Fuente','Relato del museo')],'Una visita no prueba el cumplimiento de una predicción')
    elif n==7:
        matriz(h,'Chavín · reconocer capas de tiempo',['Componente','Evidencia'],[('Arquitectura',['Galería antigua','Arqueología']),('Protección',['Cubierta actual','Intervención'])],'Una fotografía reciente puede reunir épocas diferentes')
    elif n==8:
        tarjetas(h,'Lambayeque · una muestra con 35 bienes',[('🏛️','Museo','Organiza la muestra'),('🤝','Hermandad','Explica la devoción'),('📝','Estudiantes','Reinterpretan piezas')],'Distinguir procedencia, custodia y creación escolar')
    elif n==9:
        barras(h,'Quelccaya · cambio de superficie en cuarenta años',[('Inicial',100),('Posterior',42)],'INAIGEM · diferencia de 58 km² en la comparación',' km²',100)
    elif n==10:
        fichas(h,'Hatun Q’ero · alcances de una invitación',[('Anuncio cultural','Conocer la ruta','Fuente pública'),('Uso de imágenes','Verificar permiso','Cada uso tiene su contexto')],'Visitar y reproducir una ceremonia son decisiones distintas')
    elif n==11:
        filas(h,'Ácora · cuatro registros escolares ficticios',[(4,'Se anticipó lluvia en cuatro ocasiones'),(3,'Llovió en tres de esas cuatro ocasiones')],4,'Tres coincidencias no demuestran una regla universal')
    elif n==12:
        tarjetas(h,'El Misti en un boletín de Arequipa',[('⛰️','Paisaje','Vínculo con el lugar'),('📊','Investigación','Datos del IGP'),('📰','Comunicación','Fuente y fecha')],'El sentido cultural y el análisis de riesgos tienen voz propia')
    elif n==13:
        filas(h,'Erosión · comparación ilustrativa de suelo perdido',[(12,'Referencia del ejemplo · 12 unidades'),(9,'Comparación · 9 unidades con la misma escala')],12,'La diferencia de 3 unidades representa el 25 % de 12')
    elif n==14:
        matriz(h,'Huaytapallana · antes de comparar fotografías',['Imagen A','Imagen B'],[('Estación',['Seca','Lluviosa']),('Lugar',['Punto conocido','Mismo punto']),('Fecha',['Año anterior','Año reciente'])],'Caso ficticio · la estación cambia entre las dos imágenes')
    elif n==15:
        filas(h,'Una campaña escolar ficticia durante una celebración',[(12,'Meta de 12 puntos para residuos'),(9,'Instalación comprobada de 9 puntos')],12,'Se alcanzó el 75 % de la meta · falta evaluar la limpieza')
    elif n==16:
        barras(h,'Río Rímac · turbiedad en setiembre de 2026',[('Mínimo',20),('Promedio',36.6),('Máximo',70.7)],'INEI · recorrido entre extremos de 50,7 UNT',' UNT',80)
    elif n==17:
        tarjetas(h,'Cómo leer un registro colonial de ofrendas',[('📜','Acción','Ofrenda descrita'),('🔎','Juicio','La voz del autor'),('💬','Pregunta','¿A quién se oyó?')],'El propósito del registro influye en lo que se conserva')
    elif n==18:
        fichas(h,'Taqui Onccoy · catalogar dos menciones',[('Diferencia','Grafías','Formas de escribir el nombre'),('Coincidencia','Esperanza','Se menciona un retorno')],'Contrastar fechas, lugares y actores antes de contar')
    elif n==19:
        matriz(h,'Un paisaje pintado · caso de museo',['Se observa','Se investiga'],[('Paisaje',['Montaña','Sentido local']),('Símbolo',['Imagen cristiana','Uso y contexto'])],'La presencia conjunta admite más de una interpretación')
    elif n==20:
        fichas(h,'Tribunal de Lima · dos unidades de registro',[('Personas procesadas','1477','Quiénes fueron procesados'),('Juicios','1526','Procesos registrados')],'La diferencia de 49 no identifica casos individuales')
    elif n==21:
        tarjetas(h,'Pachacamilla · dar nombre a los aportes',[('🖼️','Pintura','Creación del mural'),('🤝','Cofradía','Organización'),('📖','Historia','Contexto y fuente')],'Reconocer aportes sin atribuir las mismas ideas a todos')
    elif n==22:
        fichas(h,'Educación en el altiplano puneño',[('Fines del siglo XIX','Iniciativa local','Zúñiga Camacho'),('Encuentro de 1911','Colaboración','Stahl y Zúñiga Camacho')],'Un aliado que llega después puede fortalecer un proyecto')
    elif n==23:
        matriz(h,'El alcance de la reforma de 1915',['Pregunta','Alcance'],[('Historia legal',['¿Qué cambió?','Una exclusión']),('Vida cultural',['¿Qué existía?','Prácticas diversas'])],'El reconocimiento legal y el origen cultural tienen fechas propias')
    elif n==24:
        fichas(h,'Perú · tres referencias constitucionales',[('1933','Cultos','Artículo 232'),('1979','Autonomía','Artículo 86'),('1993','Colaboración','Artículo 50')],'Cada referencia destaca un aspecto diferente de la relación')
    elif n==25:
        matriz(h,'Población censada de 12 años a más · categoría católica',['Personas','Participación'],[('2007',['16 956 722','81,3 %']),('2017',['17 635 339','76,0 %']),('Cambio',['+678 617','−5,3 puntos'])],'INEI · el número sube y la participación porcentual baja')
    elif n==26:
        matriz(h,'Censo 2017 · dos categorías de personas de 12 años a más',['Personas','Porcentaje'],[('Otra',['1 115 872','4,8 %']),('Ninguna',['1 180 361','5,1 %'])],'La nota del gráfico explica qué tradiciones agrupa «otra»')
    elif n==27:
        matriz(h,'Registro de entidades · hitos seleccionados',['Acción','Alcance'],[('2003',['Creación','Registro inicial']),('2010',['Nueva ley','Cambio de nombre']),('2021',['Modificación','Se retira el mínimo'])],'Declarar una cantidad es distinto de superar un mínimo')
    elif n==28:
        franjas(h,'Desglose de la tabla 5 · número de entidades',[('Iglesias evangélicas',129),('Org. misioneras',18),('Otras categorías',20)],'129 + 18 forman el subtotal de 147 · total de la tabla, 167')
    elif n==29:
        fichas(h,'Comparar dos publicaciones del Ministerio de Justicia',[('Informe de 2021','167 entidades','Cifra del informe'),('Nota de 2026','226 entidades','Inscritas desde 2016')],'Antes de interpretar la diferencia, comprobar las definiciones')
    elif n==30:
        tarjetas(h,'Una inscripción comunicada en 2022',[('🏛️','Entidad','Iglesia ortodoxa'),('📄','Certificado','Registro voluntario'),('🔍','Alcance','Administrativo')],'El certificado acredita una inscripción en el Perú')
    elif n==31:
        matriz(h,'Tabla 6 del informe · recálculo de eventos',['Eventos','Acumulado'],[('2011 a 2015',['45','45']),('2016 a 2020',['43','88']),('2021',['2','90'])],'El total impreso de 88 coincide con el corte en 2020')
    elif n==32:
        fichas(h,'Dos destinatarios de una guía de acogida',[('Personas','Actividad abierta','Participación libre'),('Instituciones','Colaboración','Representación acreditada')],'Las condiciones de un trámite dependen de su propósito')
    elif n==33:
        franjas(h,'Pauta de la muestra · diez puntos por evidencias',[('Contexto',4),('Explicación',4),('Fuentes',2)],'Se evalúa la comprensión respetando la libertad de conciencia')
    elif n==34:
        matriz(h,'Investigar el cierre de una biblioteca',['Pregunta','Relevancia'],[('Testigo',['¿Qué vio?','El hecho']),('Bitácora',['¿A qué hora?','La fecha y hora']),('Convicciones',['¿Qué profesa?','Dato ajeno al caso'])],'El dato religioso no determina la credibilidad del testimonio')
    elif n==35:
        tarjetas(h,'Una actividad escolar y dos artículos de la Convención',[('💬','Artículo 12','Escuchar su opinión'),('🧭','Artículo 14','Orientar y respetar'),('📝','Seguimiento','Explicar el acuerdo')],'Ajustar la orientación al desarrollo de la persona')
    elif n==36:
        horario(h,'Minutos desde las 15:00 · coincidencia de 15 minutos',90,[0,20,45,60,90],[('Charla',[(20,45,'Charla',0),(45,60,'15',2)]),('Lectura',[(45,60,'15',2),(60,90,'Lectura',1)])],'Los dos usos coinciden de 15:45 a 16:00 en el ejemplo')
    elif n==37:
        tarjetas(h,'Qué examinar en una solicitud de objeción',[('📜','Deber legal','¿Está identificado?'),('⚖️','Conflicto','¿Qué se alega?'),('📝','Atención','Vía competente')],'Una preferencia de horario no acredita el supuesto legal')
    elif n==38:
        matriz(h,'Patrimonio cultural · dos preguntas de cuidado',['Aspecto','Fuente posible'],[('Edificio',['Deterioro','Informe técnico']),('Festividad',['Continuidad','Voces de portadores'])],'Decidir prioridades exige criterios vinculados al tipo de bien')
    elif n==39:
        fichas(h,'El Tribunal distingue dos cuestiones',[('Símbolo en una sala','Contexto','Interpretación cultural'),('Pregunta personal','Reserva','Pertinencia para el caso')],'Observar un objeto y revelar convicciones son actos distintos')
    elif n==40:
        consulta(h)
    elif n==41:
        tarjetas(h,'Encuentro de paz recordado por el Ministerio en 2026',[('💬','Participantes','Varias tradiciones'),('🤝','Encuentro','Un fin común'),('📜','Mensaje','Solidaridad')],'Coincidir en un propósito permite conservar distintos motivos')
    elif n==42:
        matriz(h,'Abu Dabi y Tacna · separar las atribuciones',['Fuente','Qué muestra'],[('Abu Dabi',['Documento de 2019','Dos firmantes']),('Tacna',['Fotografía','Una mezquita'])],'La fotografía local no atribuye la firma del documento')
    elif n==43:
        tarjetas(h,'Un relato histórico y los límites de una atribución',[('📖','Fuente','¿Quién intervino?'),('🗓️','Época','¿En qué momento?'),('⚖️','Justicia','Evitar prejuicios')],'Una identidad compartida no transmite responsabilidad')
    elif n==44:
        fichas(h,'Puentes de Fe · duración según la nota de 2026',[('Producción','43 ediciones','Serie de televisión'),('Cada edición','5 minutos','Duración indicada'),('Total','215 minutos','3 h y 35 min')],'El tiempo de producción no mide el impacto en la audiencia')
    elif n==45:
        filas(h,'Panel simulado · seguimiento de las propuestas',[(4,'Cuatro propuestas desarrolladas en el panel'),(2,'Dos propuestas recogidas en la síntesis')],4,'La relatoría recoge la mitad · conviene revisar su criterio')
    elif n==46:
        matriz(h,'Preguntas sobre el significado de un nevado',['Pregunta','Evidencia'],[('Superficie',['¿Cuánto mide?','Imágenes a escala']),('Cultura',['¿Qué significa?','Voces locales']),('Cuidado',['¿Qué priorizar?','Razones y datos'])],'El método de investigación depende de la pregunta')
    elif n==47:
        fichas(h,'Dos preocupaciones compatibles en una muestra',[('Clara','Dar contexto','Memoria cultural'),('Bruno','Evitar coacción','Libertad de conciencia')],'Una exposición documental puede atender ambos pedidos')
    elif n==48:
        matriz(h,'Ejemplo · residuos de papel por asistente',['Residuos','Asistentes','Razón'],[('Inicial',['60','120','0,5']),('Posterior',['48','80','0,6'])],'El total baja, pero la razón por asistente aumenta')
    else:
        raise ValueError(clave)
    return h.out()
