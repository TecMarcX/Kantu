"""Pruebas de progreso por grado, aciertos con ayuda, corrección y PDF."""
from screens import *
import pymupdf
import base64,re

errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.on('response',lambda r:errores.append(str(r.url)) if r.status>=400 else None)
page.set_default_timeout(5500)
def exponer(ruta):
    texto=(BASE/'app.js').read_text()
    i=texto.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=texto[:i]+"""
    window.ensayo={S,irAInicio,mostrar,resumenDelGrado,crearPdfInforme,temasDelCurso,preguntas,registrarRespuesta,
    guardarProgreso,actualizarVista,indiceDia,guardarInforme};
    """+texto[i:])
page.route('**/app.js',exponer)

def revisar_pdf(datos,etiqueta):
    assert datos.startswith(b'%PDF-1.4') and len(datos)<80000
    with pymupdf.open(stream=datos,filetype='pdf') as doc:
        assert not doc.is_repaired and len(doc)==1
        pagina=doc[0]
        texto=pagina.get_text()
        assert 'Kantu Perú' in texto and 'Resultados por curso' in texto and 'Qué practicar' in texto
        assert re.search(r'\d{2}/\d{2}/\d{4}',texto),texto[:80]
        for x,y,h,v,*otros in pagina.get_text('words'):
            assert 18<x<580 and 9<y<824 and h<582 and v<830,otros[:1]
        if etiqueta=='muestra':
            assert '6.º de primaria' in texto and 'Matemática' in texto and 'Inglés' in texto
            assert 'Práctica completa sin pistas' in texto
            (TMP/'informe-ejemplo.pdf').write_bytes(datos)
            pagina.get_pixmap().save(str(TMP/'informe-a4.png'))
        if etiqueta=='tope':
            assert all(tema in texto for tema in ['Arte y Cultura','Competencias transversales','Castellano como segunda lengua'])
            pagina.get_pixmap().save(str(TMP/'informe-largo.png'))
        return texto
try:
    openpage(390,820)
    page.evaluate('ensayo.S.grade=6;ensayo.irAInicio("progress")')
    page.get_by_role('button',name='Informe por grado').first.click()
    assert 'Iniciar diagnóstico' in page.locator('#main').inner_text()
    assert page.evaluate('ensayo.resumenDelGrado(6).respondidas')==0
    assert 'Inglés' not in page.locator('#main').inner_text()
    with page.expect_download() as archivo:click('#guardar-informe')
    texto=revisar_pdf(archivo.value.path().read_bytes(),'vacio')
    assert 'Inglés' not in texto
    button('Iniciar diagnóstico')
    assert page.evaluate('ensayo.S.current.ids.every(id=>ensayo.preguntas.get(id).grade===6&&ensayo.preguntas.get(id).subject!=="Inglés")')
    valores=page.evaluate("""()=>{
      const {S,temasDelCurso,preguntas,registrarRespuesta,resumenDelGrado,mostrar,indiceDia}=ensayo;
      S.current=null;S.logs={};S.done=[];S.englishGrades=[6];S.gradosCastellano=[6];
      const buscar=(t,g=6)=>temasDelCurso('C',g,t);
      const probar=(t,n,modo=0,i=0,g=6)=>{
        const q=preguntas.get(buscar(t,g)[i].testIds[n]);
        registrarRespuesta(q,modo===1?'':q.type==='choice'?q.correct:q.answers[0],modo===2);
        return q.id;
      };
      let id=probar('Matemática',0,1);
      probar('Matemática',0);
      probar('Matemática',1,2);
      probar('Matemática',2,1);
      probar('Comunicación',0,1);
      for(let i=0;i<3;i++)probar('Ciencia y Tecnología',i);
      probar('Inglés',0,2);
      let antiguo=probar('Arte y Cultura',0);
      S.logs[antiguo].due=indiceDia()-1;
      probar('Matemática',0,1,0,5);
      S.done=[buscar('Matemática')[0].id,buscar('Matemática',5)[0].id];
      S.notes={prueba:'Esta nota es confidencial'};
      const a=resumenDelGrado(6),b=resumenDelGrado(5);
      ensayo.guardarProgreso();mostrar('informe',{grade:6,zone:'C'});
      return [a.respondidas,a.propias,a.pistas,a.pendientes,a.vistos,a.logros.length,a.sugerencias.length,b.respondidas,b.vistos,S.logs[id].tried];
    }""")
    assert valores==[9,5,2,2,1,1,3,1,1,2],valores
    screenshot('informe-grado')
    with page.expect_download() as archivo:click('#guardar-informe')
    datos=archivo.value.path().read_bytes()
    texto=revisar_pdf(datos,'muestra')
    assert 'confidencial' not in texto
    assert page.evaluate("""()=>{
      const resumen=ensayo.resumenDelGrado(6);
      return resumen.filas.every(f=>f.propias+f.pistas+f.pendientes===f.respondidas);
    }""")
    for ancho in [320,360,768,1040]:
        page.set_viewport_size({'width':ancho,'height':786})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),ancho
    page.set_viewport_size({'width':365,'height':755})
    button('Por reforzar')
    assert page.locator('.fila-informe').count()==4
    button('Sin práctica')
    assert 'Matemática' not in page.locator('.filas-informe').inner_text()
    button('Todos')
    page.locator('.fila-informe').first.scroll_into_view_if_needed()
    screenshot('informe-cursos')
    page.select_option('#grado-informe','5')
    assert '1 pregunta distinta' in page.locator('#main').inner_text()
    assert page.evaluate('ensayo.S.grade')==6
    page.select_option('#grado-informe','6')
    page.locator('.fila-informe').filter(has_text='Matemática').get_by_role('button',name='Repasar (2)').click()
    assert page.locator('#recall-course').input_value()=='Matemática'
    page.evaluate("""()=>{ensayo.mostrar('informe',{grade:6,zone:'C'});window.scrollTo(0,0)}""")
    page.locator('#main .lines button').first.click()
    assert page.locator('.question-text').count()==1
    assert page.evaluate('ensayo.S.current.ids.every(id=>ensayo.preguntas.get(id).grade===6)')
    # Máximo de doce cursos con tres sugerencias, títulos largos y tildes.
    limite=page.evaluate("""()=>{
      let r=ensayo.resumenDelGrado(6);
      while(r.filas.length<12) r.filas.push({...r.filas[0],materia:'Desarrollo Personal, Ciudadanía y Cívica'});
      r.sugerencias.forEach(v=>v.titulo='Un trabajo con muchos caracteres y números, áéíóú. '.repeat(4));
      return btoa(ensayo.crearPdfInforme(r));
    }""")
    revisar_pdf(base64.b64decode(limite),'tope')
    assert not errores,errores[:4]
    print('Informe del grado y PDF A4 verificados. Se preservan el último intento, las pistas, el grado y la privacidad de los apuntes.')
finally:
    browser.close();p.stop()
