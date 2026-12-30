from screens import *
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
def expose(route):
 js=(BASE/'app.js').read_text()
 route.fulfill(content_type='application/javascript',body=js[:js.rfind('})();')]+"""
   window.KQ={show:mostrar,get state(){return vistaActual.groups},openItem:abrirRecurso,S,openCourse:abrirCurso};
   """+js[js.rfind('})();'):])
page.route('**/app.js',expose)
def press(a):
 page.locator('button[aria-label="'+a+'"]').first.click(timeout=2200)
def current():return int(page.locator('.ab-total b').text_content())
def ok():assert page.locator('.ab-note.win').count()==1
try:
 openpage(370,790)
 page.evaluate("KQ.openCourse('C',3,'Matemática')")
 click('details.projects summary')
 page.get_by_role('button',name='Tablero de canjes',exact=False).first.click(timeout=4500)
 page.wait_for_selector('.ab-total b')
 assert current()==0
 for i,num in enumerate([2,3,7]):
  for n in range(num):page.locator('.abacus-col').nth(i).locator('.ab-change').first.click()
 assert current()==237
 button('Comprobar');ok()
 button('Canjea')
 assert current()==345
 press('Cambiar una centena por diez decenas')
 assert current()==345
 press('Agrupar diez decenas en una centena')
 assert current()==345
 i=page.evaluate("KQ.state.game.swap.split")
 page.locator('.change-row').nth(i).locator('button').first.click()
 button('Comprobar');ok()
 button('Resta');button('Comprobar');assert page.locator('.ab-note.retry').count()
 press('Cambiar una centena por diez decenas')
 press('Cambiar una decena por diez unidades')
 assert current()==500
 press('Retirar unidad')
 assert current()==499
 press('Deshacer un movimiento')
 assert current()==500
 screenshot('canje-500')
 for a,num in [('unidad',6),('decena',3),('centena',2)]:
  for _ in range(num):press('Retirar '+a)
 assert current()==264
 button('Comprobar');ok()
 screenshot('canje-264')
 for width in [320,360,414,600]:
  page.set_viewport_size({'width':width,'height':780})
  for grade in [2,3,4]:
   page.evaluate("g=>KQ.show('abacus',{grade:g,zone:'C'},true)",grade)
   for b in ['Resta','Canjea','Construye']:
    button(b)
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),(width,grade,b)
    assert page.evaluate("[...document.querySelectorAll('.abacus-col b')].every(b=>b.clientWidth<=b.parentElement.clientWidth+1)"),(width,grade,b)
 assert not errors,errors
 print('Tres modos y tres niveles correctos a 4 anchos. Se conserva el valor en ambos sentidos, deshacer, 500 − 236, avance local y evaluación comprobados.')
finally:browser.close();p.stop()
