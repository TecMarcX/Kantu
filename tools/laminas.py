"""Índice verificable de láminas e ilustraciones publicadas. Nunca completa reversos ausentes."""
from catalog import *
img=rd(PERU/'creditos_laminas.json')
science=[
('La flor y sus partes','Busca los pétalos y los sépalos. Sigue después las líneas finas que llegan a los estambres y al pistilo.','g01cv02','partes de la flor|flor y sus partes|órganos de la flor|estambres|pistilo'),
('Ciclo de una planta con flor','Sigue las flechas desde la planta adulta. Distingue la polinización de la llegada de una nueva planta a partir de la semilla.','g01cv03','polinización|polen|fecundación en las plantas|ciclo de las plantas'),
('El ciclo del agua','Sigue una gota desde el océano hasta las nubes e identifica dos caminos de regreso. Identifica también los usos que hacemos las personas.','g01ct09 g01ct10','viaje del agua|ciclo del agua|ciclo hidrológico|agua viaja|cuenca de un río'),
('La germinación','Identifica qué aparece antes de las primeras hojas. Compara dos momentos de la misma secuencia.','c0110 g01cv04','germinación|germinar|planta de frejol|germina una semilla'),
('El esqueleto humano','Observa la cabeza, las extremidades y el tronco. Busca los huesos que protegen el cerebro y el corazón.','g01cc01 g01cc03','esqueleto|huesos|sistema óseo'),
('Los huesos del eje del cuerpo','Localiza el cráneo, la columna y la caja torácica. Distingue sus posiciones de las extremidades.','g01cc03','esqueleto axial|columna vertebral|esqueleto humano'),
('Planetas del sistema solar','Localiza la Tierra y compara sus colores con los de Marte. En este montaje las distancias entre planetas no son las reales.','g01ct04','planetas del sistema solar|sistema solar|planetas vecinos|nuestro planeta y sus vecinos'),
('El corazón por dentro','Sigue las flechas y distingue por dónde entra la sangre y por dónde sale hacia los pulmones y el cuerpo.','g01cc06','corazón|cardíaco|cardiaco'),
('El sistema circulatorio','Sigue el recorrido entre el corazón y los pulmones. Recuerda que los colores del dibujo sirven para distinguir recorridos. La sangre siempre tiene un tono rojo.','g01cc06','circulación|impulsa la sangre|circulatorio'),
('Tipos de nubes','Compara las siluetas y sus alturas. Distingue una capa extendida de una nube que crece hacia arriba.','g01ct07','nubes|nubosidad'),
('El ojo humano','Ubica la parte delantera por donde llega la luz y sigue el camino hacia la retina.','c0109','ojo humano|sentido de la vista|visión y luz'),
('Las vías respiratorias','Sigue el camino del aire desde la nariz hasta los pulmones y busca dónde se ramifican los conductos.','g01cc05','respiración|respiratorio|respiramos'),
('Cómo obtiene alimento una planta','Localiza la luz y el agua en el dibujo. Sigue las flechas que señalan qué entra y qué sale de las hojas.','g01cv06','fotosíntesis|luz para las plantas'),
('Sistema digestivo','Recorre la ruta desde la boca hasta el intestino. Mira qué órganos se encuentran cerca del camino de los alimentos.','g01cc07','digestión|digestivo|viaje de los alimentos|camino de los alimentos'),
('El oído interno','Busca el caracol del oído y ubica los conductos que ayudan a mantener el equilibrio.','c0109','oído|audición'),
('Capas internas de la Tierra','Compara el tamaño que tienen en este corte la corteza, el manto y el núcleo.','', 'capas de la tierra|interior de la tierra|estructura interna de la tierra|corteza terrestre'),
('El estómago','Mira por dónde llega el alimento y por dónde continúa hacia el intestino.','g01cc07','estómago|camino de los alimentos')]
def match(terms):
 return terms.split('|') if terms else []
ls=[]
extra={}
for row in (PERU/'ilustraciones_ciencias.txt').read_text().splitlines():
 i,n,look,ids,keys=row.split('|')
 extra[int(i)]=(n,look,ids,keys.replace('~','|'))
for t in sorted(img,key=lambda a:a['id']):
 i=int(t['id'][2:]);name,look,ids,keys=extra[i] if i in extra else science[i]
 ls.append({**t,'title':name,'intro':look,'lessons':ids.split(),'keys':match(keys),'zone':'C','subject':'Ciencia y Tecnología','org':'Wikimedia Commons','type':'Ilustración científica','level':'ambos'})
kit=[
('El pez dorado','Cuento ilustrado sobre la amistad y la valoración personal. Ubica a los personajes y busca qué cambia en su manera de verse.','c0106 k1cl10 k1cl15','personajes|cuento corto|moraleja|desenlace en un cuento'),
('Una feria de pequeños emprendedores','Noticia sobre una feria de estudiantes de Juanjuí. Distingue el titular, las imágenes y los datos de lo sucedido.','k1cl06','una noticia|noticia del|noticia escolar'),
('La laguna de Paca','Descripción de un paisaje de Junín. Encuentra las características que podrían reconocerse en una fotografía y las que provienen de relatos.','k1cl05','descripción de un paisaje|laguna de paca'),
('Descubrimos el mensaje del afiche','Observa a quién se invita, a qué actividad y en qué fecha. Se trata de un afiche educativo de ejemplo.','k1cl03','afiche|propósito de un cartel'),
('Cómo elaborar un manto shipibo-konibo','Texto con materiales y pasos. Busca cómo se organiza el procedimiento y qué palabras indican las acciones.','k1cl04','textos instructivos|texto instructivo|manto shipibo|kené del pueblo'),
('El Señor de las Papas','Entrevista a un agricultor peruano sobre las variedades de papa. Separa las preguntas del entrevistador de las respuestas.','','entrevisto|entrevista|variedades de papa'),
('El correcaminos de problemas','Juego con un recorrido por la costa, la sierra y la selva. El reverso contiene retos con cantidades y precios en soles.','matp020 matp021 matp022 matp025 c0102','comparar cantidades|compras y vuelto|operaciones con soles'),
('Construimos un tangram','Instrucciones para recortar siete piezas geométricas. El reverso incluye preguntas sobre los lados de las figuras.','matp033 matp035 c0104','tangram|tángram|recomponer figuras|lados y esquinas'),
('Jugamos con los dados comparativos','Tableros para comparar números. Elige el nivel más sencillo y sigue la consigna que figura al dorso.','matp010 matp009','mayor y menor|menor a mayor|números en el tablero'),
('Jugamos con los dados numéricos','Encuentra números en los tableros de colores. Elige con una persona adulta qué números puedes usar.','k1m02 matp012 matp013','series numéricas|tablero de valor posicional|números de dos cifras'),
('Reducir, reusar y reciclar','Identifica algo que pueda tener una segunda vida antes de desecharlo. Las actividades se desarrollan al reverso.','','recicl|reutiliz|residuos|reusar|reducir la basura'),
('Reconocemos nuestras emociones','Relaciona el gesto de cada personaje con una emoción y dialoga sobre lo que podría ayudarle.','c0112','emociones|mi emoción|el enojo|la tristeza'),
('Expresiones culturales del Perú','Busca una danza, una celebración y una manera de mostrar gratitud. Cuéntale a alguien qué detalle te llamó la atención.','','danzas del perú|danza de tijeras|fiesta de san juan|tradiciones del perú|fiestas de mi comunidad'),
('Las instituciones de nuestra comunidad','Relaciona los establecimientos y las personas que trabajan en ellos con necesidades cotidianas.','','instituciones|servicios de mi comunidad|centro de salud|autoridades de mi comunidad'),
('Todos pertenecemos al Perú','Mapa político. Ubica tu departamento y busca cuál limita con él. Las pistas y actividades están al dorso.','','mapa del perú|mapa político|departamentos|regiones del perú|mapa de mi país'),
('Jugamos la ruta emocional','Sigue el tablero para hablar de lo que sientes. Revisa las instrucciones antes de jugar acompañado.','c0112','emociones|ruta emocional|miedo|emocional'),
('Tomar decisiones con responsabilidad','El juego propone situaciones que requieren elegir y explicar una decisión. Lee las reglas en la segunda cara.','','responsabilidad|tomar decisiones|decisiones ante|consecuencias de mis actos')]
for i,(title,txt,ids,keys) in enumerate(kit):
 sub='Comunicación' if i<6 else 'Matemática' if i<10 else 'Ciencia y Tecnología' if i==10 else 'Personal Social'
 ls.append(dict(id='bed%02d'%(i+1),title=title,intro=txt,lessons=ids.split(),keys=match(keys),zone='C',org='Biblioteca Escolar Digital · MINEDU',type='Kit de láminas · Perú, 2024',subject=sub,front=i*2+1,back=i*2+2,level='primaria',source='https://bibliotecaescolar.minedu.gob.pe/items/92fae058-b1e6-45c2-b57c-b67e1c8f9a73'))
directos={'bed11':['g02psa13'],'wc03':['g02ctv01'],'wc01':['g02ctv03'],'wc26':['g02ctv12','g02ctv13'],'wc27':['g02ctv12','g02ctv13'],'wc30':['g02ctv15'],'bed08':['g02mag05'],'bed04':['g02coe09'],'bed02':['g02psa01','g02psa10','g02coe10'],'bed10':['jm02001'],'wc10':['g02ctc07','g02ctc08'],'wc11':['g02ctc10'],'wc14':['g02ctc09']}
for d in ls:
 for id in directos.get(d['id'],[]):
  if id not in d['lessons']:d['lessons'].append(id)
for d in ls:
 if d['id']=='bed08': d['cut']=True
downloads=rd(PERU/'descargas.json')
for row in (PERU/'pachacamac.txt').read_text().splitlines():
 n,title,txt,keys,ids=row.split('|');n=int(n)
 path='bed/pachacamac.pdf'
 ls.append(dict(id='abc%02d'%n,title=title,intro=txt,lessons=ids.split(),keys=keys.split('~'),zone='C',org='Museo Pachacamac',type='Tarjeta ilustrada · Museo Pachacamac',subject='Personal Social',front=n,back=n+1,level='ambos',source=downloads[path]['url'],booklet=path))
for row in (PERU/'recortables.txt').read_text().splitlines():
 n,sub,title,txt,keys,ids=row.split('|');n=int(n)
 path='bed/recortables.pdf';cut=n in (4,6,10,14)
 ls.append(dict(id='mapac%02d'%n,title=title,intro=txt,lessons=ids.split(),keys=keys.split('~'),zone='C',org='Museo Pachacamac',type='Recortable' if cut else 'Ficha imprimible',subject=sub,page=n,cut=cut,level='ambos',source=downloads[path]['url'],booklet=path))
mar=next(d for d in rd(PERU/'obras/oceano.json') if d['id']=='pub_mar56')
titles={x[2]:x[1] for x in mar['toc']}
for row in (PERU/'fichas_color.txt').read_text().splitlines():
 n,title,intro,keys,ids=row.split('|');n=int(n)
 assert titles[n]==title
 ls.append(dict(id='marcol%02d'%n,title=title,intro=intro,lessons=ids.split(),keys=keys.split('~'),zone='C',org=mar['org'],type='Ficha para colorear',color=True,subject='Ciencia y Tecnología',page=n,level='ambos',source=mar['url'],booklet=mar['ref']))
# Colección de lectura de imágenes. Cada variante y cada guía tienen su propio PDF.
cas={v['id']:v for v in rd(PERU/'obras/caslit.json')}
for i,subject,name,variant,heads,ids,keys in [
 (1,'Arte y Cultura','Y el Perú, ¿qué? · Mural de Josué Sánchez',[37,69,71],['Mural'],'','mural|josué sánchez|pintura mural'),
 (2,'Arte y Cultura','Mate burilado del valle del Mantaro',[39,73],['Detalle del mate','Vista de conjunto'],'g01ara02','mate burilado|mates burilados|sixto seguil'),
 (3,'Arte y Cultura','Llegada a Lima · Tabla de Sarhua',[41,75],['Tabla de Sarhua'],'','tablas de sarhua|tabla de sarhua|primitivo evanán'),
 (4,'Ciencias Sociales','El encuentro de Cajamarca · Guaman Poma',[43,77,79],['Dibujo de Guaman Poma','Relato de Garcilaso'],'g04psh21','guaman poma|guamán poma|encuentro de cajamarca|captura de atahualpa'),
 (5,'Castellano como segunda lengua','Mapa lingüístico del Perú',[63,81,83],['Mapa','Leyenda y fuente'],'','lenguas que se hablan|mapa lingüístico|lenguas del perú|lenguas originarias|familia lingüística|familias lingüísticas'),
 (6,'Comunicación','Mapa literario de César Vallejo en Trujillo',[0],['Plano de la ciudad','Recorridos e información'],'g03ara14','césar vallejo|poesía de vallejo|vallejo en trujillo')]:
 versions=[]
 for lang,k in zip(('Castellano',),variant):
  edition='pub_litb35'+str(k) if k else 'pub_litc3931'
  guide='pub_litb35'+str(k+1) if k else ''
  assert edition in cas and (not guide or guide in cas)
  versions.append(dict(lang=lang,volume=edition,guide=guide))
 d=cas[versions[0]['volume']]
 assert len(heads)<=d['pages']
 ls.append(dict(id='litart%02d'%i,title=name,intro=d['intro'],lessons=ids.split(),keys=keys.split('|'),zone='C',org=d['org'],type='Mapa' if i>4 else 'Obra ilustrada',subject=subject,subjects=d['subjects'],level='ambos',page=1,source=d['url'],booklet=d['ref'],editions=versions,sections=heads))
for fila in (PERU/'museos_color.txt').read_text().splitlines():
 numero,titulo,consigna,claves,temas=fila.split('|')
 folleto='bed/museos.pdf'
 ls.append(dict(id='museo%02d'%int(numero),title=titulo,intro=consigna,lessons=temas.split(),keys=claves.split('~'),zone='C',org=downloads[folleto]['org'],type='Lámina para colorear',color=True,subject='Arte y Cultura',subjects=['Arte y Cultura','Personal Social','Ciencias Sociales'],page=int(numero),level='ambos',source=downloads[folleto]['url'],booklet=folleto))
for obra in rd(PERU/'obras/museos.json'):
 if obra['id']=='pub_alumnosm':continue
 mapa=obra['id']=='pub_mapam'
 atributos=dict(front=1,back=2,mapa=True) if mapa else dict(page=1)
 ls.append(dict(id='mapamuseos' if mapa else 'visitaenfamilia',title=obra['title'],intro=obra['intro'],lessons=['g05psg01','g01ara11'] if mapa else ['g01psh09','g01ara11'],keys=['mapa de museos','museos del perú']if mapa else ['visita al museo','planificar la visita'],zone='C',org=obra['org'],type='Mapa desplegable' if mapa else 'Guía ilustrada',subject='Personal Social',subjects=obra['subjects'],level='ambos',source=obra['url'],booklet=obra['ref'],**atributos))
obras={libro['id']:libro for libro in rd(PERU/'obras/ciudadania.json')+rd(PERU/'obras/campo.json')+rd(PERU/'obras/economia.json')}
for fila in (PERU/'fichas_cultura.txt').read_text().splitlines()+(PERU/'fichas_ambientales.txt').read_text().splitlines()+(PERU/'fichas_economia.txt').read_text().splitlines():
 clave,pagina,tipo,titulo,consigna,claves,temas=fila.split('|')
 libro=obras['pub_'+clave]
 assert 1<=int(pagina)<=libro['pages']
 ls.append(dict(id=clave+'p'+pagina,title=titulo,intro=consigna,lessons=temas.split(),keys=claves.split('~'),zone='C',org=libro['org'],type=tipo,subject=libro['subjects'][0],subjects=libro['subjects'],grades=libro['grades'],page=int(pagina),level='ambos',source=libro['url'],booklet=libro['ref']))
material_pacha={obra['id']:obra for obra in rd(PERU/'obras/peru.json') if obra['id'].startswith('pub_pac')}
for fila in (PERU/'taller_pachacamac.txt').read_text().splitlines():
 clave,hojas,tipo,titulo,consigna,claves,temas=fila.split('|')
 obra=material_pacha['pub_'+clave]
 numeros=list(map(int,hojas.split(',')))
 assert all(1<=n<=obra['pages']for n in numeros)
 assert numeros==sorted(set(numeros))
 rasgos={}
 if tipo=='Recortable':rasgos['cut']=True
 if tipo=='Origami':rasgos['plegado']=True
 if tipo in ['Para colorear','Color con modelo']:
  rasgos.update(color=True,modelo=tipo=='Color con modelo')
 if len(numeros)>1:rasgos['hojas']=numeros
 ls.append(dict(id=clave+'f'+str(numeros[0]),title=titulo,intro=consigna,lessons=temas.split(),keys=claves.split('~'),zone='C',org='Museo Pachacamac',type=tipo,subject=obra['subjects'][0],subjects=obra['subjects'],page=numeros[0],level='ambos',source=obra['url'],booklet=obra['ref'],**rasgos))
arte={obra['id']:obra for obra in rd(PERU/'obras/artepopular.json')}
for fila in (PERU/'arte_museo.txt').read_text().splitlines():
 clave,hojas,tipo,titulo,consigna,claves,temas,rotulos=fila.split('|')
 obra=arte['pub_matp'+clave]
 numeros=list(map(int,hojas.split(',')))
 assert all(1<=n<=obra['pages']for n in numeros) and numeros==sorted(set(numeros))
 ficha=dict(id='matp'+clave+'p'+str(numeros[0]),title=titulo,intro=consigna,lessons=temas.split(),keys=claves.split('~'),zone='C',org='Museo de Artes y Tradiciones Populares · PUCP',type=tipo,subject=obra['subjects'][0],subjects=obra['subjects'],grades=obra['grades'],page=numeros[0],level='ambos',source=obra['url'],booklet=obra['ref'])
 if len(numeros)>1:
  assert len(rotulos.split('~'))==len(numeros)
  ficha.update(hojas=numeros,rotulos=rotulos.split('~'))
 if tipo=='Recortable':ficha['cut']=True
 if clave=='114' and numeros[0]==10:
  ficha['aclaracion']=['Ministerio de Cultura · Mito, Concepción, Junín','https://www.gob.pe/institucion/cultura/noticias/1291690-ministerio-de-cultura-celebro-los-15-anos-de-la-huaconada-de-mito-como-patrimonio-cultural-inmaterial-de-la-humanidad']
 ls.append(ficha)
# Se verifican la secuencia, los dos contornos coincidentes y los rótulos
# de la versión distribuida por el Centro de Recursos de Cultura.
educacion={d['id']:d for archivo in sorted((PERU/'obras').glob('*.json')) for d in rd(archivo)}
def ficha_publicada(clave,pagina,tipo,titulo,consigna,temas,claves,**varios):
 libro=educacion['pub_'+clave]
 grados=varios.pop('grados',libro.get('grades'))
 cursos=varios.pop('cursos',libro['subjects'])
 assert grados and cursos and 1<=pagina<=libro['pages']
 datos=dict(id=clave+'p'+str(pagina),title=titulo,intro=consigna,lessons=temas.split(),
            keys=claves.split('~'),zone='C',org=libro['org'],type=tipo,subject=cursos[0],
            subjects=cursos,grades=grados,level='secundaria' if min(grados)>6 else 'ambos',source=libro['url'],
            booklet=libro['ref'],consulta='1 de enero de 2027',**varios)
 if 'front' in datos:
  assert datos['front']==1 and datos['back']==libro['pages']==2
 else:datos['page']=pagina
 ls.append(datos)
ficha_publicada('nove17',1,'Desplegable recortable','La consulta previa en cinco preguntas',
 'Explora las cuatro solapas del frente. Dale la vuelta para emparejar las preguntas con sus respuestas por número y busca la quinta idea en el centro. ¿Quién consulta y a qué pueblos se consulta? Explica qué derechos protege este proceso.',
 'g07dpp03','consulta previa~derechos colectivos de los pueblos',front=1,back=2,cut=True,solapas=True)
ficha_publicada('amb25',1,'Afiche del MINEDU','Protegernos de la radiación solar',
 'Identifica qué partes del cuerpo cubre el sombrero y cómo se representan la hidratación y la búsqueda de sombra. Conversa con una persona adulta sobre qué medidas se pueden organizar en el recreo.',
 'g01cc02 g04ctc09 g07efs25 g07efs27 g07ctt23','radiación solar~cuidado frente al sol~índice UV')
ficha_publicada('amb24',2,'Cartilla ilustrada','Una ola de calor en la escuela',
 'Compara la definición del recuadro superior con las señales ilustradas de la parte inferior. ¿Por qué la temperatura de una sola tarde resulta insuficiente para describir el fenómeno? Es una cartilla dirigida a docentes. Revísala con una persona adulta.',
 'g07efs27 g07efi32','ola de calor~olas de calor')
ficha_publicada('amb36',4,'Guía ilustrada','Tiburones y rayas en la red alimentaria',
 'Usa las siluetas de la guía del MINEDU y WWF para distinguir los perfiles. Busca en el texto cuál puede ser el papel de estos animales como consumidores y cómo remover la arena influye en otros organismos.',
 'g07ctv21 g07ctv16','tiburones~tiburón y una ballena~las rayas marinas')
ficha_publicada('minsaalimentos19',38,'Gráfica alimentaria','Alimentos del Perú en doce mensajes',
 'La gráfica del Instituto Nacional de Salud reúne doce mensajes. Busca una menestra que se use en tu región. Compara lo que significan los dibujos de alimentos, las actividades del anillo exterior y los símbolos de la parte inferior.',
 '','gráfica alimentaria~guías alimentarias~menestras~alimentos naturales')
ficha_publicada('libertad25',1,'Afiche del MINJUSDH','Libertad de conciencia y de religión',
 'Observa el círculo y el pergamino. Identifica tres decisiones que protege la libertad religiosa. ¿Qué debería respetar la escuela si un estudiante elige no participar de una celebración?',
 'g07erc01 c0831','libertad religiosa~libertad de conciencia~respeto de las creencias~laicidad')
# Cada ficha abre el gráfico publicado en su página, junto a las notas de la medición.
for pagina,titulo,consigna,tema,claves in [
 (1,'El índice ultravioleta en Lima','Lee las fechas del gráfico 1 y la nota sobre el mantenimiento de la estación. Distingue un registro ausente de una lectura igual a cero.','g09ctt12','índice de radiación ultravioleta~serie de radiación'),
 (32,'Turbiedad del agua del Rímac','Con el cuadro 14 y el gráfico 56, compara los registros de setiembre. Explica por qué una lectura en unidades de turbiedad no basta para saber si el agua es potable.','g09cti28','turbiedad en el río Rímac~turbiedad del Rímac'),
 (37,'Caudal de los ríos del Pacífico central','Elige un río en el gráfico 61 y compara noviembre de ambos años. En el cuadro 19 identifica el dato que usarías como base para hallar la variación porcentual.','g09cti30','caudal de los ríos~vertiente del Pacífico central'),
 (42,'Ríos de la vertiente del Titicaca','Localiza en el cuadro 24 la unidad usada para el caudal. Con el gráfico 66, explica por qué un mayor caudal en un río no determina por sí solo el nivel del lago.','g09cti31','caudal de los ríos del Titicaca~vertiente del Titicaca'),
 (49,'Precipitaciones en la vertiente del Titicaca','Identifica en el gráfico 73 los dos periodos comparados. Lee las notas del cuadro 31 y elige dos estaciones con registros comparables. Conserva los milímetros al calcular la diferencia.','g09cti32','precipitaciones en la vertiente~lluvias del Titicaca'),
 (53,'Días de helada e intensidad registrada','Compara el cuadro 35 con el gráfico 76. Ubica la temperatura más baja y luego busca la estación con más días de helada. Explica qué mide cada dato.','g09cti33','heladas meteorológicas~días de helada')
]:
 ficha_publicada('ineiamb1226',pagina,'Gráfico del INEI',titulo,consigna,tema,claves)
# Estos enlaces llevan al documento municipal original en su página digital.
# Instrumentos e infografías originales para orientar decisiones de los equipos de aula.
for clave,pagina,tipo,titulo,consigna,claves in (
 ('innovapcm',55,'Formato de la PCM','El recorrido de quien usa un servicio','Elige un paso de un trámite escolar. En las columnas del mapa anota qué hace el usuario, qué dificultad aparece y cómo comprobarías si se resolvió.','mapa de experiencia~recorrido del usuario'),
 ('innovapcm',64,'Ficha de la PCM','De la sesión de grupo a las ideas de mejora','Identifica cómo pasar de los comentarios a propuestas. Clasifica una sugerencia ficticia y explica cómo conservarías una opinión discrepante.','hallazgos del grupo focal~ideas de mejora'),
 ('innovapcm',95,'Esquema de la PCM','Dos lados de una propuesta de valor','Sigue las conexiones entre el perfil del usuario y la propuesta. ¿Qué parte de tu solución responde de modo verificable a una dificultad observada?','propuesta de valor~perfil del usuario'),
 ('innovapcm',107,'Matriz de la PCM','Comentarios recibidos y mejoras de un prototipo','Selecciona una observación del ejemplo. Distingue el cambio propuesto de la evidencia que buscarías en una segunda prueba.','comentarios recibidos~mejoras del prototipo'),
 ('medida23',1,'Afiche del INS','Siete grupos de alimentos y sus medidas caseras','Ubica la fruta, el arroz y el pescado. Compara los gestos que acompañan a cada dibujo. ¿Por qué una referencia visual no basta para saber el peso exacto en gramos?','medida casera~porciones de alimentos~porción en gramos'),
 ('porciones23',1,'Afiche del INS','La mano como referencia para estimar una porción','Compara la palma, el puño y la mano entreabierta. Busca una referencia que cambie con el tamaño de la mano y explica cómo comprobar la estimación con una balanza. Evita usar el afiche para decidir cuánto debe comer otra persona.','mano como referencia~estimar una porción~medidas caseras'),
 ('pardef26',12,'Árbol de problemas del Minedu','Qué dificulta la práctica de actividad física','Lee el diagrama desde abajo. Relaciona una causa indirecta con una causa directa y un efecto. Propón una acción de tu colegio sobre un factor que sí esté en sus manos modificar.','actividad física~barreras~recreación~vida activa~árbol de problemas'),
 ('sien26',11,'Diagrama del INS','Del establecimiento de salud al informe nacional','Sigue las flechas desde el registro de una atención hasta el informe. ¿A quiénes incluye la fuente? Explica cómo cambia la interpretación si se confunde a las personas evaluadas en los establecimientos del Minsa con todos los adolescentes del país.','datos de salud~adolescentes~registros administrativos~sien~población evaluada'),
 ('sien26',27,'Mapa y tabla del INS','Anemia en adolescentes evaluados durante el primer semestre de 2026','Busca dos jurisdicciones en la tabla y compara tanto los porcentajes como el número de adolescentes evaluados. Revisa la leyenda para interpretar el mapa. Los datos corresponden a atenciones registradas por el Minsa y no permiten deducir el estado de salud de un estudiante.','anemia~indicadores de salud~adolescentes~primer semestre~mapa temático~porcentajes'),
 ('amb19',45,'Infografía de educación ambiental','Menos plástico y separación de residuos en la escuela','Identifica dos acciones para evitar descartables durante una jornada deportiva. Sigue la leyenda de los cuatro contenedores y explica qué se separa en cada uno. Distingue prevenir un residuo de clasificarlo una vez generado.','plástico~residuos sólidos~segregación en la fuente~reutilizar~higiene del ambiente'),
 ('danza26',7,'Gráfico del Ministerio de Cultura','Asistencia a espectáculos de danza en el Perú','Lee los años que aparecen al pie de las barras. Compara el porcentaje de población de 14 años o más que asistió en 2019 con el de 2024. Identifica el año que no tiene barra antes de describir la tendencia.','espectáculos de danza~público de danza~asistencia a danza'),
 ('danza26',17,'Gráfico del Ministerio de Cultura','Barreras para asistir a espectáculos de danza','Compara el tiempo, el dinero y la oferta entre las razones de quienes no asistieron. Explica a qué grupo se refiere cada barra antes de proponer un cambio de horario para una función escolar.','inasistencia a espectáculos~barreras para asistir~público de danza'),
 ('teatro26',17,'Gráfico del Ministerio de Cultura','Razones para no asistir a una función de teatro','Compara dos barras del gráfico y respeta las categorías de la leyenda. Justifica por qué preguntar solo a quienes ya tienen entrada podría ocultar una barrera.','inasistencia al teatro~barreras de acceso al teatro'),
 ('bnpsb326',1,'Infografía de la BNP','Personas, visitas y préstamos en San Borja','Ubica el trimestre de 2026 y distingue visitantes registrados de visitas y préstamos. Explica cómo una misma persona puede generar más de un registro.','visitas a la biblioteca~préstamos en San Borja'),
 ('bnpsb326',3,'Infografía de la BNP','Consultas y préstamos por tipo de ejemplar','Elige un tipo de ejemplar y compara columnas. Después revisa qué periodo cubren las líneas de evolución antes de comparar dos puntos.','consultas y préstamos~ejemplares consultados'),
 ('bnpgl226',3,'Infografía de la BNP','Motivos de visita y préstamos en sala','En el segundo trimestre de 2026, ¿qué actividades declararon las personas visitantes? Compara ese gráfico con el de préstamos y explica por qué usan unidades distintas.','motivos de visita a la biblioteca~préstamos en sala'),
 ('bnpgl226',5,'Infografía de la BNP','Productos adaptados e impresiones en braille','Ubica las barras, el mapa y la evolución trimestral. Antes de sumar cifras, comprueba si cuentan productos adaptados, lugares de destino o periodos.','impresiones en braille~productos adaptados'),
 ('satisfaccion25',12,'Ficha metodológica de la PCM','Instrumentos y muestra para evaluar un servicio','Distingue la lista de comprobación del cuestionario estructurado. Escribe algo que observarías en una sede y algo que tendrías que preguntar al usuario.','instrumentos de recolección~muestra de usuarios'),
 ('satisfaccion25',21,'Cuadro de la PCM','Composición de una muestra de atención ciudadana','Localiza dos tipos de entidad y compara su peso en la muestra. Explica por qué un promedio simple por entidad puede dar una cifra diferente del promedio por encuesta.','composición de la muestra~encuestas por entidad'),
 ('satisfaccion25',41,'Gráficos de la PCM','En qué parte de un trámite se espera','Lee los momentos de la experiencia y sus unidades. Distingue el tiempo en la cola del tiempo de atención y propón un registro anónimo para un servicio escolar.','tiempo en cola~espera y atención'),
 ('satisfaccion25',45,'Gráfico de la PCM','Cinco respuestas sobre la espera en un servicio','Identifica las dos categorías favorables y la categoría neutral. Calcula su peso por separado y explica qué se perdería si solo pudieras responder sí o no.','satisfacción con la espera~escala de satisfacción'),
 ('satisinei25',13,'Gráfico del INEI','Canales de acceso a la información estadística','Busca qué canales utilizaron los encuestados y revisa si una persona podía elegir varios. Decide si es válido sumar todos los porcentajes.','canales de atención~medios de difusión estadística'),
 ('satisinei25',15,'Gráficos del INEI','¿Se comprenden las publicaciones digitales?','Identifica cuántas personas consultaron cada tipo de producto y qué porcentaje juzgó fácil su comprensión. Verifica la base de cada gráfico.','comprensión de publicaciones~usuarios del INEI'),
 ('textil26',7,'Diagrama de PRODUCE','Qué cambia en un modelo textil circular','Sigue una prenda en el circuito. Distingue una acción que prolonga su uso de una que permite recuperar los materiales cuando deja de servir.','economía circular textil~modelo textil'),
 ('textil26',10,'Esquema de PRODUCE','Cadena de valor del sector textil','Localiza en el diagrama dos momentos del recorrido de una prenda. ¿En cuál observarías un problema y en cuál podrías prevenirlo?','cadena de valor textil~procesos textiles'),
 ('textil26',19,'Ficha de PRODUCE','El retorno de una prenda y la participación del cliente','Revisa cómo puede colaborar quien compró la prenda. Identifica el punto de devolución y una dificultad de logística inversa que se deba resolver.','logística inversa textil~devolución de prendas'),
 ('textil26',29,'Ficha de PRODUCE','Ecodiseño y buenas prácticas en el taller textil','Elige una acción de diseño y explica cómo verificarías si mejora el aprovechamiento de los materiales sin perjudicar la calidad de la prenda.','ecodiseño textil~diseño circular de prendas'),
 ('textil26',37,'Ficha de PRODUCE','Ofrecer un servicio en torno a una prenda','Identifica cómo cambia la relación con el cliente al ofrecer un servicio. Propón una forma de comprobar el número de usos y los costos de mantenimiento.','servicios textiles~servitización'),
 ('accesodis26',6,'Esquema de la PCM','Usabilidad y accesibilidad de una interfaz','Compara las dos definiciones. Propón una barrera que podría pasar inadvertida en una prueba con un único tipo de usuario.','usabilidad y accesibilidad~barreras en interfaces'),
 ('accesodis26',9,'Ejemplo de la PCM','Un menú y diferentes maneras de navegar','Observa el ejemplo y el foco visual. ¿Cómo comprobarías si todas las opciones se pueden recorrer y activar sin usar el ratón?','navegación por teclado~menú accesible'),
 ('accesodis26',15,'Comparación de la PCM','El contraste mínimo en la lectura de una pantalla','Compara los dos ejemplos y sus valores de contraste. Explica qué revisarías después de modificar los colores del texto y el fondo.','contraste mínimo~contraste de una interfaz'),
 ('inclusion26',15,'Gráfico del MIMP','Uso de billeteras digitales en la población estudiada','Localiza los años, las series y la fuente del gráfico. Elige dos puntos del mismo periodo y calcula la diferencia en puntos porcentuales.','billeteras digitales~inclusión financiera'),
 ('inclusion26',25,'Mapa del MIMP','Cobertura distrital de puntos de atención financiera','Revisa qué se considera un punto de atención y usa la leyenda. ¿Por qué un distrito con un punto de atención aún puede tener barreras de acceso?','cobertura distrital~puntos de atención financiera'),
 ('inclusion26',32,'Gráficos del MIMP','Uso de un presupuesto para asumir los gastos','Contrasta los porcentajes de 2024 y busca la nota al pie sobre el corte de 2025. ¿Qué pregunta harías antes de atribuir la diferencia a un cambio de hábitos?','presupuesto para gastos~gestión del dinero'),
 ('aguaje25',180,'Tabla y gráfico de Serfor','El punto de equilibrio en un plan de negocio del aguaje','Observa los costos y ventas acumulados en cinco años proyectados. Localiza el primer corte en que las ventas cubren los costos y describe qué se desconoce entre dos cortes.','punto de equilibrio~plan del aguaje'),
 ('artesania16',16,'Caso ilustrado del Mincetur','Ana y las cuentas mezcladas','Lee la escena de la artesana y las preguntas que la acompañan. En el cuaderno, registra por separado un gasto personal y otro del taller con datos inventados.','finanzas mezcladas~cuentas del negocio'),
 ('artesania16',18,'Ficha ilustrada del Mincetur','Registro de ventas en el taller de Ana','Reproduce las columnas del formato con una venta ficticia de dos productos distintos. Comprueba que las cantidades y precios expliquen el total anotado.','registro de ventas~ingresos de artesanía'),
 ('artesania16',26,'Ficha de cálculo del Mincetur','Costo y precio de un lote artesanal','Identifica cuántas piezas forman el lote y qué costos se incluyeron. Explica qué cambiaría si se vendiera solo una parte de las piezas.','lote artesanal~precio de la artesanía'),
 ('artesania16',31,'Esquema del Mincetur','Entradas y salidas en el flujo de caja','Usa dinero simulado y ordena tres movimientos por fecha. ¿Cuál habría que mover si el cliente pagara durante la semana siguiente?','flujo de caja~registro semanal'),
 ('artesania16',46,'Caso ilustrado del Mincetur','Un gran pedido para el taller de Ana','Distingue el monto que se espera cobrar y los recursos que hacen falta antes de entregar el pedido. Compara una entrega por etapas y una reserva anticipada.','capital de trabajo~financiar un pedido'),
 ('verde25',16,'Infografía del Indecopi','Principios para anunciar un beneficio ambiental','Escoge uno de los principios ilustrados. Redacta un mensaje limitado a lo que demuestra una evidencia ficticia y señala el dato que faltaría para ampliarlo.','publicidad ambiental~publicidad verde'),
 ('verde25',25,'Diagrama del Indecopi','Impactos durante la vida de un producto','Ubica el paso que genera un residuo y otro que consume recursos. Explica por qué una mejora en el envase no demuestra por sí sola una mejora en todo el ciclo.','ciclo de vida del producto~impacto del empaque'),
 ('verde25',52,'Cartilla del Indecopi','Preguntas para revisar una oferta ambiental','Aplica las alertas a una etiqueta inventada. Marca el beneficio que se promete, el alcance de la afirmación y el dato que permitiría comprobarla.','anuncio ambiental~oferta ambiental'),
 ('accesodis26',17,'Ejemplo de la PCM','El color como única señal de un error','Examina los avisos de la captura. Reformula una alerta de manera que pueda entenderse sin distinguir el color del fondo.','uso del color~error en un formulario'),
 ('accesodis26',24,'Comparación de la PCM','Mensajes que permiten corregir un campo','Localiza el nombre del campo y la explicación del error en cada versión. ¿Qué paso concreto podría seguir el usuario para solucionarlo?','identificación de errores~mensajes de error'),
 ('verde25',35,'Ejemplos del Indecopi','Qué se puede afirmar de un producto reciclable','Separa una afirmación sobre el material que ya se reutilizó de otra sobre la posibilidad de recuperarlo al final del uso. Indica qué evidencia necesitarías en cada caso.','reciclable y reciclado~contenido reciclado'),
 ('cacao25',3,'Infografía del Indecopi','El cacao como ingrediente de una transformación','Ubica el ejemplo y las advertencias. ¿Cuándo puede aparecer el nombre del cacao en el empaque de un chocolate y qué se debe evitar?','ingrediente de chocolate~origen del cacao'),
 ('cafe26',4,'Ejemplo del Indecopi','Información sobre el café en una bolsa de producto tostado','Distingue marca, producto y procedencia del ingrediente. Comprueba qué parte de la información corresponde al café verde utilizado.','etiqueta del café~café tostado'),
 ('eficiencia26',3,'Cuadro del Minam','Consumo de agua y gasto por persona','Compara abril y mayo de 2026. Verifica una de las razones dividiendo el total entre el número de colaboradores. Trabaja solo con los meses que tienen observaciones.','consumo de agua por persona~gasto en agua'),
 ('eficiencia26',7,'Cuadro del Minam','Energía dentro y fuera del horario punta','Revisa el registro de abril. Suma los consumos de los dos horarios y compara con el total de kWh. ¿En qué columna figura el gasto en soles?','horario punta~consumo de electricidad'),
 ('eficiencia26',9,'Cuadro del Minam','Papel, cartuchos y costo por colaborador','Distingue kilogramos de papel de unidades de cartuchos. Usa los registros de abril a junio de 2026 para comparar dos meses sin confundir cantidades con gastos.','consumo de papel~cartuchos y papel'),
 ('eficiencia26',13,'Gráfico del Minam','Tipos de residuos en la sede de Magdalena del Mar','Relaciona el gráfico circular con las columnas de la tabla. ¿Qué categoría pesa más en las cifras disponibles? Precisa la sede y el periodo antes de comparar.','residuos en Magdalena~residuos sólidos por sede'),
 ('cafe26',3,'Infografía del Indecopi','Café Villa Rica en el empaque','Compara las condiciones para café verde y café tostado. ¿Qué diferencia existe entre una autorización y una mención informativa del ingrediente?','Café Villa Rica~origen del café'),
 ('cacao25',2,'Infografía del Indecopi','El origen del Cacao Amazonas Perú','Consulta qué distingue al producto y qué documentación menciona la guía para usar la denominación. Revisa en la página siguiente el caso de un producto transformado.','Cacao Amazonas Perú~denominación de origen del cacao'),
):
 ficha_publicada(clave,pagina,tipo,titulo,consigna,'',claves)

# Cada hoja ilustrada tiene la guía de conversación en la página anterior del archivo.
for clave,pagina,titulo,consigna,claves in (
 ('salud1',7,'El bienestar en la vida diaria','Compara dos actividades de la plaza. ¿Qué condiciones para el bienestar físico, emocional o social ves en cada una? Verifica tu interpretación en la guía.','bienestar integral~comunidad'),
 ('salud1',9,'Factores que protegen la salud mental','Localiza un vínculo protector y una condición del entorno. ¿Qué podría hacer un municipio para que más personas accedan a ambos?','factores protectores~vínculos'),
 ('salud1',11,'Actividades para cuidar la salud mental','Elige una actividad del dibujo. Adáptala para un grupo con distintos horarios y formas de desplazarse. ¿Cómo incluirías a quien prefiere otra actividad?','autocuidado~actividad física'),
 ('salud1',13,'El bienestar puede cambiar','Observa la escena y lee la orientación. Explica por qué dos personas en la misma plaza podrían necesitar apoyos diferentes. Evita adivinar cómo se siente cada una.','emociones~apoyo'),
 ('salud1',15,'Señales que merecen atención y acompañamiento','Distingue lo que se observa de lo que solo podría valorar un profesional. Redacta una frase respetuosa para ofrecer escucha y ayuda de una persona adulta de confianza.','escucha~acompañamiento'),
 ('salud2',2,'El peligro de poner etiquetas','Lee la página de orientación y explica por qué una imagen aislada es insuficiente para diagnosticar. Propón una norma de aula que proteja la dignidad de todos.','estigma~dignidad'),
 ('salud2',4,'Factores biológicos y cuidado de la salud','Revisa cómo clasifica el Minsa los factores de esta página. Explica la diferencia entre un factor que aumenta el riesgo y un resultado inevitable.','factores biológicos~prevención'),
 ('salud2',6,'Entornos de cuidado frente a la violencia','Compara las situaciones de la lámina sin contar experiencias personales. ¿Qué adultos y servicios pueden proteger a una persona menor de edad en riesgo?','factores psicológicos~protección'),
 ('salud2',8,'Entorno social y salud mental','Escoge un factor social de la guía y propón un cambio en el barrio. Explica qué institución podría ayudar y cómo se evaluaría el cambio.','factores sociales~barrio'),
 ('salud2',10,'Pedir ayuda en una emergencia de salud mental','Lee la orientación junto a una persona adulta. Explica por qué ante un peligro inmediato corresponde solicitar ayuda de emergencia y evitar actuar a solas.','emergencia~red de apoyo'),
 ('salud2',12,'Cómo acompañar y buscar ayuda','Identifica dos acciones que aparecen en la guía. Explica cómo ofrecer apoyo sin presionar para que la persona cuente detalles ni divulgar información privada.','ayuda profesional~acompañar'),
 ('salud2',14,'Derechos y atención en salud mental','Localiza la ley que menciona el rotafolio. Formula un ejemplo de atención respetuosa y explica qué barrera impediría ejercer ese derecho.','Ley 30947~derecho a la salud'),
):
 ficha_publicada(clave,pagina,'Rotafolio del Minsa',titulo,consigna,'','salud mental~'+claves,
                 hojas=[pagina,pagina-1],rotulos=['Lámina ilustrada','Orientaciones'])
for pagina,titulo,consigna,claves in (
 (3,'Cuántas solicitudes de información se recibieron en el 2025','Compara los dos totales del pie con la tabla superior. ¿Uno cuenta entidades o solicitudes? Revisa si todas las entidades obligadas entregaron su reporte.','transparencia~entidades~solicitudes de información~2025'),
 (4,'Distribución y atención de solicitudes','Lee el gráfico circular y los porcentajes de atención. Distingue el grupo de entidades que recibe las solicitudes de los resultados de la atención.','acceso a la información~atención~transparencia'),
 (5,'Qué información se pidió y por qué quedaron pedidos sin atender','Compara la base de cálculo del gráfico superior con la del inferior. ¿Qué porcentaje describe un tipo de información y cuál una barrera para atender una solicitud?','transparencia~motivos de no atención~información pública'),
 (9,'Actualización de los portales de transparencia','Ubica dos barras y compara sus porcentajes en puntos porcentuales. Revisa los íconos del pie de página antes de concluir qué entidades se evaluaron.','transparencia~portales~actualización~rendición de cuentas')):
 ficha_publicada('saip25',pagina,'Infografía de la ANTAIP',titulo,consigna,'',claves)
for pagina,titulo,consigna in (
 (10,'Intereses reales, potenciales y aparentes','Compara las tres columnas. Prepara un caso ficticio de un jurado escolar y explica qué dato permite diferenciar un riesgo actual de uno que podría aparecer más adelante.'),
 (11,'El interés particular y la decisión de abstenerse','Sigue los dos sentidos del gráfico. ¿Qué decisión ayuda a manejar el conflicto? Explica por qué un posible conflicto de intereses requiere atención aunque todavía no exista una irregularidad.'),
 (14,'Medidas para gestionar un conflicto de intereses','Sigue los peldaños desde la transparencia hasta las medidas más estrictas. ¿Por qué un riesgo mayor puede exigir algo más que informar sobre un vínculo?')):
 ficha_publicada('conflicto26',pagina,'Esquema de la PCM',titulo,consigna,'','conflictos de intereses~integridad pública~abstención')
for pagina,titulo,consigna in (
 (75,'Continuidad de los cruces peatonales','Compara los esquemas del cruce y de las franjas peatonales. Señala qué recorridos permiten seguir una ruta sin tener que desviarse de manera imprevista.'),
 (80,'Accesos con barreras y sin ellas','Contrasta las fotografías marcadas en verde y en rojo. Elige una diferencia que afecte el ingreso autónomo y formula una propuesta de mejora.'),
 (90,'La atención al público y el mobiliario','Sigue el recorrido desde la zona de espera hasta el módulo de atención. Compara la altura y el espacio libre en los ejemplos ilustrados.'),
 (106,'Circulación y mobiliario en una sala de trabajo','Traza una ruta entre la puerta y una mesa sin mover las sillas. ¿Qué decisiones de organización facilitan participar en un trabajo grupal?'),
 (107,'Espacios accesibles en un auditorio','Ubica los espacios reservados y las rutas de llegada. ¿Qué cambiarías en una función escolar para que una persona pueda elegir con quién sentarse?'),
 (114,'Contraste, encabezados y accesibilidad en pantalla','Fíjate en el ejemplo de la computadora y en las recomendaciones sobre enlaces, títulos y contraste. Explica cómo comprobarías si un formulario se entiende sin depender del color.')):
 ficha_publicada('graficaacceso',pagina,'Guía gráfica de Conadis',titulo,consigna,'','accesibilidad~ajustes razonables~inclusión~barreras')
ficha_publicada('publicidad24',34,'Diagrama del Indecopi','Cuándo una recomendación en redes es publicidad',
 'Sigue las flechas para una recomendación espontánea y para una publicación a cambio de un beneficio. ¿En qué decisión cambia la ruta?',
 '','publicidad digital~influencers~beneficio~patrocinio')
ficha_publicada('publicidad24',36,'Ejemplo ilustrado del Indecopi','Un anuncio que permite reconocer a la marca',
 'Busca la etiqueta que identifica la publicación como publicidad. ¿Qué información debe reconocer una persona antes de interpretar esta recomendación?',
 '','publicidad digital~anuncio~redes~transparencia')
for clave,pagina,titulo,consigna in (
 ('saberes01',4,'Ejemplos ilustrados de conocimientos colectivos','Busca el arte kené y compara los ejemplos de la guía. ¿Qué distingue a una creación personal de un saber transmitido por una comunidad?'),
 ('saberes01',6,'Protección de conocimientos sobre los recursos biológicos','Lee los globos y el resumen en el fondo verde. ¿Qué diferencia hay entre pedir permiso para acceder a un saber y obtener autorización para un uso comercial?'),
 ('saberes01',7,'Licencia de uso de un conocimiento colectivo','Identifica la duda de uno de los personajes y la respuesta que recibe. ¿Qué asuntos debería aclarar una organización antes de celebrar un acuerdo?'),
 ('saberes02',5,'Qué significa el consentimiento informado previo','Lee los dos recuadros. Identifica quién puede otorgar la autorización, qué necesita conocer y por qué importa el momento de la decisión.'),
 ('saberes02',7,'Cómo se decide sobre el acceso a un conocimiento','Ordena las acciones del diálogo. Distingue el papel de quien pide acceder a un conocimiento y el de la organización que representa a la comunidad.'),
 ('saberes02',8,'Información que debe darse antes de pedir una decisión','Ubica las condiciones para entender una solicitud. ¿Por qué entregar un documento difícil de comprender sería insuficiente para tomar una decisión informada?')):
 ficha_publicada(clave,pagina,'Cartilla ilustrada del Indecopi',titulo,consigna,'','pueblos indígenas~conocimientos colectivos~consentimiento previo~licencia de uso')
ficha_publicada('parqueexpo',6,'Vista histórica','El Palacio de la Exposición en 1872',
 'Ubica el acceso principal y observa la fachada. Comprueba el año del pie de imagen y distingue la fecha de la vista de la fecha del libro que la reproduce.',
 '','Palacio de la Exposición~Lima~1872~fachada')
ficha_publicada('parqueexpo',24,'Fotografía histórica','El reloj de Pedro Ruiz Gallo',
 'Localiza el reloj en la fotografía de E. Courret. ¿Qué documenta la imagen de 1872 y qué tendrías que buscar para explicar su historia posterior?',
 '','Pedro Ruiz Gallo~reloj~Courret~Lima~1872')
ficha_publicada('parqueexpo',29,'Plano ilustrado','El espacio del Parque de la Exposición',
 'Lee la referencia a Manuel Zubiate y su publicación en 1987. Ubica el palacio y los caminos. Revisa las fechas de los rótulos antes de situar todas las instalaciones en 1872.',
 '','plano del parque~Parque de la Exposición~1872~Lima~Manuel Zubiate')
ficha_publicada('parqueexpo',31,'Fotografía histórica','La estación del tranvía eléctrico de Lima',
 'Sigue los rieles hasta la estación en la foto de 1904. Busca en la página de la derecha el destino de la línea y compara lo que puedes saber por la foto y por el texto.',
 '','tranvía eléctrico~Lima~Barranco~estación~1904')
ficha_publicada('mapaconsumo25',1,'Mapa del Indecopi','Cómo reclamar según el tipo de servicio',
 'Compara los recuadros de telecomunicaciones, agua, bancos y educación. Elige un problema de consumo y explica por qué conviene identificar el servicio antes de buscar el canal de atención.',
 '','consumidor~reclamo~servicios públicos~Indecopi~Sunass~Osiptel~SBS')
# Mapas, cuadros y formularios originales con navegación a la página del documento.
for pagina,tipo,titulo,consigna,claves in [
 (4,'Mapa del Senamhi','Anomalías de la temperatura máxima en noviembre de 2026','Compara el color de dos estaciones. Identifica en la leyenda el signo de cada anomalía y busca en el recuadro el periodo usado como referencia.','anomalía de temperatura~temperatura máxima~estación meteorológica'),
 (5,'Cuadro del Senamhi','Máximas por encima de la referencia climática','Lee la altitud de dos estaciones y luego la columna de anomalías. Explica por qué esta última expresa una diferencia y no la temperatura máxima observada.','temperatura máxima~altitud de la estación'),
 (8,'Cuadro del Senamhi','Temperaturas mínimas y diferencias respecto a lo normal','Ubica una estación en cada tabla. Compara el signo, la unidad y la magnitud de la diferencia. ¿Cuál se alejó más de su referencia?','temperatura mínima~mínimas del aire'),
 (9,'Mapa del Senamhi','Distribución de las lluvias de noviembre de 2026','Revisa qué representan los colores y el tamaño de los símbolos. Compara dos zonas con registros de distinto signo y señala dónde faltan puntos de observación.','lluvias del mes~anomalía de precipitación'),
 (10,'Cuadro del Senamhi','Déficit de precipitación en las estaciones del Perú','Elige una fila y expresa el déficit en palabras. Si llovió un 60 % menos de lo habitual, ¿qué porcentaje del valor de referencia se registró?','déficit de precipitación~deficiencia de lluvia'),
 (11,'Cuadro del Senamhi','Exceso de precipitación en las estaciones del Perú','Elige dos excesos porcentuales. Antes de decidir dónde cayeron más milímetros, indica qué valores normales de cada estación necesitas conocer.','exceso de precipitación~excesos de lluvia')]:
 ficha_publicada('gob8945739',pagina,tipo,titulo,consigna,'',claves)
for pagina,titulo,consigna,claves in [
 (49,'Eureka 2026 · Cómo se evalúa una indagación','Compara lo que pide el anexo E15 para una indagación experimental y una descriptiva. Señala en tu informe qué párrafo responde a cada indicador.','anexo E15~diseño de indagación~indagación científica'),
 (50,'Eureka 2026 · Análisis, evaluación y presentación','Revisa el cierre de la rúbrica y la escala de logro. Elige un indicador de análisis y explica qué evidencia permite distinguir dos niveles consecutivos.','análisis de datos~conclusiones del informe~informe de indagación'),
 (51,'Eureka 2026 · Diseño de una solución tecnológica','Lee la primera página del anexo E16. Ubica los indicadores que puedes demostrar con un dibujo acotado, una secuencia de acciones o un cuadro de recursos.','anexo E16~alternativa de solución tecnológica~solución tecnológica'),
 (52,'Eureka 2026 · Prueba y mejora del diseño','Contrasta la escala de valoración con tu registro de pruebas. Señala qué dato respalda el cambio realizado y cómo justificarías una mejora posterior.','prueba del diseño~validación de soluciones~evaluación de la solución')]:
 ficha_publicada('gob8264053',pagina,'Formulario del MINEDU',titulo,consigna,'',claves)


# El MINAM publicó un mapa nacional y una ficha fotografiada para cada tipo de ecosistema.
ficha_publicada('mapaeco',1,'Mapa del MINAM','Mapa nacional de ecosistemas del Perú',
 'Amplía la leyenda y sigue el color de un ecosistema en dos departamentos. Distingue el límite del ecosistema del límite político. Localiza la escala antes de estimar una distancia.',
 'g09hsg09','mapa nacional de ecosistemas~mapa de ecosistemas')
ficha_publicada('memoriaeco',55,'Cuadro del MINAM','Superficie por ecosistema en el Perú',
 'Compara dos filas de una misma región. Distingue las columnas de superficie y porcentaje. ¿Por qué una categoría de poca extensión puede tener importancia para varias especies?',
 'g09hsg09','superficie por ecosistema')
fichas_de_ecosistemas=[
 ('Pantano herbáceo-arbustivo','Localiza las áreas inundadas y la vegetación de poca altura. ¿Qué rasgos lo distinguen de un pantano donde dominan palmeras?','pantano herbáceo'),
 ('Pampas del Heath','Reconoce los grupos de palmeras y los pastos en la sabana húmeda. Busca en el mapa de distribución qué parte de Madre de Dios ocupa.','pampas del heath~sabana de palmeras'),
 ('Pantano de palmeras','Busca las copas de las palmeras y lee la descripción de los suelos. ¿Qué relación tiene la presencia de agua con el ambiente de un aguajal?','aguajal~pantano de palmeras'),
 ('Bosque aluvial inundable','Sigue el borde del río en la fotografía. ¿Qué diferencia hace la creciente de temporada para las plantas de esta zona?','bosque aluvial inundable'),
 ('Bosque de terraza no inundable','Contrasta la superficie del suelo con la página anterior. Explica qué significa estar por encima del nivel de las crecientes habituales.','terraza no inundable'),
 ('Varillal','Usa la descripción del sustrato para explicar por qué la forma de los árboles por sí sola no permite reconocer este bosque.','varillal'),
 ('Bosque de colina baja','Compara las ondulaciones del terreno con las de la colina alta. Busca en la ficha el criterio que permite separarlas.','bosque de colina baja'),
 ('Bosque de colina alta','Localiza las laderas y el dosel forestal. ¿Cómo podría cambiar la escorrentía si se retira la cobertura vegetal?','bosque de colina alta'),
 ('Bosque de colina de Sierra del Divisor','Localiza la Sierra del Divisor en el mapa pequeño. Distingue un rasgo del relieve que puedas describir y otro que necesite una medición.','sierra del divisor'),
 ('Pacal amazónico','Busca en el texto el grupo de plantas que da nombre al pacal. Describe cómo se distribuyen los tallos en la fotografía.','pacal amazónico~bosque de pacas'),
 ('Bosque estacionalmente seco oriental','Ubica un valle del oriente peruano en la distribución. ¿Qué ciclo de lluvias permite distinguir este bosque de otros de la Amazonía?','bosque seco oriental'),
 ('Bosque basimontano de yunga','Identifica el rango altitudinal descrito y compáralo con la página del bosque montano. ¿Cuál ocupa una franja más baja?','bosque basimontano'),
 ('Bosque montano de yunga','Observa la pendiente y las copas. Relaciona la humedad descrita con la ubicación del bosque en la vertiente oriental.','bosque montano de yunga~bosque de neblina'),
 ('Bosque altimontano de yunga','Busca los límites superiores del bosque pluvial. ¿Qué cambia en el porte de los árboles respecto de ambientes de menor altura?','bosque altimontano'),
 ('Páramo del norte peruano','Compara la vegetación abierta y la humedad descrita. Señala en el mapa qué parte del norte peruano concentra esta formación.','páramo'),
 ('Pajonal de puna seca','Busca espacios de suelo visible entre las matas de pasto. Identifica el régimen de humedad descrito y compáralo con la puna húmeda.','puna seca'),
 ('Pajonal de puna húmeda','Observa qué parte del terreno cubren los pastos. ¿Qué dato de precipitación o estacionalidad necesitarías para compararla con otra puna?','puna húmeda'),
 ('Bofedal altoandino','Sigue los canales de agua entre la vegetación baja y compacta. Explica qué relación puede tener la humedad del suelo con el pastoreo.','bofedal'),
 ('Zona periglaciar y glaciar','Ubica superficies de hielo, roca y material suelto. Para estudiar el retroceso del hielo, ¿de qué otra fecha buscarías una fotografía comparable?','glaciar~zona periglaciar'),
 ('Jalca','Ubica la jalca del norte peruano en relación con la puna y el páramo. Usa la descripción para justificar por qué se considera un ambiente de transición.','jalca'),
 ('Bosque relicto altoandino','Reconoce los parches de vegetación leñosa. Busca en la descripción qué especies pueden formar los queñoales y en qué terrenos se conservan.','queñoal~bosque relicto altoandino'),
 ('Bosque relicto de vertiente occidental','Lee la ubicación de los fragmentos de bosque y busca en la foto la transición a otra cobertura. Explica qué dato mostraría si están conectados.','bosque relicto montano de vertiente occidental'),
 ('Bosque relicto mesoandino','Ubica su franja de altura en el texto. Compara el relieve y la cobertura con los de un bosque relicto altoandino.','bosque relicto mesoandino'),
 ('Bosque estacionalmente seco interandino','Identifica uno de los valles citados y sigue el curso de su río en un mapa. ¿Por qué un valle entre montañas puede tener una larga estación seca?','bosque seco interandino~bosque estacionalmente seco interandino'),
 ('Matorral andino','Distingue el porte de los arbustos del de las hierbas. Revisa en el texto hasta qué punto un mismo aspecto puede aparecer en distintas altitudes.','matorral andino'),
 ('Bosque tropical del Pacífico','Ubica el extremo norte de Tumbes. Señala una semejanza visual y una diferencia de ubicación con el bosque montano de yunga.','bosque tropical del pacífico'),
 ('Manglar de la costa norte','Busca la orilla del agua y las raíces que se acercan a ella. Lee la descripción del estuario y explica qué cambiaría con la marea.','manglar~manglares'),
 ('Bosque seco de colina y montaña','Observa las pendientes en las que crece este bosque. Contrasta la forma del relieve con la del bosque seco de llanura.','bosque seco de colina'),
 ('Loma costera','Compara la vegetación de la foto con el desierto que la rodea. Busca qué papel tienen las neblinas y en qué época cambiaría el paisaje.','loma costera~lomas costeras'),
 ('Matorral xérico','Observa la separación entre las plantas. Busca una característica que permita explicar cómo crece vegetación en zonas con poca agua.','matorral xérico'),
 ('Bosque seco de llanura','Examina el relieve bajo y las copas separadas. ¿Qué diferencia de terreno encontrarías al pasar de la llanura a las colinas?','bosque seco de llanura'),
 ('Bosque seco ribereño y algarrobal','Localiza la vegetación asociada a las riberas. Lee el texto para explicar de qué manera un árbol puede acceder a agua donde llueve poco.','algarrobal~bosque seco ribereño'),
 ('Desierto costero','Diferencia los sectores de suelo expuesto de los cubiertos por plantas. Compara la imagen con una loma costera durante su estación húmeda.','desierto costero~desierto frente al mar'),
 ('Humedal costero','Identifica sectores de agua abierta, bordes y vegetación. ¿Cómo afectaría a las aves que el agua y la ribera queden separadas por una vía?','humedal costero~humedales de la costa'),
 ('Lagos y lagunas','Sigue el contorno del cuerpo de agua. Formula una pregunta sobre su profundidad o su origen que la fotografía por sí sola no resuelva.','lagos y lagunas~ecosistema lacustre'),
 ('Ríos del Perú','Ubica el cauce y las orillas. Distingue lo que la fotografía permite observar de las mediciones que exige determinar un caudal.','ecosistema fluvial~caudal de un río')
]
assert len(fichas_de_ecosistemas)==36
for pagina,(titulo,consigna,claves) in enumerate(fichas_de_ecosistemas,56):
 ficha_publicada('memoriaeco',pagina,'Ficha ilustrada del MINAM',titulo,consigna,'',claves)
ficha_publicada('conflictos25',4,'Cartilla ilustrada del MIMP','¿Qué es un conflicto?',
 'Identifica la diferencia de intereses que puede originar un conflicto. Propón dos salidas para un desacuerdo sobre el uso del patio que permitan escuchar a todas las partes.',
 '','manejo de conflictos~intereses diferentes~desacuerdos')
ficha_publicada('conflictos25',5,'Cartilla ilustrada del MIMP','Diferenciar un conflicto de una agresión',
 'Revisa el recuadro de ideas clave. ¿Qué puede resolverse conversando y en qué situaciones es necesario alejarse y pedir protección a una persona adulta de confianza?',
 '','conflicto y violencia~prevención de la violencia~cultura de paz')
ficha_publicada('conflictos25',7,'Cartilla ilustrada del MIMP','El diálogo ante un desacuerdo familiar',
 'Elige del listado dos maneras de escuchar. Pruébalas en un diálogo inventado sobre el reparto de tareas de la casa sin contar situaciones privadas.',
 '','diálogo en familia~escucha en familia~acuerdos familiares')
ficha_publicada('conflictos25',9,'Cuadro del MIMP','Conflictos sociales por tipo en agosto de 2025',
 'Identifica la fecha del cuadro y compara los dos tipos con más casos registrados. Busca en la Defensoría del Pueblo un informe de otro mes antes de afirmar que hubo un aumento.',
 '','conflictos sociales~agosto de 2025~Defensoría del Pueblo')
ficha_publicada('conflictos25',10,'Cartilla ilustrada del MIMP','Cómo afrontar conflictos en la comunidad',
 'Sigue la secuencia de la cartilla para proponer un acuerdo sobre el uso de una losa deportiva. Distingue las necesidades de las partes, las alternativas y la forma de revisar el acuerdo.',
 '','pasos para resolver conflictos~conflictos en la comunidad~negociación')
ficha_publicada('consumo25',16,'Cuadro de Indecopi y Cultura','Trato desigual en servicios de atención al público',
 'Elige dos situaciones reportadas entre enero de 2023 y abril de 2025. Describe la conducta que afectó el trato digno sin repetir las expresiones ofensivas. Propón un cambio verificable.',
 '','discriminación en el consumo~discriminación étnico-racial~servicios de atención al público')
ficha_publicada('circular26',49,'Flujograma de PRODUCE','Seis pasos para iniciar la transición a una economía circular',
 'Sigue las flechas y busca la fase en que se mide el cambio. Explica con un ejemplo de reparación de mochilas por qué una nueva evaluación puede llevar a ajustar la propuesta.',
 '','economía circular~transición hacia un modelo circular~reevaluación periódica')
ficha_publicada('refri22',6,'Gráfico del INS','Siete grupos de alimentos en el refrigerio escolar',
 'Observa la rueda de alimentos y elige dos grupos. Busca un producto de tu localidad en cada uno. Explica cómo cambia la variedad al sustituir un producto por otro del mismo grupo.',
 '','variedad de alimentos~grupos de alimentos~refrigerio escolar')
ficha_publicada('refri22',9,'Ficha fotográfica del INS','Refrigerio con plátano y maíz cancha',
 'Compara lo que el título dice sobre el plátano con el verbo del procedimiento. ¿Coinciden? Señala la diferencia y explica qué detalle no puedes comprobar mirando solo la foto.',
 '','refrigerios escolares~refrigerio saludable~alimentos del refrigerio')
ficha_publicada('feinf21',63,'Gráfico del MINJUSDH','Cómo leer dos censos sobre religión en el Perú',
 'Lee primero las fechas y la población del gráfico. Compara los porcentajes de 2007 y 2017 con los números de personas de la primera categoría. Explica cómo puede crecer un conteo y reducirse su porcentaje. Evita deducir qué cree una persona a partir de datos colectivos.',
 '','censos sobre religión~creencias en los censos~porcentajes de afiliación religiosa')
ficha_publicada('feinf21',116,'Línea de tiempo del MINJUSDH','Cambios en el registro de entidades religiosas',
 'Sigue las flechas desde el primer recuadro hasta el último. Elige un cambio normativo y localiza un efecto en el párrafo inferior. La línea resume una etapa histórica hasta la publicación del informe en 2021.',
 '','registro de entidades religiosas~historia del registro de confesiones')
# La numeración corresponde al archivo digital y no al folio impreso.
for pagina,titulo,consigna,temas,claves in [
 (21,'Dignidad en la vida diaria','Lee el artículo 1 en voz alta. Una compañera perdió un concurso y otra lo ganó. Dibuja dos medallas distintas y escribe debajo algo que ambas merecen por igual.','c0119 c0231 g05era01 g06psi31','dignidad de la persona~trato digno'),
 (22,'Mi nombre es parte de mi identidad','Mira al personaje que habla. Inventa un nombre para un personaje de tu salón imaginario y añade dos rasgos que lo hacen único. ¿Qué le dirías a quien le pone un apodo que le incomoda?','g01psi01 g01psi10 g02erc02 c0515','derecho a la identidad~derecho al nombre'),
 (23,'Las diferencias y la igualdad ante la ley','Imagina que el club de dibujo solo acepta a quienes traigan colores nuevos. Mira la ilustración, detecta una barrera en esa regla y sugiere cómo dar oportunidad a todo el salón.','g01psi03 g02psi12 g03psi12 g04psi16','igualdad ante la ley~discriminación por'),
 (24,'Elegir una creencia con libertad','Lee el artículo y piensa en una celebración de participación voluntaria. Propón dos formas de colaborar en el aula que respeten a quien participa y a quien elige abstenerse. No necesitas contar tus creencias.','g01erd06 g04ere10 g05era22 c0630 g07dpv15 g09dpp31 g09erc33','libertad de conciencia~libertad de religión'),
 (25,'Pedir información y dar una opinión','En una asamblea, alguien pregunta cuántos libros llegaron y otra persona pide más libros de cuentos. Señala quién busca un dato y quién expresa una preferencia. ¿Cómo escucharías ambas voces?','g02psi18 c0408','libertad de expresión~derecho a opinar'),
 (27,'Nuestra imagen, nuestra voz y nuestra intimidad','Piensa en una foto de una actuación familiar. ¿Quién debería dar permiso antes de que aparezca en el periódico del aula? Inventa un pie de foto que evite revelar un dato privado.','g02erv12 g03psi11 g03ere08 g06psi14 g06psi15','derecho a la intimidad~derecho a la privacidad'),
 (28,'El nombre detrás de una creación','En la feria se exhibe un cuento escrito por una estudiante e ilustrado por su compañero. Tras leer esta página, prepara una ficha de créditos para reconocer las dos tareas.','g06psi10 g09dpi35','autoría de un cuento~derechos de autor'),
 (32,'Reunirse en paz','Busca en el texto la condición que acompaña el derecho de reunión. Propón un acuerdo que permita conversar sin impedir que otras personas usen un espacio compartido.','g09dpp19','reunión pacífica~derecho de reunión'),
 (33,'Participar en las decisiones','Traza tres pasos para que una idea sobre el patio llegue al consejo del colegio. ¿En qué paso escucharán a quienes suelen hablar menos? Comenta qué puede decidir el grupo.','c0429 g06psi32 g09dpp23','participación ciudadana~participación democrática'),
 (34,'Distintas formas de vivir y nombrarnos','Busca en la ilustración quién presenta el derecho. Una niña quiere nombrar su comunidad como lo hace su familia. Escribe una pregunta que le permita explicar su decisión sin que alguien decida por ella.','g03psi14 g05era15 g06psi17','identidad étnica~identidad cultural'),
 (35,'Tiempo para jugar y descansar','Señala en la página las palabras sobre descanso y juego. Dibuja un recreo con una zona tranquila y otra de movimiento. Explica cómo pueden disfrutarlas dos compañeros con gustos diferentes.','g02psi10 g07dpp29','derecho al juego~derecho a descansar'),
 (39,'Personas que cuidan a otras','Después de leer la página, inventa una familia que necesita ayuda para acompañar a un niño a la escuela. Dibuja una red con dos personas adultas y una institución a la que podrían acudir.','g01erd04 g04psi11','protección de la familia~cuidado de la familia'),
 (41,'Cuidar mi salud y la de otros','Distingue un derecho y una responsabilidad en este artículo. Imagina que un compañero se siente mal durante el recreo. ¿A qué adulto puedes avisar y cómo respetarías su privacidad?','g01erv04 g05psa27','derecho a la salud'),
 (43,'Aprender con oportunidades para todos','En una mesa faltan libros y en otra hay varios sin usar. Lee por qué importa la educación y propone un acuerdo concreto para que todos puedan seguir la lectura.','g02psi19 g06psi24','derecho a la educación~derecho a aprender'),
 (46,'Huellas del pasado que protegemos','Elige una huaca, un templo o un objeto antiguo de tu localidad. Siguiendo el artículo ilustrado, redacta un aviso de museo que explique su importancia y una manera de cuidarlo.','c0412 g04erc03 g04psg11','patrimonio cultural~protección del patrimonio'),
 (58,'Tres símbolos del Perú','Lee la lista del artículo 49. Dibuja los símbolos que reconoces con la vista y marca el que identificarías por su sonido. ¿Qué lugar menciona el texto como capital histórica?','g05psh28','símbolos patrios~símbolos del perú~símbolos nacionales'),
 (62,'Recursos naturales de la Nación','Imagina una laguna compartida por varias localidades. Señala un ser vivo y un recurso que deban cuidarse. ¿Qué acuerdo exigirías para que la actividad de un grupo no perjudique a los demás?','g04psg16 g05psg12 g06psg10 g09dpp13','conservar los recursos naturales~diversidad biológica'),
 (66,'Ahorrar con una meta','Ubica la palabra «ahorro». Dibuja tres casillas para llegar a una meta de S/ 6. Si colocas S/ 2 en cada una, ¿cuántos aportes harías? Pregunta qué institución aparece en el texto y qué supervisa.','g01pse07 g02pse12 g03pse12 g05pse09 g06pse20','meta de ahorro~ahorrar para'),
 (77,'La Defensoría del Pueblo','Un trámite en una entidad pública deja a una comunidad sin respuesta. Busca en la página dos tareas de la Defensoría y explica qué podría supervisar. ¿Qué datos verificarías antes de pedir apoyo?','g09dpp21','defensoría del pueblo')
]:
 ficha_publicada('constn25',pagina,'Artículo ilustrado · Edición infantil de 2024',titulo,consigna,temas,claves)

for pagina,titulo,consigna,temas,claves,rotulos in [
 (2,'Una tarde junto al río','Recorre las tres escenas de izquierda a derecha en el orden de las páginas. Mira dónde está la pelota en cada una y cuenta qué pasó usando «primero», «luego» y «al final».','c0106 k1cl08 g02coe11','relato sin palabras~ordenar imágenes',['El juego','La pelota','Junto al río']),
 (5,'Una mancha en el río','Compara el gesto del niño con el de la página anterior. Cuenta con tus palabras qué cambio notó y a quién puede avisar. Si ves una mancha desconocida, aléjate sin tocarla y busca a un adulto.','c0206 g02coo11 g02col04','contaminación del río~derrame de petróleo',['El hallazgo','Un aviso en la comunidad']),
 (7,'Lo que cuentan los dibujos de un diálogo','En las dos escenas hay personas que se comunican mediante dibujos dentro de globos. Escoge dos dibujos y escribe una frase que podría acompañar a cada uno. Compáralas con las de un compañero.','k1cl14 g03coe12 g06coe24','globos de diálogo~diálogo sin palabras',['Lo que vieron','La conversación continúa']),
 (9,'La comunidad comparte una alerta','Observa a los adultos, los niños y los animales. Cuenta cómo se transmite la información entre las páginas. ¿Qué letrero encuentras y qué debe hacer un niño si ve una señal de peligro?','g02coo15 g03coe18','contar en orden~aviso de peligro',['Escuchar','Avisar','La señal']),
 (12,'De la orilla del río al salón de clases','Busca un cambio entre las páginas 12 y 13. Distingue lo que la ilustración permite afirmar de lo que tendría que comprobar un especialista. Inventa una pregunta para la última escena del aula.','g03psg04 g06col25','cuidado de los ríos~inferencias entre viñetas',['La comunidad','El trabajo de especialistas','Lo que aprendimos'])
]:
 ficha_publicada('cuida17',pagina,'Relato para colorear · Osinergmin',titulo,consigna,temas,claves,hojas=list(range(pagina,pagina+len(rotulos))),rotulos=rotulos,color=True,modelo=False,ambiente=True)
for pagina,titulo,consigna,temas,claves in [
 (8,'Renzo y las pasturas de Cajamarca','Sigue la cadena desde la falta de lluvia hasta la producción de leche. Marca en qué eslabón intervienen los reservorios y cómo sabrías si el ganado dispone de alimento durante la estación seca.','g05psg16 g08hsg33','pastos para el ganado~ganadería y clima'),
 (10,'Ximena y los bosques protegidos','Busca en la historieta dos acciones que realizan las personas que cuidan las áreas protegidas. ¿Cuál exige conversar con una comunidad? Señala qué dato necesitarías actualizar antes de citarlo hoy.','g04psg16 g06psg10 g07hsa47','proteger los bosques~áreas naturales protegidas'),
 (12,'Giannina, Jorman y las lomas de Lima','Distingue las viñetas en las que se presenta el problema de aquellas en que se proponen acciones. ¿Cómo se combinan los saberes de las familias y los de la escuela para cuidar las lomas?','g03coe12 g06coo17 g07hsg32','lomas de lima~conservar las lomas'),
 (14,'Eufronio y las amunas de Huarochirí','Ubica el problema de la falta de agua y la explicación de las amunas. Dibuja el recorrido de las lluvias desde la parte alta hasta la zona donde se aprovecha el agua. ¿Por qué conservar una práctica antigua?','g05ctv13 g07ere23 g07hsg26 g08ctv38 g09dpp35','amunas~siembra y cosecha de agua')
]:
 ficha_publicada('clima20',pagina,'Historieta del Minam · 2020',titulo,consigna,temas,claves,ambiente=True)
ficha_publicada('clima20',5,'Infografía del Minam · 2020','Actividades que generan emisiones',
 'Elige dos escenas y explica dónde se consume energía. Recuerda que el dióxido de carbono es invisible. El humo visible y los gases de efecto invernadero son cosas distintas, aunque una misma actividad pueda producir ambos.',
 'g03pse14 g05ctt15','efecto invernadero~emisiones de gases',ambiente=True)
ficha_publicada('clima20',6,'Infografía del Minam · 2020','Adaptarse a un clima que cambia',
 'Elige un efecto del cambio climático. Compara dos medidas, una que ayude a vivir con menos agua disponible y otra que reduzca las emisiones. ¿Cuál responde al efecto y cuál contribuye a limitar la causa?',
 'g05psg16 g07hsg32 g08hsg33','adaptación al cambio climático~mitigación y adaptación',ambiente=True)
ficha_publicada('indplan',1,'Tablero y ficha familiar · Indeci','La seguridad empieza en casa',
 'Recorre el tablero con un adulto. Dale la vuelta y ubica la cuadrícula para dibujar el mapa familiar. Para practicar en clase inventa una vivienda y nombres ficticios. Completen los datos reales solo en casa y guárdenlos en privado.',
 'g01psg13 g01psg14 g02psa14 g03psg19 g03psg20 g04psg23 g06psg26 g07hsg43','plan familiar de emergencia~mochila de emergencia~ruta de evacuación',front=1,back=2,tablero=True)
ficha_publicada('deber09',1,'Afiche del Minam · 2009','Diez deberes ambientales para el colegio y el hogar',
 'Busca una acción para cuidar el agua y otra para reducir residuos. Elige una y prepara una hoja con cinco casillas para registrar qué ocurrió cada día de clase. ¿Cómo cambiarías el afiche para tu escuela de hoy?',
 'g01erv07 g02psa13 g03psg15 c0419 g04pse21 g05psa27','ecoeficiencia~ahorro de agua~ahorro de electricidad',ambiente=True)
ficha_publicada('cuenca21',17,'Mapa y figuras para pegar · Minam','Una cuenca de arriba abajo',
 'Amplía la mitad derecha de la página digital 17. Copia el croquis de la cuenca en un papel y recorta los íconos del gráfico 14 de una impresión. Ubícalos por acuerdo y explica el efecto de una decisión de la parte alta en la parte baja. Mira el ejemplo de la página siguiente.',
 'g07hsg26 g08hsg27 g09dpp13 g09dpp35','gestión de cuencas~cuenca compartida~parte alta de la cuenca',cut=True,ambiente=True)
ficha_publicada('datos26',1,'Afiche de la ANPD · 2026','Antes de publicar imágenes del aula',
 'Imagina que el colegio prepara un video para su página. Explica quién debe autorizar el uso de la imagen de cada estudiante y por qué no basta con avisar después. Diseña una toma que solo muestre los trabajos, sin nombres ni rostros.',
 'g05psa19 g07dpi36 g09trc03','autorización para publicar~publicar una foto de clase')
ficha_publicada('datos26',2,'Afiche de la ANPD · 2026','En la foto también aparecen otras personas',
 'Una familia desea compartir una foto de la actuación por el aniversario escolar. La imagen muestra a otros estudiantes. Usa el aviso para explicar qué falta comprobar y propón una forma de celebrar que respete su privacidad.',
 'g06trc18 g07dpi36 g08dpe18 g09trc08','privacidad de los compañeros~compartir una fotografía')
ficha_publicada('datos26',3,'Afiche de la ANPD · 2026','Cuatro medidas para protegerse en internet',
 'Dibuja el perfil de un personaje inventado. Junto a una persona adulta, marca qué información guardaría en privado, quién podría contactarlo y a quién pediría ayuda si recibe un mensaje que le incomoda. No anotes datos reales.',
 'g06trc13 g09dpi09 g09trc01','configuración de privacidad~ajustes de privacidad~perfil privado')
ficha_publicada('datos26',4,'Afiche de la ANPD · 2026','Pistas que puede revelar una imagen escolar',
 'Imagina una foto de la puerta de una escuela ficticia. Identifica tres detalles del afiche que podrían revelar la ubicación, la movilidad o el horario. ¿Qué pistas quedarían aunque se cubran los rostros? Trabaja sin tomar ni enviar fotos.',
 'g07dpi36 g09trc02','protección de datos personales~horarios de clase~datos de ubicación')
ficha_publicada('gob8495341',35,'Cuadro estadístico del INEI','Asistencia a inicial por quintil socioeconómico',
 'Lee el cuadro 2.2. Contrasta los quintiles I y V en 2025. ¿En cuántos puntos porcentuales difieren las tasas de asistencia a inicial? Compara la brecha con la de 2019.',
 'g11mad39','quintil de ingreso~asistencia a inicial~tasa neta de asistencia',grados=[11])
ficha_publicada('gob8495341',40,'Cuadro estadístico del INEI','Asistencia a secundaria por quintil socioeconómico',
 'Distingue el gráfico superior por departamento del cuadro 2.5. Usa el cuadro para contrastar los quintiles I y V en 2025. ¿Qué cambia en la brecha respecto de 2019?',
 'g11mad40','asistencia a secundaria~quintiles de ingreso~brecha de asistencia',grados=[11])
ficha_publicada('gob8495341',44,'Gráfico y comentario del INEI','Asistencia a educación superior en el comentario del INEI',
 'Lee la sección 2.4.3 al pie de la página, después del gráfico por departamento. Apunta los porcentajes de los quintiles I y V que el texto atribuye a 2025. Compara con el cuadro 2.9 de la página siguiente.',
 'g11mad42','lectura crítica de estadísticas~brecha de asistencia superior',grados=[11])
ficha_publicada('gob8495341',45,'Cuadro estadístico del INEI','Asistencia a educación superior en el cuadro 2.9',
 'Ubica la columna 2025 en el cuadro 2.9 y resta las tasas de los quintiles V y I. ¿Coincide esa diferencia con los puntos porcentuales citados en el texto de la página 44? Registra ambas fuentes antes de responder.',
 'g11mad42','asistencia a educación superior~contrastar cifras del INEI',grados=[11])
ficha_publicada('inei04',115,'Cuadro estadístico del INEI','Participación financiera por quintil y sexo',
 'Ve a la sección de quintiles del cuadro 6.26. Compara los porcentajes de mujeres y hombres de 18 años a más en 2025. ¿En qué quintil cambia el sentido de la brecha? Revisa la nota sobre las cuentas consideradas desde 2025.',
 'g11mad41','participación financiera~brecha por quintil~quintiles y sexo',grados=[11],cursos=['Matemática','Ciencias Sociales'])
ficha_publicada('graficaacceso',25,'Guía gráfica de Conadis','Espacio de giro y ancho de circulación',
 'Compara los dibujos de circulación y giro de una silla de ruedas. Para un giro de 180°, identifica la medida que corresponde al diámetro. ¿Con qué radio lo representarías a escala 1 a 50? Revisa la figura de 90° por separado.',
 'g11mag13','círculo de giro~accesibilidad~escala y diámetro',grados=[11],cursos=['Matemática','Desarrollo Personal, Ciudadanía y Cívica'])
ficha_publicada('gob1367',89,'Plano arqueológico del Ministerio de Cultura','El plano de Cancharí y su escala gráfica',
 'En la parte inferior de la página, ubica la figura 6. Su escala gráfica marca de 0 a 20 m. Determina el valor de cada una de las cuatro divisiones y úsala para estimar el ancho de la plaza del conjunto 1. Explica qué dos puntos elegiste.',
 'g11mag31','escala gráfica~plano de Cancharí~distancia en el plano',grados=[11],cursos=['Matemática','Ciencias Sociales'])
ficha_publicada('gob1364',103,'Perfil arqueológico del Ministerio de Cultura','Un corte del sitio El Salitre a escala',
 'Busca la figura 3, debajo de la foto panorámica. Compara la referencia roja de 3 m con la barra de 1 m. Estima el grosor de la capa C en dos puntos y explica por qué tu estimación no cambia al ampliar la página completa.',
 'g11mag32','perfil a escala~capas de El Salitre~longitud y proporción',grados=[11],cursos=['Matemática','Ciencias Sociales'])
ficha_publicada('gob1367',85,'Plano arqueológico del Ministerio de Cultura','Los recintos de Cruz Blanca en planta',
 'Observa la figura 5, en la parte superior. Localiza el norte y contrasta las orientaciones de los recintos de los sectores A y B. Haz un croquis de dos muros que se encuentran. ¿Qué datos tendrías que medir para determinar con precisión su ángulo?',
 'g11mag33','Cruz Blanca~recintos en planta~ángulo entre muros',grados=[11],cursos=['Matemática','Ciencias Sociales'])
ficha_publicada('matp113',15,'Guía ilustrada del museo de la PUCP','Cómo se entrelazan las tiras de una canasta',
 'Sigue las ilustraciones del 2 al 4 y distingue la base, las tiras dobladas y la cinta que se entrelaza. Para el modelo geométrico de la ficha, imagina una pared cilíndrica lisa. ¿Cómo representarías una vuelta de cinta al abrir esa pared en el plano?',
 'g11mag61','tiras de una canasta~cestería de papel~desarrollo de un cilindro',grados=[11],cursos=['Matemática','Arte y Cultura'])
ficha_publicada('matp113',16,'Guía ilustrada del museo de la PUCP','La canasta de cartulina y su borde',
 'Mira la canasta terminada y los pasos 5 y 6. Distingue el borde, la base, el asa y la pared. La ficha propone transformar la idea en un envase cilíndrico cerrado y sin asa. ¿Qué superficie nueva se debe contar al calcular el material?',
 'g11mag72','cartulina~envase cilíndrico~borde de canasta~área de material',grados=[11],cursos=['Matemática','Arte y Cultura'])
ficha_publicada('alumnosm',3,'Guía ilustrada de visita','Cómo elegir un museo según lo que queremos aprender',
 'Lee las dos recomendaciones de la parte inferior. Redacta un pedido de visita para tu promoción con un objetivo, una actividad vinculada a la colección y una consulta concreta sobre la atención a tu grupo.',
 'g11coe01','museo~plan de visita~propósito de aprendizaje',grados=[11],cursos=['Comunicación'])
ficha_publicada('entrevistaspcm',9,'Ficha de la Secretaría de Gobierno Digital','Cómo escribir una guía de entrevista',
 'Contrasta las recomendaciones de la página impresa 11 con la pregunta «¿No te parece excelente el servicio?». Reescríbela para que la persona pueda contar lo que ocurrió, aunque su experiencia haya sido distinta a la tuya.',
 'g11coe03','guía de entrevista~pregunta abierta~pregunta dirigida',grados=[11],cursos=['Comunicación'])
ficha_publicada('litb3563',2,'Leyenda del mapa lingüístico','Familias, colores y números del mapa lingüístico del Perú',
 'Busca dos números que compartan color y explica qué tienen en común. Lee el mapa junto a esta leyenda. En la reseña de la obra, indica a qué edición corresponden las categorías y evita dar la cantidad de esta lámina como cifra actual.',
 'g11coe04','leyenda de mapa~familias lingüísticas~diversidad cultural',grados=[11],cursos=['Comunicación'])
ficha_publicada('lita2730',3,'Boletín ilustrado de la Casa de la Literatura Peruana','Dos poemarios de Minerva en 1927',
 'Compara los comentarios y las fotografías de los libros de Magda Portal y Carlos Oquendo de Amat. ¿Cuál menciona un formato inusual? Elige un dato que puedan comprobar ambas fichas y una valoración que exigiría contrastar con otra fuente.',
 'g11col23','Minerva~vanguardia peruana~poemario~libro objeto',grados=[11],cursos=['Comunicación'])
ficha_publicada('lita3031',40,'Página comentada de la Casa de la Literatura Peruana','Recursos de la narrativa gráfica',
 'En la página impresa 38, compara la cartela con los globos de diálogo. Distingue cómo se representan la voz, un ruido y el movimiento. Convierte un episodio de un relato en tres viñetas y justifica qué decides mostrar en cada una.',
 'g11coe41','narrativa gráfica~viñetas~cartelas~líneas cinéticas',grados=[11],cursos=['Comunicación','Arte y Cultura'])
reg={d['id']:d for d in ls}
assert len(reg)==len(ls)
for line in (PERU/'temas_laminas.tsv').read_text().splitlines():
 if not line.strip():continue
 topic,*refs=line.strip().split()
 for k in refs:
  if topic not in reg[k]['lessons']:reg[k]['lessons'].append(topic)
print(len(ls))
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from textwrap import wrap
for d in ls:
 if 'path' not in d:continue
 d['pdf']='laminas/'+d['id']+'.pdf'
 file=DEST/d['pdf']
 if file.exists() and file.stat().st_mtime>Path(__file__).stat().st_mtime:continue
 image=ImageReader(str(DEST/d['path']))
 wi,hi=image.getSize()
 W,H=landscape(A4) if wi>hi*1.17 else A4
 c=Canvas(str(file),pagesize=(W,H),invariant=True,pageCompression=1)
 c.setTitle(d['title']);c.setAuthor(d['author'])
 c.setFillColor(HexColor('#172d3a'));c.setFont('Helvetica-Bold',20);c.drawString(24,H-39,d['title'])
 c.setFillColor(HexColor('#097066'));c.setFont('Helvetica-Bold',10);c.drawRightString(W-24,H-37,'Kantu Perú')
 c.drawImage(image,22,89,width=W-44,height=H-146,preserveAspectRatio=True,anchor='c',mask='auto')
 c.setFillColor(HexColor('#16324a'));c.setFont('Helvetica',9)
 text='Crédito  ·  '+d['author']+'  /  '+('Dominio público' if d['license']=='Public domain' else d['license'])
 lines=wrap(text,int((W-52)/5.6))
 if len(lines)>3:lines=wrap(text,int((W-52)/4.3));c.setFont('Helvetica',8)
 for i,row in enumerate(lines[:4]):c.drawString(24,74-11*i,row)
 c.setFont('Helvetica-Bold',9);c.setFillColor(HexColor('#0b7464'));c.drawString(24,21,'Original en Wikimedia Commons · Ver imagen y créditos')
 c.linkURL(d['source'],(20,14,307,33),relative=0,thickness=0)
 if d['licenseUrl']:
  c.drawRightString(W-24,21,'Ver licencia '+d['license'])
  c.linkURL(d['licenseUrl'],(W-200,9,W-14,37),relative=0,thickness=0)
 c.showPage();c.save()
savej(PERU/'laminas.json',ls)
