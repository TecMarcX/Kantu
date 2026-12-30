"""Verifica qué idiomas aparecen en el inicio, la práctica y la biblioteca."""
from screens import *
fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
def incorporar(ruta):
 guion=(BASE/'app.js').read_text()
 i=guion.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=guion[:i]+"""
 window.verificarIdioma={clasesDelGrado,poolFor:seleccionarPreguntas,diagnosis:diagnostico,recallHistory:historialRepaso,reviewPool:preguntasRepaso,questions:preguntas,S,openCourse:abrirCurso,show:mostrar,refresh:actualizarVista,persist:guardarProgreso};
 """+guion[i:])
page.route('**/app.js',incorporar)
try:
 openpage()
 assert page.locator("html").get_attribute('lang')=='es-PE'
 click('.electives summary')
 screenshot('idiomas-es')
 button('Añadir Inglés a este grado')
 assert page.locator('.course-tile[data-course="Inglés"]').count()==1
 page.reload()
 page.wait_for_selector('button[data-course="Inglés"]')
 resultados=page.evaluate("""()=>{
  const x=verificarIdioma;
  const grados=[...new Set(KD.school.map(d=>d.grade))];
  const errores=[];
  for(const grado of grados){
   let cursos=x.clasesDelGrado(grado);
   if(cursos.includes('Inglés')!==(grado>6||grado===1))errores.push(['alta',grado]);
   if(cursos.includes('Castellano como segunda lengua'))errores.push(['apoyo',grado]);
   x.S.englishGrades=[grado];
   const mixtas=x.poolFor({zone:'C',grade:grado});
   const ingles=x.poolFor({zone:'C',grade:grado,subject:'Inglés'});
   if(!mixtas.length||mixtas.some(q=>q.subject==='Inglés'))errores.push(['mixtas',grado]);
   if(!ingles.length||ingles.some(q=>q.subject!=='Inglés'))errores.push(['ingles',grado]);
   const pregunta=ingles[0];
   x.S.logs[pregunta.id]={tried:1,ok:0,last:false,when:Date.now()};
   if(x.recallHistory('C',grado).some(d=>d.id===pregunta.id)||x.reviewPool('C',grado).includes(pregunta.id))errores.push(['repaso general',grado]);
   if(!x.recallHistory('C',grado,'Inglés').some(d=>d.id===pregunta.id))errores.push(['repaso elegido',grado]);
  }
  for (const ficha of KD.printed)if((ficha.editions||[]).some(e=>e.lang!=='Castellano'))errores.push(ficha.id);
  for (const obra of KD.shelf)if(/glosario multilingüe|historietas bilingües|en quechua|en shipibo/i.test(obra.title))errores.push(obra.id);
  return {grados,errores}
 }""")
 assert not resultados['errores'] and not fallos,(resultados,fallos)
 print('Solo preguntas en castellano para prácticas mixtas. Inglés por selección expresa.',resultados)
finally:
 browser.close();p.stop()
