"""Recorre las lecturas de Admisión con realce de evidencia, práctica y revisión."""
from screens import *
fallos=[]
page.set_default_timeout(4000)
page.on('pageerror',lambda e:fallos.append(str(e)))
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    i=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:i]+'''
    window.comprensionQA={mostrar,S,preguntas,gruposTextosAdmision,indicacionesTutor};
    '''+codigo[i:])
page.route('**/app.js',exponer)
try:
    openpage(390,844)
    button('Admisión')
    button('Práctica')
    page.locator('button').filter(has_text='Comprensión de lectura').first.click()
    total=page.locator('.fila-texto').count()
    assert total>=2,total
    screenshot('adm-lectores')
    click('.fila-texto')
    click('[data-parrafo="1"]')
    assert page.locator('[data-parrafo="1"]').get_attribute('aria-pressed')=='true'
    screenshot('adm-parrafos')
    click('.tiempo-lectura')
    assert page.locator('#remaining').count()==1
    for i in range(5):
        assert page.locator('[data-parrafo="1"]').get_attribute('aria-pressed')=='true'
        assert page.locator('.base-lectora[open]').count()==(1 if i==0 else 0)
        if i==0:click('.base-lectora summary')
        if i==1:
            click('.base-lectora summary')
            assert page.locator('[data-parrafo="1"]').is_visible()
            click('.base-lectora summary')
            screenshot('adm-lectora-prueba')
        clave=page.evaluate("()=>{let {preguntas,S}=comprensionQA;return preguntas.get(S.current.ids[S.current.at]).correct}")
        page.locator('.answers button').nth((clave+int(i==2))%5).click()
        assert not page.locator('#feedback').count()
        assert not page.locator('.base-lectora[open]').count()
        click('form button[type=submit]')
    button('Entregar y corregir')
    assert page.evaluate('comprensionQA.S.attempts[0].pct')==80
    page.evaluate("comprensionQA.mostrar('review',{zone:'A',run:comprensionQA.S.attempts[0]})")
    page.locator('.review[open] .base-lectora>summary').first.click()
    assert page.locator('.review[open] .base-lectora[open]').count()==1
    click('.review[open] [data-parrafo="1"]')
    assert page.locator('[data-parrafo="1"][aria-pressed="false"]').count()==5
    page.set_viewport_size({'width':320,'height':704})
    pruebas=page.evaluate("""()=>{
     const {mostrar,gruposTextosAdmision,indicacionesTutor}=comprensionQA;
     let grupos=gruposTextosAdmision(),errores=[],cantidad=0;
     for(const grupo of grupos){
      const texto=grupo[0].textoBase.join(' ');
      if(grupo.length!==5||new Set(grupo.map(x=>x.habilidad)).size<4)errores.push(grupo[0].topic);
      for(const q of grupo){
       cantidad++;
       if(!q.habilidad||texto!==q.textoBase.join(' ')||!indicacionesTutor(q).includes(q.textoBase[1]))errores.push(q.id);
       mostrar('question',{zone:'A',id:q.id},true);
       if(document.documentElement.scrollWidth>innerWidth+2)errores.push([q.id,'ancho']);
       if(document.querySelectorAll('.parrafo-base').length!==q.textoBase.length)errores.push([q.id,'párrafos']);
      }
     }
     return {textos:grupos.length,cantidad,errores};
    }""")
    assert pruebas['textos']==total and not pruebas['errores'],pruebas
    print(pruebas)
    assert not fallos,fallos
finally:
    browser.close()
    p.stop()
