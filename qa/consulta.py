from screens import *
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
def inspect(route):
 js=(BASE/'app.js').read_text()
 route.fulfill(content_type='application/javascript',body=js[:js.rfind('})();')]+"""
   window.KQ={S,db,show:mostrar,openItem:abrirRecurso,beginAttempt:iniciarPrueba,finishAttempt:terminarPrueba,reviewPool:preguntasRepaso,questions:preguntas};
 """+js[js.rfind('})();'):])
page.route('**/app.js',inspect)
try:
 openpage(360,760)
 page.evaluate("KQ.openItem('g03ctc15')")
 assert page.locator('.study-table tbody tr').count()==4
 page.locator('.study-table').scroll_into_view_if_needed();screenshot('tabla-senamhi')
 page.evaluate("KQ.beginAttempt(['g03ctc15_1'],'Temperaturas','C')")
 page.locator('#write').fill('agosto')
 button('Consultar el tema')
 assert page.locator('.help-reader .study-table').count()==1
 screenshot('reminder')
 button('Volver a la pregunta')
 assert page.locator('#write').input_value()=='agosto'
 button('Comprobar')
 button('Terminar')
 assert page.evaluate("KQ.S.attempts[0].withHint===1&&KQ.S.attempts[0].correct===1&&KQ.reviewPool().includes('g03ctc15_1')")
 page.evaluate("KQ.beginAttempt(['g03ctc15_1'],'Simulacro app','C','exam',5)")
 assert not page.locator('.read-help, .hint').count()
 assert not errors,errors
 print('La consulta de la materia conserva la respuesta, registra apoyo y recomienda repaso. Simulacro sin ayudas.')
finally:browser.close();p.stop()
