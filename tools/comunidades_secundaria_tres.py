"""Lectura de perfiles, filtros, fuentes y proyectos compartidos de tercero."""
from figures import SVG as Lienzo, ink as tinta, white as blanco, blue as azul, mint as verde, violet as morado, drawicon as pictograma
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo, _comparar as comparar
from geografia_secundaria_dos import _fichas as fichas, _tramos as franjas, _barras as barras
from geografia_secundaria_tres import matriz
from comunidades_secundaria_dos import _preguntas as preguntas, _secuencia as secuencia, _doble as doble

cielo = '#e3efff'
menta = '#d8f5ed'
lila = '#efe7ff'


def avatar(h):
    titulo(h,'Tarapoto · un símbolo en dos versiones')
    for centro,fondo in [(198,cielo),(522,menta)]:
        h.box(centro-150,64,300,130,fondo,16)
        if centro==198:
            pictograma(h,centro-99,110,'🏫',53)
            pictograma(h,centro+100,100,'🕒',45)
            h.text(centro+95,169,'Placa',22,tinta)
        h.path(f'M{centro-25} 139 Q{centro-90} 74 {centro-5} 106 L{centro+4} 129 Z',azul)
        h.path(f'M{centro-40} 175 L{centro-21} 126 L{centro+5} 119 L{centro+20} 101 L{centro+33} 106 L{centro+73} 100 L{centro+34} 116 L{centro+3} 154 L{centro-16} 154 Z',verde)
        h.path(f'M{centro-14} 128 L{centro-41} 80 L{centro+4} 114 Z',morado)
        h.dot(centro+22,110,3,blanco)
    h.text(198,225,'Foto con pistas',23,tinta)
    h.text(522,225,'Dibujo del equipo',23,tinta)
    h.cap('Reducir la vista no elimina el fondo del archivo')


def pasos_filtrados(h,titulo_panel,filas,pie):
    titulo(h,titulo_panel)
    for i,(titulo_fila,detalle)in enumerate(filas):
        ancho=625-84*i
        x=(720-ancho)/2
        y=63+58*i
        h.box(x,y,ancho,49,[cielo,menta,lila][i],14)
        h.text(352,y+33,titulo_fila,22,[azul,verde,morado][i],w=ancho/2-36,align='end')
        h.text(370,y+33,detalle,22,tinta,w=ancho/2-33,align='start')
    h.cap(pie)


def calendario(h,titulo_panel,filas,pie):
    titulo(h,titulo_panel)
    for i,dia in enumerate(['Lun','Mar','Mié','Jue','Vie']):
        h.text(229+98*i,86,dia,21,tinta)
    for j,(rotulo,turnos) in enumerate(filas):
        alto=136/len(filas)
        centro=95+alto*(j+.5)
        h.text(163,centro+7,rotulo,21,tinta,w=120,align='end')
        for i,turno in enumerate(turnos):
            centro_x=229+98*i
            h.box(centro_x-46,centro-alto/2+3,92,alto-6,[cielo,menta,lila][j] if turno else '#edf1f7',10)
            h.text(centro_x,centro+7,turno or '·',21,[azul,verde,morado][j],w=80)
    h.cap(pie)


def referencia(h):
    titulo(h,'Cómo se localiza una frase del Club Arena')
    for i,(texto,rol)in enumerate([('Club Arena','Autor'),('2026','Año'),('«El patio también sirve para leer»','Fragmento literal'),('p. 9','Página')]):
        x=[99,210,417,618][i]
        ancho=[128,77,314,75][i]
        h.box(x-ancho/2,77,ancho,71,[cielo,menta,lila,cielo][i],15)
        h.text(x,121,texto,22,tinta,w=ancho-8)
        h.arrow(x,155,x,184,verde,3)
        h.text(x,218,rol,20,azul,w=ancho+10)
    h.cap('Ejemplo ficticio · el orden varía, la atribución se conserva')


def comunidades_tres(clave):
    n=int(clave)
    h=Lienzo((n-1)%5)
    h.box(19,12,682,235,blanco,18)
    if n==1:
        doble(h,'Nube · dos perfiles con aportes distintos','La ruta diaria queda fuera de las dos tarjetas',('📚','Lectura','Dibujar finales y compararlos'),('🌧️','Ciencia','Ordenar registros de lluvia'))
    elif n==2:
        avatar(h)
    elif n==3:
        matriz(h,'Chulucanas · alcance del uso de una foto',['Mural interno','Convocatoria'],[('Periodo',['Junio','Agosto']),('Lectores',['Aula','Público externo']),('Uso',['Mostrar trabajos','Invitar a participar'])],'Cambian las tres condiciones de la autorización')
    elif n==4:
        preguntas(h,'Club Rutas de Lectura · atribución de la voz','Tener permiso para escribir no equivale a dirigir el colegio',('Una integrante','Propone ampliar la atención del sábado'),('El club','Acordó comparar dos horarios'),('La dirección','Aún no comunica una decisión'))
    elif n==5:
        franjas(h,'Cinco integrantes previstos en el ensayo',[('Coordinación',1),('Aceptaciones',3),('Pendiente',1)],'Cuatro confirmados · falta una respuesta y el cierre')
    elif n==6:
        secuencia(h,'Ica · corrección de un compromiso','Dos recreos de prueba en lugar de todo el mes',('Aporte','Señalar el cambio'),('Edición','Restituir el plazo'),('Revisión','Cotejar el acuerdo'))
    elif n==7:
        tarjetas(h,'Tres nombres para reconocer al escucharlos',[('⏰','Puente','Horarios'),('🗺️','Puente','Mapas'),('📖','Puente','Relatos')],'La función escrita distingue a cada equipo')
    elif n==8:
        preguntas(h,'Cierre de una feria entre dos aulas','Cada recurso tiene una finalidad y un plazo',('Resumen','Preservar los acuerdos sin nombres'),('Fotografía','Revisar el uso con el docente'),('Invitación','Marcar como cerrada'))
    elif n==9:
        matriz(h,'ALICIA · dos registros del inventario de 2018',['Autor','Repositorio'],[('Registro A',['INAIGEM','ANA']),('Registro B',['INAIGEM','INAIGEM'])],'Buscar solo en el segundo repositorio deja una ficha fuera')
    elif n==10:
        matriz(h,'Glaciar o glaciares · Cordillera Blanca obligatoria',['Tema','Lugar','Ambos'],[('Glaciar · Blanca',['Sí','Sí','Sí']),('Glaciares · Negra',['Sí','No','No']),('Rutas · Blanca',['No','Sí','No'])],'Las dos condiciones deben coincidir en el mismo título')
    elif n==11:
        comparar(h,'SENAMHI · consulta de cinco noticias por «visores»',[('Inicio',5,'5 noticias'),('Al ordenar',5,'5 noticias'),('Solo 2026',3,'3 noticias')],5,'El orden cambia la posición y el filtro cambia el conjunto')
    elif n==12:
        pasos_filtrados(h,'De la selección a la lectura de informes',[('Muestra de aula','11 documentos'),('Informes abiertos','6 registros'),('Lectura completa','5 informes')],'Una ficha conduce por ahora solo al resumen')
    elif n==13:
        secuencia(h,'Recuperar «Fichas de Matemática 2»','El año de uso puede diferir de la publicación',('Supuesto','Año 2025'),('Ensayo','Conservar el título'),('Registro','Libro de 2024'))
    elif n==14:
        matriz(h,'SINIA · dos consultas de información ambiental',['Dato fijo','Qué varía'],[('Por ámbito',['Tacna','Agua y residuos']),('Por tema',['Residuos','Tacna y Moquegua'])],'Comprueba la misma medida antes de comparar regiones')
    elif n==15:
        tarjetas(h,'Crea y Emprende · distinguir la función del recurso',[('📜','Bases','Condiciones de la edición'),('🗓️','Cronograma','Fechas del proceso'),('📖','Cartilla','Orientaciones de trabajo')],'El año de la convocatoria es otro criterio de selección')
    elif n==16:
        matriz(h,'Biblioteca de ensayo · ocho documentos pertinentes',['Precisión','Cobertura'],[('Amplia',['6 de 10 · 60 %','6 de 8 · 75 %']),('Específica',['4 de 5 · 80 %','4 de 8 · 50 %'])],'El denominador cambia según la pregunta')
    elif n==17:
        preguntas(h,'San Juan de Lurigancho · una ficha, varias rutas','El índice remite al mismo boletín de abril',('Por tipo','Boletines del barrio'),('Por historia','Origen del parque'),('Por actividad','Anuncio de lectura pública'))
    elif n==18:
        franjas(h,'Archivo de ensayo · nueve fotos del litoral',[('Manglar',4),('Otros humedales costeros',5)],'La leyenda indica cómo separar las categorías')
    elif n==19:
        doble(h,'Huascarán Sur · ficha del glaciar Raymondi 3','La fecha de evaluación aparece en la descripción',('📑','Rótulo del título','4-2026'),('🔍','Evaluación','Mayo de 2026'))
    elif n==20:
        matriz(h,'SERNANP · dos mapas de santuarios nacionales',['Área','Departamento'],[('Mapa A',['Calipuy','La Libertad']),('Mapa B',['Lagunas de Mejía','Arequipa'])],'El nombre local se distingue del título bibliográfico')
    elif n==21:
        tarjetas(h,'San Martín · tres recursos sobre la lluvia',[('📋','Formato','Campos en blanco'),('📝','Observación','5 de marzo'),('🌦️','Pronóstico','Media de marzo')],'Una observación diaria no basta para el contraste mensual')
    elif n==22:
        matriz(h,'San José de Sisa · dos órdenes posibles',['Página del atlas','Archivo simulado'],[('Vista de 1999',['4','Martes']),('Vista de 2024',['16','Lunes'])],'Entre los años representados hay 25 años de diferencia')
    elif n==23:
        secuencia(h,'Huascarán · información sobre el gato andino','El anuncio no acredita un censo concluido',('Acción','Instalación de cámaras'),('Previsión','Nueve meses de monitoreo'),('Pendiente','Informe de hallazgos'))
    elif n==24:
        comparar(h,'Localización de la edición solicitada',[('Prueba inicial',3,'3 de 6'),('Año visible',5,'5 de 6')],6,'Dos aciertos más en el segundo ensayo')
    elif n==25:
        preguntas(h,'Columna de opinión sobre el radar SOPHy','Cada crédito responde a una pregunta distinta',('Firma','Danny Scipión'),('Publicación','Instituto Geofísico del Perú'),('Fotografías','Crédito del IGP'))
    elif n==26:
        doble(h,'Indecopi · dos fechas de una guía','La referencia de la obra identifica la edición consultada',('🖥️','Ficha del portal','30 de diciembre de 2025'),('📘','Créditos de edición','Enero de 2026'))
    elif n==27:
        barras(h,'Rímac · turbiedad en setiembre de 2026, en UNT',[('Promedio',36.6),('Máximo',70.7),('Mínimo',20)],'INEI · cuadro 14 con datos de Sedapal',maximo=80)
    elif n==28:
        preguntas(h,'Pachacámac-2.jpg · foto y adaptación ficticia','Vincular la ficha de origen y la licencia',('Autoría','AlisonRuthHughes'),('Licencia','CC BY-SA 4.0'),('Adaptación','Dibujos añadidos, misma licencia'))
    elif n==29:
        referencia(h)
    elif n==30:
        barras(h,'Consumo informativo de ciencia y tecnología',[('Nivel bajo',51.6),('Nivel medio',43.7),('Nivel alto',4.7)],'Concytec · población urbana adulta, datos de 2024',' %',100)
    elif n==31:
        tarjetas(h,'Una galería escolar con crédito autorizado',[('✍️','Autoría','Equipo Castaña'),('📝','Muestra','Reseña del cuento'),('🔒','Revisión','Copia de la obra')],'La descripción no autoriza a reproducir todo el cuento')
    elif n==32:
        matriz(h,'Verificar los registros sugeridos por una IA',['Informe','Año'],[('Yanamarey',['Monitoreo integral','2003']),('Raymondi 3',['Monitoreo por fotos','2026'])],'Cambiar solo el año no resuelve la mezcla de lugares')
    elif n==33:
        pasos_filtrados(h,'A qué equipo dirigir el aporte escolar',[('Tumbes','3 iniciativas'),('Residuos','2 proyectos'),('Uso de bolsas','1 proyecto')],'Leer los detalles antes de plantear una pregunta')
    elif n==34:
        franjas(h,'Taller escolar · distribución de veinte cupos',[('Cupos ocupados',12),('Sin ocupar',8)],'Los cupos vacíos no indican la razón de la ausencia')
    elif n==35:
        matriz(h,'Moquegua · reconstruir la propuesta de lectura',['Alcance','Condición'],[('Propuesta',['Una sesión breve','Sala confirmada']),('Réplica inicial',['Todas las clases','No la menciona'])],'Verificar qué se propuso antes de plantear una objeción')
    elif n==36:
        matriz(h,'Cusco · biblioteca rodante en abril',['Periodo','Meta comunicada'],[('Ficha',['Abril','2 aulas']),('Guion',['Abril','4 aulas'])],'Consultar la diferencia antes de anunciar una meta')
    elif n==37:
        franjas(h,'Arequipa · ensayo de veinte minutos',[('Lectura',14),('Conversación',6)],'La lista de dudas se atiende en paralelo durante la lectura')
    elif n==38:
        calendario(h,'Un foro con dos turnos por aula',[('Río',['Propone','','','Replica','']),('Loma',['','Propone','','','Replica'])],'El cierre del viernes da tiempo para leer y responder')
    elif n==39:
        fichas(h,'Cuatro aulas · acuerdos de una lectura',[('Actividad','4 a favor','Lectura común'),('Horario','3 y 1','Mañana o tarde'),('Pendiente','Consulta','Sala disponible')],'El acuerdo sobre la actividad no fija el horario')
    elif n==40:
        doble(h,'El trato en una revisión de mapas','La agresión requiere apoyo de un adulto de confianza',('🔍','Consulta académica','Preguntar de dónde sale el mapa'),('🛡️','Proteger al grupo','Frenar burlas y pedir apoyo'))
    elif n==41:
        preguntas(h,'Callao · cómo revisar seis avisos ficticios','La revisión describe los avisos, no los hábitos del distrito',('Rasgo 1','¿Nombra el material?'),('Rasgo 2','¿Indica el recipiente?'),('Contraste','¿En qué lugar aparece cada dato?'))
    elif n==42:
        comparar(h,'Piura y Tumbes · diez avisos en revisión',[('Coincidencia',7,'70 %'),('Discrepancia',3,'30 %')],10,'Los tres desacuerdos corresponden a dibujos sin rótulo')
    elif n==43:
        calendario(h,'Club de Chachapoyas · cinco días de trabajo',[('Fuentes',['Elegir','Elegir','','','']),('Pauta',['Crear','Crear','Crear','','']),('Revisión',['','','','Revisar','Revisar'])],'La revisión espera a que los dos insumos estén listos')
    elif n==44:
        secuencia(h,'Un referente de Tumbes para pensar en San Martín','Reconocer la experiencia original y escuchar al otro grupo',('Rica Playa','Bolsos de yute'),('Principio','Crear para cuidar'),('Consulta','Mensaje local'))
    elif n==45:
        doble(h,'Historieta del MINAM · lectura colaborativa','El regreso ilustrado no equivale a un censo de insectos',('🌼','Página 5','Flores y producción de alimentos'),('🐝','Página 11','Regreso de varios polinizadores'))
    elif n==46:
        matriz(h,'Duración del guion de avance en segundos',['Antes','Ajuste'],[('Problema y plan',['50 + 75','50 + 50']),('Acción y cierre',['55 + 25','55 + 25']),('Total',['205','180'])],'El ajuste conserva la evidencia y reduce 25 segundos')
    elif n==47:
        preguntas(h,'Guía de museo · dos necesidades de consulta','La prueba se repite con el plano y sin él',('Pocos datos','Explicación completa por escrito'),('Legibilidad','Plano de detalle opcional'),('Comprobación','¿Se encuentra la sala indicada?'))
    elif n==48:
        comparar(h,'Guía barrial · consultas resueltas de ocho',[('Antes',5,'5 de 8'),('Después',7,'7 de 8')],8,'Queda una actividad sin fecha que debe revisarse')
    else:
        raise ValueError(clave)
    return h.out()
