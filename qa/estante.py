"""Recorre títulos instalados, opcionales, copia, importación y borrado de la caché."""
from screens import *
import pymupdf
def muestra(peticion):
 clave,n=peticion.request.url.split('/muestra/')[-1].rsplit('/',1)
 originales={'bed/pachacamac':ROOT/'tmp/museos/abc.pdf'}
 archivo=originales.get(clave,ROOT/('tmp/colecciones/'+clave.split('/')[-1]+'.pdf'))
 if not archivo.exists():
  peticion.fulfill(status=200,body=b'',content_type='image/png')
  return
 with pymupdf.open(archivo)as documento:
  pagina=documento[int(n.split('.')[0])-1]
  escala=min(960/pagina.rect.width,1344/pagina.rect.height)
  peticion.fulfill(status=200,body=pagina.get_pixmap(matrix=pymupdf.Matrix(escala,escala)).tobytes('png'),content_type='image/png')
page.route('**/muestra/**',muestra)
import json
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:errors.append(r.url) if r.status>=400 else None)
def part(s):page.get_by_role('button',name=s,exact=False).first.click(timeout=4500)
page.add_init_script(script="""window.traces=[];window.files={};
window.Kantu={night:()=>{},stop:()=>{},position:()=>0,hasPack:s=>!!files[s],
storage:()=>JSON.stringify({apk:641000000,free:5000000000,downloads:files,used:Object.values(files).reduce((a,v)=>a+v,0)}),
pdf:(s,t,p,i)=>{traces.push([s,t,p,JSON.parse(i)]);if(/^estante|bed/.test(s))files[s]=3200000},
importPDF:(s,t,p,i)=>{traces.push(['import',s,t,p,JSON.parse(i)])},
removePack:s=>{if(files[s]){delete files[s];return true;}return false;}}""")
try:
 openpage()
 button('Biblioteca');part('Biblioteca del Perú')
 screenshot('repositorio')
 button('Sin conexión')
 part('Producto bruto interno')
 part('Abrir PDF')
 assert page.evaluate("traces.at(-1)[0].includes('archivo/inei01.pdf')")
 screenshot('pbi')
 button('Volver')
 button('Colegio')
 page.locator('.search-input').fill('Origami')
 part('Origami con la colección')
 part('Ya tengo el PDF')
 assert page.evaluate("traces.at(-1)[0]==='import'&&traces.at(-1)[1]==='estante/pac1.pdf'")
 part('Descargar PDF')
 button('Descargar y abrir')
 assert page.evaluate("traces.at(-1)[0]==='estante/pac1.pdf'")
 page.evaluate("wakeKantu()")
 part('Abrir PDF')
 button('Volver');part('Descargas (1)')
 page.locator('.search-input').fill('')
 part('Origami con')
 part('Quitar descarga');button('Quitar')
 part('Ya tengo el PDF')
 button('Biblioteca');part('Láminas e ilustraciones')
 page.locator('.search-input').fill('Quipu');part('Quipu')
 part('Abrir reverso');button('Descargar y abrir')
 call=page.evaluate("traces.at(-1)")
 assert call[0]=='bed/pachacamac.pdf' and call[2]==35 and [1,'Quipu',34,35] in call[3],call
 page.evaluate("wakeKantu()")
 if (ROOT/'tmp/museos/abc.pdf').exists():
  imagen=page.locator('.muestra-lamina img')
  imagen.evaluate("el=>el.decode()")
  assert imagen.get_attribute('src')=='muestra/bed/pachacamac/34.png'
  page.get_by_text('Descarga eliminada',exact=True).wait_for(state='hidden',timeout=6000)
  screenshot('previa-frente')
  button('Ver reverso')
  imagen.evaluate("el=>el.decode()")
  assert imagen.get_attribute('src')=='muestra/bed/pachacamac/35.png'
  screenshot('previa-reverso')
  button('Ampliar la página 35 en el lector')
  assert page.evaluate('traces.at(-1)[2]')==35
  button('Ver frente')
 part('Quitar descarga');button('Quitar')
 assert page.evaluate("Object.keys(files).length===0")
 button('Volver');page.locator('.search-input').fill('');button('Para colorear');part('Pota')
 part('Abrir la ficha');button('Descargar y abrir')
 call=page.evaluate("traces.at(-1)")
 assert call[0]=='estante/mar56.pdf' and call[2]==4 and len(call[3])==12,call
 page.evaluate("wakeKantu()");button('Volver');button('Sin conexión');part('Gamitana');part('Abrir la ficha')
 assert page.evaluate("traces.at(-1)[2]===13")
 button('Biblioteca');part('Biblioteca del Perú');part('Descargas (1)');part('Los recursos pesqueros del Perú')
 part('Quitar descarga');button('Quitar')
 assert page.evaluate("Object.keys(files).length===0")
 button('Biblioteca');part('Láminas e ilustraciones');button('Arte y mapas')
 part('Mapa lingüístico del Perú')
 page.wait_for_function("!document.querySelector('.live')",timeout=3800)
 screenshot('mapa-linguistico')
 assert page.get_by_text('Abrir reverso',exact=True).count()==0
 part('Leyenda y fuente');button('Descargar y abrir')
 call=page.evaluate('traces.at(-1)')
 assert call[0]=='estante/litb3563.pdf' and call[2]==2 and call[3][1]==[1,'Leyenda y fuente',2,0],call
 page.evaluate('wakeKantu()')
 assert 'Quechua' not in page.locator('body').inner_text() and 'Shipibo-konibo' not in page.locator('body').inner_text()
 part('Ficha de actividades · Castellano')
 part('Descargar PDF');button('Descargar y abrir')
 assert page.evaluate("traces.at(-1)[0]==='estante/litb3564.pdf'")
 page.evaluate('wakeKantu()')
 part('Mapa lingüístico del Perú')
 button('Biblioteca');part('Biblioteca del Perú');button('Sin conexión')
 page.locator('.search-input').fill('Amaru')
 part('El Amaru. Semidiós del agua');part('Abrir PDF')
 assert page.evaluate("traces.at(-1)[0]==='archivo/lita2530.pdf'")
 assert not errors,errors
 print('Verificados PDF incluidos y opciones de descarga, lectura, importación, reverso y eliminación en la interfaz.')
finally:
 browser.close();p.stop()
