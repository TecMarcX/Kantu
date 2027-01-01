"""Enlaces de la revisión de Admisión a las clases y retorno a la práctica."""
from screens import *
fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
page.set_default_timeout(5000)
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    fin=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:fin]+"""
     window.enlaceQA={S,db,D,preguntas,volver,temasParaRepasar,practicaRelacionada,abrirRecurso,iniciarPrueba,get vista(){return vistaActual}};
    """+codigo[fin:])
page.route('**/app.js',exponer)
def ancho():
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
try:
    openpage(320,758)
    detalle=page.evaluate("""()=>{
      const {D,db,preguntas,temasParaRepasar,practicaRelacionada}=enlaceQA;
      let vinculadas=0,relaciones=0;
      const temas=new Set(),errores=[];
      for(const {id} of D.bank){
        const q=preguntas.get(id);
        if(!q.repasar)continue;
        vinculadas++;
        if(temasParaRepasar(q).split('tema-admision').length-1!==q.repasar.length)errores.push(id);
        for(const referencia of q.repasar){
          const ficha=db.get(referencia);
          temas.add(referencia);relaciones++;
          if(!ficha?.retosAdmision?.includes(id))errores.push([id,referencia]);
          if((ficha.zone==='C'&&ficha.grade<=6)===!!practicaRelacionada(ficha))errores.push(['grado',id]);
        }
      }
      return {errores,vinculadas,relaciones,temas:temas.size};
    }""")
    assert not detalle['errores'] and detalle['vinculadas']>=30,detalle
    page.evaluate("enlaceQA.abrirRecurso('g07hsa18')")
    click('.retos-admision')
    assert page.evaluate("enlaceQA.S.current.zone")=='A'
    assert page.locator('.tema-admision').count()==0
    page.locator('.alt').first.click()
    button('Comprobar')
    ancho()
    assert page.locator('.tema-admision').count()>=1
    screenshot('admision-retomar')
    click('.tema-admision')
    assert page.evaluate('enlaceQA.vista.id')=='g07hsa18'
    assert page.locator('.retos-admision').count()==0
    page.evaluate('enlaceQA.volver()')
    assert page.locator('.tema-admision').count()>=1
    page.evaluate("enlaceQA.S.current=null;enlaceQA.abrirRecurso('u231')")
    assert page.locator('.retos-admision').count()==1
    click('.retos-admision')
    assert page.locator('.tema-admision').count()==0
    page.evaluate("enlaceQA.S.current=null;enlaceQA.abrirRecurso(enlaceQA.db.get('u231').retosAdmision[0],{reveal:true})")
    assert page.locator('.tema-admision').count()==2
    assert not fallos,fallos
    print('Repaso desde Admisión',detalle)
finally:
    browser.close()
    p.stop()
