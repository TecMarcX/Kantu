from screens import *
from collections import Counter
import json
import pymupdf as pdf
from PIL import Image
d=json.load(open(ROOT/'content/peru/laminas.json'))
vols=json.load(open(ROOT/'content/peru/descargas.json'))
for fp in (ROOT/'content/peru/obras').glob('*.json'):
 for v in json.load(open(fp)):vols[v['ref']]=v
for item in d:
 if 'path' in item:
  im=Image.open(BASE/item['path']);im.verify()
  f=pdf.open(BASE/item['pdf']);assert len(f)==1 and len(f[0].get_links())>=1
  if item['id']=='wc00':f[0].get_pixmap(matrix=pdf.Matrix(.95,.95)).save(str(TMP/'flor-papel.png'))
  f.close()
 else:
  book=item.get('booklet','bed/primaria.pdf')
  limit=vols[book]['pages']
  if item.get('hojas'):assert all(1<=n<=limit for n in item['hojas']) and 'front'not in item and 'back'not in item
  if item.get('rotulos'):assert len(item['rotulos'])==len(item['hojas']) and all(item['rotulos'])
  if 'front' in item:assert item['front']%2==(1 if book in ('bed/primaria.pdf','estante/mapam.pdf','estante/nove17.pdf','estante/indplan.pdf') else 0) and item['back']==item['front']+1<=limit
  else:assert 'back' not in item and 1<=item['page']<=limit
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:errors.append(r.url) if r.status>=400 else None)
def buttonpart(s):page.get_by_role('button',name=s,exact=False).first.click(timeout=4000)
try:
 openpage()
 button('Biblioteca')
 buttonpart('Láminas e ilustraciones')
 screenshot('publicadas')
 buttonpart('El pez dorado');screenshot('reverso')
 button('Volver');button('Recortables');buttonpart('Un felino Ychma')
 page.get_by_text('Abrir la ficha · pág. 6').wait_for(timeout=3900)
 assert page.get_by_text('Abrir reverso').count()==0
 screenshot('recorte-pachacamac')
 button('Volver');buttonpart('Memoria de piezas y nombres')
 assert page.get_by_text('Abrir la ficha · pág. 1',exact=True).count()==1
 assert page.get_by_text('Abrir la ficha · pág. 2',exact=True).count()==1
 assert page.get_by_text('Abrir reverso').count()==0
 screenshot('recorte-memoria')
 button('Volver');buttonpart('Personajes y vestuario de papel')
 for rotulo in ('Guía de uso · pág. 27','Personajes · pág. 28','Ropa y accesorios · pág. 29'):
  assert page.get_by_text(rotulo,exact=True).count()==1,rotulo
 assert page.get_by_text('Abrir reverso').count()==0
 screenshot('recorte-pucp')
 button('Volver');buttonpart('La consulta previa en cinco preguntas')
 assert page.get_by_text('Abrir frente',exact=True).count()==1
 assert page.get_by_text('Abrir reverso',exact=True).count()==1
 assert 'cuatro solapas' in page.locator('body').inner_text()
 assert 'Tarjeta del museo' not in page.locator('body').inner_text()
 screenshot('desplegable-consulta')
 button('Volver');buttonpart('Una cuenca de arriba abajo')
 assert 'Abrir la ficha · pág. 17' in page.locator('body').inner_text()
 assert page.get_by_text('Abrir reverso').count()==0
 button('Volver');button('Dos caras');page.locator('.search-input').fill('Indeci');buttonpart('La seguridad empieza en casa')
 cuerpo=page.locator('body').inner_text()
 assert 'Abrir frente' in cuerpo and 'Abrir reverso' in cuerpo
 assert 'Tablero familiar' in cuerpo and 'Tarjeta del museo' not in cuerpo
 screenshot('tablero-indeci')
 button('Volver');page.locator('.search-input').fill('');button('Para colorear');page.locator('.search-input').fill('una tarde junto');buttonpart('Una tarde junto al río')
 cuerpo=page.locator('body').inner_text()
 assert all(t in cuerpo for t in ('El juego · pág. 2','La pelota · pág. 3','Junto al río · pág. 4','las páginas 2 a 4'))
 assert 'Abrir reverso' not in cuerpo
 screenshot('cuida-comunidad')
 button('Volver');page.locator('.search-input').fill('');button('Ambiente');page.locator('.search-input').fill('Renzo');buttonpart('Renzo y las pasturas de Cajamarca')
 assert 'Abrir la ficha · pág. 8' in page.locator('body').inner_text()
 button('Volver');page.locator('.search-input').fill('');button('Origami');buttonpart('Una lúcuma de papel')
 assert page.get_by_text('Abrir la ficha · pág. 19',exact=True).count()==1
 assert page.get_by_text('Abrir la ficha · pág. 20',exact=True).count()==1
 assert page.get_by_text('Abrir reverso').count()==0
 screenshot('origami-lucuma')
 button('Volver');button('Para colorear');buttonpart('Paiche')
 assert 'Abrir la ficha · pág. 14' in page.locator('body').inner_text()
 assert page.get_by_text('Abrir reverso').count()==0
 assert 'undefined' not in page.locator('body').inner_text()
 assert 'Compara el modelo a color' in page.locator('body').inner_text()
 assert chr(64)+'{' not in page.locator('body').inner_text()
 screenshot('imarpe')
 button('Volver')
 page.locator('.search-input').fill('Proclamación de la Independencia')
 buttonpart('La proclamación de la Independencia, de Juan Lepiani')
 assert 'Abrir la ficha · pág. 10' in page.locator('body').inner_text()
 assert page.get_by_text('Abrir reverso').count()==0
 screenshot('lamina-independencia')
 button('Volver');button('Dos caras')
 page.locator('.search-input').fill('quipu')
 buttonpart('Quipu')
 page.get_by_text('Página 34',exact=True).wait_for(timeout=3900)
 page.get_by_text('Página 35',exact=True).wait_for(timeout=3900)
 screenshot('quipu')
 button('Volver');page.locator('.search-input').fill('');button('Sin conexión')
 buttonpart('La flor y sus partes');screenshot('flor')
 buttonpart('Ver a tamaño completo')
 page.wait_for_selector('.zoom-poster img')
 button('Cerrar')
 button('Inicio');buttonpart('Ciencia y Tecnología')
 page.locator('.search-input').fill('La flor y sus partes')
 click('.topic-row')
 page.wait_for_selector('.printed-related')
 screenshot('flor-curso')
 button('Inicio');buttonpart('Matemática');click('details.projects > summary')
 buttonpart('La feria de Kantu')
 screenshot('feria-kantu');button('A diez');screenshot('feria-diez')
 assert not errors,errors
 print('Verificadas',dict(Counter(x['type'] for x in d)))
finally:
 browser.close();p.stop()
