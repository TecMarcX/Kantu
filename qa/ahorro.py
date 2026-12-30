"""Valida los cálculos de ahorro y los controles en un teléfono pequeño."""
from screens import *
fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
def instrumentar(ruta):
 guion=(BASE/'app.js').read_text()
 i=guion.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=guion[:i]+""" window.pruebaClub={openCourse:abrirCurso,get vista(){return vistaActual.ahorro},S,retoAhorro}; """+guion[i:])
page.route('**/app.js',instrumentar)
def abrir():
 page.evaluate("pruebaClub.openCourse('C',5,'Personal Social')")
 click('details.projects summary')
 page.get_by_role('button',name='La meta del club',exact=False).first.click(timeout=4000)
def revisar():
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 assert page.evaluate("Array.from(document.querySelectorAll('.ah-col')).every(col=>col.getBoundingClientRect().width>7)")
def resolver(texto):
 page.fill('#ah-respuesta',texto)
 button('Comprobar')
try:
 openpage(390,840)
 abrir()
 revisar()
 assert 'Faltan S/ 12' in page.locator('.ah-grafico').inner_text()
 screenshot('meta-libros')
 for _ in range(2):button('Aumentar aporte semanal en 1')
 assert 'justo' in page.locator('.ah-grafico').inner_text()
 button('Aumentar semanas en 1')
 assert 'Quedan S/ 8' in page.locator('.ah-grafico').inner_text()
 button('Volver al ejemplo')
 button('Resuelve')
 resolver('')
 assert 'entero' in page.locator('.ab-note').inner_text()
 resolver('12')
 assert 'Revisa' in page.locator('.ab-note').inner_text()
 resolver('8')
 assert '8 soles' in page.locator('.ab-note.win').inner_text()
 screenshot('meta-reto')
 for i in range(1,5):
  button('Siguiente reto')
  clave=page.evaluate("pruebaClub.vista.reto.clave")
  resolver(str(clave))
  assert page.locator('.ab-note.win').count()
 assert page.evaluate("pruebaClub.S.ahorro[5]")=={'resueltos':5,'primero':4}
 page.reload()
 page.wait_for_selector('button[data-course]')
 abrir()
 button('Resuelve')
 assert page.evaluate('pruebaClub.vista.reto.paso')==5
 button('Prueba un plan')
 for ancho in (320,360,390,420,680):
  page.set_viewport_size({'width':ancho,'height':800})
  revisar()
 for _ in range(4):button('Aumentar semanas en 1')
 assert page.locator('.ah-col').count()==11
 revisar()
 assert page.evaluate(r"""()=>{for(let grado=4;grado<=11;grado++)for(let i=0;i<1000;i++){
  let r=pruebaClub.retoAhorro(grado,i),[meta,base,primero,segundo]=(r.contexto+' '+r.pregunta).match(/\d+/g).map(Number);
  let resultado=[(meta-base)/primero,(meta-base)/primero,base+primero*segundo,(meta+primero-base)/segundo][i%4];
  if(r.clave!==resultado||resultado<=0||!Number.isInteger(r.clave))return false
 }return true}""")
 assert not fallos,fallos
 print('Ahorro validado con 8 000 retos, cinco pantallas, modos de práctica y cálculo y persistencia local.')
finally:browser.close();p.stop()
