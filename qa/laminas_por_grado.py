"""Prueba la selección de láminas desde un grado y sus relaciones entre cursos."""
from screens import *

errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
def instrumentar(ruta):
    guion=(BASE/'app.js').read_text()
    corte=guion.rindex('})();')
    ruta.fulfill(content_type='application/javascript',body=guion[:corte]+"""
      window.LQ={D,abrirCurso,mostrar,volver,laminasDelTema,catalogoDeLaminas,temasDelCurso,db,S};
    """+guion[corte:])
page.route('**/app.js',instrumentar)
try:
    openpage(360,820)
    conjuntos=page.evaluate("""()=>{
      const {D,db,catalogoDeLaminas,laminasDelTema}=LQ;
      const revisados=new Map(),errores=[];
      for(const leccion of D.school){
        const {subject:materia,grade:grado}=leccion;
        const clave=grado+' '+materia;
        const laminas=laminasDelTema(leccion);
        if(!laminas.length)continue;
        if(!revisados.has(clave))revisados.set(clave,{materia,grado,ids:new Set()});
        for(const ficha of laminas)revisados.get(clave).ids.add(ficha.id);
      }
      for(const {materia,grado,ids} of revisados.values()){
        const paraGrado=catalogoDeLaminas(materia,grado);
        if(paraGrado.length!==ids.size||paraGrado.some(l=>!ids.has(l.id)))errores.push([grado,materia,'grado']);
        const todos=new Set(catalogoDeLaminas(materia,0).map(t=>t.id));
        for(const id of ids)if(!todos.has(id))errores.push([id,'curso']);
      }
      return {errores,cursos:revisados.size};
    }""")
    assert not conjuntos['errores'],conjuntos
    nombre='Desarrollo Personal, Ciudadanía y Cívica'
    page.evaluate("""nombre=>{LQ.S.grade=8;LQ.abrirCurso('C',8,nombre)}""",nombre)
    page.locator('.projects summary').first.click()
    page.get_by_role('button',name='Láminas e ilustraciones').first.click()
    assert page.locator('#printed-course').input_value()==nombre
    assert page.locator('#printed-grade').input_value()=='8'
    assert page.get_by_text('Tres materiales en las máscaras de fiesta',exact=True).count()
    for w,h in ((320,678),(390,844),(712,455),(962,718)):
        page.set_viewport_size({'width':w,'height':h})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
        if w==390:screenshot('laminas-por-grado')
    page.locator('.search-input').fill('máscaras')
    page.get_by_text('Tres materiales en las máscaras de fiesta',exact=True).first.click()
    button('Volver')
    assert page.locator('#printed-grade').input_value()=='8'
    assert page.locator('.search-input').input_value()=='máscaras'
    page.locator('.search-input').fill('')
    page.locator('#printed-course').select_option('Ciencia y Tecnología')
    assert page.locator('#printed-grade').input_value()=='0'
    page.locator('#printed-grade').select_option('1')
    assert page.locator('#filter-results .list-row').count()
    page.locator('#printed-course').select_option('')
    assert not page.locator('#printed-grade').count()
    page.locator('#printed-course').select_option('Personal Social')
    page.locator('#printed-grade').select_option('1')
    page.locator('.search-input').fill('Indeci')
    page.get_by_text('La seguridad empieza en casa',exact=True).first.click()
    for cara in ['frente','reverso']:
        assert page.get_by_text('Abrir '+cara,exact=True).count()==1
    button('Volver')
    page.locator('.search-input').fill('Minjus identidad')
    page.get_by_text('Mi nombre es parte de mi identidad',exact=True).first.click()
    assert page.get_by_text('Abrir la ficha · pág. 22',exact=True).count()==1
    assert not page.get_by_text('Abrir reverso',exact=True).count()
    button('Volver')
    page.locator('#printed-course').select_option('Educación Religiosa')
    page.locator('#printed-grade').select_option('9')
    page.locator('.search-input').fill('libertad de conciencia')
    page.get_by_text('Elegir una creencia con libertad',exact=True).first.click()
    assert page.get_by_text('Abrir la ficha · pág. 24',exact=True).count()==1
    assert not page.get_by_text('Abrir reverso',exact=True).count()
    assert not errores,errores
    print('Láminas por grado, cursos con material',conjuntos['cursos'],'y selección verificada en cuatro tamaños')
finally:
    browser.close()
    p.stop()
