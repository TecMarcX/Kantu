"""Apertura rápida y búsqueda sobre índices locales con rotación de caché."""
from screens import *
from collections import Counter
errors=[];events=[]
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:events.append(r.url) or (errors.append(r.url) if r.status>=400 else None))
def expose(route):
 js=(BASE/'app.js').read_text()
 route.fulfill(content_type='application/javascript',body=js[:js.rfind('})();')]+"""
 window.inspect={db,questions:preguntas,root:irAInicio,openItem:abrirRecurso,show:mostrar,searchField:campoBusqueda,cacheDetails:cacheDetalles,S,lessons:lecciones};
 """+js[js.rfind('})();'):])
page.route('**/app.js',expose)
try:
 openpage(360,740)
 assert not any('/packs/p' in e for e in events),events
 start=page.evaluate("""()=>{
 const q=inspect;let now=performance.now();
 q.show('search',{query:'Machu Picchu'});
 let found=document.querySelector('#filter-results').innerText;
 return [performance.now()-now,found.includes('Machu Picchu')];
 }""")
 assert start[1],start
 assert not any('/packs/p' in e for e in events),events
 assert any('/packs/s' in e for e in events),events
 page.evaluate("inspect.show('search',{query:'El proceso de la literatura',filter:'readings'})")
 assert 'Siete ensayos' in page.locator('#filter-results').inner_text()
 assert not any('/packs/p' in e for e in events),events
 frame=page.evaluate("""()=>{
 let q=inspect;let idx=new Set(),num=0,err=[];
 for(let d of q.lessons){
  if(idx.has(d._pack))continue;
  idx.add(d._pack);
  let first=q.questions.get(d.testIds[0]);
  if(!d.artInfo.path ||d.pdfInfo.length!==5||!first.q||!first.sources.length||!first.explanation)err.push(d.id);
  if(first.type==='choice'&&!first.options[first.correct])err.push(first.id);
  if(!d.sections[0].text||!d.steps[0]||!d.prompt)err.push(d.id);
  num++;
 }
 let d=q.lessons[0];q.openItem(d.id);
 return {max:q.cacheDetails.size,packs:num,err,title:d.title};
 }""")
 assert frame['max']==20 and not frame['err'],frame
 assert frame['title'] in page.locator('body').inner_text()
 assert not errors,errors
 print(round((BASE/'data.js').stat().st_size/1000),'KB de inicio. Búsqueda',round(start[0]),'ms. Leídos',frame['packs'],'bloques. Caché máxima',frame['max'])
finally:
 browser.close();p.stop()
