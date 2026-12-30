"""Prueba el acceso al material desde la compilación distribuible (sin red)."""
from screens import *
from collections import Counter
from urllib.parse import urlparse
import json,sys
errors=[]
page.on('pageerror',lambda e: errors.append(str(e)))
page.on('console',lambda e:errors.append(e.text[:130]) if e.type=='error' else None)
page.on('response',lambda r: errors.append(r.url) if r.status>=400 else None)
def testbundle(route):
 js=(BASE/'app.js').read_text()
 route.fulfill(content_type='application/javascript',body=js[:js.rfind('})();')]+"""
 window.qalib={show:mostrar,db,questions:preguntas,pages:paginas,root:irAInicio,S,lessons:lecciones,courseItems:temasDelCurso,openItem:abrirRecurso,openCourse:abrirCurso,beginLesson:practicarLeccion,beginAttempt:iniciarPrueba,sample:elegirMuestra,poolFor:seleccionarPreguntas,textMatch:coincideRespuesta,finishAttempt:terminarPrueba,grade:nombreGrado,openConfig:configurarPrueba,clasesDelGrado};
 """+js[js.rfind('})();'):])
page.route('**/app.js',testbundle)
try:
 openpage(360,760)
 result=page.evaluate("""async () => {
  let q=qalib,total={},bad=[];
  for (const d of q.db.values()){
   if(!['photos','readings','peru','books','majors','schools','guides','videos','exams','printed','experiments','shelf'].includes(d.kind)) continue;
   total[d.kind]=(total[d.kind]||0)+1;
   try{
    q.openItem(d.id);
    if(d.kind==='photos'){
     const item=document.querySelector('img.atlas-photo');await item.decode();
     if(!item.naturalWidth||item.naturalWidth<100)bad.push([d.id,'sin foto']);
    }
    if(!document.querySelector('main')||document.querySelector('main').innerText.length<38)bad.push([d.id,'vacío']);
    if(document.documentElement.scrollWidth>innerWidth+2)bad.push([d.id,'desborde']);
   }catch(e){bad.push([d.id,String(e)])}
  }
  for(const d of KD.college){
   try{
    for(let tab of ['read','solved','sheet'])q.show('lesson',{id:d.id,tab,zone:'U'},true);
    if(!document.querySelector('img.study-img'))bad.push([d.id,'esquema']);
    if(!d.testIds||!d.testIds.length)bad.push([d.id,'práctica']);
   }catch(e){bad.push([d.id,String(e)])}
  }
  total.college=KD.college.length;
  return {total,bad}
 }""")
 print(result['total'],'fallas',result['bad'][:9],errors[:10],flush=True)
 assert not result['bad'] and not errors, (result['bad'][:10],errors[:3])
 for key,ids in [('foto','p013'),('articulo','inv27'),('cuento','lecpaco')]:
  page.evaluate('id=>qalib.openItem(id)',ids)
  screenshot(key)
 page.evaluate('()=>qalib.show("photos")')
 screenshot('atlas')
 page.evaluate('()=>qalib.show("peru")')
 screenshot('estudios')
finally:
 browser.close();p.stop()
