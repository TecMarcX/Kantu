"""Consulta, calificación, uso del atlas y avance local del glosario."""
from screens import *
fallos=[]
page.set_default_timeout(4700)
page.on('pageerror',lambda e:fallos.append(str(e)))
page.on('response',lambda r:fallos.append(r.url) if r.status>=400 else None)
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    pos=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:pos]+"""
    window.prueba={S,D,mostrar,volver,empezarPalabras,palabraAprendida,terminosEscolares,get actual(){return vistaActual}};
    """+codigo[pos:])
page.route('**/app.js',exponer)
def buscar(palabra):
    page.locator('#main input.search-input').fill(palabra)
def ancho():
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),page.viewport_size
def abrir(termino):
    page.locator('[data-termino="'+termino+'"]').click()
try:
    openpage()
    button('Biblioteca')
    page.get_by_role('button',name='Glosario escolar').first.click()
    assert page.locator('.palabra-glosario').count()==24
    assert page.evaluate('prueba.D.glosario.length>=168')
    for tamano in [320,390,740]:
        page.set_viewport_size({'width':tamano,'height':807})
        ancho()
    page.set_viewport_size({'width':390,'height':840})
    page.select_option('#glosario-grado','1')
    page.select_option('#glosario-tema','Matemática')
    assert page.locator('.palabra-glosario').count()==4
    page.select_option('#glosario-grado','6')
    screenshot('glosario')
    buscar('fraccion')
    abrir('fraccion')
    assert 'fracción' in page.locator('.glosario-ejemplo strong').inner_text()
    page.get_by_role('button',name='Completar la oración').first.click()
    page.fill('#palabra-respuesta','fraccion')
    button('Comprobar')
    assert 'tilde' in page.locator('.glosario-feedback').inner_text()
    button('Ver resultado')
    button('Volver a intentar (1)')
    page.fill('#palabra-respuesta','  FRACCIÓN   ')
    page.press('#palabra-respuesta','Enter')
    assert page.locator('.glosario-feedback.bien').count()==1
    button('Ver resultado')
    button('Marcar las mismas palabras')
    button('fracción')
    assert page.evaluate("prueba.palabraAprendida(prueba.terminosEscolares.get('fraccion'))")
    page.reload()
    page.wait_for_selector('#nav button')
    page.evaluate("prueba.mostrar('glosario',{grade:6,zone:'C'})")
    assert page.evaluate("prueba.palabraAprendida(prueba.terminosEscolares.get('fraccion'))")
    buscar('polinizacion')
    abrir('polinizacion')
    page.locator('.glosario-foto img').evaluate('img=>img.decode()')
    screenshot('glosario-foto')
    click('.glosario-foto')
    assert 'Abejorro' in page.locator('.title').first.inner_text()
    page.evaluate('prueba.volver()')
    page.evaluate('prueba.volver()')
    page.select_option('#glosario-tema','Materia y espacio')
    button('Marcar')
    screenshot('glosario-ronda')
    for i in range(8):
        assert page.locator('.glosario-opciones button').count()==4
        palabra=page.evaluate('prueba.actual.lote[prueba.actual.indice].palabra')
        button(palabra)
        assert page.locator('.glosario-feedback.bien').count()==1
        button('Siguiente palabra'if i<7 else 'Ver resultado')
    assert '8 de 8 aciertos' in page.locator('#main').inner_text()
    page.set_viewport_size({'width':320,'height':679})
    detalles=page.evaluate("""()=>{
      const errores=[];
      for(const t of prueba.D.glosario){
        prueba.empezarPalabras([t],'marcar',true);
        const nombres=prueba.actual.opciones;
        if(new Set(nombres).size!==4||!nombres.includes(t.palabra))errores.push(t.clave+' opciones');
        if(document.documentElement.scrollWidth>innerWidth+1)errores.push(t.clave+' ancho');
        prueba.empezarPalabras([t],'escribir',true);
        const entrada=document.querySelector('#palabra-respuesta');
        entrada.value=t.palabra;
        entrada.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}));
        if(!document.querySelector('.glosario-feedback.bien'))errores.push(t.clave+' clave');
        if(document.documentElement.scrollWidth>innerWidth+1)errores.push(t.clave+' ajuste');
      }
      return errores;
    }""")
    assert not detalles,detalles[:6]
    assert not fallos,fallos[:5]
    print('Glosario y sus dos formatos verificados. Tildes, repetición, fuente de la imagen, tres medidas y persistencia correctas.')
finally:
    browser.close();p.stop()
