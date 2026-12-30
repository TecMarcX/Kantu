"""Comprueba el dictado, las equivalencias de apóstrofo y el repaso de vocabulario."""
from screens import *
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
def inspect(route):
 js=(BASE/'app.js').read_text()
 route.fulfill(content_type='application/javascript',body=js[:js.rfind('})();')]+"""
 window.KQ={show:mostrar,S,lexicon:vocabulario,current:()=>palabrasPorId.get(vistaActual.words[vistaActual.at||0]),openItem:abrirRecurso};
 """+js[js.rfind('})();'):])
page.route('**/app.js',inspect)
try:
 openpage(320,705)
 page.evaluate("KQ.show('words',{zone:'C',method:'spell',group:42})")
 button('Comprobar')
 assert 'Escribe' in page.locator('#spell-error').text_content()
 page.locator('#fill-english').fill('test')
 button('Comprobar')
 page.wait_for_selector('#vocab-feedback')
 assert page.evaluate("KQ.S.words[KQ.current().id].due")
 button('Siguiente')
 word=page.evaluate('KQ.current().en')
 page.locator('#fill-english').fill(word.replace("'",'’').strip('?! .').upper())
 button('Comprobar')
 assert page.evaluate("!KQ.S.words[KQ.current().id].due")
 assert '¡Muy bien!' in page.locator('#vocab-feedback').inner_text()
 for i in range(42,60):
  page.evaluate("i=>KQ.show('words',{zone:'C',method:'spell',group:i},true)",i)
  assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),i
 page.set_viewport_size({'width':390,'height':844})
 screenshot('dictado')
 assert not errors,errors
 print('Dictados, corrección, repetición y pantalla de 320 px verificados.')
finally:browser.close();p.stop()
