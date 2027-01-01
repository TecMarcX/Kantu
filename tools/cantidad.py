"""Edición de problemas peruanos por grado con una figura de resolución y tres preguntas separadas."""
from series import *

def referencias_secundaria(g,clave):
 pagina=151 if g in (7,8) else 155 if g==11 else 153
 base='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-secundaria.pdf#page='
 enlaces=[dict(name=f'MINEDU · Cantidad en {grado(g)}, pp. {pagina} y {pagina+1}',url=base+str(pagina))]
 apoyos={
  'uit26':('SUNAT · Unidad Impositiva Tributaria, valores históricos','https://www.sunat.gob.pe/indicestasas/uit.html'),
  'uit27':('MEF · Valor de la UIT de 2027','https://www.gob.pe/institucion/mef/noticias/1493151-gobierno-aprueba-en-s-5700-el-valor-de-la-unidad-impositiva-tributaria-uit-para-el-ano-2027'),
  'acelera':('IGP · Datos de aceleración máxima del suelo','https://www.gob.pe/institucion/igp/noticias/963381-ciencia-al-alcance-de-todos-igp-comparte-datos-de-aceleracion-maxima-del-suelo-con-el-publico'),
  'cometa':('Agencia Espacial del Perú · El visitante interestelar 3I/ATLAS','https://www.gob.pe/institucion/conida/noticias/1219914-un-visitante-interestelar-sin-precedentes-confirman-el-descubrimiento-de-3i-atlas'),
  'intervalos':('OpenStax · Precálculo · 1.2 Dominio y rango','https://openstax.org/books/prec%C3%A1lculo-2ed/pages/1-2-dominio-y-rango'),
  'valorabs':('OpenStax · Precálculo · 1.6 Funciones de valor absoluto','https://openstax.org/books/prec%C3%A1lculo-2ed/pages/1-6-funciones-de-valor-absoluto'),
  'expo':('OpenStax · Precálculo · 4.1 Funciones exponenciales','https://openstax.org/books/prec%C3%A1lculo-2ed/pages/4-1-funciones-exponenciales'),
  'precision':('OpenStax · Física universitaria 1 · 1.6 Cifras significativas','https://openstax.org/books/f%C3%ADsica-universitaria-volumen-1/pages/1-6-cifras-significativas'),
  'escala':('OpenStax · Física universitaria 1 · 1.1 El alcance y la escala de la Física','https://openstax.org/books/f%C3%ADsica-universitaria-volumen-1/pages/1-1-el-alcance-y-la-escala-de-la-fisica'),
  'velocidad':('OpenStax · Física universitaria 1 · 3.1 Posición, desplazamiento y velocidad media','https://openstax.org/books/f%C3%ADsica-universitaria-volumen-1/pages/3-1-posicion-desplazamiento-y-velocidad-media'),
  'rapidez':('OpenStax · Física universitaria 1 · 3.2 Velocidad y rapidez instantáneas','https://openstax.org/books/f%C3%ADsica-universitaria-volumen-1/pages/3-2-velocidad-y-rapidez-instantaneas'),
  'aceleracion':('OpenStax · Física universitaria 1 · 3.3 Aceleración media e instantánea','https://openstax.org/books/f%C3%ADsica-universitaria-volumen-1/pages/3-3-aceleracion-media-e-instantanea'),
  'conversion':('OpenStax · Física universitaria 1 · 1.3 Conversión de unidades','https://openstax.org/books/f%C3%ADsica-universitaria-volumen-1/pages/1-3-conversion-de-unidades'),
  'unsa':('UNSA (2022) · Administración financiera en el Perú','https://alicia.concytec.gob.pe/vufind/Record/UNSA_2f088c74249cdd2922b8701cc6b75e4e'),
  'racionales':('UNE (2019) · El sistema de los números racionales','https://alicia.concytec.gob.pe/vufind/Record/UNEI_d417efe4decf4a9b9d8358172c988ff9'),
  'irracionales':('PUCP · Problemas sobre irracionales en textos de secundaria del Perú','https://alicia.concytec.gob.pe/vufind/Record/RPUC_4e0e3e76d90bf31302947edb220cc29f'),
  'reales':('UNE · Sistema de números reales y extensión de los racionales','https://alicia.concytec.gob.pe/vufind/Record/UNEI_6ec99e2b2ee0b991de116603133e84af'),
  'raiz':('Unheval · Aprendizaje de los números irracionales en secundaria','https://alicia.concytec.gob.pe/vufind/Record/UNHE_3b4224a98ab34d3e61e9586e861d7ac5'),
  'comb':('UCV · Operaciones combinadas con números reales en secundaria','https://hdl.handle.net/20.500.12692/13565'),
  'compuesto':('Universidad Nacional de Huancavelica (2026) · Estudio sobre el interés compuesto en secundaria','https://alicia.concytec.gob.pe/vufind/Record/REVUNH_368167803a3d20f1792fc2b6581d4aa6'),
  'finanzas':('PUCP · Matemática financiera en la escuela secundaria','https://alicia.concytec.gob.pe/vufind/Record/PUCP_5f72417585dc12e19025d81a909ba841'),
  'capitaliza':('UNSA · Interés simple y compuesto en secundaria','https://alicia.concytec.gob.pe/vufind/Record/UNSA_b8e45589759f80ea35d0386c3157e453'),
  'itf':('SUNAT · ITF, tasa en el artículo 10 y cálculo a dos decimales en el artículo 13','https://www.sunat.gob.pe/legislacion/itf/ds150_07.htm'),
  'interes':('UPC · Matemática Financiera, catálogo de ALICIA (2023)','https://alicia.concytec.gob.pe/vufind/Record/UUPC_022796a9fa8298a4faf0ccd19dc5a88f'),
  'tramos':('SUNAT · Escala progresiva de quinta categoría, ejemplo de 2024','https://www.gob.pe/7319-calcular-el-impuesto-a-la-renta-de-quinta-categoria'),
  'dolar':('BCRP · Series diarias del tipo de cambio','https://estadisticas.bcrp.gob.pe/estadisticas/series/diarias/tipo-de-cambio'),
  'rentacat':('SUNAT · Declaración y pago de rentas del trabajo','https://personas.sunat.gob.pe/trabajador-dependiente/declaracion-pago-0'),
  'orden':('PhET · Ubica enteros en la recta','number-line-integers'),
  'calculo':('PhET · Práctica de operaciones','arithmetic'),
  'saltos':('PhET · Operaciones en la recta numérica','number-line-operations'),
  'distancia':('PhET · Distancias en la recta numérica','number-line-distance'),
  'equivalencia':('PhET · Compara fracciones y busca equivalencias','fractions-equality'),
  'mixtos':('PhET · De fracciones a números mixtos','fractions-mixed-numbers'),
  'razones':('PhET · Razones y proporciones','ratio-and-proportion'),
  'medida':('INACAL · Metrología y unidades de medida','https://www.inacal.gob.pe/metrologia'),
  'temperatura':('SENAMHI · Estaciones de observación del Perú','https://observatorio.senamhi.gob.pe/investigadores/red-estaciones'),
 }
 if g==7:
  if clave in ('calculo','orden','mixtos'):enlaces.append(dict(name='MINEDU · Catálogo de Matemática 1, texto escolar de secundaria rural',url='https://repositorio.minedu.gob.pe/browse?type=title&starts_with=Matem'))
  else:enlaces.append(dict(name='MINEDU · Resolvamos problemas 1, ficha en ALICIA de Concytec',url='https://alicia.concytec.gob.pe/vufind/Record/MIIN_b84edf79f7a0b97fede126fe4f36e78f'))
 if g==8:
  enlaces.append(dict(name='MINEDU · Fichas de Matemática 2, secundaria (2024), catálogo de ALICIA',url='https://alicia.concytec.gob.pe/vufind/Record/MIIN_d44394f7e097454490bf75c39ba9af9d'))
  if clave.split(',')[0]in ('calculo','orden','medida','temperatura'):
   enlaces.append(dict(name='MINEDU · Matemática 2, secundaria en ámbitos rurales (2023), catálogo de ALICIA',url='https://alicia.concytec.gob.pe/vufind/Record/MIIN_0480e322b30f4e23165e53b8af8a2c86'))
  else:
   enlaces.append(dict(name='MINEDU · Matemática 2, fichas de autoaprendizaje (2022), ALICIA',url='https://alicia.concytec.gob.pe/vufind/Record/MIIN_a558563d4532af4ba389f28f7be224ff'))
 if g>=9:
  referencia={
   9:('ea9599ed345039454a411e0626511dff','ae8f765dc61a3d63d936b8b94fdfe264'),
   10:('96f8a86dd1aa3f57f263974de6fd3412','024910efbf042bc93c8a6105776a94dc'),
   11:('c4c25e0b1861172302ae205a3b75ac60','03733429c03af556548db42feae62e3e'),
  }
  publicaciones=[f'Fichas de Matemática {g-6}, secundaria (2024)',f'Matemática {g-6}, fichas de autoaprendizaje (2022)']
  for n,codigo in zip(publicaciones,referencia[g],strict=True):
   enlaces.append(dict(name='MINEDU · '+n+' · Catálogo de ALICIA',url='https://alicia.concytec.gob.pe/vufind/Record/MIIN_'+codigo))
  if g==9 and 'medida' in clave:
   enlaces.append(dict(name='MINEDU · Matemática 3, texto escolar para ámbitos rurales (2023) · ALICIA',url='https://alicia.concytec.gob.pe/vufind/Record/MIIN_5990f2884bfdb213ea5d5d22a9d8da4e'))
 for valor in clave.split(','):
  nombre,enlace=apoyos[valor]
  enlaces.append(dict(name=nombre,url=enlace if enlace.startswith('https://') else 'https://phet.colorado.edu/es/simulations/'+enlace))
 return enlaces

def apoyos_secundaria(temas,g):
 """Lecturas pertinentes del estante, con la página que usa la actividad."""
 grupos=[
  ('gob8776869',19,[1,3,4,26,33,66,67]),
  ('gob8776869',27,[5,28,30,68]),
  ('ecoeficiencia24',1,[21,22,25,40,69,70]),
  ('gob7177207',4,[37,45]),
  ('gob7177207',5,[41]),
  ('gob7177207',9,[44]),
  ('gob8751115',175,[49,55,61,63]),
  ('gob8751115',170,[62,64,65]),
  ('sunatsec2',1,[56,57,58,59,60]),
  ('prepa07',3,[2,20,31,39]),
  ('prepa07',4,[27,29,32,34]),
  ('prepa05',3,[16,17,23]),

  ('prtem07',2,[6,8,9,12,14,15,19,35,42,43,46,47,48,50,51,52,53,54])]
 if g==10:
  grupos=[
   ('prepa07',3,[1,2,3,4,5,11,15,38]),
   ('prepa07',4,[21,25,26,27,28,29,65,66,69,70]),
   ('prtem07',2,[6,7,8,9,10,12,13,14,16,17,19,20,23,30,*range(31,38),39,40,41,42,43,45,48,53,*range(56,65),67,68]),
   ('gob7177207',4,[44,51,52,54]),
   ('gob7177207',5,[18,22,24,55]),
   ('sunatsec0',1,[71,74,75,76,77,78,80]),
   ('sunatsec2',1,[72,73,79])]
 fichas={p['id']:p for f in (root/'peru/obras').glob('*.json') for p in json.loads(f.read_text())}
 for clave,pagina,indices in grupos:
  doc=fichas['pub_'+clave]
  assert 1<=pagina<=doc['pages']
  for i in indices:
   if i>len(temas):continue
   ficha=temas[i-1]
   assert 'document' not in ficha
   ficha.update(document=doc['id'],docPage=pagina)
   if g==9 and i>=66:
    nombre='MEF · Guía del proyecto de presupuesto 2027' if i<=68 else 'Ceplan · Ecoeficiencia del primer semestre de 2024'
    ficha['sources'].insert(2,dict(name=f'{nombre}, p. {pagina}',url=doc['url']+f'#page={pagina}'))

def cantidad(g,stem,fname):
 items=[];block=''
 for n,row in enumerate(Path(fname).read_text().splitlines()):
  if not row or row.startswith('#'):continue
  if row.startswith('@'):
   if g>=7:block,clave=row[1:].split('|')
   else:block=row[1:]
   continue
  cols=row.split('|')
  assert len(cols)in (10,11),(n,len(cols),cols[0])
  title,theory,problem,sol,viz,labels,q1,q2,q3,challenge,*tabla=cols
  id=stem+f'{len(items)+1:02}'
  intro,guide,check=theory.split('~')
  *steps,answer=sol.split('~')
  assert len(steps)>=2
  def question(q,idx):
   variantes=q.split('~')
   assert len(variantes)==3 or (g>=8 and idx==1 and len(variantes)==4)
   text,answers,expl=variantes[:3]
   if idx!=1:
    qq=test(id+'_'+str(idx),text,answers,expl)
    qq['type']='choice'
   else:qq=fill(text,answers,expl,guide)
   if g>=8:
    if idx==1 and len(variantes)==4:qq['hint']=variantes[3]
    if idx==0:qq['hint']=intro
    if idx==2:qq['hint']=check
   return qq
  sections=[dict(title='Cómo lo resuelvo',text=guide),dict(title='Fíjate bien',text=check)]
  src='https://www.minedu.gob.pe/curriculo/pdf/programa-curricular-educacion-primaria.pdf#page='+str({3:240,4:241,5:243,6:243}.get(g,240))
  d=unit(id,g,23,block,title,intro,problem,steps,answer,question(q1,0),challenge,[question(q2,1),question(q3,2)],sections,viz,[dict(name='MINEDU · Desempeños de Matemática, '+grado(g),url=src),dict(name='PhET en español · Práctica de aritmética',url='https://phet.colorado.edu/es/simulations/arithmetic')])
  if g>=7:
   d['sources']=fuente(g,23)+referencias_secundaria(g,clave)
   d['prompt']=f'Quiero practicar {title.lower()} en {grado(g)} en Perú. Plantea otro caso de {block.lower()} con números distintos y pide que identifique los datos, la unidad y la pregunta. Espera mi planteamiento antes de calcular. Si mi razonamiento falla, muestra un contraejemplo breve y pídeme que lo corrija. Al final verifica conmigo el resultado por una segunda vía.'
  if g>=8:
   d['prompt']=f'Quiero practicar «{title}» en {grado(g)} en Perú. Usa esta situación como referencia para crear una nueva con otros datos y la misma idea. {problem} Primero pregúntame qué debo averiguar y qué cantidades se relacionan. Espera mi propuesta. Si me equivoco, dame una sola pista. Pídeme que verifique el resultado por otro camino. Para terminar, plantea esta tarea y espera mi explicación. {challenge}'
  if g in (5,6):
   d['sources'].insert(-1,dict(name='MINEDU · Cantidades, operaciones y fracciones del ciclo V',url=src.split('#')[0]+'#page=242'))
   if 'fracci' in (block+' '+title).lower():
    d['sources'][-1]=dict(name='PhET en español · Fracciones e igualdades',url='https://phet.colorado.edu/es/simulations/fractions-equality')
  marks=[l.split('~') for l in labels.split(';')]
  assert len(marks)==3 and all(len(m)==2 for m in marks),marks
  d['diagram']=dict(title=title,items=[dict(label=a,detail=b) for a,b in marks])
  if tabla:
   pie,cabecera,*filas=tabla[0].split(';')
   columnas=cabecera.split('~')
   registros=[fila.split('~')for fila in filas]
   assert len(columnas)>1 and len(filas)>=2 and all(len(f)==len(columnas)for f in registros),(title,tabla)
   d['table']=dict(caption=pie,headers=columnas,rows=registros)
  items.append(d)
 if g in (9,10):apoyos_secundaria(items,g)
 save('series/'+stem+'.json',items)
if __name__=='__main__':
 g=int(sys.argv[1]);stem=f'g{g:02}maq'
 cantidad(g,stem,root/'peru'/'cantidad'/(stem+'.txt'))

