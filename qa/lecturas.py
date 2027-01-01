"""Acceso sin red a los libros, partes, marcadores y lecturas de una clase."""
from screens import *
import sys
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.set_default_timeout(4200)
def inyectar(ruta):
 guion=(BASE/'app.js').read_text()
 corte=guion.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=guion[:corte]+"""
 window.obras={mostrar,abrirRecurso,volver,db,S,D,irAParte,textoDeLectura,tituloDeLectura,vista:()=>vistaActual};
 """+guion[corte:])

page.route('**/app.js',inyectar)
try:
 openpage(360,770)
 button('Biblioteca')
 page.evaluate("obras.mostrar('readings')")
 screenshot('lecturas')
 page.locator('.mas-bibliotecas button').filter(has_text='Bibliotecas y repositorios').click()
 assert page.locator('.rutas-lectura .external').count()>=15
 screenshot('bibliotecas')
 page.locator('.rutas-lectura button.list-row').first.click()
 assert 'Lectura y escritura' in page.locator('.peru-shelf').inner_text()
 page.evaluate('obras.volver()')
 page.evaluate('obras.volver()')
 assert page.locator('.fila-libro').count()>=20
 page.locator('.search-input').fill('Paco Yunque')
 page.locator('.fila-libro').filter(has_text='Paco Yunque').first.click()
 assert page.get_by_text('Cuando Paco Yunque y su madre',exact=False).count()>=1
 screenshot('paco-nuevo')
 button('Siguiente')
 assert page.evaluate('obras.S.reading.lecpaco')==1
 page.reload()
 page.wait_for_selector('#nav button')
 page.evaluate("obras.abrirRecurso('lecpaco')")
 assert 'Parte 2 de ' in page.locator('.mini-libro').inner_text()
 page.evaluate("obras.abrirRecurso('lecaves')")
 button('Índice')
 page.locator('.search-input').fill('XXXII')
 page.locator('.indice-obra button').first.click()
 assert 'XXXII' in page.locator('.rotulo-capitulo').inner_text()
 page.evaluate("obras.irAParte(obras.db.get('lecaves'),obras.db.get('lecaves').partesLibro-1)")
 assert 'tiernas aves sin nido' in page.locator('.book-reading').inner_text()
 button('Marcar como leído')
 assert page.evaluate('!!obras.S.librosLeidos.lecaves')
 page.evaluate("obras.abrirRecurso('lectrilce')")
 button('Índice')
 screenshot('indice-trilce')
 page.locator('#ir-parte').fill('77')
 page.locator('.ir-parte button').click()
 assert 'LXXVII' in page.locator('.rotulo-capitulo').inner_text()
 page.evaluate("obras.abrirRecurso('leclampara')")
 screenshot('lampara')
 info=page.evaluate(r"""() => {
  const {db,D,mostrar,irAParte,textoDeLectura,abrirRecurso,volver}=obras;
  let n=0,enlaces=0,mal=[];
  for(let d of D.readings){
   if(!d.pdf||d.paginasLibro<3||!d.toc?.length||d.toc.at(-1)[2]!==d.paginasLibro)mal.push([d.id,'PDF']);
   if(!d.guide||!d.challenge||!d.credits||!d.url)mal.push([d.id,'créditos']);
   if(!d.indiceLibro.length||d.indiceLibro.some(([i])=>i>=d.partesLibro))mal.push([d.id,'índice']);
   let total=0;
   for(let i=0;i<d.partesLibro;i++){
    let t=textoDeLectura(d,i);
    if(!t?.trim())mal.push([d.id,i,'vacío']);
    total+=t.trim().split(/\s+/).length;n++;
   }
   if(Math.abs(total-d.palabras)>Math.max(d.partesLibro,15))mal.push([d.id,'extensión',total,d.palabras]);
   for(let parte of new Set([0,Math.floor(d.partesLibro/2),d.partesLibro-1])){
    obras.S.reading[d.id]=parte;
    mostrar('reading',{id:d.id,zone:'C'},true);
    if(!document.querySelector('.edicion-pdf .pdf-actions'))mal.push([d.id,'sin acceso al PDF']);
    if(!document.querySelector('.book-reading p')||document.documentElement.scrollWidth>innerWidth+2)mal.push([d.id,parte,'presentación']);
   }
  }
  for(const d of [...D.school.filter(x=>x.grade>=7&&x.grade<=11),...D.college]){
   if(!d.readingId)continue;
   abrirRecurso(d.id);
   const enlace=[...document.querySelectorAll('.related button')].find(b=>b.innerText.includes(db.get(d.readingId).title));
   if(!enlace){mal.push([d.id,d.readingId,'sin enlace']);continue;}
   enlace.click();
   if(obras.vista().id!==d.readingId)mal.push([d.id,'no abrió']);
   volver();
   if(obras.vista().id!==d.id)mal.push([d.id,'no volvió']);enlaces++;
   for(const [k,parte]of Object.entries(d.partesLectura||{})){
    const desde=obras.S.reading[k];
    const boton=[...document.querySelectorAll('.obra-asociada')].find(b=>b.querySelector('b').innerText===db.get(k).title);
    if(!boton){mal.push([d.id,k,'sin acceso guiado']);continue}
    boton.click();
    if(obras.vista().id!==k||obras.vista().lecturaGuiada!==parte-1||desde!==obras.S.reading[k])mal.push([d.id,k,'parte incorrecta']);
    volver();
   }
  }
  return {obras:D.readings.length,n,enlaces,mal}
 }""")
 print(info['obras'],'lecturas',info['n'],'partes',info['enlaces'],'vínculos',len(info['mal']),'incidencias',info['mal'][:4],errores[:4])
 assert not info['mal'] and not errores
 if any('g07co' in d for d in [f.name for f in (ROOT/'content/peru/series').glob('*.json')]):assert info['enlaces']>=5
finally:
 browser.close();p.stop()
