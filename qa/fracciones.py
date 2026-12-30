from screens import *
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:errors.append(str(r.url)) if r.status>=400 else None)
def expose(route):
 script=(BASE/'app.js').read_text()
 i=script.rfind('})();')
 route.fulfill(content_type='application/javascript',body=script[:i]+""" window.KQ={show:mostrar,get state(){return vistaActual.strips},stripModel:modeloTiras,openCourse:abrirCurso,S}; """+script[i:])
page.route('**/app.js',expose)
def active():return page.evaluate("KQ.state[KQ.state.mode]")
def win():assert page.locator('.ab-note.win').count(),active()
def openGrade(g):page.evaluate("g=>KQ.show('strips',{grade:g,zone:'C'},true)",g)
def strip(x):return page.locator('.fr-strip.'+x)
def paint(i,x='amber'):strip(x).locator('button.slice').nth(i-1).click(timeout=2000)
def size(n,x='amber'):strip(x).locator('select').select_option(str(n))
def look():
 assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
 assert page.evaluate("[...document.querySelectorAll('.fr-name')].every(a=>a.scrollWidth<=a.clientWidth+1)"),page.viewport_size
 assert page.evaluate("new Set([...document.querySelectorAll('.fr-track')].map(a=>a.clientWidth)).size===1")
 assert page.evaluate("""Array.from(document.querySelectorAll('.fr-track')).every(a=>{
   const measures=Array.from(a.children).map(b=>b.getBoundingClientRect().width);
   return Math.max(...measures)-Math.min(...measures)<.05;
 })""")
try:
 openpage(390,830)
 page.evaluate("KQ.openCourse('C',4,'Matemática')")
 click('details.projects summary')
 page.get_by_role("button",name="Tiras de fracciones",exact=False).first.click(timeout=4000)
 assert page.locator('.fr-eq strong').inner_text()=='2/3 = 4/6'
 screenshot('dos-tercios')
 paint(3,'jade')
 assert '3/3 >' in page.locator('.fr-eq').inner_text()
 size(6,'jade');assert '3/6 <' in page.locator('.fr-eq').inner_text()
 button('Añadir una parte de A');assert '4/6 =' in page.locator('.fr-eq').inner_text()
 button('Quitar una parte de A');assert active()['a']==3
 button('Compara');button('Comprobar')
 assert 'Elige primero' in page.locator('.ab-note').inner_text()
 button('Menor');button('Comprobar');assert active()['tries']==1
 button('Mayor');button('Comprobar');win();screenshot('fr-repaso')
 button('Siguiente reto');button('Igual');button('Comprobar');win()
 button('Calcula');paint(2);button('Comprobar')
 assert 'menos de lo necesario' in page.locator('.ab-note').inner_text()
 size(10);paint(6);button('Comprobar');win()
 assert 'equivale a 3/5' in page.locator('.ab-note').inner_text()
 button('Siguiente reto');size(4);paint(2);button('Comprobar');win()
 assert page.evaluate("KQ.S.strips['4-op'].done===2&&KQ.S.strips['4-op'].first===1")
 page.reload();page.wait_for_selector('#nav button',timeout=5000);openGrade(4);button('Calcula')
 assert active()['step']==2
 openGrade(5);button('Calcula');paint(3);button('Comprobar');win();screenshot('fr-calculo')
 button('Siguiente reto');size(2);paint(1);button('Comprobar');win()
 assert page.evaluate("""()=>{for(let g=4;g<=11;g++)for(let i=0;i<2500;i++){
  const r=KQ.stripModel(g,'op',i),cmp=KQ.stripModel(g,'cmp',i);
  if(!Number.isInteger(r.total)||r.unit>12||r.total>r.unit||r.total<=0||g==4&&r.b!==r.d||r.total*r.b*r.d!==r.unit*(r.a*r.d+r.sign*r.c*r.b))return false;
  if(!Number.isInteger(cmp.x)||!Number.isInteger(cmp.y)||cmp.a*cmp.d*cmp.y!==cmp.b*cmp.c*cmp.x)return false;
 }return true}""")
 for w in (320,360,390,420,680):
  page.set_viewport_size({'width':w,'height':780})
  for g in (4,6,11):
   openGrade(g);size(12,'jade');size(12,'purple');paint(11,'jade');paint(12,'purple')
   look();button('Compara');look();button('Calcula');size(12);paint(11);look()
 assert not errors,errors
 print('40 000 casos numéricos, controles, comparación, corrección, equivalencias, cinco anchos de pantalla y persistencia correctos.')
finally:browser.close();p.stop()
