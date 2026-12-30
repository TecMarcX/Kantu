"""Revisión de la meta semanal en móviles y tabletas."""
from screens import *
fallos=[]
page.set_default_timeout(4600)
page.on('pageerror',lambda e:fallos.append(str(e)))
page.on('response',lambda r:fallos.append(str(r.url))if r.status>=400 else None)
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    pos=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:pos]+"""
    window.ensayo={S,mostrar,irAInicio,semanaDelGrado,temasParaLaSemana,temasDelCurso,clasesDelGrado,preguntas,registrarRespuesta,actualizarVista,guardarProgreso};
    """+codigo[pos:])
page.route('**/app.js',exponer)
def ancho():
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),page.viewport_size
def avance():
    return page.evaluate('ensayo.semanaDelGrado(6).hechos')
def abrir():
    page.get_by_role('button',name='Mi meta semanal').first.click()
try:
    openpage()
    pruebas=page.evaluate("""()=>{
      const errores=[];
      for(let g=1;g<=6;g++){
        for(let t of ensayo.clasesDelGrado(g)){
           let temas=ensayo.temasDelCurso('C',g,t);
           for(const cantidad of [3,5,7]){
             const r=ensayo.temasParaLaSemana(g,t,cantidad);
             if(r.length!==Math.min(cantidad,temas.length)||r.length!==new Set(r).size||!r.every(id=>temas.some(f=>f.id===id)))errores.push([g,t,cantidad]);
           }
        }
      }
      ensayo.S.grade=6;
      const fila=ensayo.temasDelCurso('C',6,'Matemática')[10];
      for(let id of fila.testIds){
         let p=ensayo.preguntas.get(id);
         ensayo.registrarRespuesta(p,p.type==='choice'?p.correct:p.answers[0],true);
      }
      ensayo.irAInicio('progress');
      return errores;
    }""")
    assert not pruebas,pruebas
    abrir()
    assert 'Inglés' not in page.locator('#semana-curso').inner_text()
    assert page.evaluate("""document.querySelector('.temas-semana li').textContent===ensayo.temasDelCurso('C',6,'Matemática')[10].title""")
    button('5 temas')
    screenshot('semana-inicio')
    button('Empezar mi meta')
    assert avance()==0
    assert page.locator('.tema-semana').count()==5
    assert page.evaluate('ensayo.semanaDelGrado(6).filas.map(f=>f.dia)')==[0,1,3,4,6]
    page.evaluate("""()=>{
      const {registrarRespuesta,preguntas,semanaDelGrado}=ensayo, x=semanaDelGrado(6);
      for(let i=0;i<2;i++)for(let id of x.filas[i].t.testIds){
        let q=preguntas.get(id);
        registrarRespuesta(q,q.type==='choice'?q.correct:q.answers[0],i===1);
      }
      ensayo.guardarProgreso();ensayo.actualizarVista();
    }""")
    assert avance()==1
    assert page.locator('.termine').count()==1
    screenshot('semana-agenda')
    for tamano in [320,410,847]:
        page.set_viewport_size({'width':tamano,'height':745})
        ancho()
    button('Cambiar mi meta')
    page.select_option('#semana-curso','Comunicación')
    button('Usar esta meta')
    button('Cancelar')
    assert page.evaluate('ensayo.semanaDelGrado(6).meta.materia')=='Matemática'
    button('Mantener la meta actual')
    page.locator('.tema-semana').nth(1).get_by_role('button',name='Practicar').click()
    assert page.locator('.question-text').count()==1
    page.reload()
    page.wait_for_selector('#nav button')
    page.evaluate("ensayo.irAInicio('progress')")
    abrir()
    assert avance()==1
    page.select_option('#semana-grado','5')
    assert page.locator('#semana-curso').count()==1
    page.select_option('#semana-grado','6')
    assert avance()==1
    page.evaluate("""()=>{ensayo.S.metas[6].inicio-=8*86400000;ensayo.actualizarVista()}""")
    assert 'Terminó la semana' in page.locator('#main').inner_text()
    assert not fallos,fallos[:4]
    print('Meta semanal por grado, prioridad de repaso, intentos con pista, persistencia, fechas y navegación correctos.')
finally:
    browser.close();p.stop()
