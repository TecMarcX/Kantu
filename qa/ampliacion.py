"""Comprueba texto ampliado en teléfonos, en los tres niveles de Kantu."""
from screens import *
import json
fallos=[]
page.on('pageerror',lambda error:fallos.append(str(error)))
def preparar(ruta):
    js=(BASE/'app.js').read_text()
    fin=js.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=js[:fin]+"""
    window.probarAumento=(tam)=>{
      const casos=[],cortes=[];
      S.size=tam;
      const probar=(caso,vista,detalle={})=>{
        mostrar(vista,detalle,true);
        casos.push(caso);
        const doc=document.documentElement;
        if(Math.abs(parseFloat(getComputedStyle(doc).fontSize)-16*tam)>.05)throw new Error("No se aplicó el tamaño solicitado");
        if(doc.scrollWidth>innerWidth+2)cortes.push([caso,'página',doc.scrollWidth,innerWidth]);
        const elementos=document.querySelectorAll('button,h1,h2,h3,strong,summary,p,.alt,.question-text,.list-row b,.nav-item span,.course-tile b,.preview-card b,.topic-row b,.list-row small');
        for(const el of elementos){
          if(!el.clientWidth||!el.clientHeight||!el.textContent.trim())continue;
          const estilo=getComputedStyle(el);
          if(el.closest('.question-preview,.sr-only,.visually-hidden')||estilo.visibility==='hidden')continue;
          const dx=el.scrollWidth-el.clientWidth,dy=el.scrollHeight-el.clientHeight;
          if(dx<=3&&dy<=3)continue;
          if(estilo.textOverflow==='ellipsis'&&el.closest('.top,.bar')&&!el.matches('button'))continue;
          if(dx>3||dy>3&&['hidden','clip'].includes(estilo.overflowY)){
            cortes.push([caso,el.tagName+'.'+el.className,dx,dy,el.textContent.trim().slice(0,57)]);
          }
        }
      };
      for(const zona of ['C','A','U']){
        S.zone=zona;
        for(const pagina of ['home','practice','library','progress'])probar(zona+'-'+pagina,pagina);
        const ejemplo=[...db.values()].find(d=>d.zone===zona&&['school','college','bank'].includes(d.kind));
        if(ejemplo)probar('ejemplo-'+zona,zona==='A'?'question':'lesson',{id:ejemplo.id,zone:zona});
      }
      S.zone='C';S.grade=8;
      probar('Secundaria','home');
      const asignatura='Ciencia y Tecnología';
      probar('curso','course',{zone:'C',grade:8,subject:asignatura});
      probar('contraste','lesson',{id:'g08ctt29',zone:'C'});
      probar('Feria','puesto',{zone:'C',grade:8});
      for(const p of ['settings','schools','majors','videos','readings','books','printed','about','becas','shelf'])probar(p,p);
      return {casos:casos.length,cortes};
    };
    """+js[fin:])
page.route('**/app.js',preparar)
try:
    pruebas=0
    for ancho,tam in [(320,1.27),(360,1.13),(390,1.27),(412,1.27),(768,1.27)]:
        openpage(ancho,800)
        assert page.evaluate("window.innerWidth")==ancho
        r=page.evaluate('tam=>probarAumento(tam)',tam)
        pruebas+=r['casos']
        fallos.extend([ancho,tam,*c]for c in r['cortes'])
    if fallos:
        (TMP/'recortes.json').write_text(json.dumps(fallos,ensure_ascii=False,indent=1))
    print(pruebas,'pantallas con texto ampliado,',len(fallos),'incidencias')
    assert not fallos,fallos[:6]
finally:
    browser.close()
    p.stop()
