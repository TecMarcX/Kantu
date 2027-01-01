from catalog import *
import hashlib
data={int(v['id'][1:]):v for v in rd(PERU/'creditos_atlas.json')}
consultas=rd(PERU/'referencias_del_atlas.json',{})
ref={
'Deportes':('Instituto Peruano del Deporte','https://www.gob.pe/ipd','Dibuja el espacio de juego y ubica a los participantes. Señala qué puedes observar en la foto y qué regla necesitas verificar en una fuente.'),
'Ciencia y tecnología':('Concytec · Ciencia en el Perú','https://alicia.concytec.gob.pe/','Dibuja un detalle visible y señala su función o su posible origen. Formula una pregunta que necesite mediciones y nombra la unidad que usarías para responder.'),
'Historia mundial':('UNESCO · Patrimonio Mundial','https://whc.unesco.org/es/list/','Ubica el lugar en un mapa. Distingue la fecha del resto antiguo y la de su fotografía. Anota qué otra fuente ayudaría a explicar lo que ves.'),
'Espacio':('IGP · Radio Observatorio de Jicamarca','https://www.igp.gob.pe/observatorios/radio-observatorio-jicamarca/','Dibuja dos rasgos visibles y formula una pregunta que la imagen sola no permita responder. Averigua con qué instrumento se obtuvo y qué se investiga con el radar de Jicamarca en el Perú.'),
'Patrimonio':('Ministerio de Cultura · Visitas virtuales','https://visitavirtual.cultura.pe/','Traza una vista sencilla del conjunto. Señala un detalle que puedas documentar y formula una hipótesis sobre su función. Busca una fuente para comprobarla.'),
'Tradiciones':('Museos del Perú · Ministerio de Cultura','https://museos.cultura.pe/','Elabora una cédula de museo con el nombre, procedencia, materiales y uso del objeto o de la expresión cultural. Distingue lo que ves de lo que debas investigar.'),
'Paisajes':('Sernanp · Áreas naturales del Perú','https://visitaareasnaturales.sernanp.gob.pe/','Localiza la zona en un mapa del Perú. Describe dos elementos del paisaje y averigua un cambio que pueda ocurrir entre las épocas de lluvia y sequía.'),
'Animales':('Sernanp · Explora las áreas naturales','https://visitaareasnaturales.sernanp.gob.pe/','Dibuja la especie y señala una adaptación. Busca en qué lugar del Perú vive y distingue entre una característica de la especie y una del ejemplar fotografiado.'),
'Plantas':('MINAM · Sistema Nacional de Información Ambiental','https://sinia.minam.gob.pe/','Dibuja la parte de la planta que observas y coloca su nombre. Averigua si en el Perú tiene un uso alimentario, tradicional, industrial o ecológico.'),
'Personajes':('Biblioteca Nacional del Perú','https://www.bnp.gob.pe/','Arma una línea de tiempo con dos fechas comprobadas y una obra, acción o idea del personaje. Indica de dónde obtuviste cada dato.')}
res=[]
for row in (PERU/'atlas.txt').read_text().splitlines():
 if row.startswith('@'):
  area=row[1:];continue
 if not row.strip():continue
 ix,title,place,fact,look,*keys=row.split('|')
 if int(ix) not in data:continue
 photo=data[int(ix)]
 file=DEST/photo['image']
 assert file.is_file() and hashlib.sha256(file.read_bytes()).hexdigest()==photo['sha256']
 assert photo['author'],ix
 if photo["author"] in ("Unknown authorUnknown author","AnonymousUnknown author","Unknown author","Unknown","Unknown artistUnknown artist","Unidentified painter"):photo["author"]="Autoría desconocida"
 if photo['author'].startswith('No machine-readable author provided.'):
  photo['author']=photo['author'].split('provided.')[1].split(' assumed')[0].strip()+' (atribución de la ficha)'
 if ix=='882':photo['author']='Annemarie Heinrich · Publicación en el Perú por IEMPSA'
 if ix=='886':photo['author']='Biblioteca del Congreso de Estados Unidos'
 label,url,task=ref[area]
 res.append({**photo,'title':title,'location':place,'area':area,'intro':fact,'look':look,'challenge':task,'sourcePE':dict(name=label,url=url),'keys':[title]+(keys[0].split('~') if keys else [])})
 if photo['id'] in consultas:res[-1]['sourcePE']=consultas[photo['id']]
 if area=='Espacio':
  cosmos=int(ix) in {823,825,827,831,832,848,850,851,857,863}
  res[-1]['consulta']={'name':'NASA Ciencia · '+('Universo' if cosmos else 'Sistema solar'),'url':'https://ciencia.nasa.gov/'+('universo' if cosmos else 'sistema-solar')+'/'}
assert len(set(t['id'] for t in res))==len(res)
savej(PERU/'atlas.json',res)
print(len(res),'publicaciones del atlas')
