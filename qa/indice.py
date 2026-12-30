"""Comprueba el acceso a las preguntas por ID sin abrir fichas al iniciar."""
from screens import *

errores=[]
pedidos=[]
page.on('pageerror',lambda exc:errores.append(str(exc)))
page.on('request',lambda solicitud:pedidos.append(solicitud.url))
def exponer(ruta):
    contenido=(BASE/'app.js').read_text()
    pos=contenido.rfind('})();')
    assert pos>0
    ruta.fulfill(content_type='application/javascript',body=contenido[:pos]+"""
        window.verificar={db,preguntas,lecciones,preguntasPreparadas,D,cacheDetalles};
    """+contenido[pos:])
page.route('**/app.js',exponer)
try:
    openpage(360,720)
    resultado=page.evaluate("""()=>{
      const {preguntas,lecciones,preguntasPreparadas,D,cacheDetalles}=verificar;
      const preparados=preguntasPreparadas.size,ejercicio=lecciones[0].id;
      const invalido=[null,undefined,{},'','_',ejercicio,ejercicio+'_',ejercicio+'_0a',
        ejercicio+'_00',ejercicio+'_0.0',ejercicio+'_-1',ejercicio+'_+0',ejercicio+'_500000'];
      if(invalido.some(id=>preguntas.has(id)))throw Error('Se admitió un ID de pregunta inválido');
      const unicos=new Set();
      for(const d of lecciones){
        if(d.testIds.length!==d._tests.length)throw Error(d.id);
        for(const [n,id] of d.testIds.entries()){
           if(id!==d.id+'_'+n||unicos.has(id))throw Error('ID repetido o alterado '+id);
           const t=preguntas.get(id);
           if(!t||t.id!==id||t.owner!==d||t.type!==d._tests[n]||preguntas.get(id)!==t)throw Error('Pregunta sin ficha '+id);
           unicos.add(id);
        }
      }
      if(unicos.size!==preguntasPreparadas.size)throw Error('Tamaño del índice');
      for(const d of D.bank){
        if(preguntas.get(d.id)!==d||unicos.has(d.id))throw Error('Admisión '+d.id);
        unicos.add(d.id);
      }
      for(const p of preguntas.values()){
        if(!unicos.delete(p.id))throw Error('Orden del índice '+p.id);
      }
      return {preparados,temas:lecciones.length,preguntas:preguntasPreparadas.size,
        admision:D.bank.length,sobrantes:unicos.size,leidas:cacheDetalles.size};
    }""")
    assert not errores,errores
    assert not [r for r in pedidos if '/packs/' in r],pedidos[-3:]
    assert resultado['preparados']==resultado['leidas']==resultado['sobrantes']==0,resultado
    print('Índice completo, sin abrir fichas al iniciar',resultado)
finally:
    browser.close()
    p.stop()
