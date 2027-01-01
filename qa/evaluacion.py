"""Flujo de evaluación sin red. Las respuestas provienen de los datos de prueba del paquete."""
from screens import *
errors=[]
page.set_default_timeout(3000)
page.on('pageerror',lambda e: errors.append(str(e)))
page.on('response',lambda r: errors.append(r.url) if r.status>=400 else None)
def instrument(route):
 js=(BASE/'app.js').read_text()
 route.fulfill(content_type='application/javascript',body=js[:js.rfind('})();')]+"""
 window.q={S,questions:preguntas,db,beginDaily:iniciarRetoDiario,openConfig:configurarPrueba,show:mostrar,beginLesson:practicarLeccion,beginAttempt:iniciarPrueba,studyStats:estadisticasEstudio,reviewPool:preguntasRepaso,root:irAInicio,checkTimer:revisarReloj,persist:guardarProgreso,mismoNumero,textMatch:coincideRespuesta,openItem:abrirRecurso};
 """+js[js.rfind('})();'):])
page.route('**/app.js',instrument)
def response(correct=True):
 item=page.evaluate('''()=>{const a=q.S.current;const {type,correct,options,answers}=q.questions.get(a.ids[a.at]);return {type,correct,options,answers}}''')
 if item['type']=='choice':
  idx=item['correct'] if correct else (item['correct']+1)%len(item['options'])
  page.locator('.answers .alt').nth(idx).click()
 else:
  page.locator('#write').fill(str(item['answers'][0]) if correct else '???')
def submit():click('form button[type="submit"]')
try:
 openpage()
 assert page.evaluate("""()=>q.mismoNumero('  3 / 4 ','0,75')&&q.mismoNumero('−4','-4,0')&&!q.mismoNumero('1/0','0')&&!q.mismoNumero(' ','0')&&!q.textMatch({answers:['año']},'ano')&&!q.textMatch({strict:true,answers:['árbol']},'arbol')""")
 assert page.evaluate("""()=>{
   const item={zone:'C',subject:'Matemática',grade:10,type:'number',answers:['0,045']};
   return q.textMatch(item,'4,5 × 10⁻²')&&q.textMatch(item,'45e-3')&&
    !q.textMatch(item,'4,5e-1')&&!q.textMatch({...item,grade:2},'45e-3')&&
    q.textMatch({...item,zone:'U',grade:1},'45*10^-3');
 }""")
 page.evaluate("""()=>{const pool=[...q.questions.values()].filter(e=>e.zone==='C'&&e.grade===1&&e.subject!=='Inglés');q.beginAttempt(['choice','number','word'].map(t=>pool.find(e=>e.type===t).id),'Tres modalidades','C')}""")
 submit()
 assert page.locator('#test-error').inner_text()
 for i in range(3):
  response(i!=1);submit()
  page.wait_for_selector('#feedback')
  assert page.locator('#feedback .right').count()==(i!=1)
  if i==1:screenshot('calculo-corregido')
  submit()
 res=page.evaluate('()=>q.S.attempts[0]')
 assert res['correct']==2 and res['pct']==67 and res['blank']==0
 screenshot('resultado')
 page.reload()
 assert page.evaluate("""()=>q.S.attempts.length===1&&q.studyStats('C',1).right===2&&q.reviewPool('C',1).length===1""")
 page.evaluate("""()=>q.beginAttempt(KD.bank.slice(0,5).map(e=>e.id),'Prueba nacional','A','exam',5)""")
 for i in range(5):
  if i==1:button('Marcar para revisar')
  if i!=2:response(i!=3)
  submit()
 button('Entregar y corregir')
 a=page.evaluate('()=>q.S.attempts[0]')
 assert a['correct']==3 and a['blank']==1 and len(a['wrong'])==2 and len(a['flags'])==1
 page.evaluate("""()=>q.beginAttempt(KD.bank.slice(-5).map(e=>e.id),'Tiempo','A','exam',1)""")
 response();page.evaluate('()=>{q.S.current.limit=Date.now()-30;q.checkTimer()}')
 assert page.evaluate('()=>q.S.current===null&&q.S.attempts[0].expired&&q.S.attempts[0].correct===1')
 page.evaluate("""()=>q.beginLesson(KD.college[0])""")
 while page.evaluate('()=>!!q.S.current'):
  response();submit();submit()
 assert page.evaluate('()=>q.S.attempts[0].pct===100&&q.S.done.includes(KD.college[0].id)')
 if page.evaluate("()=>!!q.questions.get('u435_1')"):
  page.evaluate("""()=>q.beginAttempt(['u435_1'],'Masa atómica','U','learn',0)""")
  assert '2,5e3' in page.locator('body').inner_text()
  page.locator('#write').fill('2,08 × 10¹')
  submit()
  assert page.locator('#feedback .right').count()==1
  submit()
  assert page.evaluate("()=>q.S.attempts[0].correct===1")
 assert not errors,errors
 print('Aprobadas las modalidades de práctica, cálculo, repaso, guardado, simulacro, tiempo y progreso.')
finally:
 browser.close();p.stop()
