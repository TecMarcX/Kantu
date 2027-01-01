"""Comprueba los pasajes de la biblioteca, la corrección y la conservación del marcador."""
from screens import *
errores=[]
page.on('pageerror',lambda r:errores.append(str(r)))
page.set_default_timeout(4000)
def control(r):
    fuente=(BASE/'app.js').read_text()
    i=fuente.rindex('})();')
    r.fulfill(content_type='application/javascript',body=fuente[:i]+"""
    window.validarObra={D,mostrar,iniciarPrueba,db,preguntas,obrasConPreguntas,irAParte,S,volver,registrarRespuesta,avanceEnObra,vista:()=>vistaActual};
    """+fuente[i:])
page.route('**/app.js',control)
try:
    openpage(390,844)
    page.evaluate("validarObra.mostrar('bank',{subject:'Literatura',zone:'A'})")
    click('.acceso-obras')
    screenshot('literatura-admision')
    page.locator('.search-input').fill('Paco Yunque')
    assert page.locator('.obra-y-prueba').count()==1
    click('.leer-obra')
    assert page.locator('.mini-libro h1').inner_text()=='Paco Yunque'
    button('Siguiente')
    click('.practica-de-obra')
    assert page.evaluate('validarObra.S.current.ids.length')==3
    page.locator('.alt').nth(page.evaluate('validarObra.preguntas.get(validarObra.S.current.ids[0]).correct')).click()
    button('Comprobar')
    assert page.locator('#feedback .right').count()
    click('.pasaje-de-obra')
    assert 'Parte 1 de' in page.locator('.mini-libro').inner_text()
    button('Siguiente')
    button('Siguiente')
    assert 'Parte 3 de' in page.locator('.mini-libro').inner_text()
    assert page.evaluate("validarObra.S.reading.lecpaco===1")
    click('.consulta-de-obra button')
    assert page.locator('#feedback .right').count()
    page.evaluate("validarObra.S.current=null")
    page.set_viewport_size({'width':320,'height':745})
    informe=page.evaluate("""()=>{
     const {mostrar,db,obrasConPreguntas,S,preguntas,registrarRespuesta,avanceEnObra,volver,vista}=validarObra;
     let pruebas=0,errores=[];
     const obras=obrasConPreguntas(),ancho=()=>document.documentElement.scrollWidth>innerWidth+2;
     for(let d of obras){
      if(d.pruebaLiteraria.length!==3||new Set(d.pruebaLiteraria).size!==3)errores.push([d.id,'cantidad']);
      for(let id of d.pruebaLiteraria){
       const q=preguntas.get(id);
       if(q.readingId!==d.id||q.parteObra<1||q.parteObra>d.partesLibro)errores.push([id,'parte']);
       mostrar('question',{zone:'A',id},true);
       if(document.querySelector('.pasaje-de-obra'))errores.push([id,'pista prematura']);
       mostrar('question',{zone:'A',id,pick:q.correct},true);
       if(ancho())errores.push([id,'ancho']);
       const enlace=document.querySelector('.pasaje-de-obra');
       if(!enlace){errores.push([id,'enlace']);continue}
       const pos=S.reading[d.id]??0;
       enlace.click();
       if(vista().id!==d.id||vista().lecturaGuiada!==q.parteObra-1||!document.querySelector('.book-reading .evidencia-literaria')||ancho())errores.push([id,'visor']);
       if((S.reading[d.id]??0)!==pos)errores.push([id,'marcador']);
       volver();
       registrarRespuesta(q,q.correct,false);
       pruebas++;
      }
      if(avanceEnObra(d).estado!=='logrado')errores.push([d.id,'avance']);
      const q=preguntas.get(d.pruebaLiteraria[1]);
      registrarRespuesta(q,q.correct,true);
      if(avanceEnObra(d).estado!=='refuerzo')errores.push([d.id,'ayuda']);
     }
     return {obras:obras.length,coleccion:validarObra.D.readings.length,pruebas,errores};
    }""")
    print(informe)
    assert informe['obras']==informe['coleccion']>=101,informe
    assert informe['pruebas']==3*informe['obras'] and not informe['errores'],informe
    for ancho in (320,360,720,920):
        page.set_viewport_size({'width':ancho,'height':812})
        page.evaluate("validarObra.mostrar('literatura',{zone:'A',take:120,estado:'refuerzo'},true)")
        assert page.locator('.obra-y-prueba').count()==informe['obras']
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    page.set_viewport_size({'width':390,'height':844})
    page.evaluate("""()=>validarObra.mostrar('question',{zone:'A',id:'a_lecpaco_3',reveal:true})""")
    page.locator('.pasaje-de-obra').evaluate("e=>e.scrollIntoView({block:'end'})")
    screenshot('solucion-paco')
    click('.pasaje-de-obra')
    screenshot('consulta-paco')
    assert not errores,errores
finally:
    browser.close()
    p.stop()
