"""Ordenar frases con repeticiones, revisión visual y voz local simulada."""
from screens import *
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.set_default_timeout(4200)
def exponer(ruta):
    texto=(BASE/'app.js').read_text()
    i=texto.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=texto[:i]+"""
    window.frases={abrirRecurso,mostrar,S,D,db,lineasParaOrdenar,desordenarFrase,
     estado:()=>vistaActual,voz(){esAndroid=true;window.Kantu={english:t=>window.ultimoIngles=t,stop:()=>{},night:()=>{},hasPack:()=>false,ritmo:r=>window.ritmo=r}}};
    """+texto[i:])
page.route('**/app.js',exponer)
try:
    openpage(360,800)
    recuento=page.evaluate("""()=>{
     const {D,desordenarFrase,lineasParaOrdenar}=frases;
     let utiles=0,cantidad=0,errores=[],frasesPorGrado={},elegida=null;
     for(const t of D.school) {
      const muestras=D.phrases[t.id]||[];
      if(t.subject!=='Inglés'){
       if(muestras.length)errores.push([t.id,'fuera del curso']);
       continue;
      }
      if(!muestras.length&&t.id[0]==='g')errores.push([t.id,'faltan ejemplos']);
      cantidad+=muestras.length;
      const filas=lineasParaOrdenar(t.id);
      for(const f of filas){
       const indices=desordenarFrase(f.palabras);
       if(new Set(indices).size!==f.palabras.length||indices.every((k,i)=>f.palabras[k]===f.palabras[i]))errores.push([t.id,'baraja']);
       if(t.grade>=7&&filas.length>1&&!elegida)elegida=t.id;
       utiles++;frasesPorGrado[t.grade]=(frasesPorGrado[t.grade]||0)+1;
      }
     }
     return {utiles,cantidad,frasesPorGrado,errores,elegida};
    }""")
    assert recuento['utiles']>100 and not recuento['errores'],recuento
    clave=recuento['elegida']
    page.evaluate("id=>frases.abrirRecurso(id)",clave)
    click('.inicio-frases')
    page.evaluate("frases.voz()")
    button('Ver la frase modelo')
    modelo=page.locator('.modelo-ingles').inner_text()
    button('Ocultar el modelo')
    button('Pausada')
    button('Escuchar la frase')
    assert page.evaluate('ultimoIngles')==modelo and page.evaluate('ritmo')==75
    for ancho,alto in [(320,674),(780,400),(390,852)]:
        page.set_viewport_size({'width':ancho,'height':alto})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    screenshot('ingles-frases')
    assert page.locator('.comprobar-frase').is_disabled()
    click('.banco-frase button:not([disabled])')
    click('.secuencia-frase button')
    assert page.locator('.secuencia-frase .elegida').count()==0
    page.evaluate("""()=>{while(document.querySelector('.banco-frase button:enabled'))document.querySelector('.banco-frase button:enabled').click()}""")
    button('Comprobar el orden')
    assert 'posición' in page.locator('.orden-mensaje').inner_text()
    button('Conservar el inicio correcto')
    page.evaluate("""()=>{
      const e=frases.estado(),correctas=frases.lineasParaOrdenar(e.id)[e.numero].palabras;
      for(let i=e.intento.length;i<correctas.length;i++){
       const pieza=[...document.querySelectorAll('.banco-frase button:enabled')].find(b=>b.textContent===correctas[i]);
       pieza.click()
      }
    }""")
    button('Comprobar el orden')
    assert page.locator('.orden-mensaje.correcto').count()==1
    assert page.evaluate("id=>JSON.parse(localStorage.getItem('kantu.v1')).ordenIngles[id].length",clave)==1
    button('Siguiente frase')
    assert page.locator('.secuencia-frase button').count()==0
    button('Volver')
    assert '1/' in page.locator('.inicio-frases').inner_text()
    assert not errores,errores
    print(recuento)
finally:
    browser.close()
    p.stop()
