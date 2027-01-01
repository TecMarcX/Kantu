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
 numeros=page.evaluate("""()=>{
 const eq=(a,b)=>repetir.compararDictado(a,b).igual;
 const fallos=[];
 const casos=[
 ['Valeria ubica la escena en mil ochocientos veintiuno.','Valeria ubica la escena en 1821.'],
 ['Pintó el cuadro en mil novecientos cuatro.','Pintó el cuadro en 1904.'],
 ['Se editó en dos mil veintiséis.','Se editó en 2026.'],
 ['Veintisiete estudiantes llegaron a las diez.','27 estudiantes llegaron a las 10.'],
 ['En el año mil novecientos noventa y nueve.','En el año 1999.'],
 ['Llegaron treinta y una estudiantes.','Llegaron 31 estudiantes.'],
 ['Nos costó veintiún soles en Cusco.','Nos costó 21 soles en Cusco.'],
 ['Seis mil trescientos cinco metros.','6 305 metros.'],
 ['Veintidós mil setecientas cuarenta y dos páginas.','22742 páginas.'],
 ['Recibió cien lápices y ciento diez hojas.','Recibió 100 lápices y 110 hojas.'],
 ['Cero en el centro y menos siete a la izquierda.','0 en el centro y −7 a la izquierda.'],
 ['Doscientas personas.','200 personas.'],
 ['Diciembre de dos mil.','Diciembre de 2000.'],
 ['La escuela de mil estudiantes.','La escuela de 1000 estudiantes.']
 ];
 for(const [a,b]of casos){
   if(!eq(a,b)||!eq(b,a)||repetir.compararDictado(a,b,true).igual)fallos.push([a,b]);
 }
 const distintos=[
 ['mil ochocientos veintiuno','1822'],['dos mil veintiséis','2025'],['trescientos','3000'],
 ['mil novecientos cuatro','19 04'],['ciento','100'],['diez','-10'],['dieciséis','16,5'],
 ['dos mil veintiséis','dos mil veintiseis'],['dos mil dieciocho','20180'],['veinte y uno','21'],
 ['una buena noticia','1 buena noticia'],['un reloj','1 reloj'],['Veintiún soles y tres días','veintiuna soles y 3 días'],
 ['veintidós','2 2'],['mil','100'],['una','uno'],['ciento dos','1002'],['tres','03']
 ];
 for(const [a,b]of distintos)if(eq(a,b)||eq(b,a))fallos.push([a,b]);
 const diferencia=repetir.compararDictado('Fue en mil ochocientos veintiuno en Lima.','Fue en 1822 en Lima.').cambios.filter(t=>t.tipo!=='ok');
 const tilde=repetir.compararDictado('Firmó en dos mil veintiséis.','Firmo en 2026.').cambios.map(t=>t.tipo);
 if(tilde.join(',')!=='tilde,ok,ok')fallos.push(tilde);
 return {fallos,diferencia};
 }""")
 assert not numeros['fallos'],numeros
 assert numeros['diferencia']==[dict(tipo='cambia',original='mil ochocientos veintiuno',respuesta='1822')],numeros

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
