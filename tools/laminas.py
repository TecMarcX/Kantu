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
