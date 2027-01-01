"""Filtros, navegación y material de consulta de las videoclases."""
from screens import *
import json
fallos=[]
page.on('pageerror',lambda err:fallos.append(str(err)))
def instrumentar(ruta):
    js=(BASE/'app.js').read_text()
    i=js.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=js[:i]+'window.videosQA={D,mostrar,abrirRecurso,grupoDeVideo,nivelDeVideo,db,volver,S,puntajeAfinidad};'+js[i:])
page.route('**/app.js',instrumentar)
try:
    openpage(390,844)
    pruebas=page.evaluate("""()=>{
      const {D,mostrar,grupoDeVideo,nivelDeVideo}=videosQA;
      let pruebas=0,fallos=[];
      const niveles=[...new Set(D.videos.map(grupoDeVideo))];
      for(const nivel of niveles){
        const grupo=D.videos.filter(d=>grupoDeVideo(d)===nivel);
        for(const materia of ['',...new Set(grupo.flatMap(x=>x.subjects||[]))]){
          mostrar('videos',{gradoVideo:nivel,cursoVideo:materia},true);
          const esperados=grupo.filter(d=>!materia||d.subjects.includes(materia));
          const presentes=[...document.querySelectorAll('.preview-card b')].map(d=>d.textContent);
          if(presentes.length<Math.min(24,esperados.length)||presentes.some(t=>!esperados.some(d=>d.title===t)))fallos.push([nivel,materia,presentes.slice(0,2)]);
          if(materia&&[...document.querySelectorAll('.preview-card small')].some(el=>!el.textContent.includes(materia)))fallos.push([nivel,materia,'rótulo']);
          if(document.documentElement.scrollWidth>innerWidth+2)fallos.push([nivel,materia,'desborde']);
          pruebas++;
        }
      }
      mostrar('videos',{gradoVideo:'',cursoVideo:''},true);
      const elegido=niveles.find(g=>g==='g7')||niveles[0];
      return {pruebas,fallos,niveles,elegido,total:D.videos.length};
    }""")
    assert not pruebas['fallos'],pruebas['fallos'][:3]
    page.select_option('#grado-video',pruebas['elegido'])
    page.locator('#curso-video').select_option(label='Matemática')
    primero=page.locator('.preview-card b').first.inner_text()
    page.locator('.search-input').fill(primero)
    assert page.locator('.preview-card b').first.inner_text()==primero
    click('.clear-search')
    screenshot('videoclases')
    click('.preview-card')
    page.wait_for_selector('video')
    assert page.locator('h1.title').first.inner_text()==primero
    page.evaluate('videosQA.volver()')
    assert page.locator('#grado-video').input_value()==pruebas['elegido']
    assert page.locator('#curso-video').input_value()
    for ancho in (320,360,540,810):
        page.set_viewport_size({'width':ancho,'height':790})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),ancho
    repaso=page.evaluate("""()=>{
        const {D,db,mostrar,S,puntajeAfinidad}=videosQA;
        let practicas=0,vinculos=0,errores=[];
        for(const d of D.videos){
            mostrar('video',{id:d.id,zone:d.zone},true);
            const seccion=document.querySelector('.ejercicios-video');
            if(!d.lessons?.length||!seccion){errores.push([d.id,'faltan temas']);continue;}
            for(const clave of d.lessons){
                let t=db.get(clave);
                if(!t||!seccion.textContent.includes(t.title||t.topic)||puntajeAfinidad(t,d)<900)errores.push([d.id,clave]);
                vinculos++;
            }
            if(d.zone==='A')continue;
            S.current=null;
            document.querySelector('[data-practica-video]').click();
            if(!document.querySelector('.question-text')||S.current?.lesson!==d.lessons[0]||S.current?.ids.length<3)errores.push([d.id,'práctica']);
            S.current=null;
            practicas++;
        }
        return {errores,practicas,vinculos};
    }""")
    assert not repaso['errores'],repaso['errores'][:5]
    print(repaso)
    assert not fallos,fallos[:5]
    print(pruebas)
finally:
    browser.close()
    p.stop()
