"""Prueba corrección y reproducción en inglés sin enviar grabaciones."""
from screens import *
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
def preparar(ruta):
 js=(BASE/'app.js').read_text()
 i=js.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=js[:i]+""" window.ensayo={abrirRecurso,mostrar,frasesDeDictado,compararDictado,D,S,db,actual:()=>vistaActual}; """+js[i:])
page.route('**/app.js',preparar)
page.add_init_script(script="""window.sonido=[];window.Kantu={ritmo:n=>window.ritmo=n,read:t=>sonido.push(['es',t]),english:t=>{sonido.push(['en',t]);onVoice(true)},stop:()=>onVoice(false),night:()=>{},hasPack:()=>false};""")
try:
 openpage(390,830)
 datos=page.evaluate("""()=>{
 const {D,frasesDeDictado,compararDictado,db}=ensayo;
 const n={},fallos=[];
 for(const [id,frases]of Object.entries(D.phrases)){
  const ficha=db.get(id),dictado=frasesDeDictado(ficha);
  if(ficha.subject!=='Inglés'||frases.length!==dictado.length)fallos.push([id,'cobertura']);
  n[ficha.grade]=(n[ficha.grade]||0)+dictado.length;
  for(const frase of dictado){
   if(!compararDictado(frase,frase.toLowerCase().replace(/'/g,'’'),true).igual)fallos.push([id,'original']);
   if(compararDictado(frase,frase+' outside',true).igual)fallos.push([id,'sobra']);
   if(compararDictado(frase,'',true).igual)fallos.push([id,'falta']);
  }
 }
 const comprobar=(a,b)=>compararDictado(a,b,true);
 const fallas=comprobar("It's time to go.","Its time to go.").cambios.map(d=>d.tipo);
 const apostrofos=["'","’","‘","ʼ","＇"].every(v=>comprobar("You can't stay.","You can"+v+"t stay").igual);
 if(!apostrofos||fallas.join(',')!=='apostrofo,ok,ok,ok')fallos.push(['apóstrofos',fallas]);
 if(comprobar("We're here.","Were here").igual||comprobar("We can't go.","We can go.").igual)fallos.push(['contracciones']);
 for(const [a,b] of [
  ['July 28 and July 29','July twenty-eighth and July twenty-ninth'],
  ['May 31, June 1, March 2','May 31st, June 1st, March 2nd'],
  ['The trip is nonstop.', 'The trip is non-stop.'],
  ['In twenty twenty-six.', 'In 2026.'],
  ['In two thousand and nine.', 'In 2009.'],
  ['In nineteen ninety-nine.', 'In 1999.'],
  ['The late nineteen fifties.', 'The late 1950s.'],
  ['They expect a thousand people.', 'They expect 1,000 people.'],
  ['I counted three hundred.', 'I counted 300.'],
  ['One hundred and eighteen promoters.', '118 promoters.'],
  ['More than nineteen thousand visits.', 'More than 19,000 visits.'],
  ['More than nineteen thousand visits.', 'More than 19 000 visits.'],
  ['More than eleven thousand loans.', 'More than 11000 loans.'],
  ['Twenty-three thousand four hundred and two.', '23,402.'],
  ['I will check the programme and ask the organiser.', 'I will check the program and ask the organizer.'],
  ['The traveller meets two organisers.', 'The traveler meets 2 organizers.'],
  ['Cotton fibres were turned into thread.', 'Cotton fibers were turned into thread.'],
  ['Five thousand years.', '5000 years.'],
  ['The hundred metres.', 'The 100 meters.'],
  ['One thousand six hundred and twenty-two.', '1,622.'],
  ['One hundred and ten.', 'One hundred ten.'],
  ['We paid twenty-five soles.','We paid 25 soles.'],
  ['Her favourite colour is red.', 'Her favorite color is red.'],
  ['Walk three kilometres to the centre.', 'Walk 3 kilometers to the center.']
 ]){
   if(!comprobar(a,b).igual||!comprobar(b,a).igual||compararDictado(a,b,false).igual)fallos.push(['equivalencia',a,b]);
 }
 for(const [a,b]of [
 ['Nineteen thousand','1900'],['Nineteen thousand','19,00'],['Nineteen thousand','19 100'],
 ['Three thousand and seven','307'],['the nineteen fifties','the 1950'],
 ['March 21st','March 21th'],['in twenty twenty','in 2021'],
 ['A hundred and ten','100'],['two hundred and','200'],
 ['Two hundred students','2000 students'],['one thousand','1,00'],
 ['one hundred and twelve','102'],['July 28','July 29'],['July 1','July 1th'],['July 13','July 13rd'],['June 22','June 22th'],['28 cats','28th cats'],['two towns','to towns'],['I have four.','I have 4.5.']]){
  if(comprobar(a,b).igual)fallos.push(['diferentes',a,b]);
 }
 return {n,fallos};
 }""")
 assert not datos['fallos'],datos
 page.evaluate("ensayo.abrirRecurso('g07ino03')")
 click('.phrase-player .dictar')
 page.get_by_role('button',name='Frase 2',exact=True).click(timeout=3000)
 button('Pausada');button('Escuchar audio')
 voz=page.evaluate('sonido.at(-1)')
 assert voz==['en',"Sorry, it's for my friend."],voz
 assert page.evaluate('ritmo')==75
 assert voz[1] not in page.locator('#main').inner_text()
 assert page.locator('#entrada-dictado').get_attribute('lang')=='en'
 button('Detener')
 button('Practicar con la vista')
 assert page.locator('.oir-linea').inner_text()==voz[1]
 button('Ocultar frase y escribir')
 page.fill('#entrada-dictado',"Sorry, its for my friend.")
 button('Comparar mi dictado')
 assert 'Revisa el apóstrofo' in page.locator('.oir-cotejo').inner_text()
 assert page.evaluate("!ensayo.S.dictados.g07ino03")
 screenshot('dictado-ingles')
 button('Escuchar audio');button('Detener')
 button('Volver a intentarlo')
 page.fill('#entrada-dictado',"sorry it’s for my friend")
 button('Comparar mi dictado')
 assert 'Coinciden todas las palabras' in page.locator('.oir-cotejo').inner_text()
 assert page.evaluate('ensayo.S.dictados.g07ino03')==[1]
 button('Siguiente frase')
 assert page.evaluate('ensayo.actual().indice')==2 and not page.input_value('#entrada-dictado')
 page.fill('#entrada-dictado','<img src="x" onerror="window.marca=1">')
 button('Comparar mi dictado')
 assert not page.locator('.oir-cotejo img').count() and not page.evaluate('window.marca')
 assert not page.evaluate("Object.values(localStorage).some(t=>t.includes('my friend')||t.includes('onerror'))")
 for w in (320,360,390,430,740):
  page.set_viewport_size({'width':w,'height':760})
  page.evaluate("ensayo.S.size=1.27;ensayo.S.theme='noche';ensayo.mostrar('dictado',{id:'g07ino03',indice:1,zone:'C'},true)")
  assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
  button('Practicar con la vista')
  assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
 page.reload()
 page.wait_for_selector('#nav button')
 assert page.evaluate('ensayo.S.dictados.g07ino03')==[1]
 assert not errores,errores
 print('Dictado de Inglés verificado por grado',datos['n'],'frases',sum(datos['n'].values()))
finally:
 browser.close();p.stop()
