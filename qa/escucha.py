"""Dictado en castellano. Verifica acentos, omisiones y voz simulada."""
from screens import *
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
def prueba(ruta):
 guion=(BASE/'app.js').read_text()
 i=guion.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=guion[:i]+""" window.repetir={abrirRecurso,oracionesDictado,compararDictado,S,db}; """+guion[i:])
page.route('**/app.js',prueba)
page.add_init_script(script="""window.mensajeLeido='';window.Kantu={ritmo:n=>window.ritmo=n,read:t=>{mensajeLeido=t;window.onVoice(true)},stop:()=>window.onVoice(false),night:()=>{},hasPack:()=>false};""")
try:
 openpage(360,812)
 resultados=page.evaluate("""()=>{
 const q=repetir;
 let cantidad=0,maximo=0,con=0,fuera=0,problemas=[];
 for(let d of KD.school.filter(v=>v.subject!=='Inglés')){
  if(!d.audioText)continue;
  const oraciones=q.oracionesDictado(d.audioText);
  if(oraciones.length)con++;else fuera++;
  for(let modelo of oraciones){
   cantidad++;
   maximo=Math.max(modelo.length,maximo);
   if(!q.compararDictado(modelo,modelo.toLowerCase()).igual||!q.compararDictado(modelo,modelo).igual)problemas.push([modelo,'correcta']);
   if(q.compararDictado(modelo,'otra '+modelo).igual)problemas.push([modelo,'agregada']);
  }
 }
 const tipos=q.compararDictado('El camión llegó temprano al colegio.','camion llego temprano de al coleo').cambios.map(c=>c.tipo);
 return {cantidad,maximo,con,fuera,problemas,tipos};
 }""")
 assert resultados['tipos']==['falta','tilde','tilde','ok','sobra','ok','cambia'],resultados
 assert not resultados['problemas'] and resultados['cantidad']>100,resultados
 page.evaluate("repetir.abrirRecurso('g03coo01')")
 click('.oral-box .dictar')
 screenshot('escuchar')
 button('Pausada')
 button('Escuchar audio')
 assert page.evaluate('ritmo')==75
 correcto=page.evaluate('mensajeLeido')
 assert correcto and correcto not in page.locator('#main').inner_text()
 button('Detener')
 button('Practicar con la vista')
 assert page.locator('.oir-linea').inner_text()==correcto
 button('Ocultar frase y escribir')
 page.fill('#entrada-dictado',' '.join(correcto.split()[1:]))
 button('Comparar mi dictado')
 assert 'Faltó' in page.locator('.oir-cotejo').inner_text()
 screenshot('escuchar-correccion')
 button('Volver a intentarlo')
 page.fill('#entrada-dictado',correcto.lower())
 button('Comparar mi dictado')
 assert 'Coinciden todas las palabras' in page.locator('.oir-cotejo').inner_text()
 for ancho in (320,380,425,720):
  page.set_viewport_size({'width':ancho,'height':840})
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 assert not page.evaluate("Object.values(localStorage).some(t=>t.includes(mensajeLeido))")
 page.reload();page.wait_for_selector('#nav button')
 assert page.evaluate("repetir.S.dictados.g03coo01")==[0] and page.evaluate('repetir.S.ritmoLectura')==75
 assert not errores,errores
 print(resultados)
finally:browser.close();p.stop()
