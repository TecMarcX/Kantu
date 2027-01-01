"""Abre los planes de inicio, sus temas y el progreso compartido con los cursos."""
from screens import *
fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    i=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:i]+"""
    window.rutasQA={S,D,abrirRecurso,db,actualizarVista,alternarEstudiado,volver,vista:()=>vistaActual};
    """+codigo[i:])
page.route('**/app.js',exponer)
try:
    openpage(320,850)
    pruebas=page.evaluate("""()=>{
      const {S,D,db,abrirRecurso,alternarEstudiado,volver,vista}=rutasQA;
      S.zone='U';
      let n=0;
      const practicas=new Set();
      for(const carrera of D.majors){
        abrirRecurso(carrera.id);
        const plan=carrera.inicio;
        if(!plan||plan.pasos.length!==3||!plan.aplicacion||practicas.has(plan.aplicacion))throw Error(carrera.name);
        practicas.add(plan.aplicacion);
        if(document.documentElement.scrollWidth>innerWidth+1)throw Error('Ancho '+carrera.name);
        if(plan.material&&(!db.has(plan.material)||plan.pagina>db.get(plan.material).pages))throw Error(plan.material);
        for(const paso of plan.pasos){
          const tema=db.get(paso.tema);
          if(!tema||!carrera.courses.includes(tema.subject))throw Error(paso.tema);
          const btn=document.querySelector('[data-tema-ruta="'+paso.tema+'"]');
          if(!btn||!btn.innerText.includes(paso.consigna))throw Error(paso.consigna);
          btn.click();
          if(vista().id!==paso.tema||!document.body.innerText.includes(tema.title))throw Error('Destino '+paso.tema);
          volver();
          if(vista().id!==carrera.id)throw Error('Retorno '+carrera.id);
          n++;
        }
      }
      abrirRecurso('enfermeria');
      const avanzar=()=>alternarEstudiado(db.get('u090'));
      avanzar();
      if(!document.querySelector('.inicio-carrera .hecho')||!document.querySelector('.inicio-carrera').innerText.includes('1 de 3'))throw Error('Avance');
      avanzar();
      return [practicas.size,n];
    }""")
    assert pruebas[0]>=31 and pruebas[1]==pruebas[0]*3 and not fallos,(pruebas,fallos[:3])
    page.evaluate("rutasQA.abrirRecurso('enfermeria')")
    page.locator('.inicio-carrera').scroll_into_view_if_needed()
    screenshot('plan-enfermeria')
    print('Planes y tareas de inicio',pruebas[0],'enlaces revisados de ida y vuelta',pruebas[1])
finally:
    browser.close()
    p.stop()
