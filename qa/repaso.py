from screens import *
errors=[]
page.set_default_timeout(3000)
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:errors.append(str(r.url)) if r.status>=400 else None)
def expose(route):
 script=(BASE/'app.js').read_text()
 i=script.rfind('})();')
 route.fulfill(content_type='application/javascript',body=script[:i]+""" window.KQ={show:mostrar,db,recordOne:registrarRespuesta,moveRecall:programarRepaso,recallHistory:historialRepaso,dayIndex:indiceDia,recallDue:pendientesRepaso,diagnosis:diagnostico,root:irAInicio,questions:preguntas,persist:guardarProgreso,beginAttempt:iniciarPrueba,finishAttempt:terminarPrueba,S}; """+script[i:])
page.route('**/app.js',expose)
def fit():
 assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),page.viewport_size
 assert page.evaluate("[...document.querySelectorAll('.recall-date')].every(e=>e.clientWidth+1>=e.scrollWidth)")
try:
 openpage(390,835)
 assert page.evaluate("""()=>{
  const a={},now=Date.now(),day=KQ.dayIndex(now);
  function step(days,ok=true,help=false){
   const date=new Date(now);date.setDate(date.getDate()+days);
   KQ.moveRecall(a,ok,help,date.getTime());a.last=ok;a.assist=help;a.when=date.getTime();
   return a.due-day;
  }
  if(step(0)!==1||step(0)!==1||step(1)!==4||step(2)!==4||step(4)!==11||step(11)!==25||step(25)!==55||step(55)!==85)return false;
  if(step(56,false)!==56||step(56)!==57||step(57,true,true)!==57||step(57)!==58)return false;
  let old={last:true,assist:false,when:now};
  KQ.moveRecall(old,true,false,now);
  return old.due===day+1&&old.stage===1;
 }""")
 page.evaluate("KQ.S.grade=4;KQ.root('practice')")
 page.get_by_role('button',name='Mi plan de repaso',exact=False).first.click(timeout=3500)
 page.locator('#recall-course').select_option('Matemática')
 screenshot('diagnostico')
 button('Iniciar diagnóstico')
 assert page.evaluate("""()=>{
  const a=KQ.S.current,qs=a.ids.map(i=>KQ.questions.get(i));
  return a.ids.length===10&&a.mode==='exam'&&!a.limit&&qs.every(q=>q.subject==='Matemática'&&q.grade===4)&&new Set(qs.map(q=>q.owner.unit)).size>6;
 }""")
 page.evaluate("""()=>{
   const a=KQ.S.current;
   for(let [n,id] of a.ids.entries()){
     let q=KQ.questions.get(id);
     if(n===1)continue;
     a.answers[id]=n===2?'sin clave':q.type==='choice'?q.correct:q.answers[0]
   }
   KQ.finishAttempt()
 }""")
 assert page.evaluate("KQ.S.attempts[0].correct===8")
 page.get_by_role('button',name='Mi plan de repaso',exact=False).first.click()
 assert page.locator('.recall-row').count()==2
 assert page.locator('.recall-date i').nth(1).inner_text()=='8'
 fit();screenshot('plan-hoy')
 page.locator('.recall-date').nth(1).click();assert page.locator('.recall-row').count()==8
 page.locator('.recall-date').first.click()
 button('Empezar repaso (2)')
 page.evaluate("""()=>{
   const a=KQ.S.current;
   for(let id of a.ids){let q=KQ.questions.get(id);a.answers[id]=q.type==='choice'?q.correct:q.answers[0]}
   a.helps[a.ids[0]]=true;
   KQ.finishAttempt();
 }""")
 page.reload()
 page.evaluate("KQ.show('recall',{zone:'C',grade:4,subject:'Matemática'},true)")
 assert page.locator('.recall-row').count()==1
 assert page.locator('.recall-reason').inner_text()=='Con ayuda'
 assert page.locator('.recall-date i').nth(1).inner_text()=='9'
 assert page.evaluate("""()=>KQ.recallHistory('C',3).length===0&&KQ.diagnosis('A',0,'').length===10&&KQ.diagnosis('U',0,'').length===10""")
 for w in [320,368,432,680]:
  page.set_viewport_size(dict(width=w,height=740))
  page.evaluate("""()=>{KQ.S.size=1.27;KQ.show('recall',{zone:'C',grade:4,subject:'Matemática'},true)}""")
  fit()
  page.locator('.recall-date').nth(1).click();fit()
  page.locator('.recall-date').nth(4).click();fit()
 assert not errors,errors
 print('Intervalos, reintento prematuro, historial previo, diagnóstico por unidades, pista, persistencia y formato accesible correctos.')
finally:browser.close();p.stop()
