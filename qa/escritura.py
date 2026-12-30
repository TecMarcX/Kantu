"""Verifica un borrador, su revisión, exportación, guardado y borrado."""
from screens import *
fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
def probar(ruta):
 guion=(BASE/'app.js').read_text()
 i=guion.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=guion[:i]+""" window.cuaderno={show:mostrar,db,openItem:abrirRecurso,S,root:irAInicio,permiteEscribir,listaEscritos,palabrasEscrito,sugerenciasTexto,recuperarEscrito,refresh:actualizarVista}; """+guion[i:])
page.route('**/app.js',probar)
page.add_init_script(script="""window.salvado='';window.Kantu={night:()=>{},hasPack:()=>false,copy:t=>salvado=t,notes:t=>salvado=t,stop:()=>{},read:t=>salvado=t};""")
def parcial(texto):page.get_by_role('button',name=texto,exact=False).first.click(timeout=4000)
def ancho():
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 assert 'undefined' not in page.locator('main').inner_text()
try:
 openpage()
 assert page.evaluate("""()=>{const c=cuaderno;return KD.school.every(t=>c.permiteEscribir(t)===(t.grade>=3&&t.subject!=='Inglés'))&&KD.college.every(t=>c.permiteEscribir(t))&&c.palabrasEscrito('Obtuve 10,25 soles.').length===3&&c.sugerenciasTexto('¿Cómo estás?').length===0}""")
 page.evaluate("cuaderno.openItem('g05coe01')")
 parcial('Escribe sobre el tema')
 assert page.locator('#esc-tip option').count()==8
 assert page.locator('#esc-tip').input_value()=='noticia'
 page.select_option('#esc-tip','relato')
 assert not page.evaluate('cuaderno.listaEscritos().length')
 screenshot('escritura-inicio')
 borrador='al bajar de la la combi me pregunté qué hora era?'
 page.fill('#mi-escrito',borrador)
 assert 'Guardado en el dispositivo' in page.locator('#estado-escrito').inner_text()
 button('Escuchar')
 assert page.evaluate('salvado')==borrador
 button('Revisar mi borrador')
 assert page.locator('.esc-pistas li').count()==3
 screenshot('escritura-revision')
 click('.esc-revision button')
 button('Editar una copia')
 corregido='Al bajar de la combi me pregunté «¿qué hora será?».\nBusqué mi reloj. <img src=x> & «dos».'
 page.fill('#mi-escrito',corregido)
 button('Comparar versiones')
 assert page.locator('.esc-listo').count()==0
 assert page.locator('.esc-compara img').count()==0
 assert page.locator('.esc-parrafos').all_text_contents()==[borrador,corregido]
 click('.esc-revision button')
 button('Exportar texto')
 assert borrador in page.evaluate('salvado') and corregido in page.evaluate('salvado')
 page.reload()
 page.wait_for_selector('#nav button')
 page.evaluate("cuaderno.root('progress')")
 parcial('Mis escritos')
 assert len(page.evaluate('cuaderno.listaEscritos().map(t=>t.ficha.id)'))==1
 click('#filter-results button')
 assert page.locator('#mi-escrito').input_value()==corregido
 button('Comparar versiones')
 assert page.locator('.esc-listo').count()==1
 screenshot('escritura-dos')
 for anchura in (320,360,392,440,725):
  page.set_viewport_size({'width':anchura,'height':844})
  for tamano in (1,1.27):
   page.evaluate("""s=>{cuaderno.S.size=s;cuaderno.S.theme='noche';cuaderno.refresh(0)}""",tamano)
   ancho()
   button('Seguir mejorando');ancho();button('Comparar versiones')
 button('Borrar escrito');button('Cancelar')
 assert page.evaluate('cuaderno.listaEscritos().length')==1
 button('Borrar escrito')
 click('.sheet .solid')
 assert not page.evaluate('cuaderno.listaEscritos().length')
 page.evaluate("cuaderno.openItem(KD.college[0].id)")
 parcial('Escribe sobre el tema');ancho()
 page.evaluate("""()=>{Object.defineProperty(Storage.prototype,'setItem',{value:()=>{throw new Error('lleno')}})}""")
 page.fill('#mi-escrito','El texto sigue visible.')
 assert 'No se pudo guardar' in page.locator('#estado-escrito').inner_text()
 button('Exportar texto')
 assert 'El texto sigue visible.' in page.evaluate('salvado')
 assert not fallos,fallos
 print('Borrador, revisión, pistas, guardado, exportación y borrado probados. 5 anchos y 2 tamaños de letra.')
finally:browser.close();p.stop()
